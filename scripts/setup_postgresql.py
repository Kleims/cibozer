#!/usr/bin/env python3
"""
PostgreSQL Setup and Migration Script
Sets up PostgreSQL for production scaling including database creation, 
user setup, performance tuning, and data migration from SQLite.
"""

import sys
import os
import subprocess
import logging
from typing import Optional, Dict, Any
from urllib.parse import urlparse

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.extensions import db
from app.models import User, SavedMealPlan, UsageLog, Payment  # Import all models

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PostgreSQLSetup:
    """PostgreSQL setup and migration utilities."""
    
    def __init__(self, database_url: Optional[str] = None):
        """Initialize PostgreSQL setup."""
        self.database_url = database_url or os.environ.get('DATABASE_URL')
        self.parsed_url = None
        
        if self.database_url:
            self.parsed_url = urlparse(self.database_url)
        
        self.performance_settings = {
            'shared_buffers': '256MB',
            'effective_cache_size': '1GB',
            'maintenance_work_mem': '64MB',
            'checkpoint_completion_target': 0.9,
            'wal_buffers': '16MB',
            'default_statistics_target': 100,
            'random_page_cost': 1.1,
            'effective_io_concurrency': 200,
            'work_mem': '4MB',
            'min_wal_size': '1GB',
            'max_wal_size': '4GB',
        }
    
    def validate_connection(self) -> bool:
        """Validate PostgreSQL connection."""
        if not self.database_url:
            logger.error("DATABASE_URL not set")
            return False
        
        try:
            # Test connection with SQLAlchemy
            from sqlalchemy import create_engine, text
            
            engine = create_engine(self.database_url)
            with engine.connect() as conn:
                result = conn.execute(text("SELECT version()"))
                version = result.fetchone()
                logger.info(f"Connected to PostgreSQL: {version[0]}")
                return True
                
        except Exception as e:
            logger.error(f"Failed to connect to PostgreSQL: {e}")
            return False
    
    def create_database_if_not_exists(self) -> bool:
        """Create database if it doesn't exist."""
        if not self.parsed_url:
            return False
        
        try:
            from sqlalchemy import create_engine, text
            
            # Connect to default database to create new one
            admin_url = f"postgresql://{self.parsed_url.username}:{self.parsed_url.password}@{self.parsed_url.hostname}:{self.parsed_url.port or 5432}/postgres"
            admin_engine = create_engine(admin_url)
            
            db_name = self.parsed_url.path[1:]  # Remove leading slash
            
            with admin_engine.connect() as conn:
                # Check if database exists
                result = conn.execute(text(
                    "SELECT 1 FROM pg_database WHERE datname = :db_name"
                ), {"db_name": db_name})
                
                if not result.fetchone():
                    # Database doesn't exist, create it
                    conn.execute(text("COMMIT"))  # End any transaction
                    conn.execute(text(f'CREATE DATABASE "{db_name}"'))
                    logger.info(f"Created database: {db_name}")
                else:
                    logger.info(f"Database {db_name} already exists")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to create database: {e}")
            return False
    
    def apply_performance_settings(self) -> Dict[str, bool]:
        """Apply PostgreSQL performance settings."""
        applied_settings = {}
        
        if not self.validate_connection():
            return applied_settings
        
        try:
            from sqlalchemy import create_engine, text
            
            engine = create_engine(self.database_url)
            
            with engine.connect() as conn:
                for setting, value in self.performance_settings.items():
                    try:
                        # Check if we can modify this setting
                        result = conn.execute(text(
                            f"SHOW {setting}"
                        ))
                        current_value = result.fetchone()[0]
                        
                        # Try to set the value (some require superuser privileges)
                        conn.execute(text(f"SET {setting} = '{value}'"))
                        applied_settings[setting] = True
                        logger.info(f"Applied setting: {setting} = {value} (was: {current_value})")
                        
                    except Exception as e:
                        applied_settings[setting] = False
                        logger.warning(f"Could not set {setting}: {e}")
                
                # Apply session-level optimizations
                session_optimizations = [
                    "SET synchronous_commit = off",  # Faster for bulk operations
                    "SET checkpoint_timeout = '15min'",
                    "SET log_min_duration_statement = 1000",  # Log slow queries
                ]
                
                for opt in session_optimizations:
                    try:
                        conn.execute(text(opt))
                        logger.info(f"Applied optimization: {opt}")
                    except Exception as e:
                        logger.warning(f"Could not apply {opt}: {e}")
        
        except Exception as e:
            logger.error(f"Failed to apply performance settings: {e}")
        
        return applied_settings
    
    def create_performance_indexes(self) -> Dict[str, bool]:
        """Create PostgreSQL-specific performance indexes."""
        indexes_created = {}
        
        try:
            from sqlalchemy import create_engine, text
            
            engine = create_engine(self.database_url)
            
            # PostgreSQL-specific indexes
            pg_indexes = [
                # GIN indexes for JSON columns
                ("idx_meal_plan_data_gin", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_meal_plan_data_gin ON saved_meal_plans USING GIN (meal_plan_data)"),
                ("idx_usage_metadata_gin", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_usage_metadata_gin ON usage_logs USING GIN (usage_metadata)"),
                
                # Partial indexes for active records
                ("idx_users_active_subscription", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_users_active_subscription ON users (subscription_tier, subscription_end_date) WHERE subscription_status = 'active'"),
                ("idx_active_meal_plans", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_active_meal_plans ON saved_meal_plans (user_id, created_at) WHERE is_public = true"),
                
                # Covering indexes for common queries
                ("idx_users_login_covering", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_users_login_covering ON users (email, password_hash, subscription_tier, credits_balance)"),
                ("idx_usage_analytics_covering", 
                 "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_usage_analytics_covering ON usage_logs (user_id, action, created_at, credits_used)"),
            ]
            
            with engine.connect() as conn:
                for index_name, sql in pg_indexes:
                    try:
                        conn.execute(text(sql))
                        conn.commit()
                        indexes_created[index_name] = True
                        logger.info(f"Created PostgreSQL index: {index_name}")
                    except Exception as e:
                        indexes_created[index_name] = False
                        logger.error(f"Failed to create index {index_name}: {e}")
                        conn.rollback()
        
        except Exception as e:
            logger.error(f"Failed to create PostgreSQL indexes: {e}")
        
        return indexes_created
    
    def migrate_from_sqlite(self, sqlite_db_path: str) -> Dict[str, int]:
        """Migrate data from SQLite to PostgreSQL."""
        migration_stats = {}
        
        try:
            from sqlalchemy import create_engine
            
            # Create engines for both databases
            sqlite_engine = create_engine(f"sqlite:///{sqlite_db_path}")
            pg_engine = create_engine(self.database_url)
            
            # Tables to migrate (in dependency order)
            tables_to_migrate = [
                'users',
                'saved_meal_plans', 
                'shared_meal_plans',
                'usage_logs',
                'payments',
                'api_keys'
            ]
            
            for table in tables_to_migrate:
                try:
                    # Read from SQLite
                    sqlite_data = sqlite_engine.execute(f"SELECT * FROM {table}").fetchall()
                    
                    if not sqlite_data:
                        migration_stats[table] = 0
                        continue
                    
                    # Get column names
                    columns = sqlite_engine.execute(f"PRAGMA table_info({table})").fetchall()
                    column_names = [col[1] for col in columns]
                    
                    # Insert into PostgreSQL
                    with pg_engine.connect() as pg_conn:
                        for row in sqlite_data:
                            # Create insert statement
                            placeholders = ', '.join([f':{col}' for col in column_names])
                            insert_sql = f"INSERT INTO {table} ({', '.join(column_names)}) VALUES ({placeholders})"
                            
                            # Create parameter dict
                            params = dict(zip(column_names, row))
                            
                            pg_conn.execute(insert_sql, params)
                        
                        pg_conn.commit()
                    
                    migration_stats[table] = len(sqlite_data)
                    logger.info(f"Migrated {len(sqlite_data)} records from {table}")
                    
                except Exception as e:
                    migration_stats[table] = -1
                    logger.error(f"Failed to migrate table {table}: {e}")
        
        except Exception as e:
            logger.error(f"Migration failed: {e}")
        
        return migration_stats
    
    def setup_monitoring(self) -> bool:
        """Setup PostgreSQL monitoring and logging."""
        try:
            from sqlalchemy import create_engine, text
            
            engine = create_engine(self.database_url)
            
            with engine.connect() as conn:
                # Enable query statistics
                monitoring_sql = [
                    "CREATE EXTENSION IF NOT EXISTS pg_stat_statements",
                    "ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements'",
                    "ALTER SYSTEM SET log_statement = 'all'",
                    "ALTER SYSTEM SET log_min_duration_statement = 1000",
                    "ALTER SYSTEM SET log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h'",
                    "SELECT pg_reload_conf()"
                ]
                
                for sql in monitoring_sql:
                    try:
                        conn.execute(text(sql))
                        logger.info(f"Applied monitoring setting: {sql}")
                    except Exception as e:
                        logger.warning(f"Could not apply monitoring setting: {e}")
                
                conn.commit()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to setup monitoring: {e}")
            return False
    
    def validate_migration(self) -> Dict[str, Any]:
        """Validate the PostgreSQL setup and migration."""
        validation_report = {
            'connection': False,
            'tables_exist': {},
            'record_counts': {},
            'indexes_exist': {},
            'performance_settings': {}
        }
        
        try:
            from sqlalchemy import create_engine, text
            
            engine = create_engine(self.database_url)
            
            with engine.connect() as conn:
                # Test connection
                conn.execute(text("SELECT 1"))
                validation_report['connection'] = True
                
                # Check tables
                tables = ['users', 'saved_meal_plans', 'usage_logs', 'payments']
                for table in tables:
                    try:
                        result = conn.execute(text(f"SELECT COUNT(*) FROM {table}"))
                        count = result.fetchone()[0]
                        validation_report['tables_exist'][table] = True
                        validation_report['record_counts'][table] = count
                    except Exception as e:
                        validation_report['tables_exist'][table] = False
                        validation_report['record_counts'][table] = 0
                
                # Check indexes
                result = conn.execute(text("""
                    SELECT indexname FROM pg_indexes 
                    WHERE schemaname = 'public' 
                    AND indexname LIKE 'idx_%'
                """))
                
                indexes = [row[0] for row in result.fetchall()]
                validation_report['indexes_exist'] = {idx: True for idx in indexes}
                
                # Check performance settings
                for setting in ['shared_buffers', 'effective_cache_size', 'work_mem']:
                    try:
                        result = conn.execute(text(f"SHOW {setting}"))
                        value = result.fetchone()[0]
                        validation_report['performance_settings'][setting] = value
                    except:
                        validation_report['performance_settings'][setting] = 'unknown'
        
        except Exception as e:
            logger.error(f"Validation failed: {e}")
        
        return validation_report


def main():
    """Run PostgreSQL setup."""
    print("PostgreSQL Setup and Migration")
    print("=" * 40)
    
    # Check if DATABASE_URL is set
    database_url = os.environ.get('DATABASE_URL')
    if not database_url:
        print("Error: DATABASE_URL environment variable not set")
        print("Set it to your PostgreSQL connection string:")
        print("export DATABASE_URL='postgresql://user:password@host:port/database'")
        return 1
    
    # Initialize setup
    pg_setup = PostgreSQLSetup(database_url)
    
    # Validate connection
    print("Testing PostgreSQL connection...")
    if not pg_setup.validate_connection():
        print("Failed to connect to PostgreSQL. Check your DATABASE_URL.")
        return 1
    
    print("Connection successful!")
    
    # Create database if needed
    print("Creating database if it doesn't exist...")
    if not pg_setup.create_database_if_not_exists():
        print("Warning: Could not create database (may already exist)")
    
    # Create Flask app and tables
    print("Creating application tables...")
    app = create_app('production')
    
    with app.app_context():
        try:
            db.create_all()
            print("Tables created successfully")
        except Exception as e:
            logger.error(f"Failed to create tables: {e}")
            print(f"Error creating tables: {e}")
            return 1
    
    # Apply performance settings
    print("Applying PostgreSQL performance settings...")
    performance_results = pg_setup.apply_performance_settings()
    applied_count = sum(performance_results.values())
    print(f"Applied {applied_count}/{len(performance_results)} performance settings")
    
    # Create performance indexes
    print("Creating PostgreSQL-specific indexes...")
    index_results = pg_setup.create_performance_indexes()
    created_count = sum(index_results.values())
    print(f"Created {created_count}/{len(index_results)} PostgreSQL indexes")
    
    # Setup monitoring
    print("Setting up monitoring...")
    if pg_setup.setup_monitoring():
        print("Monitoring configured successfully")
    else:
        print("Warning: Some monitoring features may require superuser privileges")
    
    # Migrate from SQLite if it exists
    sqlite_path = "instance/cibozer.db"
    if os.path.exists(sqlite_path):
        print(f"Found SQLite database at {sqlite_path}")
        migrate = input("Migrate data from SQLite? (y/n): ").lower().strip()
        
        if migrate == 'y':
            print("Migrating data from SQLite...")
            migration_results = pg_setup.migrate_from_sqlite(sqlite_path)
            
            total_migrated = sum(count for count in migration_results.values() if count > 0)
            print(f"Migration completed. Migrated {total_migrated} total records.")
            
            for table, count in migration_results.items():
                if count > 0:
                    print(f"  {table}: {count} records")
                elif count == 0:
                    print(f"  {table}: no data to migrate")
                else:
                    print(f"  {table}: migration failed")
    
    # Validate setup
    print("Validating PostgreSQL setup...")
    validation = pg_setup.validate_migration()
    
    if validation['connection']:
        print("Connection: OK")
        
        print("Tables:")
        for table, exists in validation['tables_exist'].items():
            count = validation['record_counts'].get(table, 0)
            status = "OK" if exists else "MISSING"
            print(f"  {table}: {status} ({count} records)")
        
        index_count = len(validation['indexes_exist'])
        print(f"Indexes: {index_count} performance indexes created")
        
        print("Performance settings:")
        for setting, value in validation['performance_settings'].items():
            print(f"  {setting}: {value}")
        
        print("\nPostgreSQL setup completed successfully!")
        print("Your application is now configured for production scaling.")
        return 0
    else:
        print("Validation failed. Check the logs for errors.")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
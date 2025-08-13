"""Database optimization utilities for performance improvements.

This module provides database optimization functions including:
- Index creation for frequently queried columns
- Query optimization utilities
- Performance monitoring helpers
- Database maintenance functions
"""

import logging
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional

from flask import current_app
from sqlalchemy import text, event
from sqlalchemy.engine import Engine
from sqlalchemy.pool import StaticPool

from app.extensions import db

logger = logging.getLogger(__name__)


class DatabaseOptimizer:
    """Database optimization utilities for better performance."""
    
    def __init__(self):
        """Initialize database optimizer."""
        self.performance_stats = {
            'queries_optimized': 0,
            'indexes_created': 0,
            'slow_queries': [],
            'last_optimization': None
        }
    
    def create_performance_indexes(self) -> Dict[str, bool]:
        """Create indexes for frequently queried columns."""
        indexes_created = {}
        
        try:
            # User table indexes for authentication and subscription queries
            user_indexes = [
                ("idx_users_email", "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)"),
                ("idx_users_subscription", "CREATE INDEX IF NOT EXISTS idx_users_subscription ON users(subscription_tier, subscription_status)"),
                ("idx_users_stripe_customer", "CREATE INDEX IF NOT EXISTS idx_users_stripe_customer ON users(stripe_customer_id)"),
                ("idx_users_created_at", "CREATE INDEX IF NOT EXISTS idx_users_created_at ON users(created_at)"),
                ("idx_users_last_login", "CREATE INDEX IF NOT EXISTS idx_users_last_login ON users(last_login)"),
                ("idx_users_verification", "CREATE INDEX IF NOT EXISTS idx_users_verification ON users(email_verification_token)")
            ]
            
            # Usage logs indexes for analytics and rate limiting
            usage_indexes = [
                ("idx_usage_user_action", "CREATE INDEX IF NOT EXISTS idx_usage_user_action ON usage_logs(user_id, action)"),
                ("idx_usage_created_at", "CREATE INDEX IF NOT EXISTS idx_usage_created_at ON usage_logs(created_at)"),
                ("idx_usage_user_created", "CREATE INDEX IF NOT EXISTS idx_usage_user_created ON usage_logs(user_id, created_at)"),
                ("idx_usage_action_created", "CREATE INDEX IF NOT EXISTS idx_usage_action_created ON usage_logs(action, created_at)"),
                ("idx_usage_ip_address", "CREATE INDEX IF NOT EXISTS idx_usage_ip_address ON usage_logs(ip_address)"),
                ("idx_usage_endpoint", "CREATE INDEX IF NOT EXISTS idx_usage_endpoint ON usage_logs(endpoint, method)")
            ]
            
            # Saved meal plans indexes for user meal plan queries
            meal_plan_indexes = [
                ("idx_meal_plans_user", "CREATE INDEX IF NOT EXISTS idx_meal_plans_user ON saved_meal_plans(user_id)"),
                ("idx_meal_plans_created", "CREATE INDEX IF NOT EXISTS idx_meal_plans_created ON saved_meal_plans(created_at)"),
                ("idx_meal_plans_user_created", "CREATE INDEX IF NOT EXISTS idx_meal_plans_user_created ON saved_meal_plans(user_id, created_at)"),
                ("idx_meal_plans_diet_type", "CREATE INDEX IF NOT EXISTS idx_meal_plans_diet_type ON saved_meal_plans(diet_type)"),
                ("idx_meal_plans_public", "CREATE INDEX IF NOT EXISTS idx_meal_plans_public ON saved_meal_plans(is_public)"),
                ("idx_meal_plans_share_token", "CREATE INDEX IF NOT EXISTS idx_meal_plans_share_token ON saved_meal_plans(share_token)")
            ]
            
            # Shared meal plans indexes for public sharing
            shared_indexes = [
                ("idx_shared_plans_token", "CREATE INDEX IF NOT EXISTS idx_shared_plans_token ON shared_meal_plans(share_token)"),
                ("idx_shared_plans_creator", "CREATE INDEX IF NOT EXISTS idx_shared_plans_creator ON shared_meal_plans(creator_id)"),
                ("idx_shared_plans_active", "CREATE INDEX IF NOT EXISTS idx_shared_plans_active ON shared_meal_plans(is_active)"),
                ("idx_shared_plans_created", "CREATE INDEX IF NOT EXISTS idx_shared_plans_created ON shared_meal_plans(created_at)"),
                ("idx_shared_plans_expires", "CREATE INDEX IF NOT EXISTS idx_shared_plans_expires ON shared_meal_plans(expires_at)"),
                ("idx_shared_plans_diet", "CREATE INDEX IF NOT EXISTS idx_shared_plans_diet ON shared_meal_plans(diet_type)")
            ]
            
            # Payment indexes for subscription management
            payment_indexes = [
                ("idx_payments_user", "CREATE INDEX IF NOT EXISTS idx_payments_user ON payments(user_id)"),
                ("idx_payments_status", "CREATE INDEX IF NOT EXISTS idx_payments_status ON payments(status)"),
                ("idx_payments_created", "CREATE INDEX IF NOT EXISTS idx_payments_created ON payments(created_at)"),
                ("idx_payments_stripe_id", "CREATE INDEX IF NOT EXISTS idx_payments_stripe_id ON payments(stripe_payment_id)"),
                ("idx_payments_subscription", "CREATE INDEX IF NOT EXISTS idx_payments_subscription ON payments(subscription_type)")
            ]
            
            # API keys indexes for authentication
            api_key_indexes = [
                ("idx_api_keys_key", "CREATE INDEX IF NOT EXISTS idx_api_keys_key ON api_keys(key)"),
                ("idx_api_keys_user", "CREATE INDEX IF NOT EXISTS idx_api_keys_user ON api_keys(user_id)"),
                ("idx_api_keys_active", "CREATE INDEX IF NOT EXISTS idx_api_keys_active ON api_keys(is_active)"),
                ("idx_api_keys_expires", "CREATE INDEX IF NOT EXISTS idx_api_keys_expires ON api_keys(expires_at)")
            ]
            
            all_indexes = (
                user_indexes + usage_indexes + meal_plan_indexes + 
                shared_indexes + payment_indexes + api_key_indexes
            )
            
            # Create indexes
            for index_name, sql in all_indexes:
                try:
                    db.session.execute(text(sql))
                    db.session.commit()
                    indexes_created[index_name] = True
                    self.performance_stats['indexes_created'] += 1
                    logger.info(f"Created index: {index_name}")
                except Exception as e:
                    indexes_created[index_name] = False
                    logger.error(f"Failed to create index {index_name}: {e}")
                    db.session.rollback()
            
            # Create composite indexes for complex queries
            composite_indexes = [
                ("idx_usage_monthly_stats", 
                 "CREATE INDEX IF NOT EXISTS idx_usage_monthly_stats ON usage_logs(user_id, action, created_at) WHERE action = 'meal_generation'"),
                ("idx_active_subscriptions", 
                 "CREATE INDEX IF NOT EXISTS idx_active_subscriptions ON users(subscription_tier, subscription_status, subscription_end_date) WHERE subscription_status = 'active'"),
                ("idx_recent_meal_plans", 
                 "CREATE INDEX IF NOT EXISTS idx_recent_meal_plans ON saved_meal_plans(user_id, created_at DESC)")
            ]
            
            for index_name, sql in composite_indexes:
                try:
                    db.session.execute(text(sql))
                    db.session.commit()
                    indexes_created[index_name] = True
                    logger.info(f"Created composite index: {index_name}")
                except Exception as e:
                    indexes_created[index_name] = False
                    logger.warning(f"Failed to create composite index {index_name}: {e}")
                    db.session.rollback()
            
            self.performance_stats['last_optimization'] = datetime.utcnow()
            logger.info(f"Database optimization completed. Created {sum(indexes_created.values())} indexes.")
            
        except Exception as e:
            logger.error(f"Database optimization failed: {e}")
            db.session.rollback()
        
        return indexes_created
    
    def optimize_database_settings(self) -> bool:
        """Optimize database connection and query settings."""
        try:
            # Set SQLite-specific optimizations if using SQLite
            if 'sqlite' in str(db.engine.url):
                optimizations = [
                    "PRAGMA journal_mode = WAL",  # Write-Ahead Logging for better concurrency
                    "PRAGMA synchronous = NORMAL",  # Balance between speed and safety
                    "PRAGMA cache_size = 10000",  # Increase cache size (10MB)
                    "PRAGMA temp_store = memory",  # Store temp tables in memory
                    "PRAGMA mmap_size = 268435456",  # 256MB memory map
                    "PRAGMA optimize"  # Run SQLite optimizer
                ]
                
                for pragma in optimizations:
                    try:
                        db.session.execute(text(pragma))
                        db.session.commit()
                        logger.debug(f"Applied optimization: {pragma}")
                    except Exception as e:
                        logger.warning(f"Failed to apply {pragma}: {e}")
                        db.session.rollback()
            
            # PostgreSQL optimizations
            elif 'postgresql' in str(db.engine.url):
                pg_optimizations = [
                    "SET shared_preload_libraries = 'pg_stat_statements'",
                    "SET track_activity_query_size = 2048",
                    "SET log_min_duration_statement = 1000"  # Log slow queries
                ]
                
                for opt in pg_optimizations:
                    try:
                        db.session.execute(text(opt))
                        db.session.commit()
                        logger.debug(f"Applied PostgreSQL optimization: {opt}")
                    except Exception as e:
                        logger.warning(f"Failed to apply PostgreSQL optimization {opt}: {e}")
                        db.session.rollback()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to optimize database settings: {e}")
            return False
    
    def analyze_query_performance(self) -> Dict:
        """Analyze query performance and identify slow queries."""
        performance_report = {
            'slow_queries': [],
            'total_queries': 0,
            'avg_response_time': 0,
            'recommendations': []
        }
        
        try:
            # Get slow queries from usage logs
            thirty_days_ago = datetime.utcnow() - timedelta(days=30)
            
            slow_queries = db.session.execute(text("""
                SELECT endpoint, method, AVG(response_time_ms) as avg_time, COUNT(*) as count
                FROM usage_logs 
                WHERE created_at > :since 
                AND response_time_ms > 1000
                GROUP BY endpoint, method
                ORDER BY avg_time DESC
                LIMIT 20
            """), {"since": thirty_days_ago}).fetchall()
            
            for query in slow_queries:
                performance_report['slow_queries'].append({
                    'endpoint': query.endpoint,
                    'method': query.method,
                    'avg_time_ms': round(query.avg_time, 2),
                    'count': query.count
                })
            
            # Get overall statistics
            stats = db.session.execute(text("""
                SELECT 
                    COUNT(*) as total,
                    AVG(response_time_ms) as avg_time,
                    MAX(response_time_ms) as max_time
                FROM usage_logs 
                WHERE created_at > :since
                AND response_time_ms IS NOT NULL
            """), {"since": thirty_days_ago}).fetchone()
            
            if stats:
                performance_report['total_queries'] = stats.total
                performance_report['avg_response_time'] = round(stats.avg_time or 0, 2)
                performance_report['max_response_time'] = stats.max_time or 0
            
            # Generate recommendations
            if performance_report['avg_response_time'] > 500:
                performance_report['recommendations'].append(
                    "Average response time is high. Consider adding more indexes."
                )
            
            if len(performance_report['slow_queries']) > 5:
                performance_report['recommendations'].append(
                    "Multiple slow endpoints detected. Review and optimize queries."
                )
            
        except Exception as e:
            logger.error(f"Failed to analyze query performance: {e}")
        
        return performance_report
    
    def clean_old_data(self, days_to_keep: int = 90) -> Dict[str, int]:
        """Clean old data to improve performance."""
        cleaned = {'usage_logs': 0, 'error_logs': 0}
        cutoff_date = datetime.utcnow() - timedelta(days=days_to_keep)
        
        try:
            # Clean old usage logs (keep recent ones for analytics)
            result = db.session.execute(text("""
                DELETE FROM usage_logs 
                WHERE created_at < :cutoff 
                AND action NOT IN ('payment_successful', 'subscription_created')
            """), {"cutoff": cutoff_date})
            
            cleaned['usage_logs'] = result.rowcount
            db.session.commit()
            
            logger.info(f"Cleaned {cleaned['usage_logs']} old usage logs")
            
        except Exception as e:
            logger.error(f"Failed to clean old data: {e}")
            db.session.rollback()
        
        return cleaned
    
    def vacuum_database(self) -> bool:
        """Vacuum database to reclaim space and update statistics."""
        try:
            if 'sqlite' in str(db.engine.url):
                db.session.execute(text("VACUUM"))
                db.session.execute(text("ANALYZE"))
                db.session.commit()
                logger.info("SQLite database vacuumed and analyzed")
                
            elif 'postgresql' in str(db.engine.url):
                # Note: VACUUM cannot be run inside a transaction in PostgreSQL
                db.session.execute(text("ANALYZE"))
                db.session.commit()
                logger.info("PostgreSQL database analyzed")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to vacuum database: {e}")
            return False
    
    def get_database_stats(self) -> Dict:
        """Get comprehensive database statistics."""
        stats = {
            'tables': {},
            'total_size': 0,
            'indexes': [],
            'performance': self.performance_stats
        }
        
        try:
            # Get table statistics
            tables = ['users', 'saved_meal_plans', 'usage_logs', 'payments', 'shared_meal_plans']
            
            for table in tables:
                try:
                    result = db.session.execute(text(f"SELECT COUNT(*) FROM {table}")).fetchone()
                    stats['tables'][table] = result[0] if result else 0
                except Exception as e:
                    logger.warning(f"Failed to get stats for table {table}: {e}")
                    stats['tables'][table] = 0
            
            # Get database size (SQLite specific)
            if 'sqlite' in str(db.engine.url):
                try:
                    size_result = db.session.execute(text("SELECT page_count * page_size as size FROM pragma_page_count(), pragma_page_size()")).fetchone()
                    stats['total_size'] = size_result[0] if size_result else 0
                except Exception as e:
                    logger.warning(f"Failed to get database size: {e}")
            
        except Exception as e:
            logger.error(f"Failed to get database stats: {e}")
        
        return stats


# Global optimizer instance
db_optimizer = DatabaseOptimizer()


def optimize_database_performance() -> Dict[str, bool]:
    """Run complete database optimization."""
    results = {
        'indexes_created': False,
        'settings_optimized': False, 
        'data_cleaned': False,
        'database_vacuumed': False
    }
    
    try:
        # Create performance indexes
        indexes_result = db_optimizer.create_performance_indexes()
        results['indexes_created'] = len(indexes_result) > 0
        
        # Optimize database settings
        results['settings_optimized'] = db_optimizer.optimize_database_settings()
        
        # Clean old data (keep 90 days)
        cleaned = db_optimizer.clean_old_data(days_to_keep=90)
        results['data_cleaned'] = sum(cleaned.values()) > 0
        
        # Vacuum database
        results['database_vacuumed'] = db_optimizer.vacuum_database()
        
        logger.info(f"Database optimization completed: {results}")
        
    except Exception as e:
        logger.error(f"Database optimization failed: {e}")
    
    return results


def setup_query_monitoring():
    """Setup query monitoring for development."""
    if not current_app.debug:
        return
    
    @event.listens_for(Engine, "before_cursor_execute")
    def receive_before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        context._query_start_time = datetime.utcnow()
    
    @event.listens_for(Engine, "after_cursor_execute")
    def receive_after_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        total_time = (datetime.utcnow() - context._query_start_time).total_seconds() * 1000
        
        # Log slow queries in development
        if total_time > 100:  # 100ms threshold
            logger.warning(f"Slow query ({total_time:.2f}ms): {statement[:200]}...")
            
            # Track slow queries
            if hasattr(db_optimizer, 'performance_stats'):
                db_optimizer.performance_stats['slow_queries'].append({
                    'query': statement[:200],
                    'time_ms': total_time,
                    'timestamp': datetime.utcnow()
                })


def get_optimization_report() -> Dict:
    """Get comprehensive optimization report."""
    return {
        'database_stats': db_optimizer.get_database_stats(),
        'query_performance': db_optimizer.analyze_query_performance(),
        'optimization_history': db_optimizer.performance_stats
    }
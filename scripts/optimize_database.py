#!/usr/bin/env python3
"""
Database Optimization Script
Runs comprehensive database optimization including indexes, settings, and cleanup.
"""

import sys
import os
import logging
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.utils.database_optimization import optimize_database_performance, get_optimization_report, setup_query_monitoring

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Run database optimization."""
    print("Starting Database Optimization")
    print("=" * 50)
    
    # Create app context
    app = create_app()
    
    with app.app_context():
        try:
            # Setup query monitoring for development
            if app.debug:
                setup_query_monitoring()
                print("Query monitoring enabled")
            
            # Run optimization
            print("Running database optimization...")
            results = optimize_database_performance()
            
            # Display results
            print("\nOptimization Results:")
            print("-" * 30)
            for operation, success in results.items():
                status = "SUCCESS" if success else "FAILED"
                print(f"{operation.replace('_', ' ').title()}: {status}")
            
            # Get detailed report
            print("\nGetting optimization report...")
            report = get_optimization_report()
            
            # Display database stats
            print("\nDatabase Statistics:")
            print("-" * 30)
            for table, count in report['database_stats']['tables'].items():
                print(f"{table}: {count:,} records")
            
            if report['database_stats']['total_size'] > 0:
                size_mb = report['database_stats']['total_size'] / (1024 * 1024)
                print(f"Total size: {size_mb:.2f} MB")
            
            # Display performance stats
            if report['query_performance']['slow_queries']:
                print("\nSlow Queries Detected:")
                print("-" * 30)
                for query in report['query_performance']['slow_queries'][:5]:
                    print(f"  {query['endpoint']} ({query['method']}): {query['avg_time_ms']}ms avg")
            
            # Display recommendations
            if report['query_performance']['recommendations']:
                print("\nRecommendations:")
                print("-" * 30)
                for rec in report['query_performance']['recommendations']:
                    print(f"  - {rec}")
            
            # Summary
            successful_operations = sum(results.values())
            total_operations = len(results)
            
            print(f"\nOptimization Summary:")
            print(f"  Completed: {successful_operations}/{total_operations} operations")
            print(f"  Performance Impact: {report['database_stats']['performance']['indexes_created']} indexes created")
            
            if successful_operations == total_operations:
                print("\nDatabase optimization completed successfully!")
                return 0
            else:
                print(f"\nSome optimizations failed. Check logs for details.")
                return 1
                
        except Exception as e:
            logger.error(f"Database optimization failed: {e}")
            print(f"\nOptimization failed: {e}")
            return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
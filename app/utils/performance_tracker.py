"""
Performance Tracking Utilities

Tracks meal generation performance metrics to validate Sprint 1 success criteria:
- Meal generation time: 15s → <5s target
- Cache hit rates: 0% → 70%+ target
- API response times: <200ms target
"""

import logging
import time
from contextlib import contextmanager
from datetime import datetime, timedelta
from functools import wraps
from typing import Any, Dict, List, Optional

from flask import current_app, g, request

from app.extensions import cache

logger = logging.getLogger(__name__)


class PerformanceMetrics:
    """Centralized performance metrics tracking."""
    
    def __init__(self):
        self.metrics = {
            'meal_generation_times': [],
            'cache_hit_rates': {},
            'api_response_times': {},
            'daily_stats': {}
        }
    
    def record_meal_generation(self, duration: float, success: bool, cache_hit: bool = False):
        """Record meal generation performance."""
        metric = {
            'timestamp': datetime.utcnow().isoformat(),
            'duration': duration,
            'success': success,
            'cache_hit': cache_hit,
            'target_met': duration < 5.0  # Sprint 1 target: <5 seconds
        }
        
        # Store in cache for persistence
        try:
            cache_key = f"perf_meal_gen_{int(time.time())}"
            cache.set(cache_key, metric, timeout=86400)  # 24 hours
            logger.info(f"Meal generation: {duration:.2f}s (target: <5s) - {'HIT' if cache_hit else 'MISS'}")
        except Exception as e:
            logger.warning(f"Failed to cache performance metric: {e}")
    
    def record_api_response(self, endpoint: str, duration: float, status_code: int):
        """Record API response time."""
        metric = {
            'timestamp': datetime.utcnow().isoformat(),
            'endpoint': endpoint,
            'duration': duration,
            'status_code': status_code,
            'target_met': duration < 0.2  # Sprint 1 target: <200ms
        }
        
        try:
            cache_key = f"perf_api_{endpoint.replace('/', '_')}_{int(time.time())}"
            cache.set(cache_key, metric, timeout=3600)  # 1 hour
            
            if duration > 0.2:  # Log slow responses
                logger.warning(f"Slow API response: {endpoint} - {duration:.3f}s")
        except Exception as e:
            logger.warning(f"Failed to cache API performance: {e}")
    
    def record_cache_operation(self, operation: str, hit: bool, key_prefix: str = ""):
        """Record cache hit/miss rates."""
        try:
            today = datetime.utcnow().strftime('%Y-%m-%d')
            cache_key = f"cache_stats_{today}_{key_prefix}"
            
            stats = cache.get(cache_key) or {'hits': 0, 'misses': 0}
            
            if hit:
                stats['hits'] += 1
            else:
                stats['misses'] += 1
            
            # Calculate hit rate
            total = stats['hits'] + stats['misses']
            hit_rate = (stats['hits'] / total) * 100 if total > 0 else 0
            stats['hit_rate'] = hit_rate
            stats['target_met'] = hit_rate >= 70.0  # Sprint 1 target: 70%+
            
            cache.set(cache_key, stats, timeout=86400)  # 24 hours
            
            # Log if below target
            if total % 10 == 0 and hit_rate < 70:  # Log every 10 operations
                logger.warning(f"Cache hit rate below target: {hit_rate:.1f}% (target: 70%+)")
                
        except Exception as e:
            logger.warning(f"Failed to record cache stats: {e}")
    
    def get_daily_summary(self) -> Dict[str, Any]:
        """Get daily performance summary."""
        try:
            today = datetime.utcnow().strftime('%Y-%m-%d')
            
            # Get cache stats
            cache_stats = cache.get(f"cache_stats_{today}") or {}
            
            # Calculate averages from recent metrics
            recent_meal_times = []
            recent_api_times = []
            
            # This is a simplified version - in production you'd query stored metrics
            summary = {
                'date': today,
                'meal_generation': {
                    'average_time': 0.0,
                    'target_achievement': 0.0,
                    'total_generations': 0
                },
                'api_performance': {
                    'average_response_time': 0.0,
                    'target_achievement': 0.0,
                    'total_requests': 0
                },
                'cache_performance': {
                    'hit_rate': cache_stats.get('hit_rate', 0.0),
                    'total_operations': cache_stats.get('hits', 0) + cache_stats.get('misses', 0),
                    'target_achievement': cache_stats.get('target_met', False)
                },
                'overall_sprint1_progress': 0.0
            }
            
            return summary
            
        except Exception as e:
            logger.error(f"Failed to generate daily summary: {e}")
            return {'error': str(e)}


# Global performance tracker instance
performance_tracker = PerformanceMetrics()


@contextmanager
def track_meal_generation():
    """Context manager to track meal generation performance."""
    start_time = time.time()
    cache_hit = getattr(g, 'cache_hit', False)
    success = True
    
    try:
        yield
    except Exception as e:
        success = False
        logger.error(f"Meal generation failed: {e}")
        raise
    finally:
        duration = time.time() - start_time
        performance_tracker.record_meal_generation(duration, success, cache_hit)


def track_api_performance(func):
    """Decorator to track API endpoint performance."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        endpoint = request.endpoint or 'unknown'
        status_code = 200
        
        try:
            result = func(*args, **kwargs)
            
            # Extract status code from response
            if hasattr(result, 'status_code'):
                status_code = result.status_code
            elif isinstance(result, tuple) and len(result) > 1:
                status_code = result[1]
                
            return result
            
        except Exception as e:
            status_code = 500
            logger.error(f"API error in {endpoint}: {e}")
            raise
        finally:
            duration = time.time() - start_time
            performance_tracker.record_api_response(endpoint, duration, status_code)
    
    return wrapper


def track_cache_hit():
    """Mark the current request as a cache hit."""
    g.cache_hit = True


def track_cache_miss():
    """Mark the current request as a cache miss."""
    g.cache_hit = False


def get_performance_dashboard_data() -> Dict[str, Any]:
    """Get performance data for monitoring dashboard."""
    try:
        summary = performance_tracker.get_daily_summary()
        
        # Add Sprint 1 specific targets
        sprint1_targets = {
            'meal_generation_target': 5.0,  # seconds
            'api_response_target': 0.2,     # seconds
            'cache_hit_target': 70.0,       # percentage
        }
        
        # Calculate overall Sprint 1 progress
        progress_factors = []
        
        # Meal generation target (weight: 40%)
        if summary['meal_generation']['average_time'] > 0:
            meal_progress = min(100, (5.0 / summary['meal_generation']['average_time']) * 100)
            progress_factors.append(meal_progress * 0.4)
        
        # API performance target (weight: 30%)
        if summary['api_performance']['average_response_time'] > 0:
            api_progress = min(100, (0.2 / summary['api_performance']['average_response_time']) * 100)
            progress_factors.append(api_progress * 0.3)
        
        # Cache performance target (weight: 30%)
        cache_progress = min(100, summary['cache_performance']['hit_rate'])
        progress_factors.append(cache_progress * 0.3)
        
        overall_progress = sum(progress_factors) if progress_factors else 0
        
        dashboard_data = {
            **summary,
            'sprint1_targets': sprint1_targets,
            'overall_sprint1_progress': overall_progress,
            'performance_status': {
                'meal_generation': 'good' if summary['meal_generation']['average_time'] < 5.0 else 'needs_improvement',
                'api_performance': 'good' if summary['api_performance']['average_response_time'] < 0.2 else 'needs_improvement',
                'cache_performance': 'good' if summary['cache_performance']['hit_rate'] >= 70.0 else 'needs_improvement'
            }
        }
        
        return dashboard_data
        
    except Exception as e:
        logger.error(f"Failed to get dashboard data: {e}")
        return {'error': str(e)}


def warm_performance_cache():
    """Initialize performance tracking cache on startup."""
    try:
        today = datetime.utcnow().strftime('%Y-%m-%d')
        
        # Initialize daily cache stats if not exists
        cache_key = f"cache_stats_{today}"
        if not cache.get(cache_key):
            cache.set(cache_key, {'hits': 0, 'misses': 0, 'hit_rate': 0.0}, timeout=86400)
        
        logger.info("Performance tracking cache initialized")
        return True
        
    except Exception as e:
        logger.error(f"Failed to warm performance cache: {e}")
        return False


def log_sprint1_progress():
    """Log current Sprint 1 progress for monitoring."""
    try:
        dashboard_data = get_performance_dashboard_data()
        progress = dashboard_data.get('overall_sprint1_progress', 0)
        
        logger.info(f"Sprint 1 Progress: {progress:.1f}% - Targets: "
                   f"Meal Gen: <5s, API: <200ms, Cache: 70%+")
        
        # Log specific metrics
        meal_time = dashboard_data['meal_generation']['average_time']
        api_time = dashboard_data['api_performance']['average_response_time']
        cache_rate = dashboard_data['cache_performance']['hit_rate']
        
        logger.info(f"Current Performance - Meal: {meal_time:.2f}s, "
                   f"API: {api_time:.3f}s, Cache: {cache_rate:.1f}%")
        
    except Exception as e:
        logger.error(f"Failed to log Sprint 1 progress: {e}")
"""Performance analytics and monitoring utilities."""

import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from functools import wraps

from flask import current_app, g, request
from app.extensions import db
from app.models import UsageLog


class PerformanceAnalytics:
    """Track and analyze application performance metrics."""
    
    def __init__(self):
        self.metrics_cache = {}
        self.cache_timeout = 300  # 5 minutes
        
    def track_request_performance(self, endpoint: str, duration: float, status_code: int):
        """Track request performance metrics."""
        try:
            # Store in usage log for analysis
            usage_log = UsageLog(
                user_id=getattr(g, 'user_id', None),
                action=f"performance_{endpoint}",
                details={
                    'duration_ms': round(duration * 1000, 2),
                    'status_code': status_code,
                    'endpoint': endpoint,
                    'timestamp': datetime.now().isoformat()
                },
                timestamp=datetime.now()
            )
            db.session.add(usage_log)
            db.session.commit()
            
        except Exception as e:
            current_app.logger.warning(f"Could not track performance: {e}")
    
    def get_performance_summary(self, hours: int = 24) -> Dict[str, any]:
        """Get performance summary for the last N hours."""
        cache_key = f"perf_summary_{hours}"
        
        # Check cache
        if cache_key in self.metrics_cache:
            cached_time, cached_data = self.metrics_cache[cache_key]
            if time.time() - cached_time < self.cache_timeout:
                return cached_data
        
        try:
            cutoff_time = datetime.now() - timedelta(hours=hours)
            
            # Query performance logs
            perf_logs = UsageLog.query.filter(
                UsageLog.action.like('performance_%'),
                UsageLog.timestamp >= cutoff_time
            ).all()
            
            if not perf_logs:
                return {'message': 'No performance data available'}
            
            # Analyze performance metrics
            durations = []
            endpoint_stats = {}
            status_codes = {}
            
            for log in perf_logs:
                if log.details and isinstance(log.details, dict):
                    duration = log.details.get('duration_ms', 0)
                    endpoint = log.details.get('endpoint', 'unknown')
                    status = log.details.get('status_code', 200)
                    
                    durations.append(duration)
                    
                    # Track per-endpoint stats
                    if endpoint not in endpoint_stats:
                        endpoint_stats[endpoint] = {
                            'count': 0,
                            'total_duration': 0,
                            'min_duration': float('inf'),
                            'max_duration': 0
                        }
                    
                    stats = endpoint_stats[endpoint]
                    stats['count'] += 1
                    stats['total_duration'] += duration
                    stats['min_duration'] = min(stats['min_duration'], duration)
                    stats['max_duration'] = max(stats['max_duration'], duration)
                    
                    # Track status codes
                    status_codes[status] = status_codes.get(status, 0) + 1
            
            # Calculate summary statistics
            if durations:
                avg_duration = sum(durations) / len(durations)
                min_duration = min(durations)
                max_duration = max(durations)
                
                # Calculate percentiles
                sorted_durations = sorted(durations)
                p50 = sorted_durations[len(sorted_durations) // 2]
                p95_idx = int(len(sorted_durations) * 0.95)
                p95 = sorted_durations[p95_idx] if p95_idx < len(sorted_durations) else max_duration
            else:
                avg_duration = min_duration = max_duration = p50 = p95 = 0
            
            # Calculate average duration per endpoint
            for endpoint, stats in endpoint_stats.items():
                stats['avg_duration'] = stats['total_duration'] / stats['count']
            
            summary = {
                'time_period_hours': hours,
                'total_requests': len(perf_logs),
                'avg_duration_ms': round(avg_duration, 2),
                'min_duration_ms': round(min_duration, 2),
                'max_duration_ms': round(max_duration, 2),
                'p50_duration_ms': round(p50, 2),
                'p95_duration_ms': round(p95, 2),
                'endpoint_performance': {
                    endpoint: {
                        'count': stats['count'],
                        'avg_duration_ms': round(stats['avg_duration'], 2),
                        'min_duration_ms': round(stats['min_duration'], 2),
                        'max_duration_ms': round(stats['max_duration'], 2)
                    }
                    for endpoint, stats in endpoint_stats.items()
                },
                'status_code_distribution': status_codes,
                'health_score': self._calculate_health_score(avg_duration, status_codes)
            }
            
            # Cache the result
            self.metrics_cache[cache_key] = (time.time(), summary)
            
            return summary
            
        except Exception as e:
            current_app.logger.error(f"Could not generate performance summary: {e}")
            return {'error': 'Could not generate performance summary'}
    
    def _calculate_health_score(self, avg_duration: float, status_codes: Dict[int, int]) -> str:
        """Calculate overall application health score."""
        total_requests = sum(status_codes.values())
        error_requests = sum(count for status, count in status_codes.items() if status >= 400)
        
        error_rate = error_requests / total_requests if total_requests > 0 else 0
        
        # Health score based on response time and error rate
        if avg_duration < 100 and error_rate < 0.01:  # < 100ms, < 1% errors
            return 'Excellent'
        elif avg_duration < 200 and error_rate < 0.05:  # < 200ms, < 5% errors
            return 'Good'
        elif avg_duration < 500 and error_rate < 0.10:  # < 500ms, < 10% errors
            return 'Fair'
        else:
            return 'Poor'
    
    def get_slow_endpoints(self, hours: int = 24, limit: int = 10) -> List[Dict[str, any]]:
        """Get slowest endpoints in the last N hours."""
        try:
            summary = self.get_performance_summary(hours)
            endpoint_perf = summary.get('endpoint_performance', {})
            
            # Sort by average duration
            slow_endpoints = sorted(
                endpoint_perf.items(),
                key=lambda x: x[1]['avg_duration_ms'],
                reverse=True
            )[:limit]
            
            return [
                {
                    'endpoint': endpoint,
                    'avg_duration_ms': data['avg_duration_ms'],
                    'request_count': data['count'],
                    'max_duration_ms': data['max_duration_ms']
                }
                for endpoint, data in slow_endpoints
            ]
            
        except Exception as e:
            current_app.logger.error(f"Could not get slow endpoints: {e}")
            return []
    
    def check_performance_alerts(self, hours: int = 1) -> List[Dict[str, str]]:
        """Check for performance issues that need attention."""
        alerts = []
        
        try:
            summary = self.get_performance_summary(hours)
            
            # Check for high average response time
            avg_duration = summary.get('avg_duration_ms', 0)
            if avg_duration > 1000:  # > 1 second
                alerts.append({
                    'type': 'high_response_time',
                    'severity': 'critical',
                    'message': f'Average response time is {avg_duration:.0f}ms (> 1000ms threshold)'
                })
            elif avg_duration > 500:  # > 500ms
                alerts.append({
                    'type': 'elevated_response_time',
                    'severity': 'warning',
                    'message': f'Average response time is {avg_duration:.0f}ms (> 500ms threshold)'
                })
            
            # Check for high error rate
            status_codes = summary.get('status_code_distribution', {})
            total_requests = sum(status_codes.values())
            error_requests = sum(count for status, count in status_codes.items() if status >= 400)
            
            if total_requests > 0:
                error_rate = error_requests / total_requests
                if error_rate > 0.1:  # > 10% errors
                    alerts.append({
                        'type': 'high_error_rate',
                        'severity': 'critical',
                        'message': f'Error rate is {error_rate:.1%} (> 10% threshold)'
                    })
                elif error_rate > 0.05:  # > 5% errors
                    alerts.append({
                        'type': 'elevated_error_rate',
                        'severity': 'warning',
                        'message': f'Error rate is {error_rate:.1%} (> 5% threshold)'
                    })
            
            # Check for extremely slow endpoints
            slow_endpoints = self.get_slow_endpoints(hours, 3)
            for endpoint_data in slow_endpoints:
                if endpoint_data['avg_duration_ms'] > 2000:  # > 2 seconds
                    alerts.append({
                        'type': 'slow_endpoint',
                        'severity': 'warning',
                        'message': f"Endpoint {endpoint_data['endpoint']} averaging {endpoint_data['avg_duration_ms']:.0f}ms"
                    })
                    
        except Exception as e:
            current_app.logger.error(f"Could not check performance alerts: {e}")
            
        return alerts


def performance_monitor(endpoint_name: Optional[str] = None):
    """Decorator to monitor endpoint performance."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            start_time = time.time()
            endpoint = endpoint_name or f.__name__
            
            try:
                result = f(*args, **kwargs)
                status_code = getattr(result, 'status_code', 200) if hasattr(result, 'status_code') else 200
            except Exception as e:
                status_code = 500
                raise e
            finally:
                duration = time.time() - start_time
                
                # Track performance
                try:
                    analytics = PerformanceAnalytics()
                    analytics.track_request_performance(endpoint, duration, status_code)
                except:
                    pass  # Don't break the request if monitoring fails
            
            return result
        return decorated_function
    return decorator


# Global instance
performance_analytics = PerformanceAnalytics()
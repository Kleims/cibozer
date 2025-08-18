"""Performance optimization service for meal planning operations."""

import time
import hashlib
import json
from typing import Dict, List, Any, Optional, Tuple
from functools import lru_cache, wraps
from datetime import datetime, timedelta
import pickle

class PerformanceOptimizer:
    """Handles performance optimizations for meal planning operations."""
    
    def __init__(self, cache_ttl: int = 3600):
        """Initialize performance optimizer with cache settings.
        
        Args:
            cache_ttl: Cache time-to-live in seconds (default 1 hour)
        """
        self.cache_ttl = cache_ttl
        self._cache = {}
        self._cache_stats = {
            'hits': 0,
            'misses': 0,
            'evictions': 0
        }
        self._query_times = []
    
    def cache_key(self, *args, **kwargs) -> str:
        """Generate a cache key from function arguments."""
        key_data = {
            'args': args,
            'kwargs': kwargs
        }
        key_str = json.dumps(key_data, sort_keys=True, default=str)
        # Using SHA256 for cache keys (not for security, just for hashing)
        return hashlib.sha256(key_str.encode()).hexdigest()
    
    def timed_cache(self, func):
        """Decorator for caching function results with TTL."""
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key
            cache_key = self.cache_key(func.__name__, *args, **kwargs)
            
            # Check if cached result exists and is still valid
            if cache_key in self._cache:
                cached_data, cached_time = self._cache[cache_key]
                if time.time() - cached_time < self.cache_ttl:
                    self._cache_stats['hits'] += 1
                    return cached_data
                else:
                    # Cache expired, remove it
                    del self._cache[cache_key]
                    self._cache_stats['evictions'] += 1
            
            # Cache miss - execute function
            self._cache_stats['misses'] += 1
            start_time = time.time()
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            
            # Store in cache
            self._cache[cache_key] = (result, time.time())
            
            # Track query time
            self._query_times.append(execution_time)
            if len(self._query_times) > 100:
                self._query_times.pop(0)
            
            return result
        
        return wrapper
    
    def get_cache_stats(self) -> Dict[str, Any]:
        """Get cache performance statistics."""
        total_requests = self._cache_stats['hits'] + self._cache_stats['misses']
        hit_rate = (self._cache_stats['hits'] / total_requests * 100) if total_requests > 0 else 0
        
        avg_query_time = sum(self._query_times) / len(self._query_times) if self._query_times else 0
        
        return {
            'cache_hits': self._cache_stats['hits'],
            'cache_misses': self._cache_stats['misses'],
            'cache_evictions': self._cache_stats['evictions'],
            'hit_rate': f"{hit_rate:.2f}%",
            'cache_size': len(self._cache),
            'avg_query_time': f"{avg_query_time:.3f}s",
            'total_requests': total_requests
        }
    
    def clear_cache(self):
        """Clear all cached data."""
        self._cache.clear()
        self._cache_stats['evictions'] += len(self._cache)


class MealFilterOptimizer:
    """Optimized meal filtering with indexing and caching."""
    
    def __init__(self):
        """Initialize meal filter optimizer."""
        self._meal_index = {}
        self._cuisine_index = {}
        self._diet_index = {}
        self._tag_index = {}
        self._prep_time_index = {}
        self._last_index_update = None
        self.perf_optimizer = PerformanceOptimizer()
    
    def build_indexes(self, meal_templates: Dict[str, Dict]):
        """Build optimized indexes for meal filtering.
        
        Args:
            meal_templates: Dictionary of meal templates
        """
        start_time = time.time()
        
        # Clear existing indexes
        self._meal_index.clear()
        self._cuisine_index.clear()
        self._diet_index.clear()
        self._tag_index.clear()
        self._prep_time_index.clear()
        
        # Build indexes
        for meal_id, meal_data in meal_templates.items():
            # Store in main index
            self._meal_index[meal_id] = meal_data
            
            # Index by cuisine
            cuisine = meal_data.get('cuisine', 'unknown')
            if cuisine not in self._cuisine_index:
                self._cuisine_index[cuisine] = []
            self._cuisine_index[cuisine].append(meal_id)
            
            # Index by diet types
            diet_types = meal_data.get('diet_types', [])
            for diet in diet_types:
                if diet not in self._diet_index:
                    self._diet_index[diet] = []
                self._diet_index[diet].append(meal_id)
            
            # Index by tags
            tags = meal_data.get('tags', [])
            for tag in tags:
                if tag not in self._tag_index:
                    self._tag_index[tag] = []
                self._tag_index[tag].append(meal_id)
            
            # Index by prep time ranges
            prep_time = meal_data.get('prep_time', 0)
            if prep_time <= 15:
                time_range = 'quick'
            elif prep_time <= 30:
                time_range = 'medium'
            elif prep_time <= 60:
                time_range = 'long'
            else:
                time_range = 'elaborate'
            
            if time_range not in self._prep_time_index:
                self._prep_time_index[time_range] = []
            self._prep_time_index[time_range].append(meal_id)
        
        self._last_index_update = time.time()
        build_time = time.time() - start_time
        
        return {
            'total_meals': len(self._meal_index),
            'cuisines_indexed': len(self._cuisine_index),
            'diets_indexed': len(self._diet_index),
            'tags_indexed': len(self._tag_index),
            'build_time': f"{build_time:.3f}s"
        }
    
    @lru_cache(maxsize=128)
    def filter_by_diet(self, diet_type: str) -> List[str]:
        """Get meal IDs for a specific diet type (cached).
        
        Args:
            diet_type: Diet type to filter by
            
        Returns:
            List of meal IDs
        """
        return self._diet_index.get(diet_type, [])
    
    @lru_cache(maxsize=128)
    def filter_by_cuisine(self, cuisine: str) -> List[str]:
        """Get meal IDs for a specific cuisine (cached).
        
        Args:
            cuisine: Cuisine type to filter by
            
        Returns:
            List of meal IDs
        """
        return self._cuisine_index.get(cuisine, [])
    
    @lru_cache(maxsize=256)
    def filter_by_tags(self, *tags) -> List[str]:
        """Get meal IDs that have all specified tags (cached).
        
        Args:
            tags: Tags to filter by
            
        Returns:
            List of meal IDs
        """
        if not tags:
            return list(self._meal_index.keys())
        
        # Find meals with all tags
        result_sets = []
        for tag in tags:
            if tag in self._tag_index:
                result_sets.append(set(self._tag_index[tag]))
        
        if not result_sets:
            return []
        
        # Return intersection of all sets
        return list(set.intersection(*result_sets))
    
    def filter_by_prep_time(self, max_time: int) -> List[str]:
        """Get meal IDs with prep time under limit.
        
        Args:
            max_time: Maximum prep time in minutes
            
        Returns:
            List of meal IDs
        """
        result = []
        
        # Determine which time ranges to include
        if max_time <= 15:
            result.extend(self._prep_time_index.get('quick', []))
        elif max_time <= 30:
            result.extend(self._prep_time_index.get('quick', []))
            result.extend(self._prep_time_index.get('medium', []))
        elif max_time <= 60:
            result.extend(self._prep_time_index.get('quick', []))
            result.extend(self._prep_time_index.get('medium', []))
            result.extend(self._prep_time_index.get('long', []))
        else:
            # Include all
            for time_range in self._prep_time_index:
                result.extend(self._prep_time_index[time_range])
        
        return result
    
    def optimized_filter(self, filters: Dict[str, Any]) -> List[Dict]:
        """Perform optimized filtering with multiple criteria.
        
        Args:
            filters: Dictionary of filter criteria
            
        Returns:
            List of filtered meal data
        """
        start_time = time.time()
        
        # Start with all meals
        candidate_ids = set(self._meal_index.keys())
        
        # Apply diet filter if specified
        if 'diet_type' in filters:
            diet_meals = set(self.filter_by_diet(filters['diet_type']))
            candidate_ids &= diet_meals
        
        # Apply cuisine filter if specified
        if 'cuisine' in filters:
            cuisine_meals = set(self.filter_by_cuisine(filters['cuisine']))
            candidate_ids &= cuisine_meals
        
        # Apply tag filters if specified
        if 'tags' in filters:
            tag_meals = set(self.filter_by_tags(*filters['tags']))
            candidate_ids &= tag_meals
        
        # Apply prep time filter if specified
        if 'max_prep_time' in filters:
            time_meals = set(self.filter_by_prep_time(filters['max_prep_time']))
            candidate_ids &= time_meals
        
        # Get full meal data for candidates
        results = [self._meal_index[meal_id] for meal_id in candidate_ids]
        
        filter_time = time.time() - start_time
        
        return results
    
    def get_index_stats(self) -> Dict[str, Any]:
        """Get indexing statistics."""
        return {
            'total_meals': len(self._meal_index),
            'cuisines': list(self._cuisine_index.keys()),
            'diets': list(self._diet_index.keys()),
            'tags': list(self._tag_index.keys())[:20],  # Top 20 tags
            'prep_time_ranges': list(self._prep_time_index.keys()),
            'last_update': self._last_index_update
        }


class DatabaseQueryOptimizer:
    """Optimize database queries for meal planning."""
    
    @staticmethod
    def optimize_meal_plan_query(user_id: int, limit: int = 10) -> tuple:
        """Generate optimized query for fetching user meal plans.
        
        Args:
            user_id: User ID to fetch plans for
            limit: Maximum number of plans to fetch
            
        Returns:
            Tuple of (query string, parameters dict) for safe execution
        """
        query = """
        SELECT 
            id, 
            user_id, 
            name, 
            created_at,
            diet_type,
            calories,
            days
        FROM saved_meal_plans
        WHERE user_id = :user_id
        ORDER BY created_at DESC
        LIMIT :limit
        """
        params = {"user_id": user_id, "limit": limit}
        return query, params
    
    @staticmethod
    def optimize_user_preferences_query(user_id: int) -> tuple:
        """Generate optimized query for user preferences.
        
        Args:
            user_id: User ID to fetch preferences for
            
        Returns:
            Tuple of (query string, parameters dict) for safe execution
        """
        query = """
        SELECT 
            preferences_json,
            updated_at
        FROM user_preferences
        WHERE user_id = :user_id
        ORDER BY updated_at DESC
        LIMIT 1
        """
        params = {"user_id": user_id}
        return query, params
    
    @staticmethod
    def batch_fetch_meals(meal_ids: List[str]) -> tuple:
        """Generate optimized batch fetch query for meals.
        
        Args:
            meal_ids: List of meal IDs to fetch
            
        Returns:
            Tuple of (query string, parameters list) for safe execution
        """
        # Create parameterized placeholders
        placeholders = ','.join([':id{}'.format(i) for i in range(len(meal_ids))])
        query = f"""
        SELECT 
            meal_id,
            meal_data
        FROM meal_templates
        WHERE meal_id IN ({placeholders})
        """
        # Create parameters dict
        params = {f'id{i}': meal_id for i, meal_id in enumerate(meal_ids)}
        return query, params


# Global instance for use across the application
performance_optimizer = PerformanceOptimizer()
meal_filter_optimizer = MealFilterOptimizer()
db_query_optimizer = DatabaseQueryOptimizer()
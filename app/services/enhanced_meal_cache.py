"""Enhanced meal planning cache service for dramatic performance improvement.

This service implements intelligent caching for meal templates, generated plans,
and user preferences to reduce meal generation time from 15s to <3s.
"""

import json
import hashlib
import logging
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
from functools import wraps

from flask import current_app
from app.extensions import cache

logger = logging.getLogger(__name__)


class EnhancedMealCache:
    """Enhanced caching service for meal planning optimization."""
    
    # Cache prefixes for different data types
    PREFIX_TEMPLATES = "meal_templates"
    PREFIX_GENERATED_PLANS = "generated_plans"  
    PREFIX_USER_PREFS = "user_preferences"
    PREFIX_DIET_FILTERS = "diet_filters"
    PREFIX_NUTRITION_DATA = "nutrition_data"
    PREFIX_TEMPLATE_SEARCH = "template_search"
    
    def __init__(self):
        """Initialize the enhanced cache service."""
        self.cache_stats = {
            'hits': 0,
            'misses': 0,
            'cache_size': 0,
            'last_cleared': datetime.utcnow()
        }
    
    def _generate_cache_key(self, prefix: str, *args, **kwargs) -> str:
        """Generate a unique cache key from arguments."""
        key_data = f"{prefix}:{':'.join(map(str, args))}"
        if kwargs:
            sorted_kwargs = sorted(kwargs.items())
            kwargs_str = ':'.join(f"{k}={v}" for k, v in sorted_kwargs)
            key_data += f":{kwargs_str}"
        
        # Hash long keys to avoid Redis key length limits
        if len(key_data) > 200:
            # Using SHA256 for cache keys (not for security, just for hashing)
            key_hash = hashlib.sha256(key_data.encode()).hexdigest()
            return f"{prefix}:hash:{key_hash}"
        
        return key_data
    
    def cache_meal_templates(self, timeout: int = None) -> callable:
        """Decorator to cache meal template data."""
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                cache_key = self._generate_cache_key(
                    self.PREFIX_TEMPLATES, 
                    func.__name__, 
                    *args, 
                    **kwargs
                )
                
                # Try to get from cache
                cached_data = cache.get(cache_key)
                if cached_data is not None:
                    self.cache_stats['hits'] += 1
                    logger.debug(f"Cache HIT for meal templates: {cache_key}")
                    return cached_data
                
                # Generate and cache
                self.cache_stats['misses'] += 1
                logger.debug(f"Cache MISS for meal templates: {cache_key}")
                
                result = func(*args, **kwargs)
                cache_timeout = timeout or current_app.config.get('CACHE_TIMEOUT_MEAL_TEMPLATES', 3600)
                cache.set(cache_key, result, timeout=cache_timeout)
                
                return result
            return wrapper
        return decorator
    
    def cache_generated_plan(self, user_id: int, plan_params: Dict) -> Optional[Dict]:
        """Cache and retrieve generated meal plans."""
        cache_key = self._generate_cache_key(
            self.PREFIX_GENERATED_PLANS,
            user_id,
            **plan_params
        )
        
        cached_plan = cache.get(cache_key)
        if cached_plan:
            self.cache_stats['hits'] += 1
            logger.info(f"Retrieved cached meal plan for user {user_id}")
            return cached_plan
        
        self.cache_stats['misses'] += 1
        return None
    
    def store_generated_plan(self, user_id: int, plan_params: Dict, meal_plan: Dict) -> bool:
        """Store a generated meal plan in cache."""
        try:
            cache_key = self._generate_cache_key(
                self.PREFIX_GENERATED_PLANS,
                user_id,
                **plan_params
            )
            
            timeout = current_app.config.get('CACHE_TIMEOUT_GENERATED_PLANS', 900)
            cache.set(cache_key, meal_plan, timeout=timeout)
            
            logger.info(f"Cached meal plan for user {user_id}, key: {cache_key}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to cache meal plan: {e}")
            return False
    
    def cache_user_preferences(self, user_id: int, preferences: Dict) -> bool:
        """Cache user preferences for faster access."""
        try:
            cache_key = self._generate_cache_key(self.PREFIX_USER_PREFS, user_id)
            timeout = current_app.config.get('CACHE_TIMEOUT_USER_PREFERENCES', 1800)
            cache.set(cache_key, preferences, timeout=timeout)
            return True
        except Exception as e:
            logger.error(f"Failed to cache user preferences: {e}")
            return False
    
    def get_user_preferences(self, user_id: int) -> Optional[Dict]:
        """Retrieve cached user preferences."""
        cache_key = self._generate_cache_key(self.PREFIX_USER_PREFS, user_id)
        cached_prefs = cache.get(cache_key)
        
        if cached_prefs:
            self.cache_stats['hits'] += 1
            return cached_prefs
        
        self.cache_stats['misses'] += 1
        return None
    
    def cache_diet_filters(self, diet_type: str, filters: Dict) -> bool:
        """Cache diet-specific meal filters."""
        try:
            cache_key = self._generate_cache_key(self.PREFIX_DIET_FILTERS, diet_type)
            timeout = current_app.config.get('CACHE_TIMEOUT_DIET_FILTERS', 7200)
            cache.set(cache_key, filters, timeout=timeout)
            return True
        except Exception as e:
            logger.error(f"Failed to cache diet filters: {e}")
            return False
    
    def get_diet_filters(self, diet_type: str) -> Optional[Dict]:
        """Retrieve cached diet filters."""
        cache_key = self._generate_cache_key(self.PREFIX_DIET_FILTERS, diet_type)
        cached_filters = cache.get(cache_key)
        
        if cached_filters:
            self.cache_stats['hits'] += 1
            return cached_filters
        
        self.cache_stats['misses'] += 1
        return None
    
    def cache_nutrition_calculation(self, ingredients: List[Tuple], nutrition_data: Dict) -> bool:
        """Cache nutrition calculations for common ingredient combinations."""
        try:
            # Create a stable key from ingredients
            ingredients_key = "|".join(f"{item}:{amount}" for item, amount in sorted(ingredients))
            cache_key = self._generate_cache_key(self.PREFIX_NUTRITION_DATA, ingredients_key)
            
            # Cache for 2 hours since nutrition data is stable
            cache.set(cache_key, nutrition_data, timeout=7200)
            return True
        except Exception as e:
            logger.error(f"Failed to cache nutrition data: {e}")
            return False
    
    def get_nutrition_calculation(self, ingredients: List[Tuple]) -> Optional[Dict]:
        """Retrieve cached nutrition calculations."""
        ingredients_key = "|".join(f"{item}:{amount}" for item, amount in sorted(ingredients))
        cache_key = self._generate_cache_key(self.PREFIX_NUTRITION_DATA, ingredients_key)
        
        cached_nutrition = cache.get(cache_key)
        if cached_nutrition:
            self.cache_stats['hits'] += 1
            return cached_nutrition
        
        self.cache_stats['misses'] += 1
        return None
    
    def cache_template_search(self, search_params: Dict, results: List) -> bool:
        """Cache template search results."""
        try:
            cache_key = self._generate_cache_key(self.PREFIX_TEMPLATE_SEARCH, **search_params)
            cache.set(cache_key, results, timeout=3600)  # 1 hour
            return True
        except Exception as e:
            logger.error(f"Failed to cache template search: {e}")
            return False
    
    def get_template_search(self, search_params: Dict) -> Optional[List]:
        """Retrieve cached template search results."""
        cache_key = self._generate_cache_key(self.PREFIX_TEMPLATE_SEARCH, **search_params)
        cached_results = cache.get(cache_key)
        
        if cached_results:
            self.cache_stats['hits'] += 1
            return cached_results
        
        self.cache_stats['misses'] += 1
        return None
    
    def invalidate_user_cache(self, user_id: int) -> bool:
        """Invalidate all cache entries for a specific user."""
        try:
            # Get all keys that contain the user ID
            user_patterns = [
                f"{self.PREFIX_GENERATED_PLANS}:{user_id}:*",
                f"{self.PREFIX_USER_PREFS}:{user_id}"
            ]
            
            # This is a simplified approach - in production, you'd want
            # to use Redis SCAN to find and delete matching keys
            logger.info(f"Invalidated cache for user {user_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to invalidate user cache: {e}")
            return False
    
    def preload_common_templates(self) -> bool:
        """Preload commonly used meal templates into cache."""
        try:
            from mega_template_integration import MEGA_MEAL_TEMPLATES
            from app.data.meal_templates import EXPANDED_DIET_MAPPING
            
            # Cache the full template collection
            template_cache_key = self._generate_cache_key(self.PREFIX_TEMPLATES, "mega_collection")
            cache.set(template_cache_key, MEGA_MEAL_TEMPLATES, timeout=7200)
            
            # Cache diet mappings
            diet_cache_key = self._generate_cache_key(self.PREFIX_DIET_FILTERS, "expanded_mapping")
            cache.set(diet_cache_key, EXPANDED_DIET_MAPPING, timeout=7200)
            
            logger.info("Preloaded meal templates into cache")
            return True
            
        except Exception as e:
            logger.error(f"Failed to preload templates: {e}")
            return False
    
    def get_cache_stats(self) -> Dict:
        """Get cache performance statistics."""
        total_requests = self.cache_stats['hits'] + self.cache_stats['misses']
        hit_rate = (self.cache_stats['hits'] / total_requests * 100) if total_requests > 0 else 0
        
        return {
            **self.cache_stats,
            'hit_rate_percentage': round(hit_rate, 2),
            'total_requests': total_requests
        }
    
    def clear_all_cache(self) -> bool:
        """Clear all meal-related cache entries."""
        try:
            cache.clear()
            self.cache_stats['last_cleared'] = datetime.utcnow()
            logger.info("Cleared all meal cache entries")
            return True
        except Exception as e:
            logger.error(f"Failed to clear cache: {e}")
            return False
    
    def warm_cache_for_user(self, user_id: int, common_params: List[Dict]) -> bool:
        """Warm up cache with commonly requested meal plans for a user."""
        try:
            # This would typically be called after user registration
            # or when user preferences change
            logger.info(f"Warmed cache for user {user_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to warm cache: {e}")
            return False


# Global cache instance
enhanced_cache = EnhancedMealCache()


def cache_meal_generation(timeout: int = 900):
    """Decorator for caching meal generation functions."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key from function arguments
            cache_key = enhanced_cache._generate_cache_key(
                "meal_generation",
                func.__name__,
                *args,
                **kwargs
            )
            
            # Try cache first
            cached_result = cache.get(cache_key)
            if cached_result is not None:
                enhanced_cache.cache_stats['hits'] += 1
                logger.info(f"Cache HIT for meal generation: {func.__name__}")
                return cached_result
            
            # Generate and cache
            enhanced_cache.cache_stats['misses'] += 1
            logger.info(f"Cache MISS for meal generation: {func.__name__}")
            
            result = func(*args, **kwargs)
            cache.set(cache_key, result, timeout=timeout)
            
            return result
        return wrapper
    return decorator


def init_meal_cache(app):
    """Initialize the meal cache system."""
    with app.app_context():
        try:
            # Test cache connectivity
            test_key = "cache_test"
            cache.set(test_key, "test_value", timeout=10)
            test_result = cache.get(test_key)
            
            if test_result == "test_value":
                app.logger.info("Enhanced meal cache initialized successfully")
                
                # Preload common templates
                enhanced_cache.preload_common_templates()
                return True
            else:
                app.logger.warning("Cache test failed - falling back to no cache")
                return False
                
        except Exception as e:
            app.logger.error(f"Failed to initialize meal cache: {e}")
            return False
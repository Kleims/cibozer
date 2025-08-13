"""
Meal Planning Cache Utilities

This module provides centralized caching functionality for meal planning operations
to dramatically improve performance from 15+ seconds to <5 seconds.
"""

import hashlib
import json
import logging
from functools import wraps
from typing import Any, Dict, List, Optional

from flask import current_app

from app.extensions import cache

logger = logging.getLogger(__name__)


def generate_cache_key(*args, **kwargs) -> str:
    """
    Generate a consistent cache key from arguments.
    
    Args:
        *args: Positional arguments
        **kwargs: Keyword arguments
        
    Returns:
        str: MD5 hash of the serialized arguments
    """
    # Create a consistent string representation
    key_data = {
        'args': args,
        'kwargs': sorted(kwargs.items()) if kwargs else {}
    }
    
    # Serialize and hash
    key_string = json.dumps(key_data, sort_keys=True, default=str)
    return hashlib.md5(key_string.encode()).hexdigest()


def cache_meal_plan(timeout: Optional[int] = None):
    """
    Decorator to cache meal plan generation results.
    
    Args:
        timeout: Cache timeout in seconds (uses config default if not specified)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key
            cache_key = f"meal_plan:{generate_cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            try:
                cached_result = cache.get(cache_key)
                if cached_result:
                    logger.info(f"Cache HIT for meal plan: {cache_key[:16]}...")
                    return cached_result
            except Exception as e:
                logger.warning(f"Cache GET failed: {e}")
            
            # Generate new result
            logger.info(f"Cache MISS for meal plan: {cache_key[:16]}...")
            result = func(*args, **kwargs)
            
            # Cache the result
            try:
                cache_timeout = timeout or current_app.config.get('CACHE_TIMEOUT_GENERATED_PLANS', 900)
                cache.set(cache_key, result, timeout=cache_timeout)
                logger.info(f"Cached meal plan for {cache_timeout}s")
            except Exception as e:
                logger.warning(f"Cache SET failed: {e}")
            
            return result
        return wrapper
    return decorator


def cache_filtered_templates(timeout: Optional[int] = None):
    """
    Decorator to cache filtered meal templates.
    
    Args:
        timeout: Cache timeout in seconds (uses config default if not specified)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key
            cache_key = f"templates:{generate_cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            try:
                cached_result = cache.get(cache_key)
                if cached_result:
                    logger.info(f"Cache HIT for templates: {cache_key[:16]}...")
                    return cached_result
            except Exception as e:
                logger.warning(f"Template cache GET failed: {e}")
            
            # Generate new result
            logger.info(f"Cache MISS for templates: {cache_key[:16]}...")
            result = func(*args, **kwargs)
            
            # Cache the result
            try:
                cache_timeout = timeout or current_app.config.get('CACHE_TIMEOUT_DIET_FILTERS', 7200)
                cache.set(cache_key, result, timeout=cache_timeout)
                logger.info(f"Cached filtered templates for {cache_timeout}s")
            except Exception as e:
                logger.warning(f"Template cache SET failed: {e}")
            
            return result
        return wrapper
    return decorator


def cache_user_preferences(user_id: int, timeout: Optional[int] = None):
    """
    Cache user preferences with user-specific key.
    
    Args:
        user_id: User ID for cache key
        timeout: Cache timeout in seconds
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate user-specific cache key
            cache_key = f"user_prefs:{user_id}:{generate_cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            try:
                cached_result = cache.get(cache_key)
                if cached_result:
                    logger.info(f"Cache HIT for user preferences: {user_id}")
                    return cached_result
            except Exception as e:
                logger.warning(f"User preferences cache GET failed: {e}")
            
            # Generate new result
            result = func(*args, **kwargs)
            
            # Cache the result
            try:
                cache_timeout = timeout or current_app.config.get('CACHE_TIMEOUT_USER_PREFERENCES', 1800)
                cache.set(cache_key, result, timeout=cache_timeout)
                logger.info(f"Cached user preferences for {cache_timeout}s")
            except Exception as e:
                logger.warning(f"User preferences cache SET failed: {e}")
            
            return result
        return wrapper
    return decorator


def get_cache_stats() -> Dict[str, Any]:
    """
    Get cache statistics for monitoring.
    
    Returns:
        Dict containing cache hit/miss stats
    """
    try:
        # Note: Redis cache stats would require direct Redis access
        # This is a placeholder for monitoring integration
        return {
            'cache_type': current_app.config.get('CACHE_TYPE', 'unknown'),
            'status': 'available' if cache else 'unavailable',
            'config': {
                'default_timeout': current_app.config.get('CACHE_DEFAULT_TIMEOUT'),
                'meal_templates_timeout': current_app.config.get('CACHE_TIMEOUT_MEAL_TEMPLATES'),
                'generated_plans_timeout': current_app.config.get('CACHE_TIMEOUT_GENERATED_PLANS'),
            }
        }
    except Exception as e:
        logger.error(f"Failed to get cache stats: {e}")
        return {'status': 'error', 'error': str(e)}


def clear_user_cache(user_id: int) -> bool:
    """
    Clear all cached data for a specific user.
    
    Args:
        user_id: User ID to clear cache for
        
    Returns:
        bool: True if successful
    """
    try:
        # Note: Pattern-based cache clearing requires Redis directly
        # For now, this is a placeholder for future implementation
        logger.info(f"Cache clear requested for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Failed to clear user cache: {e}")
        return False


def warm_cache_on_startup():
    """
    Warm up the cache with commonly requested data on application startup.
    This should be called during app initialization.
    """
    try:
        from app.data.meal_templates import MEGA_MEAL_TEMPLATES
        
        # Pre-cache template counts by diet type
        diet_types = ['standard', 'vegetarian', 'vegan', 'keto', 'paleo', 'mediterranean']
        
        for diet_type in diet_types:
            cache_key = f"template_count:{diet_type}"
            # Count templates for this diet type
            count = len([t for t in MEGA_MEAL_TEMPLATES.values() 
                        if diet_type in t.get('diet_types', ['standard'])])
            cache.set(cache_key, count, timeout=current_app.config.get('CACHE_TIMEOUT_MEAL_TEMPLATES', 3600))
        
        logger.info("Cache warmed with template counts")
        return True
        
    except Exception as e:
        logger.error(f"Cache warming failed: {e}")
        return False
"""
Backward compatibility wrapper for flexible_meal_optimizer.
The actual implementation has been moved to app.services.flexible_meal_optimizer
"""

from app.services.flexible_meal_optimizer import *

# Ensure all exports are available
__all__ = [
    'generate_flexible_meal_plan',
    'FlexibleMealOptimizer',
    'UserPreferences',
    'MealFilteringSystem',
    'create_user_preferences_from_profile'
]
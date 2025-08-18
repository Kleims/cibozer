"""
Backward compatibility wrapper for user_preferences_system.
The actual implementation has been moved to app.services.user_preferences_system
"""

from app.services.user_preferences_system import *

# Ensure all exports are available
__all__ = [
    'UserPreferences',
    'MealFilteringSystem', 
    'create_user_preferences_from_profile',
    'USER_PREFERENCE_PROFILES'
]
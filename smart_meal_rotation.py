"""
Backward compatibility wrapper for smart_meal_rotation.
The actual implementation has been moved to app.services.smart_meal_rotation
"""

from app.services.smart_meal_rotation import *

# Ensure all exports are available
__all__ = [
    'SmartMealRotationSystem'
]
"""
Backward compatibility wrapper for nutrition_data_enhanced.
The actual implementation has been moved to app.data.nutrition_data_enhanced
"""

from app.data.nutrition_data_enhanced import *

# Ensure all exports are available
__all__ = [
    'calculate_meal_nutrition',
    'validate_daily_nutrition',
    'ENHANCED_NUTRITION_DATABASE'
]
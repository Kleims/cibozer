"""Root-level meal optimizer for backward compatibility."""

from app.services.meal_optimizer import MealOptimizer
from app.services.meal_planning import MealPlanningService
from app.services.meal_planning.meal_planning_service import MealPlanRequest

# Create a global instance for backward compatibility
_optimizer = MealOptimizer()
_planning_service = MealPlanningService()


def optimize_meal_plan(target_calories, diet_type="standard", days=1, **kwargs):
    """
    Legacy function for optimizing meal plans.
    
    Args:
        target_calories (int): Target daily calories
        diet_type (str): Diet type (standard, vegetarian, vegan, etc.)
        days (int): Number of days to plan
        **kwargs: Additional parameters
        
    Returns:
        dict: Optimized meal plan
    """
    return _optimizer.generate_meal_plan(
        target_calories=target_calories,
        diet_type=diet_type,
        days=days,
        **kwargs
    )


def generate_meal_plan(*args, **kwargs):
    """Alias for optimize_meal_plan."""
    return optimize_meal_plan(*args, **kwargs)


def generate_enhanced_meal_plan(target_calories, diet_type="standard", days=1, **kwargs):
    """
    Enhanced meal plan generation using the new consolidated service.
    
    Args:
        target_calories (int): Target daily calories
        diet_type (str): Diet type (standard, vegetarian, vegan, etc.)
        days (int): Number of days to plan
        **kwargs: Additional parameters including user_preferences
        
    Returns:
        dict: Enhanced meal plan with detailed nutrition and instructions
    """
    request = MealPlanRequest(
        target_calories=target_calories,
        diet_type=diet_type,
        days=days,
        **kwargs
    )
    
    response = _planning_service.generate_meal_plan(request)
    
    if response.success:
        return response.meal_plan
    else:
        # Fallback to legacy optimizer
        return optimize_meal_plan(target_calories, diet_type, days, **kwargs)


# Create alias for backward compatibility
MealPlanOptimizer = MealOptimizer

# Export the optimizer class for direct use
__all__ = [
    'optimize_meal_plan', 
    'generate_meal_plan', 
    'generate_enhanced_meal_plan',
    'MealOptimizer', 
    'MealPlanOptimizer'
]
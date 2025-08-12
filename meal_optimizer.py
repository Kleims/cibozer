"""Root-level meal optimizer for backward compatibility."""

from app.services.meal_optimizer import MealOptimizer

# Create a global instance for backward compatibility
_optimizer = MealOptimizer()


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


# Create alias for backward compatibility
MealPlanOptimizer = MealOptimizer

# Export the optimizer class for direct use
__all__ = ['optimize_meal_plan', 'generate_meal_plan', 'MealOptimizer', 'MealPlanOptimizer']
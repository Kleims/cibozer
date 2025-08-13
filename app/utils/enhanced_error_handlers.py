"""
Comprehensive Error Handling for Meal Planning
Sprint 1: Performance Foundation - Error Handling & Validation
"""

import logging
from datetime import datetime
from functools import wraps
from typing import Any, Dict, Optional

from flask import jsonify, request
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)


class MealPlanningError(Exception):
    """Base exception for meal planning errors."""
    
    def __init__(self, message: str, error_code: str = "MEAL_PLANNING_ERROR", 
                 user_message: Optional[str] = None, status_code: int = 500):
        self.message = message
        self.error_code = error_code
        self.user_message = user_message or "An error occurred while generating your meal plan"
        self.status_code = status_code
        super().__init__(self.message)


class ValidationError(MealPlanningError):
    """Validation errors for user input."""
    
    def __init__(self, message: str, field: Optional[str] = None, 
                 user_message: Optional[str] = None):
        self.field = field
        super().__init__(
            message=message,
            error_code="VALIDATION_ERROR",
            user_message=user_message or f"Invalid input: {message}",
            status_code=400
        )


def validate_meal_plan_request(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Comprehensive validation for meal plan requests.
    
    Args:
        data: Request data dictionary
        
    Returns:
        Validated and cleaned data
        
    Raises:
        ValidationError: If validation fails
    """
    validated = {}
    errors = []
    
    # Required fields
    required_fields = {
        'calories': int,
        'diet_type': str,
        'meals_per_day': int
    }
    
    for field, field_type in required_fields.items():
        if field not in data:
            errors.append(f"Missing required field: {field}")
            continue
            
        try:
            validated[field] = field_type(data[field])
        except (ValueError, TypeError):
            errors.append(f"Invalid {field}: must be {field_type.__name__}")
    
    if errors:
        raise ValidationError("; ".join(errors))
    
    # Validate calories
    calories = validated.get('calories', 0)
    if calories < 800 or calories > 6000:
        raise ValidationError(
            "Calories must be between 800 and 6000",
            field="calories",
            user_message="Please enter a realistic calorie target between 800 and 6000 calories per day"
        )
    
    # Validate diet type
    valid_diets = ['standard', 'vegetarian', 'vegan', 'keto', 'paleo', 'mediterranean', 'pescatarian']
    if validated.get('diet_type') not in valid_diets:
        raise ValidationError(
            f"Invalid diet type. Must be one of: {', '.join(valid_diets)}",
            field="diet_type",
            user_message="Please select a valid diet type"
        )
    
    # Validate meals per day
    meals_per_day = validated.get('meals_per_day', 0)
    if meals_per_day < 1 or meals_per_day > 6:
        raise ValidationError(
            "Meals per day must be between 1 and 6",
            field="meals_per_day",
            user_message="Please select between 1 and 6 meals per day"
        )
    
    # Optional fields
    days = data.get('days', 1)
    try:
        validated['days'] = int(days)
        if validated['days'] < 1 or validated['days'] > 30:
            raise ValidationError(
                "Days must be between 1 and 30",
                field="days",
                user_message="Please select between 1 and 30 days"
            )
    except (ValueError, TypeError):
        raise ValidationError("Invalid days value", field="days")
    
    # Handle restrictions
    restrictions = data.get('restrictions', [])
    if isinstance(restrictions, str):
        restrictions = [restrictions]
    elif not isinstance(restrictions, list):
        restrictions = []
    validated['restrictions'] = restrictions
    
    # Handle cuisine preference
    validated['cuisine_preference'] = data.get('cuisine_preference')
    validated['user_preferences'] = data.get('user_preferences', {})
    
    return validated


def handle_meal_planning_errors(func):
    """
    Decorator to handle meal planning errors consistently.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
            
        except ValidationError as e:
            logger.warning(f"Validation error in {func.__name__}: {e.message}")
            error_response = {
                'success': False,
                'error': e.user_message,
                'error_code': e.error_code,
                'details': {
                    'field': getattr(e, 'field', None),
                    'message': e.message
                }
            }
            return jsonify(error_response), e.status_code
            
        except SQLAlchemyError as e:
            logger.error(f"Database error in {func.__name__}: {str(e)}")
            error_response = {
                'success': False,
                'error': 'Database temporarily unavailable. Please try again.',
                'error_code': 'DATABASE_ERROR'
            }
            return jsonify(error_response), 503
            
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}", exc_info=True)
            error_response = {
                'success': False,
                'error': 'An unexpected error occurred. Please try again.',
                'error_code': 'INTERNAL_ERROR'
            }
            return jsonify(error_response), 500
    
    return wrapper
"""
Unified Meal Planning Service - consolidates all meal optimization functionality.

This service provides a clean, unified interface for all meal planning operations,
integrating the best features from the various optimizer implementations.
"""

import logging
import random
from typing import Any, Dict, List, Optional, Set
from dataclasses import dataclass
from datetime import datetime

from app.data.meal_templates import MEGA_MEAL_TEMPLATES, EXPANDED_DIET_MAPPING
from app.utils.meal_planning_cache import cache_meal_plan, cache_filtered_templates
from .template_manager import TemplateManager
from .preference_engine import PreferenceEngine

logger = logging.getLogger(__name__)


@dataclass
class MealPlanRequest:
    """Structured request for meal plan generation."""
    
    target_calories: int
    diet_type: str = "standard"
    days: int = 1
    meals_per_day: int = 3
    restrictions: List[str] = None
    cuisine_preference: Optional[str] = None
    user_preferences: Optional[Dict] = None
    avoid_recent_meals: bool = True


@dataclass
class MealPlanResponse:
    """Structured response for meal plan generation."""
    
    success: bool
    meal_plan: Dict[str, Any]
    message: str = ""
    warnings: List[str] = None
    nutritional_analysis: Optional[Dict] = None


class MealPlanningService:
    """
    Unified meal planning service that consolidates all meal optimization functionality.
    
    This service integrates:
    - Template-based meal generation from MEGA_MEAL_TEMPLATES
    - User preference filtering and customization
    - Nutritional optimization and analysis
    - Smart meal rotation to prevent repetition
    - Multiple diet type support
    """

    def __init__(self):
        """Initialize the meal planning service."""
        self.template_manager = TemplateManager(MEGA_MEAL_TEMPLATES)
        self.preference_engine = PreferenceEngine()
        self.recent_meals: Set[str] = set()
        self.meal_history: Dict[str, datetime] = {}
        
        logger.info("MealPlanningService initialized with %d templates", 
                   len(MEGA_MEAL_TEMPLATES))

    @cache_meal_plan()
    def generate_meal_plan(self, request: MealPlanRequest) -> MealPlanResponse:
        """
        Generate a comprehensive meal plan based on the request.
        
        Args:
            request: MealPlanRequest containing all parameters
            
        Returns:
            MealPlanResponse with the generated meal plan or error information
        """
        try:
            # Validate request
            validation_result = self._validate_request(request)
            if not validation_result.success:
                return validation_result

            # Apply user preferences to filter available templates
            filtered_templates = self.preference_engine.filter_templates(
                templates=self.template_manager.get_templates_for_diet(request.diet_type),
                preferences=request.user_preferences or {},
                restrictions=request.restrictions or []
            )

            if not filtered_templates:
                return MealPlanResponse(
                    success=False,
                    meal_plan={},
                    message="No suitable meals found for the given preferences and restrictions"
                )

            # Generate the meal plan
            meal_plan = self._generate_optimized_plan(request, filtered_templates)
            
            # Perform nutritional analysis
            nutritional_analysis = self._analyze_nutrition(meal_plan, request.target_calories)
            
            # Generate warnings if needed
            warnings = self._generate_warnings(nutritional_analysis, request)

            return MealPlanResponse(
                success=True,
                meal_plan=meal_plan,
                nutritional_analysis=nutritional_analysis,
                warnings=warnings,
                message="Meal plan generated successfully"
            )

        except Exception as e:
            logger.error("Error generating meal plan: %s", str(e), exc_info=True)
            return MealPlanResponse(
                success=False,
                meal_plan={},
                message=f"Error generating meal plan: {str(e)}"
            )

    def _validate_request(self, request: MealPlanRequest) -> MealPlanResponse:
        """Validate the meal plan request."""
        if request.target_calories < 1200 or request.target_calories > 5000:
            return MealPlanResponse(
                success=False,
                meal_plan={},
                message="Target calories must be between 1200 and 5000"
            )
        
        if request.days < 1 or request.days > 30:
            return MealPlanResponse(
                success=False,
                meal_plan={},
                message="Days must be between 1 and 30"
            )
        
        if request.meals_per_day < 1 or request.meals_per_day > 6:
            return MealPlanResponse(
                success=False,
                meal_plan={},
                message="Meals per day must be between 1 and 6"
            )
        
        valid_diets = list(EXPANDED_DIET_MAPPING.keys())
        if request.diet_type not in valid_diets:
            return MealPlanResponse(
                success=False,
                meal_plan={},
                message=f"Invalid diet type. Must be one of: {', '.join(valid_diets)}"
            )

        return MealPlanResponse(success=True, meal_plan={})

    def _generate_optimized_plan(self, request: MealPlanRequest, 
                               filtered_templates: Dict[str, Any]) -> Dict[str, Any]:
        """Generate the optimized meal plan."""
        calories_per_meal = request.target_calories // request.meals_per_day
        
        meal_plan = {
            "days": [],
            "total_calories": 0,
            "diet_type": request.diet_type,
            "summary": {},
            "meta": {
                "generated_at": datetime.utcnow().isoformat(),
                "target_calories": request.target_calories,
                "actual_calories": 0,
                "template_count": len(filtered_templates)
            }
        }

        meal_types = ["breakfast", "lunch", "dinner", "snack"][:request.meals_per_day]
        
        for day in range(1, request.days + 1):
            day_plan = self._generate_single_day(
                day, meal_types, calories_per_meal, filtered_templates, request
            )
            meal_plan["days"].append(day_plan)
            meal_plan["total_calories"] += day_plan["total_calories"]

        meal_plan["meta"]["actual_calories"] = meal_plan["total_calories"]
        meal_plan["summary"] = self._generate_summary(meal_plan)
        
        return meal_plan

    def _generate_single_day(self, day: int, meal_types: List[str], 
                           calories_per_meal: int, templates: Dict[str, Any], 
                           request: MealPlanRequest) -> Dict[str, Any]:
        """Generate a single day's meal plan."""
        day_plan = {
            "day": day,
            "meals": [],
            "total_calories": 0,
            "macros": {"protein": 0, "carbs": 0, "fat": 0, "fiber": 0, "sodium": 0}
        }

        for i, meal_type in enumerate(meal_types):
            # Adjust calories for the last meal to hit target exactly
            if i == len(meal_types) - 1:
                remaining_calories = request.target_calories - day_plan["total_calories"]
                target_calories = max(200, remaining_calories)  # Minimum 200 calories
            else:
                target_calories = calories_per_meal

            meal = self._select_meal_for_type(
                meal_type, target_calories, templates, request
            )
            
            if meal:
                day_plan["meals"].append(meal)
                day_plan["total_calories"] += meal.get("calories", 0)
                
                # Add macros
                for macro in day_plan["macros"]:
                    day_plan["macros"][macro] += meal.get("nutrition", {}).get(macro, 0)

        return day_plan

    def _select_meal_for_type(self, meal_type: str, target_calories: int, 
                            templates: Dict[str, Any], request: MealPlanRequest) -> Dict[str, Any]:
        """Select the best meal for a given meal type."""
        # Filter templates by meal type
        type_templates = {
            k: v for k, v in templates.items() 
            if v.get("meal_type") == meal_type
        }

        if not type_templates:
            # Fallback to any template if no specific type available
            type_templates = templates

        # Avoid recent meals if requested
        if request.avoid_recent_meals:
            available_templates = {
                k: v for k, v in type_templates.items() 
                if k not in self.recent_meals
            }
            if available_templates:
                type_templates = available_templates

        if not type_templates:
            logger.warning("No templates available for meal type: %s", meal_type)
            return {}

        # Select template (could be enhanced with more sophisticated selection logic)
        selected_key = random.choice(list(type_templates.keys()))
        template = type_templates[selected_key]
        
        # Track recent meals
        self.recent_meals.add(selected_key)
        if len(self.recent_meals) > 20:  # Keep only last 20 meals
            self.recent_meals.pop()

        # Generate meal from template
        meal = self.template_manager.generate_meal_from_template(
            template, target_calories
        )
        
        return meal

    def _analyze_nutrition(self, meal_plan: Dict[str, Any], 
                         target_calories: int) -> Dict[str, Any]:
        """Analyze the nutritional content of the meal plan."""
        total_nutrition = {
            "calories": meal_plan.get("total_calories", 0),
            "protein": 0,
            "carbs": 0,
            "fat": 0,
            "fiber": 0,
            "sodium": 0
        }

        for day in meal_plan.get("days", []):
            for macro in total_nutrition:
                if macro != "calories":
                    total_nutrition[macro] += day.get("macros", {}).get(macro, 0)

        # Calculate percentages and recommendations
        analysis = {
            "totals": total_nutrition,
            "daily_averages": {},
            "targets": {
                "calories": target_calories,
                "protein_percentage": "15-25%",
                "carbs_percentage": "45-65%", 
                "fat_percentage": "20-35%"
            },
            "compliance": {}
        }

        days_count = len(meal_plan.get("days", []))
        if days_count > 0:
            for key, value in total_nutrition.items():
                analysis["daily_averages"][key] = round(value / days_count, 1)

        # Check compliance
        daily_avg_calories = analysis["daily_averages"].get("calories", 0)
        calorie_variance = abs(daily_avg_calories - target_calories) / target_calories
        
        analysis["compliance"] = {
            "calorie_accuracy": calorie_variance < 0.1,  # Within 10%
            "balanced_macros": True,  # Could be enhanced
            "adequate_fiber": analysis["daily_averages"].get("fiber", 0) >= 25,
            "sodium_reasonable": analysis["daily_averages"].get("sodium", 0) <= 2300
        }

        return analysis

    def _generate_warnings(self, nutrition: Dict[str, Any], 
                         request: MealPlanRequest) -> List[str]:
        """Generate warnings based on nutritional analysis."""
        warnings = []
        
        compliance = nutrition.get("compliance", {})
        daily_avg = nutrition.get("daily_averages", {})
        
        if not compliance.get("calorie_accuracy"):
            warnings.append("Calorie target may not be precisely met")
        
        if not compliance.get("adequate_fiber"):
            warnings.append("Fiber intake may be below recommended levels")
        
        if not compliance.get("sodium_reasonable"):
            warnings.append("Sodium intake may be higher than recommended")
        
        if daily_avg.get("calories", 0) < 1200:
            warnings.append("Very low calorie diet - consider consulting a healthcare provider")
        
        return warnings

    def _generate_summary(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a summary of the meal plan."""
        days_count = len(meal_plan.get("days", []))
        total_meals = sum(len(day.get("meals", [])) for day in meal_plan.get("days", []))
        
        return {
            "total_days": days_count,
            "total_meals": total_meals,
            "avg_calories_per_day": round(meal_plan.get("total_calories", 0) / max(days_count, 1), 1),
            "diet_type": meal_plan.get("diet_type"),
            "variety_score": min(100, total_meals * 5)  # Simple variety metric
        }

    def get_recent_meals(self) -> Set[str]:
        """Get the set of recently used meals."""
        return self.recent_meals.copy()

    def clear_recent_meals(self) -> None:
        """Clear the recent meals history."""
        self.recent_meals.clear()
        self.meal_history.clear()
        logger.info("Recent meals history cleared")

    def get_available_diet_types(self) -> List[str]:
        """Get list of available diet types."""
        return list(EXPANDED_DIET_MAPPING.keys())

    def get_template_stats(self) -> Dict[str, int]:
        """Get statistics about available templates."""
        return self.template_manager.get_template_stats()
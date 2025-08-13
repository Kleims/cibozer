"""
Meal optimization service - backward compatibility wrapper.

This service maintains backward compatibility while using the new consolidated
meal planning service as the backend.
"""

import logging
from typing import Any, Dict, List

from app.services.meal_planning import MealPlanningService
from app.services.meal_planning.meal_planning_service import MealPlanRequest

logger = logging.getLogger(__name__)


class MealOptimizer:
    """Service for generating optimized meal plans - backward compatibility wrapper."""

    def __init__(self):
        """Initialize with the new consolidated service."""
        self._meal_planning_service = MealPlanningService()
        logger.info("MealOptimizer initialized with consolidated backend")

    def generate_meal_plan(
        self,
        target_calories: int,
        diet_type: str,
        meals_per_day: int = 3,
        days: int = 1,
        restrictions: List[str] = None,
        cuisine_preference: str = None,
    ) -> Dict[str, Any]:
        """
        Generate a meal plan based on user preferences.

        Args:
            target_calories: Daily calorie target
            diet_type: Type of diet (keto, paleo, vegan, etc.)
            meals_per_day: Number of meals per day
            days: Number of days to plan
            restrictions: List of dietary restrictions
            cuisine_preference: Preferred cuisine type

        Returns:
            Dictionary containing the meal plan
        """
        # Create request object for the new service
        request = MealPlanRequest(
            target_calories=target_calories,
            diet_type=diet_type,
            days=days,
            meals_per_day=meals_per_day,
            restrictions=restrictions or [],
            cuisine_preference=cuisine_preference
        )
        
        # Generate meal plan using the new service
        response = self._meal_planning_service.generate_meal_plan(request)
        
        if response.success:
            # Convert the new format to the legacy format for backward compatibility
            return self._convert_to_legacy_format(response.meal_plan)
        else:
            # Fallback to basic meal plan on error
            logger.warning("Meal plan generation failed: %s", response.message)
            return self._create_fallback_meal_plan(target_calories, diet_type, days, meals_per_day)

    def _convert_to_legacy_format(self, new_meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Convert new meal plan format to legacy format for backward compatibility."""
        legacy_plan = {
            "days": [],
            "total_calories": new_meal_plan.get("total_calories", 0),
            "diet_type": new_meal_plan.get("diet_type", "standard"),
            "summary": new_meal_plan.get("summary", {})
        }
        
        for day_data in new_meal_plan.get("days", []):
            legacy_day = {
                "day": day_data.get("day", 1),
                "meals": [],
                "total_calories": day_data.get("total_calories", 0),
                "macros": day_data.get("macros", {"protein": 0, "carbs": 0, "fat": 0})
            }
            
            for meal_data in day_data.get("meals", []):
                # Convert meal format
                legacy_meal = {
                    "name": meal_data.get("name", "Unknown Meal"),
                    "type": meal_data.get("meal_type", "meal"),
                    "calories": meal_data.get("calories", 0),
                    "macros": {
                        "protein": meal_data.get("nutrition", {}).get("protein", 0),
                        "carbs": meal_data.get("nutrition", {}).get("carbs", 0),
                        "fat": meal_data.get("nutrition", {}).get("fat", 0)
                    },
                    "ingredients": [
                        f"{ing.get('amount', '')} {ing.get('unit', '')} {ing.get('item', '')}".strip()
                        for ing in meal_data.get("ingredients", [])
                    ],
                    "instructions": meal_data.get("instructions", []),
                    "prep_time": meal_data.get("prep_time", 15),
                    "cook_time": 20  # Default since new format doesn't separate prep/cook
                }
                legacy_day["meals"].append(legacy_meal)
            
            legacy_plan["days"].append(legacy_day)
        
        return legacy_plan

    def _create_fallback_meal_plan(self, target_calories: int, diet_type: str, 
                                  days: int, meals_per_day: int) -> Dict[str, Any]:
        """Create a basic fallback meal plan."""
        calories_per_meal = target_calories // meals_per_day
        
        meal_plan = {
            "days": [],
            "total_calories": 0,
            "diet_type": diet_type,
            "summary": {}
        }
        
        for day in range(1, days + 1):
            day_plan = {
                "day": day,
                "meals": [],
                "total_calories": 0,
                "macros": {"protein": 0, "carbs": 0, "fat": 0}
            }
            
            for meal_num in range(meals_per_day):
                meal_type = self._get_meal_type(meal_num, meals_per_day)
                meal = self._create_basic_meal(calories_per_meal, meal_type)
                
                day_plan["meals"].append(meal)
                day_plan["total_calories"] += meal["calories"]
                
                for macro in ["protein", "carbs", "fat"]:
                    day_plan["macros"][macro] += meal["macros"][macro]
            
            meal_plan["days"].append(day_plan)
            meal_plan["total_calories"] += day_plan["total_calories"]
        
        meal_plan["summary"] = self._generate_summary(meal_plan)
        return meal_plan

    def _get_meal_type(self, meal_num: int, meals_per_day: int) -> str:
        """Determine meal type based on meal number and total meals."""
        if meals_per_day == 1:
            return "dinner"
        elif meals_per_day == 2:
            return "lunch" if meal_num == 0 else "dinner"
        elif meals_per_day == 3:
            meal_types = ["breakfast", "lunch", "dinner"]
            return meal_types[meal_num] if meal_num < 3 else "snack"
        else:
            # For more than 3 meals, include snacks
            base_meals = ["breakfast", "lunch", "dinner"]
            if meal_num < len(base_meals):
                return base_meals[meal_num]
            return "snack"

    def _generate_meal(
        self,
        target_calories: int,
        diet_type: str,
        meal_type: str,
        restrictions: List[str],
        cuisine_preference: str = None,
    ) -> Dict[str, Any]:
        """Generate a single meal."""
        # Filter available meals
        available_meals = self._filter_meals(diet_type, meal_type, restrictions, cuisine_preference)

        if not available_meals:
            # Fallback to a basic meal if no matches
            return self._create_basic_meal(target_calories, meal_type)

        # Select a meal close to target calories
        selected_meal = self._select_meal_by_calories(available_meals, target_calories)

        # Adjust portion size if needed
        portion_multiplier = target_calories / selected_meal["calories"]

        meal = {
            "name": selected_meal["name"],
            "type": meal_type,
            "calories": int(selected_meal["calories"] * portion_multiplier),
            "macros": {
                "protein": int(selected_meal["macros"]["protein"] * portion_multiplier),
                "carbs": int(selected_meal["macros"]["carbs"] * portion_multiplier),
                "fat": int(selected_meal["macros"]["fat"] * portion_multiplier),
            },
            "ingredients": selected_meal.get("ingredients", []),
            "instructions": selected_meal.get("instructions", []),
            "prep_time": selected_meal.get("prep_time", 20),
            "cook_time": selected_meal.get("cook_time", 30),
        }

        return meal

    def _filter_meals(
        self,
        diet_type: str,
        meal_type: str,
        restrictions: List[str],
        cuisine_preference: str = None,
    ) -> List[Dict[str, Any]]:
        """Filter meals based on criteria."""
        filtered_meals = []

        for meal in self.meal_database:
            # Check diet type
            if diet_type != "standard" and diet_type not in meal.get("diet_types", []):
                continue

            # Check meal type
            if meal_type not in meal.get("meal_types", []):
                continue

            # Check restrictions
            if any(restriction in meal.get("contains", []) for restriction in restrictions):
                continue

            # Check cuisine preference
            if cuisine_preference and cuisine_preference != meal.get("cuisine"):
                continue

            filtered_meals.append(meal)

        return filtered_meals

    def _select_meal_by_calories(
        self, meals: List[Dict[str, Any]], target_calories: int
    ) -> Dict[str, Any]:
        """Select meal closest to target calories."""
        if not meals:
            return None

        # Sort by calorie difference
        sorted_meals = sorted(meals, key=lambda m: abs(m["calories"] - target_calories))

        # Add some randomness to avoid repetition
        top_choices = sorted_meals[:5]
        return random.choice(top_choices)

    def _create_basic_meal(self, calories: int, meal_type: str) -> Dict[str, Any]:
        """Create a basic meal as fallback."""
        return {
            "name": f"Custom {meal_type.title()}",
            "type": meal_type,
            "calories": calories,
            "macros": {
                "protein": int(calories * 0.3 / 4),  # 30% from protein, 4 cal/g
                "carbs": int(calories * 0.4 / 4),  # 40% from carbs, 4 cal/g
                "fat": int(calories * 0.3 / 9),  # 30% from fat, 9 cal/g
            },
            "ingredients": ["Customized ingredients based on your preferences"],
            "instructions": ["Prepare according to your dietary needs"],
            "prep_time": 15,
            "cook_time": 20,
        }

    def _generate_summary(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Generate meal plan summary."""
        total_meals = sum(len(day["meals"]) for day in meal_plan["days"])
        avg_calories = meal_plan["total_calories"] / len(meal_plan["days"])

        # Calculate average macros
        total_macros = {"protein": 0, "carbs": 0, "fat": 0}
        for day in meal_plan["days"]:
            for macro in total_macros:
                total_macros[macro] += day["macros"][macro]

        avg_macros = {macro: total_macros[macro] / len(meal_plan["days"]) for macro in total_macros}

        return {
            "total_days": len(meal_plan["days"]),
            "total_meals": total_meals,
            "average_daily_calories": int(avg_calories),
            "average_daily_macros": {macro: int(value) for macro, value in avg_macros.items()},
        }

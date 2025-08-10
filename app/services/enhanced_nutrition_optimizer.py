"""Enhanced meal optimizer with sodium and fiber tracking."""
import random
import sys
import os
from typing import Dict, List, Any, Tuple
from copy import deepcopy

# Import enhanced nutrition data
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    from nutrition_data_enhanced import (
        INGREDIENTS_ENHANCED, 
        DAILY_TARGETS, 
        calculate_meal_nutrition,
        validate_daily_nutrition,
        get_sodium_level,
        get_fiber_level
    )
except ImportError:
    print("Warning: Enhanced nutrition data not available. Using fallback.")
    INGREDIENTS_ENHANCED = None


class EnhancedNutritionOptimizer:
    """Meal optimizer with comprehensive sodium and fiber tracking."""
    
    def __init__(self):
        """Initialize with enhanced nutrition database."""
        if INGREDIENTS_ENHANCED is None:
            raise ImportError("Enhanced nutrition database not available")
        
        self.ingredients = INGREDIENTS_ENHANCED
        self.daily_targets = DAILY_TARGETS
        
        # Track nutrition history
        self.recent_meals = set()
        self.nutrition_history = []
        
        # Safety thresholds
        self.MAX_SODIUM_PER_MEAL = 800  # mg
        self.MIN_FIBER_PER_MEAL = 5     # g
        self.TARGET_FIBER_PER_MEAL = 8  # g
        
    def generate_meal_plan(
        self,
        target_calories: int,
        diet_type: str = "standard",
        days: int = 7,
        gender: str = "female",
        restrictions: List[str] = None,
        prioritize_fiber: bool = True,
        sodium_conscious: bool = True
    ) -> Dict[str, Any]:
        """
        Generate a nutritionally balanced meal plan.
        
        Args:
            target_calories: Daily calorie target
            diet_type: Diet type (vegan, keto, etc.)
            days: Number of days
            gender: For fiber recommendations
            restrictions: Dietary restrictions
            prioritize_fiber: Prioritize high-fiber foods
            sodium_conscious: Keep sodium moderate
        """
        restrictions = restrictions or []
        
        meal_plan = {
            'parameters': {
                'target_calories': target_calories,
                'diet_type': diet_type,
                'days': days,
                'gender': gender,
                'prioritize_fiber': prioritize_fiber,
                'sodium_conscious': sodium_conscious
            },
            'days': {},
            'nutrition_summary': {},
            'health_warnings': [],
            'fiber_sources': [],
            'sodium_sources': []
        }
        
        daily_fiber_target = self.daily_targets["fiber"][gender]["minimum"]
        daily_sodium_limit = self.daily_targets["sodium"]["acceptable"]
        
        # Generate meals for each day
        for day in range(1, days + 1):
            day_plan = self._generate_single_day(
                target_calories,
                diet_type,
                restrictions,
                daily_fiber_target,
                daily_sodium_limit,
                prioritize_fiber,
                sodium_conscious
            )
            
            meal_plan['days'][f'day_{day}'] = day_plan
        
        # Generate overall summary and warnings
        meal_plan['nutrition_summary'] = self._generate_nutrition_summary(meal_plan)
        meal_plan['health_warnings'] = self._generate_health_warnings(meal_plan, gender)
        meal_plan['fiber_sources'] = self._identify_fiber_sources(meal_plan)
        meal_plan['sodium_sources'] = self._identify_sodium_sources(meal_plan)
        
        return meal_plan
    
    def _generate_single_day(
        self,
        target_calories: int,
        diet_type: str,
        restrictions: List[str],
        fiber_target: float,
        sodium_limit: float,
        prioritize_fiber: bool,
        sodium_conscious: bool
    ) -> Dict[str, Any]:
        """Generate meals for a single day with nutrition optimization."""
        
        day_plan = {
            'meals': {
                'breakfast': {},
                'lunch': {},
                'dinner': {},
                'snacks': []
            },
            'daily_totals': {
                'calories': 0,
                'protein': 0,
                'fat': 0,
                'carbs': 0,
                'fiber': 0,
                'sodium': 0
            },
            'nutrition_quality': {}
        }
        
        # Calorie distribution (breakfast 25%, lunch 35%, dinner 35%, snacks 5%)
        meal_calories = {
            'breakfast': int(target_calories * 0.25),
            'lunch': int(target_calories * 0.35),
            'dinner': int(target_calories * 0.35),
            'snacks': int(target_calories * 0.05)
        }
        
        # Fiber distribution (aim for even distribution)
        meal_fiber_targets = {
            'breakfast': fiber_target * 0.3,
            'lunch': fiber_target * 0.4,
            'dinner': fiber_target * 0.3
        }
        
        # Generate main meals
        for meal_type in ['breakfast', 'lunch', 'dinner']:
            meal = self._generate_optimized_meal(
                meal_type,
                meal_calories[meal_type],
                meal_fiber_targets[meal_type],
                self.MAX_SODIUM_PER_MEAL,
                diet_type,
                restrictions,
                prioritize_fiber,
                sodium_conscious
            )
            day_plan['meals'][meal_type] = meal
            
            # Update daily totals
            for nutrient in day_plan['daily_totals']:
                day_plan['daily_totals'][nutrient] += meal.get(nutrient, 0)
        
        # Add snacks if needed
        remaining_calories = target_calories - day_plan['daily_totals']['calories']
        remaining_fiber = max(0, fiber_target - day_plan['daily_totals']['fiber'])
        
        if remaining_calories > 100 or remaining_fiber > 2:
            snack = self._generate_fiber_snack(
                remaining_calories,
                remaining_fiber,
                diet_type,
                restrictions
            )
            day_plan['meals']['snacks'].append(snack)
            
            # Update totals
            for nutrient in day_plan['daily_totals']:
                day_plan['daily_totals'][nutrient] += snack.get(nutrient, 0)
        
        # Calculate nutrition quality scores
        day_plan['nutrition_quality'] = self._assess_nutrition_quality(
            day_plan['daily_totals'],
            target_calories,
            fiber_target,
            sodium_limit
        )
        
        return day_plan
    
    def _generate_optimized_meal(
        self,
        meal_type: str,
        target_calories: int,
        fiber_target: float,
        sodium_limit: float,
        diet_type: str,
        restrictions: List[str],
        prioritize_fiber: bool,
        sodium_conscious: bool
    ) -> Dict[str, Any]:
        """Generate a single meal optimized for nutrition."""
        
        # Select base ingredients based on meal type and diet
        base_ingredients = self._select_base_ingredients(
            meal_type, diet_type, restrictions, prioritize_fiber, sodium_conscious
        )
        
        # Calculate portions to meet targets
        optimized_portions = self._optimize_portions(
            base_ingredients,
            target_calories,
            fiber_target,
            sodium_limit
        )
        
        # Build meal structure
        meal = self._build_meal_structure(
            meal_type,
            optimized_portions,
            target_calories
        )
        
        return meal
    
    def _select_base_ingredients(
        self,
        meal_type: str,
        diet_type: str,
        restrictions: List[str],
        prioritize_fiber: bool,
        sodium_conscious: bool
    ) -> List[str]:
        """Select appropriate base ingredients for a meal."""
        
        suitable_ingredients = []
        
        # Filter by diet type and restrictions
        for ingredient_name, data in self.ingredients.items():
            # Check diet compatibility
            if diet_type != "standard":
                if diet_type not in data.get("tags", []):
                    continue
            
            # Check restrictions
            if any(restriction in data.get("tags", []) for restriction in restrictions):
                continue
            
            # Sodium filtering
            if sodium_conscious and data.get("sodium", 0) > 500:
                continue
            
            # Fiber prioritization
            if prioritize_fiber:
                fiber_score = data.get("fiber", 0)
                # Boost high-fiber ingredients
                if fiber_score >= 5.0:
                    suitable_ingredients.extend([ingredient_name] * 3)  # Triple weight
                elif fiber_score >= 2.0:
                    suitable_ingredients.extend([ingredient_name] * 2)  # Double weight
                else:
                    suitable_ingredients.append(ingredient_name)
            else:
                suitable_ingredients.append(ingredient_name)
        
        # Meal-specific selections
        if meal_type == "breakfast":
            preferred_categories = ["grain", "fruit", "dairy", "nuts"]
        elif meal_type == "lunch":
            preferred_categories = ["protein", "vegetable", "grain"]
        else:  # dinner
            preferred_categories = ["protein", "vegetable", "grain"]
        
        # Filter by preferred categories
        filtered_ingredients = []
        for ingredient in suitable_ingredients:
            category = self.ingredients[ingredient].get("category", "")
            if category in preferred_categories:
                filtered_ingredients.append(ingredient)
        
        return filtered_ingredients[:20]  # Limit choices
    
    def _optimize_portions(
        self,
        ingredients: List[str],
        target_calories: int,
        fiber_target: float,
        sodium_limit: float
    ) -> List[Tuple[str, float]]:
        """Optimize ingredient portions to meet nutritional targets."""
        
        if not ingredients:
            return []
        
        # Simple optimization: select 3-4 ingredients and balance portions
        selected = random.sample(ingredients, min(4, len(ingredients)))
        portions = []
        
        total_calories = 0
        total_fiber = 0
        total_sodium = 0
        
        # Start with base portions
        for ingredient in selected:
            data = self.ingredients[ingredient]
            base_amount = 50  # Start with 50g
            
            # Adjust based on calorie density
            cal_density = data["calories"] / 100
            if cal_density > 300:  # High calorie (nuts, oils)
                base_amount = 20
            elif cal_density < 50:  # Low calorie (vegetables)
                base_amount = 100
            
            portions.append((ingredient, base_amount))
            total_calories += data["calories"] * (base_amount / 100)
            total_fiber += data["fiber"] * (base_amount / 100)
            total_sodium += data["sodium"] * (base_amount / 100)
        
        # Scale to meet calorie target
        if total_calories > 0:
            scale_factor = target_calories / total_calories
            scale_factor = max(0.3, min(3.0, scale_factor))  # Reasonable bounds
            
            portions = [(ingredient, amount * scale_factor) 
                       for ingredient, amount in portions]
        
        return portions
    
    def _build_meal_structure(
        self,
        meal_type: str,
        ingredient_portions: List[Tuple[str, float]],
        target_calories: int
    ) -> Dict[str, Any]:
        """Build structured meal from ingredients and portions."""
        
        if not ingredient_portions:
            return self._create_fallback_meal(meal_type, target_calories)
        
        # Calculate total nutrition
        ingredients_list = []
        nutrition_totals = {
            'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0
        }
        
        for ingredient_name, amount in ingredient_portions:
            data = self.ingredients[ingredient_name]
            factor = amount / 100.0
            
            ingredient_info = {
                'item': ingredient_name,
                'amount': round(amount, 1),
                'unit': 'g'
            }
            ingredients_list.append(ingredient_info)
            
            # Sum nutrition
            nutrition_totals['calories'] += data['calories'] * factor
            nutrition_totals['protein'] += data['protein'] * factor
            nutrition_totals['fat'] += data['fat'] * factor
            nutrition_totals['carbs'] += data['carbs'] * factor
            nutrition_totals['fiber'] += data['fiber'] * factor
            nutrition_totals['sodium'] += data['sodium'] * factor
        
        # Create meal name
        main_ingredient = ingredient_portions[0][0].replace('_', ' ').title()
        meal_name = f"{main_ingredient} {meal_type.title()}"
        
        meal = {
            'name': meal_name,
            'ingredients': ingredients_list,
            'calories': round(nutrition_totals['calories'], 1),
            'protein': round(nutrition_totals['protein'], 1),
            'fat': round(nutrition_totals['fat'], 1),
            'carbs': round(nutrition_totals['carbs'], 1),
            'fiber': round(nutrition_totals['fiber'], 1),
            'sodium': round(nutrition_totals['sodium'], 1),
            'prep_time': random.randint(10, 30),
            'nutrition_quality': {
                'fiber_level': get_fiber_level(nutrition_totals['fiber'] / (nutrition_totals['calories'] / 100)),
                'sodium_level': get_sodium_level(nutrition_totals['sodium'])
            }
        }
        
        return meal
    
    def _generate_fiber_snack(
        self,
        target_calories: int,
        fiber_needed: float,
        diet_type: str,
        restrictions: List[str]
    ) -> Dict[str, Any]:
        """Generate a high-fiber snack."""
        
        high_fiber_options = []
        for ingredient, data in self.ingredients.items():
            if data.get("fiber", 0) >= 5.0:  # High fiber
                if diet_type in data.get("tags", []) or diet_type == "standard":
                    if not any(r in data.get("tags", []) for r in restrictions):
                        high_fiber_options.append(ingredient)
        
        if not high_fiber_options:
            return self._create_fallback_meal("snack", target_calories)
        
        selected = random.choice(high_fiber_options)
        data = self.ingredients[selected]
        
        # Calculate amount needed
        amount = max(20, min(100, target_calories / data["calories"] * 100))
        
        return {
            'name': f"High-Fiber {selected.replace('_', ' ').title()} Snack",
            'ingredients': [{'item': selected, 'amount': round(amount, 1), 'unit': 'g'}],
            'calories': round(data["calories"] * amount / 100, 1),
            'protein': round(data["protein"] * amount / 100, 1),
            'fat': round(data["fat"] * amount / 100, 1),
            'carbs': round(data["carbs"] * amount / 100, 1),
            'fiber': round(data["fiber"] * amount / 100, 1),
            'sodium': round(data["sodium"] * amount / 100, 1),
            'prep_time': 5
        }
    
    def _create_fallback_meal(self, meal_type: str, calories: int) -> Dict[str, Any]:
        """Create a basic fallback meal."""
        return {
            'name': f"Basic {meal_type.title()}",
            'ingredients': [{'item': 'oats', 'amount': calories/4, 'unit': 'g'}],
            'calories': calories,
            'protein': calories * 0.15 / 4,
            'fat': calories * 0.25 / 9,
            'carbs': calories * 0.60 / 4,
            'fiber': 5.0,
            'sodium': 20,
            'prep_time': 10
        }
    
    def _assess_nutrition_quality(
        self, 
        daily_totals: Dict[str, float], 
        calorie_target: int, 
        fiber_target: float, 
        sodium_limit: float
    ) -> Dict[str, Any]:
        """Assess the nutritional quality of the day."""
        
        quality = {}
        
        # Fiber assessment
        fiber_ratio = daily_totals['fiber'] / fiber_target
        if fiber_ratio >= 1.0:
            quality['fiber_grade'] = 'A'
        elif fiber_ratio >= 0.8:
            quality['fiber_grade'] = 'B'
        elif fiber_ratio >= 0.6:
            quality['fiber_grade'] = 'C'
        else:
            quality['fiber_grade'] = 'D'
        
        # Sodium assessment
        sodium_ratio = daily_totals['sodium'] / sodium_limit
        if sodium_ratio <= 0.7:
            quality['sodium_grade'] = 'A'
        elif sodium_ratio <= 1.0:
            quality['sodium_grade'] = 'B'
        elif sodium_ratio <= 1.3:
            quality['sodium_grade'] = 'C'
        else:
            quality['sodium_grade'] = 'D'
        
        # Overall score
        grades = {'A': 4, 'B': 3, 'C': 2, 'D': 1}
        avg_score = (grades[quality['fiber_grade']] + grades[quality['sodium_grade']]) / 2
        quality['overall_grade'] = ['D', 'C', 'B', 'A'][int(avg_score) - 1]
        
        return quality
    
    def _generate_nutrition_summary(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Generate overall nutrition summary."""
        
        total_days = len(meal_plan['days'])
        avg_nutrition = {
            'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0
        }
        
        # Calculate averages
        for day_key, day_data in meal_plan['days'].items():
            for nutrient in avg_nutrition:
                avg_nutrition[nutrient] += day_data['daily_totals'][nutrient]
        
        for nutrient in avg_nutrition:
            avg_nutrition[nutrient] = round(avg_nutrition[nutrient] / total_days, 1)
        
        # Get gender from meal plan parameters
        gender = meal_plan.get('parameters', {}).get('gender', 'women')
        
        return {
            'average_daily': avg_nutrition,
            'fiber_adequacy': avg_nutrition['fiber'] / self.daily_targets['fiber'][gender]['minimum'],
            'sodium_ratio': avg_nutrition['sodium'] / self.daily_targets['sodium']['acceptable']
        }
    
    def _generate_health_warnings(self, meal_plan: Dict[str, Any], gender: str) -> List[Dict[str, str]]:
        """Generate health warnings based on nutrition analysis."""
        
        warnings = []
        avg_nutrition = meal_plan.get('nutrition_summary', {}).get('average_daily', {})
        
        if not avg_nutrition:
            return warnings
        
        # Use validation function from enhanced nutrition data
        daily_warnings = validate_daily_nutrition(avg_nutrition, gender)
        
        return daily_warnings
    
    def _identify_fiber_sources(self, meal_plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify top fiber sources in the meal plan."""
        
        fiber_sources = {}
        
        for day_key, day_data in meal_plan['days'].items():
            for meal_type, meal_data in day_data['meals'].items():
                if meal_type == 'snacks' and isinstance(meal_data, list):
                    meals_to_check = meal_data
                else:
                    meals_to_check = [meal_data] if meal_data else []
                
                for meal in meals_to_check:
                    for ingredient in meal.get('ingredients', []):
                        item = ingredient['item']
                        amount = ingredient['amount']
                        
                        if item in self.ingredients:
                            fiber_per_serving = self.ingredients[item]['fiber'] * (amount / 100)
                            if fiber_per_serving >= 2.0:  # Significant fiber source
                                if item not in fiber_sources:
                                    fiber_sources[item] = {
                                        'name': item.replace('_', ' ').title(),
                                        'total_fiber': 0,
                                        'fiber_per_100g': self.ingredients[item]['fiber'],
                                        'occurrences': 0
                                    }
                                fiber_sources[item]['total_fiber'] += fiber_per_serving
                                fiber_sources[item]['occurrences'] += 1
        
        # Sort by total fiber contribution
        sorted_sources = sorted(
            fiber_sources.values(),
            key=lambda x: x['total_fiber'],
            reverse=True
        )
        
        return sorted_sources[:10]  # Top 10 sources
    
    def _identify_sodium_sources(self, meal_plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify top sodium sources in the meal plan."""
        
        sodium_sources = {}
        
        for day_key, day_data in meal_plan['days'].items():
            for meal_type, meal_data in day_data['meals'].items():
                if meal_type == 'snacks' and isinstance(meal_data, list):
                    meals_to_check = meal_data
                else:
                    meals_to_check = [meal_data] if meal_data else []
                
                for meal in meals_to_check:
                    for ingredient in meal.get('ingredients', []):
                        item = ingredient['item']
                        amount = ingredient['amount']
                        
                        if item in self.ingredients:
                            sodium_per_serving = self.ingredients[item]['sodium'] * (amount / 100)
                            if sodium_per_serving >= 50:  # Significant sodium source
                                if item not in sodium_sources:
                                    sodium_sources[item] = {
                                        'name': item.replace('_', ' ').title(),
                                        'total_sodium': 0,
                                        'sodium_per_100g': self.ingredients[item]['sodium'],
                                        'sodium_level': get_sodium_level(self.ingredients[item]['sodium']),
                                        'occurrences': 0
                                    }
                                sodium_sources[item]['total_sodium'] += sodium_per_serving
                                sodium_sources[item]['occurrences'] += 1
        
        # Sort by total sodium contribution
        sorted_sources = sorted(
            sodium_sources.values(),
            key=lambda x: x['total_sodium'],
            reverse=True
        )
        
        return sorted_sources[:10]  # Top 10 sources


# Utility function for quick meal plan generation
def generate_enhanced_meal_plan(
    calories: int = 2000,
    diet_type: str = "standard",
    days: int = 7,
    gender: str = "female",
    prioritize_fiber: bool = True,
    sodium_conscious: bool = True
) -> Dict[str, Any]:
    """Quick function to generate an enhanced meal plan."""
    
    optimizer = EnhancedNutritionOptimizer()
    
    return optimizer.generate_meal_plan(
        target_calories=calories,
        diet_type=diet_type,
        days=days,
        gender=gender,
        prioritize_fiber=prioritize_fiber,
        sodium_conscious=sodium_conscious
    )
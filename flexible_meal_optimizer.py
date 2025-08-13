# flexible_meal_optimizer.py - Meal optimizer with comprehensive user preference support
"""
Enhanced meal optimizer that integrates the user preference and filtering system
to provide highly customizable meal planning based on user requirements.
"""

import sys
import os
import logging
from typing import Dict, List, Any, Optional
from copy import deepcopy

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

logger = logging.getLogger(__name__)

try:
    from user_preferences_system import UserPreferences, MealFilteringSystem, create_user_preferences_from_profile
    from enhanced_meal_templates import ENHANCED_MEAL_TEMPLATES
    from expanded_diet_templates import ADDITIONAL_MEAL_TEMPLATES, EXPANDED_DIET_MAPPING
    from simple_everyday_meals import SIMPLE_EVERYDAY_MEALS
    from smart_meal_rotation import SmartMealRotationSystem
    from nutrition_data_enhanced import calculate_meal_nutrition, validate_daily_nutrition
    from app.services.enhanced_meal_cache import enhanced_cache, cache_meal_generation
except ImportError as e:
    print(f"Warning: Could not import required systems: {e}")
    # Set empty defaults
    ENHANCED_MEAL_TEMPLATES = {}
    ADDITIONAL_MEAL_TEMPLATES = {}
    SIMPLE_EVERYDAY_MEALS = {}
    EXPANDED_DIET_MAPPING = {}
    enhanced_cache = None


class FlexibleMealOptimizer:
    """Meal optimizer with comprehensive user preference support."""
    
    def __init__(self, user_preferences: UserPreferences = None, user_profile: Dict = None):
        """Initialize with user preferences."""
        
        # Create preferences from profile if provided
        if user_profile and not user_preferences:
            user_preferences = create_user_preferences_from_profile(user_profile)
        
        self.user_preferences = user_preferences or UserPreferences()
        self.filtering_system = MealFilteringSystem(self.user_preferences)
        
        # Combine all meal templates
        self.all_templates = {
            **ENHANCED_MEAL_TEMPLATES, 
            **ADDITIONAL_MEAL_TEMPLATES, 
            **SIMPLE_EVERYDAY_MEALS
        }
        
        # Initialize rotation system with preferences
        rotation_prefs = {
            "likes": list(self.user_preferences.preferred_cuisines),
            "dislikes": list(self.user_preferences.excluded_cuisines),
            "variety_level": self.user_preferences.variety_level,
            "repeat_meals_ok": self.user_preferences.repeat_meals_ok
        }
        self.rotation_system = SmartMealRotationSystem(rotation_prefs)
    
    def generate_personalized_meal_plan(
        self,
        target_calories: int,
        diet_type: str = "standard",
        days: int = 7,
        gender: str = "women",
        show_filtering_stats: bool = False,
        user_id: int = None
    ) -> Dict[str, Any]:
        """Generate meal plan respecting user preferences and filters."""
        
        # Try cache first if enhanced_cache is available and user_id provided
        if enhanced_cache and user_id:
            plan_params = {
                'target_calories': target_calories,
                'diet_type': diet_type,
                'days': days,
                'gender': gender,
                'preference_hash': hash(str(self.user_preferences.__dict__))
            }
            
            cached_plan = enhanced_cache.cache_generated_plan(user_id, plan_params)
            if cached_plan:
                logger.info(f"Returning cached meal plan for user {user_id}")
                return cached_plan
        
        meal_plan = {
            'parameters': {
                'target_calories': target_calories,
                'diet_type': diet_type,
                'days': days,
                'gender': gender,
                'user_preferences_applied': True
            },
            'days': {},
            'recipes': {},
            'nutrition_summary': {},
            'health_warnings': [],
            'filtering_stats': {},
            'preference_scores': {},
            'shopping_list': {}
        }
        
        # Track filtering statistics
        filtering_stats = {
            'original_meal_count': 0,
            'filtered_meal_count': 0,
            'filtered_out_reasons': {},
            'average_preference_score': 0.0
        }
        
        # Generate meal plan day by day
        for day in range(1, days + 1):
            day_plan = self._generate_personalized_single_day(
                day, target_calories, diet_type, filtering_stats
            )
            meal_plan['days'][f'day_{day}'] = day_plan
            
            # Store full recipes
            for meal_type, meal_data in day_plan['meals'].items():
                if meal_type != 'snacks' and meal_data:
                    template_id = meal_data.get('template_id')
                    if template_id and template_id not in meal_plan['recipes']:
                        meal_plan['recipes'][template_id] = self._get_full_recipe_details(template_id)
        
        # Generate comprehensive analysis
        meal_plan['nutrition_summary'] = self._generate_nutrition_summary(meal_plan, gender)
        meal_plan['health_warnings'] = self._generate_health_warnings(meal_plan, gender)
        meal_plan['preference_scores'] = self._calculate_preference_scores(meal_plan)
        meal_plan['shopping_list'] = self._generate_shopping_list(meal_plan)
        
        if show_filtering_stats:
            meal_plan['filtering_stats'] = filtering_stats
        
        # Cache the generated plan if cache is available and user_id provided
        if enhanced_cache and user_id:
            enhanced_cache.store_generated_plan(user_id, plan_params, meal_plan)
            logger.info(f"Cached generated meal plan for user {user_id}")
        
        return meal_plan
    
    def _generate_personalized_single_day(
        self, 
        day_number: int, 
        target_calories: int, 
        diet_type: str,
        filtering_stats: Dict
    ) -> Dict[str, Any]:
        """Generate a single day respecting user preferences."""
        
        day_plan = {
            'day': day_number,
            'meals': {'breakfast': {}, 'lunch': {}, 'dinner': {}, 'snacks': []},
            'daily_totals': {
                'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0
            },
            'preference_satisfaction': 0.0
        }
        
        # Calorie distribution
        meal_calories = {
            'breakfast': int(target_calories * 0.25),
            'lunch': int(target_calories * 0.35), 
            'dinner': int(target_calories * 0.35),
            'snacks': int(target_calories * 0.05)
        }
        
        total_preference_score = 0.0
        meal_count = 0
        
        # Generate main meals
        for meal_type in ['breakfast', 'lunch', 'dinner']:
            meal = self._select_personalized_meal(
                meal_type, diet_type, meal_calories[meal_type], day_number, filtering_stats
            )
            
            if meal:
                day_plan['meals'][meal_type] = meal
                total_preference_score += meal.get('preference_score', 0.0)
                meal_count += 1
                
                # Update daily totals
                for nutrient in day_plan['daily_totals']:
                    day_plan['daily_totals'][nutrient] += meal.get(nutrient, 0)
        
        # Add snacks if needed
        remaining_calories = target_calories - day_plan['daily_totals']['calories']
        if remaining_calories > 100:
            snack = self._select_personalized_snack(remaining_calories, diet_type, filtering_stats)
            if snack:
                day_plan['meals']['snacks'].append(snack)
                total_preference_score += snack.get('preference_score', 0.0)
                meal_count += 1
                
                for nutrient in day_plan['daily_totals']:
                    day_plan['daily_totals'][nutrient] += snack.get(nutrient, 0)
        
        # Calculate overall preference satisfaction for the day
        day_plan['preference_satisfaction'] = total_preference_score / max(1, meal_count)
        
        return day_plan
    
    def _select_personalized_meal(
        self, 
        meal_type: str, 
        diet_type: str, 
        target_calories: int,
        day_number: int,
        filtering_stats: Dict
    ) -> Optional[Dict[str, Any]]:
        """Select meal based on user preferences and filters."""
        
        # Get available meals for this diet/meal type
        available_meal_ids = EXPANDED_DIET_MAPPING.get(diet_type, {}).get(meal_type, [])
        available_meals = {meal_id: self.all_templates[meal_id] 
                         for meal_id in available_meal_ids 
                         if meal_id in self.all_templates}
        
        filtering_stats['original_meal_count'] += len(available_meals)
        
        # Apply user preference filters
        filtered_meals = self.filtering_system.filter_meals(available_meals, meal_type)
        filtering_stats['filtered_meal_count'] += len(filtered_meals)
        
        if not filtered_meals:
            # If no meals pass filters, fall back to least restrictive options
            filtered_meals = available_meals
        
        # Score meals by preference
        scored_meals = []
        for meal_id, meal_data in filtered_meals.items():
            preference_score = self.filtering_system.score_meal_preference(meal_id, meal_data)
            scored_meals.append((meal_id, meal_data, preference_score))
        
        # Sort by preference score (highest first)
        scored_meals.sort(key=lambda x: x[2], reverse=True)
        
        # Use smart rotation to make final selection from top choices
        top_choices = scored_meals[:min(5, len(scored_meals))]
        template_ids = [choice[0] for choice in top_choices]
        
        selected_template, variety_score = self.rotation_system.select_optimal_meal(
            meal_type, diet_type, template_ids, target_calories, day_number
        )
        
        if selected_template:
            # Find the preference score for selected meal
            selected_preference_score = next(
                (score for meal_id, _, score in top_choices if meal_id == selected_template), 
                50.0
            )
            
            # Generate meal from template
            meal = self._generate_meal_from_template(selected_template, target_calories)
            meal['preference_score'] = selected_preference_score
            meal['variety_score'] = variety_score
            
            # Track selection
            ingredients = [ing['item'] for ing in meal.get('ingredients', [])]
            self.rotation_system.track_meal_selection(selected_template, meal_type, ingredients)
            
            return meal
        
        return None
    
    def _select_personalized_snack(
        self, 
        target_calories: int, 
        diet_type: str,
        filtering_stats: Dict
    ) -> Optional[Dict[str, Any]]:
        """Select snack based on user preferences."""
        
        # Get snack options
        snack_ids = EXPANDED_DIET_MAPPING.get(diet_type, {}).get('snack', [])
        available_snacks = {meal_id: self.all_templates[meal_id] 
                          for meal_id in snack_ids 
                          if meal_id in self.all_templates}
        
        # Apply filters
        filtered_snacks = self.filtering_system.filter_meals(available_snacks, 'snack')
        
        if not filtered_snacks:
            filtered_snacks = available_snacks
        
        if filtered_snacks:
            # Score and select best snack
            best_snack_id = max(filtered_snacks.keys(), 
                              key=lambda x: self.filtering_system.score_meal_preference(x, filtered_snacks[x]))
            
            snack = self._generate_meal_from_template(best_snack_id, target_calories)
            snack['preference_score'] = self.filtering_system.score_meal_preference(
                best_snack_id, filtered_snacks[best_snack_id]
            )
            return snack
        
        return None
    
    def _generate_meal_from_template(self, template_id: str, target_calories: int) -> Dict[str, Any]:
        """Generate meal from template with calorie scaling."""
        
        template = self.all_templates.get(template_id, {})
        if not template:
            return {}
        
        # Calculate base nutrition
        base_ingredients = template.get('base_ingredients', [])
        ingredients_with_amounts = [(ing['item'], ing['amount']) for ing in base_ingredients]
        
        try:
            # Try cache first for nutrition calculation
            if enhanced_cache:
                cached_nutrition = enhanced_cache.get_nutrition_calculation(ingredients_with_amounts)
                if cached_nutrition:
                    base_nutrition = cached_nutrition
                    logger.debug("Used cached nutrition calculation")
                else:
                    base_nutrition = calculate_meal_nutrition(ingredients_with_amounts)
                    enhanced_cache.cache_nutrition_calculation(ingredients_with_amounts, base_nutrition)
                    logger.debug("Cached new nutrition calculation")
            else:
                base_nutrition = calculate_meal_nutrition(ingredients_with_amounts)
                
            base_calories = base_nutrition.get('calories', 500)
            
            # Scale ingredients to match target calories
            scale_factor = target_calories / base_calories if base_calories > 0 else 1.0
            scale_factor = max(0.5, min(2.5, scale_factor))  # Reasonable bounds
            
            scaled_ingredients = []
            for ing in base_ingredients:
                scaled_ing = ing.copy()
                scaled_ing['amount'] = round(ing['amount'] * scale_factor, 1)
                scaled_ingredients.append(scaled_ing)
            
            # Recalculate nutrition
            scaled_amounts = [(ing['item'], ing['amount']) for ing in scaled_ingredients]
            final_nutrition = calculate_meal_nutrition(scaled_amounts)
            
        except:
            # Fallback if nutrition calculation fails
            scaled_ingredients = base_ingredients
            final_nutrition = {
                'calories': target_calories, 'protein': 0, 'fat': 0, 
                'carbs': 0, 'fiber': 0, 'sodium': 0
            }
        
        # Build meal object
        meal = {
            'template_id': template_id,
            'name': template['name'],
            'cuisine': template.get('cuisine', 'unknown'),
            'cooking_method': template.get('cooking_method', 'mixed'),
            'prep_time': template.get('prep_time', 20),
            'difficulty': template.get('difficulty', 'medium'),
            'equipment': template.get('equipment', []),
            'ingredients': scaled_ingredients,
            'cooking_instructions': template.get('cooking_instructions', []),
            'tags': template.get('tags', []),
            'calories': round(final_nutrition.get('calories', target_calories)),
            'protein': round(final_nutrition.get('protein', 0), 1),
            'fat': round(final_nutrition.get('fat', 0), 1),
            'carbs': round(final_nutrition.get('carbs', 0), 1),
            'fiber': round(final_nutrition.get('fiber', 0), 1),
            'sodium': round(final_nutrition.get('sodium', 0), 1)
        }
        
        return meal
    
    def _get_full_recipe_details(self, template_id: str) -> Dict[str, Any]:
        """Get complete recipe details for a template."""
        
        template = self.all_templates.get(template_id, {})
        return {
            'name': template.get('name', ''),
            'cuisine': template.get('cuisine', ''),
            'prep_time': template.get('prep_time', 0),
            'difficulty': template.get('difficulty', 'medium'),
            'equipment': template.get('equipment', []),
            'ingredients': template.get('base_ingredients', []),
            'instructions': template.get('cooking_instructions', []),
            'tags': template.get('tags', []),
            'cultural_notes': template.get('cultural_notes', '')
        }
    
    def _generate_nutrition_summary(self, meal_plan: Dict, gender: str) -> Dict[str, Any]:
        """Generate nutrition summary with user preference context."""
        
        total_days = len(meal_plan['days'])
        avg_nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0}
        
        for day_data in meal_plan['days'].values():
            for nutrient in avg_nutrition:
                avg_nutrition[nutrient] += day_data['daily_totals'][nutrient]
        
        for nutrient in avg_nutrition:
            avg_nutrition[nutrient] = round(avg_nutrition[nutrient] / total_days, 1)
        
        summary = {
            'average_daily': avg_nutrition,
            'meets_user_preferences': {
                'high_protein': avg_nutrition['protein'] >= 120 if self.user_preferences.high_protein_preference else True,
                'low_sodium': avg_nutrition['sodium'] <= 1500 if self.user_preferences.low_sodium_preference else True,
                'high_fiber': avg_nutrition['fiber'] >= 25 if self.user_preferences.high_fiber_preference else True,
                'low_carb': avg_nutrition['carbs'] <= 100 if self.user_preferences.low_carb_preference else True
            }
        }
        
        return summary
    
    def _generate_health_warnings(self, meal_plan: Dict, gender: str) -> List[Dict]:
        """Generate health warnings considering user preferences."""
        
        warnings = []
        avg_nutrition = meal_plan['nutrition_summary']['average_daily']
        
        try:
            # Use enhanced validation if available
            daily_warnings = validate_daily_nutrition(avg_nutrition, gender)
            warnings.extend(daily_warnings)
        except:
            # Basic warnings if enhanced system not available
            if avg_nutrition['sodium'] > 2300:
                warnings.append({
                    'level': 'warning',
                    'message': f"Daily sodium ({avg_nutrition['sodium']:.0f}mg) exceeds recommended limit"
                })
        
        return warnings
    
    def _calculate_preference_scores(self, meal_plan: Dict) -> Dict[str, Any]:
        """Calculate how well the meal plan matches user preferences."""
        
        all_scores = []
        meal_count_by_type = {'breakfast': 0, 'lunch': 0, 'dinner': 0, 'snack': 0}
        score_by_type = {'breakfast': 0, 'lunch': 0, 'dinner': 0, 'snack': 0}
        
        for day_data in meal_plan['days'].values():
            for meal_type, meal_data in day_data['meals'].items():
                if meal_type == 'snacks':
                    if meal_data:  # snacks is a list
                        for snack in meal_data:
                            score = snack.get('preference_score', 50.0)
                            all_scores.append(score)
                            score_by_type['snack'] += score
                            meal_count_by_type['snack'] += 1
                elif meal_data:
                    score = meal_data.get('preference_score', 50.0)
                    all_scores.append(score)
                    score_by_type[meal_type] += score
                    meal_count_by_type[meal_type] += 1
        
        # Calculate averages
        avg_by_type = {}
        for meal_type in meal_count_by_type:
            count = meal_count_by_type[meal_type]
            avg_by_type[meal_type] = score_by_type[meal_type] / count if count > 0 else 0
        
        return {
            'overall_satisfaction': sum(all_scores) / len(all_scores) if all_scores else 0,
            'by_meal_type': avg_by_type,
            'total_meals_scored': len(all_scores)
        }
    
    def _generate_shopping_list(self, meal_plan: Dict) -> Dict[str, Any]:
        """Generate shopping list organized by category."""
        
        shopping_list = {
            'proteins': {}, 'vegetables': {}, 'fruits': {}, 'grains': {},
            'dairy': {}, 'pantry': {}, 'herbs_spices': {}
        }
        
        ingredient_totals = {}
        
        # Aggregate ingredients
        for day_data in meal_plan['days'].values():
            for meal_type, meal_data in day_data['meals'].items():
                meals_to_process = []
                
                if meal_type == 'snacks':
                    meals_to_process = meal_data if isinstance(meal_data, list) else []
                else:
                    meals_to_process = [meal_data] if meal_data else []
                
                for meal in meals_to_process:
                    for ingredient in meal.get('ingredients', []):
                        item = ingredient['item']
                        amount = ingredient.get('amount', 0)
                        
                        if item in ingredient_totals:
                            ingredient_totals[item] += amount
                        else:
                            ingredient_totals[item] = amount
        
        # Categorize ingredients
        for item, total_amount in ingredient_totals.items():
            category = self._categorize_ingredient_for_shopping(item)
            shopping_list[category][item] = f"{total_amount:.1f}g"
        
        return shopping_list
    
    def _categorize_ingredient_for_shopping(self, ingredient: str) -> str:
        """Categorize ingredient for shopping list."""
        
        # Use ingredient categories from filtering system
        for category_name, ingredients in self.filtering_system.ingredient_categories.items():
            if ingredient in ingredients:
                category_mapping = {
                    'meat': 'proteins', 'seafood': 'proteins', 'dairy': 'dairy',
                    'nuts': 'pantry', 'grains': 'grains', 'nightshades': 'vegetables'
                }
                return category_mapping.get(category_name, 'pantry')
        
        # Default categorization
        if any(word in ingredient for word in ['chicken', 'beef', 'fish', 'turkey']):
            return 'proteins'
        elif any(word in ingredient for word in ['lettuce', 'tomato', 'pepper', 'onion', 'broccoli']):
            return 'vegetables'
        elif any(word in ingredient for word in ['apple', 'banana', 'berry']):
            return 'fruits'
        elif any(word in ingredient for word in ['rice', 'bread', 'pasta', 'oats']):
            return 'grains'
        elif any(word in ingredient for word in ['milk', 'cheese', 'yogurt']):
            return 'dairy'
        else:
            return 'pantry'


def generate_flexible_meal_plan(
    calories: int = 2000,
    diet_type: str = "standard", 
    days: int = 7,
    gender: str = "women",
    user_preferences: UserPreferences = None,
    user_profile: Dict = None,
    show_stats: bool = False,
    user_id: int = None
) -> Dict[str, Any]:
    """Generate flexible meal plan with user preferences."""
    
    optimizer = FlexibleMealOptimizer(user_preferences, user_profile)
    
    return optimizer.generate_personalized_meal_plan(
        target_calories=calories,
        diet_type=diet_type,
        days=days,
        gender=gender,
        show_filtering_stats=show_stats,
        user_id=user_id
    )
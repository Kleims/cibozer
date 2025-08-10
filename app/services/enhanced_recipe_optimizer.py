"""Enhanced Recipe-Based Meal Optimizer with Cultural Authenticity."""
import random
import sys
import os
from typing import Dict, List, Any, Tuple
from copy import deepcopy

# Import our enhanced systems
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    from enhanced_meal_templates import ENHANCED_MEAL_TEMPLATES, get_meal_template
    from expanded_diet_templates import ADDITIONAL_MEAL_TEMPLATES, EXPANDED_DIET_MAPPING, get_expanded_meal_options
    from simple_everyday_meals import SIMPLE_EVERYDAY_MEALS, get_simple_meal_template
    from smart_meal_rotation import SmartMealRotationSystem, CulturalAuthenticityValidator
    from nutrition_data_enhanced import (
        INGREDIENTS_ENHANCED, 
        calculate_meal_nutrition,
        validate_daily_nutrition,
        get_sodium_level,
        get_fiber_level
    )
except ImportError as e:
    print(f"Warning: Could not import enhanced systems: {e}")
    ENHANCED_MEAL_TEMPLATES = {}
    ADDITIONAL_MEAL_TEMPLATES = {}
    SIMPLE_EVERYDAY_MEALS = {}
    EXPANDED_DIET_MAPPING = {}


class EnhancedRecipeOptimizer:
    """Recipe-based meal optimizer with cultural authenticity and variety."""
    
    def __init__(self, user_preferences: Dict = None):
        """Initialize with enhanced recipe templates and smart rotation."""
        
        # Combine all meal templates
        self.all_templates = {**ENHANCED_MEAL_TEMPLATES, **ADDITIONAL_MEAL_TEMPLATES, **SIMPLE_EVERYDAY_MEALS}
        self.diet_mapping = EXPANDED_DIET_MAPPING
        
        # Initialize smart systems
        self.rotation_system = SmartMealRotationSystem(user_preferences)
        self.cultural_validator = CulturalAuthenticityValidator()
        
        # Enhanced features
        self.ingredients = INGREDIENTS_ENHANCED if 'INGREDIENTS_ENHANCED' in globals() else {}
        self.user_preferences = user_preferences or {}
        
        # Quality metrics
        self.plan_quality_metrics = {
            'cultural_authenticity': 0.0,
            'nutritional_balance': 0.0,
            'variety_score': 0.0,
            'user_satisfaction_predicted': 0.0
        }
    
    def generate_enhanced_meal_plan(
        self,
        target_calories: int,
        diet_type: str = "standard",
        days: int = 7,
        gender: str = "women",
        restrictions: List[str] = None,
        prioritize_variety: bool = True,
        cultural_authenticity: bool = True,
        max_prep_time: int = None
    ) -> Dict[str, Any]:
        """
        Generate culturally authentic meal plan with proper recipes.
        
        Args:
            target_calories: Daily calorie target
            diet_type: Diet type (standard, vegan, vegetarian, etc.)
            days: Number of days to plan
            gender: For nutritional recommendations
            restrictions: Dietary restrictions
            prioritize_variety: Focus on meal variety
            cultural_authenticity: Enforce cultural meal appropriateness
            max_prep_time: Maximum prep time per meal (minutes)
        """
        restrictions = restrictions or []
        
        meal_plan = {
            'parameters': {
                'target_calories': target_calories,
                'diet_type': diet_type,
                'days': days,
                'gender': gender,
                'restrictions': restrictions,
                'prioritize_variety': prioritize_variety,
                'cultural_authenticity': cultural_authenticity,
                'max_prep_time': max_prep_time
            },
            'days': {},
            'recipes': {},  # Full recipe details
            'nutrition_summary': {},
            'health_warnings': [],
            'quality_metrics': {},
            'shopping_list': {},
            'meal_variety_analysis': {}
        }
        
        # Generate meal plan day by day
        for day in range(1, days + 1):
            day_plan = self._generate_enhanced_single_day(
                day,
                target_calories,
                diet_type,
                restrictions,
                max_prep_time,
                cultural_authenticity,
                prioritize_variety
            )
            
            meal_plan['days'][f'day_{day}'] = day_plan
            
            # Store full recipes
            for meal_type, meal_data in day_plan['meals'].items():
                if meal_type != 'snacks':
                    template_id = meal_data.get('template_id')
                    if template_id and template_id not in meal_plan['recipes']:
                        meal_plan['recipes'][template_id] = self._get_full_recipe(template_id)
        
        # Generate comprehensive analysis
        meal_plan['nutrition_summary'] = self._generate_nutrition_summary(meal_plan)
        meal_plan['health_warnings'] = self._generate_health_warnings(meal_plan, gender)
        meal_plan['quality_metrics'] = self._calculate_plan_quality_metrics(meal_plan)
        meal_plan['shopping_list'] = self._generate_enhanced_shopping_list(meal_plan)
        meal_plan['meal_variety_analysis'] = self._analyze_meal_variety(meal_plan)
        
        return meal_plan
    
    def _generate_enhanced_single_day(
        self,
        day_number: int,
        target_calories: int,
        diet_type: str,
        restrictions: List[str],
        max_prep_time: int,
        cultural_authenticity: bool,
        prioritize_variety: bool
    ) -> Dict[str, Any]:
        """Generate a single day with enhanced recipe selection."""
        
        day_plan = {
            'day': day_number,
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
            'cultural_authenticity_score': 0.0,
            'variety_score': 0.0
        }
        
        # Calorie distribution with some variation
        base_distribution = {'breakfast': 0.25, 'lunch': 0.35, 'dinner': 0.35, 'snacks': 0.05}
        
        # Add some variation to make meals feel less mechanical
        variation = random.uniform(-0.05, 0.05)
        meal_calories = {
            'breakfast': int(target_calories * (base_distribution['breakfast'] + variation)),
            'lunch': int(target_calories * (base_distribution['lunch'] - variation/2)),
            'dinner': int(target_calories * (base_distribution['dinner'] - variation/2)),
            'snacks': int(target_calories * base_distribution['snacks'])
        }
        
        # Generate main meals
        for meal_type in ['breakfast', 'lunch', 'dinner']:
            meal = self._select_and_generate_meal(
                meal_type,
                diet_type,
                meal_calories[meal_type],
                restrictions,
                max_prep_time,
                cultural_authenticity,
                day_number
            )
            
            if meal:
                day_plan['meals'][meal_type] = meal
                
                # Update daily totals
                for nutrient in day_plan['daily_totals']:
                    day_plan['daily_totals'][nutrient] += meal.get(nutrient, 0)
        
        # Add snacks if needed for remaining calories
        remaining_calories = target_calories - day_plan['daily_totals']['calories']
        
        if remaining_calories > 100:
            snack = self._generate_healthy_snack(
                remaining_calories,
                diet_type,
                restrictions
            )
            
            if snack:
                day_plan['meals']['snacks'].append(snack)
                for nutrient in day_plan['daily_totals']:
                    day_plan['daily_totals'][nutrient] += snack.get(nutrient, 0)
        
        # Calculate quality scores
        day_plan['cultural_authenticity_score'] = self._calculate_cultural_score(day_plan)
        day_plan['variety_score'] = self._calculate_variety_score(day_plan)
        
        return day_plan
    
    def _select_and_generate_meal(
        self,
        meal_type: str,
        diet_type: str,
        target_calories: int,
        restrictions: List[str],
        max_prep_time: int,
        cultural_authenticity: bool,
        day_number: int
    ) -> Dict[str, Any]:
        """Select and generate a specific meal using enhanced templates."""
        
        # Get available templates for this diet and meal type
        available_templates = get_expanded_meal_options(diet_type, meal_type)
        
        if not available_templates:
            return self._create_fallback_meal(meal_type, target_calories)
        
        # Filter templates based on constraints
        filtered_templates = self._filter_templates_by_constraints(
            available_templates,
            restrictions,
            max_prep_time,
            cultural_authenticity,
            meal_type
        )
        
        if not filtered_templates:
            filtered_templates = available_templates  # Fallback to unfiltered
        
        # Use smart rotation to select optimal template
        selected_template, variety_score = self.rotation_system.select_optimal_meal(
            meal_type,
            diet_type,
            filtered_templates,
            target_calories,
            day_number
        )
        
        if not selected_template:
            return self._create_fallback_meal(meal_type, target_calories)
        
        # Generate meal from template
        meal = self._generate_meal_from_template(
            selected_template,
            target_calories
        )
        
        # Track selection for future rotation decisions
        ingredients = [ing['item'] for ing in meal.get('ingredients', [])]
        self.rotation_system.track_meal_selection(selected_template, meal_type, ingredients)
        
        return meal
    
    def _filter_templates_by_constraints(
        self,
        templates: List[str],
        restrictions: List[str],
        max_prep_time: int,
        cultural_authenticity: bool,
        meal_type: str
    ) -> List[str]:
        """Filter meal templates based on user constraints."""
        
        filtered = []
        
        for template_id in templates:
            template = self._get_template_by_id(template_id)
            
            if not template:
                continue
            
            # Check prep time constraint
            if max_prep_time and template.get('prep_time', 0) > max_prep_time:
                continue
            
            # Check dietary restrictions
            template_ingredients = [ing['item'] for ing in template.get('base_ingredients', [])]
            if any(restriction in template_ingredients for restriction in restrictions):
                continue
            
            # Check cultural authenticity
            if cultural_authenticity:
                is_valid, issues = self.cultural_validator.validate_meal_authenticity(
                    template_id,
                    meal_type,
                    template.get('cuisine', 'standard'),
                    template_ingredients
                )
                
                if not is_valid:
                    continue
            
            filtered.append(template_id)
        
        return filtered
    
    def _generate_meal_from_template(
        self,
        template_id: str,
        target_calories: int
    ) -> Dict[str, Any]:
        """Generate a meal from a template, scaling portions for target calories."""
        
        template = self._get_template_by_id(template_id)
        
        if not template:
            return self._create_fallback_meal("unknown", target_calories)
        
        # Calculate template's base nutrition
        base_ingredients = template.get('base_ingredients', [])
        ingredients_with_amounts = [
            (ing['item'], ing['amount']) for ing in base_ingredients
        ]
        
        if self.ingredients:
            base_nutrition = calculate_meal_nutrition(ingredients_with_amounts)
            base_calories = base_nutrition.get('calories', 500)
            
            # Scale ingredients to match target calories
            scale_factor = target_calories / base_calories if base_calories > 0 else 1.0
            scale_factor = max(0.5, min(2.5, scale_factor))  # Reasonable scaling bounds
            
            scaled_ingredients = []
            for ing in base_ingredients:
                scaled_ing = ing.copy()
                scaled_ing['amount'] = round(ing['amount'] * scale_factor, 1)
                scaled_ingredients.append(scaled_ing)
            
            # Recalculate nutrition with scaled ingredients
            scaled_amounts = [(ing['item'], ing['amount']) for ing in scaled_ingredients]
            final_nutrition = calculate_meal_nutrition(scaled_amounts)
            
        else:
            # Fallback if nutrition data not available
            scaled_ingredients = base_ingredients
            final_nutrition = {'calories': target_calories, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0}
        
        # Build enhanced meal object
        meal = {
            'template_id': template_id,
            'name': template['name'],
            'cuisine': template.get('cuisine', 'standard'),
            'cooking_method': template.get('cooking_method', 'mixed'),
            'prep_time': template.get('prep_time', 20),
            'difficulty': template.get('difficulty', 'medium'),
            'equipment': template.get('equipment', []),
            'ingredients': scaled_ingredients,
            'cooking_instructions': template.get('cooking_instructions', []),
            'nutrition_focus': template.get('nutrition_focus', 'balanced'),
            'cultural_notes': template.get('cultural_notes', ''),
            'calories': round(final_nutrition.get('calories', target_calories)),
            'protein': round(final_nutrition.get('protein', 0), 1),
            'fat': round(final_nutrition.get('fat', 0), 1),
            'carbs': round(final_nutrition.get('carbs', 0), 1),
            'fiber': round(final_nutrition.get('fiber', 0), 1),
            'sodium': round(final_nutrition.get('sodium', 0), 1),
            'tags': template.get('tags', [])
        }
        
        return meal
    
    def _generate_healthy_snack(
        self,
        target_calories: int,
        diet_type: str,
        restrictions: List[str]
    ) -> Dict[str, Any]:
        """Generate a healthy snack based on remaining calorie needs."""
        
        # Get snack templates for this diet
        snack_templates = get_expanded_meal_options(diet_type, 'snack')
        
        if snack_templates:
            selected_template = random.choice(snack_templates)
            return self._generate_meal_from_template(selected_template, target_calories)
        
        # Fallback snack
        return {
            'name': 'Mixed Nuts and Fruit',
            'ingredients': [
                {'item': 'almonds', 'amount': 15, 'unit': 'g'},
                {'item': 'apple', 'amount': 100, 'unit': 'g'}
            ],
            'calories': target_calories,
            'protein': 5,
            'fat': 8,
            'carbs': 15,
            'fiber': 4,
            'sodium': 2,
            'prep_time': 2
        }
    
    def _get_template_by_id(self, template_id: str) -> Dict[str, Any]:
        """Get template by ID from all template sources."""
        return self.all_templates.get(template_id, {})
    
    def _get_full_recipe(self, template_id: str) -> Dict[str, Any]:
        """Get complete recipe details for a template."""
        template = self._get_template_by_id(template_id)
        
        if not template:
            return {}
        
        return {
            'name': template.get('name', ''),
            'cuisine': template.get('cuisine', ''),
            'prep_time': template.get('prep_time', 0),
            'difficulty': template.get('difficulty', 'medium'),
            'equipment': template.get('equipment', []),
            'ingredients': template.get('base_ingredients', []),
            'instructions': template.get('cooking_instructions', []),
            'nutrition_focus': template.get('nutrition_focus', ''),
            'cultural_notes': template.get('cultural_notes', ''),
            'tags': template.get('tags', [])
        }
    
    def _create_fallback_meal(self, meal_type: str, calories: int) -> Dict[str, Any]:
        """Create a basic fallback meal when templates aren't available."""
        return {
            'name': f'Simple {meal_type.title()}',
            'ingredients': [{'item': 'oats', 'amount': calories/4, 'unit': 'g'}],
            'calories': calories,
            'protein': calories * 0.15 / 4,
            'fat': calories * 0.25 / 9,
            'carbs': calories * 0.60 / 4,
            'fiber': 5.0,
            'sodium': 20,
            'prep_time': 10,
            'cooking_instructions': ['Combine ingredients', 'Cook as appropriate', 'Serve warm']
        }
    
    def _calculate_cultural_score(self, day_plan: Dict[str, Any]) -> float:
        """Calculate cultural authenticity score for the day."""
        
        total_score = 0.0
        meal_count = 0
        
        for meal_type, meal_data in day_plan['meals'].items():
            if meal_type != 'snacks' and meal_data:
                # Check if breakfast avoids pasta, etc.
                if meal_type == 'breakfast':
                    meal_name = meal_data.get('name', '').lower()
                    if 'pasta' in meal_name or 'noodle' in meal_name:
                        total_score += 0.0  # Poor cultural fit
                    else:
                        total_score += 1.0  # Good cultural fit
                else:
                    total_score += 0.8  # Neutral score for lunch/dinner
                
                meal_count += 1
        
        return total_score / max(1, meal_count)
    
    def _calculate_variety_score(self, day_plan: Dict[str, Any]) -> float:
        """Calculate variety score based on cuisines and cooking methods."""
        
        cuisines = set()
        cooking_methods = set()
        
        for meal_type, meal_data in day_plan['meals'].items():
            if meal_type != 'snacks' and meal_data:
                cuisines.add(meal_data.get('cuisine', 'standard'))
                cooking_methods.add(meal_data.get('cooking_method', 'mixed'))
        
        # Score based on variety
        cuisine_score = len(cuisines) / 3.0  # Up to 3 different cuisines per day
        cooking_score = len(cooking_methods) / 3.0  # Up to 3 different methods
        
        return min(1.0, (cuisine_score + cooking_score) / 2.0)
    
    def _generate_nutrition_summary(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive nutrition summary."""
        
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
        
        return {
            'average_daily': avg_nutrition,
            'fiber_adequacy': avg_nutrition['fiber'] / 25.0,  # Women's minimum
            'sodium_ratio': avg_nutrition['sodium'] / 2300.0,  # FDA limit
            'protein_percentage': (avg_nutrition['protein'] * 4) / avg_nutrition['calories'] * 100,
            'fat_percentage': (avg_nutrition['fat'] * 9) / avg_nutrition['calories'] * 100,
            'carb_percentage': (avg_nutrition['carbs'] * 4) / avg_nutrition['calories'] * 100
        }
    
    def _generate_health_warnings(self, meal_plan: Dict[str, Any], gender: str) -> List[Dict[str, str]]:
        """Generate health warnings based on nutrition analysis."""
        
        warnings = []
        avg_nutrition = meal_plan.get('nutrition_summary', {}).get('average_daily', {})
        
        if not avg_nutrition:
            return warnings
        
        # Use enhanced validation
        if 'validate_daily_nutrition' in globals():
            daily_warnings = validate_daily_nutrition(avg_nutrition, gender)
            warnings.extend(daily_warnings)
        
        return warnings
    
    def _calculate_plan_quality_metrics(self, meal_plan: Dict[str, Any]) -> Dict[str, float]:
        """Calculate comprehensive quality metrics for the meal plan."""
        
        total_cultural_score = 0.0
        total_variety_score = 0.0
        total_days = len(meal_plan['days'])
        
        for day_data in meal_plan['days'].values():
            total_cultural_score += day_data.get('cultural_authenticity_score', 0.0)
            total_variety_score += day_data.get('variety_score', 0.0)
        
        return {
            'cultural_authenticity': total_cultural_score / max(1, total_days),
            'variety_score': total_variety_score / max(1, total_days),
            'nutritional_balance': self._calculate_nutritional_balance_score(meal_plan),
            'user_satisfaction_predicted': self._predict_user_satisfaction(meal_plan)
        }
    
    def _calculate_nutritional_balance_score(self, meal_plan: Dict[str, Any]) -> float:
        """Calculate how well-balanced the nutrition is."""
        
        summary = meal_plan.get('nutrition_summary', {})
        
        if not summary:
            return 0.5
        
        # Check if macros are in healthy ranges
        protein_pct = summary.get('protein_percentage', 15)
        fat_pct = summary.get('fat_percentage', 30)
        carb_pct = summary.get('carb_percentage', 55)
        
        # Ideal ranges
        protein_score = 1.0 if 15 <= protein_pct <= 25 else 0.7
        fat_score = 1.0 if 25 <= fat_pct <= 35 else 0.7
        carb_score = 1.0 if 45 <= carb_pct <= 65 else 0.7
        
        fiber_adequacy = min(1.0, summary.get('fiber_adequacy', 0.5))
        sodium_score = max(0.0, 1.0 - summary.get('sodium_ratio', 0.5))
        
        return (protein_score + fat_score + carb_score + fiber_adequacy + sodium_score) / 5.0
    
    def _predict_user_satisfaction(self, meal_plan: Dict[str, Any]) -> float:
        """Predict user satisfaction based on variety and preferences."""
        
        # This is a simplified prediction - could be enhanced with ML
        variety_factor = meal_plan.get('quality_metrics', {}).get('variety_score', 0.5)
        cultural_factor = meal_plan.get('quality_metrics', {}).get('cultural_authenticity', 0.5)
        
        return (variety_factor + cultural_factor) / 2.0
    
    def _generate_enhanced_shopping_list(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Generate organized shopping list with quantities."""
        
        shopping_list = {
            'proteins': {},
            'vegetables': {},
            'fruits': {},
            'grains': {},
            'dairy': {},
            'pantry': {},
            'herbs_spices': {}
        }
        
        # Aggregate ingredients across all days
        ingredient_totals = {}
        
        for day_data in meal_plan['days'].values():
            for meal_type, meal_data in day_data['meals'].items():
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
            category = self._categorize_ingredient(item)
            shopping_list[category][item] = f"{total_amount:.1f}g"
        
        return shopping_list
    
    def _categorize_ingredient(self, ingredient: str) -> str:
        """Categorize ingredient for shopping list."""
        
        if self.ingredients and ingredient in self.ingredients:
            category = self.ingredients[ingredient].get('category', 'pantry')
            category_mapping = {
                'protein': 'proteins',
                'vegetable': 'vegetables', 
                'fruit': 'fruits',
                'grain': 'grains',
                'dairy': 'dairy',
                'nuts': 'pantry',
                'oil': 'pantry',
                'sauce': 'pantry'
            }
            return category_mapping.get(category, 'pantry')
        
        # Fallback categorization
        if any(word in ingredient for word in ['chicken', 'beef', 'fish', 'tofu', 'beans']):
            return 'proteins'
        elif any(word in ingredient for word in ['lettuce', 'tomato', 'pepper', 'onion']):
            return 'vegetables'
        elif any(word in ingredient for word in ['apple', 'banana', 'berry']):
            return 'fruits'
        elif any(word in ingredient for word in ['rice', 'bread', 'pasta', 'oats']):
            return 'grains'
        elif any(word in ingredient for word in ['milk', 'cheese', 'yogurt']):
            return 'dairy'
        else:
            return 'pantry'
    
    def _analyze_meal_variety(self, meal_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze meal variety across the plan."""
        
        cuisines = set()
        cooking_methods = set()
        meal_names = set()
        
        for day_data in meal_plan['days'].values():
            for meal_type, meal_data in day_data['meals'].items():
                if meal_type != 'snacks' and meal_data:
                    cuisines.add(meal_data.get('cuisine', 'standard'))
                    cooking_methods.add(meal_data.get('cooking_method', 'mixed'))
                    meal_names.add(meal_data.get('name', ''))
        
        return {
            'unique_cuisines': len(cuisines),
            'cuisine_list': list(cuisines),
            'unique_cooking_methods': len(cooking_methods),
            'cooking_methods': list(cooking_methods),
            'unique_meals': len(meal_names),
            'variety_score': len(meal_names) / (len(meal_plan['days']) * 3)  # meals per day
        }


def generate_enhanced_recipe_meal_plan(
    calories: int = 2000,
    diet_type: str = "standard",
    days: int = 7,
    gender: str = "women",
    user_preferences: Dict = None,
    max_prep_time: int = None
) -> Dict[str, Any]:
    """Quick function to generate enhanced recipe-based meal plan."""
    
    optimizer = EnhancedRecipeOptimizer(user_preferences)
    
    return optimizer.generate_enhanced_meal_plan(
        target_calories=calories,
        diet_type=diet_type,
        days=days,
        gender=gender,
        prioritize_variety=True,
        cultural_authenticity=True,
        max_prep_time=max_prep_time
    )
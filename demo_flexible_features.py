#!/usr/bin/env python3
"""Demo the key flexible features of the meal planning system."""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

try:
    from user_preferences_system import UserPreferences, get_preset_profile
    from flexible_meal_optimizer import FlexibleMealOptimizer
    from enhanced_meal_templates import ENHANCED_MEAL_TEMPLATES
    from simple_everyday_meals import SIMPLE_EVERYDAY_MEALS
    from expanded_diet_templates import ADDITIONAL_MEAL_TEMPLATES
    
    print("Cibozer Flexible Meal Planning System Demo")
    print("=" * 55)
    
    # Show total meal options available
    total_meals = len(ENHANCED_MEAL_TEMPLATES) + len(SIMPLE_EVERYDAY_MEALS) + len(ADDITIONAL_MEAL_TEMPLATES)
    print(f"\nTotal meal templates available: {total_meals}")
    print("Categories:")
    print(f"- Enhanced cuisine-specific meals: {len(ENHANCED_MEAL_TEMPLATES)}")
    print(f"- Additional variety meals: {len(ADDITIONAL_MEAL_TEMPLATES)}")  
    print(f"- Simple everyday meals: {len(SIMPLE_EVERYDAY_MEALS)}")
    
    # Demo 1: Quick meals for busy people
    print(f"\n" + "="*55)
    print("DEMO 1: BUSY PROFESSIONAL - Quick meals only")
    print("="*55)
    
    busy_prefs = UserPreferences()
    busy_prefs.max_prep_time = 15  # Only meals that take 15 minutes or less
    busy_prefs.preferred_tags = {"quick", "portable", "easy"}
    
    optimizer = FlexibleMealOptimizer(busy_prefs)
    
    # Show which meals would be available
    all_meals = {**ENHANCED_MEAL_TEMPLATES, **ADDITIONAL_MEAL_TEMPLATES, **SIMPLE_EVERYDAY_MEALS}
    quick_meals = optimizer.filtering_system.filter_meals(all_meals)
    
    print(f"\nOut of {total_meals} total meals, {len(quick_meals)} meet the criteria:")
    
    quick_by_type = {"breakfast": [], "lunch": [], "dinner": [], "snack": []}
    for meal_id, meal_data in quick_meals.items():
        meal_type = meal_data.get('meal_type', 'unknown')
        if meal_type in quick_by_type:
            quick_by_type[meal_type].append({
                'name': meal_data['name'],
                'prep_time': meal_data.get('prep_time', 0),
                'cuisine': meal_data.get('cuisine', 'unknown')
            })
    
    for meal_type, meals in quick_by_type.items():
        if meals:
            print(f"\n{meal_type.upper()} options ({len(meals)}):")
            for meal in meals[:3]:  # Show first 3
                print(f"  - {meal['name']} ({meal['prep_time']} min, {meal['cuisine']})")
            if len(meals) > 3:
                print(f"  ... and {len(meals) - 3} more")
    
    # Demo 2: Dietary restrictions
    print(f"\n" + "="*55)
    print("DEMO 2: DIETARY RESTRICTIONS - Vegetarian + No Dairy")
    print("="*55)
    
    restricted_prefs = UserPreferences()
    restricted_prefs.excluded_ingredients = {"dairy", "milk", "cheese", "yogurt", "meat", "chicken", "beef", "fish"}
    
    optimizer = FlexibleMealOptimizer(restricted_prefs)
    filtered_meals = optimizer.filtering_system.filter_meals(all_meals)
    
    print(f"\nOut of {total_meals} total meals, {len(filtered_meals)} are vegetarian and dairy-free:")
    
    # Show examples by meal type
    filtered_by_type = {"breakfast": [], "lunch": [], "dinner": []}
    for meal_id, meal_data in filtered_meals.items():
        meal_type = meal_data.get('meal_type', 'unknown')
        if meal_type in filtered_by_type:
            ingredients = [ing['item'] for ing in meal_data.get('base_ingredients', [])]
            filtered_by_type[meal_type].append({
                'name': meal_data['name'],
                'cuisine': meal_data.get('cuisine', 'unknown'),
                'main_ingredients': ingredients[:3]
            })
    
    for meal_type, meals in filtered_by_type.items():
        if meals:
            print(f"\n{meal_type.upper()} ({len(meals)} options):")
            for meal in meals[:2]:
                ingredients_str = ', '.join([ing.replace('_', ' ').title() for ing in meal['main_ingredients']])
                print(f"  - {meal['name']} ({meal['cuisine']})")
                print(f"    Key ingredients: {ingredients_str}")
    
    # Demo 3: Cuisine preferences
    print(f"\n" + "="*55)
    print("DEMO 3: CUISINE PREFERENCES - Asian & Mediterranean Only")
    print("="*55)
    
    cuisine_prefs = UserPreferences()
    cuisine_prefs.preferred_cuisines = {"asian", "korean", "japanese", "thai", "mediterranean", "italian"}
    
    optimizer = FlexibleMealOptimizer(cuisine_prefs)
    
    # Count meals by preferred cuisines
    cuisine_counts = {}
    for meal_id, meal_data in all_meals.items():
        cuisine = meal_data.get('cuisine', 'unknown')
        if cuisine in cuisine_prefs.preferred_cuisines:
            if cuisine not in cuisine_counts:
                cuisine_counts[cuisine] = []
            cuisine_counts[cuisine].append(meal_data['name'])
    
    print(f"\nMeals available in preferred cuisines:")
    for cuisine, meal_names in cuisine_counts.items():
        print(f"\n{cuisine.upper()} cuisine ({len(meal_names)} meals):")
        for name in meal_names[:3]:
            print(f"  - {name}")
        if len(meal_names) > 3:
            print(f"  ... and {len(meal_names) - 3} more")
    
    # Demo 4: Show flexibility in action
    print(f"\n" + "="*55) 
    print("DEMO 4: FLEXIBILITY SHOWCASE")
    print("="*55)
    
    print("\nThe system can filter by any combination of:")
    print("\nINGREDIENT FILTERS:")
    print("- Allergies: exclude nuts, dairy, shellfish, etc.")
    print("- Preferences: prefer chicken, avoid mushrooms, love pasta")
    print("- Categories: exclude all 'spicy' foods, prefer 'comfort' foods")
    
    print("\nTIME & DIFFICULTY FILTERS:")
    print("- Max prep time: 'only meals under 20 minutes'")
    print("- Min prep time: 'I want complex meals that take effort'")
    print("- Difficulty: 'only very easy meals' or 'I like challenges'")
    
    print("\nCUISINE & STYLE FILTERS:")
    print("- Preferred cuisines: 'only Italian and Mexican'")
    print("- Excluded cuisines: 'no spicy Asian food'")
    print("- Cooking methods: 'no baking, stovetop only'")
    
    print("\nEQUIPMENT FILTERS:")
    print("- Available equipment: 'I only have microwave and stovetop'")
    print("- Excluded equipment: 'no oven recipes'")
    
    print("\nNUTRITIONAL FILTERS:")
    print("- High protein meals only")
    print("- Low sodium for health reasons")  
    print("- High fiber for digestive health")
    print("- Low carb for weight management")
    
    print("\nPRESET PROFILES:")
    print("- Busy Professional: Quick, portable meals")
    print("- Health Focused: Nutritionally optimized")
    print("- Comfort Food Lover: Familiar, satisfying meals")
    print("- Adventurous Eater: International variety")
    print("- Minimal Equipment: Simple cooking methods")
    
    print(f"\nWith {total_meals} base meal templates and comprehensive filtering,")
    print("the system can create highly personalized meal plans that respect")
    print("individual preferences, restrictions, and lifestyle needs!")
    
    print("\nFlexible System Demo: COMPLETE")
    
except ImportError as e:
    print(f"Import Error: {e}")
except Exception as e:
    print(f"Demo Error: {e}")
    import traceback
    traceback.print_exc()
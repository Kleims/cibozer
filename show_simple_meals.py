#!/usr/bin/env python3
"""Show examples of simple meal options now available."""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

try:
    from simple_everyday_meals import SIMPLE_EVERYDAY_MEALS
    from expanded_diet_templates import EXPANDED_DIET_MAPPING
    
    print("Simple Everyday Meals Now Available")
    print("=" * 45)
    
    # Show simple meal examples by type
    meal_types = ["breakfast", "lunch", "dinner", "snack"]
    
    for meal_type in meal_types:
        print(f"\n{meal_type.upper()} - Simple Options:")
        
        # Get simple meals for this type
        simple_meals = [meal_id for meal_id, meal_data in SIMPLE_EVERYDAY_MEALS.items() 
                       if meal_data.get('meal_type') == meal_type]
        
        for meal_id in simple_meals:
            meal = SIMPLE_EVERYDAY_MEALS[meal_id]
            prep_time = meal.get('prep_time', 0)
            difficulty = meal.get('difficulty', 'unknown')
            
            print(f"  • {meal['name']}")
            print(f"    Prep: {prep_time} min, Difficulty: {difficulty}")
            
            # Show first few ingredients
            ingredients = meal.get('base_ingredients', [])[:3]
            ingredient_names = [ing['item'].replace('_', ' ').title() for ing in ingredients]
            print(f"    Main ingredients: {', '.join(ingredient_names)}")
            
            # Show first cooking instruction
            instructions = meal.get('cooking_instructions', [])
            if instructions:
                print(f"    Start: {instructions[0]}")
            print()
    
    print("\nDiet Integration Examples:")
    print("-" * 30)
    
    # Show how simple meals are integrated into diet types
    for diet_type in ["standard", "vegetarian"]:
        print(f"\n{diet_type.upper()} Diet - Sample Options:")
        
        meals_in_diet = EXPANDED_DIET_MAPPING.get(diet_type, {})
        breakfast_options = meals_in_diet.get('breakfast', [])
        
        # Show mix of simple and cuisine-specific
        simple_options = [opt for opt in breakfast_options if opt in SIMPLE_EVERYDAY_MEALS]
        cuisine_options = [opt for opt in breakfast_options if opt not in SIMPLE_EVERYDAY_MEALS]
        
        print(f"  Breakfast - {len(breakfast_options)} total options:")
        print(f"    Simple: {', '.join(simple_options[:3])}...")
        print(f"    Cuisine-specific: {', '.join(cuisine_options[:3])}...")
    
    print(f"\nTotal Meal Templates Available: {len(SIMPLE_EVERYDAY_MEALS)} simple + cuisine-specific options")
    print("✓ System now balances simple everyday meals with cuisine-specific options")
    
except ImportError as e:
    print(f"Import Error: {e}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
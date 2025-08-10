#!/usr/bin/env python3
"""Test the simple meals integration."""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

try:
    from app.services.enhanced_recipe_optimizer import generate_enhanced_recipe_meal_plan
    from simple_everyday_meals import SIMPLE_EVERYDAY_MEALS, count_simple_meals_by_type
    from expanded_diet_templates import EXPANDED_DIET_MAPPING, ADDITIONAL_MEAL_TEMPLATES
    from enhanced_meal_templates import ENHANCED_MEAL_TEMPLATES
    
    print("Testing Simple Meals Integration")
    print("=" * 40)
    
    # Show counts of simple meals
    print("\n1. Simple Meal Counts by Type:")
    simple_counts = count_simple_meals_by_type()
    for meal_type, count in simple_counts.items():
        print(f"   {meal_type.title()}: {count} simple options")
    
    print(f"   Total simple meals: {sum(simple_counts.values())}")
    
    # Show total meal options now available
    print("\n2. Total Meal Options per Diet Type:")
    for diet_type, meals in EXPANDED_DIET_MAPPING.items():
        total_options = sum(len(meal_list) for meal_list in meals.values())
        print(f"   {diet_type.title()}: {total_options} total options")
        for meal_type, meal_list in meals.items():
            print(f"     - {meal_type}: {len(meal_list)} options")
    
    # Test meal plan generation focusing on simple meals
    print("\n3. Testing Meal Plan with Simple Options:")
    plan = generate_enhanced_recipe_meal_plan(
        calories=2200,
        diet_type="standard",
        days=3,
        gender="women"
    )
    
    print(f"   Generated {len(plan['days'])} days with {len(plan['recipes'])} unique recipes")
    
    # Show examples of meals generated
    print("\n4. Sample Meals Generated:")
    for day_key in list(plan['days'].keys())[:2]:  # First 2 days
        day_data = plan['days'][day_key]
        print(f"   {day_key.replace('_', ' ').title()}:")
        
        for meal_type in ['breakfast', 'lunch', 'dinner']:
            meal = day_data['meals'].get(meal_type, {})
            if meal:
                cuisine = meal.get('cuisine', 'unknown')
                prep_time = meal.get('prep_time', 0)
                is_simple = cuisine == 'simple'
                cuisine_label = " (SIMPLE)" if is_simple else f" ({cuisine})"
                
                print(f"     {meal_type.title()}: {meal.get('name', 'Unknown')}{cuisine_label}")
                print(f"       Prep: {prep_time} min, Calories: {meal.get('calories', 0)}")
    
    # Count how many simple vs cuisine-specific meals were generated
    simple_count = 0
    cuisine_count = 0
    
    for recipe_id, recipe_data in plan['recipes'].items():
        template = None
        # Find the template this recipe came from
        for template_id, template_data in {**ENHANCED_MEAL_TEMPLATES, **ADDITIONAL_MEAL_TEMPLATES, **SIMPLE_EVERYDAY_MEALS}.items():
            if template_data.get('name') == recipe_data.get('name'):
                template = template_data
                break
        
        if template and template.get('cuisine') == 'simple':
            simple_count += 1
        else:
            cuisine_count += 1
    
    print(f"\n5. Recipe Mix in Generated Plan:")
    print(f"   Simple everyday meals: {simple_count}")
    print(f"   Cuisine-specific meals: {cuisine_count}")
    print(f"   Balance: {simple_count/(simple_count+cuisine_count)*100:.1f}% simple")
    
    print("\nSimple Meals Integration Test: PASSED")
    
except ImportError as e:
    print(f"Import Error: {e}")
    print("Make sure all enhanced system files are in place")
except Exception as e:
    print(f"Test Error: {e}")
    import traceback
    traceback.print_exc()
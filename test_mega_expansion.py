#!/usr/bin/env python3
"""Test and showcase the massively expanded meal template collection."""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

try:
    from mega_template_integration import (
        MEGA_MEAL_TEMPLATES, 
        MEGA_DIET_MAPPING,
        get_comprehensive_stats,
        search_templates_by_tag,
        get_templates_by_prep_time,
        get_templates_by_difficulty
    )
    
    print("CIBOZER MEGA MEAL TEMPLATE EXPANSION")
    print("=" * 60)
    
    # Get comprehensive statistics
    stats = get_comprehensive_stats()
    
    print(f"\nTOTAL MEAL TEMPLATES: {stats['total']}")
    print("=" * 40)
    
    print("\nBREAKDOWN BY MEAL TYPE:")
    for meal_type, count in sorted(stats['by_meal_type'].items()):
        print(f"  {meal_type.title()}: {count} options")
    
    print(f"\nCUISINE DIVERSITY: {stats['cuisine_diversity']} different cuisines")
    print("\nTOP CUISINES:")
    sorted_cuisines = sorted(stats['by_cuisine'].items(), key=lambda x: x[1], reverse=True)
    for cuisine, count in sorted_cuisines[:10]:
        print(f"  {cuisine.title().replace('_', ' ')}: {count} recipes")
    
    print("\nDIET TYPE COVERAGE:")
    for diet_type, count in sorted(stats['by_diet'].items()):
        print(f"  {diet_type.title()}: {count} total options")
        
        # Show breakdown by meal type
        diet_meals = MEGA_DIET_MAPPING.get(diet_type, {})
        for meal_type in ['breakfast', 'lunch', 'dinner', 'snack']:
            meal_count = len(diet_meals.get(meal_type, []))
            if meal_count > 0:
                print(f"    - {meal_type}: {meal_count}")
    
    print(f"\nPREP TIME DISTRIBUTION:")
    for time_range, count in stats['prep_time_distribution'].items():
        time_label = time_range.replace('_', ' ').replace('under', 'Under').replace('over', 'Over')
        print(f"  {time_label} minutes: {count} recipes")
    
    print(f"\nDIFFICULTY DISTRIBUTION:")
    for difficulty, count in sorted(stats['difficulty_distribution'].items()):
        print(f"  {difficulty.title().replace('_', ' ')}: {count} recipes")
    
    # Show some interesting searches
    print("\n" + "=" * 60)
    print("SEARCH EXAMPLES")
    print("=" * 60)
    
    # Quick meals
    quick_meals = get_templates_by_prep_time(15)
    print(f"\nQUICK MEALS (15 minutes or less): {len(quick_meals)} options")
    quick_examples = list(quick_meals.keys())[:5]
    for meal_id in quick_examples:
        meal = quick_meals[meal_id]
        print(f"  - {meal['name']} ({meal['prep_time']} min, {meal['cuisine']})")
    if len(quick_meals) > 5:
        print(f"  ... and {len(quick_meals) - 5} more!")
    
    # Comfort food
    comfort_meals = search_templates_by_tag('comfort_food')
    print(f"\nCOMFORT FOOD OPTIONS: {len(comfort_meals)} recipes")
    comfort_examples = list(comfort_meals.keys())[:5]
    for meal_id in comfort_examples:
        meal = comfort_meals[meal_id]
        print(f"  - {meal['name']} ({meal['cuisine']} cuisine)")
    
    # High protein options
    protein_meals = search_templates_by_tag('high_protein')
    print(f"\nHIGH PROTEIN OPTIONS: {len(protein_meals)} recipes")
    protein_examples = list(protein_meals.keys())[:5]
    for meal_id in protein_examples:
        meal = protein_meals[meal_id]
        print(f"  - {meal['name']} ({meal.get('prep_time', '?')} min)")
    
    # Very easy recipes
    easy_meals = get_templates_by_difficulty('very_easy')
    print(f"\nVERY EASY RECIPES: {len(easy_meals)} options")
    easy_examples = list(easy_meals.keys())[:5]
    for meal_id in easy_examples:
        meal = easy_meals[meal_id]
        print(f"  - {meal['name']} ({meal['cuisine']})")
    
    # Show some specific examples
    print("\n" + "=" * 60)
    print("RECIPE SHOWCASE")
    print("=" * 60)
    
    # Show a few interesting recipes
    showcase_recipes = [
        'vietnamese_pho_bowl',
        'osso_buco', 
        'general_tsos_chicken',
        'chocolate_avocado_mousse',
        'japanese_onigiri'
    ]
    
    for recipe_id in showcase_recipes:
        if recipe_id in MEGA_MEAL_TEMPLATES:
            recipe = MEGA_MEAL_TEMPLATES[recipe_id]
            print(f"\n{recipe['name'].upper()}")
            print(f"Cuisine: {recipe['cuisine'].replace('_', ' ').title()}")
            print(f"Prep Time: {recipe.get('prep_time', '?')} minutes")
            print(f"Difficulty: {recipe.get('difficulty', 'medium').replace('_', ' ').title()}")
            
            # Show first few ingredients
            ingredients = recipe.get('base_ingredients', [])[:4]
            if ingredients:
                ing_names = [ing['item'].replace('_', ' ').title() for ing in ingredients]
                print(f"Key Ingredients: {', '.join(ing_names)}")
            
            # Show first cooking instruction
            instructions = recipe.get('cooking_instructions', [])
            if instructions:
                print(f"Starts with: {instructions[0]}")
            
            # Show tags
            tags = recipe.get('tags', [])
            if tags:
                print(f"Tags: {', '.join(tags[:5])}")
    
    print("\n" + "=" * 60)
    print("SYSTEM CAPABILITIES")
    print("=" * 60)
    
    print(f"\nWith {stats['total']} meal templates, the system can:")
    print(f"  - Generate meal plans for {len(MEGA_DIET_MAPPING)} different diet types")
    print(f"  - Accommodate {stats['cuisine_diversity']} different cuisine preferences")
    print(f"  - Provide options for every skill level (very easy to hard)")
    print(f"  - Offer recipes from {stats['prep_time_distribution']['under_15']} quick (under 15 min) to elaborate")
    print(f"  - Support filtering by ingredients, time, difficulty, cuisine, tags")
    print(f"  - Create thousands of unique meal plan combinations")
    
    print("\nTAG-BASED FILTERING EXAMPLES:")
    interesting_tags = ['quick', 'comfort_food', 'high_protein', 'vegan', 'spicy', 
                       'one_pan', 'weekend', 'elegant', 'kid_friendly', 'portable']
    
    for tag in interesting_tags:
        matching = search_templates_by_tag(tag)
        print(f"  '{tag}': {len(matching)} recipes available")
    
    print(f"\nMEGA EXPANSION TEST: PASSED")
    print(f"System now has {stats['total']} templates vs original ~12!")
    print(f"That's a {stats['total'] // 12}x expansion in meal variety!")
    
except ImportError as e:
    print(f"Import Error: {e}")
    print("Make sure all template expansion files are in place")
except Exception as e:
    print(f"Test Error: {e}")
    import traceback
    traceback.print_exc()
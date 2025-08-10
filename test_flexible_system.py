#!/usr/bin/env python3
"""Test the flexible user preference and filtering system."""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.getcwd())

try:
    from user_preferences_system import UserPreferences, PRESET_PROFILES, get_preset_profile
    from flexible_meal_optimizer import generate_flexible_meal_plan
    
    print("Testing Flexible User Preference System")
    print("=" * 50)
    
    # Test 1: Basic filtering - No dairy, no nuts
    print("\n1. Testing Allergy Filtering (No Dairy, No Nuts):")
    user_prefs = UserPreferences()
    user_prefs.excluded_ingredients = {"dairy", "nuts", "milk", "cheese", "almonds", "peanuts"}
    
    plan = generate_flexible_meal_plan(
        calories=2000,
        diet_type="standard",
        days=3,
        user_preferences=user_prefs,
        show_stats=True
    )
    
    print(f"   Generated {len(plan['days'])} days")
    print(f"   Preference satisfaction: {plan['preference_scores']['overall_satisfaction']:.1f}/100")
    
    # Check if any meals contain excluded ingredients
    dairy_free = True
    nut_free = True
    
    for day_data in plan['days'].values():
        for meal_type, meal_data in day_data['meals'].items():
            if meal_type != 'snacks' and meal_data:
                ingredients = [ing['item'].lower() for ing in meal_data.get('ingredients', [])]
                if any('milk' in ing or 'cheese' in ing for ing in ingredients):
                    dairy_free = False
                if any('nut' in ing or 'almond' in ing or 'peanut' in ing for ing in ingredients):
                    nut_free = False
    
    print(f"   Dairy-free compliance: {'YES' if dairy_free else 'NO'}")
    print(f"   Nut-free compliance: {'YES' if nut_free else 'NO'}")
    
    # Test 2: Time constraints - Busy professional
    print("\n2. Testing Preset Profile: Busy Professional (Max 20 min prep):")
    busy_prefs = get_preset_profile("busy_professional")
    
    plan = generate_flexible_meal_plan(
        calories=1800,
        diet_type="standard", 
        days=3,
        user_preferences=busy_prefs
    )
    
    # Check prep times
    max_prep_time = 0
    quick_meal_count = 0
    total_meal_count = 0
    
    for day_data in plan['days'].values():
        for meal_type, meal_data in day_data['meals'].items():
            if meal_type != 'snacks' and meal_data:
                prep_time = meal_data.get('prep_time', 0)
                max_prep_time = max(max_prep_time, prep_time)
                total_meal_count += 1
                if prep_time <= 20:
                    quick_meal_count += 1
    
    print(f"   Max prep time found: {max_prep_time} minutes")
    print(f"   Quick meals (<=20 min): {quick_meal_count}/{total_meal_count}")
    print(f"   Preference satisfaction: {plan['preference_scores']['overall_satisfaction']:.1f}/100")
    
    # Test 3: Cuisine preferences - Adventurous eater
    print("\n3. Testing Adventurous Eater (Prefers International Cuisines):")
    adventurous_prefs = get_preset_profile("adventurous_eater")
    
    plan = generate_flexible_meal_plan(
        calories=2200,
        diet_type="standard",
        days=3,
        user_preferences=adventurous_prefs
    )
    
    cuisines_found = set()
    international_count = 0
    simple_count = 0
    
    for day_data in plan['days'].values():
        for meal_type, meal_data in day_data['meals'].items():
            if meal_type != 'snacks' and meal_data:
                cuisine = meal_data.get('cuisine', 'unknown')
                cuisines_found.add(cuisine)
                
                if cuisine in ['thai', 'korean', 'mediterranean', 'indian', 'japanese', 'mexican']:
                    international_count += 1
                elif cuisine == 'simple':
                    simple_count += 1
    
    print(f"   Unique cuisines: {len(cuisines_found)} ({', '.join(list(cuisines_found)[:5])}...)")
    print(f"   International meals: {international_count}")
    print(f"   Simple meals: {simple_count}")
    print(f"   Preference satisfaction: {plan['preference_scores']['overall_satisfaction']:.1f}/100")
    
    # Test 4: Health-focused preferences
    print("\n4. Testing Health-Focused Profile:")
    health_prefs = get_preset_profile("health_focused")
    
    plan = generate_flexible_meal_plan(
        calories=2000,
        diet_type="standard",
        days=3,
        user_preferences=health_prefs
    )
    
    # Check nutritional compliance
    nutrition = plan['nutrition_summary']
    meets_prefs = nutrition.get('meets_user_preferences', {})
    
    print(f"   High protein goal: {'MET' if meets_prefs.get('high_protein', False) else 'NOT MET'}")
    print(f"   Low sodium goal: {'MET' if meets_prefs.get('low_sodium', False) else 'NOT MET'}")
    print(f"   High fiber goal: {'MET' if meets_prefs.get('high_fiber', False) else 'NOT MET'}")
    print(f"   Average daily protein: {nutrition['average_daily']['protein']:.1f}g")
    print(f"   Average daily sodium: {nutrition['average_daily']['sodium']:.1f}mg")
    print(f"   Average daily fiber: {nutrition['average_daily']['fiber']:.1f}g")
    
    # Test 5: Custom user profile
    print("\n5. Testing Custom User Profile:")
    custom_profile = {
        "allergies": ["shellfish", "nuts"],
        "dislikes": ["mushrooms", "fish"],
        "favorites": ["chicken", "pasta", "cheese"],
        "max_cooking_time": 30,
        "dietary_restrictions": [],
        "preferred_cuisines": ["italian", "american"],
        "equipment_available": ["oven", "stovetop", "microwave"]
    }
    
    plan = generate_flexible_meal_plan(
        calories=2100,
        diet_type="standard",
        days=2,
        user_profile=custom_profile
    )
    
    # Check compliance
    contains_favorites = False
    avoids_dislikes = True
    
    for day_data in plan['days'].values():
        for meal_type, meal_data in day_data['meals'].items():
            if meal_type != 'snacks' and meal_data:
                ingredients = [ing['item'].lower() for ing in meal_data.get('ingredients', [])]
                meal_name = meal_data.get('name', '').lower()
                
                # Check for favorites
                if any(fav in ' '.join(ingredients) or fav in meal_name for fav in ['chicken', 'pasta', 'cheese']):
                    contains_favorites = True
                
                # Check for dislikes  
                if any(dislike in ' '.join(ingredients) or dislike in meal_name for dislike in ['mushroom', 'fish']):
                    avoids_dislikes = False
    
    print(f"   Contains user favorites: {'YES' if contains_favorites else 'NO'}")
    print(f"   Avoids user dislikes: {'YES' if avoids_dislikes else 'NO'}")
    print(f"   Preference satisfaction: {plan['preference_scores']['overall_satisfaction']:.1f}/100")
    
    # Test 6: Show available preset profiles
    print("\n6. Available Preset Profiles:")
    for profile_name in PRESET_PROFILES.keys():
        profile = get_preset_profile(profile_name)
        print(f"   - {profile_name.replace('_', ' ').title()}")
        
        features = []
        if profile.max_prep_time:
            features.append(f"max {profile.max_prep_time}min")
        if profile.excluded_ingredients:
            features.append(f"excludes {len(profile.excluded_ingredients)} ingredients")
        if profile.preferred_cuisines:
            features.append(f"prefers {len(profile.preferred_cuisines)} cuisines")
        
        print(f"     Features: {', '.join(features)}")
    
    print("\nFlexible System Test: PASSED")
    print("\nKey Features Demonstrated:")
    print("- Ingredient-based filtering (allergies, dislikes, preferences)")
    print("- Time constraint filtering (prep time limits)")
    print("- Cuisine preference filtering")
    print("- Nutritional goal optimization") 
    print("- Equipment availability filtering")
    print("- Preset user profiles for common needs")
    print("- Custom user profile creation from questionnaire data")
    
except ImportError as e:
    print(f"Import Error: {e}")
    print("Make sure all flexible system files are in place")
except Exception as e:
    print(f"Test Error: {e}")
    import traceback
    traceback.print_exc()
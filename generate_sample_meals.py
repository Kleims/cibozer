#!/usr/bin/env python3
"""Generate sample meal plans to show what the system creates."""

import sys
import os
import json

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def generate_diet_specific_examples():
    """Generate meal plans for different diet types."""
    
    print("GENERATING SAMPLE MEAL PLANS")
    print("=" * 50)
    
    try:
        from app.services.enhanced_nutrition_optimizer import EnhancedNutritionOptimizer
        
        optimizer = EnhancedNutritionOptimizer()
        
        diet_types = [
            ("standard", "Standard Diet"),
            ("vegan", "Vegan Diet"), 
            ("keto", "Ketogenic Diet"),
            ("mediterranean", "Mediterranean Diet")
        ]
        
        all_examples = {}
        
        for diet_code, diet_name in diet_types:
            print(f"\n{diet_name.upper()}")
            print("-" * 30)
            
            try:
                meal_plan = optimizer.generate_meal_plan(
                    target_calories=2000,
                    diet_type=diet_code,
                    days=2,  # Just 2 days for sampling
                    gender="women",
                    prioritize_fiber=True,
                    sodium_conscious=True
                )
                
                # Extract meal names and basic info
                diet_meals = []
                
                for day_key, day_data in meal_plan['days'].items():
                    day_num = day_key.split('_')[1]
                    print(f"\n  Day {day_num}:")
                    
                    for meal_type, meal_data in day_data['meals'].items():
                        if meal_type == 'snacks':
                            for i, snack in enumerate(meal_data):
                                meal_name = snack.get('name', 'Unknown Snack')
                                ingredients = [ing['item'] for ing in snack.get('ingredients', [])]
                                print(f"    Snack {i+1}: {meal_name}")
                                print(f"      Ingredients: {', '.join(ingredients[:3])}...")
                                diet_meals.append({
                                    'meal_type': f'snack_{i+1}',
                                    'name': meal_name,
                                    'ingredients': ingredients,
                                    'calories': snack.get('calories', 0),
                                    'fiber': snack.get('fiber', 0),
                                    'sodium': snack.get('sodium', 0)
                                })
                        else:
                            meal_name = meal_data.get('name', f'Unknown {meal_type.title()}')
                            ingredients = [ing['item'] for ing in meal_data.get('ingredients', [])]
                            
                            if meal_name != f'Unknown {meal_type.title()}':  # Only show real meals
                                print(f"    {meal_type.title()}: {meal_name}")
                                print(f"      Ingredients: {', '.join(ingredients[:4])}...")
                                print(f"      Nutrition: {meal_data.get('calories', 0):.0f} cal, {meal_data.get('fiber', 0):.1f}g fiber, {meal_data.get('sodium', 0):.0f}mg sodium")
                                
                                diet_meals.append({
                                    'meal_type': meal_type,
                                    'name': meal_name,
                                    'ingredients': ingredients,
                                    'calories': meal_data.get('calories', 0),
                                    'fiber': meal_data.get('fiber', 0),
                                    'sodium': meal_data.get('sodium', 0)
                                })
                
                all_examples[diet_code] = {
                    'diet_name': diet_name,
                    'meals': diet_meals,
                    'summary': meal_plan.get('nutrition_summary', {}),
                    'health_warnings': meal_plan.get('health_warnings', [])
                }
                
            except Exception as e:
                print(f"    ERROR: Could not generate {diet_name} meals: {e}")
                continue
        
        # Save detailed results
        with open("sample_meal_examples.json", "w") as f:
            json.dump(all_examples, f, indent=2, default=str)
        
        print(f"\n\nDETAILED RESULTS SAVED: sample_meal_examples.json")
        
        return all_examples
        
    except ImportError as e:
        print(f"Could not import enhanced optimizer: {e}")
        return None

def show_meal_variety_summary(examples):
    """Show a summary of meal variety across all diets."""
    
    if not examples:
        return
    
    print(f"\n\nMEAL VARIETY SUMMARY")
    print("=" * 50)
    
    all_meals = {}
    
    for diet_code, diet_data in examples.items():
        for meal in diet_data.get('meals', []):
            meal_type = meal['meal_type']
            meal_name = meal['name']
            
            if meal_type not in all_meals:
                all_meals[meal_type] = set()
            
            all_meals[meal_type].add(meal_name)
    
    for meal_type, names in all_meals.items():
        print(f"\n{meal_type.upper()} OPTIONS ({len(names)}):")
        for name in sorted(names):
            print(f"  • {name}")
    
    print(f"\nTOTAL UNIQUE MEALS: {sum(len(names) for names in all_meals.values())}")

def analyze_common_ingredients():
    """Show the most commonly used ingredients across meal types."""
    
    print(f"\n\nMOST COMMON INGREDIENTS")
    print("=" * 50)
    
    try:
        from nutrition_data_enhanced import INGREDIENTS_ENHANCED
        
        # Categorize ingredients by type
        by_category = {}
        fiber_champions = []
        sodium_watch = []
        
        for ingredient, data in INGREDIENTS_ENHANCED.items():
            category = data.get('category', 'other')
            
            if category not in by_category:
                by_category[category] = []
            
            by_category[category].append(ingredient)
            
            # Track high fiber ingredients
            if data.get('fiber', 0) >= 5.0:
                fiber_champions.append((ingredient, data['fiber']))
            
            # Track high sodium ingredients  
            if data.get('sodium', 0) >= 500:
                sodium_watch.append((ingredient, data['sodium']))
        
        print("INGREDIENT CATEGORIES:")
        for category, ingredients in by_category.items():
            print(f"  {category.title()}: {len(ingredients)} ingredients")
            # Show a few examples
            examples = sorted(ingredients)[:5]
            print(f"    Examples: {', '.join(examples)}")
        
        print(f"\nFIBER CHAMPIONS (5g+ per 100g):")
        fiber_champions.sort(key=lambda x: x[1], reverse=True)
        for ingredient, fiber in fiber_champions[:10]:
            clean_name = ingredient.replace('_', ' ').title()
            print(f"  • {clean_name}: {fiber}g fiber")
        
        print(f"\nSODIUM WATCH LIST (500mg+ per 100g):")
        sodium_watch.sort(key=lambda x: x[1], reverse=True)
        for ingredient, sodium in sodium_watch[:10]:
            clean_name = ingredient.replace('_', ' ').title()
            print(f"  • {clean_name}: {sodium}mg sodium")
        
    except ImportError:
        print("Enhanced nutrition data not available")

def main():
    """Run the meal generation analysis."""
    
    # Generate diet-specific examples
    examples = generate_diet_specific_examples()
    
    # Show variety summary
    show_meal_variety_summary(examples)
    
    # Analyze ingredients
    analyze_common_ingredients()
    
    print("\n" + "=" * 50)
    print("ANALYSIS COMPLETE")
    print("Check 'sample_meal_examples.json' for detailed meal data")

if __name__ == "__main__":
    main()
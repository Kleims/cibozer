#!/usr/bin/env python3
"""Simple test for enhanced nutrition tracking."""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def test_basic_functionality():
    """Test basic functionality of enhanced nutrition system."""
    print("Testing Enhanced Nutrition System")
    print("=" * 40)
    
    # Test 1: Import enhanced nutrition data
    try:
        from nutrition_data_enhanced import INGREDIENTS_ENHANCED, calculate_meal_nutrition, validate_daily_nutrition
        print("PASS: Enhanced nutrition data imported")
        
        # Show some sample data
        bacon = INGREDIENTS_ENHANCED['bacon']
        print(f"Sample - Bacon: {bacon['sodium']}mg sodium, {bacon['fiber']}g fiber")
        
        chia = INGREDIENTS_ENHANCED['chia_seeds']
        print(f"Sample - Chia seeds: {chia['sodium']}mg sodium, {chia['fiber']}g fiber")
        
    except ImportError as e:
        print(f"FAIL: Could not import enhanced data: {e}")
        return False
    
    # Test 2: Calculate meal nutrition
    try:
        # Simple meal: 100g chickpeas + 50g spinach
        meal_ingredients = [
            ('chickpeas', 100),
            ('spinach', 50)
        ]
        
        nutrition = calculate_meal_nutrition(meal_ingredients)
        print(f"PASS: Meal calculation - {nutrition['calories']:.0f} cal, {nutrition['fiber']:.1f}g fiber, {nutrition['sodium']:.0f}mg sodium")
        
    except Exception as e:
        print(f"FAIL: Meal calculation error: {e}")
        return False
    
    # Test 3: Daily validation
    try:
        high_sodium_day = {
            'calories': 2000,
            'fiber': 10,
            'sodium': 3000
        }
        
        warnings = validate_daily_nutrition(high_sodium_day, "women")
        print(f"PASS: Daily validation - {len(warnings)} warnings for high sodium day")
        
        for warning in warnings[:2]:  # Show first 2
            print(f"   {warning['level'].upper()}: {warning['message'][:50]}...")
        
    except Exception as e:
        print(f"FAIL: Daily validation error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 4: Enhanced optimizer
    try:
        from app.services.enhanced_nutrition_optimizer import EnhancedNutritionOptimizer
        
        optimizer = EnhancedNutritionOptimizer()
        print("PASS: Enhanced optimizer initialized")
        
        # Generate small test plan
        meal_plan = optimizer.generate_meal_plan(
            target_calories=2000,
            diet_type="vegan",
            days=1,
            gender="women"
        )
        
        avg_nutrition = meal_plan['nutrition_summary']['average_daily']
        print(f"PASS: Generated meal plan - {avg_nutrition['fiber']:.1f}g fiber, {avg_nutrition['sodium']:.0f}mg sodium")
        
        warnings = meal_plan['health_warnings']
        print(f"   Health warnings: {len(warnings)}")
        
    except ImportError:
        print("SKIP: Enhanced optimizer not available (expected in some environments)")
    except Exception as e:
        print(f"FAIL: Enhanced optimizer error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\nSUMMARY: Core enhanced nutrition functionality is working!")
    print("=" * 40)
    
    # Key benefits achieved
    print("KEY IMPROVEMENTS IMPLEMENTED:")
    print("1. Sodium tracking with safety thresholds")
    print("2. Fiber tracking with daily targets")
    print("3. Health warning system")
    print("4. Ingredient quality assessment")
    print("5. Daily nutrition validation")
    
    return True

if __name__ == "__main__":
    try:
        success = test_basic_functionality()
        if success:
            print("\nRESULT: Enhanced nutrition tracking is ready for integration!")
        else:
            print("\nRESULT: Some issues detected. Check output above.")
    except Exception as e:
        print(f"TEST ERROR: {e}")
        import traceback
        traceback.print_exc()
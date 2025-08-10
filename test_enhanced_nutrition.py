#!/usr/bin/env python3
"""Test script for enhanced nutrition tracking implementation."""

import sys
import os
import json
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def test_enhanced_nutrition_data():
    """Test the enhanced nutrition database."""
    print("Testing Enhanced Nutrition Database...")
    
    try:
        from nutrition_data_enhanced import (
            INGREDIENTS_ENHANCED, 
            calculate_meal_nutrition,
            validate_daily_nutrition,
            get_sodium_level,
            get_fiber_level
        )
        
        print("PASS: Enhanced nutrition data imported successfully")
        
        # Test sodium levels
        print(f"   Bacon sodium: {INGREDIENTS_ENHANCED['bacon']['sodium']}mg - {get_sodium_level(INGREDIENTS_ENHANCED['bacon']['sodium'])}")
        print(f"   Spinach sodium: {INGREDIENTS_ENHANCED['spinach']['sodium']}mg - {get_sodium_level(INGREDIENTS_ENHANCED['spinach']['sodium'])}")
        
        # Test fiber levels
        print(f"   Chia seeds fiber: {INGREDIENTS_ENHANCED['chia_seeds']['fiber']}g - {get_fiber_level(INGREDIENTS_ENHANCED['chia_seeds']['fiber'])}")
        print(f"   White rice fiber: {INGREDIENTS_ENHANCED['white_rice']['fiber']}g - {get_fiber_level(INGREDIENTS_ENHANCED['white_rice']['fiber'])}")
        
        return True
    except ImportError as e:
        print(f"❌ Error importing enhanced nutrition data: {e}")
        return False
    except KeyError as e:
        print(f"❌ Missing ingredient in database: {e}")
        return False

def test_meal_nutrition_calculation():
    """Test meal nutrition calculation with sodium and fiber."""
    print("\\n🍽️ Testing Meal Nutrition Calculation...")
    
    try:
        from nutrition_data_enhanced import calculate_meal_nutrition
        
        # Test meal: Chickpea salad
        test_ingredients = [
            ('chickpeas', 150),      # 150g chickpeas
            ('spinach', 50),         # 50g spinach  
            ('olive_oil', 15),       # 15g olive oil (1 tbsp)
            ('lemon', 30)            # 30g lemon
        ]
        
        nutrition = calculate_meal_nutrition(test_ingredients)
        
        print(f"   Test Meal Nutrition:")
        print(f"   📊 Calories: {nutrition['calories']:.1f}")
        print(f"   🥩 Protein: {nutrition['protein']:.1f}g")
        print(f"   🧾 Fiber: {nutrition['fiber']:.1f}g")
        print(f"   🧂 Sodium: {nutrition['sodium']:.1f}mg")
        
        # Validate nutrition levels
        if nutrition['fiber'] >= 5.0:
            print("   ✅ Good fiber content")
        else:
            print("   ⚠️ Low fiber content")
            
        if nutrition['sodium'] <= 400:
            print("   ✅ Moderate sodium levels")
        else:
            print("   ⚠️ High sodium levels")
            
        return True
    except Exception as e:
        print(f"❌ Error calculating meal nutrition: {e}")
        return False

def test_daily_validation():
    """Test daily nutrition validation."""
    print("\\n📅 Testing Daily Nutrition Validation...")
    
    try:
        from nutrition_data_enhanced import validate_daily_nutrition
        
        # Test high sodium day
        high_sodium_day = {
            'calories': 2000,
            'protein': 80,
            'fat': 70,
            'carbs': 250,
            'fiber': 12,  # Low fiber
            'sodium': 3500  # High sodium
        }
        
        warnings = validate_daily_nutrition(high_sodium_day, gender="female")
        
        print(f"   High Sodium Day Warnings ({len(warnings)}):")
        for warning in warnings:
            level = warning['level'].upper()
            message = warning['message']
            print(f"   {level}: {message}")
        
        # Test healthy day
        healthy_day = {
            'calories': 2000,
            'protein': 80,
            'fat': 70,
            'carbs': 250,
            'fiber': 30,   # Good fiber
            'sodium': 1800  # Moderate sodium
        }
        
        healthy_warnings = validate_daily_nutrition(healthy_day, gender="female")
        print(f"\\n   Healthy Day Warnings ({len(healthy_warnings)}):")
        for warning in healthy_warnings:
            level = warning['level'].upper()
            message = warning['message']
            print(f"   {level}: {message}")
        
        return True
    except Exception as e:
        print(f"❌ Error in daily validation: {e}")
        return False

def test_enhanced_meal_optimizer():
    """Test the enhanced meal optimizer."""
    print("\\n🎯 Testing Enhanced Meal Optimizer...")
    
    try:
        from app.services.enhanced_nutrition_optimizer import EnhancedNutritionOptimizer
        
        print("   Initializing optimizer...")
        optimizer = EnhancedNutritionOptimizer()
        
        print("   Generating 3-day vegan meal plan...")
        meal_plan = optimizer.generate_meal_plan(
            target_calories=2000,
            diet_type="vegan",
            days=3,
            gender="female",
            prioritize_fiber=True,
            sodium_conscious=True
        )
        
        print("   📋 Meal Plan Generated Successfully!")
        print(f"   📊 Parameters: {meal_plan['parameters']}")
        
        # Check nutrition summary
        nutrition_summary = meal_plan.get('nutrition_summary', {})
        avg_daily = nutrition_summary.get('average_daily', {})
        
        if avg_daily:
            print(f"   📈 Average Daily Nutrition:")
            print(f"      Calories: {avg_daily.get('calories', 0):.0f}")
            print(f"      Fiber: {avg_daily.get('fiber', 0):.1f}g")
            print(f"      Sodium: {avg_daily.get('sodium', 0):.0f}mg")
            
            fiber_adequacy = nutrition_summary.get('fiber_adequacy', 0)
            sodium_ratio = nutrition_summary.get('sodium_ratio', 0)
            
            print(f"   📊 Fiber Adequacy: {fiber_adequacy:.1%}")
            print(f"   🧂 Sodium Ratio: {sodium_ratio:.1%}")
        
        # Check health warnings
        health_warnings = meal_plan.get('health_warnings', [])
        if health_warnings:
            print(f"   ⚠️ Health Warnings ({len(health_warnings)}):")
            for warning in health_warnings[:3]:  # Show first 3
                print(f"      {warning.get('level', 'INFO').upper()}: {warning.get('message', '')}")
        else:
            print("   ✅ No health warnings")
        
        # Check fiber sources
        fiber_sources = meal_plan.get('fiber_sources', [])
        if fiber_sources:
            print(f"   🌾 Top Fiber Sources:")
            for source in fiber_sources[:3]:
                print(f"      {source['name']}: {source['total_fiber']:.1f}g total")
        
        return True
    except ImportError as e:
        print(f"❌ Could not import enhanced optimizer: {e}")
        return False
    except Exception as e:
        print(f"❌ Error testing enhanced optimizer: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api_integration():
    """Test API integration patches."""
    print("\\n🔗 Testing API Integration...")
    
    try:
        from app.routes.enhanced_api_patch import (
            enhanced_generate_meal_plan_patch,
            add_sodium_fiber_warning
        )
        
        print("✅ API patch functions imported successfully")
        
        # Test basic warning addition
        sample_response = {
            'meal_plan': {
                'days': [
                    {
                        'day': 1,
                        'meals': [],
                        'total_calories': 2000
                    }
                ]
            }
        }
        
        enhanced_response = add_sodium_fiber_warning(sample_response)
        warnings = enhanced_response['meal_plan'].get('health_warnings', [])
        
        print(f"   Added {len(warnings)} health warnings to sample response")
        for warning in warnings:
            print(f"      {warning['level'].upper()}: {warning['message'][:60]}...")
        
        return True
    except ImportError as e:
        print(f"❌ Could not import API patch: {e}")
        return False
    except Exception as e:
        print(f"❌ Error testing API integration: {e}")
        return False

def generate_sample_output():
    """Generate a sample meal plan to demonstrate the enhanced features."""
    print("\\n📄 Generating Sample Enhanced Meal Plan...")
    
    try:
        from app.services.enhanced_nutrition_optimizer import generate_enhanced_meal_plan
        
        # Generate sample vegan meal plan
        sample_plan = generate_enhanced_meal_plan(
            calories=2000,
            diet_type="vegan",
            days=2,
            gender="female",
            prioritize_fiber=True,
            sodium_conscious=True
        )
        
        # Save sample output
        output_file = "sample_enhanced_meal_plan.json"
        with open(output_file, 'w') as f:
            json.dump(sample_plan, f, indent=2, default=str)
        
        print(f"   📁 Sample meal plan saved to: {output_file}")
        
        # Display summary
        nutrition_summary = sample_plan.get('nutrition_summary', {})
        avg_daily = nutrition_summary.get('average_daily', {})
        
        print(f"   📊 Sample Plan Summary:")
        print(f"      Days: {len(sample_plan.get('days', {}))}")
        print(f"      Avg Calories: {avg_daily.get('calories', 0):.0f}")
        print(f"      Avg Fiber: {avg_daily.get('fiber', 0):.1f}g")
        print(f"      Avg Sodium: {avg_daily.get('sodium', 0):.0f}mg")
        print(f"      Health Warnings: {len(sample_plan.get('health_warnings', []))}")
        
        return True
    except Exception as e:
        print(f"❌ Error generating sample output: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("Enhanced Nutrition Tracking Test Suite")
    print("=" * 50)
    
    tests = [
        ("Enhanced Nutrition Data", test_enhanced_nutrition_data),
        ("Meal Nutrition Calculation", test_meal_nutrition_calculation),
        ("Daily Validation", test_daily_validation),
        ("Enhanced Meal Optimizer", test_enhanced_meal_optimizer),
        ("API Integration", test_api_integration),
        ("Sample Output Generation", generate_sample_output)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        print(f"\\n{'='*20} {test_name} {'='*20}")
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results[test_name] = False
    
    # Summary
    print("\\n" + "="*50)
    print("🏁 TEST SUMMARY")
    print("="*50)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, passed_test in results.items():
        status = "✅ PASS" if passed_test else "❌ FAIL"
        print(f"   {status} {test_name}")
    
    print(f"\\n📊 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Enhanced nutrition tracking is ready.")
    else:
        print("⚠️ Some tests failed. Check the output above for details.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
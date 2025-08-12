"""Enhanced API patch for sodium and fiber tracking integration."""

import os
import sys
from datetime import datetime

from flask import current_app, jsonify

# Add enhanced nutrition optimizer to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))


def enhanced_generate_meal_plan_patch(original_data, current_user):
    """
    Enhanced meal plan generation with sodium and fiber safety checks.
    This function can be integrated into the existing API route.
    """
    try:
        from app.services.enhanced_nutrition_optimizer import EnhancedNutritionOptimizer
        from nutrition_data_enhanced import validate_daily_nutrition
    except ImportError:
        # Fallback to original if enhanced optimizer not available
        current_app.logger.warning(
            "Enhanced nutrition optimizer not available, using standard optimizer"
        )
        return None

    # Extract parameters
    calories = int(original_data.get("calories", 2000))
    diet_type = original_data.get("diet", "standard")
    days = int(original_data.get("days", 7))
    restrictions = original_data.get("restrictions", [])
    gender = original_data.get("gender", "female")  # New parameter
    prioritize_fiber = original_data.get("prioritize_fiber", True)  # New parameter
    sodium_conscious = original_data.get("sodium_conscious", True)  # New parameter

    current_app.logger.info(
        f"Generating enhanced meal plan: {calories} cal, {diet_type} diet, {days} days"
    )

    # Initialize enhanced optimizer
    optimizer = EnhancedNutritionOptimizer()

    # Generate enhanced meal plan
    enhanced_plan = optimizer.generate_meal_plan(
        target_calories=calories,
        diet_type=diet_type,
        days=days,
        gender=gender,
        restrictions=restrictions,
        prioritize_fiber=prioritize_fiber,
        sodium_conscious=sodium_conscious,
    )

    # Format response to match existing API structure
    formatted_response = format_enhanced_response(enhanced_plan, current_user)

    current_app.logger.info("Enhanced meal plan generated successfully")
    return formatted_response


def format_enhanced_response(enhanced_plan, current_user):
    """Format enhanced meal plan response to match existing API structure."""

    # Convert enhanced format to match existing API
    formatted_days = []

    for day_key, day_data in enhanced_plan["days"].items():
        day_num = int(day_key.split("_")[1])

        # Convert meals to list format
        meals_list = []

        # Add main meals
        for meal_type in ["breakfast", "lunch", "dinner"]:
            meal_data = day_data["meals"].get(meal_type, {})
            if meal_data:
                meals_list.append({**meal_data, "type": meal_type})

        # Add snacks if present
        for snack in day_data["meals"].get("snacks", []):
            meals_list.append({**snack, "type": "snack"})

        formatted_days.append(
            {
                "day": day_num,
                "meals": meals_list,
                "total_calories": day_data["daily_totals"]["calories"],
                "macros": {
                    "protein": day_data["daily_totals"]["protein"],
                    "carbs": day_data["daily_totals"]["carbs"],
                    "fat": day_data["daily_totals"]["fat"],
                },
                # ENHANCED: Add sodium and fiber tracking
                "enhanced_nutrition": {
                    "fiber": day_data["daily_totals"]["fiber"],
                    "sodium": day_data["daily_totals"]["sodium"],
                    "nutrition_quality": day_data.get("nutrition_quality", {}),
                },
            }
        )

    # Calculate totals
    total_calories = sum(day["total_calories"] for day in formatted_days)
    avg_nutrition = enhanced_plan.get("nutrition_summary", {}).get("average_daily", {})

    response = {
        "success": True,
        "meal_plan": {
            "days": formatted_days,
            "total_calories": total_calories,
            "parameters": enhanced_plan["parameters"],
            # ENHANCED: Nutrition safety features
            "nutrition_analysis": {
                "daily_averages": avg_nutrition,
                "fiber_adequacy": enhanced_plan.get("nutrition_summary", {}).get(
                    "fiber_adequacy", 0
                ),
                "sodium_ratio": enhanced_plan.get("nutrition_summary", {}).get("sodium_ratio", 0),
                "health_warnings": enhanced_plan.get("health_warnings", []),
                "top_fiber_sources": enhanced_plan.get("fiber_sources", [])[:5],
                "top_sodium_sources": enhanced_plan.get("sodium_sources", [])[:5],
            },
            # Safety disclaimers
            "health_disclaimers": generate_health_disclaimers(enhanced_plan, current_user),
            # Timestamp
            "generated_at": datetime.now().isoformat(),
        },
    }

    return response


def generate_health_disclaimers(enhanced_plan, current_user):
    """Generate appropriate health disclaimers based on meal plan and user."""

    disclaimers = []

    # Always include base disclaimer
    disclaimers.append(
        {
            "type": "general",
            "message": "This meal plan is for general nutrition guidance only. Consult your healthcare provider for medical nutrition advice.",
        }
    )

    # Check for critical health warnings
    health_warnings = enhanced_plan.get("health_warnings", [])
    critical_warnings = [w for w in health_warnings if w.get("level") == "critical"]

    if critical_warnings:
        disclaimers.append(
            {
                "type": "critical",
                "message": "IMPORTANT: This meal plan contains critically high sodium levels. Please consult a healthcare provider before following this plan, especially if you have hypertension or heart disease.",
            }
        )

    # Diet-specific warnings
    diet_type = enhanced_plan.get("parameters", {}).get("diet_type", "standard")

    if diet_type == "vegan":
        disclaimers.append(
            {
                "type": "nutritional",
                "message": "VEGAN DIET: Ensure you take B12 supplements (2.4mcg/day) and consider vitamin D supplementation. Monitor iron levels regularly.",
            }
        )

    if diet_type == "keto":
        disclaimers.append(
            {
                "type": "nutritional",
                "message": "KETOGENIC DIET: This restrictive diet should be monitored by a healthcare provider. Ensure adequate electrolyte intake.",
            }
        )

    # Fiber warnings
    avg_fiber = enhanced_plan.get("nutrition_summary", {}).get("average_daily", {}).get("fiber", 0)
    if avg_fiber < 15:
        disclaimers.append(
            {
                "type": "nutritional",
                "message": "LOW FIBER: This meal plan is low in fiber. Consider adding more whole grains, fruits, and vegetables to prevent digestive issues.",
            }
        )

    return disclaimers


def integrate_enhanced_safety_checks(existing_response):
    """
    Add safety checks to existing meal plan response.
    This can be used as a quick patch for existing API.
    """
    try:
        from nutrition_data_enhanced import DAILY_TARGETS, validate_daily_nutrition

        # Extract nutrition data from existing response
        days_data = existing_response.get("meal_plan", {}).get("days", [])

        if not days_data:
            return existing_response

        # Calculate daily averages
        total_days = len(days_data)
        daily_totals = {"sodium": 0, "fiber": 0, "calories": 0}

        # Estimate sodium and fiber from existing data (rough approximation)
        for day in days_data:
            meals = day.get("meals", [])
            day_calories = day.get("total_calories", 0)

            # Rough sodium estimate: 1mg per calorie (typical Western diet)
            estimated_sodium = day_calories * 1.0

            # Rough fiber estimate: 0.01g per calorie (typical diet)
            estimated_fiber = day_calories * 0.01

            daily_totals["sodium"] += estimated_sodium
            daily_totals["fiber"] += estimated_fiber
            daily_totals["calories"] += day_calories

        # Calculate averages
        avg_totals = {k: v / total_days for k, v in daily_totals.items()}

        # Generate safety warnings
        warnings = validate_daily_nutrition(avg_totals)

        # Add to response
        if "nutrition_analysis" not in existing_response["meal_plan"]:
            existing_response["meal_plan"]["nutrition_analysis"] = {}

        existing_response["meal_plan"]["nutrition_analysis"].update(
            {
                "estimated_daily_sodium": round(avg_totals["sodium"], 0),
                "estimated_daily_fiber": round(avg_totals["fiber"], 1),
                "safety_warnings": warnings,
                "estimation_note": "Sodium and fiber values are estimated. For accurate tracking, use enhanced meal plans.",
            }
        )

        # Add quick safety disclaimers
        if warnings:
            existing_response["meal_plan"]["urgent_health_notices"] = [
                {
                    "type": "safety",
                    "message": "Potential nutrition concerns detected. Consider consulting a healthcare provider.",
                    "details": [w.get("message", "") for w in warnings],
                }
            ]

        return existing_response

    except Exception as e:
        current_app.logger.warning(f"Could not add safety checks: {e}")
        return existing_response


# Quick integration function for existing API
def add_sodium_fiber_warning(meal_plan_response):
    """Quick function to add sodium/fiber warnings to existing responses."""

    # Add general nutrition warnings
    if "health_warnings" not in meal_plan_response.get("meal_plan", {}):
        meal_plan_response["meal_plan"]["health_warnings"] = []

    meal_plan_response["meal_plan"]["health_warnings"].extend(
        [
            {
                "level": "info",
                "message": "This meal plan does not track sodium or fiber. Monitor your intake of processed foods (high sodium) and ensure adequate fiber from fruits, vegetables, and whole grains.",
            },
            {
                "level": "action",
                "message": "Daily targets: <2300mg sodium, 25-35g fiber. Add more vegetables and limit processed foods for better nutrition.",
            },
        ]
    )

    return meal_plan_response


# Example usage for quick integration:
"""
In the existing API route, add this before returning the response:

# Add enhanced safety checks
try:
    enhanced_response = enhanced_generate_meal_plan_patch(data, current_user)
    if enhanced_response:
        return jsonify(enhanced_response)
except Exception as e:
    current_app.logger.warning(f"Enhanced optimizer failed, using fallback: {e}")

# If enhanced optimizer not available, add basic warnings
meal_plan_response = add_sodium_fiber_warning(meal_plan_response)

return jsonify(meal_plan_response)
"""

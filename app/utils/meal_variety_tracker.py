"""Meal variety tracking system for improved user experience."""

from datetime import datetime, timedelta
from typing import Dict, List, Set
from flask import current_app
from flask_login import current_user

from app.extensions import db
from app.models import SavedMealPlan


class MealVarietyTracker:
    """Track user's meal history to avoid repetition and improve variety."""
    
    def __init__(self):
        self.lookback_days = 7  # Consider meals from last 7 days
        
    def get_recent_meals(self, user_id: int) -> Set[str]:
        """Get meals generated for user in recent days."""
        cutoff_date = datetime.now() - timedelta(days=self.lookback_days)
        
        try:
            recent_plans = SavedMealPlan.query.filter(
                SavedMealPlan.user_id == user_id,
                SavedMealPlan.created_at >= cutoff_date
            ).all()
            
            recent_meals = set()
            for plan in recent_plans:
                if plan.meal_plan_data:
                    # Extract meal names from plan data
                    plan_data = plan.meal_plan_data
                    if isinstance(plan_data, dict) and 'days' in plan_data:
                        for day in plan_data['days']:
                            if 'meals' in day:
                                for meal in day['meals']:
                                    if 'name' in meal:
                                        recent_meals.add(meal['name'].lower())
            
            return recent_meals
            
        except Exception as e:
            current_app.logger.warning(f"Could not fetch recent meals: {e}")
            return set()
    
    def calculate_variety_score(self, proposed_meals: List[str], user_id: int) -> float:
        """Calculate variety score for proposed meals (0-1, higher is better)."""
        if not proposed_meals:
            return 1.0
            
        recent_meals = self.get_recent_meals(user_id)
        
        # Count how many proposed meals are repeats
        proposed_set = {meal.lower() for meal in proposed_meals}
        repeated_meals = proposed_set.intersection(recent_meals)
        
        # Calculate variety score
        if not proposed_set:
            return 1.0
            
        variety_score = 1.0 - (len(repeated_meals) / len(proposed_set))
        return variety_score
    
    def get_meal_preferences(self, user_id: int) -> Dict[str, any]:
        """Analyze user's meal history to determine preferences."""
        try:
            # Get all user's meal plans
            all_plans = SavedMealPlan.query.filter(
                SavedMealPlan.user_id == user_id
            ).order_by(SavedMealPlan.created_at.desc()).limit(10).all()
            
            cuisine_counts = {}
            diet_counts = {}
            
            for plan in all_plans:
                if plan.meal_plan_data:
                    plan_data = plan.meal_plan_data
                    if isinstance(plan_data, dict):
                        # Track diet preferences
                        if 'diet_type' in plan_data:
                            diet = plan_data['diet_type']
                            diet_counts[diet] = diet_counts.get(diet, 0) + 1
                        
                        # Track cuisine preferences from meals
                        if 'days' in plan_data:
                            for day in plan_data['days']:
                                if 'meals' in day:
                                    for meal in day['meals']:
                                        if 'cuisine' in meal:
                                            cuisine = meal['cuisine']
                                            cuisine_counts[cuisine] = cuisine_counts.get(cuisine, 0) + 1
            
            # Determine preferred diet and cuisine
            preferred_diet = max(diet_counts, key=diet_counts.get) if diet_counts else 'standard'
            preferred_cuisines = sorted(cuisine_counts.keys(), key=lambda x: cuisine_counts[x], reverse=True)[:3]
            
            return {
                'preferred_diet': preferred_diet,
                'preferred_cuisines': preferred_cuisines,
                'variety_seeking': len(set(cuisine_counts.keys())) > 3  # User likes variety
            }
            
        except Exception as e:
            current_app.logger.warning(f"Could not analyze meal preferences: {e}")
            return {
                'preferred_diet': 'standard',
                'preferred_cuisines': [],
                'variety_seeking': True
            }
    
    def suggest_meal_improvements(self, meal_plan: Dict, user_id: int) -> Dict[str, List[str]]:
        """Suggest improvements to increase meal variety and user satisfaction."""
        suggestions = {
            'variety': [],
            'preferences': [],
            'nutrition': []
        }
        
        try:
            # Check meal variety
            if 'days' in meal_plan:
                all_meals = []
                for day in meal_plan['days']:
                    if 'meals' in day:
                        all_meals.extend([meal.get('name', '') for meal in day['meals']])
                
                variety_score = self.calculate_variety_score(all_meals, user_id)
                if variety_score < 0.7:
                    suggestions['variety'].append("Consider trying some new cuisines to add variety")
                
                # Check for cuisine diversity within the plan
                cuisines = set()
                for day in meal_plan['days']:
                    if 'meals' in day:
                        for meal in day['meals']:
                            if 'cuisine' in meal:
                                cuisines.add(meal['cuisine'])
                
                if len(cuisines) < 3 and len(meal_plan['days']) >= 3:
                    suggestions['variety'].append("Try mixing different cuisines throughout the week")
            
            # Get user preferences and suggest alignment
            preferences = self.get_meal_preferences(user_id)
            if preferences['variety_seeking']:
                suggestions['preferences'].append("Based on your history, you enjoy variety - consider exploring new cuisines!")
            
            if preferences['preferred_cuisines']:
                top_cuisine = preferences['preferred_cuisines'][0]
                suggestions['preferences'].append(f"You seem to enjoy {top_cuisine} cuisine - we included some options!")
        
        except Exception as e:
            current_app.logger.warning(f"Could not generate meal suggestions: {e}")
        
        return suggestions


# Global instance
meal_variety_tracker = MealVarietyTracker()
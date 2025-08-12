"""User experience enhancement utilities for Cibozer."""

from datetime import datetime
from typing import Dict, List, Optional, Tuple
from flask import current_app
from flask_login import current_user

from app.models import SavedMealPlan, UsageLog


class UserExperienceEnhancer:
    """Enhance user experience through intelligent recommendations and personalization."""
    
    def __init__(self):
        self.personalization_enabled = True
        
    def get_user_onboarding_status(self, user_id: int) -> Dict[str, bool]:
        """Determine user's onboarding completion status."""
        status = {
            'first_meal_plan': False,
            'tried_pdf_export': False,
            'tried_video_generation': False,
            'multiple_diets_tried': False,
            'week_long_plan': False
        }
        
        try:
            # Check meal plan history
            meal_plans = SavedMealPlan.query.filter(
                SavedMealPlan.user_id == user_id
            ).all()
            
            if meal_plans:
                status['first_meal_plan'] = True
                
                # Check for week-long plans
                for plan in meal_plans:
                    if plan.meal_plan_data and isinstance(plan.meal_plan_data, dict):
                        days = plan.meal_plan_data.get('days', [])
                        if len(days) >= 7:
                            status['week_long_plan'] = True
                            break
            
            # Check usage logs
            usage_logs = UsageLog.query.filter(
                UsageLog.user_id == user_id
            ).all()
            
            actions = [log.action for log in usage_logs]
            if 'pdf_export' in actions:
                status['tried_pdf_export'] = True
            if 'video_generation' in actions:
                status['tried_video_generation'] = True
                
            # Check diet variety
            diet_types = set()
            for plan in meal_plans:
                if plan.meal_plan_data and isinstance(plan.meal_plan_data, dict):
                    diet_type = plan.meal_plan_data.get('diet_type')
                    if diet_type:
                        diet_types.add(diet_type)
            
            if len(diet_types) >= 2:
                status['multiple_diets_tried'] = True
                
        except Exception as e:
            current_app.logger.warning(f"Could not determine onboarding status: {e}")
            
        return status
    
    def generate_personalized_tips(self, user_id: int) -> List[Dict[str, str]]:
        """Generate personalized tips based on user's usage history."""
        tips = []
        
        try:
            onboarding_status = self.get_user_onboarding_status(user_id)
            
            if not onboarding_status['first_meal_plan']:
                tips.append({
                    'type': 'welcome',
                    'title': 'Welcome to Cibozer!',
                    'message': 'Generate your first AI-powered meal plan by selecting your preferences above.',
                    'action': 'generate_plan'
                })
            
            elif not onboarding_status['tried_pdf_export']:
                tips.append({
                    'type': 'feature',
                    'title': 'Export Your Meal Plan',
                    'message': 'Save your meal plan as a PDF for easy grocery shopping and meal prep!',
                    'action': 'try_pdf'
                })
            
            elif not onboarding_status['multiple_diets_tried']:
                tips.append({
                    'type': 'exploration',
                    'title': 'Explore Different Diets',
                    'message': 'Try different diet types like Mediterranean, Vegetarian, or Keto to discover new favorites.',
                    'action': 'try_diet'
                })
            
            elif not onboarding_status['week_long_plan']:
                tips.append({
                    'type': 'planning',
                    'title': 'Plan Your Whole Week',
                    'message': 'Generate a 7-day meal plan for better meal prep and grocery shopping efficiency.',
                    'action': 'weekly_plan'
                })
            
            elif current_user.is_authenticated and not current_user.subscription_active:
                tips.append({
                    'type': 'upgrade',
                    'title': 'Unlock Premium Features',
                    'message': 'Upgrade to access unlimited meal plans, video generation, and premium recipes.',
                    'action': 'upgrade'
                })
            
            else:
                # Advanced tips for experienced users
                tips.extend([
                    {
                        'type': 'advanced',
                        'title': 'Meal Prep Like a Pro',
                        'message': 'Try batch cooking similar ingredients across multiple meals to save time.',
                        'action': 'learn_more'
                    },
                    {
                        'type': 'community',
                        'title': 'Share Your Success',
                        'message': 'Generate social media videos of your favorite meal plans to inspire others!',
                        'action': 'generate_video'
                    }
                ])
                
        except Exception as e:
            current_app.logger.warning(f"Could not generate personalized tips: {e}")
            
        return tips[:2]  # Return max 2 tips to avoid overwhelming
    
    def optimize_meal_plan_for_user(self, base_preferences: Dict, user_id: int) -> Dict:
        """Enhance meal plan preferences based on user history and behavior."""
        enhanced_preferences = base_preferences.copy()
        
        try:
            # Get user's meal history
            recent_plans = SavedMealPlan.query.filter(
                SavedMealPlan.user_id == user_id
            ).order_by(SavedMealPlan.created_at.desc()).limit(5).all()
            
            if recent_plans:
                # Analyze successful patterns
                successful_diets = []
                successful_cuisines = []
                avg_days = []
                
                for plan in recent_plans:
                    if plan.meal_plan_data and isinstance(plan.meal_plan_data, dict):
                        data = plan.meal_plan_data
                        
                        # Track diet preferences
                        if 'diet_type' in data:
                            successful_diets.append(data['diet_type'])
                        
                        # Track plan length preferences
                        if 'days' in data:
                            avg_days.append(len(data['days']))
                        
                        # Extract cuisine preferences
                        for day in data.get('days', []):
                            for meal in day.get('meals', []):
                                if 'cuisine' in meal:
                                    successful_cuisines.append(meal['cuisine'])
                
                # Apply learned preferences
                if successful_diets and 'diet_type' not in enhanced_preferences:
                    # Use most common diet type
                    most_common_diet = max(set(successful_diets), key=successful_diets.count)
                    enhanced_preferences['suggested_diet_type'] = most_common_diet
                
                if avg_days:
                    # Suggest optimal plan length
                    avg_length = sum(avg_days) / len(avg_days)
                    if avg_length >= 7:
                        enhanced_preferences['suggested_days'] = 7
                    elif avg_length >= 3:
                        enhanced_preferences['suggested_days'] = 3
                    else:
                        enhanced_preferences['suggested_days'] = 1
                
                # Add cuisine variety based on history
                if successful_cuisines:
                    unique_cuisines = list(set(successful_cuisines))
                    if len(unique_cuisines) >= 3:
                        enhanced_preferences['variety_preference'] = 'high'
                    elif len(unique_cuisines) >= 2:
                        enhanced_preferences['variety_preference'] = 'medium'
                    else:
                        enhanced_preferences['variety_preference'] = 'low'
                        
        except Exception as e:
            current_app.logger.warning(f"Could not optimize preferences for user: {e}")
            
        return enhanced_preferences
    
    def get_success_metrics(self, user_id: int) -> Dict[str, any]:
        """Calculate user success metrics for gamification."""
        metrics = {
            'total_plans_generated': 0,
            'days_planned': 0,
            'streak_days': 0,
            'diets_tried': 0,
            'features_used': 0,
            'level': 'Beginner',
            'badges': []
        }
        
        try:
            # Count meal plans
            meal_plans = SavedMealPlan.query.filter(
                SavedMealPlan.user_id == user_id
            ).all()
            
            metrics['total_plans_generated'] = len(meal_plans)
            
            # Count days planned
            total_days = 0
            diet_types = set()
            
            for plan in meal_plans:
                if plan.meal_plan_data and isinstance(plan.meal_plan_data, dict):
                    days = plan.meal_plan_data.get('days', [])
                    total_days += len(days)
                    
                    diet_type = plan.meal_plan_data.get('diet_type')
                    if diet_type:
                        diet_types.add(diet_type)
            
            metrics['days_planned'] = total_days
            metrics['diets_tried'] = len(diet_types)
            
            # Count features used
            usage_logs = UsageLog.query.filter(
                UsageLog.user_id == user_id
            ).all()
            
            unique_actions = set(log.action for log in usage_logs)
            metrics['features_used'] = len(unique_actions)
            
            # Determine level
            if metrics['total_plans_generated'] >= 50:
                metrics['level'] = 'Master Chef'
            elif metrics['total_plans_generated'] >= 20:
                metrics['level'] = 'Expert Planner'
            elif metrics['total_plans_generated'] >= 10:
                metrics['level'] = 'Meal Planning Pro'
            elif metrics['total_plans_generated'] >= 5:
                metrics['level'] = 'Getting Started'
            
            # Award badges
            if metrics['total_plans_generated'] >= 10:
                metrics['badges'].append('Consistent Planner')
            if metrics['days_planned'] >= 50:
                metrics['badges'].append('Meal Prep Master')
            if metrics['diets_tried'] >= 3:
                metrics['badges'].append('Diet Explorer')
            if 'pdf_export' in unique_actions:
                metrics['badges'].append('Organization Expert')
            if 'video_generation' in unique_actions:
                metrics['badges'].append('Social Media Star')
                
        except Exception as e:
            current_app.logger.warning(f"Could not calculate success metrics: {e}")
            
        return metrics


# Global instance
ux_enhancer = UserExperienceEnhancer()
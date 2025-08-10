# smart_meal_rotation.py - Intelligent meal rotation and selection system
"""
Smart rotation system to:
- Prevent meal repetition within timeframes
- Consider seasonal preferences
- Track user preferences and satisfaction
- Ensure nutritional variety
- Respect cultural authenticity
"""

import random
from datetime import datetime, timedelta
from typing import Dict, List, Set, Tuple, Optional
from collections import defaultdict, deque

class SmartMealRotationSystem:
    """Intelligent meal rotation system with anti-repetition and variety optimization."""
    
    def __init__(self, user_preferences: Dict = None):
        """Initialize rotation system with user preferences."""
        self.user_preferences = user_preferences or {}
        
        # Rotation tracking
        self.recent_meals = deque(maxlen=21)  # Track last 21 meals (7 days * 3 meals)
        self.recent_ingredients = deque(maxlen=50)  # Track recent ingredients
        self.meal_history = defaultdict(list)  # Full meal history
        self.satisfaction_scores = defaultdict(float)  # Track user ratings
        
        # Variety constraints
        self.MIN_DAYS_BETWEEN_REPEAT = 3  # Don't repeat same meal within 3 days
        self.MAX_INGREDIENT_FREQUENCY = 0.3  # Max 30% of meals can contain same ingredient
        self.CUISINE_VARIETY_TARGET = 3  # Try to include 3+ cuisines per week
        
        # Seasonal preferences (can be expanded based on location)
        self.seasonal_preferences = {
            "spring": ["fresh", "light", "detox"],
            "summer": ["cold", "fresh", "grilled", "salads"],
            "fall": ["warming", "comfort", "hearty"],
            "winter": ["warming", "comfort", "soup", "stew"]
        }
        
        # Cultural authenticity rules
        self.cultural_rules = {
            "breakfast_inappropriate": ["pasta_as_main", "heavy_soup", "large_salad"],
            "dinner_light_warning": ["just_fruit", "very_small_portion"],
            "lunch_timing": ["portable_preferred", "satisfying_but_not_heavy"]
        }
    
    def select_optimal_meal(
        self,
        meal_type: str,
        diet_type: str,
        available_templates: List[str],
        target_calories: int,
        day_in_plan: int = 1
    ) -> Tuple[str, float]:
        """
        Select optimal meal template considering variety, preferences, and constraints.
        
        Returns:
            Tuple of (template_id, variety_score)
        """
        if not available_templates:
            return None, 0.0
        
        scored_meals = []
        
        for template_id in available_templates:
            score = self._calculate_meal_score(
                template_id, meal_type, diet_type, target_calories, day_in_plan
            )
            scored_meals.append((template_id, score))
        
        # Sort by score (highest first)
        scored_meals.sort(key=lambda x: x[1], reverse=True)
        
        # Add some randomness to top choices to prevent predictability
        top_choices = scored_meals[:min(3, len(scored_meals))]
        
        # Weight selection by scores but add randomness
        weights = [score for _, score in top_choices]
        selected = random.choices(top_choices, weights=weights, k=1)[0]
        
        return selected[0], selected[1]
    
    def _calculate_meal_score(
        self, 
        template_id: str, 
        meal_type: str, 
        diet_type: str,
        target_calories: int,
        day_in_plan: int
    ) -> float:
        """Calculate comprehensive score for meal template."""
        
        score = 100.0  # Base score
        
        # 1. Anti-repetition scoring
        repetition_penalty = self._calculate_repetition_penalty(template_id)
        score -= repetition_penalty
        
        # 2. Ingredient variety scoring
        ingredient_variety_bonus = self._calculate_ingredient_variety_bonus(template_id)
        score += ingredient_variety_bonus
        
        # 3. Cultural appropriateness
        cultural_score = self._calculate_cultural_appropriateness(template_id, meal_type)
        score += cultural_score
        
        # 4. Seasonal preferences
        seasonal_bonus = self._calculate_seasonal_bonus(template_id)
        score += seasonal_bonus
        
        # 5. User preference matching
        preference_bonus = self._calculate_preference_bonus(template_id)
        score += preference_bonus
        
        # 6. Nutritional timing appropriateness
        timing_score = self._calculate_timing_appropriateness(template_id, meal_type, target_calories)
        score += timing_score
        
        # 7. Cuisine variety (encourage diversity)
        cuisine_variety_bonus = self._calculate_cuisine_variety_bonus(template_id, day_in_plan)
        score += cuisine_variety_bonus
        
        return max(0.0, score)
    
    def _calculate_repetition_penalty(self, template_id: str) -> float:
        """Calculate penalty for recent meal repetition."""
        penalty = 0.0
        
        # Check recent meals
        recent_meal_names = [meal for meal in self.recent_meals]
        
        if template_id in recent_meal_names:
            # Heavy penalty for very recent repeats
            last_occurrence = len(recent_meal_names) - 1 - recent_meal_names[::-1].index(template_id)
            days_since = (len(recent_meal_names) - last_occurrence) / 3  # Approximate days
            
            if days_since < self.MIN_DAYS_BETWEEN_REPEAT:
                penalty = 50.0 * (self.MIN_DAYS_BETWEEN_REPEAT - days_since)
        
        return penalty
    
    def _calculate_ingredient_variety_bonus(self, template_id: str) -> float:
        """Bonus for using varied ingredients."""
        # This would need template ingredient data
        # For now, return moderate bonus
        return 5.0
    
    def _calculate_cultural_appropriateness(self, template_id: str, meal_type: str) -> float:
        """Score cultural appropriateness of meal for time of day."""
        
        # Check against inappropriate combinations
        inappropriate_patterns = {
            "breakfast": ["pasta", "heavy_soup", "large_salad_main"],
            "lunch": [],  # Lunch is flexible
            "dinner": ["very_light_only"]
        }
        
        # This is simplified - would need template metadata
        if meal_type == "breakfast" and "pasta" in template_id.lower():
            return -30.0  # Heavy penalty for pasta breakfast
        
        return 10.0  # Default bonus for appropriate meals
    
    def _calculate_seasonal_bonus(self, template_id: str) -> float:
        """Bonus for seasonally appropriate meals."""
        current_season = self._get_current_season()
        seasonal_tags = self.seasonal_preferences.get(current_season, [])
        
        # This would check template tags against seasonal preferences
        # Simplified for now
        return 3.0
    
    def _calculate_preference_bonus(self, template_id: str) -> float:
        """Bonus based on user preferences and satisfaction history."""
        
        # Check satisfaction history
        avg_satisfaction = self.satisfaction_scores.get(template_id, 3.0)  # Default neutral
        satisfaction_bonus = (avg_satisfaction - 3.0) * 5.0  # Scale: -15 to +15
        
        # Check user preferences
        preference_bonus = 0.0
        user_likes = self.user_preferences.get("likes", [])
        user_dislikes = self.user_preferences.get("dislikes", [])
        
        # This would check template properties against preferences
        # Simplified for now
        
        return satisfaction_bonus + preference_bonus
    
    def _calculate_timing_appropriateness(self, template_id: str, meal_type: str, target_calories: int) -> float:
        """Score meal appropriateness for time of day and calorie target."""
        
        timing_scores = {
            "breakfast": {
                "ideal_calories": (300, 500),
                "preferred_types": ["protein_rich", "quick", "energizing"]
            },
            "lunch": {
                "ideal_calories": (400, 700),
                "preferred_types": ["balanced", "satisfying", "portable"]  
            },
            "dinner": {
                "ideal_calories": (500, 800),
                "preferred_types": ["complete", "satisfying", "comfort"]
            },
            "snack": {
                "ideal_calories": (100, 300),
                "preferred_types": ["portable", "quick", "energy_boosting"]
            }
        }
        
        if meal_type not in timing_scores:
            return 0.0
        
        ideal_range = timing_scores[meal_type]["ideal_calories"]
        
        # Score based on calorie appropriateness
        if ideal_range[0] <= target_calories <= ideal_range[1]:
            return 10.0
        else:
            # Penalty for being outside ideal range
            if target_calories < ideal_range[0]:
                penalty = (ideal_range[0] - target_calories) / 50.0
            else:
                penalty = (target_calories - ideal_range[1]) / 50.0
            return max(-10.0, -penalty)
    
    def _calculate_cuisine_variety_bonus(self, template_id: str, day_in_plan: int) -> float:
        """Bonus for maintaining cuisine variety within the plan."""
        
        # Track cuisines used so far in this plan
        # This would need to track across the entire plan generation
        # For now, give small bonus for variety
        return 2.0
    
    def _get_current_season(self) -> str:
        """Get current season based on date."""
        month = datetime.now().month
        
        if month in [3, 4, 5]:
            return "spring"
        elif month in [6, 7, 8]:
            return "summer"
        elif month in [9, 10, 11]:
            return "fall"
        else:
            return "winter"
    
    def track_meal_selection(self, template_id: str, meal_type: str, ingredients: List[str]):
        """Track a meal selection for future rotation decisions."""
        
        # Add to recent meals
        self.recent_meals.append(template_id)
        
        # Add ingredients to recent ingredients
        for ingredient in ingredients:
            self.recent_ingredients.append(ingredient)
        
        # Add to full history
        self.meal_history[meal_type].append({
            'template_id': template_id,
            'timestamp': datetime.now(),
            'ingredients': ingredients
        })
    
    def record_satisfaction(self, template_id: str, rating: float):
        """Record user satisfaction rating for a meal (1-5 scale)."""
        
        # Update running average satisfaction score
        current_scores = self.satisfaction_scores.get(template_id, [])
        if isinstance(current_scores, list):
            current_scores.append(rating)
            self.satisfaction_scores[template_id] = sum(current_scores) / len(current_scores)
        else:
            # If it's already an average, blend with new rating
            self.satisfaction_scores[template_id] = (current_scores + rating) / 2
    
    def get_variety_analytics(self) -> Dict:
        """Get analytics on meal variety and rotation effectiveness."""
        
        analytics = {
            'total_meals_tracked': len(self.recent_meals),
            'unique_meals': len(set(self.recent_meals)),
            'variety_ratio': len(set(self.recent_meals)) / max(1, len(self.recent_meals)),
            'most_common_meals': self._get_most_common_items(self.recent_meals, 5),
            'most_common_ingredients': self._get_most_common_items(self.recent_ingredients, 10),
            'average_satisfaction': sum(self.satisfaction_scores.values()) / max(1, len(self.satisfaction_scores.values())),
            'cuisine_distribution': self._get_cuisine_distribution()
        }
        
        return analytics
    
    def _get_most_common_items(self, items: List[str], top_n: int) -> List[Tuple[str, int]]:
        """Get most common items from a list."""
        from collections import Counter
        return Counter(items).most_common(top_n)
    
    def _get_cuisine_distribution(self) -> Dict[str, int]:
        """Get distribution of cuisines in recent meals."""
        # This would need template metadata to determine cuisine
        # Simplified for now
        return {"american": 5, "mediterranean": 3, "asian": 2}
    
    def reset_tracking(self):
        """Reset all tracking data (useful for new users or fresh starts)."""
        self.recent_meals.clear()
        self.recent_ingredients.clear()
        self.meal_history.clear()
        self.satisfaction_scores.clear()
    
    def suggest_meal_improvements(self) -> List[str]:
        """Suggest improvements based on current meal patterns."""
        
        suggestions = []
        analytics = self.get_variety_analytics()
        
        if analytics['variety_ratio'] < 0.3:
            suggestions.append("Try exploring more diverse meal options - you've been repeating favorites frequently")
        
        if analytics['average_satisfaction'] < 3.0:
            suggestions.append("Consider adjusting your meal preferences - recent satisfaction has been below average")
        
        # Check cuisine variety
        cuisine_count = len(analytics['cuisine_distribution'])
        if cuisine_count < self.CUISINE_VARIETY_TARGET:
            suggestions.append(f"Try meals from different cuisines - currently using {cuisine_count} cuisines, aim for {self.CUISINE_VARIETY_TARGET}+")
        
        return suggestions


class CulturalAuthenticityValidator:
    """Validates meal selections for cultural authenticity."""
    
    def __init__(self):
        self.authenticity_rules = {
            "breakfast": {
                "western_appropriate": ["eggs", "oats", "yogurt", "fruit", "toast", "pancakes"],
                "western_inappropriate": ["pasta_main_dish", "heavy_soup", "large_salad_main"],
                "asian_appropriate": ["rice", "congee", "miso_soup", "noodle_soup"],
                "mediterranean_appropriate": ["yogurt", "cheese", "olives", "bread", "fruit"]
            },
            "lunch": {
                # Lunch is generally flexible across cultures
                "universal_appropriate": ["salads", "sandwiches", "soups", "bowls", "wraps"]
            },
            "dinner": {
                "portion_expectations": "substantial",
                "completeness": "balanced_macros_required"
            }
        }
    
    def validate_meal_authenticity(
        self, 
        template_id: str, 
        meal_type: str, 
        cuisine: str, 
        ingredients: List[str]
    ) -> Tuple[bool, List[str]]:
        """
        Validate if a meal is culturally authentic and appropriate.
        
        Returns:
            Tuple of (is_valid, list_of_issues)
        """
        issues = []
        
        # Check breakfast appropriateness for Western diets
        if meal_type == "breakfast" and cuisine in ["american", "western", "standard"]:
            inappropriate = self.authenticity_rules["breakfast"]["western_inappropriate"]
            
            for ingredient in ingredients:
                for inappropriate_item in inappropriate:
                    if inappropriate_item in ingredient.lower():
                        issues.append(f"'{ingredient}' is not traditionally appropriate for Western breakfast")
        
        # Check meal timing appropriateness
        if meal_type == "breakfast" and "pasta" in template_id.lower():
            issues.append("Pasta is not culturally appropriate for breakfast in Western cuisines")
        
        is_valid = len(issues) == 0
        return is_valid, issues
    
    def suggest_authentic_alternatives(
        self, 
        template_id: str, 
        meal_type: str, 
        cuisine: str
    ) -> List[str]:
        """Suggest culturally authentic alternatives for inappropriate meals."""
        
        alternatives = []
        
        if meal_type == "breakfast" and cuisine == "western":
            alternatives = [
                "classic_scrambled_eggs",
                "avocado_toast_deluxe", 
                "greek_yogurt_parfait",
                "overnight_oats"
            ]
        
        return alternatives


def create_rotation_system_with_preferences(user_data: Dict = None) -> SmartMealRotationSystem:
    """Factory function to create rotation system with user preferences."""
    
    preferences = {}
    
    if user_data:
        preferences = {
            "likes": user_data.get("favorite_cuisines", []),
            "dislikes": user_data.get("dietary_restrictions", []),
            "activity_level": user_data.get("activity_level", "moderate"),
            "cooking_time_preference": user_data.get("max_prep_time", 30)
        }
    
    return SmartMealRotationSystem(user_preferences=preferences)
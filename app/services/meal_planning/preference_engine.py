"""
Preference Engine for filtering meals based on user preferences.

Handles complex user preferences including dietary restrictions, cuisine preferences,
cooking constraints, and nutritional goals.
"""

import logging
from typing import Any, Dict, List, Set
from dataclasses import dataclass

from app.utils.meal_planning_cache import cache_filtered_templates

logger = logging.getLogger(__name__)


@dataclass
class UserPreferences:
    """User preferences for meal filtering."""
    
    # Ingredient preferences
    included_ingredients: Set[str] = None
    excluded_ingredients: Set[str] = None
    preferred_ingredients: Set[str] = None
    avoided_ingredients: Set[str] = None
    
    # Cuisine preferences
    preferred_cuisines: Set[str] = None
    excluded_cuisines: Set[str] = None
    
    # Cooking constraints
    max_prep_time: int = None
    min_prep_time: int = None
    allowed_difficulty_levels: Set[str] = None
    available_equipment: Set[str] = None
    
    # Dietary requirements
    dietary_restrictions: Set[str] = None
    nutritional_goals: Set[str] = None
    
    # Meal variety
    preferred_tags: Set[str] = None
    excluded_tags: Set[str] = None
    
    def __post_init__(self):
        """Initialize empty sets for None values (except numeric fields)."""
        # These fields should remain None if not set, not become empty sets
        numeric_fields = {'max_prep_time', 'min_prep_time'}
        
        for field_name, field_value in self.__dict__.items():
            if field_value is None and field_name not in numeric_fields:
                setattr(self, field_name, set())


class PreferenceEngine:
    """Engine for filtering meals based on user preferences."""

    def __init__(self):
        """Initialize the preference engine."""
        self.allergen_mapping = {
            "dairy": ["milk", "cheese", "butter", "yogurt", "cream", "sour_cream"],
            "eggs": ["egg", "eggs", "egg_yolk", "egg_white"],
            "nuts": ["almonds", "walnuts", "cashews", "pecans", "pistachios", "peanuts"],
            "gluten": ["wheat", "flour", "bread", "pasta", "oats"],
            "shellfish": ["shrimp", "crab", "lobster", "mussels", "clams"],
            "fish": ["salmon", "tuna", "cod", "fish", "seafood"],
            "soy": ["soy", "tofu", "tempeh", "soy_sauce", "miso"]
        }
        
        logger.info("PreferenceEngine initialized")

    @cache_filtered_templates(timeout=1800)  # Cache for 30 minutes
    def filter_templates(self, templates: Dict[str, Any], 
                        preferences: Dict[str, Any],
                        restrictions: List[str] = None) -> Dict[str, Any]:
        """
        Filter templates based on user preferences and restrictions.
        
        Args:
            templates: Available meal templates
            preferences: User preferences dictionary
            restrictions: List of dietary restrictions
            
        Returns:
            Filtered templates that match preferences
        """
        if not templates:
            return {}
        
        # Convert preferences dict to UserPreferences object
        user_prefs = self._parse_preferences(preferences)
        restrictions = restrictions or []
        
        filtered = templates.copy()
        
        # Apply allergen/restriction filters first (hard filters)
        filtered = self._apply_restriction_filters(filtered, restrictions)
        
        # Apply user preference filters
        filtered = self._apply_ingredient_filters(filtered, user_prefs)
        filtered = self._apply_cuisine_filters(filtered, user_prefs)
        filtered = self._apply_cooking_filters(filtered, user_prefs)
        filtered = self._apply_tag_filters(filtered, user_prefs)
        filtered = self._apply_nutritional_filters(filtered, user_prefs)
        
        logger.info("Filtered %d templates from %d based on preferences", 
                   len(filtered), len(templates))
        
        return filtered

    def _parse_preferences(self, preferences: Dict[str, Any]) -> UserPreferences:
        """Parse preferences dictionary into UserPreferences object."""
        # Handle various input formats
        def to_set(value):
            if isinstance(value, str):
                return {value.lower()}
            elif isinstance(value, (list, tuple)):
                return {str(v).lower() for v in value}
            elif isinstance(value, set):
                return {str(v).lower() for v in value}
            return set()
        
        return UserPreferences(
            included_ingredients=to_set(preferences.get("included_ingredients")),
            excluded_ingredients=to_set(preferences.get("excluded_ingredients")),
            preferred_ingredients=to_set(preferences.get("preferred_ingredients")),
            avoided_ingredients=to_set(preferences.get("avoided_ingredients")),
            
            preferred_cuisines=to_set(preferences.get("preferred_cuisines")),
            excluded_cuisines=to_set(preferences.get("excluded_cuisines")),
            
            max_prep_time=preferences.get("max_prep_time"),
            min_prep_time=preferences.get("min_prep_time"),
            allowed_difficulty_levels=to_set(preferences.get("allowed_difficulty_levels")),
            available_equipment=to_set(preferences.get("available_equipment")),
            
            dietary_restrictions=to_set(preferences.get("dietary_restrictions")),
            nutritional_goals=to_set(preferences.get("nutritional_goals")),
            
            preferred_tags=to_set(preferences.get("preferred_tags")),
            excluded_tags=to_set(preferences.get("excluded_tags"))
        )

    def _apply_restriction_filters(self, templates: Dict[str, Any], 
                                 restrictions: List[str]) -> Dict[str, Any]:
        """Apply hard dietary restriction filters."""
        if not restrictions:
            return templates
        
        filtered = {}
        
        for key, template in templates.items():
            exclude_template = False
            
            for restriction in restrictions:
                if self._template_contains_allergen(template, restriction.lower()):
                    exclude_template = True
                    break
            
            if not exclude_template:
                filtered[key] = template
        
        return filtered

    def _template_contains_allergen(self, template: Dict[str, Any], allergen: str) -> bool:
        """Check if template contains a specific allergen."""
        allergen_ingredients = self.allergen_mapping.get(allergen, [allergen])
        
        template_ingredients = [
            ing.get("item", "").lower() 
            for ing in template.get("base_ingredients", [])
        ]
        
        ingredients_text = " ".join(template_ingredients)
        
        return any(allergen_ing in ingredients_text for allergen_ing in allergen_ingredients)

    def _apply_ingredient_filters(self, templates: Dict[str, Any], 
                                user_prefs: UserPreferences) -> Dict[str, Any]:
        """Apply ingredient-based filters."""
        filtered = {}
        
        for key, template in templates.items():
            template_ingredients = {
                ing.get("item", "").lower() 
                for ing in template.get("base_ingredients", [])
            }
            ingredients_text = " ".join(template_ingredients)
            
            # Must include required ingredients
            if user_prefs.included_ingredients:
                if not any(ing in ingredients_text for ing in user_prefs.included_ingredients):
                    continue
            
            # Must not include excluded ingredients
            if user_prefs.excluded_ingredients:
                if any(ing in ingredients_text for ing in user_prefs.excluded_ingredients):
                    continue
            
            filtered[key] = template
        
        return filtered

    def _apply_cuisine_filters(self, templates: Dict[str, Any], 
                             user_prefs: UserPreferences) -> Dict[str, Any]:
        """Apply cuisine-based filters."""
        filtered = {}
        
        for key, template in templates.items():
            template_cuisine = template.get("cuisine", "").lower()
            
            # Check excluded cuisines
            if user_prefs.excluded_cuisines:
                if template_cuisine in user_prefs.excluded_cuisines:
                    continue
            
            # Check preferred cuisines (if specified, only include those)
            if user_prefs.preferred_cuisines:
                if template_cuisine not in user_prefs.preferred_cuisines:
                    continue
            
            filtered[key] = template
        
        return filtered

    def _apply_cooking_filters(self, templates: Dict[str, Any], 
                             user_prefs: UserPreferences) -> Dict[str, Any]:
        """Apply cooking constraint filters."""
        filtered = {}
        
        for key, template in templates.items():
            # Check prep time constraints
            prep_time = template.get("prep_time", 0)
            
            if user_prefs.max_prep_time is not None:
                if prep_time > user_prefs.max_prep_time:
                    continue
            
            if user_prefs.min_prep_time is not None:
                if prep_time < user_prefs.min_prep_time:
                    continue
            
            # Check difficulty level
            if user_prefs.allowed_difficulty_levels:
                template_difficulty = template.get("difficulty", "medium").lower()
                if template_difficulty not in user_prefs.allowed_difficulty_levels:
                    continue
            
            # Check equipment availability
            if user_prefs.available_equipment:
                required_equipment = {eq.lower() for eq in template.get("equipment", [])}
                if not required_equipment.issubset(user_prefs.available_equipment):
                    continue
            
            filtered[key] = template
        
        return filtered

    def _apply_tag_filters(self, templates: Dict[str, Any], 
                         user_prefs: UserPreferences) -> Dict[str, Any]:
        """Apply tag-based filters."""
        filtered = {}
        
        for key, template in templates.items():
            template_tags = {tag.lower() for tag in template.get("tags", [])}
            
            # Check excluded tags
            if user_prefs.excluded_tags:
                if template_tags.intersection(user_prefs.excluded_tags):
                    continue
            
            # Check preferred tags (if specified, boost these but don't require)
            # This is a soft filter - we don't exclude if preferred tags aren't present
            
            filtered[key] = template
        
        return filtered

    def _apply_nutritional_filters(self, templates: Dict[str, Any], 
                                 user_prefs: UserPreferences) -> Dict[str, Any]:
        """Apply nutritional goal filters."""
        if not user_prefs.nutritional_goals:
            return templates
        
        filtered = {}
        
        for key, template in templates.items():
            template_tags = {tag.lower() for tag in template.get("tags", [])}
            nutrition_focus = template.get("nutrition_focus", "").lower()
            
            # Map nutritional goals to template characteristics
            goal_matches = {
                "high_protein": "high_protein" in template_tags or "protein" in nutrition_focus,
                "low_carb": "low_carb" in template_tags or "keto" in template_tags,
                "high_fiber": "fiber" in nutrition_focus or "high_fiber" in template_tags,
                "low_sodium": "low_sodium" in template_tags,
                "heart_healthy": "healthy" in template_tags or "heart_healthy" in template_tags,
                "weight_loss": "low_calorie" in template_tags or "light" in template_tags
            }
            
            # Check if template meets any of the nutritional goals
            meets_goals = any(
                goal_matches.get(goal, False) for goal in user_prefs.nutritional_goals
            )
            
            # If specific nutritional goals are set, template should meet at least one
            if user_prefs.nutritional_goals and not meets_goals:
                continue
            
            filtered[key] = template
        
        return filtered

    def score_template_preference(self, template: Dict[str, Any], 
                                user_prefs: UserPreferences) -> float:
        """
        Score how well a template matches user preferences (0-1 scale).
        
        This can be used for ranking templates by preference match.
        """
        score = 0.0
        max_score = 0.0
        
        # Preferred ingredients bonus
        if user_prefs.preferred_ingredients:
            template_ingredients = " ".join([
                ing.get("item", "").lower() 
                for ing in template.get("base_ingredients", [])
            ])
            
            matches = sum(1 for ing in user_prefs.preferred_ingredients 
                         if ing in template_ingredients)
            score += matches * 0.2
            max_score += len(user_prefs.preferred_ingredients) * 0.2
        
        # Preferred cuisines bonus
        if user_prefs.preferred_cuisines:
            template_cuisine = template.get("cuisine", "").lower()
            if template_cuisine in user_prefs.preferred_cuisines:
                score += 0.3
            max_score += 0.3
        
        # Preferred tags bonus
        if user_prefs.preferred_tags:
            template_tags = {tag.lower() for tag in template.get("tags", [])}
            matches = len(template_tags.intersection(user_prefs.preferred_tags))
            score += matches * 0.1
            max_score += len(user_prefs.preferred_tags) * 0.1
        
        # Nutritional goals bonus
        if user_prefs.nutritional_goals:
            template_tags = {tag.lower() for tag in template.get("tags", [])}
            nutrition_focus = template.get("nutrition_focus", "").lower()
            
            goal_matches = sum(1 for goal in user_prefs.nutritional_goals
                             if goal in template_tags or goal in nutrition_focus)
            score += goal_matches * 0.2
            max_score += len(user_prefs.nutritional_goals) * 0.2
        
        # Normalize score
        return score / max_score if max_score > 0 else 0.5

    def get_filter_summary(self, original_count: int, filtered_count: int, 
                          preferences: Dict[str, Any]) -> Dict[str, Any]:
        """Get a summary of filtering results."""
        return {
            "original_templates": original_count,
            "filtered_templates": filtered_count,
            "filtered_percentage": round((filtered_count / original_count) * 100, 1) if original_count > 0 else 0,
            "active_filters": self._count_active_filters(preferences),
            "recommendations": self._get_filter_recommendations(original_count, filtered_count)
        }

    def _count_active_filters(self, preferences: Dict[str, Any]) -> int:
        """Count how many preference filters are active."""
        count = 0
        filter_fields = [
            "included_ingredients", "excluded_ingredients", "preferred_cuisines",
            "excluded_cuisines", "max_prep_time", "allowed_difficulty_levels",
            "dietary_restrictions", "nutritional_goals", "excluded_tags"
        ]
        
        for field in filter_fields:
            value = preferences.get(field)
            if value:
                if isinstance(value, (list, set)) and len(value) > 0:
                    count += 1
                elif not isinstance(value, (list, set)):
                    count += 1
        
        return count

    def _get_filter_recommendations(self, original_count: int, 
                                  filtered_count: int) -> List[str]:
        """Get recommendations based on filtering results."""
        recommendations = []
        
        if filtered_count == 0:
            recommendations.append("No meals found. Try relaxing some restrictions.")
        elif filtered_count < 5:
            recommendations.append("Very few options available. Consider broadening preferences.")
        elif filtered_count < original_count * 0.1:
            recommendations.append("Limited variety. Some preferences may be too restrictive.")
        
        return recommendations
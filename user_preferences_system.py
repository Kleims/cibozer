# user_preferences_system.py - Flexible user preference and filtering system
"""
Comprehensive user preference system allowing filtering by:
- Specific ingredients (include/exclude)
- Cooking methods
- Preparation time limits
- Difficulty levels
- Cuisines
- Equipment requirements
- Nutritional goals
- Meal tags/categories
"""

from typing import Dict, List, Set, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class PreferenceType(Enum):
    INCLUDE = "include"  # Must have these
    EXCLUDE = "exclude"  # Must not have these
    PREFER = "prefer"    # Prefer these when possible
    AVOID = "avoid"      # Avoid when possible but not strict


@dataclass
class UserPreferences:
    """Comprehensive user preferences for meal planning."""
    
    # Ingredient preferences
    included_ingredients: Set[str] = field(default_factory=set)  # Must include
    excluded_ingredients: Set[str] = field(default_factory=set)  # Must exclude
    preferred_ingredients: Set[str] = field(default_factory=set)  # Prefer
    avoided_ingredients: Set[str] = field(default_factory=set)   # Avoid when possible
    
    # Cuisine preferences
    preferred_cuisines: Set[str] = field(default_factory=set)
    excluded_cuisines: Set[str] = field(default_factory=set)
    
    # Cooking method preferences
    preferred_cooking_methods: Set[str] = field(default_factory=set)
    excluded_cooking_methods: Set[str] = field(default_factory=set)
    
    # Time and difficulty constraints
    max_prep_time: Optional[int] = None  # Maximum prep time in minutes
    min_prep_time: Optional[int] = None  # Minimum prep time (some want complex meals)
    allowed_difficulty_levels: Set[str] = field(default_factory=lambda: {"very_easy", "easy", "medium", "hard"})
    
    # Equipment constraints
    available_equipment: Set[str] = field(default_factory=set)
    excluded_equipment: Set[str] = field(default_factory=set)  # Don't have or don't want to use
    
    # Nutritional preferences
    high_protein_preference: bool = False
    low_sodium_preference: bool = False
    high_fiber_preference: bool = False
    low_carb_preference: bool = False
    
    # Meal tag preferences
    preferred_tags: Set[str] = field(default_factory=set)
    excluded_tags: Set[str] = field(default_factory=set)
    
    # Variety preferences
    variety_level: str = "medium"  # low, medium, high
    repeat_meals_ok: bool = True   # Allow meal repetition
    
    # Special preferences
    comfort_food_preference: float = 0.5  # 0.0 = always adventurous, 1.0 = always comfort
    seasonal_preference: bool = True      # Prefer seasonal ingredients
    budget_conscious: bool = False        # Prefer budget-friendly options
    
    # Custom rules
    custom_rules: List[Dict[str, Any]] = field(default_factory=list)


class MealFilteringSystem:
    """System to filter meals based on user preferences."""
    
    def __init__(self, user_preferences: UserPreferences = None):
        self.preferences = user_preferences or UserPreferences()
        
        # Common ingredient categories for easy filtering
        self.ingredient_categories = {
            "dairy": {"milk", "cheese", "yogurt", "butter", "cream", "mozzarella_cheese", "cheddar_cheese", "feta_cheese", "greek_yogurt"},
            "nuts": {"almonds", "walnuts", "peanuts", "peanut_butter", "almond_butter", "cashews", "pistachios"},
            "seafood": {"salmon", "tuna", "white_fish", "shrimp", "cod", "tilapia"},
            "meat": {"chicken_breast", "ground_turkey", "ground_beef", "ham", "bacon", "turkey"},
            "grains": {"rice", "quinoa", "oats", "whole_wheat_bread", "whole_wheat_pasta", "brown_rice"},
            "spicy": {"chili", "jalapeno", "hot_sauce", "cayenne", "paprika", "sriracha"},
            "onion_family": {"onion", "garlic", "shallots", "leeks", "chives"},
            "nightshades": {"tomato", "bell_pepper", "potato", "eggplant"},
            "legumes": {"black_beans", "chickpeas", "lentils", "kidney_beans"}
        }
        
        # Equipment complexity levels
        self.equipment_levels = {
            "basic": {"pan", "pot", "knife", "cutting_board", "bowl", "spoon", "whisk"},
            "standard": {"oven", "toaster", "blender", "non_stick_pan", "baking_sheet"},
            "advanced": {"food_processor", "stand_mixer", "pressure_cooker", "mandoline", "immersion_blender"},
            "specialty": {"wok", "cast_iron_skillet", "steamer", "grill", "deep_fryer"}
        }
    
    def filter_meals(self, available_meals: Dict[str, Dict], meal_type: str = None) -> Dict[str, Dict]:
        """Filter meals based on user preferences."""
        
        filtered_meals = {}
        
        for meal_id, meal_data in available_meals.items():
            if self._meal_passes_filters(meal_id, meal_data, meal_type):
                filtered_meals[meal_id] = meal_data
        
        return filtered_meals
    
    def _meal_passes_filters(self, meal_id: str, meal_data: Dict, meal_type: str = None) -> bool:
        """Check if a meal passes all user filters."""
        
        # Extract meal ingredients
        ingredients = set()
        for ing in meal_data.get('base_ingredients', []):
            ingredients.add(ing['item'].lower())
        
        # 1. Ingredient filtering
        if not self._check_ingredient_filters(ingredients):
            return False
        
        # 2. Cuisine filtering
        if not self._check_cuisine_filters(meal_data.get('cuisine', 'unknown')):
            return False
        
        # 3. Cooking method filtering
        if not self._check_cooking_method_filters(meal_data.get('cooking_method', 'unknown')):
            return False
        
        # 4. Time constraint filtering
        if not self._check_time_constraints(meal_data.get('prep_time', 0)):
            return False
        
        # 5. Difficulty filtering
        if not self._check_difficulty_filters(meal_data.get('difficulty', 'medium')):
            return False
        
        # 6. Equipment filtering
        if not self._check_equipment_filters(meal_data.get('equipment', [])):
            return False
        
        # 7. Tag filtering
        if not self._check_tag_filters(meal_data.get('tags', [])):
            return False
        
        # 8. Nutritional preference filtering
        if not self._check_nutritional_preferences(meal_data):
            return False
        
        return True
    
    def _check_ingredient_filters(self, ingredients: Set[str]) -> bool:
        """Check ingredient-based filters."""
        
        # Must exclude any of these ingredients
        if self.preferences.excluded_ingredients.intersection(ingredients):
            return False
        
        # Must include all of these ingredients
        if self.preferences.included_ingredients and not self.preferences.included_ingredients.issubset(ingredients):
            return False
        
        # Check category exclusions (e.g., "no dairy")
        for category, category_ingredients in self.ingredient_categories.items():
            if category in self.preferences.excluded_ingredients:
                if category_ingredients.intersection(ingredients):
                    return False
        
        return True
    
    def _check_cuisine_filters(self, cuisine: str) -> bool:
        """Check cuisine-based filters."""
        
        if self.preferences.excluded_cuisines and cuisine in self.preferences.excluded_cuisines:
            return False
        
        if self.preferences.preferred_cuisines and cuisine not in self.preferences.preferred_cuisines:
            # If user has preferred cuisines, only allow those (strict filter)
            return False
        
        return True
    
    def _check_cooking_method_filters(self, cooking_method: str) -> bool:
        """Check cooking method filters."""
        
        if cooking_method in self.preferences.excluded_cooking_methods:
            return False
        
        return True
    
    def _check_time_constraints(self, prep_time: int) -> bool:
        """Check time constraint filters."""
        
        if self.preferences.max_prep_time and prep_time > self.preferences.max_prep_time:
            return False
        
        if self.preferences.min_prep_time and prep_time < self.preferences.min_prep_time:
            return False
        
        return True
    
    def _check_difficulty_filters(self, difficulty: str) -> bool:
        """Check difficulty level filters."""
        
        return difficulty in self.preferences.allowed_difficulty_levels
    
    def _check_equipment_filters(self, required_equipment: List[str]) -> bool:
        """Check equipment requirement filters."""
        
        # If user specified available equipment, meal must only use available equipment
        if self.preferences.available_equipment:
            required_set = set(required_equipment)
            if not required_set.issubset(self.preferences.available_equipment):
                return False
        
        # If user excluded certain equipment, meal cannot require it
        if self.preferences.excluded_equipment:
            required_set = set(required_equipment)
            if required_set.intersection(self.preferences.excluded_equipment):
                return False
        
        return True
    
    def _check_tag_filters(self, meal_tags: List[str]) -> bool:
        """Check meal tag filters."""
        
        meal_tag_set = set(meal_tags)
        
        # Must not have excluded tags
        if self.preferences.excluded_tags.intersection(meal_tag_set):
            return False
        
        # If preferred tags specified, must have at least one
        if self.preferences.preferred_tags and not self.preferences.preferred_tags.intersection(meal_tag_set):
            return False
        
        return True
    
    def _check_nutritional_preferences(self, meal_data: Dict) -> bool:
        """Check nutritional preference filters."""
        
        # These would be more sophisticated with actual nutritional data
        tags = set(meal_data.get('tags', []))
        nutrition_focus = meal_data.get('nutrition_focus', '')
        
        if self.preferences.high_protein_preference:
            if 'high_protein' not in tags and 'protein' not in nutrition_focus:
                return False
        
        if self.preferences.low_sodium_preference:
            if 'high_sodium' in tags:
                return False
        
        if self.preferences.high_fiber_preference:
            if 'fiber_rich' not in tags and 'fiber' not in nutrition_focus:
                return False
        
        if self.preferences.low_carb_preference:
            if 'high_carb' in tags or 'pasta' in meal_data.get('name', '').lower():
                return False
        
        return True
    
    def score_meal_preference(self, meal_id: str, meal_data: Dict) -> float:
        """Score how well a meal matches user preferences (0-100)."""
        
        score = 50.0  # Base score
        
        # Extract meal details
        ingredients = {ing['item'].lower() for ing in meal_data.get('base_ingredients', [])}
        cuisine = meal_data.get('cuisine', 'unknown')
        cooking_method = meal_data.get('cooking_method', 'unknown')
        tags = set(meal_data.get('tags', []))
        
        # Bonus for preferred ingredients
        preferred_ingredient_matches = ingredients.intersection(self.preferences.preferred_ingredients)
        score += len(preferred_ingredient_matches) * 5
        
        # Penalty for avoided ingredients (but not excluded)
        avoided_ingredient_matches = ingredients.intersection(self.preferences.avoided_ingredients)
        score -= len(avoided_ingredient_matches) * 3
        
        # Bonus for preferred cuisine
        if cuisine in self.preferences.preferred_cuisines:
            score += 15
        
        # Bonus for preferred cooking methods
        if cooking_method in self.preferences.preferred_cooking_methods:
            score += 10
        
        # Bonus for preferred tags
        preferred_tag_matches = tags.intersection(self.preferences.preferred_tags)
        score += len(preferred_tag_matches) * 3
        
        # Comfort food vs adventurous adjustment
        if cuisine == 'simple' or 'comfort_food' in tags:
            score += self.preferences.comfort_food_preference * 20
        else:
            score += (1.0 - self.preferences.comfort_food_preference) * 20
        
        # Time preference scoring
        prep_time = meal_data.get('prep_time', 0)
        if self.preferences.max_prep_time:
            if prep_time <= self.preferences.max_prep_time * 0.7:  # Well under limit
                score += 5
        
        return max(0.0, min(100.0, score))
    
    def get_filtering_summary(self) -> Dict[str, Any]:
        """Get a summary of current filtering settings."""
        
        return {
            "ingredient_filters": {
                "excluded": list(self.preferences.excluded_ingredients),
                "included": list(self.preferences.included_ingredients),
                "preferred": list(self.preferences.preferred_ingredients),
                "avoided": list(self.preferences.avoided_ingredients)
            },
            "cuisine_filters": {
                "preferred": list(self.preferences.preferred_cuisines),
                "excluded": list(self.preferences.excluded_cuisines)
            },
            "time_constraints": {
                "max_prep_time": self.preferences.max_prep_time,
                "min_prep_time": self.preferences.min_prep_time
            },
            "difficulty_levels": list(self.preferences.allowed_difficulty_levels),
            "equipment": {
                "available": list(self.preferences.available_equipment),
                "excluded": list(self.preferences.excluded_equipment)
            },
            "nutritional_preferences": {
                "high_protein": self.preferences.high_protein_preference,
                "low_sodium": self.preferences.low_sodium_preference,
                "high_fiber": self.preferences.high_fiber_preference,
                "low_carb": self.preferences.low_carb_preference
            },
            "comfort_vs_adventurous": self.preferences.comfort_food_preference
        }


def create_user_preferences_from_profile(user_profile: Dict) -> UserPreferences:
    """Create UserPreferences from a user profile dictionary."""
    
    prefs = UserPreferences()
    
    # Handle common user inputs
    if "allergies" in user_profile:
        prefs.excluded_ingredients.update(user_profile["allergies"])
    
    if "dislikes" in user_profile:
        prefs.avoided_ingredients.update(user_profile["dislikes"])
    
    if "favorites" in user_profile:
        prefs.preferred_ingredients.update(user_profile["favorites"])
    
    if "max_cooking_time" in user_profile:
        prefs.max_prep_time = user_profile["max_cooking_time"]
    
    if "dietary_restrictions" in user_profile:
        restrictions = user_profile["dietary_restrictions"]
        if "vegetarian" in restrictions:
            prefs.excluded_ingredients.update({"beef", "pork", "chicken", "turkey", "fish", "seafood"})
        if "vegan" in restrictions:
            prefs.excluded_ingredients.update({"meat", "dairy", "eggs"})
        if "gluten_free" in restrictions:
            prefs.excluded_ingredients.update({"wheat", "bread", "pasta"})
    
    if "equipment_available" in user_profile:
        prefs.available_equipment.update(user_profile["equipment_available"])
    
    if "preferred_cuisines" in user_profile:
        prefs.preferred_cuisines.update(user_profile["preferred_cuisines"])
    
    return prefs


# Preset preference profiles for common use cases
PRESET_PROFILES = {
    "busy_professional": UserPreferences(
        max_prep_time=20,
        preferred_tags={"quick", "portable", "meal_prep"},
        excluded_cooking_methods={"slow_cook", "complex"},
        allowed_difficulty_levels={"very_easy", "easy"}
    ),
    
    "health_focused": UserPreferences(
        high_protein_preference=True,
        low_sodium_preference=True,
        high_fiber_preference=True,
        preferred_tags={"healthy", "anti_inflammatory", "omega3"},
        excluded_tags={"processed", "fried"}
    ),
    
    "comfort_food_lover": UserPreferences(
        comfort_food_preference=0.8,
        preferred_cuisines={"american", "simple"},
        preferred_tags={"comfort_food", "family_friendly", "hearty"}
    ),
    
    "adventurous_eater": UserPreferences(
        comfort_food_preference=0.2,
        variety_level="high",
        preferred_cuisines={"thai", "korean", "mediterranean", "indian", "japanese"},
        excluded_cuisines={"simple"}
    ),
    
    "minimal_equipment": UserPreferences(
        available_equipment={"pan", "pot", "knife", "cutting_board", "microwave"},
        excluded_equipment={"oven", "blender", "food_processor"},
        preferred_cooking_methods={"no_cook", "one_pan", "microwave"}
    ),
    
    "no_dairy_no_nuts": UserPreferences(
        excluded_ingredients={"dairy", "nuts", "milk", "cheese", "almonds", "peanuts"},
        excluded_tags={"dairy", "nuts"}
    )
}


def get_preset_profile(profile_name: str) -> UserPreferences:
    """Get a preset preference profile."""
    return PRESET_PROFILES.get(profile_name, UserPreferences())
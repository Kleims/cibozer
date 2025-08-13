"""
Template Manager for meal planning templates.

Handles loading, filtering, and manipulating meal templates for the meal planning service.
"""

import logging
import random
from typing import Any, Dict, List, Optional
from collections import defaultdict

from app.utils.meal_planning_cache import cache_filtered_templates

logger = logging.getLogger(__name__)


class TemplateManager:
    """Manages meal templates for the meal planning service."""

    def __init__(self, templates: Dict[str, Any]):
        """Initialize with meal templates."""
        self.templates = templates
        self.templates_by_type = self._organize_by_meal_type()
        self.templates_by_cuisine = self._organize_by_cuisine()
        self.templates_by_diet = self._organize_by_diet()
        
        logger.info("TemplateManager initialized with %d templates", len(templates))

    def _organize_by_meal_type(self) -> Dict[str, Dict[str, Any]]:
        """Organize templates by meal type."""
        organized = defaultdict(dict)
        for key, template in self.templates.items():
            meal_type = template.get("meal_type", "unknown")
            organized[meal_type][key] = template
        return dict(organized)

    def _organize_by_cuisine(self) -> Dict[str, Dict[str, Any]]:
        """Organize templates by cuisine."""
        organized = defaultdict(dict)
        for key, template in self.templates.items():
            cuisine = template.get("cuisine", "unknown")
            organized[cuisine][key] = template
        return dict(organized)

    def _organize_by_diet(self) -> Dict[str, Dict[str, Any]]:
        """Organize templates by diet compatibility."""
        organized = defaultdict(dict)
        
        for key, template in self.templates.items():
            tags = template.get("tags", [])
            
            # Standard diet includes everything
            organized["standard"][key] = template
            
            # Vegetarian
            if "vegetarian" in tags or not self._contains_meat(template):
                organized["vegetarian"][key] = template
            
            # Vegan
            if "vegan" in tags or (not self._contains_meat(template) and not self._contains_dairy(template)):
                organized["vegan"][key] = template
            
            # Keto
            if "keto" in tags or "low_carb" in tags:
                organized["keto"][key] = template
            
            # Mediterranean
            if "mediterranean" in tags or template.get("cuisine") == "mediterranean":
                organized["mediterranean"][key] = template
            
            # Pescatarian
            if ("pescatarian" in tags or "fish" in tags or 
                template.get("cuisine") == "seafood" or 
                not self._contains_meat_except_fish(template)):
                organized["pescatarian"][key] = template

        return dict(organized)

    def _contains_meat(self, template: Dict[str, Any]) -> bool:
        """Check if template contains meat ingredients."""
        meat_keywords = ["beef", "chicken", "pork", "lamb", "turkey", "bacon", "sausage", "ham"]
        ingredients = [ing.get("item", "").lower() for ing in template.get("base_ingredients", [])]
        return any(meat in " ".join(ingredients) for meat in meat_keywords)

    def _contains_dairy(self, template: Dict[str, Any]) -> bool:
        """Check if template contains dairy ingredients."""
        dairy_keywords = ["milk", "cheese", "butter", "yogurt", "cream", "sour_cream"]
        ingredients = [ing.get("item", "").lower() for ing in template.get("base_ingredients", [])]
        return any(dairy in " ".join(ingredients) for dairy in dairy_keywords)

    def _contains_meat_except_fish(self, template: Dict[str, Any]) -> bool:
        """Check if template contains meat except fish."""
        meat_keywords = ["beef", "chicken", "pork", "lamb", "turkey", "bacon", "sausage", "ham"]
        ingredients = [ing.get("item", "").lower() for ing in template.get("base_ingredients", [])]
        return any(meat in " ".join(ingredients) for meat in meat_keywords)

    @cache_filtered_templates()
    def get_templates_for_diet(self, diet_type: str) -> Dict[str, Any]:
        """Get templates suitable for a specific diet type."""
        return self.templates_by_diet.get(diet_type, {})

    def get_templates_for_meal_type(self, meal_type: str) -> Dict[str, Any]:
        """Get templates for a specific meal type."""
        return self.templates_by_type.get(meal_type, {})

    def get_templates_for_cuisine(self, cuisine: str) -> Dict[str, Any]:
        """Get templates for a specific cuisine."""
        return self.templates_by_cuisine.get(cuisine, {})

    @cache_filtered_templates(timeout=3600)  # Cache for 1 hour
    def filter_by_prep_time(self, templates: Dict[str, Any], 
                           max_prep_time: int) -> Dict[str, Any]:
        """Filter templates by maximum prep time."""
        return {
            key: template for key, template in templates.items()
            if template.get("prep_time", 0) <= max_prep_time
        }

    def filter_by_difficulty(self, templates: Dict[str, Any], 
                           allowed_difficulties: List[str]) -> Dict[str, Any]:
        """Filter templates by difficulty level."""
        return {
            key: template for key, template in templates.items()
            if template.get("difficulty", "medium") in allowed_difficulties
        }

    def filter_by_equipment(self, templates: Dict[str, Any], 
                          available_equipment: List[str]) -> Dict[str, Any]:
        """Filter templates by available equipment."""
        filtered = {}
        for key, template in templates.items():
            required_equipment = template.get("equipment", [])
            if all(equip in available_equipment for equip in required_equipment):
                filtered[key] = template
        return filtered

    def filter_by_tags(self, templates: Dict[str, Any], 
                      required_tags: List[str], 
                      excluded_tags: List[str] = None) -> Dict[str, Any]:
        """Filter templates by tags."""
        excluded_tags = excluded_tags or []
        filtered = {}
        
        for key, template in templates.items():
            template_tags = template.get("tags", [])
            
            # Check required tags
            if required_tags and not any(tag in template_tags for tag in required_tags):
                continue
            
            # Check excluded tags
            if any(tag in template_tags for tag in excluded_tags):
                continue
                
            filtered[key] = template
            
        return filtered

    def generate_meal_from_template(self, template: Dict[str, Any], 
                                  target_calories: int) -> Dict[str, Any]:
        """Generate a meal instance from a template."""
        base_calories = self._estimate_template_calories(template)
        
        # Calculate scaling factor
        scaling_factor = target_calories / max(base_calories, 100)  # Avoid division by zero
        
        meal = {
            "name": template.get("name", "Unknown Meal"),
            "meal_type": template.get("meal_type", "meal"),
            "cuisine": template.get("cuisine", "unknown"),
            "calories": round(target_calories),
            "prep_time": template.get("prep_time", 15),
            "difficulty": template.get("difficulty", "medium"),
            "ingredients": self._scale_ingredients(template.get("base_ingredients", []), scaling_factor),
            "instructions": template.get("cooking_instructions", []),
            "tags": template.get("tags", []),
            "nutrition": self._estimate_nutrition(template, scaling_factor),
            "cultural_notes": template.get("cultural_notes", ""),
            "template_id": template.get("template_id", "unknown")
        }
        
        return meal

    def _estimate_template_calories(self, template: Dict[str, Any]) -> int:
        """Estimate base calories for a template."""
        # Simple calorie estimation based on ingredients
        # This could be enhanced with a more sophisticated nutrition database
        
        calorie_estimates = {
            "egg": 70, "eggs": 70,
            "bread": 80, "toast": 80,
            "butter": 100, "oil": 120,
            "cheese": 100, "milk": 60,
            "chicken": 165, "beef": 250,
            "rice": 130, "pasta": 130,
            "potato": 80, "avocado": 160,
            "banana": 105, "apple": 80,
            "yogurt": 100, "oats": 150
        }
        
        total_calories = 300  # Base calories
        
        for ingredient in template.get("base_ingredients", []):
            item = ingredient.get("item", "").lower()
            amount = ingredient.get("amount", 1)
            
            # Find matching calorie estimate
            for food, cals in calorie_estimates.items():
                if food in item:
                    total_calories += cals * amount
                    break
                    
        return max(total_calories, 200)  # Minimum 200 calories

    def _scale_ingredients(self, ingredients: List[Dict], scaling_factor: float) -> List[Dict]:
        """Scale ingredient amounts based on calorie target."""
        scaled = []
        for ingredient in ingredients:
            scaled_ingredient = ingredient.copy()
            if "amount" in scaled_ingredient:
                scaled_ingredient["amount"] = round(
                    scaled_ingredient["amount"] * scaling_factor, 2
                )
            scaled.append(scaled_ingredient)
        return scaled

    def _estimate_nutrition(self, template: Dict[str, Any], scaling_factor: float) -> Dict[str, Any]:
        """Estimate nutritional content."""
        # Basic nutrition estimation - could be enhanced with real nutrition data
        base_calories = self._estimate_template_calories(template)
        scaled_calories = base_calories * scaling_factor
        
        # Simple macro distribution based on meal type and tags
        tags = template.get("tags", [])
        
        if "high_protein" in tags:
            protein_ratio, carb_ratio, fat_ratio = 0.30, 0.35, 0.35
        elif "low_carb" in tags or "keto" in tags:
            protein_ratio, carb_ratio, fat_ratio = 0.25, 0.10, 0.65
        elif "healthy" in tags:
            protein_ratio, carb_ratio, fat_ratio = 0.20, 0.50, 0.30
        else:
            protein_ratio, carb_ratio, fat_ratio = 0.15, 0.55, 0.30
        
        return {
            "protein": round((scaled_calories * protein_ratio) / 4, 1),  # 4 cal/g
            "carbs": round((scaled_calories * carb_ratio) / 4, 1),       # 4 cal/g
            "fat": round((scaled_calories * fat_ratio) / 9, 1),          # 9 cal/g
            "fiber": round(random.uniform(3, 8), 1),                     # Estimate
            "sodium": round(random.uniform(200, 800), 1)                 # Estimate
        }

    def get_template_stats(self) -> Dict[str, int]:
        """Get statistics about templates."""
        stats = {
            "total_templates": len(self.templates),
            "by_meal_type": {k: len(v) for k, v in self.templates_by_type.items()},
            "by_cuisine": {k: len(v) for k, v in self.templates_by_cuisine.items()},
            "by_diet": {k: len(v) for k, v in self.templates_by_diet.items()}
        }
        return stats

    def get_random_template(self, filters: Dict[str, Any] = None) -> Optional[Dict[str, Any]]:
        """Get a random template with optional filters."""
        templates = self.templates
        
        if filters:
            if "meal_type" in filters:
                templates = self.get_templates_for_meal_type(filters["meal_type"])
            if "cuisine" in filters:
                templates = self.get_templates_for_cuisine(filters["cuisine"])
            if "diet_type" in filters:
                templates = self.get_templates_for_diet(filters["diet_type"])
        
        if not templates:
            return None
            
        return random.choice(list(templates.values()))

    def search_templates(self, query: str) -> Dict[str, Any]:
        """Search templates by name or ingredients."""
        query = query.lower()
        results = {}
        
        for key, template in self.templates.items():
            # Search in name
            if query in template.get("name", "").lower():
                results[key] = template
                continue
                
            # Search in ingredients
            ingredients_text = " ".join([
                ing.get("item", "") for ing in template.get("base_ingredients", [])
            ]).lower()
            
            if query in ingredients_text:
                results[key] = template
                continue
                
            # Search in tags
            tags_text = " ".join(template.get("tags", [])).lower()
            if query in tags_text:
                results[key] = template
        
        return results
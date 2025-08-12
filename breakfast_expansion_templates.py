"""Breakfast expansion templates for international breakfast options."""

# Import from the organized meal_templates folder if available
try:
    from meal_templates.breakfast_expansion_templates import BREAKFAST_EXPANSION_TEMPLATES
except ImportError:
    # Fallback templates if the organized structure isn't available
    BREAKFAST_EXPANSION_TEMPLATES = {
        "buttermilk_pancakes": {
            "name": "Buttermilk Pancakes",
            "meal_type": "breakfast",
            "cuisine": "american",
            "cooking_method": "pan_fried",
            "prep_time": 20,
            "difficulty": "easy",
            "equipment": ["mixing_bowl", "pan"],
            "tags": ["fluffy", "comfort_food", "sweet"],
            "base_ingredients": [
                {"name": "all-purpose flour", "amount": 1, "unit": "cup"},
                {"name": "buttermilk", "amount": 1, "unit": "cup"},
                {"name": "egg", "amount": 1, "unit": "large"},
                {"name": "baking powder", "amount": 1, "unit": "tsp"},
                {"name": "sugar", "amount": 2, "unit": "tbsp"}
            ],
            "cooking_instructions": [
                "Mix dry ingredients in a large bowl",
                "Whisk together buttermilk and egg in separate bowl",
                "Combine wet and dry ingredients until just mixed",
                "Heat pan over medium heat and cook pancakes until golden",
                "Serve hot with syrup"
            ],
            "nutrition_focus": "balanced_carbs",
            "cultural_notes": "Classic American breakfast comfort food"
        },
        "vietnamese_pho_breakfast": {
            "name": "Vietnamese Breakfast Pho",
            "meal_type": "breakfast",
            "cuisine": "vietnamese",
            "cooking_method": "simmered",
            "prep_time": 30,
            "difficulty": "medium",
            "equipment": ["large_pot", "strainer"],
            "tags": ["warming", "aromatic", "protein_rich"],
            "base_ingredients": [
                {"name": "rice noodles", "amount": 4, "unit": "oz"},
                {"name": "beef broth", "amount": 3, "unit": "cup"},
                {"name": "thin beef slices", "amount": 4, "unit": "oz"},
                {"name": "onion", "amount": 0.5, "unit": "medium"},
                {"name": "star anise", "amount": 2, "unit": "whole"}
            ],
            "cooking_instructions": [
                "Soak rice noodles in hot water until soft",
                "Simmer broth with onion and star anise for 15 minutes",
                "Strain broth and return to pot",
                "Place noodles in bowls, top with raw beef",
                "Ladle hot broth over to cook beef"
            ],
            "nutrition_focus": "warming_protein_light",
            "cultural_notes": "Traditional Vietnamese breakfast, warming and energizing"
        }
    }

# Re-export for backward compatibility
__all__ = ['BREAKFAST_EXPANSION_TEMPLATES']
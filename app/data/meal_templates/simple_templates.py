# simple_everyday_meals.py - Simple, everyday meals without specific cuisine focus
"""
Simple, everyday meal templates for people who want:
- Basic, familiar foods
- Quick preparation
- No exotic ingredients
- Comfort food classics
- Simple cooking methods
"""

SIMPLE_EVERYDAY_MEALS = {
    
    # ========== SIMPLE BREAKFAST OPTIONS ==========
    
    "basic_oatmeal": {
        "name": "Basic Oatmeal with Fruit",
        "meal_type": "breakfast",
        "cuisine": "simple",
        "cooking_method": "cooked",
        "prep_time": 7,
        "difficulty": "very_easy",
        "equipment": ["pot", "spoon"],
        "tags": ["vegetarian", "simple", "filling", "budget_friendly"],
        "base_ingredients": [
            {"item": "oats", "amount": 0.5, "unit": "cup"},
            {"item": "milk", "amount": 1, "unit": "cup"},
            {"item": "banana", "amount": 0.5, "unit": "medium"},
            {"item": "honey", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Bring milk to a simmer in small pot",
            "Add oats, stir well",
            "Cook 5 minutes, stirring occasionally",
            "Remove from heat when creamy",
            "Slice banana on top",
            "Drizzle with honey"
        ],
        "nutrition_focus": "fiber_sustained_energy",
        "cultural_notes": "Classic comfort breakfast, simple and satisfying"
    },
    
    "scrambled_eggs_plain": {
        "name": "Plain Scrambled Eggs",
        "meal_type": "breakfast", 
        "cuisine": "simple",
        "cooking_method": "pan_fried",
        "prep_time": 5,
        "difficulty": "easy",
        "equipment": ["pan", "whisk"],
        "tags": ["vegetarian", "high_protein", "quick", "basic"],
        "base_ingredients": [
            {"item": "eggs", "amount": 3, "unit": "whole"},
            {"item": "butter", "amount": 1, "unit": "tbsp"},
            {"item": "milk", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Crack eggs into bowl, add milk",
            "Whisk until well combined",
            "Heat butter in pan over medium-low heat",
            "Pour in eggs, let sit 30 seconds",
            "Gently stir with spatula",
            "Continue stirring until just set",
            "Season with salt and pepper"
        ],
        "nutrition_focus": "high_protein",
        "cultural_notes": "Basic breakfast staple, perfect protein start"
    },
    
    "toast_with_peanut_butter": {
        "name": "Toast with Peanut Butter and Banana",
        "meal_type": "breakfast",
        "cuisine": "simple", 
        "cooking_method": "assembled",
        "prep_time": 3,
        "difficulty": "very_easy",
        "equipment": ["toaster"],
        "tags": ["vegetarian", "quick", "kid_friendly", "portable"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"},
            {"item": "peanut_butter", "amount": 2, "unit": "tbsp"},
            {"item": "banana", "amount": 1, "unit": "medium"}
        ],
        "cooking_instructions": [
            "Toast bread until golden brown",
            "Spread peanut butter evenly on toast",
            "Slice banana into rounds",
            "Arrange banana slices on peanut butter",
            "Cut diagonally if desired"
        ],
        "nutrition_focus": "protein_healthy_fats",
        "cultural_notes": "Classic American comfort food, beloved by kids and adults"
    },
    
    # ========== SIMPLE LUNCH OPTIONS ==========
    
    "grilled_chicken_salad": {
        "name": "Simple Grilled Chicken Salad",
        "meal_type": "lunch",
        "cuisine": "simple",
        "cooking_method": "grilled",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["grill_pan", "salad_bowl"],
        "tags": ["high_protein", "low_carb", "fresh", "healthy"],
        "base_ingredients": [
            {"item": "chicken_breast", "amount": 4, "unit": "oz"},
            {"item": "lettuce", "amount": 3, "unit": "cups"},
            {"item": "tomato", "amount": 1, "unit": "medium"},
            {"item": "cucumber", "amount": 0.5, "unit": "medium"},
            {"item": "olive_oil", "amount": 1, "unit": "tbsp"},
            {"item": "lemon", "amount": 0.5, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Season chicken breast with salt and pepper",
            "Heat grill pan over medium-high heat",
            "Cook chicken 6-7 minutes per side until done",
            "Let chicken rest 5 minutes, then slice",
            "Wash and chop lettuce, tomato, cucumber",
            "Arrange salad in bowl, top with sliced chicken",
            "Dress with olive oil and lemon juice"
        ],
        "nutrition_focus": "lean_protein",
        "cultural_notes": "Simple, healthy lunch option that's always satisfying"
    },
    
    "ham_and_cheese_sandwich": {
        "name": "Ham and Cheese Sandwich",
        "meal_type": "lunch",
        "cuisine": "simple",
        "cooking_method": "assembled",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["cutting_board"],
        "tags": ["quick", "portable", "kid_friendly", "lunch_box"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"},
            {"item": "ham", "amount": 3, "unit": "oz"},
            {"item": "cheddar_cheese", "amount": 1, "unit": "slice"},
            {"item": "lettuce", "amount": 2, "unit": "leaves"},
            {"item": "tomato", "amount": 2, "unit": "slices"},
            {"item": "mayonnaise", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Lay out bread slices",
            "Spread mayonnaise on one slice",
            "Layer ham, cheese, lettuce, and tomato",
            "Top with second bread slice",
            "Cut diagonally in half",
            "Wrap if taking to-go"
        ],
        "nutrition_focus": "balanced_meal",
        "cultural_notes": "Classic deli sandwich, perfect for lunch boxes and picnics"
    },
    
    "chicken_soup_simple": {
        "name": "Simple Chicken Noodle Soup",
        "meal_type": "lunch",
        "cuisine": "simple",
        "cooking_method": "simmered",
        "prep_time": 25,
        "difficulty": "easy",
        "equipment": ["large_pot", "ladle"],
        "tags": ["comfort_food", "warming", "sick_day", "family_friendly"],
        "base_ingredients": [
            {"item": "chicken_broth", "amount": 2, "unit": "cups"},
            {"item": "chicken_breast", "amount": 3, "unit": "oz"},
            {"item": "carrots", "amount": 1, "unit": "medium"},
            {"item": "celery", "amount": 1, "unit": "stalk"},
            {"item": "egg_noodles", "amount": 0.5, "unit": "cup"},
            {"item": "onion", "amount": 0.25, "unit": "medium"}
        ],
        "cooking_instructions": [
            "Dice chicken, carrots, celery, and onion",
            "Heat oil in large pot, cook chicken until done",
            "Add onion, cook until soft",
            "Add carrots and celery, cook 3 minutes",
            "Add chicken broth, bring to boil",
            "Add noodles, simmer 8-10 minutes",
            "Season with salt, pepper, and herbs"
        ],
        "nutrition_focus": "comfort_protein",
        "cultural_notes": "Classic comfort food, perfect for cold days or when feeling unwell"
    },
    
    # ========== SIMPLE DINNER OPTIONS ==========
    
    "grilled_chicken_and_vegetables": {
        "name": "Grilled Chicken with Steamed Vegetables",
        "meal_type": "dinner",
        "cuisine": "simple",
        "cooking_method": "grilled",
        "prep_time": 25,
        "difficulty": "easy",
        "equipment": ["grill_pan", "steamer"],
        "tags": ["high_protein", "healthy", "balanced", "simple"],
        "base_ingredients": [
            {"item": "chicken_breast", "amount": 5, "unit": "oz"},
            {"item": "broccoli", "amount": 1, "unit": "cup"},
            {"item": "carrots", "amount": 0.5, "unit": "cup"},
            {"item": "brown_rice", "amount": 0.5, "unit": "cup_cooked"},
            {"item": "olive_oil", "amount": 1, "unit": "tbsp"},
            {"item": "lemon", "amount": 0.5, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Season chicken with salt, pepper, and olive oil",
            "Heat grill pan over medium-high heat",
            "Cook chicken 6-7 minutes per side until done",
            "Steam broccoli and carrots until tender-crisp",
            "Cook brown rice according to package directions",
            "Let chicken rest 5 minutes, then slice",
            "Serve chicken over rice with vegetables",
            "Drizzle with lemon juice"
        ],
        "nutrition_focus": "lean_protein_vegetables",
        "cultural_notes": "Simple, balanced dinner that hits all food groups"
    },
    
    "baked_fish_with_rice": {
        "name": "Baked Fish with Rice and Green Beans",
        "meal_type": "dinner",
        "cuisine": "simple",
        "cooking_method": "baked",
        "prep_time": 30,
        "difficulty": "easy",
        "equipment": ["baking_dish", "pot"],
        "tags": ["pescatarian", "omega3", "simple", "healthy"],
        "base_ingredients": [
            {"item": "white_fish", "amount": 5, "unit": "oz"},
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "green_beans", "amount": 1, "unit": "cup"},
            {"item": "butter", "amount": 1, "unit": "tbsp"},
            {"item": "lemon", "amount": 0.5, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Preheat oven to 400°F (200°C)",
            "Season fish with salt, pepper, and lemon juice",
            "Place fish in baking dish with butter",
            "Bake 15-18 minutes until fish flakes easily",
            "Cook rice according to package directions",
            "Steam green beans until tender",
            "Serve fish over rice with green beans on side"
        ],
        "nutrition_focus": "omega3_complete_meal",
        "cultural_notes": "Simple, healthy dinner focusing on clean flavors"
    },
    
    "spaghetti_with_meat_sauce": {
        "name": "Simple Spaghetti with Meat Sauce",
        "meal_type": "dinner",
        "cuisine": "simple",
        "cooking_method": "simmered",
        "prep_time": 35,
        "difficulty": "medium",
        "equipment": ["large_pot", "pan"],
        "tags": ["comfort_food", "family_friendly", "satisfying"],
        "base_ingredients": [
            {"item": "whole_wheat_pasta", "amount": 2.5, "unit": "oz_dry"},
            {"item": "ground_beef", "amount": 3, "unit": "oz"},
            {"item": "tomato_sauce", "amount": 0.75, "unit": "cup"},
            {"item": "onion", "amount": 0.25, "unit": "medium"},
            {"item": "garlic", "amount": 1, "unit": "clove"},
            {"item": "parmesan_cheese", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Cook pasta according to package directions",
            "Brown ground beef in large pan, breaking it up",
            "Add diced onion, cook until soft",
            "Add minced garlic, cook 1 minute",
            "Add tomato sauce, simmer 15 minutes",
            "Season with salt, pepper, and Italian herbs",
            "Serve sauce over drained pasta",
            "Top with parmesan cheese"
        ],
        "nutrition_focus": "protein_carbs",
        "cultural_notes": "Classic family dinner, simple and satisfying"
    },
    
    "beef_and_potato_skillet": {
        "name": "Ground Beef and Potato Skillet",
        "meal_type": "dinner",
        "cuisine": "simple",
        "cooking_method": "skillet",
        "prep_time": 30,
        "difficulty": "easy",
        "equipment": ["large_skillet"],
        "tags": ["one_pan", "hearty", "comfort_food", "filling"],
        "base_ingredients": [
            {"item": "ground_beef", "amount": 4, "unit": "oz"},
            {"item": "potatoes", "amount": 2, "unit": "medium"},
            {"item": "onion", "amount": 0.5, "unit": "medium"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"},
            {"item": "cheddar_cheese", "amount": 0.25, "unit": "cup"},
            {"item": "vegetable_oil", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Dice potatoes into 1/2 inch cubes",
            "Heat oil in large skillet over medium-high heat",
            "Add potatoes, cook 10 minutes until starting to brown",
            "Add diced onion and bell pepper, cook 5 minutes",
            "Push vegetables to one side, add ground beef",
            "Cook beef until browned, breaking it up",
            "Mix everything together, cook 5 more minutes",
            "Top with cheese, cover until melted"
        ],
        "nutrition_focus": "hearty_protein",
        "cultural_notes": "Simple one-pan dinner, hearty and satisfying"
    },
    
    # ========== SIMPLE SNACK OPTIONS ==========
    
    "apple_with_peanut_butter": {
        "name": "Apple Slices with Peanut Butter",
        "meal_type": "snack",
        "cuisine": "simple",
        "cooking_method": "no_cook",
        "prep_time": 3,
        "difficulty": "very_easy",
        "equipment": ["knife"],
        "tags": ["healthy", "quick", "portable", "kid_friendly"],
        "base_ingredients": [
            {"item": "apple", "amount": 1, "unit": "medium"},
            {"item": "peanut_butter", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Wash apple thoroughly",
            "Cut apple into 8 wedges, remove core",
            "Arrange on plate",
            "Serve with peanut butter for dipping"
        ],
        "nutrition_focus": "fiber_protein",
        "cultural_notes": "Classic American snack, perfect balance of sweet and protein"
    },
    
    "cheese_and_crackers": {
        "name": "Cheese and Whole Grain Crackers",
        "meal_type": "snack",
        "cuisine": "simple",
        "cooking_method": "assembled",
        "prep_time": 2,
        "difficulty": "very_easy",
        "equipment": ["plate"],
        "tags": ["quick", "portable", "satisfying", "calcium"],
        "base_ingredients": [
            {"item": "whole_grain_crackers", "amount": 10, "unit": "pieces"},
            {"item": "cheddar_cheese", "amount": 1, "unit": "oz"}
        ],
        "cooking_instructions": [
            "Arrange crackers on plate",
            "Cut cheese into small pieces",
            "Place cheese on crackers",
            "Serve immediately"
        ],
        "nutrition_focus": "calcium_protein",
        "cultural_notes": "Simple, classic snack that's always satisfying"
    }
}

# Add simple meals to existing diet mappings
SIMPLE_MEAL_ADDITIONS = {
    "standard": {
        "breakfast": ["basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"],
        "lunch": ["grilled_chicken_salad", "ham_and_cheese_sandwich", "chicken_soup_simple"],
        "dinner": ["grilled_chicken_and_vegetables", "baked_fish_with_rice", "spaghetti_with_meat_sauce", "beef_and_potato_skillet"],
        "snack": ["apple_with_peanut_butter", "cheese_and_crackers"]
    },
    
    "vegetarian": {
        "breakfast": ["basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"],
        "lunch": ["chicken_soup_simple"],  # Can be made vegetarian with vegetable broth
        "dinner": ["spaghetti_with_meat_sauce"],  # Can use plant-based meat
        "snack": ["apple_with_peanut_butter", "cheese_and_crackers"]
    },
    
    "pescatarian": {
        "breakfast": ["basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"],
        "lunch": ["grilled_chicken_salad", "chicken_soup_simple"],  # Can substitute fish
        "dinner": ["baked_fish_with_rice", "grilled_chicken_and_vegetables"],
        "snack": ["apple_with_peanut_butter", "cheese_and_crackers"]
    }
}

def get_simple_meal_template(template_id):
    """Get simple meal template by ID."""
    return SIMPLE_EVERYDAY_MEALS.get(template_id, None)

def get_all_simple_meals():
    """Get all simple meal template IDs."""
    return list(SIMPLE_EVERYDAY_MEALS.keys())

def count_simple_meals_by_type():
    """Count simple meals by meal type."""
    counts = {"breakfast": 0, "lunch": 0, "dinner": 0, "snack": 0}
    for meal_data in SIMPLE_EVERYDAY_MEALS.values():
        meal_type = meal_data.get("meal_type", "unknown")
        if meal_type in counts:
            counts[meal_type] += 1
    return counts
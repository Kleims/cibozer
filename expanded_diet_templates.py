# expanded_diet_templates.py - Additional meal templates for diet variety
"""
Extended meal templates to provide 15-25+ options per diet type
Focus on authentic, varied, and nutritionally balanced meals
"""

ADDITIONAL_MEAL_TEMPLATES = {
    
    # ========== MORE BREAKFAST OPTIONS ==========
    
    "overnight_oats": {
        "name": "Overnight Oats with Berries",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "no_cook",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["jar", "refrigerator"],
        "tags": ["vegetarian", "meal_prep", "fiber_rich", "no_cook"],
        "base_ingredients": [
            {"item": "oats", "amount": 0.5, "unit": "cup"},
            {"item": "milk", "amount": 0.5, "unit": "cup"},
            {"item": "chia_seeds", "amount": 1, "unit": "tbsp"},
            {"item": "maple_syrup", "amount": 1, "unit": "tbsp"},
            {"item": "blueberries", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Combine oats, milk, chia seeds, and maple syrup in jar",
            "Stir well to combine",
            "Refrigerate overnight or at least 4 hours",
            "In morning, stir and add fresh blueberries",
            "Enjoy cold or warm briefly in microwave"
        ],
        "nutrition_focus": "fiber_sustained_energy",
        "cultural_notes": "Modern meal prep trend, perfect for busy mornings"
    },
    
    "breakfast_burrito": {
        "name": "Healthy Breakfast Burrito",
        "meal_type": "breakfast",
        "cuisine": "mexican_american",
        "cooking_method": "assembled",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["pan", "spatula"],
        "tags": ["vegetarian", "portable", "protein_rich"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 1, "unit": "tortilla"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "black_beans", "amount": 0.25, "unit": "cup"},
            {"item": "bell_pepper", "amount": 0.25, "unit": "cup"},
            {"item": "cheddar_cheese", "amount": 2, "unit": "tbsp"},
            {"item": "salsa", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Scramble eggs in pan until just set",
            "Warm tortilla in dry pan or microwave",
            "Heat black beans and diced bell pepper",
            "Layer eggs, beans, peppers, and cheese on tortilla",
            "Add salsa and fold into burrito",
            "Wrap in foil for portable breakfast"
        ],
        "nutrition_focus": "protein_fiber_combo",
        "cultural_notes": "Mexican-American fusion breakfast, perfect grab-and-go meal"
    },
    
    "chia_pudding": {
        "name": "Tropical Chia Seed Pudding",
        "meal_type": "breakfast",
        "cuisine": "health_focused",
        "cooking_method": "no_cook",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["bowl", "refrigerator"],
        "tags": ["vegan", "omega3_rich", "tropical", "no_cook"],
        "base_ingredients": [
            {"item": "chia_seeds", "amount": 3, "unit": "tbsp"},
            {"item": "coconut_milk", "amount": 1, "unit": "cup"},
            {"item": "banana", "amount": 0.5, "unit": "medium"},
            {"item": "coconut_flakes", "amount": 1, "unit": "tbsp"},
            {"item": "maple_syrup", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Whisk chia seeds with coconut milk and maple syrup",
            "Let sit 5 minutes, whisk again to prevent clumping",
            "Refrigerate at least 2 hours or overnight",
            "Slice banana just before serving",
            "Top with banana slices and coconut flakes"
        ],
        "nutrition_focus": "omega3_fiber",
        "cultural_notes": "Health food trend with tropical flavors"
    },
    
    # ========== MORE LUNCH OPTIONS ==========
    
    "asian_lettuce_wraps": {
        "name": "Asian Chicken Lettuce Wraps",
        "meal_type": "lunch",
        "cuisine": "asian_fusion",
        "cooking_method": "sautéed",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["wok", "lettuce_cups"],
        "tags": ["low_carb", "fresh", "interactive", "protein_rich"],
        "base_ingredients": [
            {"item": "ground_turkey", "amount": 4, "unit": "oz"},
            {"item": "lettuce", "amount": 6, "unit": "leaves"},
            {"item": "mushrooms", "amount": 0.5, "unit": "cup"},
            {"item": "water_chestnuts", "amount": 0.25, "unit": "cup"},
            {"item": "soy_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "sesame_oil", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Wash and separate lettuce leaves, pat dry",
            "Dice mushrooms and water chestnuts finely",
            "Cook ground turkey in hot pan until browned",
            "Add mushrooms and water chestnuts, cook 3 minutes",
            "Season with soy sauce and sesame oil",
            "Spoon mixture into lettuce cups",
            "Garnish with green onions and sesame seeds"
        ],
        "nutrition_focus": "lean_protein_low_carb",
        "cultural_notes": "Asian-inspired healthy lunch, interactive eating experience"
    },
    
    "mediterranean_wrap": {
        "name": "Mediterranean Veggie Wrap",
        "meal_type": "lunch",
        "cuisine": "mediterranean",
        "cooking_method": "assembled",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["cutting_board"],
        "tags": ["vegetarian", "mediterranean", "portable", "fresh"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 1, "unit": "large_tortilla"},
            {"item": "hummus", "amount": 3, "unit": "tbsp"},
            {"item": "cucumber", "amount": 0.5, "unit": "medium"},
            {"item": "tomato", "amount": 0.5, "unit": "medium"},
            {"item": "feta_cheese", "amount": 2, "unit": "tbsp"},
            {"item": "spinach", "amount": 1, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Spread hummus evenly on tortilla",
            "Layer spinach leaves on hummus",
            "Dice cucumber and tomato, add to wrap",
            "Crumble feta cheese on top",
            "Roll tightly, starting from one end",
            "Cut in half diagonally",
            "Wrap in parchment paper if taking to-go"
        ],
        "nutrition_focus": "plant_protein_vegetables",
        "cultural_notes": "Mediterranean flavors in convenient wrap format"
    },
    
    "lentil_soup": {
        "name": "Hearty Red Lentil Soup",
        "meal_type": "lunch",
        "cuisine": "middle_eastern",
        "cooking_method": "simmered",
        "prep_time": 30,
        "difficulty": "easy",
        "equipment": ["large_pot", "immersion_blender"],
        "tags": ["vegan", "warming", "protein_rich", "comfort"],
        "base_ingredients": [
            {"item": "lentils", "amount": 0.75, "unit": "cup_dry"},
            {"item": "onion", "amount": 0.5, "unit": "medium"},
            {"item": "carrot", "amount": 1, "unit": "medium"},
            {"item": "tomato", "amount": 1, "unit": "medium"},
            {"item": "olive_oil", "amount": 1, "unit": "tbsp"},
            {"item": "vegetable_broth", "amount": 2, "unit": "cups"}
        ],
        "cooking_instructions": [
            "Rinse lentils and pick over for stones",
            "Dice onion, carrot, and tomato",
            "Heat olive oil in large pot, sauté onion until soft",
            "Add carrot, cook 3 minutes",
            "Add lentils, tomato, and broth",
            "Bring to boil, reduce heat and simmer 20-25 minutes",
            "Season with cumin, turmeric, salt, and pepper",
            "Partially blend for creamy texture if desired"
        ],
        "nutrition_focus": "plant_protein_iron",
        "cultural_notes": "Middle Eastern comfort food, naturally warming and filling"
    },
    
    "poke_bowl": {
        "name": "Hawaiian-Style Tuna Poke Bowl",
        "meal_type": "lunch",
        "cuisine": "hawaiian",
        "cooking_method": "assembled",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["sharp_knife", "bowls"],
        "tags": ["pescatarian", "fresh", "omega3", "colorful"],
        "base_ingredients": [
            {"item": "tuna", "amount": 4, "unit": "oz_sashimi_grade"},
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "cucumber", "amount": 0.5, "unit": "medium"},
            {"item": "avocado", "amount": 0.5, "unit": "medium"},
            {"item": "edamame", "amount": 0.25, "unit": "cup"},
            {"item": "soy_sauce", "amount": 1, "unit": "tbsp"},
            {"item": "sesame_oil", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Cube tuna into bite-sized pieces",
            "Marinate tuna in soy sauce and sesame oil 10 minutes",
            "Cook brown rice and let cool slightly",
            "Dice cucumber and slice avocado",
            "Arrange rice in bowl as base",
            "Top with marinated tuna, cucumber, avocado, and edamame",
            "Garnish with sesame seeds and nori if desired"
        ],
        "nutrition_focus": "omega3_complete_meal",
        "cultural_notes": "Hawaiian poke tradition, emphasis on fresh, quality fish"
    },
    
    # ========== MORE DINNER OPTIONS ==========
    
    "stuffed_bell_peppers": {
        "name": "Turkey and Quinoa Stuffed Peppers",
        "meal_type": "dinner",
        "cuisine": "american",
        "cooking_method": "baked",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["baking_dish", "oven"],
        "tags": ["high_protein", "comfort_food", "complete_meal", "colorful"],
        "base_ingredients": [
            {"item": "bell_pepper", "amount": 2, "unit": "large"},
            {"item": "ground_turkey", "amount": 4, "unit": "oz"},
            {"item": "quinoa", "amount": 0.5, "unit": "cup_cooked"},
            {"item": "tomato_sauce", "amount": 0.5, "unit": "cup"},
            {"item": "onion", "amount": 0.25, "unit": "cup"},
            {"item": "mozzarella_cheese", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Preheat oven to 375°F (190°C)",
            "Cut tops off peppers, remove seeds and membranes",
            "Cook ground turkey with diced onion until browned",
            "Mix turkey, cooked quinoa, and half the tomato sauce",
            "Stuff peppers with turkey-quinoa mixture",
            "Place in baking dish, add water around peppers",
            "Cover and bake 30-35 minutes until peppers are tender",
            "Top with cheese, bake uncovered 5 more minutes"
        ],
        "nutrition_focus": "complete_protein_vegetables",
        "cultural_notes": "American comfort food made healthier with lean protein and quinoa"
    },
    
    "indian_dal": {
        "name": "Spiced Yellow Dal with Vegetables",
        "meal_type": "dinner",
        "cuisine": "indian",
        "cooking_method": "simmered",
        "prep_time": 40,
        "difficulty": "medium",
        "equipment": ["large_pot", "spice_grinder"],
        "tags": ["vegan", "warming", "anti_inflammatory", "protein_rich"],
        "base_ingredients": [
            {"item": "lentils", "amount": 1, "unit": "cup_dry"},
            {"item": "spinach", "amount": 2, "unit": "cups"},
            {"item": "tomato", "amount": 1, "unit": "medium"},
            {"item": "onion", "amount": 0.5, "unit": "medium"},
            {"item": "coconut_milk", "amount": 0.5, "unit": "cup"},
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"}
        ],
        "cooking_instructions": [
            "Rinse dal (yellow lentils) until water runs clear",
            "Cook dal in 3 cups water with turmeric until soft (20 minutes)",
            "In separate pan, sauté onion until golden",
            "Add diced tomato, cook until soft",
            "Add cooked dal, coconut milk, and spices",
            "Simmer 10 minutes, add spinach last 2 minutes",
            "Season with cumin, coriander, and garam masala",
            "Serve over brown rice"
        ],
        "nutrition_focus": "plant_protein_anti_inflammatory",
        "cultural_notes": "Traditional Indian comfort food, naturally anti-inflammatory"
    },
    
    "mexican_black_bean_enchiladas": {
        "name": "Black Bean and Sweet Potato Enchiladas",
        "meal_type": "dinner",
        "cuisine": "mexican",
        "cooking_method": "baked",
        "prep_time": 50,
        "difficulty": "medium",
        "equipment": ["baking_dish", "oven"],
        "tags": ["vegetarian", "mexican", "comfort_food", "fiber_rich"],
        "base_ingredients": [
            {"item": "corn_tortillas", "amount": 6, "unit": "small"},
            {"item": "black_beans", "amount": 1, "unit": "cup"},
            {"item": "sweet_potato", "amount": 1, "unit": "medium"},
            {"item": "enchilada_sauce", "amount": 1, "unit": "cup"},
            {"item": "cheddar_cheese", "amount": 0.5, "unit": "cup"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"}
        ],
        "cooking_instructions": [
            "Preheat oven to 375°F (190°C)",
            "Roast diced sweet potato until tender (20 minutes)",
            "Mix roasted sweet potato with black beans and diced pepper",
            "Warm tortillas to make them pliable",
            "Fill each tortilla with bean mixture, roll tightly",
            "Place seam-side down in baking dish",
            "Cover with enchilada sauce and cheese",
            "Bake 20 minutes until heated through and cheese melts"
        ],
        "nutrition_focus": "fiber_plant_protein",
        "cultural_notes": "Mexican comfort food with added nutrition from sweet potatoes"
    },
    
    "japanese_teriyaki_bowl": {
        "name": "Teriyaki Salmon Rice Bowl",
        "meal_type": "dinner",
        "cuisine": "japanese",
        "cooking_method": "pan_seared",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["non_stick_pan", "rice_cooker"],
        "tags": ["pescatarian", "omega3", "umami", "balanced"],
        "base_ingredients": [
            {"item": "salmon", "amount": 4, "unit": "oz"},
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "broccoli", "amount": 1, "unit": "cup"},
            {"item": "soy_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "honey", "amount": 1, "unit": "tbsp"},
            {"item": "sesame_seeds", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Mix soy sauce, honey, and ginger for teriyaki sauce",
            "Season salmon with salt and pepper",
            "Pan-sear salmon skin-side down 4 minutes",
            "Flip and cook 3 more minutes, baste with sauce",
            "Steam broccoli until bright green and tender",
            "Arrange rice in bowl, top with salmon and broccoli",
            "Drizzle with remaining teriyaki sauce",
            "Garnish with sesame seeds"
        ],
        "nutrition_focus": "omega3_balanced_meal",
        "cultural_notes": "Japanese-inspired bowl emphasizing balance and umami"
    },
    
    # ========== MORE SNACK OPTIONS ==========
    
    "apple_cinnamon_chips": {
        "name": "Baked Apple Cinnamon Chips",
        "meal_type": "snack",
        "cuisine": "american",
        "cooking_method": "baked",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["oven", "baking_sheet"],
        "tags": ["vegan", "naturally_sweet", "crunchy", "portable"],
        "base_ingredients": [
            {"item": "apple", "amount": 2, "unit": "medium"},
            {"item": "cinnamon", "amount": 1, "unit": "tsp"},
            {"item": "lemon", "amount": 1, "unit": "tbsp_juice"}
        ],
        "cooking_instructions": [
            "Preheat oven to 200°F (95°C)",
            "Core apples and slice very thinly (1/8 inch)",
            "Toss apple slices with lemon juice",
            "Arrange in single layer on baking sheet",
            "Sprinkle with cinnamon",
            "Bake 2-3 hours, flipping halfway through",
            "Cool completely before storing in airtight container"
        ],
        "nutrition_focus": "natural_sweetness_fiber",
        "cultural_notes": "Healthy alternative to processed chips"
    },
    
    "trail_mix_homemade": {
        "name": "Antioxidant Trail Mix",
        "meal_type": "snack",
        "cuisine": "american",
        "cooking_method": "no_cook",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["mixing_bowl"],
        "tags": ["vegan", "portable", "energy_boosting", "antioxidant"],
        "base_ingredients": [
            {"item": "almonds", "amount": 0.25, "unit": "cup"},
            {"item": "walnuts", "amount": 0.25, "unit": "cup"},
            {"item": "dried_cranberries", "amount": 2, "unit": "tbsp"},
            {"item": "pumpkin_seeds", "amount": 2, "unit": "tbsp"},
            {"item": "dark_chocolate_chips", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Combine all ingredients in bowl",
            "Mix well to distribute evenly",
            "Store in airtight container",
            "Portion into 1/4 cup servings for snacks"
        ],
        "nutrition_focus": "healthy_fats_antioxidants",
        "cultural_notes": "Classic American trail mix with antioxidant boost"
    }
}

# Expanded Diet Template Mapping with New Options
EXPANDED_DIET_MAPPING = {
    "standard": {
        "breakfast": [
            # Cuisine-specific options
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait", 
            "power_smoothie_bowl", "overnight_oats", "breakfast_burrito", "chia_pudding",
            # Simple everyday options
            "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"
        ],
        "lunch": [
            # Cuisine-specific options
            "greek_quinoa_bowl", "italian_caprese_sandwich", "korean_bibimbap_bowl",
            "asian_lettuce_wraps", "mediterranean_wrap", "lentil_soup", "poke_bowl",
            # Simple everyday options
            "grilled_chicken_salad", "ham_and_cheese_sandwich", "chicken_soup_simple"
        ],
        "dinner": [
            # Cuisine-specific options
            "mediterranean_baked_salmon", "italian_pasta_primavera", "healthy_turkey_meatballs",
            "stuffed_bell_peppers", "japanese_teriyaki_bowl",
            # Simple everyday options
            "grilled_chicken_and_vegetables", "baked_fish_with_rice", "spaghetti_with_meat_sauce", "beef_and_potato_skillet"
        ],
        "snack": [
            # Cuisine-specific options
            "energy_balls", "mediterranean_hummus_plate", "apple_cinnamon_chips", "trail_mix_homemade",
            # Simple everyday options
            "apple_with_peanut_butter", "cheese_and_crackers"
        ]
    },
    
    "vegetarian": {
        "breakfast": [
            # Cuisine-specific options
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait", 
            "mediterranean_shakshuka", "overnight_oats", "breakfast_burrito", "chia_pudding",
            # Simple everyday options
            "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"
        ],
        "lunch": [
            # Cuisine-specific options
            "greek_quinoa_bowl", "italian_caprese_sandwich", "korean_bibimbap_bowl",
            "mediterranean_wrap", "lentil_soup",
            # Simple everyday options (vegetarian versions)
            "ham_and_cheese_sandwich"  # Can use veggie deli meat
        ],
        "dinner": [
            # Cuisine-specific options
            "italian_pasta_primavera", "thai_style_stir_fry", "stuffed_bell_peppers",
            "mexican_black_bean_enchiladas", "indian_dal",
            # Simple everyday options (vegetarian versions)
            "spaghetti_with_meat_sauce"  # Can use plant-based meat
        ],
        "snack": [
            # Cuisine-specific options
            "energy_balls", "mediterranean_hummus_plate", "apple_cinnamon_chips", "trail_mix_homemade",
            # Simple everyday options
            "apple_with_peanut_butter", "cheese_and_crackers"
        ]
    },
    
    "vegan": {
        "breakfast": [
            # Cuisine-specific options
            "tofu_scramble_supreme", "power_smoothie_bowl", "avocado_toast_deluxe", 
            "overnight_oats", "chia_pudding",
            # Simple everyday options (with plant milk)
            "basic_oatmeal", "toast_with_peanut_butter"
        ],
        "lunch": [
            # Cuisine-specific options
            "black_bean_quinoa_burrito_bowl", "lentil_soup", "mediterranean_wrap"
        ],
        "dinner": [
            # Cuisine-specific options
            "thai_style_stir_fry", "indian_dal", "mexican_black_bean_enchiladas"
        ],
        "snack": [
            # Cuisine-specific options
            "energy_balls", "mediterranean_hummus_plate", "apple_cinnamon_chips", "trail_mix_homemade",
            # Simple everyday options
            "apple_with_peanut_butter"
        ]
    },
    
    "mediterranean": {
        "breakfast": [
            "mediterranean_shakshuka", "greek_yogurt_parfait", "avocado_toast_deluxe"
        ],
        "lunch": [
            "greek_quinoa_bowl", "italian_caprese_sandwich", "mediterranean_wrap", "lentil_soup"
        ],
        "dinner": [
            "mediterranean_baked_salmon", "italian_pasta_primavera"
        ],
        "snack": [
            "mediterranean_hummus_plate", "trail_mix_homemade"
        ]
    },
    
    "pescatarian": {
        "breakfast": [
            # Cuisine-specific options
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait",
            "overnight_oats", "breakfast_burrito",
            # Simple everyday options
            "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter"
        ],
        "lunch": [
            # Cuisine-specific options
            "greek_quinoa_bowl", "italian_caprese_sandwich", "poke_bowl",
            "mediterranean_wrap", "lentil_soup",
            # Simple everyday options (pescatarian friendly)
            "grilled_chicken_salad"  # Can substitute with fish
        ],
        "dinner": [
            # Cuisine-specific options
            "mediterranean_baked_salmon", "japanese_teriyaki_bowl", "italian_pasta_primavera",
            # Simple everyday options
            "baked_fish_with_rice"
        ],
        "snack": [
            # Cuisine-specific options
            "energy_balls", "mediterranean_hummus_plate", "apple_cinnamon_chips",
            # Simple everyday options
            "apple_with_peanut_butter", "cheese_and_crackers"
        ]
    }
}

def get_expanded_meal_options(diet_type, meal_type):
    """Get expanded list of meal options for diet and meal type."""
    return EXPANDED_DIET_MAPPING.get(diet_type, {}).get(meal_type, [])

def count_meal_options_per_diet():
    """Count total meal options available per diet type."""
    counts = {}
    for diet, meals in EXPANDED_DIET_MAPPING.items():
        total = sum(len(meal_list) for meal_list in meals.values())
        counts[diet] = {
            'total': total,
            'breakdown': {meal_type: len(meal_list) for meal_type, meal_list in meals.items()}
        }
    return counts
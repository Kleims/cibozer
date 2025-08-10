# enhanced_meal_templates.py - Comprehensive meal templates with proper recipe structure
"""
Enhanced meal templates with:
- Proper cooking instructions
- Cultural authenticity
- Diet-specific variety
- Nutritionally balanced combinations
"""

ENHANCED_MEAL_TEMPLATES = {
    # ========== BREAKFAST MEALS - CULTURALLY APPROPRIATE ==========
    
    # AMERICAN BREAKFAST
    "classic_scrambled_eggs": {
        "name": "Classic Scrambled Eggs with Toast",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "pan_fried",
        "prep_time": 8,
        "difficulty": "easy",
        "equipment": ["non_stick_pan", "whisk"],
        "tags": ["vegetarian", "high_protein", "quick"],
        "base_ingredients": [
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"},
            {"item": "butter", "amount": 1, "unit": "tbsp"},
            {"item": "milk", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Toast bread slices until golden brown",
            "Crack eggs into bowl, add milk, whisk until combined",
            "Heat butter in non-stick pan over medium-low heat",
            "Pour in egg mixture, let sit 20 seconds",
            "Gently stir with spatula, creating soft curds",
            "Continue stirring gently until just set (2-3 minutes)",
            "Serve immediately with buttered toast"
        ],
        "nutrition_focus": "high_protein",
        "cultural_notes": "Classic American breakfast, perfect protein start to the day"
    },
    
    "avocado_toast_deluxe": {
        "name": "Avocado Toast with Tomato and Egg",
        "meal_type": "breakfast",
        "cuisine": "modern_american",
        "cooking_method": "assembled",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["toaster", "fork"],
        "tags": ["vegetarian", "healthy", "instagram_worthy"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"},
            {"item": "avocado", "amount": 1, "unit": "medium"},
            {"item": "tomato", "amount": 0.5, "unit": "medium"},
            {"item": "eggs", "amount": 1, "unit": "whole"},
            {"item": "olive_oil", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Toast bread until golden and crispy",
            "Soft-boil egg for 6-7 minutes, then peel and halve",
            "Mash avocado with fork, season with salt and pepper",
            "Slice tomato into 1/4 inch rounds",
            "Spread mashed avocado on toast",
            "Top with tomato slices and egg halves",
            "Drizzle with olive oil, sprinkle with pepper"
        ],
        "nutrition_focus": "healthy_fats",
        "cultural_notes": "Modern breakfast trend, Instagram-popular healthy option"
    },
    
    "greek_yogurt_parfait": {
        "name": "Greek Yogurt Berry Parfait",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "assembled",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["glass_jar", "spoon"],
        "tags": ["vegetarian", "high_protein", "probiotic", "quick"],
        "base_ingredients": [
            {"item": "greek_yogurt", "amount": 1, "unit": "cup"},
            {"item": "blueberries", "amount": 0.5, "unit": "cup"},
            {"item": "strawberries", "amount": 0.5, "unit": "cup"},
            {"item": "almonds", "amount": 2, "unit": "tbsp"},
            {"item": "honey", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Wash and hull strawberries, cut into quarters",
            "Rinse blueberries and pat dry",
            "Roughly chop almonds",
            "In glass jar, layer 1/3 yogurt at bottom",
            "Add layer of mixed berries",
            "Repeat layers, ending with yogurt on top",
            "Sprinkle with chopped almonds and drizzle honey"
        ],
        "nutrition_focus": "protein_and_probiotics",
        "cultural_notes": "Healthy American breakfast, great for meal prep"
    },
    
    "power_smoothie_bowl": {
        "name": "Antioxidant Power Smoothie Bowl",
        "meal_type": "breakfast",
        "cuisine": "health_focused",
        "cooking_method": "blended",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["blender", "bowl"],
        "tags": ["vegan", "antioxidant_rich", "colorful"],
        "base_ingredients": [
            {"item": "blueberries", "amount": 0.75, "unit": "cup"},
            {"item": "banana", "amount": 0.5, "unit": "medium"},
            {"item": "almond_milk", "amount": 0.5, "unit": "cup"},
            {"item": "chia_seeds", "amount": 1, "unit": "tbsp"},
            {"item": "almond_butter", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Freeze banana chunks overnight for thick consistency",
            "Add frozen banana, 1/2 cup blueberries, and almond milk to blender",
            "Blend until thick and creamy (like soft-serve)",
            "Pour into bowl",
            "Top with remaining fresh blueberries",
            "Sprinkle chia seeds and add dollop of almond butter",
            "Eat immediately while cold"
        ],
        "nutrition_focus": "antioxidants",
        "cultural_notes": "Health-focused breakfast bowl trend, visually appealing"
    },
    
    # INTERNATIONAL BREAKFAST
    "mediterranean_shakshuka": {
        "name": "Mediterranean Shakshuka",
        "meal_type": "breakfast",
        "cuisine": "mediterranean",
        "cooking_method": "simmered",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["cast_iron_skillet", "wooden_spoon"],
        "tags": ["vegetarian", "mediterranean", "one_pan"],
        "base_ingredients": [
            {"item": "tomato", "amount": 2, "unit": "medium"},
            {"item": "bell_pepper", "amount": 1, "unit": "medium"},
            {"item": "onion", "amount": 0.5, "unit": "medium"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "olive_oil", "amount": 2, "unit": "tbsp"},
            {"item": "feta_cheese", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Dice onion and bell pepper, roughly chop tomatoes",
            "Heat olive oil in cast iron skillet over medium heat",
            "Sauté onion until translucent (3-4 minutes)",
            "Add bell pepper, cook 2 minutes",
            "Add tomatoes, season with salt, pepper, paprika",
            "Simmer 8-10 minutes until sauce thickens",
            "Make wells in sauce, crack eggs into wells",
            "Cover and cook 5-8 minutes until egg whites set",
            "Crumble feta on top, serve in the pan"
        ],
        "nutrition_focus": "protein_and_vegetables",
        "cultural_notes": "Traditional Middle Eastern/Mediterranean breakfast, meant for sharing"
    },
    
    # VEGAN BREAKFAST
    "tofu_scramble_supreme": {
        "name": "Loaded Tofu Scramble",
        "meal_type": "breakfast",
        "cuisine": "modern_vegan",
        "cooking_method": "sautéed",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["large_pan", "spatula"],
        "tags": ["vegan", "high_protein", "colorful"],
        "base_ingredients": [
            {"item": "tofu", "amount": 150, "unit": "g"},
            {"item": "spinach", "amount": 2, "unit": "cups"},
            {"item": "mushrooms", "amount": 0.5, "unit": "cup"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"},
            {"item": "nutritional_yeast", "amount": 2, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Drain tofu and crumble into bite-sized pieces",
            "Slice mushrooms and dice bell pepper",
            "Heat oil in large pan over medium heat",
            "Add mushrooms, cook until browned (3-4 minutes)",
            "Add bell pepper, cook 2 minutes",
            "Add crumbled tofu, cook 5 minutes, stirring occasionally",
            "Add spinach and nutritional yeast, stir until spinach wilts",
            "Season with turmeric, salt, and pepper",
            "Serve hot with whole grain toast"
        ],
        "nutrition_focus": "plant_protein",
        "cultural_notes": "Vegan alternative to scrambled eggs, protein-rich and satisfying"
    },
    
    # ========== LUNCH MEALS - DIVERSE & SATISFYING ==========
    
    # MEDITERRANEAN LUNCH
    "greek_quinoa_bowl": {
        "name": "Greek Quinoa Power Bowl",
        "meal_type": "lunch",
        "cuisine": "mediterranean",
        "cooking_method": "assembled",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["pot", "strainer", "bowls"],
        "tags": ["vegetarian", "mediterranean", "complete_protein"],
        "base_ingredients": [
            {"item": "quinoa", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "chickpeas", "amount": 0.5, "unit": "cup"},
            {"item": "cucumber", "amount": 0.5, "unit": "medium"},
            {"item": "tomato", "amount": 1, "unit": "medium"},
            {"item": "feta_cheese", "amount": 2, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 2, "unit": "tbsp"},
            {"item": "kale", "amount": 1, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Cook quinoa according to package directions, let cool",
            "Massage kale with 1 tsp olive oil until softened",
            "Dice cucumber and tomato into bite-sized pieces",
            "Rinse and drain chickpeas",
            "In bowl, arrange massaged kale as base",
            "Top with quinoa, chickpeas, cucumber, and tomato",
            "Crumble feta cheese on top",
            "Drizzle with remaining olive oil and lemon juice",
            "Season with oregano, salt, and pepper"
        ],
        "nutrition_focus": "complete_protein",
        "cultural_notes": "Modern Mediterranean bowl, combines traditional Greek flavors"
    },
    
    "italian_caprese_sandwich": {
        "name": "Fresh Caprese Sandwich",
        "meal_type": "lunch",
        "cuisine": "italian",
        "cooking_method": "assembled",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["knife", "cutting_board"],
        "tags": ["vegetarian", "italian", "fresh"],
        "base_ingredients": [
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"},
            {"item": "mozzarella_cheese", "amount": 3, "unit": "oz"},
            {"item": "tomato", "amount": 1, "unit": "large"},
            {"item": "spinach", "amount": 1, "unit": "cup"},
            {"item": "balsamic_vinegar", "amount": 1, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Slice mozzarella into 1/4 inch thick rounds",
            "Slice tomato into 1/4 inch thick slices",
            "Wash and dry spinach leaves",
            "Toast bread lightly if desired",
            "Layer bottom slice with spinach leaves",
            "Add mozzarella slices, then tomato",
            "Drizzle with olive oil and balsamic vinegar",
            "Top with more spinach and second bread slice",
            "Cut diagonally and serve immediately"
        ],
        "nutrition_focus": "calcium_and_lycopene",
        "cultural_notes": "Classic Italian combination, celebrates fresh simple ingredients"
    },
    
    # ASIAN LUNCH
    "korean_bibimbap_bowl": {
        "name": "Vegetarian Bibimbap Bowl",
        "meal_type": "lunch",
        "cuisine": "korean",
        "cooking_method": "sautéed",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["multiple_pans", "rice_cooker"],
        "tags": ["vegetarian", "korean", "colorful", "umami"],
        "base_ingredients": [
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "spinach", "amount": 1, "unit": "cup"},
            {"item": "carrot", "amount": 1, "unit": "medium"},
            {"item": "mushrooms", "amount": 0.5, "unit": "cup"},
            {"item": "eggs", "amount": 1, "unit": "whole"},
            {"item": "sesame_oil", "amount": 1, "unit": "tbsp"},
            {"item": "soy_sauce", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Cook brown rice and keep warm",
            "Blanch spinach, squeeze out water, season with sesame oil",
            "Julienne carrot, sauté until tender-crisp",
            "Slice and sauté mushrooms until golden",
            "Fry egg sunny-side up",
            "Arrange rice in bowl as base",
            "Arrange vegetables in sections around bowl",
            "Top with fried egg in center",
            "Drizzle with soy sauce and sesame oil",
            "Mix everything together before eating"
        ],
        "nutrition_focus": "balanced_macros",
        "cultural_notes": "Traditional Korean mixed rice bowl, represents harmony of colors and flavors"
    },
    
    # MEXICAN LUNCH
    "black_bean_quinoa_burrito_bowl": {
        "name": "Mexican Black Bean Quinoa Bowl",
        "meal_type": "lunch",
        "cuisine": "mexican",
        "cooking_method": "assembled",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["bowls", "can_opener"],
        "tags": ["vegan", "mexican", "fiber_rich", "filling"],
        "base_ingredients": [
            {"item": "quinoa", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "black_beans", "amount": 0.5, "unit": "cup"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"},
            {"item": "tomato", "amount": 0.5, "unit": "medium"},
            {"item": "avocado", "amount": 0.5, "unit": "medium"},
            {"item": "corn", "amount": 0.25, "unit": "cup"},
            {"item": "salsa", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Cook quinoa with cumin and chili powder for flavor",
            "Drain and rinse black beans",
            "Dice bell pepper and tomato",
            "Slice avocado just before serving",
            "In bowl, layer quinoa as base",
            "Add black beans, corn, bell pepper, and tomato",
            "Top with avocado slices",
            "Add dollop of salsa",
            "Squeeze lime juice over everything",
            "Season with cilantro, salt, and pepper"
        ],
        "nutrition_focus": "complete_protein_fiber",
        "cultural_notes": "Healthy Mexican-inspired bowl, combines traditional flavors with modern presentation"
    },
    
    # ========== DINNER MEALS - HEARTY & SATISFYING ==========
    
    # MEDITERRANEAN DINNER
    "mediterranean_baked_salmon": {
        "name": "Mediterranean Baked Salmon with Herbs",
        "meal_type": "dinner",
        "cuisine": "mediterranean",
        "cooking_method": "baked",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["baking_sheet", "foil"],
        "tags": ["pescatarian", "mediterranean", "omega3", "anti_inflammatory"],
        "base_ingredients": [
            {"item": "salmon", "amount": 150, "unit": "g"},
            {"item": "sweet_potato", "amount": 1, "unit": "medium"},
            {"item": "asparagus", "amount": 6, "unit": "spears"},
            {"item": "olive_oil", "amount": 2, "unit": "tbsp"},
            {"item": "lemon", "amount": 0.5, "unit": "whole"},
            {"item": "garlic", "amount": 2, "unit": "cloves"}
        ],
        "cooking_instructions": [
            "Preheat oven to 425°F (220°C)",
            "Cut sweet potato into 1-inch cubes",
            "Trim woody ends from asparagus",
            "Toss sweet potato with 1 tbsp olive oil, roast 15 minutes",
            "Season salmon with salt, pepper, and minced garlic",
            "Place salmon and asparagus on baking sheet",
            "Drizzle with remaining olive oil and lemon juice",
            "Bake 12-15 minutes until salmon flakes easily",
            "Serve with lemon wedges and fresh herbs"
        ],
        "nutrition_focus": "omega3_antioxidants",
        "cultural_notes": "Classic Mediterranean preparation emphasizing olive oil and herbs"
    },
    
    # ITALIAN DINNER
    "italian_pasta_primavera": {
        "name": "Whole Wheat Pasta Primavera",
        "meal_type": "dinner",
        "cuisine": "italian",
        "cooking_method": "sautéed",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["large_pot", "large_pan"],
        "tags": ["vegetarian", "italian", "colorful", "seasonal"],
        "base_ingredients": [
            {"item": "whole_wheat_pasta", "amount": 2, "unit": "oz_dry"},
            {"item": "zucchini", "amount": 1, "unit": "medium"},
            {"item": "bell_pepper", "amount": 1, "unit": "medium"},
            {"item": "cherry_tomatoes", "amount": 1, "unit": "cup"},
            {"item": "parmesan_cheese", "amount": 2, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 2, "unit": "tbsp"},
            {"item": "garlic", "amount": 2, "unit": "cloves"}
        ],
        "cooking_instructions": [
            "Cook pasta according to package directions, reserve 1/2 cup pasta water",
            "Slice zucchini into half-moons, dice bell pepper",
            "Halve cherry tomatoes, mince garlic",
            "Heat olive oil in large pan over medium-high heat",
            "Add garlic, cook 30 seconds until fragrant",
            "Add zucchini and bell pepper, cook 3-4 minutes",
            "Add cherry tomatoes, cook 2 minutes",
            "Add drained pasta and pasta water if needed",
            "Toss with parmesan cheese and fresh basil",
            "Serve immediately with extra parmesan"
        ],
        "nutrition_focus": "fiber_and_vegetables",
        "cultural_notes": "Italian spring vegetable pasta, celebrates seasonal produce"
    },
    
    # ASIAN DINNER
    "thai_style_stir_fry": {
        "name": "Thai-Style Vegetable Tofu Stir Fry",
        "meal_type": "dinner",
        "cuisine": "thai",
        "cooking_method": "stir_fried",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["wok", "high_heat"],
        "tags": ["vegan", "thai", "spicy", "quick_cooking"],
        "base_ingredients": [
            {"item": "tofu", "amount": 150, "unit": "g"},
            {"item": "broccoli", "amount": 1, "unit": "cup"},
            {"item": "bell_pepper", "amount": 1, "unit": "medium"},
            {"item": "brown_rice", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "soy_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "sesame_oil", "amount": 1, "unit": "tbsp"},
            {"item": "garlic", "amount": 2, "unit": "cloves"}
        ],
        "cooking_instructions": [
            "Press tofu to remove water, cut into 1-inch cubes",
            "Cut broccoli into small florets, slice bell pepper",
            "Heat oil in wok over high heat",
            "Add tofu, cook until golden on all sides (4-5 minutes)",
            "Remove tofu, set aside",
            "Add garlic to wok, stir-fry 30 seconds",
            "Add broccoli, stir-fry 2 minutes",
            "Add bell pepper, stir-fry 2 minutes",
            "Return tofu to wok, add soy sauce",
            "Stir-fry 1 minute to combine flavors",
            "Serve over brown rice with lime wedge"
        ],
        "nutrition_focus": "plant_protein_vegetables",
        "cultural_notes": "Thai-inspired stir fry emphasizing fresh vegetables and umami flavors"
    },
    
    # COMFORT FOOD DINNER
    "healthy_turkey_meatballs": {
        "name": "Baked Turkey Meatballs with Marinara",
        "meal_type": "dinner",
        "cuisine": "american_italian",
        "cooking_method": "baked",
        "prep_time": 30,
        "difficulty": "medium",
        "equipment": ["baking_sheet", "mixing_bowl"],
        "tags": ["high_protein", "comfort_food", "family_friendly"],
        "base_ingredients": [
            {"item": "ground_turkey", "amount": 4, "unit": "oz"},
            {"item": "whole_wheat_bread", "amount": 1, "unit": "slice"},
            {"item": "eggs", "amount": 0.5, "unit": "whole"},
            {"item": "tomato_sauce", "amount": 0.5, "unit": "cup"},
            {"item": "whole_wheat_pasta", "amount": 2, "unit": "oz_dry"},
            {"item": "parmesan_cheese", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Preheat oven to 400°F (200°C)",
            "Tear bread into crumbs, soak in milk briefly",
            "Mix ground turkey, breadcrumbs, egg, salt, and pepper",
            "Form into 8-10 meatballs, place on baking sheet",
            "Bake 20 minutes until cooked through",
            "Meanwhile, cook pasta according to package directions",
            "Heat marinara sauce in pan",
            "Add cooked meatballs to sauce, simmer 5 minutes",
            "Serve over pasta with parmesan cheese"
        ],
        "nutrition_focus": "lean_protein",
        "cultural_notes": "Healthier version of classic comfort food, family-friendly and satisfying"
    },
    
    # ========== HEALTHY SNACKS ==========
    
    "energy_balls": {
        "name": "No-Bake Energy Balls",
        "meal_type": "snack",
        "cuisine": "health_focused",
        "cooking_method": "no_cook",
        "prep_time": 10,
        "difficulty": "very_easy",
        "equipment": ["mixing_bowl", "refrigerator"],
        "tags": ["vegan", "no_bake", "portable", "energy_boosting"],
        "base_ingredients": [
            {"item": "dates", "amount": 0.5, "unit": "cup"},
            {"item": "almonds", "amount": 0.25, "unit": "cup"},
            {"item": "oats", "amount": 0.25, "unit": "cup"},
            {"item": "chia_seeds", "amount": 1, "unit": "tbsp"},
            {"item": "cocoa_powder", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Pit dates and soak in warm water 10 minutes if hard",
            "Pulse almonds in food processor until roughly chopped",
            "Add dates, oats, chia seeds, and cocoa powder",
            "Process until mixture holds together when squeezed",
            "Roll into 12 small balls",
            "Refrigerate 30 minutes to firm up",
            "Store in refrigerator up to 1 week"
        ],
        "nutrition_focus": "natural_energy",
        "cultural_notes": "Modern healthy snack, great for pre/post workout"
    },
    
    "mediterranean_hummus_plate": {
        "name": "Mediterranean Hummus & Veggie Plate",
        "meal_type": "snack",
        "cuisine": "mediterranean",
        "cooking_method": "assembled",
        "prep_time": 10,
        "difficulty": "very_easy",
        "equipment": ["cutting_board", "knife"],
        "tags": ["vegan", "mediterranean", "fiber_rich", "colorful"],
        "base_ingredients": [
            {"item": "hummus", "amount": 0.25, "unit": "cup"},
            {"item": "cucumber", "amount": 0.5, "unit": "medium"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"},
            {"item": "carrot", "amount": 1, "unit": "medium"},
            {"item": "whole_wheat_bread", "amount": 1, "unit": "slice"}
        ],
        "cooking_instructions": [
            "Wash all vegetables thoroughly",
            "Cut cucumber into rounds",
            "Slice bell pepper into strips",
            "Cut carrot into sticks",
            "Toast pita or cut into triangles",
            "Arrange vegetables around hummus on plate",
            "Drizzle hummus with olive oil if desired",
            "Sprinkle with paprika or herbs"
        ],
        "nutrition_focus": "fiber_plant_protein",
        "cultural_notes": "Traditional Mediterranean mezze-style snack, perfect for sharing"
    }
}

# Cultural Authenticity Rules
CULTURAL_MEAL_RULES = {
    "breakfast_appropriate": {
        # Foods that are culturally appropriate for breakfast
        "western": ["eggs", "oats", "yogurt", "fruit", "toast", "pancakes", "smoothies"],
        "asian": ["rice", "miso_soup", "noodles", "congee"],
        "mediterranean": ["yogurt", "fruit", "cheese", "bread", "eggs"],
        
        # Foods to AVOID for breakfast in Western cultures
        "western_avoid": ["pasta", "heavy_rice_dishes", "large_salads", "soup_as_main"]
    },
    
    "meal_timing_logic": {
        "breakfast": {"calories_percent": 0.25, "protein_focus": True, "fiber_moderate": True},
        "lunch": {"calories_percent": 0.35, "balance_focus": True, "vegetables_important": True},
        "dinner": {"calories_percent": 0.35, "satisfaction_focus": True, "complete_meal": True},
        "snack": {"calories_percent": 0.05, "portable": True, "energy_focus": True}
    }
}

# Diet-Specific Template Categories
DIET_TEMPLATE_MAPPING = {
    "standard": {
        "breakfast": ["classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait", "power_smoothie_bowl"],
        "lunch": ["greek_quinoa_bowl", "italian_caprese_sandwich", "korean_bibimbap_bowl"],
        "dinner": ["mediterranean_baked_salmon", "italian_pasta_primavera", "healthy_turkey_meatballs"],
        "snack": ["energy_balls", "mediterranean_hummus_plate"]
    },
    
    "vegetarian": {
        "breakfast": ["classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait", "mediterranean_shakshuka"],
        "lunch": ["greek_quinoa_bowl", "italian_caprese_sandwich", "korean_bibimbap_bowl"],
        "dinner": ["italian_pasta_primavera", "thai_style_stir_fry"],
        "snack": ["energy_balls", "mediterranean_hummus_plate"]
    },
    
    "vegan": {
        "breakfast": ["tofu_scramble_supreme", "power_smoothie_bowl", "avocado_toast_deluxe"],
        "lunch": ["black_bean_quinoa_burrito_bowl"],
        "dinner": ["thai_style_stir_fry"],
        "snack": ["energy_balls", "mediterranean_hummus_plate"]
    },
    
    "mediterranean": {
        "breakfast": ["mediterranean_shakshuka", "greek_yogurt_parfait"],
        "lunch": ["greek_quinoa_bowl", "italian_caprese_sandwich"],
        "dinner": ["mediterranean_baked_salmon", "italian_pasta_primavera"],
        "snack": ["mediterranean_hummus_plate"]
    },
    
    "keto": {
        "breakfast": ["classic_scrambled_eggs"],  # Will add more keto-specific meals
        "lunch": [],  # Will add keto lunch options
        "dinner": [],  # Will add keto dinner options
        "snack": []  # Will add keto snacks
    }
}

def get_culturally_appropriate_meals(diet_type, meal_type):
    """Get list of culturally appropriate meals for diet and meal type."""
    if diet_type in DIET_TEMPLATE_MAPPING and meal_type in DIET_TEMPLATE_MAPPING[diet_type]:
        return DIET_TEMPLATE_MAPPING[diet_type][meal_type]
    return []

def is_breakfast_appropriate(ingredient_list, culture="western"):
    """Check if ingredient combination is appropriate for breakfast."""
    avoid_list = CULTURAL_MEAL_RULES["breakfast_appropriate"].get(f"{culture}_avoid", [])
    
    for ingredient in ingredient_list:
        for avoid_item in avoid_list:
            if avoid_item in ingredient.lower():
                return False
    return True

def get_meal_template(template_id):
    """Get full meal template by ID."""
    return ENHANCED_MEAL_TEMPLATES.get(template_id, None)
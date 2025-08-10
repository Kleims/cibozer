# snack_and_dessert_templates.py - Comprehensive snack and light dessert templates
"""
Extensive collection of snacks and light desserts:
- Healthy snacks for different times of day
- Quick energy boosters
- Sweet treats and light desserts
- Savory options
- International snack foods
- Party/entertaining snacks
"""

SNACK_AND_DESSERT_TEMPLATES = {
    
    # ========== HEALTHY PROTEIN SNACKS ==========
    
    "greek_yogurt_parfait_snack": {
        "name": "Greek Yogurt Berry Parfait",
        "meal_type": "snack",
        "cuisine": "health_focused",
        "cooking_method": "assembled",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["glass", "spoon"],
        "tags": ["high_protein", "probiotics", "antioxidants", "quick"],
        "base_ingredients": [
            {"item": "greek_yogurt", "amount": 0.75, "unit": "cup"},
            {"item": "mixed_berries", "amount": 0.5, "unit": "cup"},
            {"item": "granola", "amount": 2, "unit": "tbsp"},
            {"item": "honey", "amount": 1, "unit": "tsp"},
            {"item": "chia_seeds", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Layer half the yogurt in glass or bowl",
            "Add half the berries and granola",
            "Add remaining yogurt",
            "Top with remaining berries and granola",
            "Drizzle with honey",
            "Sprinkle chia seeds on top",
            "Serve immediately or chill until ready"
        ],
        "nutrition_focus": "protein_probiotics",
        "cultural_notes": "Modern healthy snack, perfect post-workout"
    },
    
    "protein_smoothie": {
        "name": "Chocolate Peanut Butter Protein Smoothie",
        "meal_type": "snack",
        "cuisine": "fitness_focused",
        "cooking_method": "blended",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["blender"],
        "tags": ["high_protein", "post_workout", "chocolate", "satisfying"],
        "base_ingredients": [
            {"item": "protein_powder", "amount": 1, "unit": "scoop"},
            {"item": "banana", "amount": 1, "unit": "medium"},
            {"item": "peanut_butter", "amount": 2, "unit": "tbsp"},
            {"item": "cocoa_powder", "amount": 1, "unit": "tbsp"},
            {"item": "almond_milk", "amount": 1, "unit": "cup"},
            {"item": "ice", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Add all ingredients to blender",
            "Blend until completely smooth",
            "Add more liquid if too thick",
            "Taste and adjust sweetness if needed",
            "Pour into tall glass",
            "Serve immediately while cold"
        ],
        "nutrition_focus": "very_high_protein",
        "cultural_notes": "Popular fitness community snack, meal replacement option"
    },
    
    "hard_boiled_egg_snack": {
        "name": "Deviled Eggs with Avocado",
        "meal_type": "snack", 
        "cuisine": "american",
        "cooking_method": "boiled_assembled",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["pot", "bowl"],
        "tags": ["protein_rich", "keto_friendly", "party_snack", "portable"],
        "base_ingredients": [
            {"item": "eggs", "amount": 6, "unit": "whole"},
            {"item": "avocado", "amount": 0.5, "unit": "medium"},
            {"item": "lime_juice", "amount": 1, "unit": "tbsp"},
            {"item": "mayonnaise", "amount": 2, "unit": "tbsp"},
            {"item": "dijon_mustard", "amount": 1, "unit": "tsp"},
            {"item": "paprika", "amount": 0.5, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Hard boil eggs for 10 minutes",
            "Cool in ice water, peel carefully",
            "Cut eggs in half lengthwise",
            "Remove yolks to bowl",
            "Mash yolks with avocado, lime juice, mayo, mustard",
            "Season with salt and pepper",
            "Pipe or spoon mixture back into egg whites",
            "Sprinkle with paprika",
            "Chill until serving"
        ],
        "nutrition_focus": "high_protein_healthy_fats",
        "cultural_notes": "Modern twist on classic deviled eggs"
    },
    
    # ========== SAVORY SNACKS ==========
    
    "homemade_popcorn": {
        "name": "Herb and Parmesan Popcorn",
        "meal_type": "snack",
        "cuisine": "american",
        "cooking_method": "stovetop",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["large_pot", "lid"],
        "tags": ["whole_grain", "fiber", "customizable", "movie_night"],
        "base_ingredients": [
            {"item": "popcorn_kernels", "amount": 0.5, "unit": "cup"},
            {"item": "olive_oil", "amount": 3, "unit": "tbsp"},
            {"item": "parmesan_cheese", "amount": 0.25, "unit": "cup"},
            {"item": "dried_herbs", "amount": 1, "unit": "tsp"},
            {"item": "garlic_powder", "amount": 0.5, "unit": "tsp"},
            {"item": "salt", "amount": 0.5, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Heat oil in large pot over medium-high heat",
            "Add 3 kernels, cover pot",
            "When they pop, add remaining kernels",
            "Cover and shake pot frequently",
            "Remove from heat when popping slows",
            "Let sit 1 minute before removing lid",
            "Drizzle with a bit more olive oil if needed",
            "Sprinkle with parmesan, herbs, garlic powder",
            "Toss well to distribute seasonings",
            "Serve immediately while warm"
        ],
        "nutrition_focus": "whole_grain_fiber",
        "cultural_notes": "Healthier alternative to microwave popcorn"
    },
    
    "stuffed_mushrooms": {
        "name": "Sausage and Herb Stuffed Mushrooms",
        "meal_type": "snack",
        "cuisine": "italian_american",
        "cooking_method": "baked",
        "prep_time": 30,
        "difficulty": "medium",
        "equipment": ["baking_sheet", "skillet"],
        "tags": ["party_food", "savory", "appetizer", "bite_sized"],
        "base_ingredients": [
            {"item": "large_mushrooms", "amount": 12, "unit": "whole"},
            {"item": "italian_sausage", "amount": 0.5, "unit": "lb"},
            {"item": "breadcrumbs", "amount": 0.5, "unit": "cup"},
            {"item": "parmesan_cheese", "amount": 0.25, "unit": "cup"},
            {"item": "garlic", "amount": 2, "unit": "cloves"},
            {"item": "parsley", "amount": 0.25, "unit": "cup"},
            {"item": "olive_oil", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Remove mushroom stems, clean caps",
            "Chop stems finely",
            "Cook sausage until browned, breaking up",
            "Add chopped stems and garlic, cook until soft",
            "Remove from heat, mix in breadcrumbs and parsley",
            "Add parmesan cheese and olive oil",
            "Season with salt and pepper",
            "Stuff mushroom caps with mixture",
            "Bake at 375°F for 20 minutes until golden",
            "Serve hot as appetizer or snack"
        ],
        "nutrition_focus": "protein_vegetables",
        "cultural_notes": "Italian-American party favorite, elegant finger food"
    },
    
    "loaded_sweet_potato_skins": {
        "name": "Loaded Sweet Potato Skins",
        "meal_type": "snack",
        "cuisine": "american",
        "cooking_method": "baked",
        "prep_time": 60,
        "difficulty": "medium",
        "equipment": ["baking_sheet", "oven"],
        "tags": ["comfort_food", "sweet_savory", "filling", "customizable"],
        "base_ingredients": [
            {"item": "sweet_potatoes", "amount": 4, "unit": "medium"},
            {"item": "black_beans", "amount": 1, "unit": "cup"},
            {"item": "cheddar_cheese", "amount": 0.5, "unit": "cup"},
            {"item": "green_onions", "amount": 2, "unit": "whole"},
            {"item": "greek_yogurt", "amount": 0.5, "unit": "cup"},
            {"item": "cilantro", "amount": 0.25, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Bake sweet potatoes at 400°F for 45 minutes",
            "Cool slightly, cut in half lengthwise",
            "Scoop out flesh, leaving 1/4 inch border",
            "Brush skins with olive oil, season with salt",
            "Bake skins 10 minutes until crispy",
            "Fill with black beans and cheese",
            "Bake 5 more minutes until cheese melts",
            "Top with Greek yogurt, green onions, cilantro",
            "Serve immediately while hot"
        ],
        "nutrition_focus": "complex_carbs_protein",
        "cultural_notes": "Healthier twist on loaded potato skins"
    },
    
    # ========== SWEET TREATS & LIGHT DESSERTS ==========
    
    "chocolate_avocado_mousse": {
        "name": "Healthy Chocolate Avocado Mousse",
        "meal_type": "dessert",
        "cuisine": "health_focused",
        "cooking_method": "blended",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["food_processor", "bowls"],
        "tags": ["vegan", "healthy_dessert", "chocolate", "creamy"],
        "base_ingredients": [
            {"item": "avocados", "amount": 2, "unit": "large"},
            {"item": "cocoa_powder", "amount": 0.25, "unit": "cup"},
            {"item": "maple_syrup", "amount": 0.25, "unit": "cup"},
            {"item": "vanilla_extract", "amount": 1, "unit": "tsp"},
            {"item": "almond_milk", "amount": 3, "unit": "tbsp"},
            {"item": "dark_chocolate_chips", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Scoop avocado flesh into food processor",
            "Add cocoa powder, maple syrup, vanilla",
            "Process until completely smooth",
            "Add almond milk gradually for desired consistency",
            "Taste and adjust sweetness",
            "Chill for at least 2 hours",
            "Serve in small bowls",
            "Top with chocolate chips or berries",
            "Garnish with mint if desired"
        ],
        "nutrition_focus": "healthy_fats_antioxidants",
        "cultural_notes": "Modern health dessert, avocado creates creamy texture"
    },
    
    "fruit_and_nut_bars": {
        "name": "No-Bake Date and Almond Bars",
        "meal_type": "snack",
        "cuisine": "health_focused", 
        "cooking_method": "no_bake",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["food_processor", "baking_pan"],
        "tags": ["no_bake", "natural_sweeteners", "portable", "energy"],
        "base_ingredients": [
            {"item": "dates", "amount": 2, "unit": "cups"},
            {"item": "almonds", "amount": 1, "unit": "cup"},
            {"item": "oats", "amount": 1, "unit": "cup"},
            {"item": "chia_seeds", "amount": 2, "unit": "tbsp"},
            {"item": "vanilla_extract", "amount": 1, "unit": "tsp"},
            {"item": "coconut_oil", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Line 8x8 pan with parchment paper",
            "Process dates until paste-like consistency",
            "Add almonds, pulse until chunky",
            "Add oats, chia seeds, vanilla",
            "Add melted coconut oil, process until combined",
            "Press mixture firmly into prepared pan",
            "Refrigerate at least 2 hours",
            "Cut into bars",
            "Store in refrigerator up to 1 week"
        ],
        "nutrition_focus": "natural_energy_healthy_fats",
        "cultural_notes": "Popular health food snack, great for meal prep"
    },
    
    "berry_yogurt_popsicles": {
        "name": "Mixed Berry Yogurt Popsicles",
        "meal_type": "dessert",
        "cuisine": "health_focused",
        "cooking_method": "frozen",
        "prep_time": 15,
        "difficulty": "very_easy",
        "equipment": ["popsicle_molds", "blender"],
        "tags": ["frozen_dessert", "probiotics", "kid_friendly", "summer"],
        "base_ingredients": [
            {"item": "greek_yogurt", "amount": 2, "unit": "cups"},
            {"item": "mixed_berries", "amount": 1.5, "unit": "cups"},
            {"item": "honey", "amount": 3, "unit": "tbsp"},
            {"item": "lemon_juice", "amount": 1, "unit": "tbsp"},
            {"item": "vanilla_extract", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Blend berries with honey and lemon juice",
            "Mix yogurt with vanilla extract",
            "Layer berry mixture and yogurt in popsicle molds",
            "Use a skewer to create swirl patterns",
            "Insert popsicle sticks",
            "Freeze for at least 4 hours",
            "Run warm water over molds to remove",
            "Serve immediately or store in freezer"
        ],
        "nutrition_focus": "probiotics_antioxidants",
        "cultural_notes": "Healthy alternative to ice cream, perfect for summer"
    },
    
    # ========== INTERNATIONAL SNACKS ==========
    
    "japanese_onigiri": {
        "name": "Japanese Rice Balls (Onigiri)",
        "meal_type": "snack",
        "cuisine": "japanese",
        "cooking_method": "assembled",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["rice_cooker", "plastic_wrap"],
        "tags": ["portable", "traditional", "filling", "umami"],
        "base_ingredients": [
            {"item": "sushi_rice", "amount": 2, "unit": "cups_cooked"},
            {"item": "nori_sheets", "amount": 3, "unit": "whole"},
            {"item": "tuna", "amount": 1, "unit": "can"},
            {"item": "mayonnaise", "amount": 2, "unit": "tbsp"},
            {"item": "pickled_plum", "amount": 2, "unit": "whole"},
            {"item": "salt", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Cook sushi rice with slightly less water than usual",
            "Let rice cool to room temperature",
            "Mix tuna with mayonnaise",
            "Wet hands with salted water",
            "Form rice into triangular shapes",
            "Make indentation, add filling",
            "Cover with more rice, reform triangle",
            "Wrap with strips of nori",
            "Serve at room temperature",
            "Can be made ahead and stored"
        ],
        "nutrition_focus": "carbs_protein",
        "cultural_notes": "Traditional Japanese portable snack, perfect for lunch boxes"
    },
    
    "mexican_elote_cups": {
        "name": "Mexican Street Corn Cups (Elote)",
        "meal_type": "snack",
        "cuisine": "mexican",
        "cooking_method": "grilled",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["grill", "small_cups"],
        "tags": ["street_food", "spicy", "creamy", "corn"],
        "base_ingredients": [
            {"item": "corn_kernels", "amount": 4, "unit": "cups"},
            {"item": "mayonnaise", "amount": 0.5, "unit": "cup"},
            {"item": "cotija_cheese", "amount": 0.5, "unit": "cup"},
            {"item": "chili_powder", "amount": 2, "unit": "tsp"},
            {"item": "lime_juice", "amount": 2, "unit": "tbsp"},
            {"item": "cilantro", "amount": 0.25, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Grill or sauté corn kernels until slightly charred",
            "Mix mayonnaise with lime juice",
            "Divide warm corn among serving cups",
            "Top each with mayonnaise mixture",
            "Sprinkle with crumbled cotija cheese",
            "Dust with chili powder",
            "Garnish with chopped cilantro",
            "Serve immediately with small spoons",
            "Add extra lime wedges on the side"
        ],
        "nutrition_focus": "vegetables_calcium",
        "cultural_notes": "Popular Mexican street food, served in convenient cup format"
    },
    
    "middle_eastern_muhammara": {
        "name": "Muhammara with Pita Chips",
        "meal_type": "snack",
        "cuisine": "middle_eastern",
        "cooking_method": "blended",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["food_processor", "oven"],
        "tags": ["spicy", "nutty", "dip", "Mediterranean"],
        "base_ingredients": [
            {"item": "red_peppers", "amount": 4, "unit": "large"},
            {"item": "walnuts", "amount": 1, "unit": "cup"},
            {"item": "breadcrumbs", "amount": 0.5, "unit": "cup"},
            {"item": "pomegranate_molasses", "amount": 2, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 0.25, "unit": "cup"},
            {"item": "cumin", "amount": 1, "unit": "tsp"},
            {"item": "red_pepper_flakes", "amount": 0.5, "unit": "tsp"},
            {"item": "pita_bread", "amount": 4, "unit": "rounds"}
        ],
        "cooking_instructions": [
            "Roast red peppers until charred all over",
            "Steam in covered bowl, then peel skins",
            "Toast walnuts until fragrant",
            "Process walnuts and breadcrumbs until fine",
            "Add roasted peppers, pomegranate molasses",
            "Stream in olive oil while processing",
            "Season with cumin, red pepper flakes, salt",
            "Cut pita into triangles, brush with oil",
            "Bake pita chips until golden and crispy",
            "Serve muhammara with warm pita chips"
        ],
        "nutrition_focus": "healthy_fats_antioxidants",
        "cultural_notes": "Syrian/Lebanese dip, rich and complex flavors"
    },
    
    # ========== PARTY & ENTERTAINING SNACKS ==========
    
    "bacon_wrapped_scallops": {
        "name": "Bacon-Wrapped Scallops with Glaze",
        "meal_type": "snack",
        "cuisine": "american",
        "cooking_method": "pan_seared",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["large_skillet", "toothpicks"],
        "tags": ["elegant", "party_food", "bacon", "seafood"],
        "base_ingredients": [
            {"item": "sea_scallops", "amount": 12, "unit": "large"},
            {"item": "bacon", "amount": 6, "unit": "strips"},
            {"item": "brown_sugar", "amount": 2, "unit": "tbsp"},
            {"item": "soy_sauce", "amount": 1, "unit": "tbsp"},
            {"item": "butter", "amount": 2, "unit": "tbsp"},
            {"item": "green_onions", "amount": 2, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Remove side muscles from scallops, pat dry",
            "Cut bacon strips in half",
            "Wrap each scallop with bacon, secure with toothpick",
            "Heat skillet over medium-high heat",
            "Sear scallops bacon-side down first",
            "Cook 2-3 minutes per side until golden",
            "Mix brown sugar with soy sauce",
            "Add butter and glaze to pan",
            "Coat scallops with glaze",
            "Garnish with sliced green onions",
            "Serve immediately as appetizer"
        ],
        "nutrition_focus": "high_protein_indulgent",
        "cultural_notes": "Elegant party appetizer, restaurant-quality"
    }
}
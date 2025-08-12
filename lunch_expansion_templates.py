# lunch_expansion_templates.py - Comprehensive lunch template expansion
"""
Massive lunch template expansion covering:
- International lunch cuisines
- Salad and bowl varieties
- Soup and sandwich combinations
- Hot and cold options
- Office/work-friendly meals
- Restaurant-style dishes
"""

LUNCH_EXPANSION_TEMPLATES = {
    
    # ========== INTERNATIONAL LUNCH BOWLS ==========
    
    "vietnamese_pho_bowl": {
        "name": "Vietnamese Chicken Pho",
        "meal_type": "lunch",
        "cuisine": "vietnamese",
        "cooking_method": "simmered",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["large_pot", "strainer", "bowls"],
        "tags": ["comfort_food", "warming", "aromatic", "authentic"],
        "base_ingredients": [
            {"item": "chicken_broth", "amount": 4, "unit": "cups"},
            {"item": "rice_noodles", "amount": 4, "unit": "oz"},
            {"item": "chicken_breast", "amount": 4, "unit": "oz"},
            {"item": "ginger", "amount": 2, "unit": "inches"},
            {"item": "star_anise", "amount": 2, "unit": "whole"},
            {"item": "cinnamon_stick", "amount": 1, "unit": "whole"},
            {"item": "fish_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "bean_sprouts", "amount": 1, "unit": "cup"},
            {"item": "cilantro", "amount": 0.25, "unit": "cup"},
            {"item": "lime", "amount": 1, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Toast star anise and cinnamon in dry pot until fragrant",
            "Add chicken broth, ginger, and spices",
            "Simmer gently for 30 minutes",
            "Add chicken breast, poach until cooked (15 minutes)",
            "Remove chicken, slice thinly",
            "Strain broth, season with fish sauce",
            "Cook rice noodles according to package directions",
            "Place noodles in bowls, top with sliced chicken",
            "Pour hot broth over everything",
            "Serve with bean sprouts, cilantro, lime wedges",
            "Add sriracha and hoisin sauce to taste"
        ],
        "nutrition_focus": "warming_protein_light",
        "cultural_notes": "Vietnamese national dish, perfect comfort food for cold days"
    },
    
    "thai_larb_salad": {
        "name": "Thai Larb Salad with Ground Turkey",
        "meal_type": "lunch",
        "cuisine": "thai",
        "cooking_method": "stir_fried",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["wok", "mortar_pestle"],
        "tags": ["spicy", "fresh", "herbs", "low_carb"],
        "base_ingredients": [
            {"item": "ground_turkey", "amount": 8, "unit": "oz"},
            {"item": "lime_juice", "amount": 3, "unit": "tbsp"},
            {"item": "fish_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "red_chili", "amount": 2, "unit": "whole"},
            {"item": "mint_leaves", "amount": 0.5, "unit": "cup"},
            {"item": "cilantro", "amount": 0.5, "unit": "cup"},
            {"item": "red_onion", "amount": 0.25, "unit": "cup"},
            {"item": "roasted_rice_powder", "amount": 2, "unit": "tbsp"},
            {"item": "lettuce_cups", "amount": 8, "unit": "leaves"}
        ],
        "cooking_instructions": [
            "Cook ground turkey in dry wok, breaking up lumps",
            "Cook until no pink remains and slightly crispy",
            "Let cool to room temperature",
            "Finely slice red chilies and red onion",
            "Roughly chop mint and cilantro",
            "Mix cooled turkey with lime juice and fish sauce",
            "Add herbs, chilies, and onion",
            "Sprinkle with roasted rice powder",
            "Toss everything together",
            "Serve with lettuce cups for wrapping",
            "Garnish with extra herbs and lime wedges"
        ],
        "nutrition_focus": "lean_protein_herbs",
        "cultural_notes": "Traditional Thai/Lao dish, served at room temperature"
    },
    
    "indian_curry_bowl": {
        "name": "Indian Chickpea Curry Bowl",
        "meal_type": "lunch",
        "cuisine": "indian",
        "cooking_method": "simmered",
        "prep_time": 35,
        "difficulty": "medium",
        "equipment": ["deep_pan", "spice_grinder"],
        "tags": ["vegan", "warming", "spiced", "filling"],
        "base_ingredients": [
            {"item": "chickpeas", "amount": 1.5, "unit": "cups"},
            {"item": "coconut_milk", "amount": 1, "unit": "cup"},
            {"item": "diced_tomatoes", "amount": 1, "unit": "cup"},
            {"item": "onion", "amount": 1, "unit": "medium"},
            {"item": "garlic", "amount": 4, "unit": "cloves"},
            {"item": "ginger", "amount": 2, "unit": "inches"},
            {"item": "garam_masala", "amount": 2, "unit": "tsp"},
            {"item": "turmeric", "amount": 1, "unit": "tsp"},
            {"item": "cumin", "amount": 1, "unit": "tsp"},
            {"item": "basmati_rice", "amount": 0.75, "unit": "cup_cooked"}
        ],
        "cooking_instructions": [
            "Rinse and soak chickpeas overnight, then boil until tender",
            "Sauté diced onion until golden brown",
            "Add minced garlic and ginger, cook 1 minute",
            "Add all spices, toast until fragrant",
            "Add diced tomatoes, cook until broken down",
            "Add cooked chickpeas and coconut milk",
            "Simmer 15 minutes until sauce thickens",
            "Season with salt to taste",
            "Cook basmati rice with cardamom and cinnamon",
            "Serve curry over rice",
            "Garnish with cilantro and serve with naan"
        ],
        "nutrition_focus": "plant_protein_anti_inflammatory",
        "cultural_notes": "Classic Indian comfort food, naturally vegan and satisfying"
    },
    
    "mexican_pozole": {
        "name": "Mexican Pozole Verde",
        "meal_type": "lunch",
        "cuisine": "mexican",
        "cooking_method": "simmered",
        "prep_time": 60,
        "difficulty": "medium",
        "equipment": ["large_pot", "blender"],
        "tags": ["traditional", "warming", "festive", "hominy"],
        "base_ingredients": [
            {"item": "pork_shoulder", "amount": 1, "unit": "lb"},
            {"item": "hominy", "amount": 2, "unit": "cups"},
            {"item": "tomatillos", "amount": 8, "unit": "medium"},
            {"item": "poblano_peppers", "amount": 2, "unit": "whole"},
            {"item": "white_onion", "amount": 1, "unit": "medium"},
            {"item": "garlic", "amount": 4, "unit": "cloves"},
            {"item": "cilantro", "amount": 1, "unit": "cup"},
            {"item": "mexican_oregano", "amount": 1, "unit": "tsp"},
            {"item": "bay_leaves", "amount": 2, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Boil pork shoulder with onion, garlic, and bay leaves until tender",
            "Shred pork, reserve broth",
            "Roast tomatillos and poblanos until charred",
            "Blend roasted vegetables with cilantro and oregano",
            "Combine pork, broth, hominy, and green sauce",
            "Simmer 20 minutes to meld flavors",
            "Season with salt and pepper",
            "Serve in deep bowls",
            "Top with diced onion, cilantro, lime, and radishes",
            "Serve with tostadas or tortilla chips"
        ],
        "nutrition_focus": "protein_traditional",
        "cultural_notes": "Mexican celebration soup, traditionally served at special occasions"
    },
    
    # ========== CREATIVE SALADS & BOWLS ==========
    
    "power_grain_bowl": {
        "name": "Super Grain Power Bowl",
        "meal_type": "lunch",
        "cuisine": "health_focused",
        "cooking_method": "assembled",
        "prep_time": 25,
        "difficulty": "easy",
        "equipment": ["bowls", "pans"],
        "tags": ["superfood", "complete_protein", "filling", "colorful"],
        "base_ingredients": [
            {"item": "quinoa", "amount": 0.75, "unit": "cup_cooked"},
            {"item": "farro", "amount": 0.5, "unit": "cup_cooked"},
            {"item": "roasted_chickpeas", "amount": 0.5, "unit": "cup"},
            {"item": "sweet_potato", "amount": 1, "unit": "medium"},
            {"item": "kale", "amount": 2, "unit": "cups"},
            {"item": "pomegranate_seeds", "amount": 0.25, "unit": "cup"},
            {"item": "pumpkin_seeds", "amount": 2, "unit": "tbsp"},
            {"item": "tahini", "amount": 2, "unit": "tbsp"},
            {"item": "lemon_juice", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Roast diced sweet potato at 425°F until tender",
            "Cook quinoa and farro according to package directions",
            "Massage kale with olive oil until softened",
            "Roast chickpeas with cumin and paprika until crispy",
            "Make tahini dressing with lemon juice and water",
            "Arrange grains in bowl as base",
            "Top with massaged kale",
            "Add roasted sweet potato and chickpeas",
            "Sprinkle with pomegranate seeds and pumpkin seeds",
            "Drizzle with tahini dressing"
        ],
        "nutrition_focus": "complete_nutrition_superfoods",
        "cultural_notes": "Modern health bowl combining ancient grains and superfoods"
    },
    
    "cobb_salad": {
        "name": "Classic Cobb Salad",
        "meal_type": "lunch",
        "cuisine": "american",
        "cooking_method": "assembled",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["large_salad_bowl"],
        "tags": ["protein_rich", "classic", "satisfying", "restaurant_style"],
        "base_ingredients": [
            {"item": "mixed_greens", "amount": 6, "unit": "cups"},
            {"item": "chicken_breast", "amount": 6, "unit": "oz"},
            {"item": "bacon", "amount": 4, "unit": "strips"},
            {"item": "hard_boiled_eggs", "amount": 2, "unit": "whole"},
            {"item": "blue_cheese", "amount": 0.25, "unit": "cup"},
            {"item": "cherry_tomatoes", "amount": 1, "unit": "cup"},
            {"item": "avocado", "amount": 1, "unit": "medium"},
            {"item": "red_wine_vinaigrette", "amount": 3, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Grill or bake chicken breast, let cool and dice",
            "Cook bacon until crispy, chop",
            "Hard boil eggs, peel and chop",
            "Dice avocado and tomatoes",
            "Arrange mixed greens in large bowl or platter",
            "Arrange toppings in neat rows over greens",
            "Crumble blue cheese over salad",
            "Serve with red wine vinaigrette on the side",
            "Toss just before eating"
        ],
        "nutrition_focus": "high_protein_satisfying",
        "cultural_notes": "Created at Hollywood's Brown Derby restaurant in 1937"
    },
    
    "caesar_salad_deluxe": {
        "name": "Classic Caesar Salad with Homemade Croutons",
        "meal_type": "lunch",
        "cuisine": "italian_american",
        "cooking_method": "assembled",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["large_bowl", "whisk", "oven"],
        "tags": ["classic", "restaurant_quality", "anchovies", "parmesan"],
        "base_ingredients": [
            {"item": "romaine_lettuce", "amount": 2, "unit": "heads"},
            {"item": "parmesan_cheese", "amount": 0.75, "unit": "cup"},
            {"item": "anchovy_fillets", "amount": 4, "unit": "whole"},
            {"item": "garlic", "amount": 2, "unit": "cloves"},
            {"item": "egg_yolk", "amount": 1, "unit": "whole"},
            {"item": "lemon_juice", "amount": 2, "unit": "tbsp"},
            {"item": "olive_oil", "amount": 0.5, "unit": "cup"},
            {"item": "day_old_bread", "amount": 3, "unit": "slices"},
            {"item": "worcestershire_sauce", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Make croutons: cube bread, toss with olive oil and garlic",
            "Bake at 375°F until golden and crispy",
            "Wash and dry romaine, tear into bite-size pieces",
            "Mash anchovies and garlic into paste",
            "Whisk in egg yolk, lemon juice, and Worcestershire",
            "Slowly drizzle in olive oil while whisking",
            "Toss lettuce with just enough dressing to coat",
            "Add half the parmesan and croutons",
            "Serve immediately with additional cheese",
            "Finish with fresh cracked black pepper"
        ],
        "nutrition_focus": "calcium_healthy_fats",
        "cultural_notes": "Created by Caesar Cardini in Tijuana, Mexico in 1924"
    },
    
    # ========== SOUP & SANDWICH COMBOS ==========
    
    "tomato_soup_grilled_cheese": {
        "name": "Roasted Tomato Soup with Gourmet Grilled Cheese",
        "meal_type": "lunch",
        "cuisine": "american",
        "cooking_method": "roasted_simmered",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["roasting_pan", "immersion_blender", "panini_press"],
        "tags": ["comfort_food", "classic_combo", "warming", "nostalgic"],
        "base_ingredients": [
            {"item": "roma_tomatoes", "amount": 3, "unit": "lbs"},
            {"item": "vegetable_broth", "amount": 2, "unit": "cups"},
            {"item": "heavy_cream", "amount": 0.5, "unit": "cup"},
            {"item": "basil", "amount": 0.25, "unit": "cup"},
            {"item": "sourdough_bread", "amount": 4, "unit": "slices"},
            {"item": "gruyere_cheese", "amount": 4, "unit": "oz"},
            {"item": "cheddar_cheese", "amount": 2, "unit": "oz"},
            {"item": "butter", "amount": 3, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Halve tomatoes, roast at 425°F for 30 minutes",
            "Transfer to pot, add broth and simmer 15 minutes",
            "Blend until smooth with immersion blender",
            "Stir in cream and fresh basil",
            "Season with salt and pepper",
            "For sandwich: butter outside of bread slices",
            "Layer gruyere and cheddar between slices",
            "Grill in pan or panini press until golden",
            "Cut sandwich diagonally",
            "Serve hot soup with sandwich for dipping"
        ],
        "nutrition_focus": "comfort_calcium",
        "cultural_notes": "Ultimate American comfort food combination"
    },
    
    "french_onion_soup": {
        "name": "Classic French Onion Soup",
        "meal_type": "lunch",
        "cuisine": "french",
        "cooking_method": "caramelized_baked",
        "prep_time": 75,
        "difficulty": "medium",
        "equipment": ["heavy_pot", "oven_safe_bowls"],
        "tags": ["traditional", "cheese_topped", "elegant", "time_intensive"],
        "base_ingredients": [
            {"item": "yellow_onions", "amount": 4, "unit": "large"},
            {"item": "beef_broth", "amount": 6, "unit": "cups"},
            {"item": "dry_sherry", "amount": 0.25, "unit": "cup"},
            {"item": "bay_leaves", "amount": 2, "unit": "whole"},
            {"item": "thyme", "amount": 1, "unit": "tsp"},
            {"item": "french_bread", "amount": 4, "unit": "slices"},
            {"item": "gruyere_cheese", "amount": 2, "unit": "cups"},
            {"item": "butter", "amount": 3, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Slice onions into thin half-moons",
            "Caramelize onions slowly in butter for 45 minutes",
            "Stir frequently, don't let them burn",
            "Add sherry, scrape up browned bits",
            "Add beef broth, bay leaves, and thyme",
            "Simmer 20 minutes",
            "Toast bread slices until golden",
            "Ladle soup into oven-safe bowls",
            "Top with bread and generous cheese",
            "Broil until cheese is bubbly and golden",
            "Serve immediately while cheese is hot"
        ],
        "nutrition_focus": "warming_calcium_rich",
        "cultural_notes": "French bistro classic, originated in Les Halles market"
    },
    
    # ========== PASTA & NOODLE DISHES ==========
    
    "carbonara": {
        "name": "Authentic Pasta Carbonara",
        "meal_type": "lunch",
        "cuisine": "italian",
        "cooking_method": "tossed",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["large_pot", "large_mixing_bowl"],
        "tags": ["authentic", "creamy", "no_cream", "technique_required"],
        "base_ingredients": [
            {"item": "spaghetti", "amount": 12, "unit": "oz"},
            {"item": "pancetta", "amount": 4, "unit": "oz"},
            {"item": "eggs", "amount": 3, "unit": "whole"},
            {"item": "egg_yolks", "amount": 2, "unit": "whole"},
            {"item": "pecorino_romano", "amount": 1, "unit": "cup"},
            {"item": "black_pepper", "amount": 2, "unit": "tsp"},
            {"item": "salt", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Cook spaghetti in well-salted water until al dente",
            "Dice pancetta, cook until crispy",
            "Whisk eggs, yolks, and half the cheese in large bowl",
            "Add plenty of fresh cracked black pepper",
            "Reserve 1 cup pasta water before draining",
            "Add hot drained pasta to pancetta pan",
            "Remove from heat",
            "Quickly toss pasta with egg mixture",
            "Add pasta water gradually to create creamy sauce",
            "Serve immediately with remaining cheese",
            "Never let eggs scramble - technique is key"
        ],
        "nutrition_focus": "protein_traditional",
        "cultural_notes": "Roman classic, no cream ever used in authentic version"
    },
    
    "pad_thai": {
        "name": "Authentic Pad Thai",
        "meal_type": "lunch",
        "cuisine": "thai",
        "cooking_method": "stir_fried",
        "prep_time": 25,
        "difficulty": "medium",
        "equipment": ["wok", "bowls_for_prep"],
        "tags": ["sweet_sour_salty", "street_food", "authentic", "quick_cooking"],
        "base_ingredients": [
            {"item": "rice_noodles", "amount": 8, "unit": "oz"},
            {"item": "shrimp", "amount": 8, "unit": "oz"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "bean_sprouts", "amount": 2, "unit": "cups"},
            {"item": "tamarind_paste", "amount": 3, "unit": "tbsp"},
            {"item": "fish_sauce", "amount": 3, "unit": "tbsp"},
            {"item": "palm_sugar", "amount": 2, "unit": "tbsp"},
            {"item": "peanuts", "amount": 0.25, "unit": "cup"},
            {"item": "lime", "amount": 2, "unit": "whole"},
            {"item": "garlic_chives", "amount": 0.25, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Soak rice noodles in warm water until soft",
            "Mix tamarind paste, fish sauce, and palm sugar",
            "Heat wok until smoking hot",
            "Stir-fry shrimp until pink, remove",
            "Scramble eggs in wok, push to side",
            "Add drained noodles and sauce mixture",
            "Toss everything together quickly",
            "Add bean sprouts and chives",
            "Return shrimp to wok",
            "Serve immediately with lime wedges",
            "Top with crushed peanuts and extra bean sprouts"
        ],
        "nutrition_focus": "protein_balanced",
        "cultural_notes": "Thailand's national dish, balance of sweet, sour, and salty"
    }
}
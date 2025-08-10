# nutrition_data_enhanced.py - Enhanced nutritional database with sodium and fiber tracking
# All values are per 100g unless otherwise specified
# Sodium values in mg, Fiber values in g

# Per 100g nutritional information with sodium and fiber
INGREDIENTS_ENHANCED = {
    # ========== PROTEINS - ANIMAL (naturally low/no fiber) ==========
    "chicken_breast": {"calories": 165, "protein": 31, "fat": 3.6, "carbs": 0, "fiber": 0, "sodium": 74, "tags": ["paleo", "keto", "mediterranean", "carnivore"], "category": "protein"},
    "chicken_thigh": {"calories": 221, "protein": 25, "fat": 13, "carbs": 0, "fiber": 0, "sodium": 83, "tags": ["paleo", "keto", "mediterranean", "carnivore"], "category": "protein"},
    "beef_sirloin": {"calories": 250, "protein": 26, "fat": 15, "carbs": 0, "fiber": 0, "sodium": 55, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},
    "ground_beef": {"calories": 250, "protein": 26, "fat": 15, "carbs": 0, "fiber": 0, "sodium": 66, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},
    "ground_turkey": {"calories": 170, "protein": 29, "fat": 7, "carbs": 0, "fiber": 0, "sodium": 70, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},
    "salmon": {"calories": 206, "protein": 20.4, "fat": 12.4, "carbs": 0, "fiber": 0, "sodium": 59, "tags": ["paleo", "keto", "mediterranean", "pescatarian"], "category": "protein"},
    "tuna": {"calories": 132, "protein": 29, "fat": 0.6, "carbs": 0, "fiber": 0, "sodium": 47, "tags": ["paleo", "keto", "mediterranean", "pescatarian"], "category": "protein"},
    "cod": {"calories": 82, "protein": 18, "fat": 0.7, "carbs": 0, "fiber": 0, "sodium": 54, "tags": ["paleo", "keto", "mediterranean", "pescatarian"], "category": "protein"},
    "shrimp": {"calories": 99, "protein": 24, "fat": 0.3, "carbs": 0.2, "fiber": 0, "sodium": 148, "tags": ["paleo", "keto", "mediterranean", "pescatarian"], "category": "protein"},
    "eggs": {"calories": 155, "protein": 13, "fat": 11, "carbs": 1.1, "fiber": 0, "sodium": 142, "tags": ["vegetarian", "paleo", "keto", "mediterranean"], "category": "protein"},
    "egg_whites": {"calories": 52, "protein": 11, "fat": 0.2, "carbs": 0.7, "fiber": 0, "sodium": 166, "tags": ["vegetarian", "paleo", "keto"], "category": "protein"},
    "bacon": {"calories": 541, "protein": 37, "fat": 42, "carbs": 1.4, "fiber": 0, "sodium": 1717, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},  # HIGH SODIUM
    "turkey_breast": {"calories": 135, "protein": 29, "fat": 1, "carbs": 0, "fiber": 0, "sodium": 65, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},
    "pork_chops": {"calories": 231, "protein": 25, "fat": 13, "carbs": 0, "fiber": 0, "sodium": 62, "tags": ["paleo", "keto", "carnivore"], "category": "protein"},
    
    # ========== PROTEINS - PLANT (good fiber sources) ==========
    "tofu": {"calories": 76, "protein": 8, "fat": 4.8, "carbs": 1.9, "fiber": 0.3, "sodium": 7, "tags": ["vegan", "vegetarian"], "category": "protein"},
    "tempeh": {"calories": 193, "protein": 20.3, "fat": 11, "carbs": 9.4, "fiber": 9.0, "sodium": 9, "tags": ["vegan", "vegetarian"], "category": "protein"},  # EXCELLENT FIBER
    "black_beans": {"calories": 341, "protein": 21.4, "fat": 1.4, "carbs": 62.4, "fiber": 15.5, "sodium": 5, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "protein"},  # EXCELLENT FIBER
    "lentils": {"calories": 116, "protein": 9, "fat": 0.4, "carbs": 20.1, "fiber": 7.9, "sodium": 2, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "protein"},  # GOOD FIBER
    "chickpeas": {"calories": 164, "protein": 8.9, "fat": 2.6, "carbs": 27.4, "fiber": 7.6, "sodium": 7, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "protein"},  # GOOD FIBER
    "edamame": {"calories": 121, "protein": 11.9, "fat": 5.2, "carbs": 8.9, "fiber": 5.2, "sodium": 5, "tags": ["vegan", "vegetarian"], "category": "protein"},
    "kidney_beans": {"calories": 333, "protein": 23.6, "fat": 0.8, "carbs": 60.0, "fiber": 15.2, "sodium": 4, "tags": ["vegan", "vegetarian"], "category": "protein"},  # EXCELLENT FIBER
    "pinto_beans": {"calories": 347, "protein": 21.4, "fat": 1.2, "carbs": 62.9, "fiber": 15.5, "sodium": 5, "tags": ["vegan", "latin"], "category": "protein"},  # EXCELLENT FIBER
    
    # ========== DAIRY ==========
    "milk": {"calories": 42, "protein": 3.4, "fat": 1, "carbs": 4.8, "fiber": 0, "sodium": 44, "tags": ["vegetarian"], "category": "dairy"},
    "greek_yogurt": {"calories": 59, "protein": 10, "fat": 0.4, "carbs": 3.6, "fiber": 0, "sodium": 36, "tags": ["vegetarian", "mediterranean"], "category": "dairy"},
    "cottage_cheese": {"calories": 98, "protein": 11.1, "fat": 4.3, "carbs": 3.4, "fiber": 0, "sodium": 364, "tags": ["vegetarian", "keto"], "category": "dairy"},  # MODERATE SODIUM
    "cheddar_cheese": {"calories": 403, "protein": 25, "fat": 33, "carbs": 1.3, "fiber": 0, "sodium": 621, "tags": ["vegetarian", "keto"], "category": "dairy"},  # HIGH SODIUM
    "mozzarella_cheese": {"calories": 280, "protein": 25, "fat": 17, "carbs": 3.1, "fiber": 0, "sodium": 486, "tags": ["vegetarian", "keto", "mediterranean"], "category": "dairy"},
    "parmesan_cheese": {"calories": 431, "protein": 38, "fat": 29, "carbs": 4.1, "fiber": 0, "sodium": 1529, "tags": ["vegetarian", "keto", "mediterranean"], "category": "dairy"},  # VERY HIGH SODIUM
    "feta_cheese": {"calories": 264, "protein": 14, "fat": 21, "carbs": 4.1, "fiber": 0, "sodium": 1116, "tags": ["vegetarian", "mediterranean"], "category": "dairy"},  # HIGH SODIUM
    "butter": {"calories": 717, "protein": 0.9, "fat": 81, "carbs": 0.1, "fiber": 0, "sodium": 11, "tags": ["vegetarian", "keto", "carnivore"], "category": "dairy"},
    
    # ========== GRAINS (major fiber sources) ==========
    "white_rice": {"calories": 130, "protein": 2.7, "fat": 0.3, "carbs": 28, "fiber": 0.4, "sodium": 1, "tags": ["vegan", "vegetarian"], "category": "grain"},  # LOW FIBER
    "brown_rice": {"calories": 112, "protein": 2.6, "fat": 0.9, "carbs": 23.5, "fiber": 1.8, "sodium": 3, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "grain"},  # BETTER FIBER
    "quinoa": {"calories": 120, "protein": 4.4, "fat": 1.9, "carbs": 21.3, "fiber": 2.8, "sodium": 5, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "grain"},  # GOOD FIBER
    "oats": {"calories": 379, "protein": 13.2, "fat": 6.5, "carbs": 67.7, "fiber": 10.6, "sodium": 2, "tags": ["vegan", "vegetarian"], "category": "grain"},  # EXCELLENT FIBER
    "whole_wheat_bread": {"calories": 247, "protein": 13, "fat": 4.2, "carbs": 41, "fiber": 6.5, "sodium": 450, "tags": ["vegan", "vegetarian"], "category": "grain"},  # GOOD FIBER, MODERATE SODIUM
    "white_bread": {"calories": 265, "protein": 9, "fat": 3.2, "carbs": 49, "fiber": 2.7, "sodium": 491, "tags": ["vegan", "vegetarian"], "category": "grain"},  # LOW FIBER, MODERATE SODIUM
    "pasta": {"calories": 131, "protein": 5, "fat": 1.1, "carbs": 25, "fiber": 1.8, "sodium": 1, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "grain"},
    "whole_wheat_pasta": {"calories": 124, "protein": 5.3, "fat": 1.4, "carbs": 25.4, "fiber": 4.5, "sodium": 3, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "grain"},  # BETTER FIBER
    "barley": {"calories": 354, "protein": 12.5, "fat": 2.3, "carbs": 73.5, "fiber": 17.3, "sodium": 12, "tags": ["vegan", "vegetarian"], "category": "grain"},  # EXCELLENT FIBER
    "bulgur": {"calories": 342, "protein": 12.3, "fat": 1.3, "carbs": 75.9, "fiber": 18.3, "sodium": 10, "tags": ["vegan", "middle_eastern"], "category": "grain"},  # EXCELLENT FIBER
    
    # ========== VEGETABLES (important fiber sources) ==========
    "spinach": {"calories": 23, "protein": 2.9, "fat": 0.4, "carbs": 3.6, "fiber": 2.2, "sodium": 79, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "kale": {"calories": 49, "protein": 4.3, "fat": 0.9, "carbs": 9, "fiber": 3.6, "sodium": 38, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},  # GOOD FIBER
    "broccoli": {"calories": 35, "protein": 2.8, "fat": 0.4, "carbs": 7.2, "fiber": 2.6, "sodium": 33, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "cauliflower": {"calories": 25, "protein": 1.9, "fat": 0.3, "carbs": 5, "fiber": 2.0, "sodium": 30, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "bell_pepper": {"calories": 31, "protein": 1, "fat": 0.3, "carbs": 6, "fiber": 2.1, "sodium": 4, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "tomato": {"calories": 18, "protein": 0.9, "fat": 0.2, "carbs": 3.9, "fiber": 1.2, "sodium": 5, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "cucumber": {"calories": 16, "protein": 0.7, "fat": 0.1, "carbs": 3.6, "fiber": 0.5, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "zucchini": {"calories": 17, "protein": 1.2, "fat": 0.3, "carbs": 3.1, "fiber": 1.0, "sodium": 8, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "mushrooms": {"calories": 22, "protein": 3.1, "fat": 0.3, "carbs": 3.3, "fiber": 1.0, "sodium": 5, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "onion": {"calories": 40, "protein": 1.1, "fat": 0.1, "carbs": 9.3, "fiber": 1.7, "sodium": 4, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "vegetable"},
    "garlic": {"calories": 149, "protein": 6.4, "fat": 0.5, "carbs": 33.1, "fiber": 2.1, "sodium": 17, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "vegetable"},
    "sweet_potato": {"calories": 86, "protein": 1.6, "fat": 0.1, "carbs": 20.1, "fiber": 3.0, "sodium": 55, "tags": ["vegan", "vegetarian", "paleo"], "category": "vegetable"},  # GOOD FIBER
    "potato": {"calories": 77, "protein": 2, "fat": 0.1, "carbs": 17, "fiber": 2.2, "sodium": 6, "tags": ["vegan", "vegetarian"], "category": "vegetable"},
    "carrot": {"calories": 41, "protein": 0.9, "fat": 0.2, "carbs": 9.6, "fiber": 2.8, "sodium": 69, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "vegetable"},
    "asparagus": {"calories": 20, "protein": 2.2, "fat": 0.1, "carbs": 3.9, "fiber": 2.1, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "green_beans": {"calories": 31, "protein": 1.8, "fat": 0.1, "carbs": 7, "fiber": 2.7, "sodium": 6, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "vegetable"},
    "brussels_sprouts": {"calories": 43, "protein": 3.4, "fat": 0.3, "carbs": 9, "fiber": 3.8, "sodium": 25, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "vegetable"},  # GOOD FIBER
    "artichoke": {"calories": 47, "protein": 3.3, "fat": 0.2, "carbs": 10.5, "fiber": 5.4, "sodium": 94, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "vegetable"},  # EXCELLENT FIBER
    "peas": {"calories": 81, "protein": 5.4, "fat": 0.4, "carbs": 14.5, "fiber": 5.1, "sodium": 5, "tags": ["vegan", "vegetarian"], "category": "vegetable"},  # GOOD FIBER
    "corn": {"calories": 86, "protein": 3.3, "fat": 1.4, "carbs": 19, "fiber": 2.0, "sodium": 15, "tags": ["vegan", "vegetarian"], "category": "vegetable"},
    "lettuce": {"calories": 15, "protein": 1.4, "fat": 0.2, "carbs": 2.9, "fiber": 1.3, "sodium": 28, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "vegetable"},
    "cabbage": {"calories": 25, "protein": 1.3, "fat": 0.1, "carbs": 6, "fiber": 2.5, "sodium": 18, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "vegetable"},
    "celery": {"calories": 16, "protein": 0.7, "fat": 0.2, "carbs": 3, "fiber": 1.6, "sodium": 80, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "vegetable"},
    "eggplant": {"calories": 25, "protein": 1, "fat": 0.2, "carbs": 6, "fiber": 3.0, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "vegetable"},  # GOOD FIBER
    "beets": {"calories": 43, "protein": 1.6, "fat": 0.2, "carbs": 10, "fiber": 2.8, "sodium": 78, "tags": ["vegan", "vegetarian", "paleo"], "category": "vegetable"},
    
    # ========== FRUITS (moderate fiber sources) ==========
    "banana": {"calories": 89, "protein": 1.1, "fat": 0.3, "carbs": 22.8, "fiber": 2.6, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},
    "apple": {"calories": 52, "protein": 0.3, "fat": 0.2, "carbs": 13.8, "fiber": 2.4, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},
    "strawberries": {"calories": 32, "protein": 0.7, "fat": 0.3, "carbs": 7.7, "fiber": 2.0, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "fruit"},
    "blueberries": {"calories": 57, "protein": 0.7, "fat": 0.3, "carbs": 14.5, "fiber": 2.4, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "fruit"},
    "raspberries": {"calories": 52, "protein": 1.2, "fat": 0.7, "carbs": 11.9, "fiber": 6.5, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "fruit"},  # EXCELLENT FIBER
    "blackberries": {"calories": 43, "protein": 1.4, "fat": 0.5, "carbs": 9.6, "fiber": 5.3, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "fruit"},  # GOOD FIBER
    "orange": {"calories": 47, "protein": 0.9, "fat": 0.1, "carbs": 11.8, "fiber": 2.4, "sodium": 0, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},
    "avocado": {"calories": 160, "protein": 2, "fat": 15, "carbs": 8.5, "fiber": 6.7, "sodium": 7, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "fruit"},  # EXCELLENT FIBER
    "pear": {"calories": 57, "protein": 0.4, "fat": 0.1, "carbs": 15.2, "fiber": 3.1, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},  # GOOD FIBER
    "dates": {"calories": 277, "protein": 1.8, "fat": 0.2, "carbs": 75, "fiber": 6.7, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},  # GOOD FIBER
    "figs": {"calories": 74, "protein": 0.8, "fat": 0.3, "carbs": 19.2, "fiber": 2.9, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "fruit"},
    "prunes": {"calories": 240, "protein": 2.2, "fat": 0.4, "carbs": 63.9, "fiber": 7.1, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo"], "category": "fruit"},  # EXCELLENT FIBER
    
    # ========== NUTS AND SEEDS (good fiber sources) ==========
    "almonds": {"calories": 579, "protein": 21, "fat": 49, "carbs": 22, "fiber": 12.5, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "nuts"},  # EXCELLENT FIBER
    "walnuts": {"calories": 654, "protein": 15.2, "fat": 65.2, "carbs": 13.7, "fiber": 6.7, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "nuts"},  # GOOD FIBER
    "cashews": {"calories": 553, "protein": 18.2, "fat": 43.9, "carbs": 30.2, "fiber": 3.3, "sodium": 12, "tags": ["vegan", "vegetarian", "paleo"], "category": "nuts"},
    "pecans": {"calories": 691, "protein": 9.2, "fat": 72, "carbs": 13.9, "fiber": 9.6, "sodium": 0, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # EXCELLENT FIBER
    "pistachios": {"calories": 560, "protein": 20.2, "fat": 45.3, "carbs": 27.2, "fiber": 10.3, "sodium": 1, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "nuts"},  # EXCELLENT FIBER
    "chia_seeds": {"calories": 486, "protein": 17, "fat": 31, "carbs": 42, "fiber": 34.4, "sodium": 16, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # SUPERB FIBER
    "flax_seeds": {"calories": 534, "protein": 18.3, "fat": 42.2, "carbs": 28.9, "fiber": 27.3, "sodium": 30, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # SUPERB FIBER
    "hemp_seeds": {"calories": 553, "protein": 31.6, "fat": 48.8, "carbs": 8.7, "fiber": 4.0, "sodium": 5, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},
    "pumpkin_seeds": {"calories": 559, "protein": 19, "fat": 49, "carbs": 11, "fiber": 6.0, "sodium": 7, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # GOOD FIBER
    "sunflower_seeds": {"calories": 584, "protein": 20.8, "fat": 51.5, "carbs": 20, "fiber": 8.6, "sodium": 9, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # GOOD FIBER
    "almond_butter": {"calories": 614, "protein": 21, "fat": 56, "carbs": 19, "fiber": 10.3, "sodium": 7, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "nuts"},  # EXCELLENT FIBER
    "peanut_butter": {"calories": 588, "protein": 25, "fat": 50, "carbs": 20, "fiber": 6.0, "sodium": 17, "tags": ["vegan", "vegetarian"], "category": "nuts"},  # GOOD FIBER
    "tahini": {"calories": 595, "protein": 17, "fat": 54, "carbs": 21, "fiber": 9.3, "sodium": 35, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "nuts"},  # EXCELLENT FIBER
    
    # ========== OILS AND FATS (no fiber, low sodium) ==========
    "olive_oil": {"calories": 884, "protein": 0, "fat": 100, "carbs": 0, "fiber": 0, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "keto", "mediterranean"], "category": "oil"},
    "coconut_oil": {"calories": 862, "protein": 0, "fat": 100, "carbs": 0, "fiber": 0, "sodium": 0, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "oil"},
    "avocado_oil": {"calories": 884, "protein": 0, "fat": 100, "carbs": 0, "fiber": 0, "sodium": 0, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "oil"},
    "sesame_oil": {"calories": 884, "protein": 0, "fat": 100, "carbs": 0, "fiber": 0, "sodium": 0, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "oil"},
    "ghee": {"calories": 900, "protein": 0, "fat": 100, "carbs": 0, "fiber": 0, "sodium": 2, "tags": ["vegetarian", "paleo", "keto"], "category": "oil"},
    
    # ========== CONDIMENTS AND SAUCES (sodium varies widely) ==========
    "soy_sauce": {"calories": 53, "protein": 8.1, "fat": 0.6, "carbs": 4.9, "fiber": 0.8, "sodium": 5493, "tags": ["vegan", "vegetarian"], "category": "sauce"},  # EXTREMELY HIGH SODIUM
    "tamari": {"calories": 60, "protein": 10.5, "fat": 0.1, "carbs": 5.6, "fiber": 0.8, "sodium": 5586, "tags": ["vegan", "vegetarian"], "category": "sauce"},  # EXTREMELY HIGH SODIUM
    "hot_sauce": {"calories": 11, "protein": 0.2, "fat": 0.3, "carbs": 1.3, "fiber": 0.3, "sodium": 1392, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "sauce"},  # HIGH SODIUM
    "mustard": {"calories": 66, "protein": 4.4, "fat": 3.3, "carbs": 5.8, "fiber": 3.2, "sodium": 1135, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "sauce"},  # HIGH SODIUM
    "ketchup": {"calories": 112, "protein": 1.7, "fat": 0.4, "carbs": 25.8, "fiber": 0.3, "sodium": 907, "tags": ["vegan", "vegetarian"], "category": "sauce"},  # HIGH SODIUM
    "mayonnaise": {"calories": 680, "protein": 1, "fat": 75, "carbs": 0.6, "fiber": 0, "sodium": 635, "tags": ["vegetarian", "keto"], "category": "sauce"},  # MODERATE SODIUM
    "vinegar": {"calories": 21, "protein": 0, "fat": 0, "carbs": 0.9, "fiber": 0, "sodium": 2, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "sauce"},
    "balsamic_vinegar": {"calories": 88, "protein": 0.5, "fat": 0, "carbs": 17, "fiber": 0, "sodium": 23, "tags": ["vegan", "vegetarian", "paleo", "mediterranean"], "category": "sauce"},
    "salsa": {"calories": 36, "protein": 1.4, "fat": 0.2, "carbs": 7, "fiber": 1.9, "sodium": 430, "tags": ["vegan", "vegetarian", "paleo"], "category": "sauce"},  # MODERATE SODIUM
    "hummus": {"calories": 166, "protein": 7.9, "fat": 9.6, "carbs": 14.3, "fiber": 6.0, "sodium": 379, "tags": ["vegan", "vegetarian", "mediterranean"], "category": "sauce"},  # GOOD FIBER, MODERATE SODIUM
    "guacamole": {"calories": 146, "protein": 2, "fat": 13, "carbs": 9, "fiber": 5.0, "sodium": 270, "tags": ["vegan", "vegetarian", "paleo", "keto"], "category": "sauce"},  # GOOD FIBER
    "pesto": {"calories": 340, "protein": 3.7, "fat": 34.6, "carbs": 4.9, "fiber": 2.0, "sodium": 420, "tags": ["vegetarian", "keto", "mediterranean"], "category": "sauce"},  # MODERATE SODIUM
    "tzatziki": {"calories": 85, "protein": 2.5, "fat": 7, "carbs": 3.5, "fiber": 0.3, "sodium": 287, "tags": ["vegetarian", "mediterranean"], "category": "sauce"},
    
    # ========== MISC INGREDIENTS ==========
    "nutritional_yeast": {"calories": 325, "protein": 50, "fat": 5, "carbs": 40, "fiber": 20, "sodium": 50, "tags": ["vegan", "vegetarian"], "category": "other"},  # EXCELLENT FIBER
    "honey": {"calories": 304, "protein": 0.3, "fat": 0, "carbs": 82.4, "fiber": 0.2, "sodium": 4, "tags": ["vegetarian", "paleo"], "category": "other"},
    "maple_syrup": {"calories": 260, "protein": 0, "fat": 0.1, "carbs": 67, "fiber": 0, "sodium": 12, "tags": ["vegan", "vegetarian"], "category": "other"},
    "sugar": {"calories": 387, "protein": 0, "fat": 0, "carbs": 100, "fiber": 0, "sodium": 1, "tags": ["vegan", "vegetarian"], "category": "other"},
    "cocoa_powder": {"calories": 228, "protein": 19.6, "fat": 13.7, "carbs": 57.9, "fiber": 33.2, "sodium": 21, "tags": ["vegan", "vegetarian"], "category": "other"},  # SUPERB FIBER
}

# Daily recommended values for reference
DAILY_TARGETS = {
    "sodium": {
        "optimal": 1500,      # AHA recommendation for most adults
        "acceptable": 2300,   # FDA daily value
        "warning": 3000,      # Concerning level
        "critical": 4000      # Dangerous level
    },
    "fiber": {
        "women": {
            "minimum": 25,
            "optimal": 30,
            "excellent": 35
        },
        "men": {
            "minimum": 35,
            "optimal": 38,
            "excellent": 45
        },
        "warning_low": 15     # Below this is concerning
    }
}

# Sodium warning levels for individual ingredients (mg per 100g)
SODIUM_FLAGS = {
    "low": 140,           # FDA low sodium
    "moderate": 400,      # Moderate sodium
    "high": 600,          # High sodium
    "very_high": 1000     # Very high sodium
}

# Fiber content flags for individual ingredients (g per 100g)
FIBER_FLAGS = {
    "none": 0,
    "low": 2.5,           # Less than 2.5g
    "good": 5.0,          # 5g or more (FDA "good source")
    "excellent": 10.0,    # 10g or more
    "superb": 20.0        # 20g or more (exceptional)
}

def get_sodium_level(sodium_mg):
    """Categorize sodium content"""
    if sodium_mg >= SODIUM_FLAGS["very_high"]:
        return "very_high"
    elif sodium_mg >= SODIUM_FLAGS["high"]:
        return "high"
    elif sodium_mg >= SODIUM_FLAGS["moderate"]:
        return "moderate"
    elif sodium_mg >= SODIUM_FLAGS["low"]:
        return "low"
    else:
        return "very_low"

def get_fiber_level(fiber_g):
    """Categorize fiber content"""
    if fiber_g >= FIBER_FLAGS["superb"]:
        return "superb"
    elif fiber_g >= FIBER_FLAGS["excellent"]:
        return "excellent"
    elif fiber_g >= FIBER_FLAGS["good"]:
        return "good"
    elif fiber_g >= FIBER_FLAGS["low"]:
        return "low"
    else:
        return "none"

def calculate_meal_nutrition(ingredients_with_amounts):
    """
    Calculate total nutrition including sodium and fiber for a meal
    Args:
        ingredients_with_amounts: List of tuples (ingredient_name, amount_in_grams)
    Returns:
        Dictionary with total nutritional values
    """
    totals = {
        "calories": 0,
        "protein": 0,
        "fat": 0,
        "carbs": 0,
        "fiber": 0,
        "sodium": 0
    }
    
    for ingredient_name, amount_g in ingredients_with_amounts:
        if ingredient_name in INGREDIENTS_ENHANCED:
            ingredient = INGREDIENTS_ENHANCED[ingredient_name]
            factor = amount_g / 100.0  # Convert to per 100g basis
            
            totals["calories"] += ingredient["calories"] * factor
            totals["protein"] += ingredient["protein"] * factor
            totals["fat"] += ingredient["fat"] * factor
            totals["carbs"] += ingredient["carbs"] * factor
            totals["fiber"] += ingredient["fiber"] * factor
            totals["sodium"] += ingredient["sodium"] * factor
    
    return totals

def validate_daily_nutrition(daily_totals, gender="female"):
    """
    Validate daily nutrition totals and return warnings
    Args:
        daily_totals: Dictionary with daily nutritional totals
        gender: "male" or "female" for fiber recommendations
    Returns:
        List of warning messages
    """
    warnings = []
    
    # Check sodium
    sodium = daily_totals.get("sodium", 0)
    if sodium > DAILY_TARGETS["sodium"]["critical"]:
        warnings.append({
            "level": "critical",
            "message": f"CRITICAL: Sodium ({sodium:.0f}mg) exceeds safe limit (4000mg). Risk of hypertension and stroke."
        })
    elif sodium > DAILY_TARGETS["sodium"]["warning"]:
        warnings.append({
            "level": "warning",
            "message": f"WARNING: High sodium ({sodium:.0f}mg). Recommended max is 2300mg/day."
        })
    elif sodium > DAILY_TARGETS["sodium"]["acceptable"]:
        warnings.append({
            "level": "caution",
            "message": f"CAUTION: Sodium ({sodium:.0f}mg) above recommended 2300mg/day."
        })
    
    # Check fiber
    fiber = daily_totals.get("fiber", 0)
    fiber_target = DAILY_TARGETS["fiber"][gender]["minimum"]
    
    if fiber < DAILY_TARGETS["fiber"]["warning_low"]:
        warnings.append({
            "level": "warning",
            "message": f"WARNING: Very low fiber ({fiber:.1f}g). Minimum needed: {fiber_target}g. Risk of digestive issues."
        })
    elif fiber < fiber_target:
        warnings.append({
            "level": "caution",
            "message": f"CAUTION: Low fiber ({fiber:.1f}g). Target: {fiber_target}g for digestive health."
        })
    elif fiber >= DAILY_TARGETS["fiber"][gender]["excellent"]:
        warnings.append({
            "level": "positive",
            "message": f"EXCELLENT: Great fiber intake ({fiber:.1f}g)!"
        })
    
    return warnings
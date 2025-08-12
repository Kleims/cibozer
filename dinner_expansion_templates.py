# dinner_expansion_templates.py - Comprehensive dinner template expansion  
"""
Extensive dinner templates including:
- International main courses
- Comfort food classics  
- Elegant restaurant-style dishes
- One-pot and sheet pan meals
- Slow cooker options
- Grilling and BBQ
- Vegetarian and vegan mains
"""

DINNER_EXPANSION_TEMPLATES = {
    
    # ========== AMERICAN COMFORT CLASSICS ==========
    
    "meatloaf_and_mashed_potatoes": {
        "name": "Classic Meatloaf with Garlic Mashed Potatoes",
        "meal_type": "dinner",
        "cuisine": "american",
        "cooking_method": "baked",
        "prep_time": 90,
        "difficulty": "medium",
        "equipment": ["loaf_pan", "large_pot", "masher"],
        "tags": ["comfort_food", "family_friendly", "classic", "satisfying"],
        "base_ingredients": [
            {"item": "ground_beef", "amount": 1, "unit": "lb"},
            {"item": "ground_pork", "amount": 0.5, "unit": "lb"},
            {"item": "breadcrumbs", "amount": 1, "unit": "cup"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "ketchup", "amount": 0.5, "unit": "cup"},
            {"item": "worcestershire_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "russet_potatoes", "amount": 2, "unit": "lbs"},
            {"item": "butter", "amount": 4, "unit": "tbsp"},
            {"item": "milk", "amount": 0.5, "unit": "cup"},
            {"item": "garlic", "amount": 3, "unit": "cloves"}
        ],
        "cooking_instructions": [
            "Preheat oven to 375°F (190°C)",
            "Mix ground meats, breadcrumbs, eggs, and seasonings",
            "Add half the ketchup and Worcestershire sauce",
            "Form into loaf shape in baking pan",
            "Top with remaining ketchup",
            "Bake 45-60 minutes until internal temp 160°F",
            "Meanwhile, peel and boil potatoes until tender",
            "Mash potatoes with butter, milk, and roasted garlic",
            "Season potatoes with salt and pepper",
            "Let meatloaf rest 10 minutes before slicing",
            "Serve with green vegetable like green beans"
        ],
        "nutrition_focus": "protein_comfort",
        "cultural_notes": "American family dinner staple, perfect for Sunday dinners"
    },
    
    "fried_chicken_dinner": {
        "name": "Southern Fried Chicken with Biscuits",
        "meal_type": "dinner",
        "cuisine": "southern",
        "cooking_method": "fried",
        "prep_time": 60,
        "difficulty": "hard",
        "equipment": ["deep_fryer", "thermometer", "mixing_bowls"],
        "tags": ["southern", "crispy", "indulgent", "special_occasion"],
        "base_ingredients": [
            {"item": "whole_chicken", "amount": 3, "unit": "lbs"},
            {"item": "buttermilk", "amount": 2, "unit": "cups"},
            {"item": "flour", "amount": 2, "unit": "cups"},
            {"item": "paprika", "amount": 2, "unit": "tbsp"},
            {"item": "garlic_powder", "amount": 1, "unit": "tbsp"},
            {"item": "cayenne_pepper", "amount": 1, "unit": "tsp"},
            {"item": "vegetable_oil", "amount": 8, "unit": "cups"},
            {"item": "buttermilk_biscuit_mix", "amount": 2, "unit": "cups"}
        ],
        "cooking_instructions": [
            "Cut chicken into serving pieces",
            "Marinate in buttermilk for 2-4 hours",
            "Mix flour with all spices in large bowl",
            "Heat oil to 350°F in deep fryer or large pot",
            "Dredge chicken pieces in seasoned flour",
            "Fry chicken in batches, don't overcrowd",
            "Cook 12-15 minutes until golden and 165°F internal",
            "Drain on wire rack over paper towels",
            "Make biscuits according to package directions",
            "Serve chicken hot with honey, hot sauce",
            "Accompany with coleslaw and mac and cheese"
        ],
        "nutrition_focus": "indulgent_protein",
        "cultural_notes": "Southern comfort food tradition, perfect for gatherings"
    },
    
    "pot_roast": {
        "name": "Sunday Pot Roast with Root Vegetables",
        "meal_type": "dinner", 
        "cuisine": "american",
        "cooking_method": "braised",
        "prep_time": 180,
        "difficulty": "medium",
        "equipment": ["dutch_oven", "oven"],
        "tags": ["slow_cooked", "tender", "sunday_dinner", "vegetables"],
        "base_ingredients": [
            {"item": "chuck_roast", "amount": 3, "unit": "lbs"},
            {"item": "carrots", "amount": 1, "unit": "lb"},
            {"item": "potatoes", "amount": 2, "unit": "lbs"},
            {"item": "onion", "amount": 2, "unit": "large"},
            {"item": "celery", "amount": 3, "unit": "stalks"},
            {"item": "beef_broth", "amount": 2, "unit": "cups"},
            {"item": "red_wine", "amount": 1, "unit": "cup"},
            {"item": "tomato_paste", "amount": 2, "unit": "tbsp"},
            {"item": "fresh_thyme", "amount": 2, "unit": "sprigs"}
        ],
        "cooking_instructions": [
            "Season roast generously with salt and pepper",
            "Sear all sides in Dutch oven until browned",
            "Remove roast, sauté onions until softened",
            "Add tomato paste, cook 1 minute",
            "Add wine, scrape up browned bits",
            "Return roast to pot, add broth and thyme",
            "Cover, braise at 325°F for 2 hours",
            "Add chunky vegetables around roast",
            "Continue cooking 1 hour until vegetables tender",
            "Let rest 15 minutes before slicing",
            "Serve with pan juices and crusty bread"
        ],
        "nutrition_focus": "protein_vegetables",
        "cultural_notes": "American Sunday dinner tradition, perfect for cold weather"
    },
    
    # ========== ITALIAN CLASSICS ==========
    
    "chicken_parmigiana": {
        "name": "Chicken Parmigiana with Spaghetti", 
        "meal_type": "dinner",
        "cuisine": "italian_american",
        "cooking_method": "breaded_baked",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["baking_dish", "large_pot"],
        "tags": ["breaded", "cheese", "tomato_sauce", "classic"],
        "base_ingredients": [
            {"item": "chicken_breasts", "amount": 4, "unit": "large"},
            {"item": "breadcrumbs", "amount": 2, "unit": "cups"},
            {"item": "parmesan_cheese", "amount": 1, "unit": "cup"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "mozzarella_cheese", "amount": 2, "unit": "cups"},
            {"item": "marinara_sauce", "amount": 3, "unit": "cups"},
            {"item": "spaghetti", "amount": 1, "unit": "lb"},
            {"item": "olive_oil", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Pound chicken breasts to even thickness",
            "Set up breading station: flour, beaten eggs, breadcrumb mixture",
            "Mix breadcrumbs with half the parmesan cheese",
            "Bread chicken: flour, egg, then breadcrumbs",
            "Pan-fry in olive oil until golden on both sides",
            "Place in baking dish, top with marinara sauce",
            "Cover with mozzarella and remaining parmesan",
            "Bake at 375°F until cheese melts and bubbles",
            "Cook spaghetti until al dente",
            "Serve chicken over pasta with extra sauce",
            "Garnish with fresh basil"
        ],
        "nutrition_focus": "protein_calcium",
        "cultural_notes": "Italian-American comfort food, popular family dinner"
    },
    
    "osso_buco": {
        "name": "Osso Buco alla Milanese",
        "meal_type": "dinner",
        "cuisine": "italian",
        "cooking_method": "braised",
        "prep_time": 150,
        "difficulty": "hard",
        "equipment": ["heavy_dutch_oven", "fine_grater"],
        "tags": ["elegant", "bone_marrow", "traditional", "special_occasion"],
        "base_ingredients": [
            {"item": "veal_shanks", "amount": 4, "unit": "large"},
            {"item": "flour", "amount": 0.5, "unit": "cup"},
            {"item": "white_wine", "amount": 1, "unit": "cup"},
            {"item": "beef_broth", "amount": 2, "unit": "cups"},
            {"item": "diced_tomatoes", "amount": 1, "unit": "cup"},
            {"item": "onion", "amount": 1, "unit": "large"},
            {"item": "carrots", "amount": 2, "unit": "medium"},
            {"item": "celery", "amount": 2, "unit": "stalks"},
            {"item": "lemon_zest", "amount": 2, "unit": "tbsp"},
            {"item": "garlic", "amount": 4, "unit": "cloves"},
            {"item": "parsley", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Tie veal shanks to keep shape during cooking",
            "Dredge in flour, sear until golden on all sides",
            "Remove meat, sauté diced vegetables until soft",
            "Add wine, scrape up browned bits",
            "Add tomatoes, broth, return meat to pot",
            "Cover, braise at 325°F for 2 hours",
            "Turn shanks halfway through cooking",
            "Make gremolata: mix lemon zest, garlic, parsley",
            "Check meat is fork-tender",
            "Serve with risotto alla milanese",
            "Top with fresh gremolata"
        ],
        "nutrition_focus": "rich_protein",
        "cultural_notes": "Classic Milanese dish, traditionally served with saffron risotto"
    },
    
    # ========== ASIAN INSPIRED ==========
    
    "general_tsos_chicken": {
        "name": "General Tso's Chicken",
        "meal_type": "dinner",
        "cuisine": "chinese_american",
        "cooking_method": "fried",
        "prep_time": 40,
        "difficulty": "medium", 
        "equipment": ["wok", "deep_fryer"],
        "tags": ["sweet_spicy", "crispy", "takeout_style", "popular"],
        "base_ingredients": [
            {"item": "chicken_thighs", "amount": 2, "unit": "lbs"},
            {"item": "cornstarch", "amount": 0.75, "unit": "cup"},
            {"item": "soy_sauce", "amount": 0.5, "unit": "cup"},
            {"item": "rice_vinegar", "amount": 0.25, "unit": "cup"},
            {"item": "brown_sugar", "amount": 0.5, "unit": "cup"},
            {"item": "garlic", "amount": 4, "unit": "cloves"},
            {"item": "ginger", "amount": 2, "unit": "inches"},
            {"item": "dried_chilies", "amount": 6, "unit": "whole"},
            {"item": "green_onions", "amount": 4, "unit": "whole"},
            {"item": "jasmine_rice", "amount": 2, "unit": "cups_cooked"}
        ],
        "cooking_instructions": [
            "Cut chicken into bite-sized pieces",
            "Marinate in soy sauce for 30 minutes",
            "Coat chicken in cornstarch",
            "Deep fry until golden and crispy",
            "Make sauce: soy sauce, vinegar, brown sugar",
            "Add minced garlic, ginger, and chilies",
            "Heat sauce until thickened",
            "Toss fried chicken with sauce",
            "Garnish with sliced green onions",
            "Serve over steamed jasmine rice",
            "Add extra chilies for more heat"
        ],
        "nutrition_focus": "protein_sweet_spicy",
        "cultural_notes": "Chinese-American restaurant favorite, created in NYC"
    },
    
    "beef_and_broccoli": {
        "name": "Classic Beef and Broccoli Stir-Fry",
        "meal_type": "dinner",
        "cuisine": "chinese_american",
        "cooking_method": "stir_fried",
        "prep_time": 25,
        "difficulty": "easy",
        "equipment": ["wok", "rice_cooker"],
        "tags": ["quick", "healthy", "takeout_favorite", "vegetables"],
        "base_ingredients": [
            {"item": "flank_steak", "amount": 1, "unit": "lb"},
            {"item": "broccoli", "amount": 1, "unit": "large_head"},
            {"item": "soy_sauce", "amount": 0.25, "unit": "cup"},
            {"item": "oyster_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "cornstarch", "amount": 2, "unit": "tbsp"},
            {"item": "garlic", "amount": 3, "unit": "cloves"},
            {"item": "ginger", "amount": 1, "unit": "inch"},
            {"item": "vegetable_oil", "amount": 3, "unit": "tbsp"},
            {"item": "white_rice", "amount": 2, "unit": "cups_cooked"}
        ],
        "cooking_instructions": [
            "Slice flank steak thinly against the grain",
            "Marinate beef in soy sauce and cornstarch",
            "Cut broccoli into uniform bite-sized pieces",
            "Heat wok until smoking hot",
            "Stir-fry beef until just cooked, remove",
            "Add more oil, stir-fry broccoli until bright green",
            "Add garlic and ginger, cook 30 seconds",
            "Return beef to wok",
            "Add oyster sauce and remaining soy sauce",
            "Toss everything together until heated through",
            "Serve immediately over steamed rice"
        ],
        "nutrition_focus": "protein_vegetables",
        "cultural_notes": "Chinese-American stir-fry classic, simple and satisfying"
    },
    
    "teriyaki_salmon": {
        "name": "Glazed Teriyaki Salmon with Vegetables",
        "meal_type": "dinner",
        "cuisine": "japanese",
        "cooking_method": "pan_seared",
        "prep_time": 30,
        "difficulty": "medium",
        "equipment": ["non_stick_pan", "small_saucepan"],
        "tags": ["omega3", "glazed", "healthy", "quick"],
        "base_ingredients": [
            {"item": "salmon_fillets", "amount": 4, "unit": "6oz_each"},
            {"item": "soy_sauce", "amount": 0.5, "unit": "cup"},
            {"item": "mirin", "amount": 0.25, "unit": "cup"},
            {"item": "sake", "amount": 0.25, "unit": "cup"},
            {"item": "brown_sugar", "amount": 3, "unit": "tbsp"},
            {"item": "ginger", "amount": 2, "unit": "inches"},
            {"item": "bok_choy", "amount": 4, "unit": "small_heads"},
            {"item": "shiitake_mushrooms", "amount": 8, "unit": "whole"},
            {"item": "sesame_oil", "amount": 2, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Make teriyaki sauce: combine soy sauce, mirin, sake, sugar",
            "Simmer with grated ginger until reduced by half",
            "Season salmon fillets with salt and pepper",
            "Sear salmon skin-side down until crispy",
            "Flip and cook until just done",
            "Brush with teriyaki glaze",
            "Sauté bok choy and mushrooms in sesame oil",
            "Season vegetables with soy sauce",
            "Serve salmon over steamed rice",
            "Accompany with sautéed vegetables",
            "Drizzle with extra teriyaki sauce"
        ],
        "nutrition_focus": "omega3_vegetables",
        "cultural_notes": "Japanese technique with American-sized portions"
    },
    
    # ========== MEXICAN & LATIN AMERICAN ==========
    
    "chicken_enchiladas": {
        "name": "Chicken Enchiladas Verde",
        "meal_type": "dinner",
        "cuisine": "mexican",
        "cooking_method": "baked",
        "prep_time": 60,
        "difficulty": "medium",
        "equipment": ["baking_dish", "blender"],
        "tags": ["spicy", "cheese", "traditional", "family_style"],
        "base_ingredients": [
            {"item": "chicken_breasts", "amount": 2, "unit": "lbs"},
            {"item": "corn_tortillas", "amount": 12, "unit": "whole"},
            {"item": "tomatillos", "amount": 2, "unit": "lbs"},
            {"item": "jalapeño_peppers", "amount": 2, "unit": "whole"},
            {"item": "white_onion", "amount": 1, "unit": "large"},
            {"item": "cilantro", "amount": 1, "unit": "cup"},
            {"item": "monterey_jack_cheese", "amount": 3, "unit": "cups"},
            {"item": "mexican_crema", "amount": 0.5, "unit": "cup"},
            {"item": "garlic", "amount": 4, "unit": "cloves"}
        ],
        "cooking_instructions": [
            "Poach chicken breasts until tender, shred",
            "Roast tomatillos and jalapeños until charred",
            "Blend roasted vegetables with cilantro and garlic",
            "Season green sauce with salt",
            "Warm tortillas until pliable",
            "Fill tortillas with shredded chicken and cheese",
            "Roll tightly and place seam-side down in baking dish",
            "Cover with green sauce and remaining cheese",
            "Bake at 375°F until cheese melts and bubbles",
            "Serve with Mexican rice and refried beans",
            "Top with crema, cilantro, and diced onion"
        ],
        "nutrition_focus": "protein_spicy",
        "cultural_notes": "Mexican comfort food, popular throughout Mexico and Southwest US"
    },
    
    "carne_asada": {
        "name": "Carne Asada with Grilled Vegetables",
        "meal_type": "dinner",
        "cuisine": "mexican",
        "cooking_method": "grilled",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["grill", "marinade_container"],
        "tags": ["grilled", "marinated", "smoky", "outdoor_cooking"],
        "base_ingredients": [
            {"item": "flank_steak", "amount": 2, "unit": "lbs"},
            {"item": "lime_juice", "amount": 0.5, "unit": "cup"},
            {"item": "orange_juice", "amount": 0.25, "unit": "cup"},
            {"item": "garlic", "amount": 6, "unit": "cloves"},
            {"item": "cumin", "amount": 2, "unit": "tsp"},
            {"item": "chili_powder", "amount": 2, "unit": "tbsp"},
            {"item": "bell_peppers", "amount": 3, "unit": "whole"},
            {"item": "red_onions", "amount": 2, "unit": "large"},
            {"item": "corn_tortillas", "amount": 12, "unit": "small"}
        ],
        "cooking_instructions": [
            "Marinate steak in citrus juices, garlic, and spices 2-4 hours",
            "Remove from marinade, pat dry",
            "Preheat grill to high heat",
            "Slice bell peppers and onions into thick strips",
            "Grill steak 4-5 minutes per side for medium-rare",
            "Grill vegetables until charred and tender",
            "Let steak rest 10 minutes, then slice against grain",
            "Warm tortillas on grill",
            "Serve steak and vegetables with tortillas",
            "Accompany with salsa verde, guacamole, lime wedges",
            "Make tacos with the grilled ingredients"
        ],
        "nutrition_focus": "protein_grilled_vegetables",
        "cultural_notes": "Mexican grilled beef specialty, perfect for outdoor gatherings"
    },
    
    # ========== COMFORT FOOD INTERNATIONAL ==========
    
    "shepherd_pie": {
        "name": "Traditional Shepherd's Pie",
        "meal_type": "dinner",
        "cuisine": "british",
        "cooking_method": "baked",
        "prep_time": 75,
        "difficulty": "medium",
        "equipment": ["baking_dish", "large_pan", "masher"],
        "tags": ["comfort_food", "ground_meat", "potatoes", "traditional"],
        "base_ingredients": [
            {"item": "ground_lamb", "amount": 1.5, "unit": "lbs"},
            {"item": "russet_potatoes", "amount": 3, "unit": "lbs"},
            {"item": "carrots", "amount": 2, "unit": "large"},
            {"item": "peas", "amount": 1, "unit": "cup"},
            {"item": "onion", "amount": 1, "unit": "large"},
            {"item": "worcestershire_sauce", "amount": 2, "unit": "tbsp"},
            {"item": "beef_broth", "amount": 1, "unit": "cup"},
            {"item": "tomato_paste", "amount": 2, "unit": "tbsp"},
            {"item": "butter", "amount": 4, "unit": "tbsp"},
            {"item": "milk", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Boil peeled potatoes until tender, drain and mash",
            "Add butter and milk to potatoes, season well",
            "Brown ground lamb in large pan, breaking up lumps",
            "Add diced onion and carrots, cook until soft",
            "Stir in tomato paste, cook 1 minute",
            "Add Worcestershire sauce and beef broth",
            "Simmer until liquid reduces",
            "Add peas in final 5 minutes",
            "Transfer meat mixture to baking dish",
            "Top with mashed potatoes, spread evenly",
            "Bake at 400°F until top is golden brown"
        ],
        "nutrition_focus": "protein_vegetables",
        "cultural_notes": "Traditional British comfort food, originally used leftover roast lamb"
    },
    
    "beef_stroganoff": {
        "name": "Classic Beef Stroganoff",
        "meal_type": "dinner",
        "cuisine": "russian",
        "cooking_method": "sautéed",
        "prep_time": 40,
        "difficulty": "medium",
        "equipment": ["large_skillet", "large_pot"],
        "tags": ["creamy", "mushrooms", "comfort_food", "traditional"],
        "base_ingredients": [
            {"item": "beef_sirloin", "amount": 1.5, "unit": "lbs"},
            {"item": "mushrooms", "amount": 1, "unit": "lb"},
            {"item": "onion", "amount": 1, "unit": "large"},
            {"item": "sour_cream", "amount": 1, "unit": "cup"},
            {"item": "beef_broth", "amount": 1, "unit": "cup"},
            {"item": "flour", "amount": 2, "unit": "tbsp"},
            {"item": "egg_noodles", "amount": 12, "unit": "oz"},
            {"item": "butter", "amount": 3, "unit": "tbsp"},
            {"item": "dijon_mustard", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Cut beef into thin strips against the grain",
            "Season beef with salt and pepper",
            "Sauté beef in batches until browned, remove",
            "Cook sliced mushrooms until golden",
            "Add diced onion, cook until soft",
            "Sprinkle flour over vegetables, stir to combine",
            "Gradually add beef broth, stirring constantly",
            "Return beef to pan with any juices",
            "Simmer until beef is tender",
            "Cook egg noodles according to package directions",
            "Stir in sour cream and mustard, don't boil",
            "Serve over hot egg noodles"
        ],
        "nutrition_focus": "protein_creamy",
        "cultural_notes": "Russian aristocratic dish, popularized in America in mid-20th century"
    }
}
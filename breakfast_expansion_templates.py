# breakfast_expansion_templates.py - Massive breakfast template expansion
"""
Comprehensive breakfast templates covering:
- International breakfast styles
- Health-focused options
- Quick grab-and-go meals
- Weekend/leisure breakfasts
- Special diet accommodations
"""

BREAKFAST_EXPANSION_TEMPLATES = {
    
    # ========== AMERICAN CLASSICS EXPANDED ==========
    
    "buttermilk_pancakes": {
        "name": "Fluffy Buttermilk Pancakes",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "griddle",
        "prep_time": 20,
        "difficulty": "medium",
        "equipment": ["griddle", "mixing_bowls", "whisk"],
        "tags": ["weekend", "family_friendly", "comfort_food", "sweet"],
        "base_ingredients": [
            {"item": "flour", "amount": 1, "unit": "cup"},
            {"item": "buttermilk", "amount": 1, "unit": "cup"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "butter", "amount": 3, "unit": "tbsp"},
            {"item": "maple_syrup", "amount": 2, "unit": "tbsp"},
            {"item": "blueberries", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Mix dry ingredients in large bowl",
            "Whisk buttermilk, eggs, and melted butter in separate bowl",
            "Combine wet and dry ingredients until just mixed (lumpy is okay)",
            "Heat griddle to 375°F, lightly grease",
            "Pour 1/4 cup batter per pancake",
            "Add blueberries to wet batter on griddle",
            "Cook until bubbles form and edges look set (2-3 minutes)",
            "Flip and cook 1-2 minutes until golden",
            "Serve hot with maple syrup and butter"
        ],
        "nutrition_focus": "comfort_carbs",
        "cultural_notes": "Classic American weekend breakfast, perfect for family gatherings"
    },
    
    "eggs_benedict": {
        "name": "Classic Eggs Benedict",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "poached",
        "prep_time": 25,
        "difficulty": "hard",
        "equipment": ["saucepan", "whisk", "slotted_spoon"],
        "tags": ["weekend", "indulgent", "restaurant_style", "high_protein"],
        "base_ingredients": [
            {"item": "english_muffins", "amount": 2, "unit": "halves"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "ham", "amount": 2, "unit": "slices"},
            {"item": "butter", "amount": 4, "unit": "tbsp"},
            {"item": "egg_yolks", "amount": 2, "unit": "whole"},
            {"item": "lemon", "amount": 1, "unit": "tbsp_juice"},
            {"item": "white_vinegar", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Toast English muffin halves until golden",
            "Warm ham slices in dry pan",
            "Make hollandaise: whisk egg yolks with lemon juice",
            "Slowly drizzle melted butter into yolks while whisking",
            "Season hollandaise with salt and cayenne",
            "Bring pot of water to gentle simmer, add vinegar",
            "Crack eggs into small bowls, slide into water",
            "Poach 3-4 minutes for runny yolks",
            "Assemble: muffin, ham, poached egg, hollandaise"
        ],
        "nutrition_focus": "high_protein_indulgent",
        "cultural_notes": "Elegant brunch classic, originated in New York City"
    },
    
    "breakfast_hash": {
        "name": "Loaded Breakfast Hash",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "skillet",
        "prep_time": 30,
        "difficulty": "medium",
        "equipment": ["large_cast_iron_skillet"],
        "tags": ["hearty", "one_pan", "weekend", "satisfying"],
        "base_ingredients": [
            {"item": "potatoes", "amount": 2, "unit": "medium"},
            {"item": "bacon", "amount": 3, "unit": "strips"},
            {"item": "onion", "amount": 0.5, "unit": "medium"},
            {"item": "bell_pepper", "amount": 0.5, "unit": "medium"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "cheddar_cheese", "amount": 0.25, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Dice potatoes into 1/2 inch cubes",
            "Cook bacon until crispy, remove and chop",
            "Cook potatoes in bacon fat until golden (15 minutes)",
            "Add diced onion and bell pepper, cook 5 minutes",
            "Season with salt, pepper, and paprika",
            "Make wells in hash, crack eggs into wells",
            "Cover and cook until egg whites set",
            "Top with bacon bits and cheese",
            "Serve directly from skillet"
        ],
        "nutrition_focus": "hearty_protein",
        "cultural_notes": "American diner classic, perfect for using leftover potatoes"
    },
    
    # ========== INTERNATIONAL BREAKFAST EXPANSION ==========
    
    "french_croissant_breakfast": {
        "name": "French Croissant with Jam and Coffee",
        "meal_type": "breakfast",
        "cuisine": "french",
        "cooking_method": "assembled",
        "prep_time": 5,
        "difficulty": "very_easy",
        "equipment": ["coffee_maker"],
        "tags": ["european", "quick", "cafe_style", "light"],
        "base_ingredients": [
            {"item": "butter_croissant", "amount": 1, "unit": "whole"},
            {"item": "apricot_jam", "amount": 2, "unit": "tbsp"},
            {"item": "butter", "amount": 1, "unit": "tsp"},
            {"item": "coffee", "amount": 1, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Warm croissant in oven at 300°F for 3-4 minutes",
            "Slice croissant open carefully",
            "Spread butter lightly on both halves",
            "Add apricot jam to one half",
            "Reassemble croissant",
            "Brew strong coffee",
            "Serve with coffee for authentic French experience"
        ],
        "nutrition_focus": "light_european",
        "cultural_notes": "Traditional French petit déjeuner, simple and elegant"
    },
    
    "english_full_breakfast": {
        "name": "Traditional English Full Breakfast",
        "meal_type": "breakfast",
        "cuisine": "british",
        "cooking_method": "fried",
        "prep_time": 35,
        "difficulty": "medium",
        "equipment": ["large_pan", "grill", "multiple_burners"],
        "tags": ["hearty", "traditional", "weekend", "high_protein"],
        "base_ingredients": [
            {"item": "bacon", "amount": 2, "unit": "strips"},
            {"item": "sausages", "amount": 2, "unit": "whole"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "baked_beans", "amount": 0.5, "unit": "cup"},
            {"item": "mushrooms", "amount": 4, "unit": "whole"},
            {"item": "tomato", "amount": 1, "unit": "medium"},
            {"item": "whole_wheat_bread", "amount": 2, "unit": "slices"}
        ],
        "cooking_instructions": [
            "Start sausages first - cook slowly turning frequently",
            "Add bacon to pan when sausages are half done",
            "Halve tomato and mushrooms, season and grill",
            "Heat baked beans in small saucepan",
            "Toast bread until golden",
            "Fry eggs to preference (traditionally over easy)",
            "Arrange all components on warmed plate",
            "Serve immediately with tea or coffee"
        ],
        "nutrition_focus": "very_high_protein",
        "cultural_notes": "Traditional British 'fry-up', meant to fuel a full day of work"
    },
    
    "spanish_tortilla": {
        "name": "Spanish Potato Tortilla",
        "meal_type": "breakfast",
        "cuisine": "spanish",
        "cooking_method": "pan_fried",
        "prep_time": 40,
        "difficulty": "hard",
        "equipment": ["non_stick_pan", "large_plate"],
        "tags": ["traditional", "potato_based", "weekend", "skill_required"],
        "base_ingredients": [
            {"item": "potatoes", "amount": 3, "unit": "medium"},
            {"item": "eggs", "amount": 6, "unit": "whole"},
            {"item": "onion", "amount": 1, "unit": "medium"},
            {"item": "olive_oil", "amount": 0.5, "unit": "cup"},
            {"item": "salt", "amount": 1, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Slice potatoes very thinly (1/8 inch)",
            "Slice onion into thin half-moons",
            "Heat olive oil in non-stick pan",
            "Cook potatoes and onions slowly until tender (15 minutes)",
            "Beat eggs in large bowl, season with salt",
            "Drain potato mixture, add to beaten eggs",
            "Let mixture rest 5 minutes",
            "Cook in clean pan, shaking occasionally",
            "Flip using plate when bottom is golden",
            "Cook other side until just set",
            "Serve warm or at room temperature"
        ],
        "nutrition_focus": "eggs_potatoes",
        "cultural_notes": "Spanish national dish, requires patience and technique"
    },
    
    "japanese_tamago_sandwich": {
        "name": "Japanese Egg Salad Sandwich (Tamago Sando)",
        "meal_type": "breakfast",
        "cuisine": "japanese",
        "cooking_method": "assembled",
        "prep_time": 15,
        "difficulty": "easy",
        "equipment": ["pot", "bowl"],
        "tags": ["japanese", "convenience_store_style", "soft", "portable"],
        "base_ingredients": [
            {"item": "white_bread", "amount": 4, "unit": "slices"},
            {"item": "eggs", "amount": 4, "unit": "whole"},
            {"item": "mayonnaise", "amount": 3, "unit": "tbsp"},
            {"item": "butter", "amount": 2, "unit": "tbsp"},
            {"item": "sugar", "amount": 0.5, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Boil eggs for exactly 8 minutes for creamy yolks",
            "Cool eggs in ice water, peel carefully",
            "Mash eggs with fork until just combined",
            "Mix with mayonnaise, softened butter, and sugar",
            "Season lightly with salt and white pepper",
            "Remove crusts from ultra-soft white bread",
            "Spread egg mixture evenly on 2 slices",
            "Top with remaining slices, press gently",
            "Wrap in plastic wrap for 10 minutes",
            "Cut diagonally with sharp knife"
        ],
        "nutrition_focus": "creamy_protein",
        "cultural_notes": "Japanese konbini (convenience store) breakfast staple"
    },
    
    # ========== HEALTHY & MODERN OPTIONS ==========
    
    "acai_bowl": {
        "name": "Antioxidant Acai Bowl",
        "meal_type": "breakfast",
        "cuisine": "health_focused",
        "cooking_method": "blended",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["blender", "bowls"],
        "tags": ["superfood", "antioxidant", "instagram_worthy", "vegan"],
        "base_ingredients": [
            {"item": "acai_puree", "amount": 100, "unit": "g"},
            {"item": "banana", "amount": 1, "unit": "medium"},
            {"item": "blueberries", "amount": 0.5, "unit": "cup"},
            {"item": "granola", "amount": 0.25, "unit": "cup"},
            {"item": "coconut_flakes", "amount": 2, "unit": "tbsp"},
            {"item": "chia_seeds", "amount": 1, "unit": "tbsp"},
            {"item": "honey", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Blend frozen acai with half the banana until thick",
            "Pour into bowl - consistency should be like soft-serve",
            "Slice remaining banana into rounds",
            "Arrange toppings in colorful sections",
            "Add granola for crunch",
            "Sprinkle chia seeds and coconut flakes",
            "Drizzle with honey",
            "Serve immediately with spoon"
        ],
        "nutrition_focus": "antioxidant_superfood",
        "cultural_notes": "Brazilian-inspired health bowl, popular in California"
    },
    
    "green_smoothie_bowl": {
        "name": "Green Goddess Smoothie Bowl",
        "meal_type": "breakfast",
        "cuisine": "health_focused",
        "cooking_method": "blended",
        "prep_time": 8,
        "difficulty": "easy",
        "equipment": ["high_speed_blender"],
        "tags": ["vegan", "green", "nutrient_dense", "detox"],
        "base_ingredients": [
            {"item": "spinach", "amount": 2, "unit": "cups"},
            {"item": "banana", "amount": 1, "unit": "medium"},
            {"item": "mango", "amount": 0.5, "unit": "cup"},
            {"item": "coconut_water", "amount": 0.5, "unit": "cup"},
            {"item": "avocado", "amount": 0.25, "unit": "medium"},
            {"item": "lime", "amount": 1, "unit": "tbsp_juice"},
            {"item": "kiwi", "amount": 1, "unit": "whole"}
        ],
        "cooking_instructions": [
            "Freeze banana chunks overnight",
            "Add spinach and coconut water to blender first",
            "Add frozen banana, mango, and avocado",
            "Blend until completely smooth and creamy",
            "Add lime juice for brightness",
            "Pour into bowl",
            "Top with sliced kiwi in fan pattern",
            "Add other desired toppings like seeds or nuts"
        ],
        "nutrition_focus": "green_vegetables_vitamins",
        "cultural_notes": "Modern health trend, masks vegetable taste with fruit"
    },
    
    "protein_pancakes": {
        "name": "High-Protein Banana Pancakes",
        "meal_type": "breakfast",
        "cuisine": "fitness_focused",
        "cooking_method": "griddle",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["non_stick_pan", "blender"],
        "tags": ["high_protein", "gluten_free", "fitness", "simple"],
        "base_ingredients": [
            {"item": "banana", "amount": 2, "unit": "medium"},
            {"item": "eggs", "amount": 3, "unit": "whole"},
            {"item": "oats", "amount": 0.5, "unit": "cup"},
            {"item": "protein_powder", "amount": 1, "unit": "scoop"},
            {"item": "cinnamon", "amount": 0.5, "unit": "tsp"},
            {"item": "vanilla_extract", "amount": 0.5, "unit": "tsp"}
        ],
        "cooking_instructions": [
            "Blend all ingredients until smooth batter forms",
            "Let batter rest 5 minutes to thicken",
            "Heat non-stick pan over medium-low heat",
            "Pour small pancakes (they're delicate)",
            "Cook until bubbles form and edges set",
            "Flip very carefully - they're more fragile than regular pancakes",
            "Cook until golden brown",
            "Serve with berries or sugar-free syrup",
            "Top with Greek yogurt for extra protein"
        ],
        "nutrition_focus": "very_high_protein",
        "cultural_notes": "Fitness community favorite, naturally gluten-free"
    },
    
    # ========== QUICK & GRAB-AND-GO ==========
    
    "breakfast_muffins": {
        "name": "Blueberry Bran Muffins",
        "meal_type": "breakfast",
        "cuisine": "american",
        "cooking_method": "baked",
        "prep_time": 45,
        "difficulty": "medium",
        "equipment": ["muffin_tin", "oven", "mixing_bowls"],
        "tags": ["meal_prep", "portable", "fiber_rich", "batch_cooking"],
        "base_ingredients": [
            {"item": "bran_cereal", "amount": 1, "unit": "cup"},
            {"item": "milk", "amount": 1, "unit": "cup"},
            {"item": "flour", "amount": 1, "unit": "cup"},
            {"item": "brown_sugar", "amount": 0.5, "unit": "cup"},
            {"item": "eggs", "amount": 1, "unit": "whole"},
            {"item": "vegetable_oil", "amount": 0.25, "unit": "cup"},
            {"item": "blueberries", "amount": 0.75, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Preheat oven to 400°F (200°C)",
            "Soak bran cereal in milk for 10 minutes",
            "Mix flour, sugar, baking powder, and salt",
            "Beat egg with oil, add to bran mixture",
            "Combine wet and dry ingredients until just mixed",
            "Fold in blueberries gently",
            "Fill muffin cups 2/3 full",
            "Bake 20-25 minutes until golden",
            "Cool in pan 5 minutes before removing"
        ],
        "nutrition_focus": "fiber_antioxidants",
        "cultural_notes": "Perfect for meal prep, freeze well for busy mornings"
    },
    
    "breakfast_burrito_wrap": {
        "name": "Make-Ahead Breakfast Burritos",
        "meal_type": "breakfast",
        "cuisine": "mexican_american",
        "cooking_method": "assembled",
        "prep_time": 20,
        "difficulty": "easy",
        "equipment": ["large_pan", "foil"],
        "tags": ["meal_prep", "freezer_friendly", "portable", "customizable"],
        "base_ingredients": [
            {"item": "flour_tortillas", "amount": 4, "unit": "large"},
            {"item": "scrambled_eggs", "amount": 6, "unit": "whole"},
            {"item": "breakfast_sausage", "amount": 0.5, "unit": "lb"},
            {"item": "hash_browns", "amount": 2, "unit": "cups"},
            {"item": "cheddar_cheese", "amount": 1, "unit": "cup"},
            {"item": "salsa", "amount": 0.5, "unit": "cup"}
        ],
        "cooking_instructions": [
            "Cook breakfast sausage and crumble",
            "Cook hash browns until crispy",
            "Scramble eggs until just set",
            "Warm tortillas to make flexible",
            "Layer ingredients in center of each tortilla",
            "Add cheese and salsa",
            "Roll tightly, tucking in sides",
            "Wrap individually in foil",
            "Freeze for up to 3 months",
            "Reheat from frozen in microwave 2-3 minutes"
        ],
        "nutrition_focus": "portable_protein",
        "cultural_notes": "Perfect for busy families, customizable for different tastes"
    },
    
    # ========== SPECIAL DIET OPTIONS ==========
    
    "keto_breakfast_bowl": {
        "name": "Keto Avocado Breakfast Bowl",
        "meal_type": "breakfast",
        "cuisine": "keto",
        "cooking_method": "assembled",
        "prep_time": 10,
        "difficulty": "easy",
        "equipment": ["bowl", "pan"],
        "tags": ["keto", "low_carb", "high_fat", "quick"],
        "base_ingredients": [
            {"item": "avocado", "amount": 1, "unit": "large"},
            {"item": "eggs", "amount": 2, "unit": "whole"},
            {"item": "bacon", "amount": 2, "unit": "strips"},
            {"item": "cheddar_cheese", "amount": 0.25, "unit": "cup"},
            {"item": "sour_cream", "amount": 2, "unit": "tbsp"},
            {"item": "chives", "amount": 1, "unit": "tbsp"}
        ],
        "cooking_instructions": [
            "Cook bacon until crispy, chop",
            "Fry eggs to desired doneness",
            "Halve avocado, remove pit",
            "Scoop avocado flesh into bowl, mash lightly",
            "Top with fried eggs",
            "Add bacon bits and shredded cheese",
            "Dollop sour cream on top",
            "Garnish with chopped chives",
            "Season with salt and pepper"
        ],
        "nutrition_focus": "very_high_fat_low_carb",
        "cultural_notes": "Ketogenic diet staple, very satisfying"
    }
}
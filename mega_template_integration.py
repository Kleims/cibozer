# mega_template_integration.py - Integrate all expanded meal templates
"""
Master integration file that combines all the expanded meal templates
into a comprehensive meal planning system with hundreds of options.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.getcwd())

# Import all template collections from consolidated location
try:
    from app.data.meal_templates import (
        ENHANCED_MEAL_TEMPLATES,
        ADDITIONAL_MEAL_TEMPLATES,
        EXPANDED_DIET_MAPPING,
        SIMPLE_EVERYDAY_MEALS,
        BREAKFAST_EXPANSION_TEMPLATES,
        LUNCH_EXPANSION_TEMPLATES,
        DINNER_EXPANSION_TEMPLATES,
        SNACK_AND_DESSERT_TEMPLATES,
        PALEO_MEAL_TEMPLATES,
        MEGA_MEAL_TEMPLATES as CONSOLIDATED_MEGA_TEMPLATES
    )
except ImportError as e:
    print(f"Warning: Could not import all template collections: {e}")
    # Set empty defaults
    ENHANCED_MEAL_TEMPLATES = {}
    ADDITIONAL_MEAL_TEMPLATES = {}
    SIMPLE_EVERYDAY_MEALS = {}
    BREAKFAST_EXPANSION_TEMPLATES = {}
    LUNCH_EXPANSION_TEMPLATES = {}
    DINNER_EXPANSION_TEMPLATES = {}
    SNACK_AND_DESSERT_TEMPLATES = {}
    PALEO_MEAL_TEMPLATES = {}
    EXPANDED_DIET_MAPPING = {}
    CONSOLIDATED_MEGA_TEMPLATES = {}


# ========== MASTER TEMPLATE COLLECTION ==========

# Use the pre-consolidated collection from app.data.meal_templates
# This avoids duplication and ensures consistency
MEGA_MEAL_TEMPLATES = CONSOLIDATED_MEGA_TEMPLATES if CONSOLIDATED_MEGA_TEMPLATES else {
    **ENHANCED_MEAL_TEMPLATES,        # Original enhanced templates
    **ADDITIONAL_MEAL_TEMPLATES,      # Additional variety templates
    **SIMPLE_EVERYDAY_MEALS,          # Simple everyday meals
    **BREAKFAST_EXPANSION_TEMPLATES,  # Massive breakfast expansion
    **LUNCH_EXPANSION_TEMPLATES,      # Comprehensive lunch options
    **DINNER_EXPANSION_TEMPLATES,     # Extensive dinner collection
    **SNACK_AND_DESSERT_TEMPLATES,    # Snacks and light desserts
    **PALEO_MEAL_TEMPLATES            # Comprehensive Paleo diet templates
}

# ========== ENHANCED DIET MAPPING WITH ALL OPTIONS ==========

MEGA_DIET_MAPPING = {
    "standard": {
        "breakfast": [
            # Simple options
            "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter",
            # Classic options
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait",
            # Expanded options
            "buttermilk_pancakes", "eggs_benedict", "breakfast_hash", "breakfast_muffins",
            "breakfast_burrito_wrap", "overnight_oats", "breakfast_burrito", "chia_pudding",
            "power_smoothie_bowl", "protein_pancakes"
        ],
        "lunch": [
            # Simple options
            "grilled_chicken_salad", "ham_and_cheese_sandwich", "chicken_soup_simple",
            # International options
            "vietnamese_pho_bowl", "thai_larb_salad", "indian_curry_bowl", "mexican_pozole",
            # Salad and bowl options
            "power_grain_bowl", "cobb_salad", "caesar_salad_deluxe", "greek_quinoa_bowl",
            "korean_bibimbap_bowl", "asian_lettuce_wraps", "mediterranean_wrap", "lentil_soup", 
            "poke_bowl", "italian_caprese_sandwich",
            # Soup and pasta
            "tomato_soup_grilled_cheese", "french_onion_soup", "carbonara", "pad_thai"
        ],
        "dinner": [
            # American comfort
            "meatloaf_and_mashed_potatoes", "fried_chicken_dinner", "pot_roast",
            "grilled_chicken_and_vegetables", "baked_fish_with_rice", "spaghetti_with_meat_sauce", 
            "beef_and_potato_skillet",
            # International mains
            "chicken_parmigiana", "osso_buco", "general_tsos_chicken", "beef_and_broccoli",
            "teriyaki_salmon", "chicken_enchiladas", "carne_asada", "shepherd_pie", 
            "beef_stroganoff",
            # Original enhanced
            "mediterranean_baked_salmon", "italian_pasta_primavera", "healthy_turkey_meatballs",
            "stuffed_bell_peppers", "japanese_teriyaki_bowl", "thai_style_stir_fry"
        ],
        "snack": [
            # Simple options
            "apple_with_peanut_butter", "cheese_and_crackers",
            # Healthy protein
            "greek_yogurt_parfait_snack", "protein_smoothie", "hard_boiled_egg_snack",
            # Savory options
            "homemade_popcorn", "stuffed_mushrooms", "loaded_sweet_potato_skins",
            # International
            "japanese_onigiri", "mexican_elote_cups", "middle_eastern_muhammara",
            # Original options
            "energy_balls", "mediterranean_hummus_plate", "apple_cinnamon_chips", 
            "trail_mix_homemade"
        ],
        "dessert": [
            # Light desserts
            "chocolate_avocado_mousse", "fruit_and_nut_bars", "berry_yogurt_popsicles",
            # Party options
            "bacon_wrapped_scallops"
        ]
    },
    
    "vegetarian": {
        "breakfast": [
            # Simple vegetarian
            "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter",
            # Enhanced vegetarian
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait", 
            "mediterranean_shakshuka", "overnight_oats", "breakfast_burrito", "chia_pudding",
            # Expanded vegetarian
            "buttermilk_pancakes", "eggs_benedict", "breakfast_hash", "french_croissant_breakfast",
            "power_smoothie_bowl", "protein_pancakes", "green_smoothie_bowl", "acai_bowl"
        ],
        "lunch": [
            # Vegetarian international
            "indian_curry_bowl", "power_grain_bowl", "caesar_salad_deluxe", 
            "greek_quinoa_bowl", "korean_bibimbap_bowl", "mediterranean_wrap", "lentil_soup",
            "italian_caprese_sandwich", "tomato_soup_grilled_cheese", "carbonara",
            # Simple vegetarian lunch
            "ham_and_cheese_sandwich"  # Can substitute veggie meat
        ],
        "dinner": [
            # Vegetarian mains
            "shepherd_pie", "italian_pasta_primavera", "thai_style_stir_fry", "stuffed_bell_peppers",
            "mexican_black_bean_enchiladas", "indian_dal", "chicken_parmigiana"  # Can use eggplant
        ],
        "snack": [
            # All vegetarian-friendly snacks
            "greek_yogurt_parfait_snack", "hard_boiled_egg_snack", "homemade_popcorn",
            "stuffed_mushrooms", "loaded_sweet_potato_skins", "japanese_onigiri",
            "mexican_elote_cups", "middle_eastern_muhammara", "apple_with_peanut_butter", 
            "cheese_and_crackers", "energy_balls", "mediterranean_hummus_plate"
        ]
    },
    
    "vegan": {
        "breakfast": [
            # Vegan options
            "basic_oatmeal", "toast_with_peanut_butter", "tofu_scramble_supreme", 
            "power_smoothie_bowl", "avocado_toast_deluxe", "overnight_oats", "chia_pudding",
            "green_smoothie_bowl", "acai_bowl", "protein_pancakes"  # With plant protein
        ],
        "lunch": [
            # Vegan lunch
            "indian_curry_bowl", "power_grain_bowl", "black_bean_quinoa_burrito_bowl", 
            "lentil_soup", "mediterranean_wrap", "thai_larb_salad", "vietnamese_pho_bowl"  # Veggie broth
        ],
        "dinner": [
            # Vegan dinner
            "thai_style_stir_fry", "indian_dal", "mexican_black_bean_enchiladas",
            "stuffed_bell_peppers"  # Without meat
        ],
        "snack": [
            # Vegan snacks
            "homemade_popcorn", "loaded_sweet_potato_skins", "japanese_onigiri",
            "mexican_elote_cups", "middle_eastern_muhammara", "apple_with_peanut_butter",
            "energy_balls", "mediterranean_hummus_plate", "chocolate_avocado_mousse",
            "fruit_and_nut_bars"
        ]
    },
    
    "mediterranean": {
        "breakfast": [
            "mediterranean_shakshuka", "greek_yogurt_parfait", "avocado_toast_deluxe",
            "french_croissant_breakfast"
        ],
        "lunch": [
            "greek_quinoa_bowl", "italian_caprese_sandwich", "mediterranean_wrap", 
            "lentil_soup", "caesar_salad_deluxe", "french_onion_soup"
        ],
        "dinner": [
            "mediterranean_baked_salmon", "italian_pasta_primavera", "chicken_parmigiana",
            "osso_buco"
        ],
        "snack": [
            "mediterranean_hummus_plate", "stuffed_mushrooms", "middle_eastern_muhammara"
        ]
    },
    
    "pescatarian": {
        "breakfast": [
            "classic_scrambled_eggs", "avocado_toast_deluxe", "greek_yogurt_parfait",
            "overnight_oats", "breakfast_burrito", "basic_oatmeal", "scrambled_eggs_plain", 
            "toast_with_peanut_butter", "eggs_benedict", "power_smoothie_bowl"
        ],
        "lunch": [
            "vietnamese_pho_bowl", "thai_larb_salad", "greek_quinoa_bowl", "italian_caprese_sandwich", 
            "poke_bowl", "mediterranean_wrap", "lentil_soup", "cobb_salad", "caesar_salad_deluxe"
        ],
        "dinner": [
            "mediterranean_baked_salmon", "japanese_teriyaki_bowl", "italian_pasta_primavera",
            "baked_fish_with_rice", "teriyaki_salmon"
        ],
        "snack": [
            "greek_yogurt_parfait_snack", "hard_boiled_egg_snack", "japanese_onigiri",
            "apple_with_peanut_butter", "cheese_and_crackers", "energy_balls"
        ]
    },
    
    "keto": {
        "breakfast": [
            "classic_scrambled_eggs", "keto_breakfast_bowl", "eggs_benedict",  # No muffin
            "scrambled_eggs_plain"
        ],
        "lunch": [
            "cobb_salad", "caesar_salad_deluxe", "thai_larb_salad"  # No rice
        ],
        "dinner": [
            "teriyaki_salmon", "beef_and_broccoli", "carne_asada", "pot_roast"
        ],
        "snack": [
            "hard_boiled_egg_snack", "bacon_wrapped_scallops", "cheese_and_crackers"
        ]
    },
    
    "paleo": {
        "breakfast": [
            "paleo_eggs_with_vegetables", "paleo_sweet_potato_hash", "paleo_smoothie_bowl"
        ],
        "lunch": [
            "paleo_grilled_chicken_salad", "paleo_salmon_vegetable_bowl", "paleo_beef_lettuce_wraps"
        ],
        "dinner": [
            "paleo_ribeye_asparagus", "paleo_herb_crusted_lamb", "paleo_coconut_curry_chicken"
        ],
        "snack": [
            "paleo_almond_energy_balls", "paleo_veggie_chips"
        ]
    }
}

# ========== CUISINE CATEGORIZATION ==========

CUISINE_CATEGORIES = {
    "american": [
        "buttermilk_pancakes", "eggs_benedict", "breakfast_hash", "meatloaf_and_mashed_potatoes",
        "fried_chicken_dinner", "pot_roast", "cobb_salad", "tomato_soup_grilled_cheese",
        "loaded_sweet_potato_skins", "homemade_popcorn", "classic_scrambled_eggs",
        "grilled_chicken_and_vegetables", "ham_and_cheese_sandwich"
    ],
    "italian": [
        "chicken_parmigiana", "osso_buco", "carbonara", "caesar_salad_deluxe",
        "stuffed_mushrooms", "italian_pasta_primavera", "italian_caprese_sandwich"
    ],
    "asian": [
        "vietnamese_pho_bowl", "thai_larb_salad", "general_tsos_chicken", "beef_and_broccoli",
        "teriyaki_salmon", "pad_thai", "japanese_onigiri", "korean_bibimbap_bowl",
        "japanese_teriyaki_bowl", "thai_style_stir_fry", "japanese_tamago_sandwich"
    ],
    "mexican": [
        "chicken_enchiladas", "carne_asada", "mexican_pozole", "mexican_elote_cups",
        "breakfast_burrito", "mexican_black_bean_enchiladas", "black_bean_quinoa_burrito_bowl"
    ],
    "mediterranean": [
        "mediterranean_shakshuka", "greek_quinoa_bowl", "mediterranean_wrap",
        "mediterranean_baked_salmon", "middle_eastern_muhammara", "mediterranean_hummus_plate"
    ],
    "simple": [
        "basic_oatmeal", "scrambled_eggs_plain", "toast_with_peanut_butter",
        "grilled_chicken_salad", "chicken_soup_simple", "beef_and_potato_skillet",
        "spaghetti_with_meat_sauce", "baked_fish_with_rice"
    ]
}

# ========== UTILITY FUNCTIONS ==========

def get_all_mega_templates():
    """Get all meal templates from the mega collection."""
    return MEGA_MEAL_TEMPLATES

def get_mega_diet_options(diet_type, meal_type):
    """Get meal options for diet and meal type from mega collection."""
    return MEGA_DIET_MAPPING.get(diet_type, {}).get(meal_type, [])

def count_mega_templates():
    """Count total templates by category."""
    counts = {
        "total": len(MEGA_MEAL_TEMPLATES),
        "by_meal_type": {},
        "by_cuisine": {},
        "by_diet": {}
    }
    
    # Count by meal type
    for template_data in MEGA_MEAL_TEMPLATES.values():
        meal_type = template_data.get('meal_type', 'unknown')
        counts['by_meal_type'][meal_type] = counts['by_meal_type'].get(meal_type, 0) + 1
    
    # Count by cuisine
    for template_data in MEGA_MEAL_TEMPLATES.values():
        cuisine = template_data.get('cuisine', 'unknown')
        counts['by_cuisine'][cuisine] = counts['by_cuisine'].get(cuisine, 0) + 1
    
    # Count by diet availability
    for diet_type, meals in MEGA_DIET_MAPPING.items():
        total_diet_options = sum(len(meal_list) for meal_list in meals.values())
        counts['by_diet'][diet_type] = total_diet_options
    
    return counts

def get_template_by_id(template_id):
    """Get template by ID from mega collection."""
    return MEGA_MEAL_TEMPLATES.get(template_id, {})

def search_templates_by_tag(tag):
    """Search templates by tag."""
    matching_templates = {}
    
    for template_id, template_data in MEGA_MEAL_TEMPLATES.items():
        tags = template_data.get('tags', [])
        if tag in tags:
            matching_templates[template_id] = template_data
    
    return matching_templates

def get_templates_by_prep_time(max_minutes):
    """Get templates under specified prep time."""
    quick_templates = {}
    
    for template_id, template_data in MEGA_MEAL_TEMPLATES.items():
        prep_time = template_data.get('prep_time', 999)
        if prep_time <= max_minutes:
            quick_templates[template_id] = template_data
    
    return quick_templates

def get_templates_by_difficulty(difficulty_level):
    """Get templates by difficulty level."""
    filtered_templates = {}
    
    for template_id, template_data in MEGA_MEAL_TEMPLATES.items():
        if template_data.get('difficulty', 'medium') == difficulty_level:
            filtered_templates[template_id] = template_data
    
    return filtered_templates

def get_comprehensive_stats():
    """Get comprehensive statistics about the mega template collection."""
    
    stats = count_mega_templates()
    
    # Add detailed breakdowns
    stats['difficulty_distribution'] = {}
    stats['prep_time_distribution'] = {"under_15": 0, "15_30": 0, "30_60": 0, "over_60": 0}
    stats['cuisine_diversity'] = len(stats['by_cuisine'])
    
    for template_data in MEGA_MEAL_TEMPLATES.values():
        # Difficulty distribution
        difficulty = template_data.get('difficulty', 'medium')
        stats['difficulty_distribution'][difficulty] = stats['difficulty_distribution'].get(difficulty, 0) + 1
        
        # Prep time distribution
        prep_time = template_data.get('prep_time', 30)
        if prep_time < 15:
            stats['prep_time_distribution']['under_15'] += 1
        elif prep_time <= 30:
            stats['prep_time_distribution']['15_30'] += 1
        elif prep_time <= 60:
            stats['prep_time_distribution']['30_60'] += 1
        else:
            stats['prep_time_distribution']['over_60'] += 1
    
    return stats

# Export main collections for use in other modules
__all__ = [
    'MEGA_MEAL_TEMPLATES',
    'MEGA_DIET_MAPPING',
    'CUISINE_CATEGORIES',
    'get_all_mega_templates',
    'get_mega_diet_options',
    'count_mega_templates',
    'get_template_by_id',
    'search_templates_by_tag',
    'get_templates_by_prep_time',
    'get_templates_by_difficulty',
    'get_comprehensive_stats'
]
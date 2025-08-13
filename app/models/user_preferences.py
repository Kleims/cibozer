"""
Enhanced User Preferences Model for Conversion Optimization
Comprehensive preference tracking with behavioral analytics
"""

from datetime import datetime, timezone
from app.extensions import db
import json


class UserPreferences(db.Model):
    """Enhanced user preferences model with conversion tracking"""
    
    __tablename__ = "user_preferences"
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)
    
    # Basic preferences
    preferred_diet_type = db.Column(db.String(50), default="standard")
    target_calories = db.Column(db.Integer, default=2000)
    meals_per_day = db.Column(db.Integer, default=3)
    
    # Dietary restrictions & allergies
    dietary_restrictions = db.Column(db.JSON, default=list)  # ["vegetarian", "gluten_free", etc.]
    allergies = db.Column(db.JSON, default=list)  # ["nuts", "dairy", etc.]
    dislikes = db.Column(db.JSON, default=list)  # Ingredients user dislikes
    favorites = db.Column(db.JSON, default=list)  # Preferred ingredients
    
    # Cooking preferences
    max_prep_time = db.Column(db.Integer)  # Minutes
    cooking_skill_level = db.Column(db.String(20), default="beginner")  # beginner, intermediate, advanced
    available_equipment = db.Column(db.JSON, default=list)  # Kitchen equipment
    
    # Lifestyle & goals
    health_goals = db.Column(db.JSON, default=list)  # ["weight_loss", "muscle_gain", etc.]
    lifestyle = db.Column(db.String(30))  # "busy_professional", "family", "student", etc.
    budget_level = db.Column(db.String(20), default="moderate")  # low, moderate, high
    
    # Advanced preferences (conversion-focused)
    preferred_cuisines = db.Column(db.JSON, default=list)  # Cultural preferences
    meal_variety_preference = db.Column(db.String(20), default="medium")  # low, medium, high
    comfort_vs_adventurous = db.Column(db.Float, default=0.5)  # 0=adventurous, 1=comfort
    
    # Family & household
    household_size = db.Column(db.Integer, default=1)
    cooking_for_family = db.Column(db.Boolean, default=False)
    family_dietary_needs = db.Column(db.JSON, default=list)  # Special family requirements
    
    # Conversion optimization data
    onboarding_completed = db.Column(db.Boolean, default=False)
    onboarding_completion_date = db.Column(db.DateTime)
    preferences_last_updated = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    feature_discovery_stage = db.Column(db.String(30), default="new")  # new, basic, intermediate, advanced
    
    # Behavioral tracking for personalization
    engagement_score = db.Column(db.Float, default=0.0)  # 0-100 based on activity
    conversion_likelihood = db.Column(db.Float, default=0.5)  # ML-predicted conversion probability
    preferred_contact_time = db.Column(db.String(20))  # For email campaigns
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), 
                          onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    user = db.relationship("User", backref="preferences")
    
    def to_dict(self):
        """Convert preferences to dictionary for API responses"""
        return {
            "diet_type": self.preferred_diet_type,
            "target_calories": self.target_calories,
            "meals_per_day": self.meals_per_day,
            "dietary_restrictions": self.dietary_restrictions or [],
            "allergies": self.allergies or [],
            "dislikes": self.dislikes or [],
            "favorites": self.favorites or [],
            "max_prep_time": self.max_prep_time,
            "cooking_skill": self.cooking_skill_level,
            "available_equipment": self.available_equipment or [],
            "health_goals": self.health_goals or [],
            "lifestyle": self.lifestyle,
            "budget_level": self.budget_level,
            "preferred_cuisines": self.preferred_cuisines or [],
            "variety_preference": self.meal_variety_preference,
            "comfort_vs_adventurous": self.comfort_vs_adventurous,
            "household_size": self.household_size,
            "cooking_for_family": self.cooking_for_family,
            "onboarding_completed": self.onboarding_completed,
            "feature_stage": self.feature_discovery_stage
        }
    
    def update_from_dict(self, data):
        """Update preferences from dictionary"""
        # Map API fields to model fields
        field_mapping = {
            "diet_type": "preferred_diet_type",
            "target_calories": "target_calories",
            "meals_per_day": "meals_per_day",
            "dietary_restrictions": "dietary_restrictions",
            "allergies": "allergies",
            "dislikes": "dislikes",
            "favorites": "favorites",
            "max_prep_time": "max_prep_time",
            "cooking_skill": "cooking_skill_level",
            "available_equipment": "available_equipment",
            "health_goals": "health_goals",
            "lifestyle": "lifestyle",
            "budget_level": "budget_level",
            "preferred_cuisines": "preferred_cuisines",
            "variety_preference": "meal_variety_preference",
            "comfort_vs_adventurous": "comfort_vs_adventurous",
            "household_size": "household_size",
            "cooking_for_family": "cooking_for_family"
        }
        
        for api_field, model_field in field_mapping.items():
            if api_field in data:
                setattr(self, model_field, data[api_field])
        
        self.preferences_last_updated = datetime.now(timezone.utc)
    
    def calculate_conversion_score(self):
        """Calculate conversion likelihood based on preferences completion"""
        score = 0.0
        max_score = 100.0
        
        # Basic info completion (30 points)
        if self.preferred_diet_type and self.preferred_diet_type != "standard":
            score += 10
        if self.target_calories and self.target_calories != 2000:
            score += 10
        if self.max_prep_time:
            score += 10
        
        # Advanced preferences (40 points)
        if self.dietary_restrictions:
            score += 10
        if self.allergies or self.dislikes:
            score += 10
        if self.health_goals:
            score += 10
        if self.preferred_cuisines:
            score += 10
        
        # Lifestyle info (30 points)
        if self.lifestyle:
            score += 15
        if self.household_size and self.household_size > 1:
            score += 15
        
        self.conversion_likelihood = min(score / max_score, 1.0)
        return self.conversion_likelihood
    
    def get_personalization_tags(self):
        """Get tags for personalized content and recommendations"""
        tags = []
        
        # Diet-based tags
        if self.preferred_diet_type in ["vegetarian", "vegan"]:
            tags.append("plant_based")
        if "keto" in self.preferred_diet_type.lower():
            tags.append("low_carb")
        if "paleo" in self.preferred_diet_type.lower():
            tags.append("whole_foods")
        
        # Lifestyle tags
        if self.lifestyle == "busy_professional":
            tags.extend(["time_conscious", "meal_prep"])
        elif self.lifestyle == "family":
            tags.extend(["family_friendly", "batch_cooking"])
        elif self.lifestyle == "student":
            tags.extend(["budget_conscious", "quick_meals"])
        
        # Cooking skill tags
        if self.cooking_skill_level == "beginner":
            tags.extend(["simple_recipes", "basic_techniques"])
        elif self.cooking_skill_level == "advanced":
            tags.extend(["complex_recipes", "gourmet"])
        
        # Health goal tags
        if "weight_loss" in (self.health_goals or []):
            tags.extend(["calorie_conscious", "portion_control"])
        if "muscle_gain" in (self.health_goals or []):
            tags.extend(["high_protein", "post_workout"])
        
        return list(set(tags))  # Remove duplicates
    
    def __repr__(self):
        return f"<UserPreferences {self.user_id}>"


class OnboardingProgress(db.Model):
    """Track user onboarding progress for conversion optimization"""
    
    __tablename__ = "onboarding_progress"
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)
    
    # Onboarding steps completion
    welcome_seen = db.Column(db.Boolean, default=False)
    preferences_collected = db.Column(db.Boolean, default=False)
    first_meal_plan_generated = db.Column(db.Boolean, default=False)
    features_toured = db.Column(db.Boolean, default=False)
    upgrade_prompt_shown = db.Column(db.Boolean, default=False)
    
    # Conversion optimization tracking
    current_step = db.Column(db.String(50), default="welcome")
    steps_completed = db.Column(db.Integer, default=0)
    total_steps = db.Column(db.Integer, default=5)
    completion_percentage = db.Column(db.Float, default=0.0)
    
    # Timing data for optimization
    onboarding_started_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    last_step_completed_at = db.Column(db.DateTime)
    estimated_completion_time = db.Column(db.Integer)  # Minutes
    
    # Drop-off analysis
    dropped_off_at_step = db.Column(db.String(50))
    dropout_reason = db.Column(db.String(100))
    re_engagement_attempts = db.Column(db.Integer, default=0)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                          onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    user = db.relationship("User", backref="onboarding_progress")
    
    def mark_step_complete(self, step_name):
        """Mark an onboarding step as complete"""
        setattr(self, step_name, True)
        self.steps_completed += 1
        self.last_step_completed_at = datetime.now(timezone.utc)
        self.completion_percentage = (self.steps_completed / self.total_steps) * 100
        
        # Update current step to next step
        step_order = ["welcome_seen", "preferences_collected", "first_meal_plan_generated", 
                     "features_toured", "upgrade_prompt_shown"]
        
        if step_name in step_order:
            current_index = step_order.index(step_name)
            if current_index + 1 < len(step_order):
                self.current_step = step_order[current_index + 1]
            else:
                self.current_step = "completed"
    
    def is_completed(self):
        """Check if onboarding is fully completed"""
        return (self.welcome_seen and self.preferences_collected and 
                self.first_meal_plan_generated and self.features_toured)
    
    def get_next_step(self):
        """Get the next onboarding step to show user"""
        if not self.welcome_seen:
            return "welcome"
        elif not self.preferences_collected:
            return "preferences"
        elif not self.first_meal_plan_generated:
            return "first_meal_plan"
        elif not self.features_toured:
            return "features_tour"
        elif not self.upgrade_prompt_shown:
            return "upgrade_prompt"
        else:
            return "completed"
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            "current_step": self.current_step,
            "steps_completed": self.steps_completed,
            "total_steps": self.total_steps,
            "completion_percentage": self.completion_percentage,
            "is_completed": self.is_completed(),
            "next_step": self.get_next_step(),
            "step_status": {
                "welcome": self.welcome_seen,
                "preferences": self.preferences_collected,
                "first_meal_plan": self.first_meal_plan_generated,
                "features_tour": self.features_toured,
                "upgrade_prompt": self.upgrade_prompt_shown
            }
        }
    
    def __repr__(self):
        return f"<OnboardingProgress {self.user_id} - {self.completion_percentage}%>"
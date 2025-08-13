"""
Conversion-Optimized Onboarding Routes
Enhanced user journey with conversion tracking and personalization
"""

import logging
from datetime import datetime, timezone
from flask import Blueprint, jsonify, request, render_template, redirect, url_for, session
from flask_login import login_required, current_user

from app.extensions import db
from app.models import User, UserPreferences, OnboardingProgress, UsageLog

logger = logging.getLogger(__name__)

onboarding_bp = Blueprint("onboarding", __name__, url_prefix="/onboarding")


def track_onboarding_event(user_id, event_type, step_name=None, metadata=None):
    """Track onboarding events for conversion optimization"""
    try:
        usage_log = UsageLog(
            user_id=user_id,
            action=f"onboarding_{event_type}",
            resource_type="onboarding",
            metadata={
                "step": step_name,
                **(metadata or {})
            }
        )
        db.session.add(usage_log)
        db.session.commit()
    except Exception as e:
        logger.error(f"Failed to track onboarding event: {e}")


@onboarding_bp.route("/")
@login_required
def index():
    """Main onboarding page with conversion optimization"""
    # Get or create onboarding progress
    progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
    if not progress:
        progress = OnboardingProgress(user_id=current_user.id)
        db.session.add(progress)
        db.session.commit()
    
    # Track onboarding start
    track_onboarding_event(current_user.id, "started", "welcome")
    
    # Get user preferences if they exist
    preferences = UserPreferences.query.filter_by(user_id=current_user.id).first()
    
    return render_template("onboarding/index.html", 
                         progress=progress.to_dict(),
                         user=current_user,
                         preferences=preferences)


@onboarding_bp.route("/api/progress")
@login_required
def get_progress():
    """Get current onboarding progress"""
    progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
    if not progress:
        progress = OnboardingProgress(user_id=current_user.id)
        db.session.add(progress)
        db.session.commit()
    
    return jsonify(progress.to_dict())


@onboarding_bp.route("/api/step/<step_name>", methods=["POST"])
@login_required
def complete_step(step_name):
    """Mark an onboarding step as complete"""
    try:
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        if not progress:
            progress = OnboardingProgress(user_id=current_user.id)
            db.session.add(progress)
        
        # Mark step as complete
        if step_name == "welcome":
            progress.mark_step_complete("welcome_seen")
        elif step_name == "preferences":
            progress.mark_step_complete("preferences_collected")
        elif step_name == "first_meal_plan":
            progress.mark_step_complete("first_meal_plan_generated")
        elif step_name == "features_tour":
            progress.mark_step_complete("features_toured")
        elif step_name == "upgrade_prompt":
            progress.mark_step_complete("upgrade_prompt_shown")
        
        db.session.commit()
        
        # Track completion
        track_onboarding_event(current_user.id, "step_completed", step_name, {
            "completion_percentage": progress.completion_percentage,
            "total_time_minutes": (datetime.now(timezone.utc) - progress.onboarding_started_at).total_seconds() / 60
        })
        
        return jsonify({
            "success": True,
            "progress": progress.to_dict(),
            "next_step": progress.get_next_step()
        })
    
    except Exception as e:
        logger.error(f"Error completing onboarding step {step_name}: {e}")
        return jsonify({"error": "Failed to update progress"}), 500


@onboarding_bp.route("/api/preferences", methods=["POST"])
@login_required
def save_preferences():
    """Save user preferences during onboarding"""
    try:
        data = request.get_json()
        
        # Get or create user preferences
        preferences = UserPreferences.query.filter_by(user_id=current_user.id).first()
        if not preferences:
            preferences = UserPreferences(user_id=current_user.id)
            db.session.add(preferences)
        
        # Update preferences from onboarding data
        preferences.update_from_dict(data)
        preferences.onboarding_completed = True
        preferences.onboarding_completion_date = datetime.now(timezone.utc)
        
        # Calculate conversion score
        conversion_score = preferences.calculate_conversion_score()
        
        db.session.commit()
        
        # Mark preferences step as complete
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        if progress:
            progress.mark_step_complete("preferences_collected")
            db.session.commit()
        
        # Track preferences completion
        track_onboarding_event(current_user.id, "preferences_saved", "preferences", {
            "diet_type": preferences.preferred_diet_type,
            "has_restrictions": len(preferences.dietary_restrictions or []) > 0,
            "has_allergies": len(preferences.allergies or []) > 0,
            "conversion_score": conversion_score,
            "personalization_tags": preferences.get_personalization_tags()
        })
        
        return jsonify({
            "success": True,
            "preferences": preferences.to_dict(),
            "conversion_score": conversion_score,
            "personalization_tags": preferences.get_personalization_tags()
        })
    
    except Exception as e:
        logger.error(f"Error saving preferences: {e}")
        return jsonify({"error": "Failed to save preferences"}), 500


@onboarding_bp.route("/api/generate-sample-plan", methods=["POST"])
@login_required
def generate_sample_plan():
    """Generate a sample meal plan during onboarding (no credit cost)"""
    try:
        # Get user preferences
        preferences = UserPreferences.query.filter_by(user_id=current_user.id).first()
        
        # Use default values if no preferences set
        target_calories = preferences.target_calories if preferences else 2000
        diet_type = preferences.preferred_diet_type if preferences else "standard"
        
        # Import meal optimizer
        from app.services.enhanced_meal_optimizer import EnhancedMealOptimizer
        optimizer = EnhancedMealOptimizer()
        
        # Generate sample meal plan (1 day only for onboarding)
        meal_plan = optimizer.generate_meal_plan(
            target_calories=target_calories,
            diet_type=diet_type,
            meals_per_day=3,
            days=1,
            restrictions=preferences.dietary_restrictions if preferences else [],
            is_sample=True  # Flag to indicate this is a sample
        )
        
        # Mark first meal plan step as complete
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        if progress:
            progress.mark_step_complete("first_meal_plan_generated")
            db.session.commit()
        
        # Track sample generation (no credit deduction)
        track_onboarding_event(current_user.id, "sample_plan_generated", "first_meal_plan", {
            "calories": target_calories,
            "diet_type": diet_type,
            "is_sample": True
        })
        
        return jsonify({
            "success": True,
            "meal_plan": meal_plan,
            "is_sample": True,
            "message": "Here's a preview of what Cibozer can create for you!"
        })
    
    except Exception as e:
        logger.error(f"Error generating sample meal plan: {e}")
        return jsonify({"error": "Failed to generate sample plan"}), 500


@onboarding_bp.route("/api/skip-step", methods=["POST"])
@login_required
def skip_step():
    """Allow users to skip onboarding steps"""
    try:
        data = request.get_json()
        step_name = data.get("step")
        reason = data.get("reason", "user_choice")
        
        # Track step skip for optimization
        track_onboarding_event(current_user.id, "step_skipped", step_name, {
            "reason": reason
        })
        
        # Update progress to next step
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        if progress:
            # Mark as completed but track that it was skipped
            if step_name == "preferences":
                progress.mark_step_complete("preferences_collected")
            elif step_name == "features_tour":
                progress.mark_step_complete("features_toured")
            
            db.session.commit()
        
        return jsonify({
            "success": True,
            "message": "Step skipped successfully",
            "next_step": progress.get_next_step() if progress else "completed"
        })
    
    except Exception as e:
        logger.error(f"Error skipping step: {e}")
        return jsonify({"error": "Failed to skip step"}), 500


@onboarding_bp.route("/api/conversion-prompt", methods=["POST"])
@login_required
def show_conversion_prompt():
    """Show personalized upgrade prompt based on onboarding data"""
    try:
        # Get user preferences and progress
        preferences = UserPreferences.query.filter_by(user_id=current_user.id).first()
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        
        # Calculate personalized conversion messaging
        conversion_data = {
            "user_name": current_user.full_name,
            "completion_percentage": progress.completion_percentage if progress else 0,
            "personalization_tags": preferences.get_personalization_tags() if preferences else [],
            "conversion_score": preferences.conversion_likelihood if preferences else 0.5
        }
        
        # Determine best upgrade tier based on preferences
        recommended_tier = "pro"
        if preferences and preferences.household_size > 2:
            recommended_tier = "premium"
        elif preferences and "meal_prep" in preferences.get_personalization_tags():
            recommended_tier = "premium"
        
        # Mark upgrade prompt as shown
        if progress:
            progress.mark_step_complete("upgrade_prompt_shown")
            db.session.commit()
        
        # Track conversion prompt shown
        track_onboarding_event(current_user.id, "conversion_prompt_shown", "upgrade_prompt", {
            "recommended_tier": recommended_tier,
            "conversion_score": conversion_data["conversion_score"],
            "personalization_tags": conversion_data["personalization_tags"]
        })
        
        return jsonify({
            "success": True,
            "conversion_data": conversion_data,
            "recommended_tier": recommended_tier,
            "discount_available": True,  # First-time user discount
            "discount_percentage": 20
        })
    
    except Exception as e:
        logger.error(f"Error showing conversion prompt: {e}")
        return jsonify({"error": "Failed to show conversion prompt"}), 500


@onboarding_bp.route("/complete")
@login_required
def complete():
    """Complete onboarding and redirect to dashboard"""
    try:
        progress = OnboardingProgress.query.filter_by(user_id=current_user.id).first()
        if progress:
            progress.current_step = "completed"
            db.session.commit()
        
        # Track onboarding completion
        track_onboarding_event(current_user.id, "completed", "final", {
            "total_time_minutes": (datetime.now(timezone.utc) - progress.onboarding_started_at).total_seconds() / 60 if progress else 0,
            "steps_completed": progress.steps_completed if progress else 0
        })
        
        # Set session flag to show success message
        session["onboarding_completed"] = True
        
        return redirect(url_for("main.dashboard", onboarded="true"))
    
    except Exception as e:
        logger.error(f"Error completing onboarding: {e}")
        return redirect(url_for("main.dashboard"))


@onboarding_bp.route("/preferences-wizard")
@login_required
def preferences_wizard():
    """Interactive preferences collection wizard"""
    # Get existing preferences if any
    preferences = UserPreferences.query.filter_by(user_id=current_user.id).first()
    return render_template("onboarding/preferences_wizard.html", 
                         preferences=preferences.to_dict() if preferences else {},
                         user=current_user)


@onboarding_bp.route("/sample-plan")
@login_required
def sample_plan():
    """Show sample meal plan generation page"""
    return render_template("onboarding/sample_plan.html", user=current_user)


@onboarding_bp.route("/features-tour")
@login_required
def features_tour():
    """Interactive features tour"""
    return render_template("onboarding/features_tour.html", user=current_user)
"""Main application routes."""

from datetime import datetime, timedelta

from flask import (
    Blueprint,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_login import current_user, login_required

from app.extensions import db, limiter
from app.models import SavedMealPlan, UsageLog
from app.services.enhanced_meal_optimizer import EnhancedMealOptimizer
from app.services.pdf_generator import PDFGenerator
from app.services.video_generator import VideoGenerator
from app.utils.database_timeout import db_ops, with_database_timeout
from app.utils.decorators import check_credits_or_premium
from app.utils.performance_tracker import track_api_performance, track_meal_generation
from app.utils.enhanced_error_handlers import handle_meal_planning_errors, validate_meal_plan_request

main_bp = Blueprint("main", __name__)


@main_bp.route("/health")
def health_check():
    """Health check endpoint for Railway."""
    return (
        jsonify(
            {"status": "healthy", "service": "cibozer", "timestamp": datetime.utcnow().isoformat()}
        ),
        200,
    )


def calculate_user_stats(user_id):
    """Calculate comprehensive user statistics for dashboard."""
    from app.models import SavedMealPlan, UsageLog

    # Get all user's meal plans - using ORM for security
    meal_plans = SavedMealPlan.query.filter_by(user_id=user_id).all()

    # Get usage logs for streak calculation - using ORM for security
    usage_logs = (
        UsageLog.query.filter_by(user_id=user_id, action="meal_generation")
        .order_by(UsageLog.created_at.desc())
        .all()
    )

    # Basic stats
    total_plans = len(meal_plans)
    total_days = sum(plan.days or 1 for plan in meal_plans)
    total_calories = sum(plan.total_calories or 0 for plan in meal_plans)

    # Calculate weekly streak
    weekly_streak = calculate_weekly_streak(usage_logs)

    # Calculate progress percentage (based on milestones)
    progress_percentage = calculate_progress_percentage(
        total_plans, weekly_streak, current_user.is_premium()
    )

    # Determine next milestone
    next_milestone = get_next_milestone(total_plans, weekly_streak, current_user.is_premium())

    # Premium-specific stats
    pdfs_generated = 0
    if current_user.is_premium():
        pdf_logs = UsageLog.query.filter_by(user_id=user_id, action="pdf_export").count()
        pdfs_generated = pdf_logs

    return {
        "total_plans": total_plans,
        "total_days": total_days,
        "calories_planned": f"{total_calories:,}" if total_calories > 0 else "0",
        "weekly_streak": weekly_streak,
        "progress_percentage": progress_percentage,
        "next_milestone": next_milestone,
        "pdfs_generated": pdfs_generated,
    }


def calculate_weekly_streak(usage_logs):
    """Calculate user's weekly streak."""
    if not usage_logs:
        return 0

    # Group logs by week
    weekly_activity = {}
    for log in usage_logs:
        # Get Monday of the week for this log
        log_date = log.created_at.date()
        days_since_monday = log_date.weekday()
        monday = log_date - timedelta(days=days_since_monday)

        if monday not in weekly_activity:
            weekly_activity[monday] = True

    # Calculate consecutive weeks from most recent
    if not weekly_activity:
        return 0

    # Get current Monday
    today = datetime.now().date()
    current_monday = today - timedelta(days=today.weekday())

    streak = 0
    check_monday = current_monday

    # Check consecutive weeks backwards
    while check_monday in weekly_activity:
        streak += 1
        check_monday -= timedelta(days=7)

    return streak


def calculate_progress_percentage(total_plans, weekly_streak, is_premium):
    """Calculate overall progress percentage based on milestones."""
    progress = 0

    # Account creation (automatic)
    progress += 20

    # First meal plan
    if total_plans >= 1:
        progress += 25

    # Regular usage (5 plans)
    if total_plans >= 5:
        progress += 20

    # Weekly streak
    if weekly_streak >= 1:
        progress += 15

    # Premium upgrade
    if is_premium:
        progress += 20

    return min(progress, 100)


def get_next_milestone(total_plans, weekly_streak, is_premium):
    """Get the next milestone for the user."""
    if total_plans == 0:
        return "Create your first meal plan"
    elif total_plans < 5:
        return f"Create {5 - total_plans} more meal plans"
    elif weekly_streak == 0:
        return "Build a weekly streak"
    elif not is_premium:
        return "Upgrade to Premium"
    else:
        return "You're doing great! Keep it up!"


@main_bp.route("/setup-db-now")
def setup_db_now():
    """Emergency database setup"""
    try:
        from app.models import User, db

        # Create all tables
        db.create_all()

        # Create or update admin user
        admin = User.query.filter_by(email="admin@cibozer.com").first()
        if not admin:
            admin = User(
                email="admin@cibozer.com",
                full_name="Administrator",
                subscription_tier="premium",
                subscription_status="active",
                credits_balance=1000,
                is_active=True,
                email_verified=True,
            )
            admin.set_password("Login123!")
            db.session.add(admin)
            result = "Admin user created"
        else:
            admin.set_password("Login123!")
            result = "Admin password updated to Login123!"

        db.session.commit()

        return f'<h1>SUCCESS!</h1><p>{result}</p><p>Email: admin@cibozer.com</p><p>Password: Login123!</p><a href="/auth/login">Login Now</a>'

    except Exception as e:
        import traceback

        return f"<pre>ERROR: {e}\n\n{traceback.format_exc()}</pre>"


@main_bp.route("/")
def index():
    """Home page."""
    return render_template("index.html")


@main_bp.route("/create")
@login_required
def create_meal_plan():
    """Create meal plan page."""
    return render_template("create_clean.html")


@main_bp.route("/create-new")
@login_required
def create_meal_plan_new():
    """New create meal plan page."""
    return render_template("create_new.html")


@main_bp.route("/generate", methods=["GET", "POST"])
@login_required
def generate():
    """Generate meal plan page."""
    if request.method == "GET":
        return render_template("generate.html")

    # This will be handled by generate_meal_plan
    return redirect(url_for("main.generate"))


@main_bp.route("/debug-415")
def debug_415():
    """Debug 415 error page."""
    return render_template("debug_415.html")


@main_bp.route("/onboarding")
@login_required
def onboarding():
    """Onboarding flow for new users."""
    return render_template("onboarding.html", user=current_user)


@main_bp.route("/offline")
def offline():
    """Offline page for PWA functionality."""
    return render_template("offline.html")


@main_bp.route("/api/generate-meal-plan", methods=["POST"])
@login_required
@check_credits_or_premium
@limiter.limit("60 per hour")
@track_api_performance
@handle_meal_planning_errors
def generate_meal_plan():
    """Generate a meal plan based on user preferences."""
    # Get and validate request data
    data = request.get_json(force=True)
    validated_data = validate_meal_plan_request(data)

    # Initialize enhanced meal optimizer
    logger.debug("Initializing meal optimizer...")
    try:
        from app.services.enhanced_meal_optimizer import EnhancedMealOptimizer
        optimizer = EnhancedMealOptimizer()
        logger.debug("Enhanced meal optimizer initialized successfully")
    except Exception as e:
        logger.info(f"Enhanced optimizer not available, using standard: {e}")
        from app.services.meal_optimizer import MealOptimizer
        optimizer = MealOptimizer()
        logger.debug("Standard meal optimizer initialized")

    # Generate meal plan with performance tracking
    with track_meal_generation():
        meal_plan = optimizer.generate_meal_plan(
            target_calories=validated_data["calories"],
            diet_type=validated_data["diet_type"],
            meals_per_day=validated_data["meals_per_day"],
            days=validated_data.get("days", 1),
            restrictions=validated_data.get("restrictions", []),
            cuisine_preference=validated_data.get("cuisine_preference"),
        )

    logger.debug(
        f"Meal plan generated with variety score: {meal_plan.get('variety_score', 'N/A')}"
    )

    # Deduct credits if not premium
    if not current_user.is_premium():
        current_user.use_credits(1)
        db.session.commit()

    # Log usage
    usage_log = UsageLog(
        user_id=current_user.id,
        action="meal_plan_generated",
        resource_type="meal_plan",
        credits_used=1 if not current_user.is_premium() else 0,
        credits_remaining=current_user.credits_balance,
        metadata={
            "calories": validated_data["calories"],
            "diet_type": validated_data["diet_type"],
            "days": validated_data.get("days", 1),
        },
    )
    db.session.add(usage_log)
    db.session.commit()

    # Store in session for later use
    session["last_meal_plan"] = meal_plan

    return jsonify(
        {
            "success": True,
            "meal_plan": meal_plan,
            "credits_remaining": current_user.credits_balance,
        }
    )


@main_bp.route("/api/save-meal-plan", methods=["POST"])
@login_required
@with_database_timeout(30)
def save_meal_plan():
    """Save a meal plan to user's account."""
    try:
        data = request.get_json(force=True)

        # Use database operation wrapper for timeout protection
        saved_plan = SavedMealPlan(
            user_id=current_user.id,
            name=data.get("name", "Untitled Meal Plan"),
            meal_plan_data=data["meal_plan"],
            total_calories=data.get("total_calories"),
            diet_type=data.get("diet_type"),
            days=data.get("days", 1),
        )

        # Use timeout-protected database operation
        created_plan = db_ops.create(saved_plan)

        return jsonify(
            {
                "success": True,
                "meal_plan_id": created_plan.id,
                "message": "Meal plan saved successfully!",
            }
        )

    except Exception as e:
        db.session.rollback()
        # Log detailed error for debugging but don't expose to user
        current_app.logger.error(f"Error occurred: {str(e)}", exc_info=True)
        return jsonify({"error": "An error occurred. Please try again."}), 500


@main_bp.route("/api/export-pdf/<int:meal_plan_id>")
@login_required
def export_pdf(meal_plan_id):
    """Export meal plan as PDF."""
    try:
        # Get meal plan
        meal_plan = SavedMealPlan.query.get_or_404(meal_plan_id)

        # Check ownership
        if meal_plan.user_id != current_user.id:
            return jsonify({"error": "Unauthorized"}), 403

        # Check if user can export PDF
        if not current_user.is_premium():
            return jsonify({"error": "PDF export requires a premium subscription"}), 403

        # Generate PDF
        pdf_generator = PDFGenerator()
        pdf_url = pdf_generator.generate_meal_plan_pdf(meal_plan.meal_plan_data, meal_plan.name)

        # Update meal plan with PDF URL
        meal_plan.pdf_url = pdf_url
        db.session.commit()

        # Log usage
        usage_log = UsageLog(
            user_id=current_user.id,
            action="pdf_exported",
            resource_type="pdf",
            resource_id=str(meal_plan_id),
        )
        db.session.add(usage_log)
        db.session.commit()

        return jsonify({"success": True, "pdf_url": pdf_url})

    except Exception as e:
        db.session.rollback()
        # Log detailed error for debugging but don't expose to user
        current_app.logger.error(f"Error occurred: {str(e)}", exc_info=True)
        return jsonify({"error": "An error occurred. Please try again."}), 500


@main_bp.route("/api/generate-video/<int:meal_plan_id>")
@login_required
def generate_video(meal_plan_id):
    """Generate video for meal plan."""
    try:
        # Get meal plan
        meal_plan = SavedMealPlan.query.get_or_404(meal_plan_id)

        # Check ownership
        if meal_plan.user_id != current_user.id:
            return jsonify({"error": "Unauthorized"}), 403

        # Check if user can generate video
        if not current_user.is_premium():
            return jsonify({"error": "Video generation requires a premium subscription"}), 403

        # Generate video
        video_generator = VideoGenerator()
        video_url = video_generator.generate_meal_plan_video(
            meal_plan.meal_plan_data, meal_plan.name
        )

        # Update meal plan with video URL
        meal_plan.video_url = video_url
        db.session.commit()

        # Log usage
        usage_log = UsageLog(
            user_id=current_user.id,
            action="video_generated",
            resource_type="video",
            resource_id=str(meal_plan_id),
        )
        db.session.add(usage_log)
        db.session.commit()

        return jsonify({"success": True, "video_url": video_url})

    except Exception as e:
        db.session.rollback()
        # Log detailed error for debugging but don't expose to user
        current_app.logger.error(f"Error occurred: {str(e)}", exc_info=True)
        return jsonify({"error": "An error occurred. Please try again."}), 500


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """User dashboard with progress tracking."""
    # Get recent meal plans - using ORM for security
    recent_plans = (
        SavedMealPlan.query.filter_by(user_id=current_user.id)
        .order_by(SavedMealPlan.created_at.desc())
        .limit(6)
        .all()
    )

    # Calculate user statistics
    user_stats = calculate_user_stats(current_user.id)

    return render_template("dashboard.html", recent_plans=recent_plans, user_stats=user_stats)


@main_bp.route("/about")
def about():
    """About page."""
    return render_template("about.html")


@main_bp.route("/pricing")
def pricing():
    """Pricing page."""
    return render_template("pricing.html")


@main_bp.route("/contact")
def contact():
    """Contact page."""
    return render_template("contact.html")


# Conversion optimization functions
def check_upgrade_trigger(user):
    """Check if user should see upgrade prompt"""
    from datetime import datetime, timezone
    
    # Don't show to premium users
    if user.is_premium():
        return False
    
    # Show if user has used 2+ credits this month
    monthly_usage = user.get_monthly_usage()
    if monthly_usage >= 2:
        return True
    
    # Show if user is running low on credits
    if user.credits_balance <= 1:
        return True
    
    # Show after 3 days for engaged users
    days_since_signup = (datetime.now(timezone.utc) - user.created_at).days
    if days_since_signup >= 3 and monthly_usage > 0:
        return True
    
    return False


def get_personalized_upgrade_prompt(user):
    """Get personalized upgrade prompt based on user behavior"""
    monthly_usage = user.get_monthly_usage()
    credits_left = user.credits_balance
    
    if credits_left <= 1:
        return {
            "type": "urgent",
            "title": "🚨 Almost Out of Credits!",
            "message": f"You have only {credits_left} credit{'s' if credits_left != 1 else ''} left. Upgrade to Pro for unlimited meal plans!",
            "cta": "Upgrade Now to Continue",
            "discount": 20 if monthly_usage >= 2 else 10
        }
    elif monthly_usage >= 2:
        return {
            "type": "engagement",
            "title": "🔥 You're a Power User!",
            "message": f"You've created {monthly_usage} meal plans this month. Save time with unlimited Pro features!",
            "cta": "Unlock Unlimited Plans",
            "discount": 20
        }
    else:
        return {
            "type": "value",
            "title": "💡 Unlock More Features",
            "message": "See what you're missing with Pro: PDF exports, grocery lists, and unlimited meal plans!",
            "cta": "Try Pro for $7.99",
            "discount": 15
        }


def get_premium_feature_teasers():
    """Get teasers for premium features"""
    return {
        "pdf_export": {
            "title": "📄 PDF Export",
            "description": "Save and print beautiful meal plans",
            "available_in": "Pro"
        },
        "grocery_lists": {
            "title": "🛒 Smart Grocery Lists",
            "description": "Automatically generated shopping lists", 
            "available_in": "Pro"
        },
        "unlimited_plans": {
            "title": "♾️ Unlimited Plans",
            "description": "Create as many meal plans as you want",
            "available_in": "Pro"
        },
        "family_planning": {
            "title": "👨‍👩‍👧‍👦 Family Planning",
            "description": "Scale recipes for 2-6 people",
            "available_in": "Premium"
        }
    }


@main_bp.route("/api/conversion-prompt")
@login_required
def get_conversion_prompt():
    """Get conversion prompt for current user"""
    if current_user.is_premium():
        return jsonify({"show_prompt": False})
    
    should_show = check_upgrade_trigger(current_user)
    if not should_show:
        return jsonify({"show_prompt": False})
    
    prompt_data = get_personalized_upgrade_prompt(current_user)
    
    return jsonify({
        "show_prompt": True,
        "prompt": prompt_data,
        "user_stats": {
            "monthly_usage": current_user.get_monthly_usage(),
            "credits_remaining": current_user.credits_balance,
            "days_since_signup": (datetime.now(timezone.utc) - current_user.created_at).days
        }
    })


@main_bp.route("/api/feature-gate/<feature>")
@login_required  
def feature_gate(feature):
    """Handle feature gating for conversion"""
    # Track feature gate hit
    usage_log = UsageLog(
        user_id=current_user.id,
        action=f"feature_gate_hit",
        resource_type="feature_gate",
        metadata={"feature": feature}
    )
    db.session.add(usage_log)
    db.session.commit()
    
    feature_gates = {
        "pdf_export": {
            "required_tier": "pro",
            "title": "PDF Export",
            "description": "Create beautiful, printable meal plans and grocery lists",
            "benefits": ["Professional formatting", "Offline access", "Easy sharing"]
        },
        "grocery_list": {
            "required_tier": "pro", 
            "title": "Smart Grocery Lists",
            "description": "Automatically generated shopping lists with quantities",
            "benefits": ["Save shopping time", "Reduce food waste", "Never forget ingredients"]
        },
        "family_planning": {
            "required_tier": "premium",
            "title": "Family Meal Planning",
            "description": "Scale recipes for 2-6 people automatically", 
            "benefits": ["Perfect portions", "Cost-effective", "Family-friendly meals"]
        }
    }
    
    if feature not in feature_gates:
        return jsonify({"error": "Unknown feature"}), 404
    
    gate_info = feature_gates[feature]
    required_tier = gate_info["required_tier"]
    
    # Check if user has access
    user_tier = current_user.subscription_tier
    has_access = (
        (required_tier == "pro" and user_tier in ["pro", "premium"]) or
        (required_tier == "premium" and user_tier == "premium")
    )
    
    if has_access:
        return jsonify({"has_access": True})
    
    # Return upgrade prompt
    return jsonify({
        "has_access": False,
        "gate_info": gate_info,
        "current_tier": user_tier,
        "upgrade_url": url_for("auth.upgrade", feature=feature),
        "discount_available": True
    })

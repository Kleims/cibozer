"""
Analytics API Routes for Conversion Tracking
SPRINT 2: Conversion Machine - Analytics and A/B Testing
"""

import logging
from datetime import datetime, timedelta, timezone
from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user

from app.extensions import db
from app.models import User, UsageLog
from app.services.conversion_analytics import conversion_analytics
from app.utils.decorators import admin_required

logger = logging.getLogger(__name__)

analytics_api_bp = Blueprint("analytics_api", __name__, url_prefix="/api/analytics")


@analytics_api_bp.route("/track", methods=["POST"])
@login_required
def track_event():
    """Track custom events for analytics"""
    try:
        data = request.get_json()
        
        event_name = data.get("event")
        event_data = data.get("data", {})
        page = data.get("page", "unknown")
        
        if not event_name:
            return jsonify({"error": "Event name required"}), 400
        
        # Create usage log for tracking
        usage_log = UsageLog(
            user_id=current_user.id,
            action=f"analytics_{event_name}",
            resource_type="analytics",
            metadata={
                "page": page,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                **event_data
            }
        )
        
        db.session.add(usage_log)
        db.session.commit()
        
        return jsonify({"success": True})
        
    except Exception as e:
        logger.error(f"Error tracking event: {e}")
        return jsonify({"error": "Failed to track event"}), 500


@analytics_api_bp.route("/conversion-overview")
@login_required
@admin_required
def get_conversion_overview():
    """Get comprehensive conversion analytics overview"""
    try:
        days = request.args.get("days", 30, type=int)
        overview = conversion_analytics.get_conversion_overview(days)
        return jsonify(overview)
    except Exception as e:
        logger.error(f"Error getting conversion overview: {e}")
        return jsonify({"error": "Failed to get analytics"}), 500


@analytics_api_bp.route("/revenue")
@login_required
@admin_required 
def get_revenue_analytics():
    """Get detailed revenue analytics"""
    try:
        revenue_data = conversion_analytics.get_revenue_analytics()
        return jsonify(revenue_data)
    except Exception as e:
        logger.error(f"Error getting revenue analytics: {e}")
        return jsonify({"error": "Failed to get revenue data"}), 500


@analytics_api_bp.route("/user-score/<int:user_id>")
@login_required
def get_user_conversion_score(user_id):
    """Get conversion score for a specific user"""
    try:
        # Only allow users to see their own score or admins to see any
        if current_user.id != user_id and not current_user.is_premium():
            return jsonify({"error": "Unauthorized"}), 403
        
        score_data = conversion_analytics.get_user_conversion_score(user_id)
        return jsonify(score_data)
    except Exception as e:
        logger.error(f"Error getting user conversion score: {e}")
        return jsonify({"error": "Failed to get user score"}), 500


@analytics_api_bp.route("/ab-test/<test_name>", methods=["POST"])
@login_required
def track_ab_test():
    """Track A/B test result"""
    try:
        test_name = request.view_args["test_name"]
        data = request.get_json()
        
        variant = data.get("variant")
        converted = data.get("converted", False)
        metadata = data.get("metadata", {})
        
        if not variant:
            return jsonify({"error": "Variant required"}), 400
        
        conversion_analytics.track_a_b_test_result(
            test_name=test_name,
            variant=variant,
            user_id=current_user.id,
            converted=converted,
            metadata=metadata
        )
        
        return jsonify({"success": True})
        
    except Exception as e:
        logger.error(f"Error tracking A/B test: {e}")
        return jsonify({"error": "Failed to track A/B test"}), 500


@analytics_api_bp.route("/ab-test/<test_name>", methods=["GET"])
@login_required
@admin_required
def get_ab_test_results(test_name):
    """Get A/B test results"""
    try:
        results = conversion_analytics.get_ab_test_results(test_name)
        return jsonify(results)
    except Exception as e:
        logger.error(f"Error getting A/B test results: {e}")
        return jsonify({"error": "Failed to get A/B test results"}), 500


@analytics_api_bp.route("/dashboard")
@login_required 
def get_user_dashboard_analytics():
    """Get analytics for user dashboard"""
    try:
        # Get user-specific analytics
        user_score = conversion_analytics.get_user_conversion_score(current_user.id)
        
        # Get user's recent activity
        recent_activity = UsageLog.query.filter_by(user_id=current_user.id)\
            .order_by(UsageLog.created_at.desc())\
            .limit(10).all()
        
        activity_data = []
        for log in recent_activity:
            activity_data.append({
                "action": log.action,
                "timestamp": log.created_at.isoformat(),
                "resource_type": log.resource_type
            })
        
        # Get monthly usage stats
        monthly_usage = current_user.get_monthly_usage()
        
        # Calculate streak
        streak_days = calculate_usage_streak(current_user.id)
        
        dashboard_data = {
            "user_score": user_score,
            "monthly_usage": monthly_usage,
            "credits_remaining": current_user.credits_balance,
            "subscription_tier": current_user.subscription_tier,
            "usage_streak": streak_days,
            "recent_activity": activity_data,
            "achievement_progress": calculate_achievements(current_user),
            "recommendations": get_user_recommendations(current_user)
        }
        
        return jsonify(dashboard_data)
        
    except Exception as e:
        logger.error(f"Error getting dashboard analytics: {e}")
        return jsonify({"error": "Failed to get dashboard data"}), 500


@analytics_api_bp.route("/engagement-metrics")
@login_required
@admin_required
def get_engagement_metrics():
    """Get user engagement metrics"""
    try:
        # Calculate engagement metrics
        total_users = User.query.count()
        
        # Users active in last 7 days
        seven_days_ago = datetime.now(timezone.utc) - timedelta(days=7)
        active_7d = UsageLog.query.filter(
            UsageLog.created_at >= seven_days_ago,
            UsageLog.action == 'meal_plan_generated'
        ).distinct(UsageLog.user_id).count()
        
        # Users active in last 30 days
        thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
        active_30d = UsageLog.query.filter(
            UsageLog.created_at >= thirty_days_ago,
            UsageLog.action == 'meal_plan_generated'
        ).distinct(UsageLog.user_id).count()
        
        # Feature usage stats
        feature_usage = {}
        for feature in ['pdf_export', 'grocery_list', 'family_planning']:
            usage_count = UsageLog.query.filter(
                UsageLog.action == 'feature_gate_hit',
                UsageLog.metadata.like(f'%{feature}%')
            ).count()
            feature_usage[feature] = usage_count
        
        return jsonify({
            "total_users": total_users,
            "active_7_days": active_7d,
            "active_30_days": active_30d,
            "engagement_rate_7d": round((active_7d / total_users) * 100, 2) if total_users > 0 else 0,
            "engagement_rate_30d": round((active_30d / total_users) * 100, 2) if total_users > 0 else 0,
            "feature_interest": feature_usage,
            "avg_session_events": calculate_avg_session_events()
        })
        
    except Exception as e:
        logger.error(f"Error getting engagement metrics: {e}")
        return jsonify({"error": "Failed to get engagement metrics"}), 500


def calculate_usage_streak(user_id):
    """Calculate user's meal planning streak"""
    from datetime import timedelta
    
    # Get all meal plan generations for user
    usage_logs = UsageLog.query.filter(
        UsageLog.user_id == user_id,
        UsageLog.action == 'meal_plan_generated'
    ).order_by(UsageLog.created_at.desc()).all()
    
    if not usage_logs:
        return 0
    
    # Group by date
    usage_dates = set()
    for log in usage_logs:
        usage_dates.add(log.created_at.date())
    
    # Calculate streak from today backwards
    streak = 0
    current_date = datetime.now(timezone.utc).date()
    
    while current_date in usage_dates:
        streak += 1
        current_date -= timedelta(days=1)
    
    return streak


def calculate_achievements(user):
    """Calculate user achievements for gamification"""
    achievements = []
    
    # Meal plan count achievements
    total_plans = user.meal_plans.count()
    if total_plans >= 1:
        achievements.append({"id": "first_plan", "name": "First Meal Plan", "unlocked": True})
    if total_plans >= 5:
        achievements.append({"id": "regular_user", "name": "Regular User", "unlocked": True})
    if total_plans >= 20:
        achievements.append({"id": "meal_master", "name": "Meal Master", "unlocked": True})
    
    # Usage streak achievements
    streak = calculate_usage_streak(user.id)
    if streak >= 3:
        achievements.append({"id": "streak_3", "name": "3-Day Streak", "unlocked": True})
    if streak >= 7:
        achievements.append({"id": "streak_7", "name": "Week Warrior", "unlocked": True})
    
    # Subscription achievements
    if user.subscription_tier in ['pro', 'premium']:
        achievements.append({"id": "premium_user", "name": "Premium Member", "unlocked": True})
    
    return achievements


def get_user_recommendations(user):
    """Get personalized recommendations for user"""
    recommendations = []
    
    monthly_usage = user.get_monthly_usage()
    
    if monthly_usage >= 2 and user.subscription_tier == 'free':
        recommendations.append({
            "type": "upgrade",
            "title": "Upgrade to Pro",
            "description": "You're a power user! Get unlimited meal plans with Pro.",
            "action_url": "/auth/upgrade",
            "priority": "high"
        })
    
    if user.credits_balance <= 1:
        recommendations.append({
            "type": "credits",
            "title": "Running Low on Credits",
            "description": "Consider upgrading for unlimited meal planning.",
            "action_url": "/auth/upgrade",
            "priority": "urgent"
        })
    
    # Check if user has tried premium features
    feature_attempts = UsageLog.query.filter(
        UsageLog.user_id == user.id,
        UsageLog.action == 'feature_gate_hit'
    ).count()
    
    if feature_attempts > 0 and user.subscription_tier == 'free':
        recommendations.append({
            "type": "features",
            "title": "Unlock Premium Features",
            "description": "You've tried premium features. Upgrade to access them all!",
            "action_url": "/auth/upgrade",
            "priority": "medium"
        })
    
    return recommendations


def calculate_avg_session_events():
    """Calculate average events per user session"""
    # This is a simplified calculation
    # In a real implementation, you'd track sessions more precisely
    total_events = UsageLog.query.count()
    total_users = User.query.count()
    
    if total_users == 0:
        return 0
    
    return round(total_events / total_users, 2)
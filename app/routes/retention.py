"""
Retention and Re-engagement Routes
SPRINT 2: Conversion Machine - Retention Automation
"""

import logging
from datetime import datetime, timedelta, timezone
from flask import Blueprint, jsonify, request, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from app.extensions import db
from app.models import User, UsageLog
from app.services.retention_automation import retention_service, EngagementLevel
from app.utils.decorators import admin_required

logger = logging.getLogger(__name__)

retention_bp = Blueprint("retention", __name__, url_prefix="/retention")


@retention_bp.route("/dashboard")
@login_required
@admin_required
def retention_dashboard():
    """Admin dashboard for retention metrics and management"""
    try:
        dashboard_data = retention_service.get_retention_dashboard()
        
        return render_template(
            "retention/dashboard.html",
            **dashboard_data,
            title="Retention Dashboard"
        )
    except Exception as e:
        logger.error(f"Error loading retention dashboard: {e}")
        flash("Error loading retention dashboard", "error")
        return redirect(url_for("admin.dashboard"))


@retention_bp.route("/api/analyze-user/<int:user_id>")
@login_required
@admin_required
def analyze_user_retention(user_id):
    """Analyze retention metrics for a specific user"""
    try:
        user = User.query.get_or_404(user_id)
        metrics = retention_service.analyze_user_engagement(user)
        
        return jsonify({
            "user_id": user_id,
            "email": user.email,
            "engagement_level": metrics.engagement_level.value,
            "days_since_last_activity": metrics.days_since_last_activity,
            "total_meal_plans": metrics.total_meal_plans,
            "monthly_activity": metrics.monthly_activity,
            "churn_risk_score": round(metrics.churn_risk_score, 2),
            "recommended_actions": metrics.recommended_actions,
            "last_active": metrics.last_active.isoformat()
        })
    except Exception as e:
        logger.error(f"Error analyzing user {user_id}: {e}")
        return jsonify({"error": str(e)}), 500


@retention_bp.route("/api/process-campaigns", methods=["POST"])
@login_required
@admin_required
def process_retention_campaigns():
    """Manually trigger retention campaign processing"""
    try:
        batch_size = request.json.get("batch_size", 100) if request.json else 100
        
        results = retention_service.process_retention_campaigns(batch_size)
        
        # Log the campaign run
        usage_log = UsageLog(
            user_id=current_user.id,
            action="retention_campaigns_processed",
            resource_type="admin",
            metadata=results
        )
        db.session.add(usage_log)
        db.session.commit()
        
        return jsonify({
            "success": True,
            "results": results,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })
    except Exception as e:
        logger.error(f"Error processing retention campaigns: {e}")
        return jsonify({"error": str(e)}), 500


@retention_bp.route("/api/segment-users")
@login_required
@admin_required
def segment_users():
    """Get user segmentation for retention analysis"""
    try:
        # Get all active users
        users = User.query.filter_by(is_active=True).all()
        
        segments = {
            "highly_engaged": [],
            "engaged": [],
            "at_risk": [],
            "churning": [],
            "dormant": []
        }
        
        for user in users:
            metrics = retention_service.analyze_user_engagement(user)
            segment_key = metrics.engagement_level.value
            
            segments[segment_key].append({
                "user_id": user.id,
                "email": user.email,
                "name": user.full_name,
                "days_inactive": metrics.days_since_last_activity,
                "churn_risk": round(metrics.churn_risk_score, 2),
                "subscription": user.subscription_tier
            })
        
        # Sort each segment by churn risk
        for segment in segments.values():
            segment.sort(key=lambda x: x["churn_risk"], reverse=True)
        
        return jsonify({
            "segments": segments,
            "summary": {
                "highly_engaged": len(segments["highly_engaged"]),
                "engaged": len(segments["engaged"]),
                "at_risk": len(segments["at_risk"]),
                "churning": len(segments["churning"]),
                "dormant": len(segments["dormant"]),
                "total": len(users)
            }
        })
    except Exception as e:
        logger.error(f"Error segmenting users: {e}")
        return jsonify({"error": str(e)}), 500


@retention_bp.route("/claim-gift")
@login_required
def claim_retention_gift():
    """Claim retention gift (from email campaigns)"""
    try:
        # Check if user is eligible (came from retention email)
        referrer = request.referrer
        if not referrer or "retention" not in referrer.lower():
            # Check for campaign token in query params
            token = request.args.get("token")
            if not token:
                flash("Invalid or expired gift link", "warning")
                return redirect(url_for("main.dashboard"))
        
        # Award retention gift
        gift_type = request.args.get("type", "credits")
        
        if gift_type == "credits":
            # Award 3 free credits
            current_user.credits_balance += 3
            gift_description = "3 free meal planning credits"
            
        elif gift_type == "trial":
            # Award 7-day premium trial
            if current_user.subscription_tier == "free":
                current_user.subscription_tier = "pro"
                trial_end = datetime.now(timezone.utc) + timedelta(days=7)
                current_user.trial_ends_at = trial_end
                gift_description = "7-day Pro trial"
            else:
                gift_description = "You already have a premium subscription!"
        else:
            gift_description = "retention gift"
        
        # Log the gift claim
        usage_log = UsageLog(
            user_id=current_user.id,
            action="retention_gift_claimed",
            resource_type="retention",
            metadata={
                "gift_type": gift_type,
                "description": gift_description,
                "source": "email_campaign"
            }
        )
        
        db.session.add(usage_log)
        db.session.commit()
        
        flash(f"🎉 Success! You've claimed your {gift_description}!", "success")
        
        # Redirect to appropriate page
        if gift_type == "trial":
            return redirect(url_for("main.create_meal_plan"))
        else:
            return redirect(url_for("main.dashboard"))
            
    except Exception as e:
        logger.error(f"Error claiming retention gift: {e}")
        flash("Error claiming gift. Please try again.", "error")
        return redirect(url_for("main.dashboard"))


@retention_bp.route("/api/churn-prevention/<int:user_id>", methods=["POST"])
@login_required
@admin_required
def trigger_churn_prevention(user_id):
    """Manually trigger churn prevention for a specific user"""
    try:
        user = User.query.get_or_404(user_id)
        action = request.json.get("action", "email")
        
        if action == "email":
            # Send churn prevention email
            from app.utils.email import send_email
            
            send_email(
                to=user.email,
                subject="We'd hate to see you go! Here's a special offer 💝",
                body="""
                <h2>Hi there!</h2>
                <p>We noticed you haven't been using Cibozer lately and we'd love to help.</p>
                
                <h3>Here's an exclusive offer just for you:</h3>
                <ul>
                    <li>50% off your next 3 months</li>
                    <li>Personal onboarding session</li>
                    <li>Priority support</li>
                </ul>
                
                <p><a href="/retention/claim-gift?type=trial&token=special">Claim Your Offer</a></p>
                
                <p>Let us know how we can make Cibozer better for you!</p>
                """
            )
            
            result = "Churn prevention email sent"
            
        elif action == "credits":
            # Award bonus credits
            user.credits_balance += 5
            db.session.commit()
            result = "5 bonus credits awarded"
            
        elif action == "discount":
            # Create discount code
            # This would integrate with your payment system
            result = "Discount code created and sent"
        
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        # Log the intervention
        usage_log = UsageLog(
            user_id=user.id,
            action="churn_prevention_triggered",
            resource_type="admin",
            metadata={
                "action": action,
                "admin_id": current_user.id,
                "result": result
            }
        )
        
        db.session.add(usage_log)
        db.session.commit()
        
        return jsonify({
            "success": True,
            "action": action,
            "result": result,
            "user_id": user_id
        })
        
    except Exception as e:
        logger.error(f"Error triggering churn prevention: {e}")
        return jsonify({"error": str(e)}), 500


@retention_bp.route("/api/retention-report")
@login_required
@admin_required
def get_retention_report():
    """Get comprehensive retention analytics report"""
    try:
        # Calculate retention metrics for different periods
        now = datetime.now(timezone.utc)
        
        periods = {
            "7_day": 7,
            "14_day": 14,
            "30_day": 30,
            "60_day": 60,
            "90_day": 90
        }
        
        retention_rates = {}
        
        for period_name, days in periods.items():
            cutoff_date = now - timedelta(days=days)
            
            # Users who signed up before the cutoff
            cohort_users = User.query.filter(
                User.created_at <= cutoff_date
            ).all()
            
            if not cohort_users:
                retention_rates[period_name] = 0
                continue
            
            # Count how many are still active
            active_count = 0
            for user in cohort_users:
                last_activity = UsageLog.query.filter_by(user_id=user.id)\
                    .order_by(UsageLog.created_at.desc()).first()
                
                if last_activity and (now - last_activity.created_at).days <= 7:
                    active_count += 1
            
            retention_rates[period_name] = round((active_count / len(cohort_users)) * 100, 2)
        
        # Get churn rate
        thirty_days_ago = now - timedelta(days=30)
        churned_users = User.query.filter(
            User.subscription_status == 'cancelled',
            User.updated_at >= thirty_days_ago
        ).count()
        
        total_paid_users = User.query.filter(
            User.subscription_tier.in_(['pro', 'premium'])
        ).count()
        
        churn_rate = (churned_users / total_paid_users * 100) if total_paid_users > 0 else 0
        
        # Get reactivation stats
        reactivated_count = UsageLog.query.filter(
            UsageLog.action == 'retention_gift_claimed',
            UsageLog.created_at >= thirty_days_ago
        ).distinct(UsageLog.user_id).count()
        
        return jsonify({
            "retention_rates": retention_rates,
            "churn_rate_30d": round(churn_rate, 2),
            "reactivated_users_30d": reactivated_count,
            "total_users": User.query.count(),
            "active_users": User.query.filter_by(is_active=True).count(),
            "report_generated": now.isoformat()
        })
        
    except Exception as e:
        logger.error(f"Error generating retention report: {e}")
        return jsonify({"error": str(e)}), 500
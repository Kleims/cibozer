"""
Conversion Analytics and A/B Testing System
Comprehensive tracking and optimization for SPRINT 2: Conversion Machine
"""

import json
import logging
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Any
from dataclasses import dataclass

from app.extensions import db
from app.models import User, UsageLog, Payment, UserPreferences, OnboardingProgress

logger = logging.getLogger(__name__)


@dataclass
class ConversionMetrics:
    """Conversion metrics data structure"""
    total_users: int
    free_users: int
    paid_users: int
    conversion_rate: float
    mrr: float
    churn_rate: float
    avg_time_to_convert: float
    lifetime_value: float


@dataclass
class FunnelMetrics:
    """Conversion funnel metrics"""
    signup_to_first_plan: float
    first_plan_to_second: float
    engaged_to_premium: float
    trial_to_paid: float
    onboarding_completion: float


class ConversionAnalytics:
    """Comprehensive conversion analytics system"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def get_conversion_overview(self, days: int = 30) -> Dict[str, Any]:
        """Get comprehensive conversion overview"""
        end_date = datetime.now(timezone.utc)
        start_date = end_date - timedelta(days=days)
        
        # Basic user metrics
        total_users = User.query.count()
        free_users = User.query.filter_by(subscription_tier='free').count()
        paid_users = User.query.filter(
            User.subscription_tier.in_(['pro', 'premium']),
            User.subscription_status == 'active'
        ).count()
        
        conversion_rate = (paid_users / total_users * 100) if total_users > 0 else 0
        
        # MRR calculation
        pro_users = User.query.filter(
            User.subscription_tier == 'pro',
            User.subscription_status == 'active'
        ).count()
        premium_users = User.query.filter(
            User.subscription_tier == 'premium', 
            User.subscription_status == 'active'
        ).count()
        
        mrr = (pro_users * 9.99) + (premium_users * 19.99)
        
        # Get funnel metrics
        funnel_metrics = self.get_funnel_metrics(days)
        
        # Get cohort data
        cohort_data = self.get_cohort_conversion_data(days)
        
        # Get recent conversion events
        conversion_events = self.get_recent_conversion_events(days)
        
        return {
            "overview": {
                "total_users": total_users,
                "free_users": free_users,
                "paid_users": paid_users,
                "conversion_rate": round(conversion_rate, 2),
                "mrr": round(mrr, 2),
                "goal_progress": {
                    "subscribers_target": 10000,
                    "subscribers_current": paid_users,
                    "subscribers_progress": round((paid_users / 10000) * 100, 2),
                    "mrr_target": 100000,
                    "mrr_current": round(mrr, 2),
                    "mrr_progress": round((mrr / 100000) * 100, 2)
                }
            },
            "funnel": funnel_metrics,
            "cohorts": cohort_data,
            "recent_events": conversion_events,
            "trends": self.get_conversion_trends(days)
        }
    
    def get_funnel_metrics(self, days: int = 30) -> Dict[str, float]:
        """Get detailed funnel conversion metrics"""
        end_date = datetime.now(timezone.utc)
        start_date = end_date - timedelta(days=days)
        
        # Users who signed up in period
        new_users = User.query.filter(
            User.created_at >= start_date,
            User.created_at <= end_date
        ).all()
        
        if not new_users:
            return {
                "signup_to_first_plan": 0,
                "first_plan_to_second": 0, 
                "engaged_to_premium": 0,
                "onboarding_completion": 0,
                "credit_exhaustion_to_upgrade": 0
            }
        
        total_new_users = len(new_users)
        
        # Calculate funnel step conversions
        first_plan_users = 0
        second_plan_users = 0
        premium_users = 0
        completed_onboarding = 0
        
        for user in new_users:
            # Check if generated first meal plan
            first_plan = UsageLog.query.filter(
                UsageLog.user_id == user.id,
                UsageLog.action == 'meal_plan_generated'
            ).first()
            
            if first_plan:
                first_plan_users += 1
                
                # Check for second plan
                second_plan = UsageLog.query.filter(
                    UsageLog.user_id == user.id,
                    UsageLog.action == 'meal_plan_generated',
                    UsageLog.created_at > first_plan.created_at
                ).first()
                
                if second_plan:
                    second_plan_users += 1
            
            # Check if upgraded to premium
            if user.subscription_tier in ['pro', 'premium']:
                premium_users += 1
            
            # Check onboarding completion
            onboarding = OnboardingProgress.query.filter_by(user_id=user.id).first()
            if onboarding and onboarding.is_completed():
                completed_onboarding += 1
        
        return {
            "signup_to_first_plan": round((first_plan_users / total_new_users) * 100, 2),
            "first_plan_to_second": round((second_plan_users / first_plan_users) * 100, 2) if first_plan_users > 0 else 0,
            "engaged_to_premium": round((premium_users / max(second_plan_users, 1)) * 100, 2),
            "onboarding_completion": round((completed_onboarding / total_new_users) * 100, 2),
            "overall_conversion": round((premium_users / total_new_users) * 100, 2)
        }
    
    def get_cohort_conversion_data(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get cohort-based conversion analysis"""
        cohorts = []
        
        # Analyze cohorts by signup week
        for week in range(4):  # Last 4 weeks
            week_start = datetime.now(timezone.utc) - timedelta(weeks=week+1)
            week_end = week_start + timedelta(weeks=1)
            
            cohort_users = User.query.filter(
                User.created_at >= week_start,
                User.created_at < week_end
            ).all()
            
            if not cohort_users:
                continue
            
            total_cohort = len(cohort_users)
            converted_cohort = sum(1 for u in cohort_users if u.subscription_tier in ['pro', 'premium'])
            
            # Calculate average time to convert
            conversion_times = []
            for user in cohort_users:
                if user.subscription_tier in ['pro', 'premium']:
                    # Find first payment
                    first_payment = Payment.query.filter_by(user_id=user.id).first()
                    if first_payment:
                        time_diff = (first_payment.created_at - user.created_at).days
                        conversion_times.append(time_diff)
            
            avg_conversion_time = sum(conversion_times) / len(conversion_times) if conversion_times else 0
            
            cohorts.append({
                "period": f"Week of {week_start.strftime('%Y-%m-%d')}",
                "total_users": total_cohort,
                "converted_users": converted_cohort,
                "conversion_rate": round((converted_cohort / total_cohort) * 100, 2),
                "avg_days_to_convert": round(avg_conversion_time, 1),
                "weeks_ago": week + 1
            })
        
        return cohorts
    
    def get_recent_conversion_events(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get recent conversion events for real-time monitoring"""
        start_date = datetime.now(timezone.utc) - timedelta(days=days)
        
        # Get conversion-related usage logs
        conversion_events = UsageLog.query.filter(
            UsageLog.created_at >= start_date,
            UsageLog.action.like('conversion_%')
        ).order_by(UsageLog.created_at.desc()).limit(50).all()
        
        events = []
        for event in conversion_events:
            user = User.query.get(event.user_id)
            events.append({
                "timestamp": event.created_at.isoformat(),
                "event_type": event.action,
                "user_email": user.email if user else "Unknown",
                "user_tier": user.subscription_tier if user else "Unknown",
                "metadata": event.metadata or {}
            })
        
        return events
    
    def get_conversion_trends(self, days: int = 30) -> Dict[str, List[Dict[str, Any]]]:
        """Get conversion trends over time"""
        daily_data = []
        
        for day in range(days):
            day_date = datetime.now(timezone.utc) - timedelta(days=day)
            day_start = day_date.replace(hour=0, minute=0, second=0, microsecond=0)
            day_end = day_start + timedelta(days=1)
            
            # Daily signups
            daily_signups = User.query.filter(
                User.created_at >= day_start,
                User.created_at < day_end
            ).count()
            
            # Daily conversions
            daily_conversions = UsageLog.query.filter(
                UsageLog.created_at >= day_start,
                UsageLog.created_at < day_end,
                UsageLog.action == 'conversion_converted_successfully'
            ).count()
            
            daily_data.append({
                "date": day_start.strftime('%Y-%m-%d'),
                "signups": daily_signups,
                "conversions": daily_conversions,
                "conversion_rate": round((daily_conversions / max(daily_signups, 1)) * 100, 2)
            })
        
        return {"daily_trends": list(reversed(daily_data))}
    
    def track_a_b_test_result(self, test_name: str, variant: str, user_id: int, converted: bool, metadata: Dict = None):
        """Track A/B test results"""
        usage_log = UsageLog(
            user_id=user_id,
            action=f"ab_test_{test_name}",
            resource_type="ab_test",
            metadata={
                "variant": variant,
                "converted": converted,
                "test_name": test_name,
                **(metadata or {})
            }
        )
        
        db.session.add(usage_log)
        db.session.commit()
        
        self.logger.info(f"A/B test result tracked: {test_name} - {variant} - {'converted' if converted else 'not converted'}")
    
    def get_ab_test_results(self, test_name: str) -> Dict[str, Any]:
        """Get A/B test results analysis"""
        test_logs = UsageLog.query.filter(
            UsageLog.action == f"ab_test_{test_name}"
        ).all()
        
        if not test_logs:
            return {"error": "No data found for this test"}
        
        # Group by variant
        variants = {}
        for log in test_logs:
            metadata = log.metadata or {}
            variant = metadata.get('variant', 'unknown')
            converted = metadata.get('converted', False)
            
            if variant not in variants:
                variants[variant] = {"total": 0, "converted": 0}
            
            variants[variant]["total"] += 1
            if converted:
                variants[variant]["converted"] += 1
        
        # Calculate conversion rates
        results = {}
        for variant, data in variants.items():
            conversion_rate = (data["converted"] / data["total"]) * 100 if data["total"] > 0 else 0
            results[variant] = {
                "total_users": data["total"],
                "conversions": data["converted"],
                "conversion_rate": round(conversion_rate, 2)
            }
        
        return {
            "test_name": test_name,
            "total_participants": sum(v["total_users"] for v in results.values()),
            "variants": results,
            "start_date": min(log.created_at for log in test_logs).isoformat(),
            "last_updated": max(log.created_at for log in test_logs).isoformat()
        }
    
    def get_user_conversion_score(self, user_id: int) -> Dict[str, Any]:
        """Calculate conversion likelihood score for a user"""
        user = User.query.get(user_id)
        if not user:
            return {"error": "User not found"}
        
        score = 0.0
        factors = []
        
        # Days since signup (newer users more likely to convert)
        days_since_signup = (datetime.now(timezone.utc) - user.created_at).days
        if days_since_signup <= 7:
            score += 20
            factors.append("New user (high intent)")
        elif days_since_signup <= 30:
            score += 10
            factors.append("Recent signup")
        
        # Usage activity
        monthly_usage = user.get_monthly_usage()
        if monthly_usage >= 3:
            score += 25
            factors.append("High usage (3+ plans)")
        elif monthly_usage >= 2:
            score += 15
            factors.append("Active user (2+ plans)")
        elif monthly_usage >= 1:
            score += 5
            factors.append("Some usage")
        
        # Credit status
        if user.credits_balance <= 1:
            score += 30
            factors.append("Low on credits (urgent)")
        elif user.credits_balance <= 2:
            score += 15
            factors.append("Running low on credits")
        
        # Onboarding completion
        onboarding = OnboardingProgress.query.filter_by(user_id=user_id).first()
        if onboarding:
            completion_rate = onboarding.completion_percentage
            if completion_rate >= 80:
                score += 15
                factors.append("Completed onboarding")
            elif completion_rate >= 50:
                score += 10
                factors.append("Partial onboarding")
        
        # Preferences completion
        preferences = UserPreferences.query.filter_by(user_id=user_id).first()
        if preferences and preferences.onboarding_completed:
            score += 10
            factors.append("Set preferences")
        
        # Feature gate hits (indicates interest in premium features)
        feature_hits = UsageLog.query.filter(
            UsageLog.user_id == user_id,
            UsageLog.action == 'feature_gate_hit'
        ).count()
        
        if feature_hits >= 3:
            score += 20
            factors.append("Multiple premium feature attempts")
        elif feature_hits >= 1:
            score += 10
            factors.append("Tried premium features")
        
        # Cap at 100
        score = min(score, 100)
        
        # Determine recommendation
        if score >= 70:
            recommendation = "High priority - show aggressive upgrade prompts"
        elif score >= 50:
            recommendation = "Medium priority - show targeted offers"
        elif score >= 30:
            recommendation = "Low priority - nurture with value content"
        else:
            recommendation = "Very low priority - focus on engagement"
        
        return {
            "user_id": user_id,
            "conversion_score": round(score, 1),
            "factors": factors,
            "recommendation": recommendation,
            "subscription_tier": user.subscription_tier,
            "credits_remaining": user.credits_balance,
            "monthly_usage": monthly_usage
        }
    
    def get_revenue_analytics(self) -> Dict[str, Any]:
        """Get detailed revenue analytics"""
        # Get all active subscriptions
        active_users = User.query.filter(
            User.subscription_tier.in_(['pro', 'premium']),
            User.subscription_status == 'active'
        ).all()
        
        # Calculate revenue metrics
        pro_count = sum(1 for u in active_users if u.subscription_tier == 'pro')
        premium_count = sum(1 for u in active_users if u.subscription_tier == 'premium')
        
        current_mrr = (pro_count * 9.99) + (premium_count * 19.99)
        projected_arr = current_mrr * 12
        
        # Calculate average revenue per user
        total_revenue = Payment.query.filter_by(status='completed').with_entities(
            db.func.sum(Payment.amount)
        ).scalar() or 0
        
        total_paying_users = len(active_users)
        arpu = total_revenue / total_paying_users if total_paying_users > 0 else 0
        
        # Calculate growth rate (last 30 days)
        thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
        new_subscribers_30d = User.query.filter(
            User.subscription_tier.in_(['pro', 'premium']),
            User.created_at >= thirty_days_ago
        ).count()
        
        growth_rate = (new_subscribers_30d / max(total_paying_users - new_subscribers_30d, 1)) * 100
        
        return {
            "current_mrr": round(current_mrr, 2),
            "projected_arr": round(projected_arr, 2),
            "total_subscribers": total_paying_users,
            "pro_subscribers": pro_count,
            "premium_subscribers": premium_count,
            "average_revenue_per_user": round(arpu, 2),
            "monthly_growth_rate": round(growth_rate, 2),
            "goal_progress": {
                "mrr_target": 100000,
                "mrr_current": round(current_mrr, 2),
                "mrr_progress_percent": round((current_mrr / 100000) * 100, 2),
                "subscribers_target": 10000,
                "subscribers_current": total_paying_users,
                "subscribers_progress_percent": round((total_paying_users / 10000) * 100, 2)
            }
        }


# Initialize analytics service
conversion_analytics = ConversionAnalytics()
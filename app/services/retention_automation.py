"""
Automated Retention and Re-engagement System
SPRINT 2: Conversion Machine - Retention Automation
"""

import logging
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum

from flask import render_template_string
from app.extensions import db
from app.models import User, UsageLog, SavedMealPlan, UserPreferences
from app.utils.email import send_email

logger = logging.getLogger(__name__)


class EngagementLevel(Enum):
    """User engagement levels"""
    HIGHLY_ENGAGED = "highly_engaged"
    ENGAGED = "engaged"
    AT_RISK = "at_risk"
    CHURNING = "churning"
    DORMANT = "dormant"
    REACTIVATED = "reactivated"


class CampaignType(Enum):
    """Email campaign types"""
    WELCOME_SERIES = "welcome_series"
    FEATURE_EDUCATION = "feature_education"
    WIN_BACK = "win_back"
    USAGE_MILESTONE = "usage_milestone"
    CREDIT_WARNING = "credit_warning"
    UPGRADE_NUDGE = "upgrade_nudge"
    CHURN_PREVENTION = "churn_prevention"
    REACTIVATION = "reactivation"
    LOYALTY_REWARD = "loyalty_reward"


@dataclass
class UserEngagementMetrics:
    """User engagement metrics for retention analysis"""
    user_id: int
    last_active: datetime
    days_since_last_activity: int
    total_meal_plans: int
    monthly_activity: int
    engagement_level: EngagementLevel
    churn_risk_score: float
    recommended_actions: List[str]


@dataclass
class RetentionCampaign:
    """Retention campaign configuration"""
    campaign_type: CampaignType
    subject: str
    template_name: str
    target_segment: List[EngagementLevel]
    trigger_conditions: Dict[str, Any]
    personalization_data: Dict[str, Any]
    priority: int  # 1-5, with 1 being highest


class RetentionAutomationService:
    """Comprehensive retention and re-engagement automation"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.campaigns = self._initialize_campaigns()
    
    def _initialize_campaigns(self) -> List[RetentionCampaign]:
        """Initialize retention campaign configurations"""
        return [
            # Welcome Series
            RetentionCampaign(
                campaign_type=CampaignType.WELCOME_SERIES,
                subject="Welcome to Cibozer! 🎉 Here's how to get started",
                template_name="welcome_day1",
                target_segment=[EngagementLevel.HIGHLY_ENGAGED],
                trigger_conditions={"days_since_signup": 1},
                personalization_data={},
                priority=1
            ),
            
            # Win-back Campaign
            RetentionCampaign(
                campaign_type=CampaignType.WIN_BACK,
                subject="We miss you! 😢 Come back for 30% off",
                template_name="win_back_discount",
                target_segment=[EngagementLevel.DORMANT],
                trigger_conditions={"days_inactive": 30},
                personalization_data={"discount_percent": 30},
                priority=1
            ),
            
            # Churn Prevention
            RetentionCampaign(
                campaign_type=CampaignType.CHURN_PREVENTION,
                subject="Don't leave! Here's a special offer just for you",
                template_name="churn_prevention",
                target_segment=[EngagementLevel.CHURNING],
                trigger_conditions={"churn_risk_score": 0.7},
                personalization_data={"offer_type": "premium_trial"},
                priority=1
            ),
            
            # Credit Warning
            RetentionCampaign(
                campaign_type=CampaignType.CREDIT_WARNING,
                subject="⚠️ You're running low on meal planning credits",
                template_name="credit_warning",
                target_segment=[EngagementLevel.ENGAGED, EngagementLevel.AT_RISK],
                trigger_conditions={"credits_remaining": 1},
                personalization_data={},
                priority=2
            ),
            
            # Usage Milestone
            RetentionCampaign(
                campaign_type=CampaignType.USAGE_MILESTONE,
                subject="🎊 Congratulations! You've created 10 meal plans!",
                template_name="milestone_celebration",
                target_segment=[EngagementLevel.HIGHLY_ENGAGED],
                trigger_conditions={"total_plans": [5, 10, 25, 50, 100]},
                personalization_data={},
                priority=3
            ),
            
            # Feature Education
            RetentionCampaign(
                campaign_type=CampaignType.FEATURE_EDUCATION,
                subject="Did you know? Cibozer can do this too!",
                template_name="feature_education",
                target_segment=[EngagementLevel.ENGAGED],
                trigger_conditions={"days_since_signup": 7},
                personalization_data={},
                priority=4
            ),
        ]
    
    def analyze_user_engagement(self, user: User) -> UserEngagementMetrics:
        """Analyze user engagement and calculate retention metrics"""
        now = datetime.now(timezone.utc)
        
        # Get last activity
        last_activity = UsageLog.query.filter_by(user_id=user.id)\
            .order_by(UsageLog.created_at.desc()).first()
        
        last_active = last_activity.created_at if last_activity else user.created_at
        days_since_last = (now - last_active).days
        
        # Get activity metrics
        total_plans = SavedMealPlan.query.filter_by(user_id=user.id).count()
        
        # Monthly activity
        thirty_days_ago = now - timedelta(days=30)
        monthly_activity = UsageLog.query.filter(
            UsageLog.user_id == user.id,
            UsageLog.created_at >= thirty_days_ago
        ).count()
        
        # Determine engagement level
        engagement_level = self._calculate_engagement_level(
            days_since_last, monthly_activity, total_plans
        )
        
        # Calculate churn risk
        churn_risk = self._calculate_churn_risk(
            days_since_last, monthly_activity, user.subscription_tier, user.credits_balance
        )
        
        # Get recommended actions
        recommendations = self._get_retention_recommendations(
            engagement_level, churn_risk, user
        )
        
        return UserEngagementMetrics(
            user_id=user.id,
            last_active=last_active,
            days_since_last_activity=days_since_last,
            total_meal_plans=total_plans,
            monthly_activity=monthly_activity,
            engagement_level=engagement_level,
            churn_risk_score=churn_risk,
            recommended_actions=recommendations
        )
    
    def _calculate_engagement_level(self, days_inactive: int, monthly_activity: int, 
                                   total_plans: int) -> EngagementLevel:
        """Calculate user engagement level based on activity"""
        if days_inactive <= 3 and monthly_activity >= 5:
            return EngagementLevel.HIGHLY_ENGAGED
        elif days_inactive <= 7 and monthly_activity >= 2:
            return EngagementLevel.ENGAGED
        elif days_inactive <= 14:
            return EngagementLevel.AT_RISK
        elif days_inactive <= 30:
            return EngagementLevel.CHURNING
        else:
            return EngagementLevel.DORMANT
    
    def _calculate_churn_risk(self, days_inactive: int, monthly_activity: int,
                              subscription_tier: str, credits_balance: int) -> float:
        """Calculate churn risk score (0-1, higher = more likely to churn)"""
        risk_score = 0.0
        
        # Inactivity risk
        if days_inactive > 30:
            risk_score += 0.4
        elif days_inactive > 14:
            risk_score += 0.3
        elif days_inactive > 7:
            risk_score += 0.2
        elif days_inactive > 3:
            risk_score += 0.1
        
        # Low activity risk
        if monthly_activity == 0:
            risk_score += 0.3
        elif monthly_activity == 1:
            risk_score += 0.2
        elif monthly_activity == 2:
            risk_score += 0.1
        
        # Credit exhaustion risk (for free users)
        if subscription_tier == 'free':
            if credits_balance == 0:
                risk_score += 0.2
            elif credits_balance == 1:
                risk_score += 0.1
        
        # Cap at 1.0
        return min(risk_score, 1.0)
    
    def _get_retention_recommendations(self, engagement_level: EngagementLevel,
                                      churn_risk: float, user: User) -> List[str]:
        """Get recommended retention actions for a user"""
        recommendations = []
        
        if engagement_level == EngagementLevel.HIGHLY_ENGAGED:
            recommendations.append("Send loyalty reward or referral incentive")
            recommendations.append("Offer premium trial or discount")
            
        elif engagement_level == EngagementLevel.ENGAGED:
            recommendations.append("Share advanced features and tips")
            recommendations.append("Highlight premium benefits")
            
        elif engagement_level == EngagementLevel.AT_RISK:
            recommendations.append("Send re-engagement email with personalized content")
            recommendations.append("Offer limited-time discount")
            recommendations.append("Share success stories and testimonials")
            
        elif engagement_level == EngagementLevel.CHURNING:
            recommendations.append("Urgent win-back campaign with strong incentive")
            recommendations.append("Personal outreach from support team")
            recommendations.append("Survey to understand dissatisfaction")
            
        elif engagement_level == EngagementLevel.DORMANT:
            recommendations.append("Aggressive win-back offer (30-50% discount)")
            recommendations.append("Product updates and new features announcement")
            recommendations.append("Free credits to encourage return")
        
        # Credit-based recommendations
        if user.subscription_tier == 'free' and user.credits_balance <= 1:
            recommendations.append("Credit exhaustion warning with upgrade prompt")
        
        # High churn risk special actions
        if churn_risk >= 0.7:
            recommendations.insert(0, "PRIORITY: Immediate intervention required")
            recommendations.append("Consider personal phone/chat outreach")
        
        return recommendations
    
    def process_retention_campaigns(self, batch_size: int = 100) -> Dict[str, Any]:
        """Process and send retention campaigns to eligible users"""
        results = {
            "processed": 0,
            "emails_sent": 0,
            "campaigns_triggered": {},
            "errors": []
        }
        
        # Get users to process
        users = User.query.filter_by(is_active=True).limit(batch_size).all()
        
        for user in users:
            try:
                # Analyze engagement
                metrics = self.analyze_user_engagement(user)
                
                # Check campaign eligibility
                for campaign in self.campaigns:
                    if self._is_eligible_for_campaign(user, metrics, campaign):
                        success = self._send_campaign_email(user, campaign, metrics)
                        
                        if success:
                            results["emails_sent"] += 1
                            campaign_type = campaign.campaign_type.value
                            results["campaigns_triggered"][campaign_type] = \
                                results["campaigns_triggered"].get(campaign_type, 0) + 1
                            
                            # Log campaign
                            self._log_campaign_sent(user.id, campaign)
                
                results["processed"] += 1
                
            except Exception as e:
                self.logger.error(f"Error processing retention for user {user.id}: {e}")
                results["errors"].append(f"User {user.id}: {str(e)}")
        
        return results
    
    def _is_eligible_for_campaign(self, user: User, metrics: UserEngagementMetrics,
                                 campaign: RetentionCampaign) -> bool:
        """Check if user is eligible for a specific campaign"""
        # Check engagement level match
        if metrics.engagement_level not in campaign.target_segment:
            return False
        
        # Check trigger conditions
        for condition, value in campaign.trigger_conditions.items():
            if condition == "days_since_signup":
                days = (datetime.now(timezone.utc) - user.created_at).days
                if days != value:
                    return False
                    
            elif condition == "days_inactive":
                if metrics.days_since_last_activity < value:
                    return False
                    
            elif condition == "churn_risk_score":
                if metrics.churn_risk_score < value:
                    return False
                    
            elif condition == "credits_remaining":
                if user.credits_balance > value:
                    return False
                    
            elif condition == "total_plans":
                if isinstance(value, list):
                    if metrics.total_meal_plans not in value:
                        return False
                else:
                    if metrics.total_meal_plans != value:
                        return False
        
        # Check if campaign was recently sent
        if self._was_campaign_recently_sent(user.id, campaign.campaign_type):
            return False
        
        return True
    
    def _send_campaign_email(self, user: User, campaign: RetentionCampaign,
                            metrics: UserEngagementMetrics) -> bool:
        """Send retention campaign email to user"""
        try:
            # Get email template
            template = self._get_email_template(campaign.template_name)
            
            # Personalize content
            personalized_content = self._personalize_email_content(
                template, user, campaign, metrics
            )
            
            # Send email
            send_email(
                to=user.email,
                subject=campaign.subject,
                body=personalized_content
            )
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to send campaign email: {e}")
            return False
    
    def _get_email_template(self, template_name: str) -> str:
        """Get email template content"""
        templates = {
            "welcome_day1": """
                <h2>Welcome to Cibozer, {{ user_name }}! 🎉</h2>
                <p>We're thrilled to have you join our community of meal planning enthusiasts!</p>
                
                <h3>Here's how to get started:</h3>
                <ol>
                    <li>Create your first meal plan - it's free!</li>
                    <li>Explore our 90+ recipe templates</li>
                    <li>Save time with grocery lists and PDF exports</li>
                </ol>
                
                <p><a href="{{ app_url }}/create-meal-plan" style="background: #2ecc71; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Create Your First Meal Plan</a></p>
                
                <p>Need help? Reply to this email and we'll assist you!</p>
            """,
            
            "win_back_discount": """
                <h2>We miss you, {{ user_name }}! 😢</h2>
                <p>It's been {{ days_inactive }} days since your last meal plan.</p>
                
                <h3>Come back with {{ discount_percent }}% OFF!</h3>
                <p>We'd love to have you back. Here's an exclusive discount just for you:</p>
                
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; text-align: center;">
                    <h1 style="color: #e74c3c;">{{ discount_percent }}% OFF</h1>
                    <p>Your first month of Pro</p>
                    <p>Code: <strong>COMEBACK{{ discount_percent }}</strong></p>
                </div>
                
                <p><a href="{{ app_url }}/auth/upgrade?code=COMEBACK{{ discount_percent }}" style="background: #e74c3c; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Claim Your Discount</a></p>
                
                <p><small>Offer expires in 7 days</small></p>
            """,
            
            "churn_prevention": """
                <h2>{{ user_name }}, we noticed you haven't been around lately</h2>
                <p>Is everything okay? We want to make sure Cibozer is working perfectly for you.</p>
                
                <h3>🎁 Here's a special gift to help you get back on track:</h3>
                <ul>
                    <li>3 FREE premium meal plans</li>
                    <li>Access to PDF exports for 7 days</li>
                    <li>Priority support to help with any issues</li>
                </ul>
                
                <p><a href="{{ app_url }}/claim-gift" style="background: #3498db; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Claim Your Gift</a></p>
                
                <p>Or let us know how we can improve: <a href="{{ app_url }}/feedback">Send Feedback</a></p>
            """,
            
            "credit_warning": """
                <h2>⚠️ You're running low on meal planning credits!</h2>
                <p>Hi {{ user_name }}, you have only {{ credits_remaining }} credit(s) left.</p>
                
                <h3>Don't let your meal planning stop!</h3>
                <p>Upgrade to Pro for unlimited meal plans and these amazing features:</p>
                <ul>
                    <li>✅ Unlimited meal plan generation</li>
                    <li>✅ PDF exports for easy printing</li>
                    <li>✅ Advanced customization options</li>
                    <li>✅ Priority support</li>
                </ul>
                
                <p><a href="{{ app_url }}/auth/upgrade" style="background: #f39c12; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Upgrade Now</a></p>
            """,
            
            "milestone_celebration": """
                <h2>🎊 Incredible achievement, {{ user_name }}!</h2>
                <p>You've created {{ total_plans }} meal plans with Cibozer!</p>
                
                <h3>You're a meal planning superstar! ⭐</h3>
                <p>To celebrate this milestone, here's what you've accomplished:</p>
                <ul>
                    <li>📅 {{ total_days }} days of meals planned</li>
                    <li>🔥 {{ total_calories }} total calories tracked</li>
                    <li>⏰ Hours of time saved on meal planning</li>
                </ul>
                
                {% if not is_premium %}
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <h3>🎁 Milestone Reward: 20% off Premium!</h3>
                    <p>As a thank you for being an active member, enjoy 20% off your first month of Premium.</p>
                    <p><a href="{{ app_url }}/auth/upgrade?code=MILESTONE20" style="background: #9b59b6; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Claim Reward</a></p>
                </div>
                {% endif %}
            """,
            
            "feature_education": """
                <h2>Did you know Cibozer can do this? 🤔</h2>
                <p>Hi {{ user_name }}, we wanted to share some hidden gems you might have missed!</p>
                
                <h3>🌟 Features you'll love:</h3>
                
                <div style="margin: 20px 0;">
                    <h4>1. Smart Grocery Lists 🛒</h4>
                    <p>Automatically generate shopping lists from your meal plans. Save time at the store!</p>
                </div>
                
                <div style="margin: 20px 0;">
                    <h4>2. Family Planning Mode 👨‍👩‍👧‍👦</h4>
                    <p>Scale recipes for any family size. Perfect portions every time!</p>
                </div>
                
                <div style="margin: 20px 0;">
                    <h4>3. Dietary Customization 🥗</h4>
                    <p>Filter by allergies, preferences, and nutritional goals. Your meals, your way!</p>
                </div>
                
                <p><a href="{{ app_url }}/features" style="background: #2ecc71; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Explore All Features</a></p>
            """
        }
        
        return templates.get(template_name, templates["welcome_day1"])
    
    def _personalize_email_content(self, template: str, user: User, 
                                  campaign: RetentionCampaign,
                                  metrics: UserEngagementMetrics) -> str:
        """Personalize email content with user data"""
        from flask import current_app
        
        # Get user preferences
        preferences = UserPreferences.query.filter_by(user_id=user.id).first()
        
        # Calculate user stats
        total_days = db.session.query(db.func.sum(SavedMealPlan.days))\
            .filter_by(user_id=user.id).scalar() or 0
        
        # Prepare personalization data
        data = {
            "user_name": user.full_name or "there",
            "user_email": user.email,
            "days_inactive": metrics.days_since_last_activity,
            "total_plans": metrics.total_meal_plans,
            "total_days": total_days,
            "total_calories": total_days * 2000,  # Estimate
            "credits_remaining": user.credits_balance,
            "is_premium": user.is_premium(),
            "app_url": current_app.config.get('APP_URL', 'https://cibozer.com'),
            **campaign.personalization_data
        }
        
        # Render template with data
        return render_template_string(template, **data)
    
    def _was_campaign_recently_sent(self, user_id: int, 
                                   campaign_type: CampaignType,
                                   days: int = 7) -> bool:
        """Check if campaign was recently sent to user"""
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
        
        recent_campaign = UsageLog.query.filter(
            UsageLog.user_id == user_id,
            UsageLog.action == f"retention_campaign_{campaign_type.value}",
            UsageLog.created_at >= cutoff_date
        ).first()
        
        return recent_campaign is not None
    
    def _log_campaign_sent(self, user_id: int, campaign: RetentionCampaign):
        """Log that a campaign was sent to a user"""
        usage_log = UsageLog(
            user_id=user_id,
            action=f"retention_campaign_{campaign.campaign_type.value}",
            resource_type="retention",
            metadata={
                "campaign_type": campaign.campaign_type.value,
                "subject": campaign.subject,
                "template": campaign.template_name,
                "priority": campaign.priority
            }
        )
        
        db.session.add(usage_log)
        db.session.commit()
    
    def get_retention_dashboard(self) -> Dict[str, Any]:
        """Get retention metrics dashboard data"""
        now = datetime.now(timezone.utc)
        
        # Get user segments
        all_users = User.query.filter_by(is_active=True).all()
        segments = {
            "highly_engaged": 0,
            "engaged": 0,
            "at_risk": 0,
            "churning": 0,
            "dormant": 0
        }
        
        high_risk_users = []
        
        for user in all_users:
            metrics = self.analyze_user_engagement(user)
            segments[metrics.engagement_level.value] += 1
            
            if metrics.churn_risk_score >= 0.7:
                high_risk_users.append({
                    "user_id": user.id,
                    "email": user.email,
                    "risk_score": metrics.churn_risk_score,
                    "days_inactive": metrics.days_since_last_activity,
                    "recommendations": metrics.recommended_actions[:2]
                })
        
        # Calculate retention rate
        thirty_days_ago = now - timedelta(days=30)
        users_30d_ago = User.query.filter(User.created_at <= thirty_days_ago).count()
        active_from_30d = UsageLog.query.filter(
            UsageLog.created_at >= thirty_days_ago
        ).distinct(UsageLog.user_id).count()
        
        retention_rate = (active_from_30d / users_30d_ago * 100) if users_30d_ago > 0 else 0
        
        # Get campaign performance
        seven_days_ago = now - timedelta(days=7)
        recent_campaigns = UsageLog.query.filter(
            UsageLog.action.like('retention_campaign_%'),
            UsageLog.created_at >= seven_days_ago
        ).count()
        
        return {
            "user_segments": segments,
            "total_users": len(all_users),
            "retention_rate_30d": round(retention_rate, 2),
            "high_risk_users": high_risk_users[:10],  # Top 10
            "campaigns_sent_7d": recent_campaigns,
            "recommended_actions": self._get_dashboard_recommendations(segments)
        }
    
    def _get_dashboard_recommendations(self, segments: Dict[str, int]) -> List[str]:
        """Get retention strategy recommendations based on segments"""
        recommendations = []
        
        total = sum(segments.values())
        if total == 0:
            return ["No users to analyze"]
        
        # Calculate percentages
        at_risk_percent = (segments["at_risk"] / total) * 100
        churning_percent = (segments["churning"] / total) * 100
        dormant_percent = (segments["dormant"] / total) * 100
        
        if at_risk_percent > 20:
            recommendations.append(f"High at-risk population ({at_risk_percent:.1f}%) - Launch re-engagement campaign")
        
        if churning_percent > 10:
            recommendations.append(f"Significant churn risk ({churning_percent:.1f}%) - Implement win-back offers")
        
        if dormant_percent > 30:
            recommendations.append(f"Large dormant segment ({dormant_percent:.1f}%) - Aggressive reactivation needed")
        
        if segments["highly_engaged"] > segments["engaged"]:
            recommendations.append("Strong engaged base - Focus on upselling to premium")
        
        return recommendations if recommendations else ["System healthy - maintain current retention strategy"]


# Initialize retention service
retention_service = RetentionAutomationService()
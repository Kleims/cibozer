"""
Stripe Payment Integration for Cibozer
Handles subscriptions, payments, and credit purchases
"""

# Standard library imports
import logging
import os
import uuid
from datetime import datetime, timedelta, timezone
from functools import wraps

# Third-party imports
from flask import Blueprint, flash, jsonify, redirect, request, url_for, session
from flask_login import current_user, login_required

from app.models import Payment, PricingPlan, User, UsageLog, db

# Local application imports
from app_config import get_app_config
from app.utils.input_validator import InputValidator, validate_payment_request
from app.utils.enhanced_rate_limiter import limit_payment

# Configure logging
logger = logging.getLogger(__name__)

# Load centralized configuration
config = get_app_config()

# Try to import Stripe, but handle if not installed
try:
    import stripe

    if config.payment.STRIPE_ENABLED and config.payment.STRIPE_SECRET_KEY:
        stripe.api_key = config.payment.STRIPE_SECRET_KEY
        STRIPE_AVAILABLE = True
        logger.info("[OK] Stripe configured successfully")
    else:
        STRIPE_AVAILABLE = False
        logger.warning("[WARN] Stripe not enabled or secret key not configured - payments disabled")
except ImportError:
    stripe = None
    STRIPE_AVAILABLE = False
    logger.warning("[WARN] Stripe module not installed - payments disabled")

STRIPE_PUBLISHABLE_KEY = config.payment.STRIPE_PUBLISHABLE_KEY
STRIPE_WEBHOOK_SECRET = config.payment.STRIPE_WEBHOOK_SECRET

# Validate Stripe configuration
if STRIPE_AVAILABLE and not STRIPE_PUBLISHABLE_KEY:
    logger.warning("[WARN] Stripe publishable key not configured - checkout may fail")

# Create payments blueprint with conversion tracking
payments_bp = Blueprint("payments", __name__, url_prefix="/api/payments")

# Create separate payment routes blueprint for user-facing pages
payment_bp = Blueprint("payment", __name__, url_prefix="/payment")

# Enhanced pricing configuration with conversion optimization
PRICING_PLANS = {
    "free": {
        "name": "Free",
        "price": 0,
        "credits": 3,
        "features": ["3 meal plans per month", "Basic meal suggestions", "Limited features"],
        "limitations": ["No PDF export", "No advanced preferences", "No meal history"],
        "conversion_hook": "Try unlimited meal planning!"
    },
    "pro": {
        "name": "Pro",
        "price": int(config.payment.PRO_PRICE * 100),  # Convert to cents
        "monthly_price": config.payment.PRO_PRICE,
        "credits": config.payment.PRO_CREDITS,
        "stripe_price_id": config.payment.STRIPE_PRICE_ID_PRO,
        "popular": True,
        "features": [
            "Unlimited meal plans",
            "PDF export & grocery lists",
            "Advanced nutrition tracking",
            "Meal history & favorites",
            "Priority support",
            "Mobile optimization"
        ],
        "value_props": [
            "Save 5+ hours per week",
            "Reduce food waste by 40%",
            "Perfect nutrition balance"
        ],
        "conversion_hook": "Most popular choice!"
    },
    "premium": {
        "name": "Premium",
        "price": int(config.payment.PREMIUM_PRICE * 100),  # Convert to cents
        "monthly_price": config.payment.PREMIUM_PRICE,
        "credits": config.payment.PREMIUM_CREDITS,
        "stripe_price_id": config.payment.STRIPE_PRICE_ID_PREMIUM,
        "features": [
            "Everything in Pro",
            "Custom macro targets",
            "Family meal planning (2-6 people)",
            "Recipe scaling & substitutions",
            "API access",
            "Advanced dietary restrictions",
            "Meal prep optimization"
        ],
        "value_props": [
            "Save $200+ monthly on groceries",
            "Perfect for families",
            "Maximize meal prep efficiency"
        ],
        "conversion_hook": "Ultimate meal planning experience!"
    },
}


@payments_bp.route("/plans")
def get_pricing_plans():
    """Get available pricing plans with conversion optimization"""
    # Add user-specific conversion data
    user_data = {}
    if current_user.is_authenticated:
        user_data = {
            "current_tier": current_user.subscription_tier,
            "credits_used_this_month": get_monthly_usage_count(current_user.id),
            "days_since_signup": (datetime.now(timezone.utc) - current_user.created_at).days,
            "total_meal_plans": current_user.meal_plans.count()
        }
    
    # Add social proof
    social_proof = {
        "total_users": User.query.count(),
        "plans_generated_today": get_plans_generated_today(),
        "success_stories": get_recent_success_metrics()
    }
    
    return jsonify({
        "plans": PRICING_PLANS, 
        "publishable_key": STRIPE_PUBLISHABLE_KEY,
        "user_data": user_data,
        "social_proof": social_proof
    })


def track_conversion_event(user_id, event_type, metadata=None):
    """Track conversion events for analytics"""
    try:
        usage_log = UsageLog(
            user_id=user_id,
            action=f"conversion_{event_type}",
            resource_type="conversion",
            metadata=metadata or {}
        )
        db.session.add(usage_log)
        db.session.commit()
    except Exception as e:
        logger.error(f"Failed to track conversion event: {e}")

@payments_bp.route("/create-checkout-session", methods=["POST"])
@login_required
@limit_payment('checkout')
def create_checkout_session():
    """Create Stripe checkout session with enhanced conversion tracking"""
    try:
        data = request.get_json()
        
        # Validate and sanitize input
        validator = InputValidator()
        plan = validator.sanitize_string(data.get("plan", "pro"), 20)
        source = validator.sanitize_string(data.get("source", "unknown"), 50)
        discount_code = validator.sanitize_string(data.get("discount_code"), 50)
        
        if plan not in ["pro", "premium"]:
            return jsonify({"error": "Invalid plan selected"}), 400

        # Track checkout initiation
        track_conversion_event(current_user.id, "checkout_initiated", {
            "plan": plan,
            "source": source,
            "user_tier": current_user.subscription_tier,
            "days_since_signup": (datetime.now(timezone.utc) - current_user.created_at).days
        })

        # Check if we're in test mode
        test_mode = (
            not STRIPE_AVAILABLE or 
            not stripe.api_key or 
            stripe.api_key.startswith("sk_test_") or
            stripe.api_key.startswith("sk_your_") or
            os.getenv('STRIPE_TEST_MODE', 'false').lower() == 'true'
        )
        
        if test_mode:
            logger.info("Using TEST MODE for payment processing")
            
            # Use test payment provider
            from app.services.test_payment_provider import test_provider
            
            # Create or get test customer
            if not current_user.stripe_customer_id:
                customer = test_provider.create_customer(
                    email=current_user.email,
                    name=current_user.full_name,
                    metadata={'user_id': current_user.id}
                )
                current_user.stripe_customer_id = customer['id']
                db.session.commit()
            
            # Create test checkout session
            session = test_provider.create_checkout_session(
                customer=current_user.stripe_customer_id,
                price_id=f"price_test_{plan}",
                success_url=request.host_url + f"payment/test-success?plan={plan}",
                cancel_url=request.host_url + f"payment/cancelled?plan={plan}",
                metadata={'user_id': current_user.id, 'plan': plan},
                trial_days=7 if (datetime.now(timezone.utc) - current_user.created_at).days <= 7 else 0
            )
            
            # Store session for completion
            session["pending_checkout"] = {
                "session_id": session['id'],
                "plan": plan,
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            
            # Track test conversion attempt
            track_conversion_event(current_user.id, "checkout_started_test_mode", {
                "plan": plan,
                "source": source,
                "session_id": session['id']
            })
            
            return jsonify({
                "checkout_url": session['url'],
                "session_id": session['id'],
                "test_mode": True,
                "message": "TEST MODE: Use card 4242 4242 4242 4242"
            })

        # Get or create Stripe customer with enhanced metadata
        if not current_user.stripe_customer_id:
            if not STRIPE_AVAILABLE:
                return jsonify({"error": "Stripe not available"}), 500
            customer = stripe.Customer.create(
                email=current_user.email,
                name=current_user.full_name,
                metadata={
                    "user_id": current_user.id,
                    "signup_date": current_user.created_at.isoformat(),
                    "conversion_source": source
                },
            )
            current_user.stripe_customer_id = customer.id
            db.session.commit()

        # Create checkout session with conversion optimization
        price_id = PRICING_PLANS[plan]["stripe_price_id"]
        if not price_id:
            return jsonify({"error": "Stripe price ID not configured"}), 500

        checkout_config = {
            "customer": current_user.stripe_customer_id,
            "payment_method_types": ["card"],
            "line_items": [
                {
                    "price": price_id,
                    "quantity": 1,
                }
            ],
            "mode": "subscription",
            "success_url": request.host_url + f"payment/success?session_id={{CHECKOUT_SESSION_ID}}&plan={plan}",
            "cancel_url": request.host_url + f"payment/cancelled?plan={plan}&source={source}",
            "metadata": {
                "user_id": current_user.id, 
                "plan": plan,
                "source": source,
                "checkout_id": str(uuid.uuid4())
            },
            "allow_promotion_codes": True,  # Enable discount codes
            "billing_address_collection": "auto",
            "customer_update": {
                "address": "auto",
                "name": "auto"
            }
        }

        # Add trial period for new users (conversion optimization)
        days_since_signup = (datetime.now(timezone.utc) - current_user.created_at).days
        if days_since_signup <= 7:  # New user trial
            checkout_config["subscription_data"] = {
                "trial_period_days": 7
            }

        checkout_session = stripe.checkout.Session.create(**checkout_config)

        # Store checkout session for abandonment recovery
        session["pending_checkout"] = {
            "session_id": checkout_session.id,
            "plan": plan,
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        return jsonify({
            "checkout_url": checkout_session.url, 
            "session_id": checkout_session.id,
            "has_trial": days_since_signup <= 7
        })

    except stripe.error.StripeError as e:
        logger.error(f"Stripe error: {str(e)}")
        track_conversion_event(current_user.id, "checkout_error", {
            "error": str(e),
            "plan": plan
        })
        return jsonify({"error": "Payment processing error"}), 500
    except Exception as e:
        logger.error(f"Checkout error: {str(e)}")
        track_conversion_event(current_user.id, "checkout_error", {
            "error": str(e),
            "plan": plan
        })
        return jsonify({"error": "Failed to create checkout session"}), 500


@payments_bp.route("/cancel-subscription", methods=["POST"])
@login_required
def cancel_subscription():
    """Cancel user's subscription"""
    try:
        if not current_user.stripe_subscription_id:
            return jsonify({"error": "No active subscription found"}), 404

        # Check if Stripe is configured
        if not STRIPE_AVAILABLE or not stripe.api_key or stripe.api_key.startswith("sk_your_"):
            # Test mode cancellation
            current_user.subscription_status = "cancelled"
            current_user.subscription_tier = "free"
            current_user.credits_balance = 3
            db.session.commit()

            return jsonify(
                {"success": True, "test_mode": True, "message": "Test mode: Subscription cancelled"}
            )

        # Cancel subscription at period end
        subscription = stripe.Subscription.modify(
            current_user.stripe_subscription_id, cancel_at_period_end=True
        )

        current_user.subscription_status = "cancelled"
        db.session.commit()

        return jsonify(
            {
                "success": True,
                "message": "Subscription will be cancelled at the end of the billing period",
                "end_date": datetime.fromtimestamp(subscription.current_period_end).isoformat(),
            }
        )

    except stripe.error.StripeError as e:
        logger.error(f"Stripe cancellation error: {str(e)}")
        return jsonify({"error": "Failed to cancel subscription"}), 500
    except Exception as e:
        logger.error(f"Cancellation error: {str(e)}")
        return jsonify({"error": "Failed to process cancellation"}), 500


@payments_bp.route("/webhook", methods=["POST"])
def stripe_webhook():
    """Handle Stripe webhook events"""
    payload = request.get_data()
    sig_header = request.headers.get("Stripe-Signature")

    if not STRIPE_WEBHOOK_SECRET:
        logger.warning("Webhook secret not configured")
        return jsonify({"received": True}), 200

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, STRIPE_WEBHOOK_SECRET)
    except ValueError:
        logger.error("Invalid webhook payload")
        return jsonify({"error": "Invalid payload"}), 400
    except stripe.error.SignatureVerificationError:
        logger.error("Invalid webhook signature")
        return jsonify({"error": "Invalid signature"}), 400

    # Handle different event types
    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        handle_checkout_completed(session)

    elif event["type"] == "customer.subscription.updated":
        subscription = event["data"]["object"]
        handle_subscription_updated(subscription)

    elif event["type"] == "customer.subscription.deleted":
        subscription = event["data"]["object"]
        handle_subscription_deleted(subscription)

    elif event["type"] == "invoice.payment_succeeded":
        invoice = event["data"]["object"]
        handle_payment_succeeded(invoice)

    return jsonify({"received": True}), 200


def handle_checkout_completed(session):
    """Handle successful checkout"""
    try:
        user_id = session["metadata"]["user_id"]
        plan = session["metadata"]["plan"]

        user = User.query.get(user_id)
        if not user:
            logger.error(f"User {user_id} not found for checkout session")
            return

        # Update user subscription
        user.subscription_tier = plan
        user.subscription_status = "active"
        user.stripe_subscription_id = session["subscription"]
        user.credits_balance = -1  # Unlimited

        # Set subscription end date (will be updated by subscription webhook)
        user.subscription_end_date = datetime.now(timezone.utc) + timedelta(days=30)

        db.session.commit()
        logger.info(f"User {user.email} upgraded to {plan}")

    except Exception as e:
        logger.error(f"Error handling checkout: {str(e)}")


def handle_subscription_updated(subscription):
    """Handle subscription updates"""
    try:
        user = User.query.filter_by(stripe_subscription_id=subscription["id"]).first()
        if not user:
            return

        # Update subscription status
        user.subscription_status = subscription["status"]

        if subscription["status"] == "active":
            user.subscription_end_date = datetime.fromtimestamp(subscription["current_period_end"])

        db.session.commit()
        logger.info(f"Updated subscription for {user.email}: {subscription['status']}")

    except Exception as e:
        logger.error(f"Error updating subscription: {str(e)}")


def handle_subscription_deleted(subscription):
    """Handle subscription cancellation"""
    try:
        user = User.query.filter_by(stripe_subscription_id=subscription["id"]).first()
        if not user:
            return

        # Downgrade to free tier
        user.subscription_tier = "free"
        user.subscription_status = "cancelled"
        user.stripe_subscription_id = None
        user.credits_balance = 3

        db.session.commit()
        logger.info(f"Cancelled subscription for {user.email}")

    except Exception as e:
        logger.error(f"Error handling subscription deletion: {str(e)}")


def handle_payment_succeeded(invoice):
    """Record successful payment"""
    try:
        customer_id = invoice["customer"]
        user = User.query.filter_by(stripe_customer_id=customer_id).first()
        if not user:
            return

        # Record payment
        payment = Payment(
            user_id=user.id,
            amount=invoice["amount_paid"] / 100,  # Convert from cents
            currency=invoice["currency"],
            stripe_payment_id=invoice["payment_intent"],
            status="completed",
            description=f"Subscription payment for {user.subscription_tier}",
        )
        db.session.add(payment)
        db.session.commit()

        logger.info(f"Recorded payment of ${payment.amount} for {user.email}")

    except Exception as e:
        logger.error(f"Error recording payment: {str(e)}")

@payments_bp.route("/conversion-analytics")
@login_required
def conversion_analytics():
    """Get conversion analytics for admin/analytics dashboard"""
    if not current_user.is_premium():  # Or add admin check
        return jsonify({"error": "Unauthorized"}), 403
    
    # Calculate conversion metrics
    total_users = User.query.count()
    paid_users = User.query.filter(
        User.subscription_tier.in_(["pro", "premium"]),
        User.subscription_status == "active"
    ).count()
    
    conversion_rate = (paid_users / total_users * 100) if total_users > 0 else 0
    
    # Get conversion events from last 30 days
    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
    recent_conversions = UsageLog.query.filter(
        UsageLog.action.like("conversion_%"),
        UsageLog.created_at >= thirty_days_ago
    ).all()
    
    # Calculate MRR
    pro_users = User.query.filter(
        User.subscription_tier == "pro",
        User.subscription_status == "active"
    ).count()
    premium_users = User.query.filter(
        User.subscription_tier == "premium",
        User.subscription_status == "active"
    ).count()
    
    mrr = (pro_users * PRICING_PLANS["pro"]["monthly_price"] + 
           premium_users * PRICING_PLANS["premium"]["monthly_price"])
    
    return jsonify({
        "metrics": {
            "total_users": total_users,
            "paid_users": paid_users,
            "conversion_rate": round(conversion_rate, 2),
            "mrr": round(mrr, 2),
            "pro_subscribers": pro_users,
            "premium_subscribers": premium_users
        },
        "recent_events": len(recent_conversions),
        "goal_progress": {
            "target_subscribers": 10000,
            "current_subscribers": paid_users,
            "progress_percentage": round((paid_users / 10000) * 100, 2),
            "target_mrr": 100000,
            "current_mrr": round(mrr, 2),
            "mrr_progress_percentage": round((mrr / 100000) * 100, 2)
        }
    })


@payments_bp.route("/usage")
@login_required
def get_usage():
    """Get user's credit usage and limits"""
    return jsonify(
        {
            "subscription_tier": current_user.subscription_tier,
            "subscription_status": current_user.subscription_status,
            "credits_balance": current_user.credits_balance,
            "unlimited": current_user.credits_balance == -1,
            "subscription_end_date": (
                current_user.subscription_end_date.isoformat()
                if current_user.subscription_end_date
                else None
            ),
        }
    )


# Utility functions
def check_user_credits(user):
    """Check if user has available credits"""
    # Check if user has active premium subscription (unlimited credits)
    if user.subscription_tier in ["pro", "premium"] and user.subscription_status == "active":
        # Verify subscription hasn't expired (None means unlimited/no expiry)
        if user.subscription_end_date is None or user.subscription_end_date > datetime.now(
            timezone.utc
        ):
            return True  # Unlimited credits for active subscribers
        else:
            # Subscription expired, downgrade user
            user.subscription_tier = "free"
            user.subscription_status = "expired"
            user.credits_balance = 0  # Reset to free tier
            db.session.commit()

    # Check free tier credits
    return user.credits_balance > 0


def deduct_credit(user, amount=1):
    """Deduct credits from user's balance"""
    # Check if user has active premium subscription (unlimited credits)
    if user.subscription_tier in ["pro", "premium"] and user.subscription_status == "active":
        # If no end date, subscription is unlimited (e.g., admin users)
        if user.subscription_end_date is None:
            return True  # Unlimited credits for admin/unlimited subscribers
        # If there is an end date, verify subscription hasn't expired
        if user.subscription_end_date and user.subscription_end_date > datetime.now(timezone.utc):
            return True  # Unlimited credits for active subscribers
        else:
            # Subscription expired, downgrade user
            user.subscription_tier = "free"
            user.subscription_status = "expired"
            user.credits_balance = 0  # Reset to free tier
            db.session.commit()

    # Check free tier credits
    if user.credits_balance >= amount:
        user.credits_balance -= amount
        db.session.commit()
        return True
    return False


def refill_monthly_credits():
    """Refill credits for free tier users at the start of each month"""
    from datetime import datetime, timezone

    from app.models import User, db

    # Get all free tier users
    free_users = User.query.filter_by(subscription_tier="free").all()

    refilled_count = 0
    for user in free_users:
        # Give free users 3 credits per month
        if user.credits_balance < 3:
            user.credits_balance = 3
            refilled_count += 1

    if refilled_count > 0:
        db.session.commit()
        logger.info(f"Refilled credits for {refilled_count} free tier users")

    return refilled_count


def add_credits(user, amount):
    """Add credits to user's balance (for credit purchases)"""
    user.credits_balance += amount
    db.session.commit()
    logger.info(f"Added {amount} credits to user {user.email}")
    return True

def get_monthly_usage_count(user_id):
    """Get user's meal plan usage count for current month"""
    start_of_month = datetime.now(timezone.utc).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return UsageLog.query.filter(
        UsageLog.user_id == user_id,
        UsageLog.action == "meal_plan_generated",
        UsageLog.created_at >= start_of_month
    ).count()

def get_plans_generated_today():
    """Get total meal plans generated today (social proof)"""
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    return UsageLog.query.filter(
        UsageLog.action == "meal_plan_generated",
        UsageLog.created_at >= today
    ).count()

def get_recent_success_metrics():
    """Get recent success metrics for social proof"""
    return {
        "active_subscribers": User.query.filter(
            User.subscription_tier.in_(["pro", "premium"]),
            User.subscription_status == "active"
        ).count(),
        "plans_this_week": UsageLog.query.filter(
            UsageLog.action == "meal_plan_generated",
            UsageLog.created_at >= datetime.now(timezone.utc) - timedelta(days=7)
        ).count()
    }

@payments_bp.route("/success")
@login_required
def payment_success():
    """Handle successful payment and track conversion"""
    session_id = request.args.get("session_id")
    plan = request.args.get("plan")
    
    if session_id and STRIPE_AVAILABLE:
        try:
            # Verify session with Stripe
            session = stripe.checkout.Session.retrieve(session_id)
            if session.payment_status == "paid":
                # Track successful conversion
                track_conversion_event(current_user.id, "converted_successfully", {
                    "plan": plan,
                    "session_id": session_id,
                    "amount_paid": session.amount_total / 100 if session.amount_total else 0
                })
        except Exception as e:
            logger.error(f"Error verifying payment success: {e}")
    
    return redirect(url_for("main.dashboard", upgraded="true", plan=plan))

@payment_bp.route("/test-checkout/<session_id>")
@login_required
def test_checkout(session_id):
    """Test checkout page for development mode."""
    from app.services.test_payment_provider import test_provider
    from flask import render_template_string
    
    try:
        # Get session details
        session = test_provider.retrieve_checkout_session(session_id)
        plan = session.get('plan', 'unknown')
        amount = session.get('amount_total', 0)
        
        # Simple inline template for test checkout
        template = '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Test Checkout - Cibozer</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
                .checkout-container { max-width: 500px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #2ECC71; }
                .plan-info { background: #e8f5e9; padding: 15px; border-radius: 5px; margin: 20px 0; }
                .test-notice { background: #fff3cd; padding: 15px; border-radius: 5px; margin: 20px 0; border: 2px solid #ffc107; }
                .btn { background: #2ECC71; color: white; padding: 12px 30px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; text-decoration: none; display: inline-block; }
                .btn:hover { background: #27AE60; }
                .btn-cancel { background: #95a5a6; margin-left: 10px; }
                .test-cards { background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0; }
                .card-number { font-family: monospace; font-size: 18px; color: #2c3e50; }
            </style>
        </head>
        <body>
            <div class="checkout-container">
                <h1>🧪 Test Checkout</h1>
                
                <div class="test-notice">
                    <strong>⚠️ TEST MODE ACTIVE</strong><br>
                    This is a simulated checkout. No real payment will be processed.
                </div>
                
                <div class="plan-info">
                    <h2>{{ plan|upper }} Plan</h2>
                    <p>Price: <strong>${{ "%.2f"|format(amount) }}/month</strong></p>
                </div>
                
                <div class="test-cards">
                    <p><strong>Test Card Numbers:</strong></p>
                    <p>✅ Success: <span class="card-number">4242 4242 4242 4242</span></p>
                    <p>Any expiry date, any CVC, any ZIP</p>
                </div>
                
                <div style="margin-top: 30px;">
                    <a href="{{ url_for('payment.test_payment_success', plan=plan, session_id=session_id) }}" class="btn">
                        Complete Test Payment
                    </a>
                    <a href="{{ url_for('payment.payment_cancelled', plan=plan) }}" class="btn btn-cancel">
                        Cancel
                    </a>
                </div>
            </div>
        </body>
        </html>
        '''
        
        return render_template_string(
            template,
            session_id=session_id,
            plan=plan,
            amount=amount / 100,  # Convert cents to dollars
            url_for=url_for
        )
    except Exception as e:
        flash(f"Invalid checkout session: {str(e)}", "error")
        return redirect(url_for('main.dashboard'))

@payment_bp.route("/test-success")
@login_required
def test_payment_success():
    """Handle successful test payment."""
    from app.services.test_payment_provider import test_provider
    
    plan = request.args.get('plan', 'pro')
    session_id = request.args.get('session_id')
    
    # Update user subscription
    current_user.subscription_tier = plan
    current_user.subscription_status = 'active'
    current_user.subscription_end_date = datetime.now(timezone.utc) + timedelta(days=30)
    
    # Set credits based on plan
    if plan == 'pro':
        current_user.credits_balance = 100
    elif plan == 'premium':
        current_user.credits_balance = 500
    
    db.session.commit()
    
    # Track conversion
    track_conversion_event(current_user.id, "converted_test_mode", {
        "plan": plan,
        "session_id": session_id
    })
    
    flash(f"🎉 TEST MODE: Successfully upgraded to {plan.title()} plan!", "success")
    return redirect(url_for('main.dashboard'))

@payments_bp.route("/cancelled")
@login_required
def payment_cancelled():
    """Handle cancelled payment and track for recovery"""
    plan = request.args.get("plan")
    source = request.args.get("source")
    
    # Track cancellation for recovery campaigns
    track_conversion_event(current_user.id, "checkout_abandoned", {
        "plan": plan,
        "source": source,
        "abandonment_stage": "checkout"
    })
    
    return redirect(url_for("auth.upgrade", abandoned="true", plan=plan))

@payments_bp.route("/retry-checkout", methods=["POST"])
@login_required
def retry_checkout():
    """Allow users to retry failed/abandoned checkout"""
    data = request.get_json()
    plan = data.get("plan")
    
    # Offer discount for retry
    discount_percentage = 10  # 10% discount for retry
    
    track_conversion_event(current_user.id, "checkout_retry", {
        "plan": plan,
        "discount_offered": discount_percentage
    })
    
    return jsonify({
        "success": True,
        "discount_percentage": discount_percentage,
        "message": f"Special offer: {discount_percentage}% off your first month!"
    })

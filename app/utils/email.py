"""
Email utility functions for sending transactional and retention emails
"""

import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import current_app
from typing import Optional, List

logger = logging.getLogger(__name__)


def send_email(to: str, subject: str, body: str, 
               cc: Optional[List[str]] = None,
               bcc: Optional[List[str]] = None,
               html: bool = True) -> bool:
    """
    Send an email using configured SMTP settings
    
    Args:
        to: Recipient email address
        subject: Email subject
        body: Email body (HTML or plain text)
        cc: Optional list of CC recipients
        bcc: Optional list of BCC recipients
        html: Whether body is HTML (default True)
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    try:
        # Get email configuration
        smtp_server = current_app.config.get('MAIL_SERVER', 'smtp.gmail.com')
        smtp_port = current_app.config.get('MAIL_PORT', 587)
        smtp_username = current_app.config.get('MAIL_USERNAME')
        smtp_password = current_app.config.get('MAIL_PASSWORD')
        from_email = current_app.config.get('MAIL_DEFAULT_SENDER', smtp_username)
        
        if not smtp_username or not smtp_password:
            logger.warning("Email configuration missing, skipping email send")
            return False
        
        # Create message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = from_email
        msg['To'] = to
        
        if cc:
            msg['Cc'] = ', '.join(cc)
        
        # Add body
        if html:
            # Wrap HTML body with basic template if not already formatted
            if not body.startswith('<html'):
                body = f"""
                <html>
                <head>
                    <style>
                        body {{
                            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                            line-height: 1.6;
                            color: #333;
                            max-width: 600px;
                            margin: 0 auto;
                            padding: 20px;
                        }}
                        h1, h2, h3 {{
                            color: #2c3e50;
                        }}
                        a {{
                            color: #3498db;
                            text-decoration: none;
                        }}
                        .footer {{
                            margin-top: 40px;
                            padding-top: 20px;
                            border-top: 1px solid #e0e0e0;
                            font-size: 12px;
                            color: #666;
                        }}
                    </style>
                </head>
                <body>
                    {body}
                    <div class="footer">
                        <p>© 2024 Cibozer - AI-Powered Meal Planning</p>
                        <p>
                            <a href="{{{{ app_url }}}}/unsubscribe">Unsubscribe</a> | 
                            <a href="{{{{ app_url }}}}/preferences">Email Preferences</a>
                        </p>
                    </div>
                </body>
                </html>
                """
            
            part = MIMEText(body, 'html')
        else:
            part = MIMEText(body, 'plain')
        
        msg.attach(part)
        
        # Send email
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_username, smtp_password)
            
            # Prepare all recipients
            all_recipients = [to]
            if cc:
                all_recipients.extend(cc)
            if bcc:
                all_recipients.extend(bcc)
            
            server.send_message(msg, from_email, all_recipients)
        
        logger.info(f"Email sent successfully to {to} with subject: {subject}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to send email to {to}: {e}")
        return False


def send_welcome_email(user_email: str, user_name: str) -> bool:
    """Send welcome email to new user"""
    subject = "Welcome to Cibozer! 🎉"
    
    body = f"""
    <h2>Welcome to Cibozer, {user_name}!</h2>
    
    <p>We're excited to have you join our community of meal planning enthusiasts!</p>
    
    <h3>Here's what you can do with Cibozer:</h3>
    <ul>
        <li>🍽️ Generate personalized meal plans in seconds</li>
        <li>🛒 Create automatic grocery lists</li>
        <li>📊 Track nutrition and calories</li>
        <li>📱 Access your plans anywhere</li>
    </ul>
    
    <p><strong>Get Started:</strong></p>
    <p>You have 5 free meal plan credits to start. Create your first meal plan now!</p>
    
    <p style="text-align: center; margin: 30px 0;">
        <a href="{current_app.config.get('APP_URL', 'https://cibozer.com')}/create-meal-plan" 
           style="background: #2ecc71; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
            Create Your First Meal Plan
        </a>
    </p>
    
    <p>Need help? Just reply to this email and we'll be happy to assist!</p>
    
    <p>Happy meal planning!<br>
    The Cibozer Team</p>
    """
    
    return send_email(user_email, subject, body)


def send_password_reset_email(user_email: str, reset_token: str) -> bool:
    """Send password reset email"""
    subject = "Reset Your Cibozer Password"
    
    reset_url = f"{current_app.config.get('APP_URL', 'https://cibozer.com')}/auth/reset-password?token={reset_token}"
    
    body = f"""
    <h2>Password Reset Request</h2>
    
    <p>We received a request to reset your password for your Cibozer account.</p>
    
    <p>Click the button below to reset your password:</p>
    
    <p style="text-align: center; margin: 30px 0;">
        <a href="{reset_url}" 
           style="background: #3498db; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
            Reset Password
        </a>
    </p>
    
    <p>Or copy and paste this link into your browser:</p>
    <p>{reset_url}</p>
    
    <p><strong>This link will expire in 1 hour for security reasons.</strong></p>
    
    <p>If you didn't request this password reset, you can safely ignore this email.</p>
    
    <p>Best regards,<br>
    The Cibozer Team</p>
    """
    
    return send_email(user_email, subject, body)


def send_subscription_confirmation_email(user_email: str, user_name: str, 
                                        subscription_tier: str) -> bool:
    """Send subscription confirmation email"""
    subject = f"Welcome to Cibozer {subscription_tier.title()}! ✨"
    
    features = {
        "pro": [
            "Unlimited meal plan generation",
            "PDF export for easy printing",
            "Advanced customization options",
            "Priority email support"
        ],
        "premium": [
            "Everything in Pro",
            "Video content generation",
            "Family meal planning",
            "Exclusive recipes",
            "Priority phone support"
        ]
    }
    
    tier_features = features.get(subscription_tier.lower(), features["pro"])
    
    body = f"""
    <h2>Congratulations, {user_name}! 🎉</h2>
    
    <p>Your Cibozer {subscription_tier.title()} subscription is now active!</p>
    
    <h3>Your {subscription_tier.title()} Benefits:</h3>
    <ul>
        {"".join(f"<li>✅ {feature}</li>" for feature in tier_features)}
    </ul>
    
    <p><strong>What's Next?</strong></p>
    <p>Start creating unlimited meal plans and exploring all your new features!</p>
    
    <p style="text-align: center; margin: 30px 0;">
        <a href="{current_app.config.get('APP_URL', 'https://cibozer.com')}/dashboard" 
           style="background: #9b59b6; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
            Go to Dashboard
        </a>
    </p>
    
    <p>Thank you for choosing Cibozer {subscription_tier.title()}!</p>
    
    <p>Happy meal planning!<br>
    The Cibozer Team</p>
    """
    
    return send_email(user_email, subject, body)


def send_credit_warning_email(user_email: str, user_name: str, 
                             credits_remaining: int) -> bool:
    """Send warning when user is running low on credits"""
    subject = "⚠️ You're running low on meal planning credits"
    
    body = f"""
    <h2>Hi {user_name},</h2>
    
    <p>You have <strong>{credits_remaining} credit{'s' if credits_remaining != 1 else ''}</strong> remaining.</p>
    
    <p>Don't let your meal planning journey stop!</p>
    
    <h3>Upgrade to Pro for:</h3>
    <ul>
        <li>✨ Unlimited meal plans</li>
        <li>📄 PDF exports</li>
        <li>🎯 Advanced features</li>
        <li>💬 Priority support</li>
    </ul>
    
    <p style="text-align: center; margin: 30px 0;">
        <a href="{current_app.config.get('APP_URL', 'https://cibozer.com')}/auth/upgrade" 
           style="background: #e74c3c; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
            Upgrade Now - 20% Off First Month
        </a>
    </p>
    
    <p>Questions? Reply to this email and we'll help you choose the right plan.</p>
    
    <p>Best regards,<br>
    The Cibozer Team</p>
    """
    
    return send_email(user_email, subject, body)
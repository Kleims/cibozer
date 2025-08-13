"""Database models package."""

from app.extensions import db

from .error_log import ErrorLog
from .meal_plan import MealPlanShare, SavedMealPlan, SharedMealPlan
from .payment import Payment, PricingPlan
from .usage import APIKey, UsageLog
from .user import User
from .user_preferences import UserPreferences, OnboardingProgress

__all__ = [
    "db",
    "User",
    "Payment",
    "PricingPlan",
    "SavedMealPlan",
    "SharedMealPlan",
    "MealPlanShare",
    "UsageLog",
    "APIKey",
    "ErrorLog",
    "UserPreferences",
    "OnboardingProgress",
]

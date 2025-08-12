"""Root-level models for backward compatibility."""

# Import all models from the app.models package
from app.models import User, SavedMealPlan, Payment, UsageLog, SharedMealPlan, ErrorLog

# Re-export for backward compatibility
__all__ = ['User', 'SavedMealPlan', 'Payment', 'UsageLog', 'SharedMealPlan', 'ErrorLog']
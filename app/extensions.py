"""Flask extensions initialization."""

from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_login import LoginManager
from flask_mail import Mail
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",
)
mail = Mail()
cache = Cache()
csrf = CSRFProtect()


def init_extensions(app):
    """Initialize Flask extensions."""
    db.init_app(app)
    login_manager.init_app(app)
    limiter.init_app(app)
    mail.init_app(app)
    
    # Initialize cache with Redis fallback to simple cache
    try:
        cache.init_app(app, config={
            'CACHE_TYPE': app.config.get('CACHE_TYPE', 'simple'),
            'CACHE_REDIS_URL': app.config.get('CACHE_REDIS_URL'),
            'CACHE_DEFAULT_TIMEOUT': app.config.get('CACHE_DEFAULT_TIMEOUT', 300)
        })
        app.logger.info(f"Cache initialized with type: {app.config.get('CACHE_TYPE', 'simple')}")
    except Exception as e:
        app.logger.warning(f"Redis cache failed, falling back to simple cache: {e}")
        cache.init_app(app, config={'CACHE_TYPE': 'simple'})
    
    csrf.init_app(app)

    # Configure login manager
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"

    # User loader callback
    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User

        return User.query.get(int(user_id))

    return None

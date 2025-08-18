"""Default configuration settings."""
import os
from datetime import timedelta
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()

class Config:
    """Base configuration."""
    
    # Basic Flask config - SECURITY: Must set SECRET_KEY environment variable
    SECRET_KEY = os.environ.get('SECRET_KEY')
    if not SECRET_KEY:
        import secrets
        SECRET_KEY = secrets.token_urlsafe(32)
        print("WARNING: SECRET_KEY not set! Using randomly generated key. Set SECRET_KEY environment variable for production.")
    DEBUG = False
    TESTING = False
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///cibozer.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 20,  # Increased for better performance
        'max_overflow': 30,  # Allow up to 50 total connections
        'pool_recycle': 1800,  # Recycle connections every 30 minutes
        'pool_pre_ping': True,  # Verify connections before use
        'pool_timeout': 20,  # Faster timeout for better responsiveness
        'pool_reset_on_return': 'commit',  # Reset connections on return
        'echo': False,  # Disable SQL logging in production
        'future': True,  # Use SQLAlchemy 2.0 style
        'connect_args': {
            'timeout': 20,  # Query timeout in seconds (SQLite)
            'check_same_thread': False,  # Allow SQLite to be used across threads
            'isolation_level': None,  # Use autocommit mode for better performance
            'cached_statements': 100,  # Cache prepared statements
        } if 'sqlite' in (os.environ.get('DATABASE_URL') or 'sqlite:///cibozer.db') else {
            'connect_timeout': 20,  # Connection timeout for PostgreSQL/MySQL
            'server_side_cursors': False,  # Disable server-side cursors for better timeout handling
            'pool_reset_on_return': 'commit',  # Reset connection state
            'application_name': 'Cibozer-Performance',  # For connection identification
            'statement_timeout': 30000,  # 30 second statement timeout (PostgreSQL)
            'tcp_keepalives_idle': 600,  # TCP keepalive settings
            'tcp_keepalives_interval': 30,
            'tcp_keepalives_count': 3,
        }
    }
    
    # Security
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    
    # File uploads
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = 'static/uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf'}
    
    # Rate limiting
    RATELIMIT_STORAGE_URL = os.environ.get('REDIS_URL') or 'memory://'
    
    # Email configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', '587'))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER', 'noreply@cibozer.com')
    
    # Stripe configuration
    STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')
    STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY')
    STRIPE_WEBHOOK_SECRET = os.environ.get('STRIPE_WEBHOOK_SECRET')
    
    # OpenAI configuration
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    
    # Cache configuration - Redis for performance
    CACHE_TYPE = 'RedisCache'
    CACHE_REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    CACHE_DEFAULT_TIMEOUT = 3600  # 1 hour for templates
    
    # Cache timeouts for different data types
    CACHE_TIMEOUT_MEAL_TEMPLATES = 3600  # 1 hour
    CACHE_TIMEOUT_GENERATED_PLANS = 900  # 15 minutes  
    CACHE_TIMEOUT_USER_PREFERENCES = 1800  # 30 minutes
    CACHE_TIMEOUT_DIET_FILTERS = 7200  # 2 hours
    
    # Logging
    LOG_TO_STDOUT = os.environ.get('LOG_TO_STDOUT', 'false').lower() in ['true', 'on', '1']
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    
    # Application specific
    MEALS_PER_PAGE = 10
    FREE_CREDITS = 3
    PRO_PRICE = 999  # $9.99 in cents
    PREMIUM_PRICE = 1999  # $19.99 in cents
    
    # Video generation
    VIDEO_OUTPUT_DIR = 'static/videos'
    VIDEO_CLEANUP_DAYS = 7
    
    # PDF generation
    PDF_OUTPUT_DIR = 'static/pdfs'
    PDF_CLEANUP_DAYS = 30
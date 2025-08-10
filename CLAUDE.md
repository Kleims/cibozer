# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Cibozer - AI Meal Planning SaaS Application

## Project Overview
Cibozer is a production Flask application for AI-powered meal planning with subscription tiers and premium features. This is a complete SaaS platform with payment processing, user authentication, and advanced meal optimization algorithms.

## Core Architecture

### Application Structure
- **Main Entry**: `app.py` - Flask application with blueprints architecture
- **Blueprints**: 
  - `auth.py` - Authentication (login, registration, password reset)
  - `admin.py` - Admin dashboard with analytics
  - `payments.py` - Stripe payment processing
  - `share_routes.py` - Meal plan sharing functionality
- **Enhanced Meal Planning System**:
  - `mega_template_integration.py` - Master collection of 90+ meal templates
  - `flexible_meal_optimizer.py` - Advanced meal optimizer with user preference filtering
  - `user_preferences_system.py` - Comprehensive filtering and customization system
  - `enhanced_recipe_optimizer.py` - Recipe-based optimizer with cultural authenticity
  - `smart_meal_rotation.py` - Intelligent anti-repetition system
  - `nutrition_data_enhanced.py` - Enhanced nutrition database with sodium/fiber tracking
- **Meal Template Collections** (90+ Total Recipes):
  - `enhanced_meal_templates.py` - 16 cuisine-specific meals with full recipes
  - `simple_everyday_meals.py` - 12 simple, familiar comfort foods
  - `breakfast_expansion_templates.py` - 15 international breakfast options
  - `lunch_expansion_templates.py` - 14 diverse lunch recipes
  - `dinner_expansion_templates.py` - 16 comprehensive dinner options
  - `snack_and_dessert_templates.py` - 17 snacks and light desserts
- **Legacy Services**:
  - `meal_optimizer.py` - Original AI meal planning engine
  - `pdf_generator.py` - PDF export service using ReportLab
  - `video_service.py` / `video_generator.py` - Video generation for social media
  - `social_media_uploader.py` - Upload to YouTube/TikTok/Instagram

### Data Models (`models.py`)
- **User**: Authentication, subscription tracking, credits system
- **SavedMealPlan**: Stored meal plans with JSON data
- **Payment**: Transaction records
- **SharedMealPlan**: Public sharing with unique URLs
- **UsageLog**: Analytics and tracking

## Commands

### Development
```bash
# Run development server
python app.py
# OR
python run.py
# OR (for production-like)
python wsgi.py

# Run with specific port
PORT=5001 python app.py

# Windows development server with process management
start_dev.bat

# Stop development server
stop_dev.bat

# Initialize database
python -c "from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all()"

# Create admin user (requires ADMIN_PASSWORD env var)
export ADMIN_PASSWORD=your-secure-password
python create_admin.py

# Run specific utility scripts
python scripts/setup_admin.py          # Alternative admin setup
python agents/apex.py                  # Advanced project automation
python demo_flexible_features.py      # Demo meal planning features
```

### Testing
```bash
# Run full test suite with coverage (90% requirement)
pytest --cov=app --cov-report=html --cov-report=term-missing --cov-fail-under=90

# Run specific test file
pytest tests/test_app.py -v

# Run by test markers
pytest -m "not slow"          # Skip slow tests
pytest -m integration         # Integration tests only
pytest -m security           # Security tests only
pytest -m unit               # Unit tests only
pytest -m payment            # Payment tests only
```

### Code Quality
```bash
# Format code (configured in pyproject.toml)
black app/ tests/ --line-length 100

# Sort imports
isort app/ tests/ --profile black

# Lint code
flake8 app/ tests/ --max-line-length=100 --extend-ignore=E203,W503

# Type checking
mypy app/ --ignore-missing-imports

# Security scan
bandit -r app/ --skip B101

# Check dependencies for vulnerabilities
safety check
```

### Pre-commit Hooks
```bash
# Install and setup pre-commit hooks
pip install pre-commit
pre-commit install

# Run all hooks on all files
pre-commit run --all-files

# Update hooks to latest versions
pre-commit autoupdate
```

### Docker Development
```bash
# Build and run with Docker Compose (includes PostgreSQL, Redis, Nginx)
docker-compose up --build

# Production build
docker build --target production -t cibozer:prod .

# Development with hot reload
docker-compose -f docker-compose.yml -f docker-compose.override.yml up
```

### Launch Automation Scripts
```bash
# Run complete launch automation (5 phases)
python launch_automation.py

# Run specific phase
python launch_automation.py --phase 2

# Check automation status
python launch_automation.py --status

# Key individual scripts
python scripts/security_audit.py --fix-secrets
python scripts/migrate_to_postgres.py
python scripts/generate_tests.py --target-coverage 95
python scripts/create_api_docs.py --format openapi
```

## Critical Implementation Details

### URL Routing
Always use blueprint prefixes for URL generation:
- `url_for('main.index')` - Main routes
- `url_for('auth.login')` - Auth routes
- `url_for('admin.dashboard')` - Admin routes
- `url_for('payment.checkout')` - Payment routes

### Security Requirements
- CSRF protection enabled on all forms via Flask-WTF
- Password hashing with bcrypt
- Rate limiting on API endpoints (Flask-Limiter)
- Security headers in middleware.py
- Input validation on all user inputs

### Payment Integration
- Stripe integration in `payments.py`
- Webhook handling for subscription events
- Price IDs configured in environment:
  - `STRIPE_PRICE_ID_PRO` - Pro tier ($9.99/mo)
  - `STRIPE_PRICE_ID_PREMIUM` - Premium tier ($19.99/mo)

### Subscription Tiers
- **Free**: 5 meal plans after registration
- **Pro**: Unlimited plans + PDF export
- **Premium**: All Pro features + video generation

### Meal Optimization Algorithm
The `meal_optimizer.py` uses:
- Mathematical optimization with convergence thresholds
- Nutritional database in `nutrition_data.py`
- Support for multiple cuisines and dietary restrictions
- Ingredient substitution system
- Seasonal ingredient awareness

## Environment Configuration

### Required for Production
```bash
SECRET_KEY=<secure-random-key>  # Generate: python -c "import secrets; print(secrets.token_urlsafe(64))"
DATABASE_URL=postgresql://...   # PostgreSQL for production
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=<secure-password>
```

### Complete Environment Setup (.env.example)
Copy `.env.example` to `.env` and configure:
```bash
# Stripe Payments
STRIPE_SECRET_KEY=sk_...
STRIPE_PUBLISHABLE_KEY=pk_...
STRIPE_WEBHOOK_SECRET=whsec_...
STRIPE_PRICE_ID_PRO=price_...
STRIPE_PRICE_ID_PREMIUM=price_...

# Email (SendGrid or Gmail)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Redis (for caching and queues)
REDIS_URL=redis://localhost:6379/0

# Development
FLASK_ENV=development
FLASK_DEBUG=true
TESTING=true  # For test runs
```

### Note on SECRET_KEY
- **Development**: Automatically generates a temporary key if not set
- **Production**: MUST be set or app will refuse to start
- **Testing**: Auto-generates to allow tests to run

## Enhanced Meal Planning System

### Comprehensive Recipe Collection (90+ Templates)
The system features a massive collection of recipes organized by meal type and cuisine:

- **Breakfast (25 options)**: American classics, international options, health-focused bowls
- **Lunch (22 options)**: International bowls, creative salads, soups, pasta dishes  
- **Dinner (24 options)**: Comfort foods, elegant mains, international cuisines
- **Snacks/Desserts (19 options)**: Protein snacks, healthy desserts, party foods

### Advanced User Preference System
- **Ingredient Filtering**: Include/exclude specific ingredients or categories
- **Time Constraints**: Filter by prep time (quick ≤15min to elaborate 60+min)
- **Difficulty Levels**: Very easy to hard recipes
- **Cuisine Preferences**: 27 different culinary traditions
- **Diet Types**: Standard, Vegetarian, Vegan, Mediterranean, Pescatarian, Keto
- **Nutritional Goals**: High protein, low sodium, high fiber, low carb
- **Equipment Filters**: Based on available kitchen equipment

### Key System Features
- **Smart Meal Rotation**: Prevents repetition, tracks user satisfaction
- **Cultural Authenticity**: Ensures appropriate meal combinations (no pasta for breakfast!)
- **Enhanced Nutrition Tracking**: Sodium and fiber monitoring with safety warnings
- **Recipe Structure**: Full cooking instructions, ingredient lists, cultural notes
- **Preset Profiles**: Busy Professional, Health Focused, Adventurous Eater, etc.

### Usage Examples
```python
# Generate flexible meal plan with preferences  
from flexible_meal_optimizer import generate_flexible_meal_plan
from user_preferences_system import UserPreferences

# Create user with allergies and time constraints
user_prefs = UserPreferences()
user_prefs.excluded_ingredients = {"dairy", "nuts"}
user_prefs.max_prep_time = 20  # Quick meals only
user_prefs.preferred_cuisines = {"mediterranean", "italian"}

plan = generate_flexible_meal_plan(
    calories=2000,
    diet_type="standard", 
    days=7,
    user_preferences=user_prefs
)

# Access comprehensive meal templates
from mega_template_integration import MEGA_MEAL_TEMPLATES
vietnamese_pho = MEGA_MEAL_TEMPLATES['vietnamese_pho_bowl']
print(vietnamese_pho['cooking_instructions'])  # Full recipe steps
```

## Testing Strategy

- **Unit Tests**: Models, services, utilities, meal optimization algorithms  
- **Integration Tests**: API endpoints, database operations, meal generation
- **E2E Tests**: Full user workflows, meal plan creation
- **Performance Tests**: Load testing, template search optimization  
- **Security Tests**: SQL injection, XSS, CSRF protection
- **Nutrition Tests**: Sodium/fiber validation, dietary compliance

Test coverage target: 90%+

## Database Migrations

Using Flask-Migrate:
```bash
flask db init
flask db migrate -m "Description"
flask db upgrade
```

## Production Deployment

### CI/CD Pipeline (GitHub Actions)
- **Continuous Integration**: `.github/workflows/ci.yml`
  - Code quality checks (Black, isort, Flake8, MyPy)
  - Security scans (Safety, Bandit, Trivy)
  - Test suite with PostgreSQL/Redis services
  - Docker build verification
  - Runs on push to `main`/`develop` branches

- **Production Deployment**: `.github/workflows/deploy.yml`
  - Multi-stage deployment with approval gates
  - Blue-green deployment patterns
  - Database migrations
  - Health checks and rollback capabilities

### Deployment Platforms
- **Railway**: `railway.json` - Automated PostgreSQL/Redis plugins
- **Render**: `render.yaml` - Auto-scaling with health checks
- **Vercel**: `vercel.json` - Serverless deployment
- **Heroku**: `Procfile` - Gunicorn with multiple workers
- **Docker**: Multi-stage Dockerfile with production optimizations

### Production Commands
```bash
# Production startup
python start_production.sh

# Gunicorn direct
gunicorn wsgi:application -w 4 -b 0.0.0.0:8000

# Docker production
docker build --target production -t cibozer:prod .
docker run -p 8000:8000 --env-file .env cibozer:prod
```

## Development Priorities

1. **Quality First**: This is a production application - no stubs or placeholders
2. **Test Coverage**: Keep tests passing, aim for 90%+ coverage
3. **Security**: Follow security best practices, never expose secrets
4. **Performance**: Optimize database queries, use caching where appropriate
5. **User Experience**: Clean UI, proper error handling, loading states

## Common Troubleshooting

### Import Errors
- **`simple_video_generator` missing**: File should be in root directory (restored from `/old_experimental_files/` if needed)
- **Circular imports**: Check blueprint registration order in `app/__init__.py`
- **Models import fails**: Use `from app.models import User` not `from models import User`

### Configuration Issues
- **SECRET_KEY error**: Set `export SECRET_KEY=your-key` or use development mode
- **Admin login fails**: Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` environment variables
- **Database not found**: Run database initialization command

### API Errors
- **415 Unsupported Media Type**: Check Content-Type headers in API requests
- **CSRF Token Missing**: Ensure forms include `{{ csrf_token() }}`
- **Rate limiting**: Free users limited to 5 requests per minute

### Deployment Issues
- **Railway/Render fails**: Ensure all required environment variables are set
- **Stripe not working**: Check webhook configuration and keys
- **Static files 404**: Check `static/` directory structure

## Project Configuration Files

### Key Configuration Files
- **pyproject.toml**: Modern Python project configuration with build system, testing, linting, and tool settings
- **.pre-commit-config.yaml**: Comprehensive pre-commit hooks for code quality
- **pytest.ini**: Test configuration with markers and coverage settings
- **.coveragerc**: Coverage configuration with 90% requirement
- **runtime.txt**: Python 3.11.0 specification

### Launch Automation System
The `scripts/` directory contains 40+ automation scripts organized in 5 phases:
- **Phase 1**: Security audit, PostgreSQL migration, environment setup
- **Phase 2**: Test generation, performance optimization, API documentation
- **Phase 3**: User onboarding, notifications, gamification features
- **Phase 4**: Content generation, SEO optimization, analytics
- **Phase 5**: Beta recruitment, feedback systems, launch procedures

### Known Issues
- **Branch Mismatch**: Repository is on `automated-sync-20250805-174042` branch but CI/CD expects `main` branch
- **Video Generator**: Video generation requires `simple_video_generator.py` in root directory
- **Werkzeug Compatibility**: Fixed in requirements.txt (Werkzeug==2.3.7) for Flask-Login compatibility
- **GitHub Repository**: Main repository is at https://github.com/Kleims/cibozer-latest
- **Test Warnings**: Some test warnings about missing credentials (expected in development)

### Current Deployment Status
- **Railway**: Deployment configured with automatic PostgreSQL/Redis plugins
- **GitHub Integration**: Code synchronized to https://github.com/Kleims/cibozer-latest
- **Recent Fixes**: Werkzeug dependency issue resolved for Flask-Login compatibility

## Directory Structure Notes

### Key Directories
- **agents/**: Advanced automation system with apex.py orchestrator
- **app/**: Main Flask application with blueprints architecture
  - **app/models/**: Database models (User, SavedMealPlan, Payment, etc.)
  - **app/routes/**: Route blueprints for different features
  - **app/services/**: Business logic services (meal optimization, PDF generation)
  - **app/utils/**: Utility functions (security, decorators, validators)
- **scripts/**: 40+ automation scripts for deployment, testing, and maintenance
- **tests/**: Comprehensive test suite with 90%+ coverage target
- **static/**: Frontend assets (CSS, JS, compiled assets)
- **templates/**: Jinja2 HTML templates for all pages

### Root Level Files
- **app.py**: Main development server entry point
- **wsgi.py**: Production WSGI entry point for Gunicorn
- **meal_optimizer.py**: Core meal planning algorithm (legacy)
- **flexible_meal_optimizer.py**: Advanced meal optimizer with user preferences
- **mega_template_integration.py**: Master collection of 90+ meal templates
- **pdf_generator.py**: PDF export functionality using ReportLab
- **video_service.py**: Video generation for social media
- **simple_video_generator.py**: Simplified video generation (required for production)

## Enhanced Meal Template System

### Template Collections Overview
The system now includes 7 comprehensive template collections totaling 90+ recipes:

1. **Enhanced Meal Templates** (`enhanced_meal_templates.py`) - 16 templates
   - Cuisine-specific meals with full cultural authenticity
   - Examples: Mediterranean Shakshuka, Korean Bibimbap, Italian Caprese

2. **Simple Everyday Meals** (`simple_everyday_meals.py`) - 12 templates  
   - Familiar comfort foods and quick options
   - Examples: Basic Oatmeal, Grilled Chicken Salad, Ham & Cheese Sandwich

3. **Breakfast Expansion** (`breakfast_expansion_templates.py`) - 15 templates
   - International breakfast styles and health-focused options
   - Examples: Buttermilk Pancakes, Vietnamese Pho, Acai Bowl, French Croissant

4. **Lunch Expansion** (`lunch_expansion_templates.py`) - 14 templates
   - Diverse international lunch options and creative bowls
   - Examples: Vietnamese Pho, Thai Larb Salad, Power Grain Bowl, Caesar Salad

5. **Dinner Expansion** (`dinner_expansion_templates.py`) - 16 templates
   - Comfort food classics and international main courses  
   - Examples: Meatloaf, Osso Buco, General Tso's Chicken, Beef Stroganoff

6. **Snacks & Desserts** (`snack_and_dessert_templates.py`) - 17 templates
   - Healthy snacks, international bites, and light desserts
   - Examples: Japanese Onigiri, Mexican Elote, Chocolate Avocado Mousse

### Template Structure
Each template includes:
```python
{
    "name": "Vietnamese Chicken Pho",
    "meal_type": "lunch", 
    "cuisine": "vietnamese",
    "cooking_method": "simmered",
    "prep_time": 45,
    "difficulty": "medium",
    "equipment": ["large_pot", "strainer"],
    "tags": ["comfort_food", "warming", "aromatic"],
    "base_ingredients": [...],  # With amounts and units
    "cooking_instructions": [...],  # Step-by-step directions
    "nutrition_focus": "warming_protein_light",
    "cultural_notes": "Vietnamese national dish, perfect comfort food"
}
```

### Diet Coverage by Template Count
- **Standard Diet**: 78 total options across all meal types
- **Vegetarian**: 48 options with plant-based proteins
- **Vegan**: 31 options with no animal products  
- **Mediterranean**: 17 focused options emphasizing olive oil and vegetables
- **Pescatarian**: 30 options including fish and seafood
- **Keto**: 14 low-carb, high-fat options

### Quick Reference for Template Integration
```python
# Import the master collection
from mega_template_integration import MEGA_MEAL_TEMPLATES, get_mega_diet_options

# Get all breakfast options for vegetarian diet
breakfast_options = get_mega_diet_options('vegetarian', 'breakfast')

# Access specific template details  
pho_recipe = MEGA_MEAL_TEMPLATES['vietnamese_pho_bowl']
instructions = pho_recipe['cooking_instructions']  # Full step-by-step
```

## API Endpoints

Key endpoints to be aware of:
- `POST /api/generate-meal-plan` - Generate AI meal plan
- `GET /api/meal-plans` - List saved plans
- `POST /api/generate-video` - Create video content
- `POST /auth/register` - User registration
- `POST /payment/create-checkout-session` - Start payment flow
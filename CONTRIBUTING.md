# Contributing to Cibozer

Welcome to Cibozer! This guide will help you get up and running quickly with our clean, production-ready codebase.

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.8+
- Git
- Virtual environment tool (venv/conda/pipenv)

### Local Development Setup

```bash
# 1. Clone the repository
git clone https://github.com/Kleims/cibozer.git
cd cibozer

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment
cp .env.example .env
# Edit .env with your local settings (SECRET_KEY will auto-generate for dev)

# 5. Initialize database
python -c "from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all()"

# 6. Run the application
python app.py
```

Visit http://localhost:5000 - you should see Cibozer running!

## 🏗️ Architecture Overview

Our codebase follows a clean services architecture:

```
cibozer/
├── app/                    # Main Flask application
│   ├── models/            # Database models (User, MealPlan, Payment)
│   ├── routes/            # Blueprint routes (auth, main, admin, api)
│   ├── services/          # Business logic (meal optimization, PDF, video)
│   └── utils/             # Helper functions (security, validation)
├── tests/                 # Comprehensive test suite (90%+ coverage)
├── static/                # Frontend assets (CSS, JS)
├── templates/             # Jinja2 HTML templates
├── meal_templates/        # 90+ meal recipe templates
├── utilities/             # Development utilities and demos
└── scripts/               # Deployment and maintenance scripts
```

## 🧪 Running Tests

We maintain 90%+ test coverage. Always run tests before submitting PRs:

```bash
# Run full test suite
python -m pytest tests/ -v

# Run with coverage report
python -m pytest --cov=app --cov-report=html --cov-report=term-missing

# Run specific test file
python -m pytest tests/test_app.py -v

# Quick smoke test
python -m pytest tests/test_app.py::test_health_check -v
```

## 🎯 Key Services

### Meal Optimization
- **Primary**: `app/services/enhanced_meal_optimizer.py` - AI-powered meal planning
- **Templates**: `meal_templates/` - 90+ recipe collection organized by meal type

### User Management  
- **Models**: `app/models/user.py` - User authentication and subscription tracking
- **Routes**: `app/routes/auth.py` - Login, registration, password reset

### Payment Processing
- **Service**: `app/routes/payment.py` - Stripe integration for Pro/Premium tiers
- **Models**: `app/models/payment.py` - Transaction records

## 🛠️ Development Workflow

### Making Changes

1. **Create feature branch**: `git checkout -b feature/your-feature-name`
2. **Make changes**: Follow existing code patterns and architecture
3. **Test thoroughly**: Ensure all tests pass and add new tests for features
4. **Update documentation**: Update CLAUDE.md if changing architecture
5. **Submit PR**: Against `main` branch with clear description

### Code Style

```bash
# Format code (we use Black)
black app/ tests/ --line-length 100

# Sort imports
isort app/ tests/ --profile black

# Lint code
flake8 app/ tests/ --max-line-length=100 --extend-ignore=E203,W503

# Type checking (optional but encouraged)
mypy app/ --ignore-missing-imports
```

### Adding Features

**Meal Planning Features**:
- Add templates to `meal_templates/`
- Extend `EnhancedMealOptimizer` in `app/services/`
- Add tests to `tests/`

**API Endpoints**:
- Add routes to appropriate blueprint in `app/routes/`
- Follow existing patterns for auth, validation, error handling
- Add integration tests

**UI Features**:
- Templates in `templates/`
- Static assets in `static/`
- Follow Bootstrap 5 conventions

## 🚨 Important Guidelines

### Security
- Never commit API keys or secrets
- Always validate user inputs
- Use parameterized queries (SQLAlchemy ORM handles this)
- CSRF protection is enabled by default

### Database
- Use SQLAlchemy ORM (not raw SQL) for security
- Create migrations with `flask db migrate` for schema changes
- Test with both SQLite (dev) and PostgreSQL (production)

### Performance
- Services use lazy loading patterns
- Database queries are optimized with proper indexes
- Static files are compressed and cached

## 📋 Common Tasks

### Add New Meal Template
```python
# In meal_templates/your_new_collection.py
NEW_TEMPLATES = {
    "your_meal_name": {
        "name": "Delicious New Meal",
        "meal_type": "dinner",
        "cuisine": "italian", 
        "prep_time": 30,
        "base_ingredients": [...],
        "cooking_instructions": [...],
        "nutrition_focus": "balanced"
    }
}
```

### Create New API Endpoint
```python
# In app/routes/api.py
@api_bp.route('/your-endpoint', methods=['POST'])
@login_required
@limiter.limit("5 per minute")
def your_endpoint():
    # Validate input
    # Process request
    # Return JSON response
    return jsonify({"status": "success"})
```

### Add Database Model
```python
# In app/models/your_model.py
from app.extensions import db

class YourModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Add fields
    
    def to_dict(self):
        return {"id": self.id, ...}
```

## 🐛 Debugging

### Common Issues

**App won't start**:
- Check `.env` file exists and has valid values
- Ensure database is initialized
- Check logs for import errors

**Tests failing**:
- Run `pip install -r requirements.txt` to ensure dependencies
- Check test database is clean
- Look for application context issues

**Import errors after cleanup**:
- We consolidated imports to use `app.services.*` 
- Check `app/services/__init__.py` for available services
- Use absolute imports from `app.` prefix

## 📈 Performance Monitoring

- Health check: `/api/health`
- Admin dashboard: `/admin` (requires admin credentials)
- Monitoring service provides metrics and tracing

## 🚀 Deployment

The application is configured for Railway deployment:
- `railway.json` - Railway configuration
- `wsgi.py` - Production WSGI entry point
- Environment variables configured in Railway dashboard

## 📞 Getting Help

1. **Check existing documentation**: CLAUDE.md has comprehensive technical details
2. **Run tests**: They demonstrate expected behavior and usage patterns
3. **Check issues**: GitHub issues for known problems
4. **Code review**: Clean architecture makes code self-documenting

## 🎉 You're Ready!

The codebase is clean, well-tested, and production-ready. Happy coding!

---

*This guide reflects our recent technical debt cleanup. The architecture is now consolidated with single sources of truth for all services.*
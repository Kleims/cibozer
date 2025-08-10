# Quick Start Guide - Cibozer

## Prerequisites
- Python 3.8+
- pip
- Git

## 1. Clone and Setup (2 minutes)

```bash
# Clone repository
git clone <your-repo-url>
cd cibozer

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Environment Configuration (1 minute)

Create a `.env` file in the root directory:

```env
# Minimum required for development
SECRET_KEY=dev-secret-key-change-in-production
DATABASE_URL=sqlite:///instance/cibozer.db
FLASK_ENV=development
FLASK_DEBUG=true

# Optional: Admin account
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=changeme123

# Optional: Enable features
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
```

## 3. Initialize Database (30 seconds)

```bash
python -c "from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all(); print('Database created!')"
```

## 4. Create Admin User (Optional)

```bash
# Set admin credentials
export ADMIN_EMAIL=admin@example.com
export ADMIN_PASSWORD=your-secure-password

# Create admin
python create_admin.py
```

## 5. Run the Application

```bash
# Development server
python app.py

# OR with specific port
PORT=5001 python app.py
```

Visit: http://localhost:5001

## 6. Test the Application

```bash
# Quick test - verify imports
python -c "from app.models import User; print('✅ All systems operational!')"

# Run tests (optional)
python -m pytest tests/ -v
```

## Common Issues & Solutions

### "SECRET_KEY not set" Warning
- **Solution**: This is normal in development. Set SECRET_KEY in `.env` for production.

### "Admin features disabled" Warning
- **Solution**: Set ADMIN_EMAIL and ADMIN_PASSWORD in `.env` file.

### Import Error for `simple_video_generator`
- **Solution**: The file should be in root. If missing:
  ```bash
  cp old_experimental_files/simple_video_generator.py .
  ```

### Database not found
- **Solution**: Run the database initialization command in step 3.

## Next Steps

1. **Register a user**: Go to http://localhost:5001/auth/register
2. **Generate meal plan**: Use the main interface at http://localhost:5001
3. **Admin panel**: Visit http://localhost:5001/admin (if admin user created)

## Production Deployment

For production deployment, see [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

Key differences for production:
- Use PostgreSQL instead of SQLite
- Set strong SECRET_KEY
- Configure all environment variables
- Use gunicorn instead of development server
- Enable HTTPS

## Support

- Check [CLAUDE.md](CLAUDE.md) for detailed documentation
- Review [README.md](README.md) for project overview
- See `/old_experimental_files/` if you need to restore any removed files
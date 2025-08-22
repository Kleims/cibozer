#!/bin/bash

echo "=== CIBOZER RAILWAY STARTUP ==="
echo "Environment: $FLASK_ENV"
echo "Port: $PORT"
echo "Database URL: ${DATABASE_URL:0:20}..."

# Initialize database
echo "Creating database tables..."
python -c "
from wsgi import application
with application.app_context():
    from app.extensions import db
    db.create_all()
    print('Database tables created successfully')
" || echo "Database creation failed, continuing..."

# Start the application
echo "Starting Gunicorn..."
exec gunicorn wsgi:application \
    --bind 0.0.0.0:$PORT \
    --workers 1 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -
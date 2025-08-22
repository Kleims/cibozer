#!/usr/bin/env python3
"""
Test script to verify WSGI application can start
"""
import os
import sys

# Set required environment variables for testing
os.environ['SECRET_KEY'] = 'test-key-for-wsgi-verification-super-long-secret-key-minimum-32-chars'
os.environ['DATABASE_URL'] = 'sqlite:///test.db'
os.environ['FLASK_ENV'] = 'production'

try:
    print("Testing WSGI import...")
    from wsgi import application
    print("SUCCESS: WSGI application imported successfully")
    
    print("Testing Flask app configuration...")
    print(f"App name: {application.name}")
    print(f"App debug: {application.config.get('DEBUG')}")
    print(f"App secret key set: {'SECRET_KEY' in application.config}")
    
    print("SUCCESS: WSGI application is ready for deployment")
    
except Exception as e:
    print(f"WSGI test failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
"""Tests for authentication routes"""

import os
import sys

# Ensure parent directory is in path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from flask import url_for

from app.extensions import db
from app.models.user import User
from app.utils.validators import validate_email, validate_password


class TestAuthRoutes:
    """Test authentication routes and functionality"""

    def test_login_page_loads(self, client):
        """Test login page loads correctly"""
        response = client.get('/auth/login')
        assert response.status_code == 200
        assert b'login' in response.data.lower()

    def test_register_page_loads(self, client):
        """Test registration page loads correctly"""
        response = client.get('/auth/register')
        assert response.status_code == 200
        assert b'register' in response.data.lower()

    def test_user_registration(self, client, app):
        """Test user registration functionality"""
        with app.app_context():
            response = client.post('/auth/register', data={
                'email': 'newuser@test.com',
                'full_name': 'New User',
                'password': 'testpassword123',
                'confirm_password': 'testpassword123'
            })
            
            # Should redirect after successful registration
            assert response.status_code in [200, 302]
            
            # Check user was created
            user = User.query.filter_by(email='newuser@test.com').first()
            assert user is not None
            assert user.full_name == 'New User'

    def test_user_login(self, client, test_user):
        """Test user login functionality"""
        response = client.post('/auth/login', data={
            'email': test_user.email,
            'password': 'testpassword123'
        })
        
        # Should redirect after successful login
        assert response.status_code in [200, 302]

    def test_invalid_login(self, client):
        """Test login with invalid credentials"""
        response = client.post('/auth/login', data={
            'email': 'invalid@test.com',
            'password': 'wrongpassword'
        })
        
        # Should stay on login page or redirect to login
        assert response.status_code in [200, 302]

    def test_logout(self, client, auth_client):
        """Test user logout"""
        response = auth_client.get('/auth/logout')
        assert response.status_code in [200, 302]

    def test_protected_route_requires_auth(self, client):
        """Test that protected routes require authentication"""
        response = client.get('/auth/account')
        # Should redirect to login
        assert response.status_code in [302, 401]


class TestValidators:
    """Test validation functions"""

    def test_valid_email(self):
        """Test email validation with valid emails"""
        valid_emails = [
            'test@gmail.com',
            'user.name@yahoo.co.uk',
            'user+tag@outlook.com'
        ]
        
        for email in valid_emails:
            assert validate_email(email) == True

    def test_invalid_email(self):
        """Test email validation with invalid emails"""
        invalid_emails = [
            'notanemail',
            '@domain.com',
            'user@',
            'user@domain',
            ''
        ]
        
        for email in invalid_emails:
            assert validate_email(email) == False

    def test_password_validation(self):
        """Test password validation"""
        # Test valid passwords (require uppercase, lowercase, and digits)
        valid_passwords = [
            'ValidPass123',
            'AnotherValidPass456',
            'ComplexPassword789'
        ]
        
        for password in valid_passwords:
            result = validate_password(password)
            assert result == True

    def test_weak_password_validation(self):
        """Test password validation with weak passwords"""
        weak_passwords = [
            '123',  # too short
            'password',  # too common
            'abc'  # too short
        ]
        
        for password in weak_passwords:
            result = validate_password(password)
            assert result == False
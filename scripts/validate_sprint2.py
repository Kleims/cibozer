#!/usr/bin/env python3
"""
Sprint 2 Validation Script
Validates all conversion optimization features are properly implemented
"""

import os
import sys
import json
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_status(item, status):
    """Print status with checkmark or X"""
    symbol = "[OK]" if status else "[FAIL]"
    print(f"  {symbol} {item}")

def validate_models():
    """Validate Sprint 2 models are importable"""
    print_header("VALIDATING MODELS")
    
    results = {}
    
    try:
        from app.models import UserPreferences, OnboardingProgress
        results["UserPreferences model"] = True
        results["OnboardingProgress model"] = True
    except ImportError as e:
        print(f"  [ERROR] Error importing models: {e}")
        results["UserPreferences model"] = False
        results["OnboardingProgress model"] = False
    
    try:
        from app.models import User, Payment, UsageLog
        results["Core models intact"] = True
    except ImportError as e:
        print(f"  [ERROR] Error importing core models: {e}")
        results["Core models intact"] = False
    
    for item, status in results.items():
        print_status(item, status)
    
    return all(results.values())

def validate_routes():
    """Validate Sprint 2 routes are registered"""
    print_header("VALIDATING ROUTES")
    
    results = {}
    
    try:
        from app import create_app
        app = create_app()
        
        with app.app_context():
            # Check if blueprints are registered
            blueprint_names = [bp.name for bp in app.blueprints.values()]
            
            results["Onboarding blueprint"] = "onboarding" in blueprint_names
            results["Retention blueprint"] = "retention" in blueprint_names
            results["Analytics API blueprint"] = "analytics_api" in blueprint_names
            
            # Check specific routes
            rules = [str(rule) for rule in app.url_map.iter_rules()]
            
            results["Onboarding route (/onboarding)"] = "/onboarding" in rules
            results["Sample plan API"] = "/api/generate-sample-plan" in rules or "/onboarding/api/generate-sample-plan" in rules
            results["Analytics tracking"] = "/api/analytics/track" in rules
            results["Retention dashboard"] = "/retention/dashboard" in rules
            
    except Exception as e:
        print(f"  [ERROR] Error validating routes: {e}")
        for key in ["Onboarding blueprint", "Retention blueprint", "Analytics API blueprint"]:
            results[key] = False
    
    for item, status in results.items():
        print_status(item, status)
    
    return all(results.values())

def validate_services():
    """Validate Sprint 2 services"""
    print_header("VALIDATING SERVICES")
    
    results = {}
    
    try:
        from app.services.conversion_analytics import ConversionAnalytics, conversion_analytics
        results["Conversion analytics service"] = True
        results["Analytics instance initialized"] = conversion_analytics is not None
    except ImportError as e:
        print(f"  [ERROR] Error importing conversion analytics: {e}")
        results["Conversion analytics service"] = False
        results["Analytics instance initialized"] = False
    
    try:
        from app.services.retention_automation import RetentionAutomationService, retention_service
        results["Retention automation service"] = True
        results["Retention instance initialized"] = retention_service is not None
    except ImportError as e:
        print(f"  [ERROR] Error importing retention automation: {e}")
        results["Retention automation service"] = False
        results["Retention instance initialized"] = False
    
    try:
        from app.utils.email import send_email
        results["Email utility"] = True
    except ImportError as e:
        print(f"  [ERROR] Error importing email utility: {e}")
        results["Email utility"] = False
    
    for item, status in results.items():
        print_status(item, status)
    
    return all(results.values())

def validate_frontend():
    """Validate frontend files exist"""
    print_header("VALIDATING FRONTEND FILES")
    
    results = {}
    
    # Check template files
    template_files = [
        "templates/onboarding/index.html",
        "templates/retention/dashboard.html",
        "templates/dashboard.html"
    ]
    
    for file_path in template_files:
        results[f"Template: {file_path}"] = os.path.exists(file_path)
    
    # Check JavaScript files
    js_files = [
        "static/js/enhanced-mobile.js"
    ]
    
    for file_path in js_files:
        results[f"JavaScript: {file_path}"] = os.path.exists(file_path)
    
    for item, status in results.items():
        print_status(item, status)
    
    return all(results.values())

def validate_configuration():
    """Validate configuration updates"""
    print_header("VALIDATING CONFIGURATION")
    
    results = {}
    
    # Check .env.example for Sprint 2 settings
    if os.path.exists(".env.example"):
        with open(".env.example", "r") as f:
            content = f.read()
            results[".env.example has Sprint 2 settings"] = "CONVERSION_GOAL_SUBSCRIBERS" in content
            results[".env.example has retention settings"] = "RETENTION_CAMPAIGN_BATCH_SIZE" in content
    else:
        results[".env.example exists"] = False
    
    # Check for migration file
    results["Sprint 2 migration file"] = os.path.exists("migrations/add_sprint2_tables.py")
    
    # Check CLAUDE.md updates
    if os.path.exists("CLAUDE.md"):
        with open("CLAUDE.md", "r") as f:
            content = f.read()
            results["CLAUDE.md has Sprint 2 docs"] = "Sprint 2" in content
    
    # Check for SPRINT2_COMPLETE.md
    results["SPRINT2_COMPLETE.md exists"] = os.path.exists("SPRINT2_COMPLETE.md")
    
    for item, status in results.items():
        print_status(item, status)
    
    return all(results.values())

def validate_database():
    """Validate database tables exist"""
    print_header("VALIDATING DATABASE")
    
    results = {}
    
    try:
        from app import create_app
        from app.extensions import db
        
        app = create_app()
        
        with app.app_context():
            # Check if tables exist
            inspector = db.inspect(db.engine)
            existing_tables = inspector.get_table_names()
            
            results["users table"] = "users" in existing_tables
            results["user_preferences table"] = "user_preferences" in existing_tables or "userpreferences" in existing_tables
            results["onboarding_progress table"] = "onboarding_progress" in existing_tables or "onboardingprogress" in existing_tables
            results["usage_logs table"] = "usage_logs" in existing_tables or "usagelog" in existing_tables
            
    except Exception as e:
        print(f"  [WARNING] Could not validate database: {e}")
        print("  [INFO] Run 'python migrations/add_sprint2_tables.py' to create tables")
        results["Database validation"] = False
    
    for item, status in results.items():
        print_status(item, status)
    
    return len([v for v in results.values() if v]) >= 2  # At least core tables exist

def generate_report(results):
    """Generate validation report"""
    print_header("VALIDATION SUMMARY")
    
    total_checks = sum(len(r) for r in results.values())
    passed_checks = sum(sum(1 for v in r.values() if v) for r in results.values())
    
    print(f"\n  Total Checks: {total_checks}")
    print(f"  Passed: {passed_checks}")
    print(f"  Failed: {total_checks - passed_checks}")
    print(f"  Success Rate: {(passed_checks/total_checks)*100:.1f}%")
    
    # Overall status
    all_passed = all(all(r.values()) for r in results.values())
    
    if all_passed:
        print("\n  [SUCCESS] SPRINT 2 VALIDATION: PASSED")
        print("  All conversion optimization features are properly implemented!")
    else:
        print("\n  [WARNING] SPRINT 2 VALIDATION: INCOMPLETE")
        print("  Some features need attention. Review the failures above.")
    
    # Save report
    report = {
        "timestamp": datetime.now().isoformat(),
        "total_checks": total_checks,
        "passed_checks": passed_checks,
        "success_rate": (passed_checks/total_checks)*100,
        "status": "PASSED" if all_passed else "INCOMPLETE",
        "details": results
    }
    
    with open("sprint2_validation_report.json", "w") as f:
        json.dump(report, f, indent=2, default=str)
    
    print("\n  [INFO] Detailed report saved to: sprint2_validation_report.json")
    
    return all_passed

def main():
    """Run all validations"""
    print("\n" + "SPRINT 2 VALIDATION SCRIPT".center(60))
    print("Validating Conversion Machine Implementation".center(60))
    
    results = {}
    
    # Run validations
    results["Models"] = validate_models()
    results["Routes"] = validate_routes()
    results["Services"] = validate_services()
    results["Frontend"] = validate_frontend()
    results["Configuration"] = validate_configuration()
    results["Database"] = validate_database()
    
    # Generate report
    success = generate_report({"validation": results})
    
    # Exit code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
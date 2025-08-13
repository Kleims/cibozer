"""
Add Sprint 2 tables for conversion optimization
Run this migration to add UserPreferences and OnboardingProgress tables
"""

from datetime import datetime, timezone
from app import create_app
from app.extensions import db
from app.models import UserPreferences, OnboardingProgress

def add_sprint2_tables():
    """Create Sprint 2 tables if they don't exist"""
    app = create_app()
    
    with app.app_context():
        # Create tables for new models
        print("Creating Sprint 2 tables...")
        
        # Check if tables exist
        inspector = db.inspect(db.engine)
        existing_tables = inspector.get_table_names()
        
        tables_to_create = []
        
        if 'user_preferences' not in existing_tables:
            tables_to_create.append('user_preferences')
            print("- Will create user_preferences table")
        else:
            print("- user_preferences table already exists")
            
        if 'onboarding_progress' not in existing_tables:
            tables_to_create.append('onboarding_progress')
            print("- Will create onboarding_progress table")
        else:
            print("- onboarding_progress table already exists")
        
        if tables_to_create:
            # Create only the new tables
            db.create_all()
            print(f"\n✅ Successfully created {len(tables_to_create)} new table(s)")
        else:
            print("\n✅ All Sprint 2 tables already exist")
        
        # Verify tables were created
        print("\nVerifying Sprint 2 tables:")
        inspector = db.inspect(db.engine)
        final_tables = inspector.get_table_names()
        
        sprint2_tables = ['user_preferences', 'onboarding_progress']
        for table in sprint2_tables:
            if table in final_tables:
                print(f"✓ {table} table exists")
            else:
                print(f"✗ {table} table missing - migration may have failed")
        
        return True

if __name__ == "__main__":
    try:
        add_sprint2_tables()
        print("\n🎉 Sprint 2 database migration completed successfully!")
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        exit(1)
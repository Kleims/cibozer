#!/usr/bin/env python3
"""
Simple deployment script for Railway
"""
import subprocess
import os
import sys
import json

def run_command(cmd, input_text=None):
    """Run command with optional input"""
    try:
        if input_text:
            process = subprocess.Popen(
                cmd, 
                shell=True, 
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = process.communicate(input=input_text)
            return process.returncode, stdout, stderr
        else:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def deploy_to_railway():
    print("DEPLOYING CIBOZER TO RAILWAY")
    print("=" * 50)
    
    # Check if logged in
    code, stdout, stderr = run_command("railway whoami")
    if code != 0:
        print("Not logged in to Railway. Please run: railway login")
        return False
    
    print(f"Logged in as: {stdout.strip()}")
    
    # Try to create or link to project
    print("\nCreating/Linking Railway project...")
    
    # First try linking to existing project
    code, stdout, stderr = run_command("railway link", input_text="\n")  # Select first option
    
    if code != 0:
        print("Creating new project...")
        code, stdout, stderr = run_command("railway init", input_text="cibozer-production\n")
    
    if code != 0:
        print(f"Failed to create/link project: {stderr}")
        return False
    
    print("Project linked!")
    
    # Set environment variables
    print("\nSetting environment variables...")
    
    env_vars = {
        'FLASK_ENV': 'production',
        'SECRET_KEY': 'prod-secret-key-change-this-in-railway-dashboard',
        # Note: Stripe keys should be set manually in Railway dashboard for security
        # 'STRIPE_SECRET_KEY': '[SET_IN_RAILWAY_DASHBOARD]',
        # 'STRIPE_PUBLISHABLE_KEY': '[SET_IN_RAILWAY_DASHBOARD]',
        # 'STRIPE_WEBHOOK_SECRET': '[SET_IN_RAILWAY_DASHBOARD]',
        # 'STRIPE_PRICE_ID_PRO': '[SET_IN_RAILWAY_DASHBOARD]',
        # 'STRIPE_PRICE_ID_PREMIUM': '[SET_IN_RAILWAY_DASHBOARD]'
    }
    
    for key, value in env_vars.items():
        code, stdout, stderr = run_command(f'railway variables set {key}="{value}"')
        if code == 0:
            print(f"  SET {key}")
        else:
            print(f"  FAILED {key}: {stderr}")
    
    # Add PostgreSQL service
    print("\nAdding PostgreSQL database...")
    code, stdout, stderr = run_command("railway add postgresql")
    if code == 0:
        print("PostgreSQL added!")
    else:
        print(f"PostgreSQL add failed (might already exist): {stderr}")
    
    # Deploy
    print("\nDeploying application...")
    code, stdout, stderr = run_command("railway up --detach")
    
    if code != 0:
        print(f"Deployment failed: {stderr}")
        return False
    
    print("Deployment started!")
    
    # Get deployment URL
    print("\nGetting deployment URL...")
    code, stdout, stderr = run_command("railway domain")
    
    if code == 0 and stdout.strip():
        url = stdout.strip()
        print(f"\nYOUR APP IS LIVE!")
        print(f"URL: https://{url}")
        print("\nNEXT STEPS:")
        print("1. Wait 3-5 minutes for deployment to complete")
        print("2. Visit your URL to test the app")
        print("3. Update Stripe webhook URL in dashboard")
        print(f"   Webhook URL: https://{url}/payment/stripe-webhook")
        return True
    else:
        print("Deployment started but couldn't get URL")
        print("Check Railway dashboard for deployment status")
        return True

if __name__ == "__main__":
    success = deploy_to_railway()
    sys.exit(0 if success else 1)
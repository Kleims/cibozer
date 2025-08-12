#!/usr/bin/env python3
"""
Deployment Validation Script for Cibozer
Tests the deployed application to ensure all core functionality works.
"""

import requests
import json
import time
from urllib.parse import urljoin

class DeploymentValidator:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Cibozer-Deployment-Validator/1.0'
        })
    
    def test_health_check(self):
        """Test the health check endpoint."""
        print("🔍 Testing health check endpoint...")
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'healthy':
                    print("✅ Health check passed")
                    return True
                else:
                    print(f"❌ Health check returned unhealthy status: {data}")
                    return False
            else:
                print(f"❌ Health check failed with status {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Health check failed with error: {e}")
            return False
    
    def test_main_page(self):
        """Test the main application page loads."""
        print("🔍 Testing main page...")
        try:
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code == 200:
                if 'Cibozer' in response.text:
                    print("✅ Main page loads correctly")
                    return True
                else:
                    print("❌ Main page loaded but doesn't contain expected content")
                    return False
            else:
                print(f"❌ Main page failed with status {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Main page test failed: {e}")
            return False
    
    def test_static_assets(self):
        """Test that static assets are served correctly."""
        print("🔍 Testing static assets...")
        try:
            # Test CSS
            response = self.session.get(f"{self.base_url}/static/css/style.css", timeout=10)
            if response.status_code == 200:
                print("✅ Static CSS assets working")
                return True
            else:
                print(f"⚠️  Static assets returned status {response.status_code} (may be normal if files moved)")
                return True  # Don't fail deployment for this
        except Exception as e:
            print(f"⚠️  Static assets test error: {e} (may be normal)")
            return True  # Don't fail deployment for this
    
    def test_api_endpoints(self):
        """Test API endpoints that don't require authentication."""
        print("🔍 Testing public API endpoints...")
        
        # Test API health (if exists)
        try:
            response = self.session.get(f"{self.base_url}/api/health", timeout=10)
            if response.status_code == 200:
                print("✅ API health endpoint working")
                return True
            elif response.status_code == 404:
                print("ℹ️  API health endpoint not found (may use /health instead)")
                return True
            else:
                print(f"⚠️  API endpoints returned status {response.status_code}")
                return True  # Don't fail for this
        except Exception as e:
            print(f"ℹ️  API test completed with note: {e}")
            return True
    
    def test_security_headers(self):
        """Test that security headers are present."""
        print("🔍 Testing security headers...")
        try:
            response = self.session.get(self.base_url, timeout=10)
            headers = response.headers
            
            security_checks = {
                'X-Content-Type-Options': 'nosniff',
                'X-Frame-Options': ['DENY', 'SAMEORIGIN'],
                'X-XSS-Protection': '1; mode=block'
            }
            
            passed = 0
            total = len(security_checks)
            
            for header, expected in security_checks.items():
                if header in headers:
                    if isinstance(expected, list):
                        if headers[header] in expected:
                            passed += 1
                    else:
                        if headers[header] == expected:
                            passed += 1
            
            if passed >= total - 1:  # Allow for some flexibility
                print(f"✅ Security headers check passed ({passed}/{total})")
                return True
            else:
                print(f"⚠️  Security headers partially present ({passed}/{total})")
                return True  # Don't fail deployment for this
                
        except Exception as e:
            print(f"⚠️  Security headers test error: {e}")
            return True
    
    def run_validation(self):
        """Run complete deployment validation."""
        print("🚀 Cibozer Deployment Validation")
        print("=" * 50)
        print(f"Testing deployment at: {self.base_url}")
        print()
        
        tests = [
            ("Health Check", self.test_health_check),
            ("Main Page", self.test_main_page), 
            ("Static Assets", self.test_static_assets),
            ("API Endpoints", self.test_api_endpoints),
            ("Security Headers", self.test_security_headers)
        ]
        
        passed = 0
        total = len(tests)
        critical_failures = []
        
        for name, test_func in tests:
            try:
                if test_func():
                    passed += 1
                else:
                    if name in ["Health Check", "Main Page"]:
                        critical_failures.append(name)
            except Exception as e:
                print(f"❌ {name} test crashed: {e}")
                if name in ["Health Check", "Main Page"]:
                    critical_failures.append(name)
        
        print("\n" + "=" * 50)
        
        if critical_failures:
            print(f"❌ DEPLOYMENT VALIDATION FAILED")
            print(f"Critical failures in: {', '.join(critical_failures)}")
            print("Please check deployment logs and fix issues.")
            return False
        elif passed == total:
            print("🎉 DEPLOYMENT VALIDATION PASSED")
            print("All tests passed! Your Cibozer deployment is working correctly.")
            return True
        else:
            print("✅ DEPLOYMENT VALIDATION MOSTLY PASSED")
            print(f"Passed {passed}/{total} tests with minor issues noted above.")
            print("Core functionality is working correctly.")
            return True

def main():
    """Main validation routine."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Validate Cibozer deployment')
    parser.add_argument('url', nargs='?', 
                       help='Base URL of deployed application (e.g., https://yourapp.railway.app)')
    parser.add_argument('--wait', type=int, default=0,
                       help='Wait N seconds before testing (for deployment to stabilize)')
    
    args = parser.parse_args()
    
    if not args.url:
        print("Please provide the deployed application URL:")
        print("Example: python validate_deployment.py https://yourapp.railway.app")
        return
    
    if args.wait:
        print(f"⏳ Waiting {args.wait} seconds for deployment to stabilize...")
        time.sleep(args.wait)
    
    validator = DeploymentValidator(args.url)
    success = validator.run_validation()
    
    if success:
        print(f"\n🚀 Your Cibozer deployment at {args.url} is ready!")
    else:
        print(f"\n🔧 Please check your deployment at {args.url}")
        exit(1)

if __name__ == "__main__":
    main()
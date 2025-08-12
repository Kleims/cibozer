#!/usr/bin/env python3
"""
Autonomous Development Health Check
Comprehensive system health validation for autonomous development
"""

import sys
import os
import subprocess
import json
import importlib.util
from pathlib import Path
from typing import Dict, List, Tuple, Any

class HealthChecker:
    """Comprehensive health checker for autonomous development readiness"""
    
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root).resolve()
        self.health_results = {}
        
    def run_command(self, command: str, description: str = None, timeout: int = 30) -> Tuple[bool, str]:
        """Execute a command and return success status and output"""
        if description:
            print(f"* {description}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return result.returncode == 0, result.stdout + result.stderr
        except subprocess.TimeoutExpired:
            return False, f"Command timed out after {timeout}s"
        except Exception as e:
            return False, str(e)
    
    def check_python_environment(self) -> Dict[str, Any]:
        """Check Python environment health"""
        print("\n- PYTHON ENVIRONMENT HEALTH")
        print("-" * 40)
        
        results = {}
        
        # Python version
        python_version = sys.version.split()[0]
        results["python_version"] = python_version
        print(f"Python Version: {python_version}")
        
        # Virtual environment
        in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
        results["virtual_environment"] = in_venv
        print(f"Virtual Environment: {'[OK] Active' if in_venv else '[WARN] Not detected'}")
        
        # Required packages
        required_packages = [
            'flask', 'sqlalchemy', 'pytest', 'black', 'isort', 
            'flake8', 'bandit', 'coverage', 'stripe'
        ]
        
        package_status = {}
        for package in required_packages:
            try:
                spec = importlib.util.find_spec(package)
                installed = spec is not None
                package_status[package] = installed
                print(f"  {package}: {'[OK]' if installed else '[FAIL]'}")
            except Exception:
                package_status[package] = False
                print(f"  {package}: [FAIL]")
        
        results["packages"] = package_status
        results["all_packages_available"] = all(package_status.values())
        
        return results
    
    def check_project_structure(self) -> Dict[str, Any]:
        """Check project structure integrity"""
        print("\n- PROJECT STRUCTURE HEALTH")
        print("-" * 40)
        
        results = {}
        
        # Critical files
        critical_files = [
            "app.py",
            "wsgi.py", 
            "requirements.txt",
            "CLAUDE.md",
            "PROJECT_SPEC.md",
            "AUTONOMOUS_DEV.md"
        ]
        
        file_status = {}
        for file_path in critical_files:
            full_path = self.project_root / file_path
            exists = full_path.exists()
            file_status[file_path] = exists
            print(f"  {file_path}: {'[OK]' if exists else '[FAIL]'}")
        
        results["critical_files"] = file_status
        
        # Critical directories
        critical_dirs = [
            "app",
            "tests",
            "scripts",
            "static",
            "templates"
        ]
        
        dir_status = {}
        for dir_path in critical_dirs:
            full_path = self.project_root / dir_path
            exists = full_path.exists() and full_path.is_dir()
            dir_status[dir_path] = exists
            print(f"  {dir_path}/: {'[OK]' if exists else '[FAIL]'}")
        
        results["critical_directories"] = dir_status
        results["structure_complete"] = all(file_status.values()) and all(dir_status.values())
        
        return results
    
    def check_flask_app(self) -> Dict[str, Any]:
        """Check Flask application health"""
        print("\n- FLASK APPLICATION HEALTH")
        print("-" * 40)
        
        results = {}
        
        # App creation
        success, output = self.run_command(
            'python -c "from app import create_app; app = create_app(); print(\\"Flask app created successfully\\")"',
            "Testing Flask app creation"
        )
        results["app_creation"] = success
        print(f"App Creation: {'[OK]' if success else '[FAIL]'}")
        if not success:
            print(f"  Error: {output}")
        
        # Model imports
        success, output = self.run_command(
            'python -c "from app.models import User, SavedMealPlan, Payment; print(\\"Models imported successfully\\")"',
            "Testing model imports"
        )
        results["model_imports"] = success
        print(f"Model Imports: {'[OK]' if success else '[FAIL]'}")
        if not success:
            print(f"  Error: {output}")
        
        # Blueprint imports
        success, output = self.run_command(
            'python -c "from app import create_app; app = create_app(); print(f\\"Blueprints: {len(app.blueprints)}\\")"',
            "Testing blueprint registration"
        )
        results["blueprint_registration"] = success
        print(f"Blueprint Registration: {'[OK]' if success else '[FAIL]'}")
        if not success:
            print(f"  Error: {output}")
        
        results["flask_healthy"] = all([
            results["app_creation"],
            results["model_imports"],
            results["blueprint_registration"]
        ])
        
        return results
    
    def check_database(self) -> Dict[str, Any]:
        """Check database health"""
        print("\n- DATABASE HEALTH")
        print("-" * 40)
        
        results = {}
        
        # Database connection
        success, output = self.run_command(
            'python -c "from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all(); print(\\"Database initialized successfully\\")"',
            "Testing database connection and initialization"
        )
        results["database_connection"] = success
        print(f"Database Connection: {'[OK]' if success else '[FAIL]'}")
        if not success:
            print(f"  Error: {output}")
        
        # Table creation
        success, output = self.run_command(
            'python -c "from app import create_app; from app.models import User; app = create_app(); app.app_context().push(); print(f\\"User model: {User.__tablename__}\\")"',
            "Testing table creation"
        )
        results["table_creation"] = success
        print(f"Table Creation: {'[OK]' if success else '[FAIL]'}")
        
        results["database_healthy"] = results["database_connection"] and results["table_creation"]
        
        return results
    
    def check_code_quality_tools(self) -> Dict[str, Any]:
        """Check code quality tools"""
        print("\n- CODE QUALITY TOOLS")
        print("-" * 40)
        
        results = {}
        
        # Black formatter
        success, output = self.run_command(
            "black --version",
            "Checking Black formatter"
        )
        results["black"] = success
        print(f"Black: {'[OK]' if success else '[FAIL]'}")
        
        # isort
        success, output = self.run_command(
            "isort --version",
            "Checking isort"
        )
        results["isort"] = success
        print(f"isort: {'[OK]' if success else '[FAIL]'}")
        
        # Flake8
        success, output = self.run_command(
            "flake8 --version",
            "Checking Flake8"
        )
        results["flake8"] = success
        print(f"Flake8: {'[OK]' if success else '[FAIL]'}")
        
        # Bandit
        success, output = self.run_command(
            "bandit --version",
            "Checking Bandit"
        )
        results["bandit"] = success
        print(f"Bandit: {'[OK]' if success else '[FAIL]'}")
        
        # Pytest
        success, output = self.run_command(
            "pytest --version",
            "Checking pytest"
        )
        results["pytest"] = success
        print(f"pytest: {'[OK]' if success else '[FAIL]'}")
        
        results["tools_available"] = all(results.values())
        
        return results
    
    def check_autonomous_framework(self) -> Dict[str, Any]:
        """Check autonomous development framework"""
        print("\n- AUTONOMOUS FRAMEWORK")
        print("-" * 40)
        
        results = {}
        
        # Framework files
        framework_files = [
            "PROJECT_SPEC.md",
            "AUTONOMOUS_DEV.md", 
            "scripts/autonomous_dev.py",
            "autonomous_start.py"
        ]
        
        file_status = {}
        for file_path in framework_files:
            full_path = self.project_root / file_path
            exists = full_path.exists()
            file_status[file_path] = exists
            print(f"  {file_path}: {'[OK]' if exists else '[FAIL]'}")
        
        results["framework_files"] = file_status
        
        # Framework script execution
        autonomous_script = self.project_root / "scripts" / "autonomous_dev.py"
        if autonomous_script.exists():
            success, output = self.run_command(
                f"python {autonomous_script} --health-check",
                "Testing autonomous script execution"
            )
            results["framework_execution"] = success
            print(f"Framework Execution: {'[OK]' if success else '[FAIL]'}")
        else:
            results["framework_execution"] = False
            print("Framework Execution: [FAIL] (script not found)")
        
        results["framework_ready"] = all(file_status.values()) and results["framework_execution"]
        
        return results
    
    def run_comprehensive_health_check(self) -> Dict[str, Any]:
        """Run all health checks"""
        print("CIBOZER AUTONOMOUS DEVELOPMENT HEALTH CHECK")
        print("=" * 70)
        
        # Run all checks
        self.health_results = {
            "python_environment": self.check_python_environment(),
            "project_structure": self.check_project_structure(),
            "flask_app": self.check_flask_app(),
            "database": self.check_database(),
            "code_quality_tools": self.check_code_quality_tools(),
            "autonomous_framework": self.check_autonomous_framework()
        }
        
        # Generate summary
        self.generate_health_summary()
        
        return self.health_results
    
    def generate_health_summary(self):
        """Generate comprehensive health summary"""
        print("\n" + "=" * 70)
        print("- HEALTH CHECK SUMMARY")
        print("=" * 70)
        
        # Overall status indicators
        health_indicators = {
            "Python Environment": self.health_results["python_environment"]["all_packages_available"],
            "Project Structure": self.health_results["project_structure"]["structure_complete"],
            "Flask Application": self.health_results["flask_app"]["flask_healthy"],
            "Database": self.health_results["database"]["database_healthy"],
            "Code Quality Tools": self.health_results["code_quality_tools"]["tools_available"],
            "Autonomous Framework": self.health_results["autonomous_framework"]["framework_ready"]
        }
        
        all_healthy = True
        for category, status in health_indicators.items():
            print(f"{'[OK]' if status else '[FAIL]'} {category}: {'HEALTHY' if status else 'ISSUES'}")
            if not status:
                all_healthy = False
        
        print("\n" + "=" * 70)
        if all_healthy:
            print("[SUCCESS] SYSTEM STATUS: READY FOR AUTONOMOUS DEVELOPMENT")
            print("All health checks passed. The autonomous framework is ready to run.")
        else:
            print("[WARN] SYSTEM STATUS: ISSUES DETECTED")
            print("Some health checks failed. Address these issues before running autonomous development.")
        
        # Recommendations
        self.generate_recommendations(health_indicators)
        
        print("=" * 70)
        
        return all_healthy
    
    def generate_recommendations(self, health_indicators: Dict[str, bool]):
        """Generate specific recommendations based on health check results"""
        print("\nRECOMMENDATIONS:")
        
        if not health_indicators["Python Environment"]:
            print("   - Install missing Python packages: pip install -r requirements.txt")
        
        if not health_indicators["Project Structure"]:
            print("   - Verify project structure is complete and files are in correct locations")
        
        if not health_indicators["Flask Application"]:
            print("   - Fix Flask application issues - check imports and configuration")
        
        if not health_indicators["Database"]:
            print("   - Initialize database: python -c \"from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all()\"")
        
        if not health_indicators["Code Quality Tools"]:
            print("   - Install code quality tools: pip install black isort flake8 bandit pytest")
        
        if not health_indicators["Autonomous Framework"]:
            print("   - Ensure autonomous framework files are present and executable")
    
    def save_health_report(self):
        """Save detailed health report to file"""
        report_file = self.project_root / "health_check_report.json"
        
        with open(report_file, 'w') as f:
            json.dump(self.health_results, f, indent=2, default=str)
        
        print(f"\n* Detailed health report saved to: {report_file}")

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Autonomous Development Health Check")
    parser.add_argument("--save-report", action="store_true", help="Save detailed health report to file")
    parser.add_argument("--quiet", "-q", action="store_true", help="Minimal output, exit codes only")
    
    args = parser.parse_args()
    
    checker = HealthChecker()
    
    if args.quiet:
        # Run checks silently and exit with appropriate code
        results = checker.run_comprehensive_health_check()
        all_healthy = checker.generate_health_summary()
        sys.exit(0 if all_healthy else 1)
    
    # Run comprehensive health check
    checker.run_comprehensive_health_check()
    
    if args.save_report:
        checker.save_health_report()
    
    # Exit with appropriate code
    all_healthy = all([
        checker.health_results["python_environment"]["all_packages_available"],
        checker.health_results["project_structure"]["structure_complete"],
        checker.health_results["flask_app"]["flask_healthy"],
        checker.health_results["database"]["database_healthy"],
        checker.health_results["code_quality_tools"]["tools_available"],
        checker.health_results["autonomous_framework"]["framework_ready"]
    ])
    
    sys.exit(0 if all_healthy else 1)

if __name__ == "__main__":
    main()
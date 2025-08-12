#!/usr/bin/env python3
"""
🚀 AUTONOMOUS DEVELOPMENT MODE ACTIVATOR
Quick launcher for the autonomous development framework
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    """Launch autonomous development mode"""
    print("🚀 AUTONOMOUS MODE ENGAGED: Analyzing Cibozer codebase and building improvements...")
    print("=" * 70)
    
    # Ensure we're in the project root
    project_root = Path(__file__).parent.resolve()
    os.chdir(project_root)
    
    # Check if autonomous development script exists
    autonomous_script = project_root / "scripts" / "autonomous_dev.py"
    if not autonomous_script.exists():
        print("❌ ERROR: autonomous_dev.py not found in scripts/ directory")
        print("   Please ensure the autonomous development framework is properly installed")
        sys.exit(1)
    
    # Run autonomous development
    try:
        print("🔄 Starting autonomous development cycle...")
        result = subprocess.run([
            sys.executable, 
            str(autonomous_script),
            "--max-iterations", "50"
        ], check=False)
        
        if result.returncode == 0:
            print("\n🎉 Autonomous development completed successfully!")
            print("Check autonomous_progress.json for detailed results")
        else:
            print(f"\n⚠️ Autonomous development exited with code {result.returncode}")
            print("Some issues may require manual attention")
            
    except KeyboardInterrupt:
        print("\n⏸️ Autonomous development interrupted by user")
        print("Progress has been saved and can be resumed")
        sys.exit(130)
    except Exception as e:
        print(f"\n🚨 Autonomous development failed with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Autonomous Development Monitor
Real-time monitoring and dashboard for autonomous development progress
"""

import json
import time
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List
import subprocess

class AutonomousMonitor:
    """Real-time monitoring system for autonomous development"""
    
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root).resolve()
        self.progress_file = self.project_root / "autonomous_progress.json"
        self.monitoring = True
        
    def load_progress(self) -> Dict[str, Any]:
        """Load current progress data"""
        if self.progress_file.exists():
            try:
                with open(self.progress_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return self.get_default_progress()
        return self.get_default_progress()
    
    def get_default_progress(self) -> Dict[str, Any]:
        """Get default progress structure"""
        return {
            "session_start": datetime.now().isoformat(),
            "completed_tasks": [],
            "current_phase": "not_started",
            "test_coverage": 0,
            "quality_score": 0,
            "errors_fixed": 0,
            "features_added": 0,
            "change_count": 0,
            "last_update": datetime.now().isoformat()
        }
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        status = {
            "timestamp": datetime.now().isoformat(),
            "autonomous_running": False,
            "system_healthy": True,
            "recent_activity": [],
            "alerts": []
        }
        
        # Check if autonomous development is currently running
        try:
            result = subprocess.run(
                ["pgrep", "-f", "autonomous_dev.py"],
                capture_output=True,
                text=True
            )
            status["autonomous_running"] = result.returncode == 0
        except Exception:
            # Fallback for Windows - check if process exists
            try:
                result = subprocess.run(
                    ['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV'],
                    capture_output=True,
                    text=True,
                    shell=True
                )
                status["autonomous_running"] = "autonomous_dev.py" in result.stdout
            except Exception:
                pass
        
        return status
    
    def calculate_metrics(self, progress: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate derived metrics from progress data"""
        metrics = {}
        
        # Time-based metrics
        if progress.get("session_start"):
            try:
                start_time = datetime.fromisoformat(progress["session_start"])
                runtime = (datetime.now() - start_time).total_seconds() / 60  # minutes
                metrics["runtime_minutes"] = round(runtime, 1)
            except Exception:
                metrics["runtime_minutes"] = 0
        else:
            metrics["runtime_minutes"] = 0
        
        # Productivity metrics
        change_count = progress.get("change_count", 0)
        runtime = metrics["runtime_minutes"]
        
        if runtime > 0:
            metrics["changes_per_hour"] = round((change_count / runtime) * 60, 1)
        else:
            metrics["changes_per_hour"] = 0
        
        # Progress estimation
        test_coverage = progress.get("test_coverage", 0)
        quality_score = progress.get("quality_score", 0)
        
        completion_factors = [
            min(test_coverage / 90, 1.0) * 40,  # Test coverage worth 40%
            min(quality_score / 100, 1.0) * 30,  # Quality worth 30% 
            min(change_count / 50, 1.0) * 20,  # Activity worth 20%
            min(progress.get("features_added", 0) / 10, 1.0) * 10  # Features worth 10%
        ]
        
        metrics["completion_percentage"] = round(sum(completion_factors), 1)
        
        return metrics
    
    def display_dashboard(self, progress: Dict[str, Any], system_status: Dict[str, Any], metrics: Dict[str, Any]):
        """Display real-time dashboard"""
        # Clear screen
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("🤖 CIBOZER AUTONOMOUS DEVELOPMENT MONITOR")
        print("=" * 70)
        print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # System Status
        print(f"\n🏥 SYSTEM STATUS")
        status_icon = "🟢" if system_status["system_healthy"] else "🔴"
        running_icon = "⚡" if system_status["autonomous_running"] else "⏸️"
        print(f"   {status_icon} Health: {'HEALTHY' if system_status['system_healthy'] else 'ISSUES'}")
        print(f"   {running_icon} Autonomous Dev: {'RUNNING' if system_status['autonomous_running'] else 'STOPPED'}")
        
        # Progress Overview
        print(f"\n📊 PROGRESS OVERVIEW")
        print(f"   🎯 Completion: {metrics['completion_percentage']}%")
        print(f"   ⏱️  Runtime: {metrics['runtime_minutes']} minutes")
        print(f"   🔄 Changes: {progress.get('change_count', 0)}")
        print(f"   📈 Rate: {metrics['changes_per_hour']} changes/hour")
        
        # Current Phase
        current_phase = progress.get("current_phase", "unknown").replace("_", " ").title()
        print(f"   📋 Phase: {current_phase}")
        
        # Key Metrics
        print(f"\n📈 QUALITY METRICS")
        test_coverage = progress.get("test_coverage", 0)
        coverage_icon = "🟢" if test_coverage >= 90 else "🟡" if test_coverage >= 80 else "🔴"
        print(f"   {coverage_icon} Test Coverage: {test_coverage:.1f}%")
        
        quality_score = progress.get("quality_score", 0)
        quality_icon = "🟢" if quality_score >= 95 else "🟡" if quality_score >= 85 else "🔴"
        print(f"   {quality_icon} Code Quality: {quality_score:.1f}/100")
        
        # Activity Summary
        print(f"\n✨ ACTIVITY SUMMARY")
        print(f"   🐛 Errors Fixed: {progress.get('errors_fixed', 0)}")
        print(f"   ⭐ Features Added: {progress.get('features_added', 0)}")
        print(f"   📋 Tasks Completed: {len(progress.get('completed_tasks', []))}")
        
        # Recent Activity
        recent_tasks = progress.get("completed_tasks", [])[-5:]  # Last 5 tasks
        if recent_tasks:
            print(f"\n🕒 RECENT ACTIVITY")
            for task in recent_tasks:
                print(f"   ✅ {task}")
        
        # Alerts
        if system_status.get("alerts"):
            print(f"\n⚠️ ALERTS")
            for alert in system_status["alerts"]:
                print(f"   🚨 {alert}")
        
        # Progress Bar
        completion = metrics["completion_percentage"]
        bar_length = 40
        filled_length = int(bar_length * completion // 100)
        bar = "█" * filled_length + "░" * (bar_length - filled_length)
        print(f"\n[{bar}] {completion:.1f}%")
        
        print("\n" + "=" * 70)
        print("Press Ctrl+C to exit monitor")
    
    def check_for_alerts(self, progress: Dict[str, Any]) -> List[str]:
        """Check for system alerts"""
        alerts = []
        
        # Test coverage alert
        if progress.get("test_coverage", 0) < 85:
            alerts.append("Test coverage below 85% threshold")
        
        # Stagnation alert
        last_update = progress.get("last_update")
        if last_update:
            try:
                last_time = datetime.fromisoformat(last_update)
                if (datetime.now() - last_time).total_seconds() > 600:  # 10 minutes
                    alerts.append("No activity for over 10 minutes")
            except Exception:
                pass
        
        # Quality alert
        if progress.get("quality_score", 0) < 80:
            alerts.append("Code quality score below acceptable level")
        
        return alerts
    
    def run_monitor(self, refresh_interval: int = 10):
        """Run the monitoring dashboard"""
        print("🚀 Starting Autonomous Development Monitor...")
        time.sleep(2)
        
        try:
            while self.monitoring:
                # Load current progress
                progress = self.load_progress()
                
                # Get system status
                system_status = self.get_system_status()
                
                # Check for alerts
                system_status["alerts"] = self.check_for_alerts(progress)
                
                # Calculate metrics
                metrics = self.calculate_metrics(progress)
                
                # Display dashboard
                self.display_dashboard(progress, system_status, metrics)
                
                # Wait for refresh interval
                time.sleep(refresh_interval)
                
        except KeyboardInterrupt:
            print("\n🛑 Monitor stopped by user")
            self.monitoring = False
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate a comprehensive monitoring report"""
        progress = self.load_progress()
        system_status = self.get_system_status()
        metrics = self.calculate_metrics(progress)
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "progress": progress,
            "system_status": system_status,
            "metrics": metrics,
            "summary": {
                "runtime_hours": round(metrics["runtime_minutes"] / 60, 2),
                "productivity": "High" if metrics["changes_per_hour"] > 20 else "Medium" if metrics["changes_per_hour"] > 10 else "Low",
                "health_status": "Healthy" if system_status["system_healthy"] else "Issues",
                "completion_status": "Near Complete" if metrics["completion_percentage"] > 90 else "In Progress" if metrics["completion_percentage"] > 50 else "Early Stage"
            }
        }
        
        return report
    
    def save_report(self, report: Dict[str, Any]):
        """Save monitoring report to file"""
        report_file = self.project_root / f"monitoring_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"📄 Monitoring report saved to: {report_file}")

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Autonomous Development Monitor")
    parser.add_argument("--refresh", "-r", type=int, default=10, help="Refresh interval in seconds (default: 10)")
    parser.add_argument("--report", action="store_true", help="Generate report and exit")
    parser.add_argument("--save-report", action="store_true", help="Save report to file")
    
    args = parser.parse_args()
    
    monitor = AutonomousMonitor()
    
    if args.report:
        report = monitor.generate_report()
        
        # Print summary
        print("📊 AUTONOMOUS DEVELOPMENT REPORT")
        print("=" * 50)
        print(f"Runtime: {report['summary']['runtime_hours']} hours")
        print(f"Productivity: {report['summary']['productivity']}")
        print(f"Health: {report['summary']['health_status']}")
        print(f"Completion: {report['summary']['completion_status']}")
        print(f"Test Coverage: {report['progress']['test_coverage']:.1f}%")
        print(f"Changes Made: {report['progress']['change_count']}")
        print(f"Errors Fixed: {report['progress']['errors_fixed']}")
        print(f"Features Added: {report['progress']['features_added']}")
        
        if args.save_report:
            monitor.save_report(report)
        
        return
    
    # Run monitoring dashboard
    monitor.run_monitor(args.refresh)

if __name__ == "__main__":
    main()
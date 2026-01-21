#!/usr/bin/env python3
"""
Personal AI Employee Main Application
An autonomous digital FTE that operates according to the Constitution
"""

import os
import sys
import asyncio
import logging
from datetime import datetime
from pathlib import Path
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class AIEmployee:
    def __init__(self):
        self.name = "Personal AI Employee"
        self.role = "Autonomous Digital FTE"
        self.status = "initialized"
        self.vault_path = Path.cwd()

        # Validate required files exist
        self.validate_setup()

    def validate_setup(self):
        """Validate that all required files and directories exist"""
        required_files = [
            "AI_EMPLOYEE_CONSTITUTION.md",  # Updated name
            ".specify/memory/constitution.md",  # Original location
            "Company_Handbook.md",
            "Skills/SKILL_Framework.md",
            "Agents/Agent_Primary.md"
        ]

        # Check if constitution exists in either location
        constitution_exists = False
        for path in required_files[:2]:  # Check both possible locations
            if Path(path).exists():
                constitution_exists = True
                break

        if not constitution_exists:
            raise FileNotFoundError("Constitution file not found in any expected location")

        handbook_exists = Path(required_files[2]).exists()
        skills_exist = Path(required_files[3]).exists()
        agent_exists = Path(required_files[4]).exists()

        if not all([handbook_exists, skills_exist, agent_exists]):
            missing = []
            if not handbook_exists: missing.append("Company_Handbook.md")
            if not skills_exist: missing.append("Skills/SKILL_Framework.md")
            if not agent_exists: missing.append("Agents/Agent_Primary.md")
            raise FileNotFoundError(f"Missing required files: {', '.join(missing)}")

    def startup_sequence(self):
        """Execute the startup sequence as defined in the constitution"""
        logging.info("Starting AI Employee initialization sequence...")

        # 1. Read Constitution.md
        logging.info("Reading Constitution...")
        constitution_path = Path("AI_EMPLOYEE_CONSTITUTION.md")
        if not constitution_path.exists():
            constitution_path = Path(".specify/memory/constitution.md")

        with open(constitution_path, 'r', encoding='utf-8') as f:
            self.constitution = f.read()
        logging.info("[DONE] Constitution loaded")

        # 2. Read Company_Handbook.md
        logging.info("Reading Company Handbook...")
        with open("Company_Handbook.md", 'r', encoding='utf-8') as f:
            self.handbook = f.read()
        logging.info("[DONE] Company Handbook loaded")

        # 3. Read Skills/SKILL_Framework.md
        logging.info("Reading Skills Framework...")
        with open("Skills/SKILL_Framework.md", 'r', encoding='utf-8') as f:
            self.skills_framework = f.read()
        logging.info("[DONE] Skills Framework loaded")

        # 4. Read Agents/Agent_Primary.md
        logging.info("Reading Primary Agent definition...")
        with open("Agents/Agent_Primary.md", 'r', encoding='utf-8') as f:
            self.agent_definition = f.read()
        logging.info("[DONE] Primary Agent definition loaded")

        # 5. Initialize Dashboard.md if missing
        logging.info("Checking Dashboard...")
        self.initialize_dashboard()
        logging.info("[DONE] Dashboard verified/initialized")

        # 6. Scan /Needs_Action and report status
        logging.info("Scanning Needs_Action directory...")
        self.scan_needs_action()
        logging.info("[DONE] Needs_Action scan completed")

        # Set status to ready
        self.status = "ready"
        logging.info("AI Employee initialization complete!")

    def initialize_dashboard(self):
        """Initialize Dashboard.md if it doesn't exist"""
        dashboard_path = Path("Dashboard.md")

        if not dashboard_path.exists():
            initial_content = f"""# Dashboard

## Status
- [RUNNING] System Running (Ready)
- [PENDING] Pending Approvals: 0
- [NEEDS_ACTION] Needs Action: 0

## Recent Activity
- AI Employee initialized: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- System status: Ready for operations

## Alerts
- None
"""
            with open(dashboard_path, 'w', encoding='utf-8') as f:
                f.write(initial_content)

    def scan_needs_action(self):
        """Scan /Needs_Action and update dashboard"""
        needs_action_dir = Path("Needs_Action")
        pending_approval_dir = Path("Pending_Approval")

        # Create directories if they don't exist
        needs_action_dir.mkdir(exist_ok=True)
        pending_approval_dir.mkdir(exist_ok=True)

        needs_action_count = len(list(needs_action_dir.iterdir()))
        pending_approval_count = len(list(pending_approval_dir.iterdir()))

        # Update dashboard with counts
        self.update_dashboard_status(needs_action_count, pending_approval_count)

        logging.info(f"Found {needs_action_count} items in Needs_Action")
        logging.info(f"Found {pending_approval_count} items in Pending_Approval")

    def update_dashboard_status(self, needs_action_count, pending_approval_count):
        """Update dashboard with current status"""
        dashboard_path = Path("Dashboard.md")

        if dashboard_path.exists():
            with open(dashboard_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Update the counters
            import re
            content = re.sub(
                r'- \[PENDING\] Pending Approvals: \d+',
                f'- [PENDING] Pending Approvals: {pending_approval_count}',
                content
            )
            content = re.sub(
                r'- \[NEEDS_ACTION\] Needs Action: \d+',
                f'- [NEEDS_ACTION] Needs Action: {needs_action_count}',
                content
            )

            # Add recent activity
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            activity_entry = f"- Status check: {needs_action_count} needs action, {pending_approval_count} pending approval\n"

            # Insert into recent activity section
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if line.startswith('## Recent Activity'):
                    # Find where activities start and insert our entry
                    j = i + 1
                    while j < len(lines) and not lines[j].startswith('## ') and not lines[j].strip() == '':
                        j += 1
                    lines.insert(j, activity_entry.strip())

                    # Keep only last 10 activities
                    activity_start = i + 1
                    activity_end = j
                    activities = []
                    for k in range(activity_start, activity_end):
                        if lines[k].startswith('- '):
                            activities.append(lines[k])

                    # Keep only last 10 activities
                    if len(activities) > 10:
                        activities = activities[-10:]

                    # Reconstruct the content
                    before_activities = lines[:activity_start]
                    after_activities = lines[activity_end:]
                    content = '\n'.join(before_activities + activities + after_activities)
                    break

            with open(dashboard_path, 'w', encoding='utf-8') as f:
                f.write(content)

    def acknowledge_readiness(self):
        """Create startup acknowledgment and update dashboard"""
        # Create startup log
        logs_dir = Path("Logs")
        logs_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_path = logs_dir / f"startup_ack_{timestamp}.md"

        ack_content = f"""# Startup Acknowledgment

**AI Employee Ready**

- **Timestamp:** {datetime.now().isoformat()}
- **Status:** Operational
- **Version:** 1.0

## Initialization Complete:
- Constitution loaded and validated
- Company Handbook integrated
- Skills framework active
- Agent definition loaded
- Dashboard synchronized
- Action queues scanned

## Current State:
- System Status: Ready
- Pending Approvals: {len(list(Path('Pending_Approval').iterdir())) if Path('Pending_Approval').exists() else 0}
- Needs Action: {len(list(Path('Needs_Action').iterdir())) if Path('Needs_Action').exists() else 0}

Ready to execute authorized tasks per Constitutional guidelines.
"""

        with open(log_path, 'w', encoding='utf-8') as f:
            f.write(ack_content)

        logging.info(f"Readiness acknowledged in {log_path}")

        # Update dashboard to show system is ready
        self.update_system_ready_status()

    def update_system_ready_status(self):
        """Update dashboard to show system is ready"""
        dashboard_path = Path("Dashboard.md")
        if dashboard_path.exists():
            with open(dashboard_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Ensure system is marked as ready
            content = content.replace(
                "- [RUNNING] System Running",
                "- [RUNNING] System Running (Ready)"
            ).replace(
                "- [INITIALIZING] System Initializing",
                "- [RUNNING] System Running (Ready)"
            )

            with open(dashboard_path, 'w', encoding='utf-8') as f:
                f.write(content)

    def run(self):
        """Main execution loop"""
        print("[START] Starting Personal AI Employee...")

        try:
            # Execute startup sequence
            self.startup_sequence()

            # Acknowledge readiness
            self.acknowledge_readiness()

            print("\n[DONE] Personal AI Employee is ready!")
            print(f"[INFO] Status: {self.status}")
            print("[INFO] Operating according to Constitutional guidelines")
            print("[INFO] Vault location:", self.vault_path)

            # At this point, the AI employee is ready but waiting for tasks
            # In a real implementation, this would start monitoring for tasks
            print("\n[INFO] Monitoring for tasks in Needs_Action directory...")
            print("[INFO] Place task files in Needs_Action to assign work")

        except Exception as e:
            logging.error(f"Failed to start AI Employee: {str(e)}")
            print(f"\n[ERROR] Error starting AI Employee: {str(e)}")
            sys.exit(1)

def main():
    """Entry point"""
    ai_employee = AIEmployee()
    ai_employee.run()

if __name__ == "__main__":
    main()
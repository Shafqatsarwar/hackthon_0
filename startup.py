#!/usr/bin/env python3
"""
Personal AI Employee Startup Script
Follows the initialization sequence as defined in Agent_Primary.md
"""

import os
import sys
import json
from datetime import datetime
import logging
from pathlib import Path

def setup_logging():
    """Setup logging for the AI Employee"""
    log_dir = Path("Logs")
    log_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_dir / f"startup_{timestamp}.log"

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return log_file

def read_constitution():
    """Read and validate Constitution.md"""
    constitution_path = Path("AI_EMPLOYEE_CONSTITUTION.md")  # Updated name from what was shown

    # Check if the updated constitution exists
    if not constitution_path.exists():
        # Try the original constitution path
        constitution_path = Path(".specify/memory/constitution.md")
        if not constitution_path.exists():
            raise FileNotFoundError("Constitution file not found")

    with open(constitution_path, 'r', encoding='utf-8') as f:
        content = f.read()

    logging.info(f"Constitution loaded from {constitution_path}")
    return content

def read_company_handbook():
    """Read Company_Handbook.md"""
    handbook_path = Path("Company_Handbook.md")

    if not handbook_path.exists():
        raise FileNotFoundError("Company_Handbook.md not found")

    with open(handbook_path, 'r', encoding='utf-8') as f:
        content = f.read()

    logging.info("Company Handbook loaded")
    return content

def read_skills_framework():
    """Read Skills/SKILL_Framework.md"""
    skills_path = Path("Skills/SKILL_Framework.md")

    if not skills_path.exists():
        raise FileNotFoundError("Skills/SKILL_Framework.md not found")

    with open(skills_path, 'r', encoding='utf-8') as f:
        content = f.read()

    logging.info("Skills Framework loaded")
    return content

def read_primary_agent():
    """Read Agents/Agent_Primary.md"""
    agent_path = Path("Agents/Agent_Primary.md")

    if not agent_path.exists():
        raise FileNotFoundError("Agents/Agent_Primary.md not found")

    with open(agent_path, 'r', encoding='utf-8') as f:
        content = f.read()

    logging.info("Primary Agent definition loaded")
    return content

def initialize_dashboard():
    """Initialize Dashboard.md if missing"""
    dashboard_path = Path("Dashboard.md")

    if not dashboard_path.exists():
        initial_content = """# Dashboard

## Status
- 🟢 System Running
- ⏳ Pending Approvals: 0
- 📬 Needs Action: 0

## Recent Activity
- AI Employee initialized: {}

## Alerts
- None
""".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        with open(dashboard_path, 'w', encoding='utf-8') as f:
            f.write(initial_content)

        logging.info("Dashboard.md initialized")
    else:
        logging.info("Dashboard.md already exists")

def scan_needs_action():
    """Scan /Needs_Action and report status"""
    needs_action_dir = Path("Needs_Action")
    needs_action_count = 0
    pending_approval_dir = Path("Pending_Approval")
    pending_approval_count = 0

    if needs_action_dir.exists() and needs_action_dir.is_dir():
        needs_action_count = len(list(needs_action_dir.iterdir()))

    if pending_approval_dir.exists() and pending_approval_dir.is_dir():
        pending_approval_count = len(list(pending_approval_dir.iterdir()))

    logging.info(f"Scanned Needs_Action: {needs_action_count} items")
    logging.info(f"Scanned Pending_Approval: {pending_approval_count} items")

    # Update dashboard with counts
    update_dashboard_counts(needs_action_count, pending_approval_count)

    return needs_action_count, pending_approval_count

def update_dashboard_counts(needs_action_count, pending_approval_count):
    """Update the dashboard with current counts"""
    dashboard_path = Path("Dashboard.md")

    if dashboard_path.exists():
        with open(dashboard_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Update the status section
        import re
        content = re.sub(r'- ⏳ Pending Approvals: \d+', f'- ⏳ Pending Approvals: {pending_approval_count}', content)
        content = re.sub(r'- 📬 Needs Action: \d+', f'- 📬 Needs Action: {needs_action_count}', content)

        # Add recent activity
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        activity_line = f"- Status check: {needs_action_count} needs action, {pending_approval_count} pending approval\n"

        # Find the recent activity section and add the new line
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('## Recent Activity'):
                # Insert after the header and any existing activity markers
                insert_pos = i + 1
                while insert_pos < len(lines) and lines[insert_pos].startswith('- '):
                    insert_pos += 1

                lines.insert(insert_pos, activity_line.rstrip())

                # Limit to last 5 activities
                activity_start = insert_pos
                while activity_start > 0 and lines[activity_start - 1].startswith('## Recent Activity'):
                    activity_start -= 1

                # Find all activity lines
                activity_lines = []
                j = activity_start + 1
                while j < len(lines) and lines[j].startswith('- '):
                    activity_lines.append(lines[j])
                    j += 1

                # Keep only the most recent 5
                if len(activity_lines) > 5:
                    # Replace the activity section
                    new_activity_section = lines[:activity_start + 1] + activity_lines[-5:] + lines[j:]
                    content = '\n'.join(new_activity_section)

                break

        with open(dashboard_path, 'w', encoding='utf-8') as f:
            f.write(content)

def create_startup_log():
    """Create startup acknowledgment log file"""
    logs_dir = Path("Logs")
    logs_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = f"startup_ack_{timestamp}.md"
    log_path = logs_dir / log_filename

    startup_info = f"""# Startup Acknowledgment Log

**Timestamp:** {datetime.now().isoformat()}
**Status:** Ready
**Initialization Sequence:** Complete

## Completed Steps:
- ✅ Read Constitution.md
- ✅ Read Company_Handbook.md
- ✅ Read Skills/SKILL_Framework.md
- ✅ Read Agents/Agent_Primary.md
- ✅ Initialized Dashboard.md (if missing)
- ✅ Scanned /Needs_Action and reported status

## Current Status:
- Pending Approvals: {len(list(Path('Pending_Approval').iterdir())) if Path('Pending_Approval').exists() else 0}
- Needs Action: {len(list(Path('Needs_Action').iterdir())) if Path('Needs_Action').exists() else 0}

## System Ready
The Personal AI Employee system is initialized and awaiting further instructions.
"""

    with open(log_path, 'w', encoding='utf-8') as f:
        f.write(startup_info)

    logging.info(f"Startup acknowledgment created: {log_path}")
    return log_path

def main():
    """Main initialization function"""
    print("Initializing Personal AI Employee...")

    # Setup logging first
    log_file = setup_logging()
    logging.info("AI Employee startup initiated")

    try:
        # Step 1: Read Constitution.md
        constitution_content = read_constitution()

        # Step 2: Read Company_Handbook.md
        handbook_content = read_company_handbook()

        # Step 3: Read Skills/SKILL_Framework.md
        skills_content = read_skills_framework()

        # Step 4: Read Agents/Agent_Primary.md
        agent_content = read_primary_agent()

        # Step 5: Initialize Dashboard.md if missing
        initialize_dashboard()

        # Step 6: Scan /Needs_Action and report status
        needs_action_count, pending_approval_count = scan_needs_action()

        # Step 7: Create startup acknowledgment
        startup_log = create_startup_log()

        print(f"\n✅ Initialization complete!")
        print(f"📄 Startup log created: {startup_log}")
        print(f"📊 Dashboard updated with {needs_action_count} needs action, {pending_approval_count} pending approval")
        print(f"📝 Log file: {log_file}")

        # Final status update to dashboard
        dashboard_path = Path("Dashboard.md")
        if dashboard_path.exists():
            with open(dashboard_path, 'r+', encoding='utf-8') as f:
                content = f.read()
                # Update status to indicate system is ready
                content = content.replace("- 🟢 System Running", "- 🟢 System Running (Ready)")
                f.seek(0)
                f.write(content)
                f.truncate()

        logging.info("AI Employee initialization complete and ready for operations")

    except Exception as e:
        logging.error(f"Initialization failed: {str(e)}")
        print(f"\n❌ Initialization failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
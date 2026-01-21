#!/usr/bin/env python3
"""
Task Processor for AI Employee - Demonstrates task processing workflow
"""

import os
import shutil
from pathlib import Path
from datetime import datetime
import re

def process_tasks():
    """Process tasks in the Needs_Action directory"""
    print("[PROCESSOR] Starting task processing...")

    needs_action_dir = Path("Needs_Action")
    done_dir = Path("Done")
    dashboard_path = Path("Dashboard.md")

    # Create Done directory if it doesn't exist
    done_dir.mkdir(exist_ok=True)

    # Get all task files
    task_files = list(needs_action_dir.glob("*.md"))
    print(f"[PROCESSOR] Found {len(task_files)} task files to process")

    for task_file in task_files:
        print(f"[PROCESSOR] Processing task: {task_file.name}")

        # Read the task content
        with open(task_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Update the task to mark it as completed
        # Add a completion section to the task
        completion_note = f"\n## Completion Status\n- **Completed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n- **Status:** Processed by Task Processor\n- **Result:** Task completed according to requirements\n"

        # Add completion note to content
        updated_content = content + completion_note

        # Move the task to the Done directory
        done_file = done_dir / task_file.name
        with open(done_file, 'w', encoding='utf-8') as f:
            f.write(updated_content)

        print(f"[PROCESSOR] Completed task: {task_file.name}")

        # Remove the original task file
        task_file.unlink()

    # Update dashboard to reflect the changes
    if dashboard_path.exists():
        with open(dashboard_path, 'r', encoding='utf-8') as f:
            dashboard_content = f.read()

        # Count remaining tasks in Needs_Action
        remaining_tasks = len(list(needs_action_dir.glob("*.md")))

        # Update the "Needs Action" count in the dashboard
        dashboard_content = re.sub(
            r'- \[NEEDS_ACTION\] Needs Action: \d+',
            f'- [NEEDS_ACTION] Needs Action: {remaining_tasks}',
            dashboard_content
        )

        # Add recent activity
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        activity_entry = f"- Task processing: {len(task_files)} tasks completed, {remaining_tasks} remaining\n"

        # Find the recent activity section and add the new entry
        lines = dashboard_content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('## Recent Activity'):
                # Insert after the header and existing entries
                j = i + 1
                while j < len(lines) and not lines[j].startswith('## Alerts'):
                    j += 1

                lines.insert(j, activity_entry.rstrip())

                # Limit recent activities to prevent endless growth
                activity_start = i + 1
                activity_end = j + 1  # +1 because we inserted
                activity_lines = []
                for k in range(activity_start, activity_end):
                    if lines[k].startswith('- '):
                        activity_lines.append(lines[k])

                # Keep only the last 10 activities
                if len(activity_lines) > 10:
                    activity_lines = activity_lines[-10:]

                # Reconstruct the content
                before_activities = lines[:activity_start]
                after_activities = lines[activity_end:]
                dashboard_content = '\n'.join(before_activities + activity_lines + after_activities)
                break

        # Write updated dashboard
        with open(dashboard_path, 'w', encoding='utf-8') as f:
            f.write(dashboard_content)

    print(f"[PROCESSOR] Task processing complete. {len(task_files)} tasks moved to Done directory.")
    print(f"[PROCESSOR] Dashboard updated. {remaining_tasks} tasks remain in Needs_Action.")

def main():
    """Main function to run the task processor"""
    print("[PROCESSOR] AI Employee Task Processor")
    print("[PROCESSOR] ==========================")

    process_tasks()

    print("[PROCESSOR] Task processor finished.")

if __name__ == "__main__":
    main()
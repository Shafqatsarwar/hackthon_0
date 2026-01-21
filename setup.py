#!/usr/bin/env python3
"""
Dependency Installation Script for AI Employee
"""

import subprocess
import sys
import os
from pathlib import Path

def install_python_dependencies():
    """Install Python dependencies from requirements.txt"""
    print("[INFO] Installing Python dependencies...")

    # Check if requirements.txt exists
    req_file = Path("requirements.txt")
    if not req_file.exists():
        print(f"⚠️  {req_file} not found, creating from pyproject.toml...")

        # Create requirements.txt from pyproject.toml
        pyproject_file = Path("pyproject.toml")
        if pyproject_file.exists():
            with open(pyproject_file, 'r') as f:
                content = f.read()

            # Extract dependencies from pyproject.toml
            import re
            deps_match = re.search(r'dependencies = \[(.*?)\]', content, re.DOTALL)
            if deps_match:
                deps_str = deps_match.group(1)
                # Clean up the dependencies string
                deps_list = [dep.strip().strip('"') for dep in deps_str.split(',')]

                # Write to requirements.txt
                with open('requirements.txt', 'w') as f:
                    for dep in deps_list:
                        if dep:  # Skip empty strings
                            f.write(dep + '\n')

                print("[DONE] requirements.txt created from pyproject.toml")
            else:
                print("[ERROR] Could not extract dependencies from pyproject.toml")
                return False

    try:
        # Install dependencies
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True, capture_output=True, text=True)

        print("[DONE] Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install Python dependencies: {e}")
        print(f"Output: {e.output if hasattr(e, 'output') else 'No output'}")
        return False

def install_node_dependencies():
    """Install Node.js dependencies from package.json"""
    print("[INFO] Installing Node.js dependencies...")

    package_json = Path("package.json")
    if not package_json.exists():
        print("[INFO] package.json not found, skipping Node.js dependencies")
        return True

    try:
        result = subprocess.run([
            "npm", "install"
        ], check=True, capture_output=True, text=True)

        print("[DONE] Node.js dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install Node.js dependencies: {e}")
        print("[TIP] Make sure Node.js and npm are installed and in your PATH")
        return False
    except FileNotFoundError:
        print("[WARN] npm command not found, skipping Node.js dependencies")
        print("[TIP] Install Node.js to use JavaScript dependencies")
        return True  # Not critical, so continue

def setup_directories():
    """Create required directories"""
    print("[INFO] Setting up required directories...")

    dirs_to_create = [
        "Needs_Action",
        "Pending_Approval",
        "Done",
        "Logs",
        "Plans",
        "Vault",  # Main vault directory
        "Skills",
        "Agents",
        "ChatHistory"
    ]

    for dir_name in dirs_to_create:
        path = Path(dir_name)
        path.mkdir(exist_ok=True)
        print(f"   [OK] {dir_name}/")

    print("[DONE] All required directories created")

def create_example_task():
    """Create an example task to demonstrate the system"""
    print("[TASK] Creating example task...")

    example_task = """# Example Task: Research AI Trends

## Objective
Research current trends in AI development and summarize findings.

## Context
The human operator wants to stay updated on AI industry developments.

## Steps
- [ ] Search for recent AI research papers
- [ ] Identify key trends and breakthroughs
- [ ] Create summary document
- [ ] Add insights to knowledge base

## Success Criteria
- Well-researched, accurate summary
- Clear presentation of trends
- Actionable insights for the operator

## Approval Required
This task requires no special approval for research and summarization.
"""

    task_path = Path("Needs_Action") / "EXAMPLE_RESEARCH_TASK.md"
    with open(task_path, 'w', encoding='utf-8') as f:
        f.write(example_task)

    print(f"[DONE] Example task created: {task_path}")

def main():
    """Main installation function"""
    print("AI Employee Setup")
    print("="*50)

    # Change to the project directory
    project_dir = Path(__file__).parent
    os.chdir(project_dir)
    print(f"[DIR] Working in directory: {os.getcwd()}")

    # Setup directories first
    setup_directories()

    # Install dependencies
    python_success = install_python_dependencies()
    node_success = install_node_dependencies()

    # Create example task
    create_example_task()

    print("\n" + "="*50)
    print("[SUCCESS] Setup Complete!")
    print()

    if python_success:
        print("[DONE] Python dependencies installed")
    else:
        print("[ERROR] Python dependencies failed")

    if node_success:
        print("[DONE] Node.js dependencies installed (if needed)")
    else:
        print("[ERROR] Node.js dependencies failed (non-critical)")

    print("[DONE] Directories created")
    print("[DONE] Example task created")
    print()
    print("[INFO] Next steps:")
    print("   1. Add your API keys to .env file")
    print("   2. Run: python ai_employee.py")
    print("   3. Place task files in Needs_Action/ to assign work")
    print()
    print("[INFO] To run the AI Employee:")
    print("   python ai_employee.py")

if __name__ == "__main__":
    main()
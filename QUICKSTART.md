# Quick Start Guide 🚀

Get your Personal AI Employee up and running in 5 minutes!

## Prerequisites Check ✓

Before starting, ensure you have:
- [ ] Python 3.13 or higher installed
- [ ] pip (Python package manager)
- [ ] Internet connection
- [ ] Anthropic API key ([Get one here](https://console.anthropic.com/))

## Installation Steps

### Step 1: Install Python Dependencies (2 minutes)

Open your terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

This will install all required Python packages.

### Step 2: Install Playwright Browsers (1 minute)

```bash
python -m playwright install
```

This installs the browsers needed for web automation.

### Step 3: Configure Environment Variables (1 minute)

1. Copy the environment template:
   ```bash
   copy .env.example .env
   ```

2. Open `.env` in a text editor and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your_actual_api_key_here
   ```

3. Save the file.

### Step 4: Run the AI Employee (30 seconds)

```bash
python ai_employee.py
```

You should see startup messages and the system will create a `Dashboard.md` file.

## Verify Installation

### Check 1: Dashboard Created
Look for `Dashboard.md` in the project root. It should contain system status information.

### Check 2: Logs Directory
Check the `Logs/` directory for startup acknowledgment files.

### Check 3: No Errors
The terminal should show successful startup without errors.

## Your First Task

### Create a Simple Task

1. Create a new file in `Needs_Action/` directory:
   ```
   Needs_Action/my_first_task.md
   ```

2. Add this content:
   ```markdown
   # My First Task
   
   ## Objective
   Analyze the current project structure and provide a summary.
   
   ## Steps
   - Review all directories
   - List key files
   - Provide recommendations
   
   ## Success Criteria
   - Clear summary of project structure
   - Actionable recommendations
   ```

3. The AI Employee will automatically detect and process this task!

## Monitor Activity

### Dashboard
Open `Dashboard.md` to see:
- System status
- Pending approvals count
- Tasks in queue
- Recent activity

### Logs
Check `Logs/` directory for:
- Startup acknowledgments
- Task processing logs
- System activity

### Approvals
Check `Pending_Approval/` for:
- Actions requiring your approval
- Review and approve/reject as needed

## Common Commands

### Start the AI Employee
```bash
python ai_employee.py
```

### Run Setup Again
```bash
python setup.py
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Update Playwright
```bash
python -m playwright install
```

## Troubleshooting

### "Module not found" Error
```bash
pip install -r requirements.txt
```

### "Python not found" Error
- Ensure Python 3.13+ is installed
- Add Python to your system PATH

### "API key not found" Error
- Check `.env` file exists
- Verify `ANTHROPIC_API_KEY` is set
- Ensure no extra spaces in the key

### "Permission denied" Error
- Run terminal as Administrator (Windows)
- Use `sudo` on Linux/Mac (if needed)

## Next Steps

1. **Read the Guide**: Check `Guide.md` for detailed documentation
2. **Explore Skills**: Review `skills/` directory for available capabilities
3. **Review Constitution**: Read `.specify/memory/constitution.md` to understand AI principles
4. **Create Tasks**: Add more tasks to `Needs_Action/` directory
5. **Monitor Dashboard**: Keep an eye on `Dashboard.md` for status updates

## Quick Reference

### Directory Structure
```
Needs_Action/       → Add tasks here
Pending_Approval/   → Review approvals here
Done/               → Completed tasks
Logs/               → System logs
Dashboard.md        → System status
```

### Key Files
```
.env                → Your API keys (keep secret!)
README.md           → Project overview
Guide.md            → Detailed guide
INSTALLATION.md     → Full installation guide
```

## Getting Help

- **Installation Issues**: See `INSTALLATION.md`
- **Usage Questions**: See `Guide.md`
- **Contributing**: See `CONTRIBUTING.md`
- **Project Overview**: See `README.md`

## Tips for Success

1. **Start Small**: Begin with simple tasks to understand the system
2. **Review Approvals**: Always review pending approvals carefully
3. **Monitor Logs**: Check logs regularly for insights
4. **Read Documentation**: The guides contain valuable information
5. **Experiment**: Try different types of tasks to explore capabilities

## Example Tasks to Try

### Task 1: Research
```markdown
# Research Task
Research the latest trends in AI development and summarize findings.
```

### Task 2: Analysis
```markdown
# Analysis Task
Analyze the project structure and suggest improvements.
```

### Task 3: Planning
```markdown
# Planning Task
Create a weekly plan for project development tasks.
```

## Safety Reminders

- ✅ Review all approval requests before accepting
- ✅ Keep your API keys secret
- ✅ Monitor system activity regularly
- ✅ Read the constitutional framework
- ✅ Understand autonomy boundaries

---

## You're All Set! 🎉

Your Personal AI Employee is now ready to help you with:
- Task automation
- Research and analysis
- Content creation
- Planning and scheduling
- Information organization

**Start by creating your first task in `Needs_Action/` and watch the magic happen!**

---

**Need More Help?**
- Full Guide: `Guide.md`
- Installation: `INSTALLATION.md`
- Project Info: `README.md`
- Checklist: `CHECKLIST.md`

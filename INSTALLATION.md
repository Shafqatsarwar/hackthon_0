# Installation Guide - Personal AI Employee

## Prerequisites

Before installing the Personal AI Employee, ensure you have the following installed on your system:

### Required Software
- **Python 3.13 or higher** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **pip** (Python package manager) - Usually comes with Python

### Optional Software
- **Node.js** (v18 or higher) - Required only if using JavaScript dependencies
- **npm** (Node package manager) - Comes with Node.js

## Quick Start Installation

### Step 1: Clone or Download the Project

```bash
# If using Git
git clone <repository-url>
cd hackthon_0

# Or download and extract the ZIP file, then navigate to the directory
cd hackthon_0
```

### Step 2: Run the Setup Script

The setup script will automatically:
- Create all required directories
- Install Python dependencies
- Install Node.js dependencies (if Node.js is available)
- Create example tasks

```bash
python setup.py
```

### Step 3: Configure Environment Variables

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit the `.env` file and add your API keys:
   ```
   ANTHROPIC_API_KEY=your_actual_api_key_here
   ```

### Step 4: Install Playwright Browsers (Required for Web Automation)

```bash
python -m playwright install
```

### Step 5: Run the AI Employee

```bash
python ai_employee.py
```

## Manual Installation (Alternative Method)

If the automatic setup script fails, follow these manual steps:

### 1. Create Required Directories

```bash
mkdir Needs_Action Pending_Approval Done Logs Plans Vault skills Agents ChatHistory
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install packages individually:
```bash
pip install python-dotenv rich google-api-python-client google-auth google-auth-oauthlib anthropic playwright watchdog requests aiohttp pydantic
```

### 3. Install Node.js Dependencies (Optional)

```bash
npm install
```

### 4. Install Playwright Browsers

```bash
python -m playwright install
```

### 5. Configure Environment Variables

Follow Step 3 from the Quick Start section above.

## Verification

After installation, verify everything is working:

### 1. Check Python Version
```bash
python --version
```
Should show Python 3.13 or higher.

### 2. Check Installed Packages
```bash
pip list
```
Verify all required packages are installed.

### 3. Check Directory Structure
Ensure the following directories exist:
- `Needs_Action/`
- `Pending_Approval/`
- `Done/`
- `Logs/`
- `Plans/`
- `Vault/`
- `skills/`
- `Agents/`
- `ChatHistory/`

### 4. Test Run
```bash
python ai_employee.py
```
The system should start without errors and create a `Dashboard.md` file.

## Troubleshooting

### Python Version Issues

**Problem**: Python version is lower than 3.13

**Solution**: 
- Download and install Python 3.13+ from [python.org](https://www.python.org/downloads/)
- On Windows, make sure to check "Add Python to PATH" during installation

### pip Not Found

**Problem**: `pip` command not recognized

**Solution**:
```bash
python -m pip install --upgrade pip
```

### Permission Errors

**Problem**: Permission denied when installing packages

**Solution**:
- On Windows: Run Command Prompt or PowerShell as Administrator
- On Linux/Mac: Use `sudo` or install in a virtual environment

### Virtual Environment (Recommended)

To avoid conflicts with other Python projects:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Playwright Installation Issues

**Problem**: Playwright browsers not installing

**Solution**:
```bash
# Install with dependencies
python -m playwright install --with-deps

# Or install specific browser
python -m playwright install chromium
```

### Character Encoding Errors

**Problem**: Encoding errors when reading files

**Solution**:
- Ensure your system locale supports UTF-8
- On Windows, use PowerShell instead of Command Prompt
- Set environment variable: `set PYTHONIOENCODING=utf-8`

### Missing API Keys

**Problem**: API key errors when running

**Solution**:
1. Ensure `.env` file exists in the project root
2. Add your Anthropic API key: `ANTHROPIC_API_KEY=your_key_here`
3. Get API key from [Anthropic Console](https://console.anthropic.com/)

## Environment Variables Reference

Create a `.env` file with these variables:

```env
# Required
ANTHROPIC_API_KEY=your_api_key_here

# Optional - MCP Configuration
MCP_SERVER_HOST=localhost
MCP_SERVER_PORT=8080

# Optional - File Paths (defaults shown)
VAULT_PATH=./Vault
LOGS_PATH=./Logs

# Optional - Email Configuration
EMAIL_SMTP_HOST=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your_email@example.com
EMAIL_PASSWORD=your_app_password

# Optional - Google API
GOOGLE_APPLICATION_CREDENTIALS=path/to/credentials.json

# Optional - Playwright
PLAYWRIGHT_HEADLESS=true

# Optional - Security
MAX_FILE_SIZE=10485760
ALLOWED_FILE_TYPES=.txt,.md,.pdf,.doc,.docx,.xls,.xlsx
```

## Next Steps

After successful installation:

1. **Review the Constitution**: Read `.specify/memory/constitution.md` to understand the AI's operating principles
2. **Check the Dashboard**: Open `Dashboard.md` to see system status
3. **Create Tasks**: Add task files to `Needs_Action/` directory
4. **Monitor Activity**: Check `Logs/` directory for system activity
5. **Read the Guide**: Review `Guide.md` for detailed usage instructions

## Getting Help

If you encounter issues not covered here:

1. Check the `Guide.md` file for detailed documentation
2. Review the `README.md` for project overview
3. Check the `Logs/` directory for error messages
4. Ensure all prerequisites are properly installed
5. Verify your `.env` file is correctly configured

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 2GB for dependencies and operation
- **Internet**: Required for API calls and package installation

### Recommended Requirements
- **RAM**: 16GB for optimal performance
- **Disk Space**: 5GB+ for logs and data storage
- **Processor**: Multi-core CPU for better performance

## Updating

To update the AI Employee to the latest version:

```bash
# Pull latest changes (if using Git)
git pull

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Update Playwright browsers
python -m playwright install
```

## Uninstallation

To remove the AI Employee:

1. Delete the project directory
2. If using a virtual environment, delete the `venv/` folder
3. If installed globally, uninstall packages:
   ```bash
   pip uninstall -r requirements.txt -y
   ```

---

**Installation Complete!** You're now ready to use your Personal AI Employee. Run `python ai_employee.py` to start the system.

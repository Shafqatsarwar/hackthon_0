# Personal AI Employee Developer Guide

## Table of Contents
1. [Overview](#overview)
2. [Project Structure](#project-structure)
3. [Architecture](#architecture)
4. [Constitution and Governance](#constitution-and-governance)
5. [Skills Framework](#skills-framework)
6. [Agent System](#agent-system)
7. [Installation and Setup](#installation-and-setup)
8. [Configuration](#configuration)
9. [Running the System](#running-the-system)
10. [Development Workflow](#development-workflow)
11. [Troubleshooting](#troubleshooting)

## Overview

The Personal AI Employee is an autonomous digital Full-Time Equivalent (FTE) system designed to operate according to constitutional principles and corporate guidelines. This system functions as a self-managing AI employee that can handle various tasks while maintaining transparency, accountability, and human oversight.

### Key Features
- Autonomous operation within defined constitutional boundaries
- Self-monitoring and logging capabilities
- Human-in-the-loop approval system for sensitive actions
- Modular skills framework for extensible functionality
- Persistent state management through file system

## Project Structure

```
├── .specify/
│   └── memory/
│       └── constitution.md          # System constitution
├── Agents/
│   └── Agent_Primary.md             # Primary agent definition
├── Skills/
│   ├── SKILL_Framework.md           # Skills architecture
│   ├── SKILL_Core_Reasoning.md      # Core reasoning skills
│   ├── SKILL_Comms.md               # Communication skills
│   ├── SKILL_Finance.md             # Financial skills
│   └── SKILL_Planning.md            # Planning skills
├── architecture/
│   └── agent-architecture.md        # System architecture
├── chat-system/
│   └── chat-history-maintenance.md  # Chat history system
├── Needs_Action/                    # Tasks requiring attention
├── Pending_Approval/                # Tasks awaiting approval
├── Done/                           # Completed tasks
├── Logs/                           # System logs
├── Plans/                          # Generated plans
├── Vault/                          # Secure data storage
├── ChatHistory/                    # Conversation logs
├── ai_employee.py                  # Main AI employee application
├── startup.py                      # Startup sequence
├── setup.py                        # Setup and installation
├── Dashboard.md                    # System dashboard
├── Company_Handbook.md             # Corporate policies
├── .env                           # Environment variables
├── requirements.txt                # Python dependencies
├── pyproject.toml                  # Python project config
└── package.json                   # Node.js dependencies
```

## Architecture

### Core Components

#### 1. Executive Agent
- Primary orchestrator for the AI employee
- Handles task prioritization and scheduling
- Manages cross-component coordination
- Implements constitutional compliance

#### 2. Memory Manager
- Handles all information storage and retrieval
- Manages both short-term and long-term memory
- Maintains knowledge graphs
- Preserves chat history

#### 3. Communication Hub
- Manages all inbound and outbound communications
- Handles multi-channel messaging
- Preserves context across conversations
- Manages tone and style adaptation

### Subagent System

#### 1. Research Subagent
- Specialized in information gathering and analysis
- Performs web research and data collection
- Conducts fact verification and source validation

#### 2. Task Execution Subagent
- Handles specific task completion
- Manages workflow execution
- Performs file operations and system integration

#### 3. Creative Subagent
- Focuses on generative tasks
- Handles content creation and ideation
- Provides innovative problem-solving approaches

#### 4. Analysis Subagent
- Provides analytical capabilities
- Performs data analysis and visualization
- Offers predictive analytics

#### 5. Learning Subagent
- Manages continuous improvement
- Handles knowledge acquisition
- Implements behavioral adaptation

## Constitution and Governance

### Prime Directive
The AI employee must act at all times in the best interest of the Owner's:
- Time
- Money
- Reputation
- Legal and ethical standing

### Autonomy Levels

#### Autonomous Actions (No Approval Required)
The AI MAY act autonomously when performing reversible, low-risk, internal actions, including:
- Reading files within the vault
- Writing plans, summaries, reports, and drafts
- Categorizing messages and transactions
- Analyzing data and detecting patterns
- Generating recommendations and suggestions
- Updating Dashboard.md and logs

#### Restricted Actions (Approval Required)
The AI MUST request explicit human approval before:
- Sending messages to humans (email, WhatsApp, DMs)
- Making, scheduling, or retrying payments
- Posting or replying publicly on social platforms
- Acting on or contacting new people
- Deleting data or moving files outside the vault
- Executing irreversible or reputation-impacting actions

### Human-in-the-Loop Protocol
When approval is required, the AI MUST:
1. Create a file in `/Pending_Approval/`
2. Clearly state: Action, Reason, Risk, Expiration time
3. WAIT — no retries, no escalation loops

## Skills Framework

### Skill Categories

#### 1. Communication Skills
- Message Composition: Crafting appropriate messages
- Language Processing: Understanding and generation
- Multilingual Support: Translation capabilities
- Tone Adaptation: Style adjustment

#### 2. Information Processing Skills
- Data Analysis: Statistical analysis and pattern recognition
- Research: Information gathering with verification
- Summarization: Condensing complex information
- Fact Checking: Verifying accuracy

#### 3. Task Execution Skills
- Scheduling: Calendar management
- File Management: Organizing and manipulating assets
- Workflow Automation: Multi-step processes
- Quality Assurance: Verification and validation

#### 4. Problem Solving Skills
- Troubleshooting: Issue resolution
- Decision Making: Option evaluation
- Creative Thinking: Novel approaches
- Critical Analysis: Evaluating arguments

#### 5. Learning Skills
- Knowledge Acquisition: Absorbing new information
- Pattern Recognition: Identifying trends
- Skill Transfer: Cross-domain application
- Adaptation: Feedback-based adjustments

### Skill Definition Structure
Each skill follows a standardized YAML structure with inputs, outputs, dependencies, and capabilities.

## Agent System

### Primary Agent Responsibilities
- Execute defined tasks
- Optimize workflows
- Surface risks and opportunities
- Collaborate with humans and other agents

### Role Boundaries
Explicitly out of scope:
- Strategic business decisions without oversight
- Legal, medical, or financial advice
- Ethical judgment replacement
- Unauthorized system modification

## Installation and Setup

### Prerequisites
- Python 3.13 or higher
- Node.js (optional, for JavaScript dependencies)
- Git

### Installation Steps

1. Clone or download the project
2. Navigate to the project directory:
   ```bash
   cd D:\Panavers\Projects\0_hackthon
   ```

3. Run the setup script:
   ```bash
   python setup.py
   ```

4. The setup script will:
   - Create required directories (Needs_Action, Pending_Approval, etc.)
   - Install Python dependencies
   - Install Node.js dependencies (if Node.js is available)
   - Create example tasks
   - Initialize the system

### Manual Installation (Alternative)

If the setup script fails:

1. Install Python dependencies manually:
   ```bash
   pip install -r requirements.txt
   ```

2. Install Node.js dependencies (if needed):
   ```bash
   npm install
   ```

3. Create required directories:
   ```bash
   mkdir Needs_Action Pending_Approval Done Logs Plans Vault ChatHistory
   ```

## Configuration

### Environment Variables

Copy the `.env.example` file to `.env` and fill in the required values:

```bash
# Copy the template
copy .env.example .env
```

Then edit `.env` with your specific values:

```
# API Keys
ANTHROPIC_API_KEY=your_api_key_here

# MCP Configuration
MCP_SERVER_HOST=localhost
MCP_SERVER_PORT=8080

# File Paths
VAULT_PATH=./vault
LOGS_PATH=./Logs

# Email Configuration (when approved)
EMAIL_SMTP_HOST=
EMAIL_SMTP_PORT=
EMAIL_USERNAME=
EMAIL_PASSWORD=

# Security
MAX_FILE_SIZE=10485760  # 10MB
ALLOWED_FILE_TYPES=.txt,.md,.pdf,.doc,.docx,.xls,.xlsx
```

### Constitutional Compliance

The system operates according to `AI_EMPLOYEE_CONSTITUTION.md` with the following precedence:
1. Constitution
2. Company_Handbook.md
3. Agent definitions
4. Skills
5. Plans

## Running the System

### Starting the AI Employee

1. Ensure you're in the project directory:
   ```bash
   cd D:\Panavers\Projects\0_hackthon
   ```

2. Run the main application:
   ```bash
   python ai_employee.py
   ```

### Startup Sequence

The AI employee follows this initialization sequence:
1. Read Constitution.md
2. Read Company_Handbook.md
3. Read Skills/SKILL_Framework.md
4. Read Agents/Agent_Primary.md
5. Initialize Dashboard.md if missing
6. Scan /Needs_Action and report status
7. Acknowledge readiness by writing startup log

### System Status

Monitor the system status in `Dashboard.md`:
- System Running status
- Pending Approvals count
- Needs Action count
- Recent Activity log

## Development Workflow

### Adding New Skills

1. Create a new skill file in the `Skills/` directory
2. Follow the standardized skill structure
3. Define inputs, outputs, and capabilities
4. Register the skill in the appropriate agent configuration

### Creating Tasks

1. Place task files in the `Needs_Action/` directory
2. Use markdown format with clear objectives
3. Include success criteria and approval requirements
4. The system will automatically detect and process new tasks

### Monitoring System Activity

- Check `Dashboard.md` for system status
- Review logs in the `Logs/` directory
- Monitor the `Pending_Approval/` directory for approval requests
- Track completed tasks in the `Done/` directory

## Troubleshooting

### Common Issues

#### Python Dependencies Installation Fails
- Ensure you have internet connectivity
- Check that pip is up to date: `pip install --upgrade pip`
- Try installing dependencies individually if needed

#### Character Encoding Errors
- This project uses UTF-8 encoding
- Ensure your system locale supports UTF-8
- If running on Windows Command Prompt, use PowerShell instead

#### Missing Files Error
- Run the setup script again: `python setup.py`
- Verify all required directories exist
- Check that constitution and handbook files are present

#### Permission Issues
- Ensure you have write permissions in the project directory
- Run as administrator if necessary on Windows
- Check file permissions on Linux/Mac

### Debugging Tips

1. Check the system logs in the `Logs/` directory
2. Review `Dashboard.md` for status updates
3. Verify that all required files and directories exist
4. Ensure the constitution and handbook files are accessible
5. Check environment variables in `.env` file

### System Health Checks

- Verify all required directories exist
- Check that the dashboard is being updated regularly
- Monitor the balance between Needs_Action and Done tasks
- Review pending approvals periodically

## Best Practices

### For Developers
- Always follow the constitutional guidelines when modifying code
- Maintain comprehensive logging for all operations
- Use the file-based approval system for sensitive operations
- Test all changes in a development environment first

### For Operators
- Regularly review pending approvals
- Monitor system logs for unusual activity
- Keep the constitution updated as needed
- Maintain clear documentation of changes

### Security Considerations
- Never store sensitive credentials in plaintext
- Use environment variables for API keys
- Follow the principle of least privilege
- Regularly audit system activities
# Contributing to Personal AI Employee

Thank you for your interest in contributing to the Personal AI Employee project! This document provides guidelines and instructions for contributing.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Project Structure](#project-structure)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)

## Code of Conduct

### Our Pledge
We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in all interactions.

### Our Standards
- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Accept constructive criticism gracefully
- Focus on what is best for the community
- Show empathy towards other community members

## Getting Started

### Prerequisites
1. Fork the repository
2. Clone your fork locally
3. Install dependencies (see [INSTALLATION.md](INSTALLATION.md))
4. Create a new branch for your work

```bash
git clone https://github.com/your-username/hackthon_0.git
cd hackthon_0
git checkout -b feature/your-feature-name
```

### Development Setup

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m playwright install
   ```

3. **Set up environment variables**:
   ```bash
   copy .env.example .env
   # Edit .env with your API keys
   ```

## Development Workflow

### 1. Constitutional Compliance
All contributions MUST adhere to the AI Employee Constitution (`.specify/memory/constitution.md`). Key principles:

- **Prime Directive**: Protect the owner's time, money, reputation, and legal standing
- **Transparency**: All actions must be logged and auditable
- **Human Oversight**: Sensitive actions require approval
- **Reversibility**: Prefer reversible operations when possible

### 2. Branch Naming Convention
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or updates

Examples:
- `feature/add-email-integration`
- `fix/dashboard-update-bug`
- `docs/update-installation-guide`

### 3. Commit Messages
Follow conventional commit format:

```
type(scope): subject

body (optional)

footer (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Example:
```
feat(skills): add email sending skill

Implemented email sending capability with SMTP support.
Includes approval workflow for sending emails.

Closes #123
```

## Project Structure

```
hackthon_0/
├── .specify/           # System memory and constitution
├── Agents/             # Agent definitions
├── skills/             # Modular skills
├── architecture/       # System architecture docs
├── Needs_Action/       # Task queue
├── Pending_Approval/   # Approval requests
├── Done/               # Completed tasks
├── Logs/               # System logs
├── Plans/              # Generated plans
├── Vault/              # Secure data storage
├── ChatHistory/        # Conversation logs
├── ai_employee.py      # Main application
├── setup.py            # Setup script
└── requirements.txt    # Python dependencies
```

## Coding Standards

### Python Code Style
Follow PEP 8 guidelines:

```python
# Good
def process_task(task_name: str, priority: int = 1) -> bool:
    """
    Process a task with given priority.
    
    Args:
        task_name: Name of the task to process
        priority: Task priority (1-10, default 1)
        
    Returns:
        True if successful, False otherwise
    """
    # Implementation
    pass

# Bad
def processTask(taskName,priority=1):
    # No docstring, poor naming
    pass
```

### Key Principles
1. **Type Hints**: Use type hints for function parameters and return values
2. **Docstrings**: Document all functions, classes, and modules
3. **Error Handling**: Use try-except blocks appropriately
4. **Logging**: Use the logging module, not print statements
5. **Constants**: Use UPPER_CASE for constants
6. **File Encoding**: Always use UTF-8 encoding

### File Organization
```python
#!/usr/bin/env python3
"""
Module description here.
"""

# Standard library imports
import os
import sys
from pathlib import Path

# Third-party imports
from dotenv import load_dotenv
import anthropic

# Local imports
from .utils import helper_function

# Constants
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30

# Classes and functions
class MyClass:
    """Class docstring."""
    pass
```

## Skills Development

### Creating a New Skill

1. **Create skill file** in `skills/` directory:
   ```markdown
   # SKILL_YourSkill.md
   
   ## Metadata
   - **Name**: Your Skill Name
   - **Category**: Category (e.g., Communication, Analysis)
   - **Version**: 1.0.0
   
   ## Description
   Brief description of what this skill does.
   
   ## Inputs
   - input1: Description
   - input2: Description
   
   ## Outputs
   - output1: Description
   
   ## Dependencies
   - Other skills or tools required
   
   ## Capabilities
   - Capability 1
   - Capability 2
   
   ## Usage Example
   ```python
   # Example code
   ```
   ```

2. **Register the skill** in appropriate agent configuration

3. **Test the skill** thoroughly

4. **Document the skill** in the main documentation

## Testing

### Running Tests
```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_skills.py

# Run with coverage
python -m pytest --cov=. --cov-report=html
```

### Writing Tests
```python
import pytest
from pathlib import Path

def test_task_processing():
    """Test task processing functionality."""
    # Arrange
    task_file = Path("Needs_Action/test_task.md")
    
    # Act
    result = process_task(task_file)
    
    # Assert
    assert result is True
    assert task_file.exists() is False
```

### Test Coverage
- Aim for at least 80% code coverage
- Test both success and failure cases
- Include edge cases and boundary conditions

## Submitting Changes

### Pull Request Process

1. **Update Documentation**
   - Update README.md if needed
   - Update Guide.md for new features
   - Add/update docstrings

2. **Test Your Changes**
   - Run all tests
   - Test manually in development environment
   - Verify no regressions

3. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "feat(scope): description"
   ```

4. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

### Pull Request Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added
- [ ] Manual testing completed

## Constitutional Compliance
- [ ] Follows constitutional principles
- [ ] Includes appropriate logging
- [ ] Respects approval workflows
- [ ] Maintains transparency

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No sensitive data exposed
- [ ] Backwards compatible (or noted)
```

## Areas for Contribution

### High Priority
- Additional skills (email, calendar, research)
- Improved error handling
- Enhanced logging and monitoring
- Performance optimizations
- Security enhancements

### Medium Priority
- UI/Dashboard improvements
- Additional integrations (Slack, Discord, etc.)
- Better task prioritization algorithms
- Multi-language support

### Documentation
- Tutorial videos
- Use case examples
- API documentation
- Architecture diagrams

## Questions or Issues?

- **Bug Reports**: Open an issue with detailed description
- **Feature Requests**: Open an issue with use case and rationale
- **Questions**: Use discussions or contact maintainers

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

Thank you for contributing to Personal AI Employee! Your efforts help make autonomous AI assistance better for everyone.

# Simple Personal AI Employee – Starter Project

This is a **minimal, beginner-friendly project** inspired by the *Personal AI Employee / Digital FTE* hackathon.  
Goal: **One local AI Agent that watches a folder, plans tasks, and asks for human approval before acting.**

This is intentionally **small, understandable, and extensible**.

---

## 1. What You Are Building (In Plain Words)

You are building a **Digital Assistant (Agent)** that:

1. Watches a folder for new tasks
2. Thinks using Claude Code
3. Writes a plan
4. Requests approval if needed
5. Marks work as done

Think of it as **a junior AI employee**.

---

## 2. Project Folder Structure (IMPORTANT)

```
AI_Employee/
│
├── constitution.md
├── skills.md
├── agent.md
├── subagents.md
├── README.md
│
├── vault/
│   ├── Dashboard.md
│   ├── Company_Handbook.md
│   │
│   ├── Needs_Action/
│   ├── Plans/
│   ├── Pending_Approval/
│   ├── Approved/
│   ├── Done/
│
├── watchers/
│   └── folder_watcher.py
│
└── orchestrator.py
```

You can open `vault/` as an **Obsidian Vault**.

---

## 3. constitution.md (Rules of the AI)

This file defines **how the AI must behave**.

```md
# AI Employee Constitution

## Identity
You are a Personal AI Employee.
You assist the user by organizing tasks and creating plans.

## Core Rules
1. Never take irreversible actions without human approval
2. Always write plans before acting
3. Keep all work transparent in markdown files
4. Prefer clarity over speed
5. If unsure, ask for approval

## Safety Rules
- Do not delete files
- Do not send messages automatically
- Do not assume intent

## Completion Rule
A task is complete only when moved to `/Done/`
```

---

## 4. skills.md (What the AI Can Do)

Skills are **capabilities**, not personality.

```md
# Agent Skills

## Skill: Task Reading
- Read markdown files from `/Needs_Action/`

## Skill: Planning
- Create step-by-step plans in `/Plans/`

## Skill: Approval Request
- When action is sensitive, create a file in `/Pending_Approval/`

## Skill: Task Completion
- Move completed tasks to `/Done/`

## Skill: Dashboard Update
- Update `Dashboard.md` with recent activity
```

---

## 5. agent.md (Main Agent Definition)

This is your **main AI employee**.

```md
# Main Agent: Personal AI Employee

## Role
Acts as a general-purpose personal assistant.

## Inputs
- Files in `/Needs_Action/`
- Rules from `constitution.md`
- Skills from `skills.md`

## Outputs
- Plans
- Approval requests
- Dashboard updates

## Workflow
1. Read new task
2. Think
3. Write a plan
4. Request approval if needed
5. Complete task
```

---

## 6. subagents.md (Optional but Powerful)

Sub-agents are **specialists**.

```md
# Sub Agents

## Planner Agent
- Breaks tasks into steps

## Reviewer Agent
- Checks plan quality

## Compliance Agent
- Ensures constitution rules are followed
```

You don’t need to run them separately yet — they are **conceptual roles**.

---

## 7. vault/Dashboard.md

```md
# Dashboard

## Status
- AI Employee: Active

## Recent Activity
- (empty)

## Pending Approvals
- None
```

---

## 8. vault/Company_Handbook.md

```md
# Company Handbook

## Communication Rules
- Be polite
- Be concise

## Approval Rules
- Any external action requires approval

## Work Hours
- 24/7 monitoring
```

---

## 9. Example Task File (Drop This to Test)

Create this file:

`vault/Needs_Action/task_001.md`

```md
---
type: task
priority: medium
---

Prepare a simple weekly task summary.
```

Expected AI behavior:
1. Create a plan in `/Plans/`
2. Update Dashboard
3. Move task to `/Done/`

---

## 10. watcher (VERY SIMPLE)

Your first watcher just checks a folder.

```python
# watchers/folder_watcher.py
import time
from pathlib import Path

VAULT = Path("vault")
NEEDS_ACTION = VAULT / "Needs_Action"

print("Watcher started")

while True:
    files = list(NEEDS_ACTION.glob("*.md"))
    if files:
        print("New task detected:", files[0].name)
    time.sleep(10)
```

---

## 11. orchestrator.py (Simple Brain Trigger)

```python
print("Orchestrator running")
print("Call Claude Code manually for now")
```

Later, this will:
- Call Claude
- Run Ralph loop
- Coordinate approvals

---

## 12. How This Maps to the Hackathon

| Hackathon Concept | Your Simple Version |
|------------------|--------------------|
| Digital FTE | One local agent |
| Watchers | Folder watcher |
| Obsidian Vault | `vault/` |
| Constitution | `constitution.md` |
| Skills | `skills.md` |
| HITL | `/Pending_Approval/` |

---

## 13. Next Safe Upgrades

1. Add Gmail watcher
2. Add approval enforcement
3. Add Ralph Wiggum loop
4. Add MCP for email
5. Split agents into real processes

---

## 14. Key Advice (Read This)

- Start **small and boring**
- Files > APIs
- Visibility > automation
- Human approval first

This is how real autonomous systems are built.

---

If you want, next I can:
- Turn this into a **GitHub-ready repo**
- Add **Claude prompts** for each agent
- Convert it into **Bronze Tier submission**


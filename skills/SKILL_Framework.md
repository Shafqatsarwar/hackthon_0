# SKILL_Framework
Version: 1.0  
Applies to: ALL Agent Skills

---

## PURPOSE
This document defines the **official Skills Framework** for the Personal AI Employee (Digital FTE).

A *Skill* is a **modular, auditable, reusable unit of capability** that:
- Performs a specific function
- Operates within Constitution-defined boundaries
- Produces observable state in the Obsidian vault

No intelligence exists outside Skills.

---

## SKILL DEFINITION (CANONICAL)

Every skill MUST be implemented as a markdown file following this structure:

```yaml
skill:
  id: skill_unique_identifier
  name: Human-readable skill name
  version: semantic_version
  category: one_of_defined_categories
  owner_agent: primary | sub-agent-name
  description: what_the_skill_does

  inputs:
    - name: input_name
      source: vault | watcher | mcp | human
      required: true | false
      description: meaning_of_input

  outputs:
    - name: output_name
      destination: vault_path
      description: meaning_of_output

  dependencies:
    skills:
      - other_skill_ids
    systems:
      - mcp_servers
      - external_apis

  constraints:
    - constitution_rules
    - approval_requirements
    - rate_limits

  success_criteria:
    - observable_condition_in_vault

  failure_modes:
    - expected_failures_and_handling

  logs:
    required: true
    location: /Logs/

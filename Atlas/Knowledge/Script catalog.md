---
created: 2026-12-16 18:05
modified: 2026-12-16 18:05
type: knowledge
tags:
  - knowledge
  - scripts
---

# Script catalog

Every reusable script of this notebook is listed here: what it does, where it lives, how to run it. The entry goes in the same commit as the script. Before writing a new script, search this note and the notebook: if it already exists, use it or improve it instead of duplicating it.

| Script | Where | What it does | How to use |
|---|---|---|---|
| `rotate_tasks.py` | `Effort/Workflows/Scheduled maintenance/rotate_tasks.py` | Keeps the ten newest rows of the **Recently completed** block of `TASK.md` and moves the rest to the `TASK-Archive.md` table, newest first. Pulls fast-forward, commits only those two paths and pushes. | `python3 rotate_tasks.py [--repo PATH] [--keep 10] [--dry-run] [--no-git]` |
| `audit_notes.py` | `Effort/Workflows/Scheduled maintenance/audit_notes.py` | Daily read-only check: frontmatter (`type`, `created`, `modified`), project status and idle active projects, task rows (columns, status, owner, links, due date), size of the completed block and of the archive. One stable line per finding plus a summary line. | `python3 audit_notes.py [--repo PATH] [--days 7]` |

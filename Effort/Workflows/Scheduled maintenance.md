---
created: 2026-12-16 18:05
modified: 2026-12-16 18:05
type: workflow
tags:
  - workflow
  - maintenance
---

# Scheduled maintenance

- When to use it: the first time the notebook runs on a machine (offered at session start, `AGENTS.md` section 3), when the user asks what runs by itself, or when a job stops reporting.
- Inputs: the notebook folder; an agent that can run scheduled jobs (its own scheduler, cron, a systemd timer, Windows Task Scheduler).
- Output and where it goes: the accepted jobs are written in `PROFILE.md`; every run leaves a one-line report to the user or the job log. The scripts edit `TASK.md` and `TASK-Archive.md` and commit only those two paths.

## The five jobs

| Job | When | Runs | What it does |
|---|---|---|---|
| Task rotation | daily 06:00 | `rotate_tasks.py` | Keeps the ten newest rows of **Recently completed**; moves the rest to `TASK-Archive.md`, newest first. |
| Notes audit | daily 09:00 | `audit_notes.py` | Mechanical findings, one stable line each: frontmatter type and dates, project status, active projects idle for 7 days, task rows (columns, status, owner, links, due date), completed block over 10, archive over 300 rows. |
| Notebook audit | day 1, 09:30 | the agent | The audit of `AGENTS.md` section 9, with its record note in `Calendar/Log/`. |
| Task mirror | daily 08:00 | the agent | Only when `PROFILE.md` declares a mirror: rows without a task, tasks without a row, titles that changed. |
| Weekly backup | Sunday 04:00 | the agent or a script | Only when the agent runs on a machine: a copy of the notebook outside the remote. |

## Steps

1. Offer them one by one: what it does, when it runs, what it costs. No OK, no job.
2. Record the accepted ones in `PROFILE.md` under Scheduled jobs (job, when). If the agent cannot schedule, say so there too.
3. Install them with whatever the agent has: one job per line, with the schedule above. A plain crontab for a notebook on a server looks like this:

   ```
   0 6 * * * python3 "<notebook>/Effort/Workflows/Scheduled maintenance/rotate_tasks.py"
   0 9 * * * python3 "<notebook>/Effort/Workflows/Scheduled maintenance/audit_notes.py"
   ```

   The monthly audit and the task mirror are agent jobs, not scripts: they run as a short session with the rules of `AGENTS.md`.
4. Run each script once by hand (`rotate_tasks.py --dry-run`, then `audit_notes.py`) and read its line.

## How to verify

- Every job left its report, also when it found nothing; a job that could not run says so.
- `rotate_tasks.py --dry-run` says how many rows would move; after a real move, `git log --oneline -1` shows the commit and `git status` is clean.
- On an empty notebook the rotation says "nothing to move today" and the audit says "no findings | N notes checked".

## Tools or scripts

- `Effort/Workflows/Scheduled maintenance/rotate_tasks.py [--repo PATH] [--keep 10] [--dry-run] [--no-git]`
- `Effort/Workflows/Scheduled maintenance/audit_notes.py [--repo PATH] [--days 7]`

## Pitfalls and the user's corrections (dated)

- **A run that reports nothing is a failed job:** every job prints its line on every run, even when there is nothing to do.
- **Do not stash or discard the user's uncommitted notes.** The rotation script stops and reports when `TASK.md` or `TASK-Archive.md` have uncommitted changes; the session resolves them the way section 7 says.
- **The monthly audit is not a script.** Its findings need judgement and the user's OK; `audit_notes.py` only flags, never edits.
- **Do not schedule without the user's OK**, and do not re-offer a job that is already listed in `PROFILE.md`.

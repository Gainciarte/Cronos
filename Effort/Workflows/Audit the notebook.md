---
created: 2026-12-09
modified: 2026-12-16 18:05
type: workflow
tags:
  - workflow
  - maintenance
---

# Audit the notebook

- When to use it: once a month, when the notebook passes about 150 notes, or when the user says the notebook feels out of date or contradictory. Also after a long migration or a change of agent.
- Inputs: the notebook folder. No account, no internet, no tools beyond reading files and searching text.
- Output and where it goes: a short report to the user, in their language, with counts and note names, and a dated note `Calendar/Log/<YYYY-MM-DD> audit.md` (`type: audit`) that keeps the record. Fixes only after their OK, in small commits.

## Steps

1. **Count first.** How many notes, how many files, how many words in the always-read files (`PROFILE.md` and `TASK.md`). A notebook that grew 40 % in a month explains most of the complaints.
2. **Frontmatter.** List notes missing `created`, `modified`, `type` or `tags`. Do not fix them in bulk: say which ones and ask.
3. **Links.** Resolve every `[[link]]` against the files. Report the broken ones with the note that contains them, and the target it expected.
4. **Duplicated facts.** Search the same figure, address, price or date in two notes. Keep one, link from the other, and name the one you kept.
5. **Stale notes.** Compare each project note with its log: state against last entry, "next step" that already happened, a routine that no longer exists.
6. **`TASK.md` and its archive.** Rows without owner or due date, rows pointing at deleted notes, rows untouched for over a month that nobody is waiting on, rows with a status outside the three. Then the other side: closed rows still in the table, more than ten in the completed block, and `TASK-Archive.md` past 300 rows with its years still together. Close or rewrite with the user's OK.
7. **Bases.** List the `.base` files and their views. Every filter must use a value that exists in the closed lists of `type` and `status`; every value that matters must have a view; and every note of a type with a Base must appear in at least one view. A renamed state that no view filters on hides notes in silence, which is the failure nobody reports.
8. **Size.** Notes over about 30 KB, and `PROFILE.md` or `TASK.md` over their limits: move detail to a linked note and leave the pointer.

## How to verify

- Every finding has a count and at least one note name; "several notes have problems" is not a finding.
- After the fixes, run steps 2 and 3 again: what was broken should be gone, and nothing new appeared.
- `git status` clean, the commit in the remote, the report delivered, and the audit note written in `Calendar/Log/`.

## Tools or scripts

- Any text search works: `grep -r "\[\[" .`, an editor's global search, or the agent's own file tools.
- If the notebook has a git repository, `git log --oneline -20` shows what changed since the last audit, which is where to look first.
- The daily mechanical check (`audit_notes.py`, `AGENTS.md` section 10) can be run by hand at any time: `python3 "Effort/Workflows/Scheduled maintenance/audit_notes.py"`. It flags, it does not fix.

## Pitfalls and the user's corrections (dated)

- **Do not rewrite the notebook to "fix" style.** The audit looks for things that are wrong, not for things you would have written differently.
- **Do not fix what the user has not approved**, even when the fix is obvious: an audit that edits on its own stops being trusted.
- **Never delete a note with content in it.** Archive it or merge it, and say where it went.

#!/usr/bin/env python3
"""Daily mechanical audit of a Cronos notebook (read only).

Usage: python3 audit_notes.py [--repo PATH] [--days 7]

Prints one stable line per finding and a summary line last, also when there is
nothing to report: a run that says nothing cannot be told apart from one that
did not run. Exit code is 0 either way.

  MISSING TYPE | <path>
  UNKNOWN TYPE | <path> | <type>
  MISSING CREATED | <path>
  MISSING MODIFIED | <path>
  TASK ROW MALFORMED | <row> | <N> columns
  TASK BAD STATUS | <row> | <status>
  TASK COMPLETED BUT OPEN | <row>
  TASK BAD OWNER | <row> | <owner>
  TASK LINKS MISSING NOTE | <row> | [[<name>]]
  TASK OVERDUE | <row> | due <date>
  TOO MANY COMPLETED | <N> rows in Recently completed (keep 10)
  ARCHIVE TOO BIG | <N> rows (limit 300)
  PROJECT BAD STATUS | <path> | <status>
  NO MOVEMENT | <path> | modified <date>
"""
import argparse
import datetime as dt
import re
from pathlib import Path

TYPES = {"profile", "tasks", "answers", "person", "knowledge", "document", "project", "workflow", "log", "audit"}
STATUSES = {"active", "paused", "pending", "done", "archived"}
TASK_STATUSES = {"todo", "in-progress", "completed"}
OWNERS = {"user", "agent"}
ROOT_OPS = {"AGENTS.md", "CLAUDE.md", "PROFILE.md", "TASK.md", "TASK-Archive.md", "BOOTSTRAP.md", "README.md"}
SKIP_PARTS = {".git", ".obsidian", ".trash"}


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return {}
    d = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def cells(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    hoy = dt.date.today()
    out = []
    notes = []
    stems = set()

    for f in sorted(repo.rglob("*.md")):
        rel = f.relative_to(repo)
        if any(p in SKIP_PARTS for p in rel.parts):
            continue
        stems.add(f.stem)
        if rel.parts[0] == "Templates":
            continue
        if len(rel.parts) == 1 and (rel.name in ROOT_OPS or rel.name.startswith("TASK-Archive")):
            continue
        notes.append(f)

    for f in notes:
        rel = f.relative_to(repo).as_posix()
        d = frontmatter(f.read_text(encoding="utf-8", errors="replace"))
        t = d.get("type", "")
        if not t:
            out.append(f"MISSING TYPE | {rel}")
        elif t not in TYPES:
            out.append(f"UNKNOWN TYPE | {rel} | {t}")
        if not d.get("created"):
            out.append(f"MISSING CREATED | {rel}")
        mod = d.get("modified", "")
        if not mod:
            out.append(f"MISSING MODIFIED | {rel}")
        elif t == "project":
            st = d.get("status", "")
            if st not in STATUSES:
                out.append(f"PROJECT BAD STATUS | {rel} | {st or '(empty)'}")
            else:
                m = re.match(r"(\d{4}-\d{2}-\d{2})", mod)
                try:
                    fecha = dt.date.fromisoformat(m.group(1)) if m else None
                except ValueError:
                    fecha = None
                if st == "active" and fecha and (hoy - fecha).days >= a.days:
                    out.append(f"NO MOVEMENT | {rel} | modified {fecha}")

    task = repo / "TASK.md"
    if task.exists():
        L = task.read_text(encoding="utf-8").split("\n")
        try:
            fin = next(k for k, l in enumerate(L) if l.strip() == "## Recently completed")
        except StopIteration:
            fin = len(L)
        for l in L[:fin]:
            if not l.startswith("|") or l.strip().startswith("|---") or l.strip().startswith("| ---"):
                continue
            cols = cells(l)
            if cols and cols[0].strip().lower() == "created":
                continue  # header
            corto = re.sub(r"\[\[([^\]|#]+)([^\]]*)\]\]", r"\1", l.strip())[:80]
            if len(cols) != 5:
                out.append(f"TASK ROW MALFORMED | {corto} | {len(cols)} columns")
                continue
            creada, tarea, owner, due, st = cols
            if st not in TASK_STATUSES:
                out.append(f"TASK BAD STATUS | {corto} | {st or '(empty)'}")
            if st == "completed":
                out.append(f"TASK COMPLETED BUT OPEN | {corto}")
            if owner not in OWNERS:
                out.append(f"TASK BAD OWNER | {corto} | {owner or '(empty)'}")
            for n in re.findall(r"\[\[([^\]|#]+)", tarea):
                if n.strip() not in stems:
                    out.append(f"TASK LINKS MISSING NOTE | {corto} | [[{n.strip()}]]")
            md = re.match(r"(\d{4}-\d{2}-\d{2})", due.strip())
            if md:
                try:
                    if dt.date.fromisoformat(md.group(1)) < hoy:
                        out.append(f"TASK OVERDUE | {corto} | due {md.group(1)}")
                except ValueError:
                    pass
        recientes = sum(1 for l in L[fin:] if l.startswith("- **Closed"))
        if recientes > 10:
            out.append(f"TOO MANY COMPLETED | {recientes} rows in Recently completed (keep 10)")

    arch = repo / "TASK-Archive.md"
    if arch.exists():
        A = arch.read_text(encoding="utf-8").split("\n")
        try:
            h = next(k for k, l in enumerate(A) if l.strip().startswith("| Created | Closed | Task | Owner | Outcome |"))
            k = h + 2
            while k < len(A) and A[k].startswith("|"):
                k += 1
            n = k - (h + 2)
            if n > 300:
                out.append(f"ARCHIVE TOO BIG | {n} rows (limit 300)")
        except StopIteration:
            pass

    print("\n".join(out))
    if out:
        print(f"Notes audit: {len(out)} finding(s) | {len(notes)} notes checked")
    else:
        print(f"Notes audit: no findings | {len(notes)} notes checked")


if __name__ == "__main__":
    main()

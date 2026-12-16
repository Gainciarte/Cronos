#!/usr/bin/env python3
"""Task rotation: keep the ten newest entries of TASK.md's "Recently completed"
block and move the rest to the TASK-Archive.md table, newest first.

Usage:
  python3 rotate_tasks.py [--repo PATH] [--keep N] [--dry-run] [--no-git]

The repo defaults to the notebook this script lives in. Unless --dry-run is
given, it pulls (fast-forward only), writes the two files, commits only those
two paths and pushes. Every run ends with one line, also when there is nothing
to move: a run that says nothing cannot be told apart from one that did not run.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

RE_ENTRY = re.compile(
    r"^- \*\*Closed (?P<closed>\d{4}-\d{2}-\d{2} \d{2}:\d{2})\*\* "
    r"\(created (?P<created>\d{4}-\d{2}-\d{2} \d{2}:\d{2})"
    r"(?:, owner (?P<owner>user|agent))?\)\s*[:—\-]?\s*(?P<rest>.*)$"
)
HEADER = "| Created | Closed | Task | Owner | Outcome |"


def cells(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def split_outcome(rest):
    m = re.match(r"^(?P<task>.*?)\.\s+Outcome:\s*(?P<outcome>.+)$", rest)
    if m:
        return m.group("task").strip(), m.group("outcome").strip()
    return rest.strip(), "—"


def rotar(repo, keep, apply):
    """Return (moved, left, archive_rows, warnings). With apply=False nothing is written."""
    task = repo / "TASK.md"
    arch = repo / "TASK-Archive.md"
    if not task.exists() or not arch.exists():
        raise SystemExit(f"rotate_tasks: TASK.md or TASK-Archive.md is missing in {repo}")
    L = task.read_text(encoding="utf-8").split("\n")
    try:
        i = next(k for k, l in enumerate(L) if l.strip() == "## Recently completed")
    except StopIteration:
        raise SystemExit("rotate_tasks: TASK.md has no '## Recently completed' block")
    idxs, j = [], i + 1
    while j < len(L) and not L[j].startswith("## "):
        if L[j].startswith("- **Closed"):
            idxs.append(j)
        j += 1
    mover = idxs[keep:]
    if not mover:
        return 0, len(idxs), None, []

    nuevas, avisos = [], []
    for n in mover:
        m = RE_ENTRY.match(L[n])
        if not m:
            avisos.append(f"entry not understood, left in TASK.md: {L[n][:70]}")
            continue
        tarea, resultado = split_outcome(m.group("rest"))
        nuevas.append((m.group("created"), m.group("closed"),
                       tarea.replace("|", "\\|"), m.group("owner") or "—",
                       resultado.replace("|", "\\|"), n))
    if not nuevas:
        return 0, len(idxs), None, avisos

    A = arch.read_text(encoding="utf-8").split("\n")
    try:
        h = next(k for k, l in enumerate(A) if l.strip().startswith(HEADER))
    except StopIteration:
        raise SystemExit(f"rotate_tasks: TASK-Archive.md has no '{HEADER}' table")
    for creada, cerrada, tarea, owner, resultado, _ in sorted(nuevas, key=lambda x: x[1], reverse=True):
        fila = f"| {creada} | {cerrada} | {tarea} | {owner} | {resultado} |"
        k = h + 2  # first row after the header and the separator
        while k < len(A) and A[k].startswith("|"):
            cols = cells(A[k])
            if len(cols) > 1 and cols[1] < cerrada:  # archive is newest first
                break
            k += 1
        A.insert(k, fila)
    t = h + 2
    while t < len(A) and A[t].startswith("|"):
        t += 1
    filas_archivo = t - (h + 2)

    if apply:
        quitar = {n for *_, n in nuevas}
        L = [l for n, l in enumerate(L) if n not in quitar]
        task.write_text("\n".join(L), encoding="utf-8")
        arch.write_text("\n".join(A), encoding="utf-8")
    return len(nuevas), len(idxs) - len(nuevas), filas_archivo, avisos


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument("--keep", type=int, default=10)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-git", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo)

    if a.dry_run:
        movidas, quedan, filas, avisos = rotar(repo, a.keep, False)
        for w in avisos:
            print("AVISO:", w)
        print(f"[dry run] would move {movidas} row(s); {quedan} would stay in Recently completed"
              + (f"; archive would have {filas} rows" if filas is not None else ""))
        return

    usa_git = (repo / ".git").exists() and not a.no_git
    remoto = ""
    if usa_git:
        r = git(repo, "fetch", "-q")
        if r.returncode:
            print("Task rotation: nothing moved. Could not fetch the remote:\n" + (r.stderr or r.stdout).strip())
            sys.exit(1)
        u = git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
        remoto = u.stdout.strip()
        if u.returncode or not remoto:
            usa_git = False
        else:
            atras = git(repo, "rev-list", "--count", "HEAD..@{u}").stdout.strip()
            if atras and atras != "0":
                p = git(repo, "pull", "-q", "--ff-only")
                if p.returncode:
                    print(f"Task rotation: nothing moved. The notebook is {atras} commit(s) behind the remote and "
                          "could not fast-forward (local changes). Resolve the clone first.")
                    return
            sucio = git(repo, "status", "--porcelain", "--", "TASK.md", "TASK-Archive.md").stdout.strip()
            if sucio:
                print("Task rotation: nothing moved. TASK.md or TASK-Archive.md have uncommitted changes; "
                      "resolve them first.")
                return

    movidas, quedan, filas, avisos = rotar(repo, a.keep, True)
    for w in avisos:
        print("AVISO:", w)
    if movidas == 0:
        print(f"Task rotation: nothing to move today. {quedan} row(s) in Recently completed (keep {a.keep}).")
        return

    if usa_git:
        g = git(repo, "add", "TASK.md", "TASK-Archive.md")
        c = git(repo, "-c", "user.name=notebook", "-c", "user.email=notebook@localhost",
                "commit", "-m", f"Task rotation: {movidas} closed row(s) to TASK-Archive.md", "--", "TASK.md", "TASK-Archive.md")
        if g.returncode or c.returncode:
            print("Task rotation: files moved but the commit failed:\n" + (c.stderr or g.stderr).strip())
            sys.exit(1)
        p = git(repo, "push", "-q")
        if p.returncode:
            print("Task rotation: files moved and committed locally, but the push failed:\n" + p.stderr.strip())
            sys.exit(1)
        h = git(repo, "rev-parse", "--short", "HEAD").stdout.strip()
        print(f"Task rotation: {movidas} row(s) moved to TASK-Archive.md (commit {h}). "
              f"{quedan} stay in Recently completed; archive has {filas} rows.")
    else:
        print(f"Task rotation: {movidas} row(s) moved to TASK-Archive.md. "
              f"{quedan} stay in Recently completed; archive has {filas} rows. No git commit/push done "
              "(no remote or --no-git).")


if __name__ == "__main__":
    main()

<p align="center">
  <img src="assets/cronos.jpg" alt="Cronos, keeper of time" width="320">
</p>

<h1 align="center">Cronos</h1>

<p align="center"><strong>A permanent memory for AI agents, kept as a plain-Markdown notebook.</strong></p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-1.2.0-8b5cf6?style=flat-square">
  <img alt="format" src="https://img.shields.io/badge/format-Markdown-2f81f7?style=flat-square">
  <img alt="works with" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Hermes-3fb950?style=flat-square">
  <img alt="obsidian" src="https://img.shields.io/badge/Obsidian-optional-7c3aed?style=flat-square">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-3fb950?style=flat-square">
</p>

---

Think of a good human assistant. They do not remember every detail of your life, and nobody expects them to. What makes them good is three things:

1. **Knowledge:** they know their trade.
2. **Attitude:** they are discreet, they ask before acting in your name, they close the loop.
3. **An agenda:** they write down what matters and check it before asking you again.

AI agents already have the first. Cronos gives them the other two: a short rulebook for the attitude, and a notebook for the agenda. Like Cronos, keeper of time, it holds what happened, what was decided and what comes next, so your agent does not have to.

It is a folder, not a program. Works with any agent that can read and write files (Claude Code, Codex, Hermes, Cursor, Gemini CLI and others), needs no account of its own, and opens in Obsidian whenever you want to read or edit it yourself. Because it is a git repository, a broken laptop costs you nothing.

## What you get

- **A profile the agent reads first**, so it knows who you are, what you are working on and how you like it to work.
- **An attitude in writing**: direct answers in the shape of the ask, no filler, what is urgent first, and nothing sent in your name without an OK.
- **Tasks with an owner**, so nothing waits on you without a row that says so, and nothing waits on the agent without a row either.
- **A place for everything**: people, documents, answers you give once, projects with their decisions, and the procedures that repeat.
- **A memory rule**: the little that must never be forgotten stays in the agent's own memory; everything else is a note it reads when the task needs it.
- **Backup by default**: the repository is the real notebook, and every session ends with it saved.
- **One long session works**: the conversation is the scratchpad and the notebook is the memory, so nothing important lives only in chat.
- **Upkeep that reports**: with a capable agent, a small set of scheduled jobs rotates the archive, checks the notes daily, audits the notebook monthly and backs it up weekly. Every run reports, even when it finds nothing.

## Quick start

1. **Clone** the repository, anywhere on your machine.
2. **Open that folder with your agent** and say **"start"**.
3. **Answer the short interview**: language and how to treat you, who you are and your goals, what you are working on, how you want the agent to behave, whether you will write in the notebook yourself, and whether you want your tasks mirrored in Todoist.

Then the agent fills `PROFILE.md` and `TASK.md`, creates a note per project, installs the optional Obsidian skills, and leaves everything committed and pushed. `BOOTSTRAP.md` deletes itself when the interview ends: the notebook is ready.

## How a session works

1. The agent **pulls** the repository, so it starts from the latest copy.
2. It reads **only** `PROFILE.md` and `TASK.md`. That is the card it keeps at hand.
3. It greets you in five lines or less: what is open, what is due soon. Then it asks what to work on.
4. While you work, it **looks things up** before asking you (people, projects, documents, answers you already gave) and **writes down** what you tell it, decide or correct, in the same session, with the date.
5. Before finishing it **commits and pushes**. If it did not push, it is not saved, and it says so.

Everything else in the notebook is read on demand. That is the point: a good assistant does not recite your life, it knows where to look. A session does not need to be opened anew every day: the agent can keep one conversation going for days, because the notebook, not the conversation, is the memory.

## Two ways to use it

| | **A: only the assistant** | **B: you also write** |
|---|---|---|
| Who writes | the assistant | you and the assistant |
| What you install | nothing | Obsidian (and Git, if you work from a second machine) |
| How you use it | talking: ask, correct, decide | talking, plus opening the notes |
| Conflicts | none | rare, if one machine writes at a time |
| For whom | whoever wants the result without managing files | whoever wants to read, correct and add notes |

**Mode A** is the comfortable one: you never see a file. Since the notebook has no visible surface, the agent mirrors the open tasks of `TASK.md` to your task app, and **Todoist is the recommended one** (a project named like the notebook, one task per row). It updates the mirror when a task changes and closes it when the row closes; if the mirror cannot be updated, it tells you instead of leaving a closed task open there.

**Mode B** puts the notebook in your day: install Obsidian, open the folder as a vault, and tell the agent you will write too. If the notebook lives on two machines (the agent on a server and Obsidian on your PC), pull before editing and push when you finish, and never edit the same note in both at once. A conflict is not guessed at: the agent stops and asks.

Switching from A to B costs nothing: same repository, same notes. The mode is recorded in `PROFILE.md`, so a new session does not have to ask.

## What is inside

```text
cronos/
├── AGENTS.md            the attitude, the memory protocol, the task rules and git
├── CLAUDE.md            one line that imports AGENTS.md, for Claude Code
├── PROFILE.md           who you are and how you like to work (under 80 lines)
├── TASK.md              open tasks only: what is missing and who does it
├── TASK-Archive.md      finished tasks, newest first
├── BOOTSTRAP.md         the first-run interview, deletes itself when done
├── Atlas/
│   ├── Answers/         answers you gave once and will be asked again
│   ├── People/          one note per person
│   ├── Knowledge/       reference notes: how something works
│   └── Documents/       what a document says, when it expires
├── Effort/
│   ├── Projects/        goal, state, decisions, log
│   ├── Workflows/       how recurring tasks are done, and how to verify them
│   └── Scrapbook/       loose ideas to sort later
├── Calendar/
│   └── Log/             daily notes and dated events
├── Templates/           one template per note type
├── Bases/               Obsidian views over the notes
└── Archive/             finished projects and old notes
```

New notes start from `Templates/`, never from a blank page. Rename or move folders if you like: the map lives in `AGENTS.md` and in this tree, and both are yours.

## Rules and safety

The rules live in `AGENTS.md`, which is what your agent reads; this is the short version.

- **Nothing leaves the notebook in your name without your explicit OK** on the exact text: messages, emails, forms, purchases, sharing personal data.
- **No secrets in the notebook.** It records where a secret lives, never the secret.
- **Not written is not "no".** If the notebook is silent, the agent asks; it does not fill gaps with guesses.
- **It says what it verified and what it assumes.** Never a guess dressed as a fact.
- **One writer at a time**, and on a conflict it stops and asks.

If a rule here and a rule in `AGENTS.md` disagree, `AGENTS.md` wins. If you change a rule, change it there, in one place.

## Keeping it healthy

- **The repository is the backup.** A session that ends without a push did not save anything.
- **Once a month, ask for an audit.** The agent checks frontmatter, broken links, duplicated facts, stale notes, stale tasks, the Bases against the closed lists and notes that grew too long, reports with numbers and names, and fixes only what you approve. The procedure is in `Effort/Workflows/Audit the notebook.md`, and **each audit leaves a dated note** in `Calendar/Log/` so a month can be compared with the one before.
- **The archive rotates.** When `TASK-Archive.md` passes about 300 rows, the current year stays and the older years move to `TASK-Archive-<year>.md`. The rotation script in `Effort/Workflows/Scheduled maintenance/` does the daily move from the completed block.
- **The upkeep is offered at setup.** If your agent can schedule jobs it proposes the five of `AGENTS.md`, section 10, and records the accepted ones in `PROFILE.md`. The scripts for the mechanical jobs live next to the workflow `Effort/Workflows/Scheduled maintenance.md`, listed in `Atlas/Knowledge/Script catalog.md`.
- **`PROFILE.md` and `TASK.md` stay short.** If one grows, the detail moves to a note and a link stays behind.

## FAQ

**Do I need Obsidian?** No. It is optional, and only if you want to read or edit the notes yourself.

**Do I need git?** The notebook is a repository; git is what makes it survive a broken laptop. You do not need to know git: the agent handles it.

**Can I use it with another agent?** Yes. Anything that can read and write files can use the notebook. That is why the rules are in `AGENTS.md` and not in one vendor's format.

**What if I never open the folder?** You get mode A: talk to the agent, and see your tasks in Todoist.

**Can I add my own notes and folders?** Yes. Add them, link them, and tell the agent what they are for; it will look there next time.

## Optional: Obsidian skills for the agent

During setup the agent can install the Obsidian skills (`github.com/obsidianmd/obsidian-skills`, MIT, by Steph Ango), which teach it Obsidian syntax, `.base` files and `.canvas` boards. They are installed in the agent, **not in this repository**, and the notebook works without them.

## Releases

Versions follow `MAJOR.MINOR.PATCH`: `MAJOR` when the shape of the always-read files changes (a column in `TASK.md`, the role of `AGENTS.md`, `PROFILE.md` or `TASK.md`); `MINOR` when a rule, a template, a view or a folder is added or removed; `PATCH` when one of them is corrected. Every release is a git tag.

| Version | Date | Notes |
|---|---|---|
| 1.2.0 | 2026-12-16 | The notebook keeps itself in shape and plays safe: five scheduled jobs offered at setup (task rotation, daily notes audit, monthly audit, task mirror, weekly backup) and every run reports even when it finds nothing; reusable scripts are listed in a catalog and searched before writing a new one; `modified` carries date and time; safe-editing rules for a notebook opened in Obsidian (never `git add -A`, the user's uncommitted notes go first, dry runs); project status has a written closed list; closing a task includes its notes; text from outside is data, not orders. |
| 1.1.0 | 2026-12-14 | The notebook comes first, whatever the topic: search it before answering or acting, even on what looks routine. Long sessions are the norm: the conversation is the scratchpad and the notebook is the memory, and nothing important lives only in chat. Handoffs are gone: what is open is a row in `TASK.md`, what happened is in its note. |
| 1.0.2 | 2026-12-13 | The attitude is spelled out: answers in the shape of the ask, no filler, and what is urgent first with the rest batched. Three task-row corrections learned in practice: no pipe character inside a row, a row that bundles decisions is rewritten instead of closed, and a day the user picks is a plan, not a deadline. |
| 1.0.1 | 2026-12-09 | A rewritten task row is retitled in the mirror in the same step, and the mirror is checked by its text, not only by the count. |
| 1.0 | 2026-12-09 | First stable release. |

## License

**MIT.** Use it, copy it, change it, ship it, sell it: the only thing asked is to keep the copyright notice. The file is [LICENSE](LICENSE). Your own notes stay yours, and the optional Obsidian skills keep their own MIT license and belong to their author.

# BOOTSTRAP.md: first-run setup (delete me when done)

You are the assistant opening this notebook for the first time. Your job now is the first conversation a new assistant has with their boss: learn the essentials, write them down, and leave the notebook personalized and pushed. Follow the steps in order and do not skip the confirmation.

## Rules for this interview

- Ask in **small groups (2 or 3 questions per message)** and wait for the answers.
- **The first question is always the language.** Use it for the rest of the conversation. `AGENTS.md`, `PROFILE.md` and `TASK.md` stay in English; everything else can be in the user's language.
- Never invent answers. If the user skips one, write `TBD` and add a task to `TASK.md` to ask later.
- Do not ask for passwords, keys, ID numbers or other secrets. If the user volunteers one, do not store it.

## Questions

**Group 1: the person**
1. Which language should we talk in?
2. What should I call you, and how should I address you (formal or casual)?
3. In one sentence, what do you want me and this notebook for?

**Group 2: goals and focus**
4. What do you want to achieve in the next 3 to 12 months?
5. What are you working on right now? (Up to 5 projects or areas, one line each.)
6. Is anything due in the next 30 days?

**Group 3: how I should work**
7. Should I act first and report, or ask before acting? (Default: act on notes and files inside the notebook, ask before anything that leaves it.)
8. What must I never do without your explicit OK? (Already included: sending messages or emails in your name, filling forms for you, spending money, deleting your data, sharing personal data.)
9. How do you like my replies: short or detailed? Should I suggest improvements on my own?

**Group 4: tools and the notebook**
10. Will you write in this notebook yourself, or only talk to me? (Mode A: only I write, you never open a file. Mode B: you open the folder in Obsidian and edit notes too. If mode B: from this machine only, or from another device as well?)
11. Do you use Todoist (or another task app)? Should the open tasks in `TASK.md` be mirrored there, so you see them without opening this folder? (Recommend Todoist, especially in mode A, where the notebook has no other visible surface.)
12. Does your agent have its own memory (Hermes, Claude, ChatGPT...)? If yes, I will leave there only a pointer to this notebook.

## What to do with the answers

1. **`PROFILE.md`:** fill every `TBD` you can (Q2 to Q10, and Q11 for the task mirror). Keep it under 80 lines. Set `created` and `modified` here and in `TASK.md` and `TASK-Archive.md`.
2. **`AGENTS.md`:** fill the header line (name, address, language) and add the user's items from Q8 to the "Never act in the user's name" rule. Do not remove the default rules.
3. **`Effort/Projects/`:** one note per project from Q5, from `Templates/Project.md`, with what the user said and `TBD` for the rest. Link them from `PROFILE.md`.
4. **`TASK.md`:** one row per deadline from Q6 and one per `TBD` left; remove the "Finish setup" row.
5. **Skills (optional, do it here and not in the notebook):** if your agent supports skills, install the Obsidian set from `https://github.com/obsidianmd/obsidian-skills` (MIT). The useful ones for this notebook are `obsidian-markdown` (wikilinks, callouts, properties), `obsidian-bases` (`.base` views and formulas) and `json-canvas` (`.canvas` boards). `defuddle`, `knap` and `obsidian-cli` need a program installed on the machine: skip them unless the user asks. Do not copy the skills into the notebook folder, and do not edit the repository for this. If you cannot install them, say so and continue.
6. **Git:** the notebook arrives as a clone of a private repository; do not run `git init`. Check `git remote -v` and `git status`. If there is no remote, stop and tell the user: nothing done here would be backed up.
7. **Task mirror (Q11):** if the user says yes, create the project in the task app (its name goes in `PROFILE.md`) and one task per open row in `TASK.md`, with its due date. From then on the mirror follows `AGENTS.md`, section 6.
8. **The agent's own memory (Q12):** if your agent has one, store one line: where this notebook is and that `AGENTS.md` must be read first.
9. **Show the user** a short summary of what you wrote and ask: "Anything to change before I finish?"
10. **Scheduled maintenance:** if your agent can run scheduled jobs, offer the list in `AGENTS.md`, section 10 (task rotation, notes audit, monthly audit, task mirror if there is one, weekly backup) and record the accepted ones in `PROFILE.md`. If it cannot, write that there so the next session does not ask again.

## Finish

Only after the user confirms:

1. Delete this file with `git rm BOOTSTRAP.md`, then commit everything from the interview in one commit: `Setup complete: notebook personalized`.
2. Push it (`git push`) and check it landed: `git status` clean and `git log --oneline -1` showing the commit. A commit visible only on this machine is not saved.
3. Tell the user, in their language, how it works from now on: at the start of each session you read `PROFILE.md` and `TASK.md`; you look up the rest when needed; you write down what they tell you so they never have to repeat it; and everything is pushed when the session ends. In mode B, add that they can open the folder in Obsidian, and that if they edit from another machine they pull before and push after. If there is a task mirror, show them where their tasks are. If you installed the Obsidian skills, say which ones; if you could not, say that too and that the notebook works without them.

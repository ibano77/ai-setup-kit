# Memory, skills, files: what I learned moving Claude between two Macs, with a cloud agent and twenty scheduled tasks

I spent a week moving a working Claude setup from a laptop to an always-on Mac mini. Not a demo: real projects, two people's accounts, a cloud agent that runs weekly routines, and about twenty scheduled tasks that had grown one at a time. Most of what I thought I knew about where things "live" in Claude turned out to be slightly wrong, and the fixes are small enough to share. This is post #1 of a short series; the kit (skills, checklists, a cost estimator) follows once it has run clean for a week.

## 1. There are three stores, and each one is bad at the other two's job

Claude gives you three places to put things, and the setup gets quiet the moment you stop mixing them.

| Store | What belongs there | Who can read it |
|---|---|---|
| **Memory** (account + per-project files) | standing facts and preferences: who people are (by role code), house rules, decisions already taken | every chat and scheduled task on your account — nothing outside it |
| **Skills** (`SKILL.md`) | procedures: ordered steps, rules, routing tables, what needs an explicit GO | every chat that invokes them |
| **Files** (a local mail folder + a cloud "bridge" folder) | work items with state — `NEW → READ → DONE` — plus transcripts, reports, logs | everything: every chat, every task, the cloud agent, a partner's Claude |

The rule I ended up with: **preferences → memory, procedures → skills, work items → files.** When a skill repeats a preference, delete that line at the next version. When memory and a skill disagree, the skill is stale; fix the skill.

## 2. "Any chat can read memory now" does not retire your skills

When Claude made memory readable from every chat, my first thought was that half my hand-off skills were obsolete. They weren't, for five reasons that only became obvious in use:

- Memory is filed *after* the turn and compressed (in my setup, as of November 2026). A hand-off packet is verbatim, carries file paths and the open decision menu, and lands in seconds.
- Memory has no queue. Nothing in it is NEW or DONE. Work needs state, order and an audit trail — that is a folder, not a fact.
- Other people's Claude cannot read your memory, and in my tests the cloud agent's routines did not either. A shared drive is the only surface they all see.
- Inside a project, memory writes are scoped to that project. Moving something from one project to another still needs a file.
- Memory holds facts, not procedures. It will not run eleven checks in order.

What does get lighter: boilerplate. House rules and role codes no longer belong in every paste block and every project instruction. Trim them.

## 3. Three verbs, kept apart

Every channel — a chat, a project, a scheduled task — now answers the same three questions with the same three words:

| Verb | Question | Side effects |
|---|---|---|
| `inbox` | what has arrived for me here? | yes: act on routine items, move them to DONE, log |
| `sitrep` | where do things stand? | none |
| `check` | is everything working? | none |

`inbox` is the only one that changes anything, and it never executes a decision on its own: anything that deletes, sends, publishes, pays or widens access is collected into one clickable menu for the human. `sitrep` is about *work* (open decisions, things waiting more than a day, last runs). `check` is about *plumbing* (is the Mac reachable, are the folders mounted, is the disk fine, did last night's task fail).

Every scheduled task then has the same shape: **`check → inbox → own job → status line`**. A new task is a prompt that fills the middle. There is no fourth verb; a "digest" is `sitrep` with a date range.

### A verb has to work on every surface — I learned this an hour after naming them

My third verb was `status`. It worked in the cloud agent and in claude.ai; on the desktop app, `/status` is a built-in command of the app itself, so the app answered "not available" and the skill never saw it. The reverse trap exists too: in the cloud agent, a bare `inbox` without the slash is just English, and the agent dutifully triaged my *email* inbox. Two rules fell out of that afternoon: always type the slash, and pick verb names that no host application already owns. `status` became `sitrep`, and an hour later `skills` (the index verb) gained the alias `verbs`, because the cloud agent reserves that one. Check your words against every surface before you print them on a README.

## 4. A cloud agent as the hub

Claude's cloud agent is good at exactly one thing: routines that need nothing from your machine — mail, calendar, a shared drive, a push to your phone. It cannot touch a Mac, cannot post into your other chats, and in my setup could not change scheduled tasks it did not create. Once you accept that split, the clutter drops:

- reminders and reports → the cloud agent; anything that executes on the machine → one task per lane, bound to that computer;
- reports flow back as files in the bridge folder; the chat that owns them reads them on `inbox`;
- a cloud post *is* a push — I found no "post silently" option. A weekly all-OK goes to a log line, not to your phone;
- N one-shot reminders of the same kind become one weekly routine that reads a calendar doc and fires only on today's row. In my case ten publish-day reminders, three pushes and two weekly checks became one Monday routine.

Keep the old tasks until the first run proves the routine can read its source. Then disable them — never delete, in case the doc moves.

## 5. Chats are pinned to machines, and tasks pin them harder

This cost me the most time, so here it is plainly:

- A chat stays linked to the first computer it was linked from. Moving it is one click inside that chat. There is no bulk action.
- A chat with reminders bound to the old machine **cannot move**. Disabling them was not enough in my case; they had to be deleted (this is tracked as a GitHub issue on the Claude Code repo as of November 2026). Save the prompt and date of each one to a doc first, then re-create them from the relinked chat so the new ones bind to the new Mac.
- Tasks created from a cloud chat are cloud-only. Claude cannot switch "require this computer" on after creation; you can, in the task's settings in the desktop app.
- "Full control granted" does not mean a task can use the Mac. Binding does.

A migration therefore starts with an inventory of tasks, not with the chats.

## 6. One account for setup, a different one for operations

Running Claude in a Standard macOS user with a separate admin account is right for day-to-day safety and wrong for setup week: Files-and-Folders consent and Claude's folder grants are per account, so everything you do from `admin` lands in `admin`'s home. The fix is boring: temporarily promote the main Standard user, do the whole setup signed in as that user, demote when done, and revoke any grants that were made from the admin account in the same step. Promotion needs a logout or restart to take effect. Never link Claude from the admin account.

## 7. The always-on Mac does not cut your usage

I assumed a machine that could work overnight would spread the load. It invites more work instead. The levers that did help: local models for read-and-summarise jobs (roughly a third to a half of my tokens went there), consolidating overlapping scheduled tasks, stopping duplicate runs during the transition, and fresh chats per topic — long channels are expensive per turn. Decide any plan change on two weeks of post-migration logs, not on setup week.

## What the kit will contain

A questionnaire that turns your answers into a cost estimate and a folder layout; a setup runbook with the promote-setup-demote step in the right order; a rules file for what Claude may do without asking; and a skill pack — `sitrep`, `inbox`, `check`, an index, and three hand-off verbs — that starts clean and is filled by one `/kit-setup` conversation. Nothing in it needs an API key, and nothing private of yours goes into it.

Next post: the three verbs in detail, with the message header that makes a folder behave like a queue.

---
*Written with Claude; the architecture is mine, the mistakes were ours.*

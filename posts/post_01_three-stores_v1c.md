# Memory, skills, files: what I learned moving Claude between two Macs, with a cloud agent and twenty scheduled tasks

I spent a week moving a working Claude setup from a laptop to an always-on Mac mini. Not a demo: real projects, a cloud agent that runs weekly routines, and about twenty scheduled tasks that had grown one at a time. Most of what I thought I knew about where things "live" in Claude turned out to be slightly wrong, and the fixes are small enough to share. This is post #1 of a short series; the kit (skills, checklists, a cost table) is in this repository.

## 1. There are three stores, and each one is bad at the other two's job

Claude gives you three places to put things, and the setup gets quiet the moment you stop mixing them.

| Store | What belongs there | Who can read it |
|---|---|---|
| **Memory** (account + per-project files) | standing facts and preferences: who people are (by role code), house rules, decisions already taken | your chats and cloud tasks on the same account, not sessions that run only on your computer; nothing outside the account |
| **Skills** (`SKILL.md`) | procedures: ordered steps, rules, routing tables, what needs an explicit GO | every chat that invokes them |
| **Files** (a local mail folder + a cloud "bridge" folder) | work items with state — `NEW → READ → DONE` — plus transcripts, reports, logs | everything: every chat, every task, the cloud agent, a partner's Claude |

The rule I ended up with: **preferences → memory, procedures → skills, work items → files.** When a skill repeats a preference, delete that line at the next version. When memory and a skill disagree, the skill is stale; fix the skill.

## 2. "Any chat can read memory now" does not retire your skills

When Claude's memory reached most of my chats, my first thought was that half my hand-off skills were obsolete. They weren't, for five reasons that only became obvious in use:

- Memory keeps short topics, not the full text. A hand-off packet is verbatim, carries file paths and the open decision menu, and lands in seconds.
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
| `check` | is everything working? | none on your work (the full form writes a log line and sometimes a report file) |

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
- A chat with reminders bound to the old machine **cannot move**. Disabling them was not enough in my case; they had to be deleted (tracked as GitHub issue #108881 on the Claude Code repo, open on 10 Nov 2026; the cause is not confirmed there). Save the prompt and date of each one to a doc first, then re-create them from the relinked chat so the new ones bind to the new Mac.
- Tasks created from a cloud chat may be cloud-only. If "Require this computer" is greyed out, create the task again by hand in the desktop app.
- "Full control granted" does not mean a task can use the Mac. Binding does.

A migration therefore starts with an inventory of tasks, not with the chats.

## 6. Set it up in the account you use every day

Folder permissions and Claude's own folder grants belong to one macOS account. Whatever you set up from another account lands there, not where you work. So set Claude up in your everyday account, and leave that account Standard. If the Mac asks for an administrator's name and password, the administrator types it once, after reading what it is for. Never link Claude from the administrator account. Did you do that already? Remove those folder grants.

## 7. The always-on Mac does not cut your usage

I assumed a machine that could work overnight would spread the load. It invites more work instead. The levers that did help: local models for read-and-summarise jobs (I did not measure how much), consolidating overlapping scheduled tasks, stopping duplicate runs during the transition, and fresh chats per topic — long channels are expensive per turn. Decide any plan change on two weeks of post-migration logs, not on setup week.

## What the kit contains

A questionnaire that turns your answers into a folder layout and a starting row in the cost table; a setup runbook; a rules file for what Claude may do without asking; and a skill pack — `sitrep`, `inbox`, `check`, an index, and three hand-off verbs — that starts clean and is filled by one `/kit-setup` conversation. Nothing in it needs an API key, and nothing private of yours belongs in a public copy of it.

---
*Written with Claude; the architecture is mine, the mistakes were ours.*

*Corrected 24 Dec 2026: who can read memory and how it is stored; "Require this computer" may be impossible to switch on later (a user's report, GitHub issue #92268); `check` can write a log; the kit has a cost table, not an estimator; the line announcing a next post is gone. Section 6 used to tell you to become administrator for the setup: the kit no longer asks for that (not tested on a Standard account). In the kit, `/inbox` now asks for one yes before it moves messages. Not confirmed on a vendor page: that other people's Claude cannot read your memory, and that a chat stays with its first computer.*

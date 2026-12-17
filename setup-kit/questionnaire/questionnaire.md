# Setup questionnaire (v0, 2026-11-26)

In v0, question zero is asked by hand (by you or the person helping you) before `/kit-setup`; rounds 1–4 are asked by `/kit-setup` as clickable choices, at most four per round, recommended answer first. Nothing here asks for a password, an account number, an address or an amount.

## Question zero — what do you want the agent for?
- Q0a What should it help with first? (mail and calendar · documents and files · a small business · research · coding · not sure yet)
- Q0b How comfortable are you with computer settings? (I avoid them · I follow clear steps · I'm technical)
- Q0c May the vendor use your chats to train models? (no — switch it off at setup · yes · decide later)

| Answer | What it changes |
|---|---|
| Q0b "I avoid them" | Archetype **Everyday user** (e.g. a retiree or parent): fewest skills, no watcher, every step explained in plain words |
| Q0b "I follow clear steps" / "technical" | Archetype **Solo professional** (student, engineer, coder, consultant): all verbs, optional watcher |
| Q0a "a small business" | Adds channels per area and a shared cloud folder for a second person |
| Q0c "no" | Runbook step 4 switches training off before the first real chat |
| Any | Cost table starts at the cheapest row that covers Q0a |

## Rounds 1–4 (from `skills/kit-setup`)
| # | Question | Default | Becomes |
|---|---|---|---|
| Q1 | Your role code | initials | `USER_CODE` in every skill and log |
| Q2 | Other people's Claude you exchange files with (codes) | none | partner folders in BRIDGE |
| Q3 | Cloud-only agent you run routines in | none | `CLOUD_AGENT` routes |
| Q4 | Time zone | from the app | timestamps in logs |
| Q5 | Projects root on this Mac | `~/Documents/00 - CLAUDE PROJECTS` | the one folder Claude is granted |
| Q6 | Channel folder names | POSTOFFICE + BRIDGE | local and cloud mailboxes |
| Q7 | Your Macs (name = macOS user) | this Mac | `devices.md`, used by `/relink` and `/check` |
| Q8 | Where the kit was unzipped | — | source of templates |
| Q9–Q11 | Hub, notes file, Q&A channel | this chat | weekly review and `/sitrep all` |
| Q12 | Channels to create; which are private | — | folders; private ones stay local only |
| Q13 | Cloud folder shared with partners | none | partner route |
| Q14 | Install the health watcher | later (Everyday user: no watcher) | `watcher/` (paste-only, with uninstall) |

## Sync check (last step, about 5 minutes)
Before the first real task, the agent writes back what it understood, in five short lines:
1. What you want help with first.
2. How you like to be asked (clickable choices, plain words, how much detail).
3. Your trust level per area (normally L1 everywhere; see `CLAUDE_RULES.md` section 6).
4. What it will never do, in one line.
5. What it does **not** know yet or cannot do on this machine.

You correct any line; the corrected version goes into your local rules file (`CLAUDE_RULES.md` section 6; you create it, the kit does not). Nothing personal or sensitive is required: share only what helps. The agent repeats the sync check at the first weekly review of each month, so it keeps up as your needs change.

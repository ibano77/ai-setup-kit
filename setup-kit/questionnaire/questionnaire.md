# Setup questions · kit v3 (28 Dec 2026)
*[Italiano](questionnaire.it.md)*

Answer **question zero** yourself, now: two minutes. Do not prepare the rest: `/kit-setup` asks it later, in the app, at most four questions at a time. Doing only the [Quick start](../../QUICKSTART.md)? Question zero is all you need.

**In a hurry? Use the defaults**, marked "default" below. In `/kit-setup`, pick **(1a) use the defaults**.

Nothing here asks for a password, an account number, an address or an amount. **Never write one in an answer.**

## Question zero

### First, four yes or no questions
| Question | Yes | No |
|---|---|---|
| Is this computer a Mac? | Go on | Do the Quick start, steps 1 to 4, and stop there. The folder part of this kit is for Macs |
| Is it yours to change? | Go on | **Ask the owner first** (family, office). Give them [the page for helpers](../../docs/for-your-helper.md) |
| Do other people use it? | Each person needs their own macOS account. **If you all share one account, stop** and make your own first, or ask the owner to | Go on |
| Will the agent see other people's data (clients, patients, pupils, donors)? | Everything the agent opens is processed on the vendor's servers. Data about clients, patients, pupils, citizens or members, also when you are a volunteer: **keep it out**, first names too. Being the owner, or a professional yourself, is not enough to change that: first a written answer from a privacy adviser or a lawyer other than yourself, and in an office, school or club also a yes from whoever runs it. The client's yes alone is not enough. A friend's or relative's data: ask them. | Go on |

### Then three choices
- Q0a What should it help with first? (mail and calendar · documents and files · a small business or association · research · coding · not sure yet, default)
- Q0b How comfortable are you with computer settings? (I avoid them, default · I follow clear steps · I'm technical)
- Q0c May the vendor use your chats to train its models? (no, default: switch it off at setup · yes · decide later). **Until you switch it off, training may be on.** "No" covers new chats from then on; chats you rate, or that are flagged for safety, can still be used.

### Where your answers go
Nobody collects them. Copy this into a note of your own and fill it in. Use no names.
```
Mac: yes/no · Mine to change: yes/no · Shared: yes/no · Other people's data: yes/no
Q0a: ______ · Q0b: ______ · Q0c: ______
```
You need Q0c when you set the training switch, and Q0b if `/kit-setup` asks for it. The answers you give to `/kit-setup` are processed on Anthropic's servers and saved on your Mac, in `_KIT/kit-setup.json`. They are also written into the filled commands, so they go to your Claude account when you upload those.

### What your answers change
| Answer | What it changes |
|---|---|
| Q0a, any | Which row of the [cost table](../costs/costs.md) to look at first. The folder part of this kit needs a paid Claude plan |
| Q0a "a small business or association" | **No client data yet**: see the fourth yes or no question. A personal plan may not allow paid work in the EU: see the [cost table](../costs/costs.md). The defaults give you one channel; run `/kit-setup` again later to add one per area of work. A shared cloud folder (Q13) is a separate choice; keep client data out of it |
| Q0b "I avoid them" | Profile **Everyday user**: the Quick start is enough. If you do the full setup later: the defaults, no watcher, and at runbook step 8 upload only `check`, `sitrep` and `skills` |
| Q0b "I follow clear steps" or "I'm technical" | Profile **Solo professional**: start with the same three skills, add the others when you need them; the watcher is your choice |
| Q0c "no" | You switch training off in step 2 of the Quick start (step 4 of the full setup), before the first real chat |

This kit is for one person on one Mac. A colleague who wants it does their own setup, with their own account.

## What `/kit-setup` asks (to look up, not to prepare)

A **channel** is one chat about one subject, with its own folder. A **skill** is a small instruction file that adds a command. The **watcher** is a small background job that checks the Mac's health.

| # | Question | Default | What it is for |
|---|---|---|---|
| Q1 | A short code to use instead of your name | your initials | stands for you in files and logs |
| Q2 | Other people whose Claude swaps files with yours (codes) | none | a folder for each. Not for clients or colleagues who have no such setup |
| Q3 | A cloud-only agent that runs tasks for you | none | where its files go |
| Q4 | Time zone | from the app | times in the logs |
| Q5 | The projects folder on this Mac | `~/Documents/00 - CLAUDE PROJECTS` (in your Documents) | the one folder Claude may open |
| Q6 | Names of the two message folders | POSTOFFICE, BRIDGE | POSTOFFICE is on your Mac. BRIDGE is in your cloud drive, and is made only after a separate yes |
| Q7 | Your Macs (name = macOS user) | this Mac | used by `/relink` and `/check`. The user name is often your real name |
| Q8 | Where the kit folder is now | — | the place you moved it to, if you moved it |
| Q9–Q11 | Main chat (the "hub"), its notes file, the chat for open questions | this chat | weekly review and `/sitrep all` |
| Q12 | Channels to create; which are private | one channel | **The names become folder names: never a client's name, use a code such as C01.** The kit never copies private ones to the cloud (iCloud may, if it syncs your Documents) |
| Q13 | A cloud folder shared with the people in Q2 | none | swapping files with them |
| Q14 | Install the watcher | later (Everyday user: no) | you paste one line yourself; the line to remove it comes with it |
| Q15–Q16 | Language of the rules; where to keep the core rules | language of this chat; the app's instructions, for every chat | you paste them yourself. Already done in the Quick start? Skip it |

## Sync check: did it understand you?
Before the first real job, paste this (no step starts it for you):
```
In five short lines, tell me what you understood: what I want help with first; how I like
to be asked; how much you may do without asking, per area; what you will never do; what you
do not know yet or cannot do on this Mac. Do nothing else.
```
**Correct any line that is wrong.** Unless you wrote otherwise, "without asking" is level L1: it asks first ([rules](../rules/CLAUDE_RULES.md), section 6). Ask again once a month.

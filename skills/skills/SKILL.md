---
name: skills
description: "Use when the user types /skills or /verbs (alias for apps that reserve /skills) or asks which skill or verb does what: print the one-screen index of the kit skills (name, when to type it, what it reads, what it changes), then offer the likely one as a picker."
---
# /skills: which verb do I want? (kit v3, 28 Dec 2026)
Alias `/verbs`, for apps that own the word `/skills`.
> Kit rules: this skill runs under the kit core rules (the text pasted in the Quick start, or at `/kit-setup`). If they are not in this chat, say so, point the user to the Quick start, step 3, and act at L1 (ask first) until they are.
## Setup values (filled by /kit-setup; edit here only)
`none` = the user has none of these: skip that place or option. The privacy rules below always stay in force.
- USER_CODE: {{USER_CODE}}            # your role code, e.g. AB
- PARTNER_CODES: {{PARTNER_CODES}}    # other people's Claude you swap files with; <PARTNER_CODE> below = one of these
- PARTNER_SHARED_DRIVE: {{PARTNER_SHARED_DRIVE}}  # cloud folder shared with partners
- CLOUD_AGENT: {{CLOUD_AGENT}}        # name of your cloud-only Claude agent
- TIMEZONE: {{TIMEZONE}}
- PROJECTS_ROOT: {{PROJECTS_ROOT}}    # the one folder granted to Claude
- POSTOFFICE: {{POSTOFFICE}}          # local message folder, inside PROJECTS_ROOT
- BRIDGE: {{BRIDGE}}                  # message folder in your cloud drive
- HUB_CHANNEL: {{HUB_CHANNEL}}        # the chat that runs the weekly review
- HUB_NOTES: {{HUB_NOTES}}            # the hub's notes file
- QA_CHANNEL: {{QA_CHANNEL}}          # your open-questions chat
- PRIVATE_CHANNELS: {{PRIVATE_CHANNELS}}  # codes; never copied to the cloud
- MACHINES: {{MACHINES}}              # name = macOS user, e.g. desk = alice
- CHANNELS: read `{{POSTOFFICE}}/_KIT/channels.md` (one row per channel, written by /kit-setup). If it has one channel, that is this chat's channel. If it cannot be read, say so and ask; never guess a channel.
Read-only. Print the index, then one AskUserQuestion with the 3 most likely skills for this channel + "Something else". Show only the skills that are switched on in this account; for the others say "in the kit, not uploaded". Update this file in the same edit that adds or renames a skill.

## Every day
| Verb | Question it answers | Reads | Changes |
|---|---|---|---|
| `/sitrep [all, <CHANNEL>, 7d, 24h]` | where do things stand? | notes, scheduled tasks, message headers | nothing (one log line on scheduled runs) |
| `/check [full]` | is everything working? | Mac link, folders, scheduled tasks; `full`: the watcher's health.json | nothing (`full`: its own log and audit file in `_HEALTH/`) |
| `/inbox [<CHANNEL>, dry]` | what has arrived for me here? | {{POSTOFFICE}}/<CHANNEL>/IN, BRIDGE TO-{{USER_CODE}} | **after one yes for the listed files: marks them, moves them to DONE, logs. Each reply or decision has its own yes** |

Every scheduled task has the same shape: check → inbox → own job → status line.

## Moving work
| Skill | Type it when | Changes |
|---|---|---|
| `/dis [<TARGET>] [N]` | the last N exchanges belong in another chat | after your yes: one masked file in {{POSTOFFICE}}/<TARGET>/IN; always a block to paste |
| `/merge <TARGET>` | this whole chat should retire into another | one masked file in {{POSTOFFICE}}/<TARGET>/IN and a checklist of your clicks |
| `/relink` (alias `/linkmove`) | this chat must move to the Mac you are using now | saves the text of its scheduled tasks; you delete them in the app (the skill never deletes); links folders again |

## Setup
| Skill | Type it when | Changes |
|---|---|---|
| `/kit-setup` | first setup, a new channel, a new Mac or a moved folder | makes the kit folders and fills the skills; you upload them |

## Yours
Add one row here per skill you install beyond the kit.

## Where things live
- What may never happen, what to ask first → the kit core rules, in every chat; full text in `CLAUDE_RULES.md` (kit file, not a skill).
- Procedures → skills. Standing facts and preferences → account memory.
- Work items with a state (NEW, DONE), reports → files: {{POSTOFFICE}} on the Mac, BRIDGE in the cloud drive.

## Rules
- Print the index as it is; do not invent verbs that are not here.
- No skill covers the need: say so and offer a new chat, or /dis to {{QA_CHANNEL}}.

---
name: skills
description: Use when the user types /skills or /verbs (alias for hosts that reserve /skills) or asks which skill or verb does what: print the one-screen index of your house skills — name, when to type it, what it reads, what it changes — then offer the likely one as a picker.
---
# /skills — which verb do I want? (kit v1c, 2026-11-14) · alias `/verbs` where the host owns `/skills`
> Kit rules: this skill runs under the kit core rules (pasted once at `/kit-setup`). If they are not in this chat, say so, point the user to `/kit-setup`, and act at L1 (ask first) until they are.
## Setup values (filled by /kit-setup — edit here only)
- USER_CODE: {{USER_CODE}}            # your role code, e.g. AB
- PARTNER_CODES: {{PARTNER_CODES}}    # other people's Claude you exchange files with, e.g. XY (none is fine); <PARTNER_CODE> below = one of these
- PARTNER_SHARED_DRIVE: {{PARTNER_SHARED_DRIVE}}  # cloud folder shared with partners (none is fine)
- CLOUD_AGENT: {{CLOUD_AGENT}}        # name of your cloud-only Claude agent/app (none is fine)
- TIMEZONE: {{TIMEZONE}}
- PROJECTS_ROOT: {{PROJECTS_ROOT}}    # e.g. ~/Documents/00 - CLAUDE PROJECTS (must be inside a folder granted to Claude)
- POSTOFFICE: {{POSTOFFICE}}          # local channel-mail folder name, default POSTOFFICE
- BRIDGE: {{BRIDGE}}                  # cloud channel-mail folder (path inside your cloud drive), default BRIDGE
- HUB_CHANNEL: {{HUB_CHANNEL}}        # the chat that runs the weekly review
- HUB_NOTES: {{HUB_NOTES}}            # the hub's notes doc or file (or "none" → {{POSTOFFICE}}/_KIT/notes.md)
- QA_CHANNEL: {{QA_CHANNEL}}          # your open-talk / Q&A chat
- PRIVATE_CHANNELS: {{PRIVATE_CHANNELS}}  # local-only channels, codes
- MACHINES: {{MACHINES}}              # name = macOS user, e.g. desk = alice, laptop = alice2
- CHANNELS: see the Known targets table in /dis (one row per channel, filled by /kit-setup)
Read-only. Prints the index, then one AskUserQuestion with the 3 most likely skills for this channel + "Something else". Update this file in the same edit that adds or renames a skill.

## The three everyday verbs
| Verb | Question it answers | Reads | Changes |
|---|---|---|---|
| `/sitrep [all|<CHANNEL>|7d|24h]` | where do things stand? | notes, hub index (inside {{HUB_CHANNEL}} only), list_triggers, inbox headers | nothing (one log line on scheduled runs) |
| `/inbox [<CHANNEL>|dry]` | what has arrived for me here? | {{POSTOFFICE}}/<CHANNEL>/IN, `<channel>/00 INBOX`, BRIDGE TO-<me> | **moves files to DONE, logs; replies to {{CLOUD_AGENT}}/{{USER_CODE}} channels; <PARTNER_CODE> replies and GO items → picker only** |
| `/check [full]` | is everything working? | Mac link, mounts, iCloud placeholders, tasks; (full) health.json from the kit watcher | nothing (full: one log line) |
Standard shape of every scheduled task: check → inbox → own job → status line.

## Moving work between channels
| Skill | Type it when | Changes |
|---|---|---|
| `/dis [<TARGET>] [N]` | the last N exchanges belong in another chat/project | writes a DIS packet to {{POSTOFFICE}}/<TARGET>/IN and a copy to `<target>/00 INBOX/`; gives a paste block |
| `/merge <TARGET>` | this whole chat should retire into another | MERGE packet with state transfer + retire checklist |
| `/relink` (alias `/linkmove`) | this chat/task must move to the Mac you are using now | inventories blockers, parks texts in the hub devices doc, lists blockers bound to the old Mac for the user to delete in the app (the skill never deletes), relinks folders |

## Lane-specific (yours)
| Skill | Type it when | Changes |
|---|---|---|
| <your lane skills> | add one row per skill you install beyond the kit | … |

## Always on
| Skill | Role |
|---|---|
| `CLAUDE_RULES` (kit file, not a skill) | Never / Ask first / Free / Always — read before acting on files, sites or accounts |

## Where things live
- Procedures and routing tables → skills (this list). Standing facts → account memory.
- Work items with state (NEW/DONE), transcripts, reports → files: {{POSTOFFICE}} (local) + BRIDGE (cloud drive, shared with {{CLOUD_AGENT}} and <PARTNER_CODE>'s Claude).
- Reminders and reports → {{CLOUD_AGENT}} routines; anything that runs on the Mac → one Cowork task per lane.

## Rules
- Print the index as is; do not improvise verbs that are not here.
- A need no skill covers → say so; offer /dis to your ideas chat or a new chat under {{HUB_CHANNEL}}.

# Runbook — set up an AI desktop agent on a Mac (v0, 2026-11-26, Claude edition)

For one Mac and one person. Each step: what you do · what you should see. If a step fails, stop and see Rollback.

## Before you start
0. **Check what you need** (app, plan, skills on): the "You need" box in [README](../../README.md). Answer question zero in [the questionnaire](../questionnaire/questionnaire.md) now; until `/kit-setup` asks the rest, use the defaults shown there.
1. Time: about two hours. Have your Mac administrator password and the AI account login ready (you type them; the agent never does).
   *Only one account on this Mac, and it is already an administrator?* Skip steps 3, 13 and 14; consider creating a Standard everyday account later.
2. Read `setup-kit/rules/CLAUDE_RULES.md` (one page). Those are the rules the agent will follow. `/kit-setup` turns them into a short "core" for you to paste into the app, so they apply in every chat (step 8).

## Setup (as the everyday macOS user)
3. **Promote for setup only.** In System Settings › Users & Groups (path unverified), make your everyday (Standard) user an administrator, then log out and back in. Why: app permissions and folder grants are per macOS account; setting up from a separate admin account puts them in the wrong place. · You see "Admin" under your name.
4. **Install the AI app first**, from the vendor's own site, sign in, and set the training preference you chose in Q0c (Claude: Settings › Privacy, unverified). · The app opens on a new chat.
5. **Create the projects folder** (`~/Documents/00 - CLAUDE PROJECTS` or your Q5 choice) and grant only that folder to the agent.
6. **Turn on computer use only if you need it** for this setup, and grant only the apps a step needs.
7. **Install the skill pack**: unzip the kit; compress the folder `skills/kit-setup` into a ZIP (Finder: right-click › Compress, unverified) and upload it in the app at Customize › Skills › + › Create skill › Upload a skill (path from Anthropic's help page, read 15 Dec 2026, not verified on screen); then open a chat in the projects folder and type `/kit-setup`. Answer the questions. · It reports the folders it made and where the filled skills are.
8. **Upload the seven filled skills** the same way: `/kit-setup` leaves each one as a ready ZIP in `POSTOFFICE/_KIT/filled/<name>.zip` (the kit cannot install skills by itself). If you uploaded a raw kit skill before, remove it first, so only the filled copies remain. Then **paste the core rules** where `/kit-setup` shows you, in one language (draft, kit v2c). · In a new chat, "What may you never do?" lists the Never rules.
9. **Optional watcher** (Q14 = yes): paste the one Terminal line `/kit-setup` shows you. To uninstall it later, paste `launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit` (`rmdir` leaves `~/.claude-kit` in place if you keep other files there; a "Directory not empty" message is harmless). · `_HEALTH/health.json` appears within 10 minutes.
10. **Smoke test**: run the ten lines in `tests/verbs.md`. · Every line answers as described.
11. **Run `/check`** and keep the one-line verdict in the activity log.

*Browser and external drives.* If the agent drives a browser, logins stay per machine in your browser; the agent works only in tabs it opened and never acts on yours (you click over for two-factor codes). If models or data live on an external drive, look at `/check` after every reboot (the watcher has no volume check yet).

## Close setup (same day)
12. **Remove extra permissions**: switch computer use off again if you do not use it daily; remove any folder grant you no longer need.
13. **Demote**: make your everyday user Standard again; log out and in. · "Standard" under your name.
14. **Revoke grants made from any admin account** during setup (System Settings › Privacy & Security, unverified), so nothing stays wider than needed.
15. **Log** the date, the Mac and what was granted in `000_ACTIVITY_LOG.txt`.

## Optional: poke-only wakes
For people who run an always-on Mac and several chats that pass work to each other. Skip it otherwise. Background and lessons: `posts/post_04_relay-doorbell_v1b.md`.
The guard script and wake prompt are not part of this kit yet; without them, do not create a wake.
1. Create the wake task from a chat running on the Mac it should run on (a task created elsewhere may come back unbound).
2. Leave the schedule empty: the task runs only when another session rings it (observed in one setup on 26 Nov 2026; not a documented guarantee).
3. Switch on "Require this computer" (label as seen on 26 Nov 2026) and attach only the projects folder.
4. Remove every connector the task doesn't need, and check the task's own approval setting; don't assume it asks first. A wake that acts without asking is an L2 trusted routine (rules section 6): written by you, with an end date.
5. Paste the prompt from a versioned file whose first step is a literal command that runs the guard script (never a description of it).
6. Ring it once and look for a receipt in the sender's inbox. No receipt = not working.
Rules: only a chat you are typing in may start a thread; the guard script, not the prompt, keeps the limits (hops, daily budget, no-progress stop, one pause file).

## Archiving chats
Before archiving a chat, rename it "<CHANNEL> - archive <YYYY-MM-DD>", so a search for "archive" finds it later; there is no list of archived chats (archived chats are found only by search; observed 7 Dec 2026).

## Rollback
Full, step-by-step version: `docs/switch-off.md`.
- Agent misbehaves: pause its scheduled tasks, then quit the app; remove its folder grant; switch computer use off.
- Watcher: run the uninstall line from step 9.
- Undo everything: delete the projects folder yourself (Trash), uninstall the app, demote the user. The kit never deletes anything for you.

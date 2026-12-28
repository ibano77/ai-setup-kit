---
name: relink
description: "Use when the user types /relink (alias /linkmove), with or without a Mac name, or asks to move a chat or task to the Mac they are using now: list what blocks the move, save its text, let the user delete it in the app (the skill never deletes), relink, propose new folder grants."
---
# /relink: move this chat and its tasks to the Mac you are using now (kit v3, 28 Dec 2026)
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

Usage: type `/relink` (alias `/linkmove`) in the chat, on the Mac you are sitting at; that Mac is the TARGET. Machine names come from MACHINES.
Why it exists: a chat can stay pinned to its first computer while a reminder or scheduled task made from it is bound there (user reports to the vendor, Nov 2026; cause not confirmed there). In the kit author's test of 14 Nov 2026, switching the task off did not free the chat; deleting it did. Old folder grants that point to missing paths can come back as "ghost" folders.
*Menu paths: vendor help pages read 24 Dec 2026, not seen on a screen. If your screen differs, send the agent a picture of that menu only, with no names or messages in it.*

## Steps
1. **Where am I.** get_device_info: current Mac, connectedFolders. Already on TARGET: say so and go to step 7 only. Ask whether TARGET is the user's own Mac; if not, **stop: its owner decides**.
2. **List.** (a) Blockers: list_triggers (all pages, switched-off ones too). Keep the tasks of this chat (persistent_session_id = this session) and those created here and bound to the current Mac. ALSO list any task whose prompt names a blocker's id: it will misfire once the blocker is gone. (b) Folders: each connectedFolder is LIVE (device_list_dir works), GHOST (path missing, deleted or renamed) or MAC-ONLY (external disk, or a path only on this Mac). Show both tables.
3. **Save first.** Write each blocker's prompt and due date, and the folder table, under "Parked items" in `{{POSTOFFICE}}/_KIT/devices.md`, on this Mac. Mask as in /dis: no password, code or key, role codes for people's names; say what you masked. **A private channel's text goes only in that channel's own folder.** Show the parked items in this chat too: TARGET may not have the file.
4. **The user deletes the blockers** (core rule 1.3: Claude never deletes for good). Show the list and where each text is saved. Say that deleting a task in the app is permanent and **may also remove the chats that task started: save their results first**. The user deletes them in the app's list of scheduled tasks, then says done. Without that, stop.
5. **Folders of the old Mac.** Tell the user not to count on the old Mac's folder grants after the move; GHOST and MAC-ONLY folders are not carried over. If GHOST folders are listed under Settings › Trusted folders, ask the user to remove them there (one line each, exact path).
6. **Relink (the user's one click).** On TARGET, in this chat: "Link to this computer", behind the laptop icon at the top (seen in user reports, not in a help page). On the web: "+" › Devices. Then get_device_info. If it still shows the old Mac, or no Mac, say so plainly: a user report of Nov 2026 says the link can look done and fail for 1 to 3 hours. Check for blockers left over (step 2a), suggest trying again later, and stop.
7. **Propose folders.** Map each LIVE folder to TARGET by name: swap the home path (/Users/<old user> → /Users/<new user>); drop GHOST and MAC-ONLY. **Never propose Documents, the Desktop, the home folder or a whole disk, even if the old Mac had it**: propose PROJECTS_ROOT and say why. Check that each exists with device_list_dir. Show them as a multi-select AskUserQuestion (recommended = only the folders this chat used; the rest unticked), then ONE device_request_folder_access for the chosen set, with a one-line reason. Check each with device_list_dir.
8. **Re-create reminders.** For each parked item still needed: if it needs the old Mac's files, keep it parked for a chat linked to that Mac; otherwise propose re-creating it, as an option to click that names the task, its schedule, its folders and its connectors; give it none it does not need. **Say in the same question: "Tasks I create start in Auto and act without asking."** Create it switched off, if the tool allows. Then ask the user to open it (Scheduled › the task › Edit) and set **Manual** before its first run. Until the user confirms Manual, report it as NOT READY.
9. **Log and report.** Update `{{POSTOFFICE}}/_KIT/devices.md` (chat → Mac, date, folders granted, ghosts removed, number of items parked; a private channel by its code). One-line report, then DONE.

## Rules
- Never open or list the contents of the folders of private channels (PRIVATE_CHANNELS above); granting the folder is fine.
- Never delete anything yourself (step 4 is the user's, in the app). Never assume the link worked without the check in step 6.
- All choices as options to click, (1a)(1b), recommended first.

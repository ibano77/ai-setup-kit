---
name: check
description: Use when the user types /check (optionally "full") or a Mac-bound scheduled task starts: read-only health check of the linked Mac and the plumbing a task depends on — link and user, mounts, iCloud placeholders, failing scheduled tasks, and (via the kit watcher's health.json) disk, optional services (a local model server, a VPN, only if installed), power — with a one-line verdict. Not for checking links, emails or facts.
---
# /check — is everything working? (kit v1b, 2026-11-14)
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
Read-only, machine-level. Never fixes; reports and offers.

## What can be measured from where
- The device shell (device_bash) runs in a Linux VM beside the Mac: it sees the mounted folders and nothing else. `df`, `date`, `pmset`, `tailscale`, `curl localhost` there describe the VM, not the Mac. Never report them as the Mac.
- Mac-level facts come from the kit watcher: a launchd job on the Mac writes `{{PROJECTS_ROOT}}/{{POSTOFFICE}}/_HEALTH/health.json` every 10 min (written_at, disk avail/used %, free memory, swap, power source, iCloud placeholder count, tailscale state, Time Machine last backup, Claude desktop running, Ollama up/down). If that file is missing or older than 15 min, every item that depends on it is UNKNOWN, with "watcher not installed/stale — kit item W1".

## Syntax
- `/check` — quick: items 1–5.
- `/check full` — adds 6–10 (needs the watcher; otherwise all UNKNOWN).
- Scheduled: every Mac-bound task runs the quick form first and aborts its own job if a BLOCKER is FAIL.

## Items (PASS / WARN / FAIL / UNKNOWN + one-line evidence)
1. Link (BLOCKER): get_device_info → device name, home path, connectedFolders. Expected device/user per {{HUB_NOTES}} (devices section) or {{POSTOFFICE}}/_KIT/devices.md when readable ({{HUB_CHANNEL}} only); otherwise report what is seen and mark the user check UNKNOWN. FAIL if no device.
2. Mounts (BLOCKER): `ls $HOME/mnt/`; each granted folder present and listable (a granted folder `/Users/<u>/X` is mounted as `$HOME/mnt/X`). FAIL if the folder holding PROJECTS_ROOT is missing; WARN on an optional one.
3. iCloud placeholders: `find "$HOME/mnt/<mounted PROJECTS_ROOT>" -maxdepth 3 -name "*.icloud" | head` → any in {{POSTOFFICE}} or this channel's folder = WARN (hydrate before writing).
4. Scheduled tasks: list_triggers (read-only) → last_run FAILED, suspension_reason set, or bound to a device other than this one → WARN each.
5. Time: `written_at` in health.json vs current_time ({{TIMEZONE}}) → stale > 15 min = WARN; no file = UNKNOWN.
6. (full) Disk: health.json `disk_used_pct` → WARN > 80 %, FAIL > 90 %; `mem_free_gb` < 4 or `swap_used_mb` > 1024 → WARN.
7. (full) Services: `ollama` down → WARN (only if you run one); `tailscale` not "Running" → WARN (only if installed; "absent" = skip); `claude_desktop` not running → WARN.
8. (full) Backups: `time_machine_last` older than 7 days or "none" → WARN; "unknown (no FDA)" → UNKNOWN, skipped by default (never advise granting Full Disk Access to zsh or Terminal; check Time Machine in System Settings instead).
9. (full) Power: `power` not "AC Power" on a desktop → WARN; `battery` < 20 % on a laptop → WARN.
10. (full) iCloud: `icloud_pending_files` > 0 inside PROJECTS_ROOT → WARN (hydrate before writing).

## Output
- Header: "check <quick|full> · <device> · <n> PASS · <n> WARN · <n> FAIL · <n> UNKNOWN", then the table.
- A FAIL on a BLOCKER → name the task(s) that will not run until fixed.
- Fixes only as picker options; anything on the CLAUDE_RULES ask-first list (sharing, privacy permissions, admin rights, DNS, network listeners) says so and hands to a live chat.
- Writes: `full` appends one line to `{{POSTOFFICE}}/_HEALTH/000_ACTIVITY_LOG.txt` (the only write). It writes `{{POSTOFFICE}}/_HEALTH/CHECK-AUDIT_<ISO date>.md` only if the newest existing one is older than 28 days.

## Rules
- Never sudo, never install, never change a setting.
- Never list the private-tier folders listed in PRIVATE_CHANNELS contents.
- Unknown is an answer; never guess a PASS.
- No device tools in this chat → one line: "check: Mac not linked to this chat", stop.

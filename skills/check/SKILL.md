---
name: check
description: "Use when the user types /check (optionally 'full') or a Mac-bound scheduled task starts: read-only health check of the linked Mac and of what a task depends on: link and user, mounted folders, files that are only in iCloud, failing scheduled tasks and, through the kit watcher's health.json, disk, memory, backups, power and optional services (a local model server, a VPN, only if installed), with a one-line verdict. Not for checking links, emails or facts."
---
# /check: is everything working? (kit v3, 28 Dec 2026)
> Kit rules: this skill runs under the kit core rules (the text pasted in the Quick start, or at `/kit-setup`). If they are not in this chat, say so, point the user to the Quick start, step 3, and act at L1 (ask first) until they are.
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
- HUB_NOTES: {{HUB_NOTES}}            # the hub's notes doc or file (/kit-setup makes {{POSTOFFICE}}/_KIT/notes.md)
- QA_CHANNEL: {{QA_CHANNEL}}          # your open-talk / Q&A chat
- PRIVATE_CHANNELS: {{PRIVATE_CHANNELS}}  # local-only channels, codes
- MACHINES: {{MACHINES}}              # name = macOS user, e.g. desk = alice, laptop = alice2
- CHANNELS: see POSTOFFICE/_KIT/channels.md (one row per channel, written by /kit-setup)
Read-only, machine-level. Never fixes; reports and offers.

## What can be measured from where
- The device shell (device_bash) runs in a Linux VM beside the Mac: it sees the mounted folders and nothing else. `df`, `date`, `pmset`, `tailscale`, `curl localhost` there describe the VM, not the Mac. Never report them as the Mac.
- Facts about the Mac come from the kit watcher: a background job on the Mac that writes `{{PROJECTS_ROOT}}/{{POSTOFFICE}}/_HEALTH/health.json` every 10 min.

## When the report counts
**Use the report only if all of these hold.** If one fails, every item that depends on it is UNKNOWN, with the reason.
- The file exists and is valid JSON. If not: "watcher not installed, or its file is damaged (runbook step 9)".
- `written_at` is at most 15 min old and not more than 5 min in the future. If older: "stale: the watcher stopped, or the Mac just woke up; check again in 10 minutes".
- `schema` is `kit-health-4`. Older reports wrote 0 or "absent" when they could not look: "outdated: uninstall the watcher, then install it again (runbook step 9)".
- `checks_done` + the number of entries in `could_not_check` = `checks_expected`.
- It was written by the linked Mac. `mac_id` is a checksum of the Mac's name. Take the device name from get_device_info as plain text and compare: `printf '%s' '<device name>' | LC_ALL=C tr 'A-Z' 'a-z' | LC_ALL=C tr -cd 'a-z0-9' | cksum | cut -d' ' -f1` (leave out any quote mark in the name). Someone who guesses the name can confirm it from this number: do not post it. Same number = this Mac. Different or not comparable: with one Mac in MACHINES use the report and add the line "could not confirm which Mac wrote it"; with two or more, or if MACHINES is not filled in, the report does not count, because Macs that sync one folder write the same file.

**Never turn a missing value into PASS.** A `null`, an absent field, or a check named in `could_not_check` = UNKNOWN for its item, quoting the `why`. An item with several facts takes the worst one: FAIL, then WARN, then UNKNOWN, then PASS. List a check in `could_not_check` even if no item reads it (uptime).

## Syntax
- `/check`: quick, items 1–5.
- `/check full`: adds 6–11 (needs the watcher; otherwise all UNKNOWN).
- Scheduled: every Mac-bound task runs the quick form first and aborts its own job if a BLOCKER is FAIL.

## Items (PASS / WARN / FAIL / UNKNOWN + one-line evidence)
1. Link (BLOCKER): get_device_info → device name, home path, connectedFolders. Expected device/user per {{HUB_NOTES}} (devices section) or {{POSTOFFICE}}/_KIT/devices.md when readable ({{HUB_CHANNEL}} only); otherwise, or if MACHINES holds a code instead of the user name, report what is seen and mark the user check UNKNOWN. FAIL if no device, or if it is not the expected device or user.
2. Mounts (BLOCKER): `ls $HOME/mnt/`; each granted folder present and listable (a granted folder `/Users/<u>/X` is mounted as `$HOME/mnt/X`). FAIL if the folder holding PROJECTS_ROOT is missing or cannot be listed; WARN on an optional one.
3. Files only in iCloud that the kit must open (messages in the IN folders; activity logs in POSTOFFICE and in the project folders, not in their `00 ARCHIVE`): `icloud_pending_to_open` from a report that counts → above 0 = WARN (open the file in Finder before anything reads or writes it); 0 = PASS; null = UNKNOWN. Without such a report, show no file names: `out=$(cd "$HOME/mnt/<mounted folder>/<path to POSTOFFICE>" && find . \( -path "*/IN/*" -o -name ".000_ACTIVITY_LOG.txt.icloud" \) -name ".*.icloud" 2>/dev/null); rc=$?; printf '%s\n' "$out" | grep -c .; echo "exit $rc"` → a count above 0 = WARN. Count 0, an error or another exit code = UNKNOWN: since macOS 14 these files keep their normal name and this command cannot see them.
4. Scheduled tasks: list_triggers (read-only) → last_run FAILED, suspension_reason set, or bound to a device other than this one → WARN each; list_triggers missing or failing → UNKNOWN.
5. Watcher: a report that counts → PASS; older than 15 min → WARN (if the user removed the watcher: skip, and say they may move `_HEALTH/health.json` to the Trash); no file, damaged, outdated, another Mac, or a time in the future → UNKNOWN. ({{TIMEZONE}} for display.)
6. (full) Disk and memory: `disk_used_pct` → WARN > 80 %, FAIL > 90 %; `mem_free_gb` < 4 or `swap_used_mb` > 1024 → WARN (if `mem_total_gb` is 8 or less, add "usual on a Mac with this little memory").
7. (full) Services. `local_llm`: `configured` false → skip; `http` "down" or "wrong-answer", or "up" while `process` is "not-running" (another program answers) → WARN; `http` null while `configured` is true → UNKNOWN. `tailscale`: "Running" → PASS; "not-found" → skip, and write "not found in the usual install folders" (UNKNOWN if the user says a VPN is installed); any other value → WARN. `claude_desktop` "not-running" → WARN.
8. (full) Backups: `time_machine_age_days` > 7 or `time_machine_last` "none" → WARN; null → UNKNOWN with the `why`. UNKNOWN is the usual answer here and needs no permission: never advise granting Full Disk Access to zsh or Terminal; the user looks in System Settings › General › Time Machine instead.
9. (full) Power: `power` not "AC Power" on a desktop → WARN; `battery` < 20 % on a laptop → WARN; `battery` "none" → PASS on a desktop, WARN on a laptop, UNKNOWN if you cannot tell which it is.
10. (full) iCloud, all project files: `icloud_pending_files` of `icloud_items_looked_at`, as a plain count and never a WARN by itself: with Optimise Mac Storage on, files kept only in iCloud are normal. A number → PASS; null, or `icloud` in `could_not_check` → UNKNOWN.
11. (full) Activity log: `activity_log.state` "missing" or "empty" → WARN; "no-date" or "unreadable" → UNKNOWN; `age_days` > 14 → WARN ("nothing logged since <last_entry>; fine if you did not use the kit").

## Output
- Header: "check <quick|full> · <device> · <n> PASS · <n> WARN · <n> FAIL · <n> UNKNOWN", then the table. Never write "all fine" while an item is UNKNOWN: write "nothing wrong found; <n> could not be checked".
- A FAIL on a BLOCKER → name the task(s) that will not run until fixed.
- Fixes only as picker options; anything on the CLAUDE_RULES ask-first list (sharing, privacy permissions, admin rights, DNS, network listeners) says so and hands to a live chat.
- Writes: the quick form writes nothing. `full` writes in `{{POSTOFFICE}}/_HEALTH/` only: one line in `000_ACTIVITY_LOG.txt`, and `CHECK-AUDIT_<ISO date>.md` if there is none from the last 28 days.

## Rules
- Never sudo, never install, never change a setting.
- Never list what is inside the folders of private channels (PRIVATE_CHANNELS above).
- Unknown is an answer; never guess a PASS.
- No device tools in this chat → one line: "check: Mac not linked to this chat", stop.

# The kit's skills (kit v3, 28 Dec 2026)

A **skill** is a small instruction file that adds a command to Claude. The kit has seven, plus `/kit-setup`, which fills them in for you. You do not need them to start: do the [Quick start](../QUICKSTART.md) first. Other words are in the [glossary](../docs/README.md).

| Type | What it answers or does | Changes |
|---|---|---|
| `/check` | is the Mac link, folders and scheduled tasks OK? | nothing (`full` writes a log and an audit file) |
| `/sitrep` | where do things stand here? | nothing (one log line on scheduled runs) |
| `/skills` (or `/verbs`) | which command do I want? | nothing |
| `/inbox` | what has arrived for this channel? | after your yes: marks the listed messages and moves them to DONE |
| `/dis` | hand the last exchanges to another channel | after your yes: one file in its mailbox |
| `/merge` | retire this chat into another channel | one file in its mailbox |
| `/relink` (or `/linkmove`) | move a chat and its tasks to another Mac | saves task texts, asks for folders; you delete the old tasks and set new ones to Manual |
| `/kit-setup` | set everything up, once | makes the kit folders, fills the seven skills |

**The first three are enough** for one person with one channel. The other four pass work between chats or Macs.

## Install
*Menu paths: vendor help pages read 24 Dec 2026, not seen on a screen. If your screen differs, send the agent a picture of that menu only, with no names or messages in it.*
1. **Turn on code execution**: Settings › Capabilities (it may be called "Create and edit files").
2. **Upload only `ready-to-upload/kit-setup.zip`**: Plugins (or Explore, or Customize › Skills) › Add › Upload skill. If only Upload plugin shows, use that. Then switch the skill on. No ZIP in your copy? Compress the folder `skills/kit-setup` itself. **Do not upload the other seven from this folder**: they are not filled in yet.
3. Open a chat linked to your projects folder, choose Manual, and type `/kit-setup`. Pick (1a), the defaults. It leaves the filled skills as ZIP files in `POSTOFFICE/_KIT/filled/`.
4. Upload `check.zip`, `sitrep.zip` and `skills.zip` the same way; the others when you need them.
5. In a new chat type `/skills`, then `/check`.

Remove any unfilled kit skill you uploaded before, and the draft plugin from `.claude-plugin/` if you installed it, so that only the filled copies remain.

## How they fit together
Memory holds preferences. Skills hold procedures. Files hold work with a state: a message is NEW, READ or DONE. A chat can search your past chats on paid plans, but it does not see their open work items. A cloud agent reaches your Mac only through folders you connected, while the desktop app is open. So the kit gives them a mailbox: `POSTOFFICE/<CHANNEL>/IN` on the Mac and, if you want one, `BRIDGE/TO-<code>` in your cloud drive. The skills read the list of channels from `POSTOFFICE/_KIT/channels.md`, which `/kit-setup` writes.

## What they never do
- Delete files for good. `/relink` asks you to delete a scheduled task in the app, after saving its text.
- Post in your other chats, or send anything for you.
- Store passwords, account numbers or a list that links codes to names. `/dis` and `/merge` mask secrets and names before they write.
- Copy a private channel to the cloud drive. **What Claude opens is still processed on Anthropic's servers**, and iCloud may copy the folder if it syncs your Documents.

These are instructions Claude reads, not a lock: see [which rules the app enforces](../setup-kit/rules/edition_claude.md).

## Known limits
- Claude's shell does not run on the Mac itself (Anthropic's help page, read 24 Dec 2026), so `/check full` needs the small [watcher](../watcher/) for disk, power and backups. Without it `/check` says UNKNOWN.
- Some words belong to the app: `/status` and `/skills` are built-in commands of Claude Code, so the kit uses `/sitrep` and adds `/verbs`. In the author's cloud agent (14 Nov 2026) a bare `inbox` meant e-mail: type the slash there. After an app update, run [the test](../tests/verbs.md).
- `/inbox` run by a scheduled task only lists: nobody is there to say yes. Whether a scheduled task finds a skill by its name is untested here.

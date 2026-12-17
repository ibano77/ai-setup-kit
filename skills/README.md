# AI Setup Kit — skill pack (Claude edition, v1c, 2026-11-26)

Seven kit skills plus a one-time `/kit-setup` that give a Claude Desktop / Cowork setup a shared vocabulary across chats, projects, scheduled tasks and a cloud agent (words such as hub, channel, lane, cloud agent, GO and picker are in the [glossary](../docs/README.md)):

| Verb | One line |
|---|---|
| `/sitrep` | where does work stand here (read-only) |
| `/inbox` | what has arrived for this channel; act on routine items, picker the decisions |
| `/check` | is the machine link, folders, tasks and health OK (read-only) |
| `/skills` (alias `/verbs`) | the one-screen index of the verbs above |
| `/dis` | hand the last N exchanges to another channel |
| `/merge` | retire this chat into another channel |
| `/relink` | move a chat and its tasks to another Mac |
| `/kit-setup` | asks ~12 questions once, creates the channel folders, fills the seven skills |

## Install (5 minutes)
1. Upload **only `/kit-setup`** first: compress the folder `skills/kit-setup` into a ZIP and upload it in Claude at Customize › Skills › + › Create skill › Upload a skill (help page read 15 Dec 2026). Code execution must be on (Settings › Capabilities). Do not upload the other seven raw skills: `/kit-setup` gives you them filled in, as ready ZIPs.
2. In the chat you want as your hub, type `/kit-setup`. It creates `POSTOFFICE/` (local) and `BRIDGE/` (cloud drive, if one is connected) and writes the seven skills with your values filled in to `POSTOFFICE/_KIT/filled/<name>.zip`, ready to upload the same way.
3. Type `/skills` (alias `/verbs`) anywhere to see the index; `/check` to confirm the link.
4. If you uploaded a raw kit skill earlier, or installed the draft Claude Code plugin from `.claude-plugin/`, remove it, so only the filled copies remain. The plugin loads unfilled skills as `/ai-setup-kit:<name>` and is not the install this guide documents.

## The idea in one paragraph
Memory holds *preferences* (how you like things). Skills hold *procedures* (what a verb does). Files hold *work items with state* — a message that is NEW, READ or DONE. Claude chats cannot read each other, and a cloud agent cannot see your Mac, so the kit gives them a mailbox: `POSTOFFICE/<CHANNEL>/IN` locally and `BRIDGE/TO-<code>` in the cloud, with one header line per file. Every scheduled task then has the same shape: `check → inbox → own job → status line`.

## What the kit never does
Never deletes files (Trash only, and only on an explicit GO; `relink` asks the user to delete, in the app, any scheduled task bound to an old Mac, after saving its text), never posts in your other chats, never stores passwords, account numbers or private mappings; private channels stay local-only. Anything the user answers in `/kit-setup` lives in `POSTOFFICE/_KIT/` and the filled skills, not in this repo.

## Aliases and the verb test
Two verbs have a working alias today, for surfaces that reserve the word: skills/verbs · relink/linkmove. The others have none yet; `status` is not a kit alias but the desktop app's own `/status`. A message that is exactly one bare verb also triggers it (except `inbox` in the cloud agent, where it means e-mail). After any app update run `tests/verbs.md` on each surface.

## Known limits (honest list)
- `device_bash` runs in a Linux VM beside the Mac, so `/check full` needs the small launchd watcher (`health.sh`) to report real disk, battery and backup state. Without it, `/check` says UNKNOWN rather than guessing.
- Verb names must not collide with the host app's built-in slash commands (`/status` does on the desktop app, `/skills` does in the cloud agent, so the kit uses `/sitrep`, and `/skills` also answers to `/verbs`); and in the cloud agent the slash is required — a bare `inbox` is read as "my email inbox".
- Skills do not run code when saved; `/kit-setup` is a verb you type once.
- Whether a cloud agent (Claude app routines) triggers `/inbox` by name is unverified; the kit's routine prompts carry the read step explicitly.

Licence: MIT. Issues and pull requests welcome.

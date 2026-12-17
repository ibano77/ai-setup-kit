# What the kit does to your Mac

- **Creates folders** inside the one projects folder you choose (mailboxes, logs, archive). It never deletes or renames your folders.
- **Writes text files**: notes, logs, filled skills. Plain text you can open and read.
- **Optionally installs one small background job** (the watcher) that writes a health file every 10 minutes. You paste the install line yourself; the uninstall line is shown next to it.
- **Changes no system settings by itself.** Every permission is a prompt you answer.

## Glossary
- **Agent**: an AI app that can act (open files, click), not only chat.
- **Grant**: your permission for the agent to use one folder, app or website.
- **Computer use**: the agent seeing your screen and clicking; off unless you turn it on.
- **Skill**: a saved instruction sheet the agent follows when you type a word such as `/check`.
- **Scheduled task**: something the agent does at a set time.
- **Watcher / LaunchAgent**: a small macOS background job that runs on a timer.
- **Full Disk Access (FDA)**: a macOS permission that lets an app read everything. The kit never asks you to give it to a shell.
- **Role code**: initials used in files instead of people's names.
- **Channel** (also **lane**): one chat or project per area of your work, with its own mailbox folder. The **hub** is the channel that runs the weekly review; the hub's **sweep** is its regular pass over every channel's mailbox.
- **POSTOFFICE / BRIDGE**: the kit's two mailbox folders: POSTOFFICE on this Mac, BRIDGE in your cloud drive for agents and people who cannot see this Mac.
- **Cloud agent**: a Claude assistant that runs only in the cloud (for example scheduled routines) and cannot see this Mac.
- **GO / picker**: a GO is your explicit yes to one listed item; a picker is the set of clickable choices the agent offers you.
- **Setup values (`{{…}}`)**: placeholders in each skill that `/kit-setup` fills with your answers; a skill that still shows `{{…}}` is not filled yet.

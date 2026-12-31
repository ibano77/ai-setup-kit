# What the kit does to your Mac · kit v3 (28 Dec 2026)
*[Italiano](README.it.md)*

Other pages here: [for the person who helps](for-your-helper.md) · [switching it off](switch-off.md)

**The [Quick start](../QUICKSTART.md) changes almost nothing.** You paste text into your Claude account and make one test folder yourself.

**The [full setup](../setup-kit/runbook/runbook.md) also:**
- **Creates folders** inside the one projects folder you choose (mailboxes and logs). After a separate yes, one more in your cloud drive. It never deletes or renames your folders.
- **Writes text files**: notes, logs, commands filled in with your answers. You can open and read them all.
- **Installs one small background job, only if you want it** (the watcher). It writes a health file every 10 minutes while the Mac is awake. You paste the install line yourself; it adds `~/.claude-kit` and `~/Library/LaunchAgents/com.claude-kit.health.plist`. The line that removes it is next to it.
- **Changes no Mac settings by itself.** You give permissions for folders, apps and macOS. In Auto, other steps can run without asking: **choose Manual**.

**What leaves the Mac:** every file Claude opens is processed on Anthropic's servers. "Local only" in this kit means only "never copied to the shared cloud folder".

## Words in the Quick start
- **Core rules**: the one page of rules you paste, so that Claude reads them in every chat.
- **Manual / Auto**: how often Claude asks. In Manual it asks before new tools and new sites. In Auto it does not ask before each step.
- **Cowork**: the part of the Claude app that works with folders on your Mac.
- **Computer use**: the agent sees your screen and clicks. On some accounts it is already on: check it.
- **Training**: the vendor using your chats to improve its models. A switch in Settings › Privacy.

## Words in the full setup
- **Agent**: an AI app that can act (open files, click), not only chat.
- **Grant**: your permission for the agent to use one folder, app or website.
- **Skill**: a saved instruction sheet for one job. You start it by typing a word such as `/check`.
- **Setup values (`{{…}}`)**: blanks in a skill that `/kit-setup` fills with your answers. If you still see `{{…}}` in the block "Setup values", the skill is not filled yet.
- **Scheduled task**: something the agent does at a set time.
- **Watcher**: the small background job described above. macOS calls it a LaunchAgent.
- **Full Disk Access**: a macOS permission that lets an app read, change and delete files across the Mac, other accounts' included (from macOS 27.3 it can be limited to some folders). The kit never asks for it.
- **Role code**: initials used in files instead of a person's name.
- **Channel**: one chat about one subject, with its own mailbox folder. The **hub** is the channel that does the weekly review.
- **POSTOFFICE / BRIDGE**: the two mailbox folders. POSTOFFICE is on this Mac; BRIDGE is in your cloud drive, for people and agents who don't use this Mac.
- **Cloud agent**: a Claude assistant that runs in the cloud. It reaches your Mac only through folders you connected, and only while the Mac is awake and the desktop app is open. Your connectors and the files in your Claude account it can reach without them.
- **GO**: your clear yes to one listed item.

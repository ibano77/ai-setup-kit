# Switching it off · kit v3 (28 Dec 2026)
*[Italiano](switch-off.it.md)*

**NOW:**
1. **Press Esc**: it stops Claude moving your mouse.
2. **Press Stop in the chat, then Cmd+Q.**
3. Does Claude work in Chrome too? Click on Chrome and **press Cmd+Q there too**: the extension goes on with the app closed.

The app does not react? Press Option+Cmd+Esc, choose Claude, click Force Quit.

**THEN: stop what runs without your Mac.** Quitting the app does not stop it. In a browser:
1. Open [claude.ai](https://claude.ai) and press Stop in every chat that is still working.
2. Open [claude.ai/scheduled-task](https://claude.ai/scheduled-task) and pause every task. Is one running now? Open it and press Stop there.

Done? Take a breath. The rest can wait a few minutes.

**Something already happened?**
- A file is gone: look in the Trash, then in the folders `_to_delete` and `00 ARCHIVE`, then in your backup. Do not empty the Trash.
- A password or code ended up in a chat: change it now, on that service's own site.
- A message went out: tell the person who got it.

Nobody needs your password to help you. Alone with it? Give this page to [someone you trust](for-your-helper.md).

## The five steps
Do only the ones you want. Try step 1 once on a quiet day.
Menu paths: vendor help pages read 24 Dec 2026, not seen on a screen; keys from memory. If your screen differs, press nothing and ask your helper.

### 1. Pause
Do NOW and THEN at the top of this page. Three things to know:
- Without Stop, work goes on: in the cloud even with the app closed, or on your Mac when the app opens again.
- Pause the tasks, do not delete them. In the app they are under Scheduled (sidebar or Explore).
- Closing the window is not enough: Cmd+Q.

*To undo:* open the app and resume the tasks.

### 2. Let it only advise
Tell Claude, **in each chat you use**: "From now on, for <area>, only advise: take no action, even if I ask for one in passing (level L0)." For all chats, write the same line in your Claude instructions too. Scheduled tasks do not hear it: pause them. More: [rules, section 6](../setup-kit/rules/CLAUDE_RULES.md).

*To undo:* raise the level again; that is a change to the rules (section 5).

### 3. Take away its access
- **Folders**: in Settings, look for Trusted folders and remove them all.
- **Mail, calendar, drive**: open [your connectors](https://claude.ai/customize/connectors/yours) (in the app: Customize › Connectors, or Plugins, or Explore). Open each one you added and choose **Disconnect**. They belong to your account, not to this Mac, so this stops cloud work too.
- **Computer use**: Settings › Capabilities (or › System), off.
- **Chrome**: remove the Claude extension, if you added it. It works even with the app closed.
- **The Mac itself**: System Settings › Privacy & Security. **Switch Claude off in every list where you see it**: Full Disk Access, Files & Folders, Accessibility, Screen & System Audio Recording, Automation and, from macOS 27.3, System & App Protection Override.

*To undo:* give each one again.

### 4. Remove the watcher
Only if you installed it (step 9 of the full setup). This line stops the small background job and deletes the files it installed, nothing else. Open Terminal (Applications › Utilities), paste it, press Return:
```
launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit
```
"Directory not empty" and "No such process" are harmless. Then open System Settings › Privacy & Security › Files & Folders: **if you see zsh or health.sh there, switch it off.** The line above does not take that permission back.

*To undo:* do step 9 again.

### 5. Remove everything
1. Do steps 1, 3 and 4. Removing the app alone does not stop cloud tasks or disconnect anything.
2. **Remove the kit's skills** where you uploaded them: Plugins (or Explore, or Customize › Skills), open each one, then ··· › Delete (or Remove). **Remove the rules you pasted**: Settings › Your Claude › Instructions, and Settings › Cowork if you pasted them there too. Both belong to your account, not to this Mac.
3. Move your own files out of the projects folder. Then move that folder to the Trash yourself, and the `BRIDGE` folder in your cloud drive, if you made one. **Other people use that folder? Tell them first**: their files go to the Trash with it.
4. Move the Claude app to the Trash.
5. Became administrator for an earlier version of the kit? Do [step 13](../setup-kit/runbook/runbook.md) of the full setup.

*To undo:* start again from the [Quick start](../QUICKSTART.md).

The kit never deletes anything for you: the steps that remove files are yours.

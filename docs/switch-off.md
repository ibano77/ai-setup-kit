# Switching it off (v0, 2026-11-26)
You can pause or remove the agent at any time, in minutes, without help. Try step 1 once during setup so you know it works.

| Step | What | How | Undo |
|---|---|---|---|
| 1 | **Pause** | In the app, open Scheduled (menu name unverified) and pause every task (pause, not delete); stop any task that is running; then quit the app. Quitting alone is not enough: tasks that run in the cloud keep going, and keep using your connectors, while the app is closed. | Resume the tasks; open the app. |
| 2 | **Back to advisor (L0)** | Tell the agent "L0 for <area>", or edit the level in your local rules file (`CLAUDE_RULES.md` section 6). | Raise the level again later (a rule change, section 5). |
| 3 | **Remove access** | In the app's settings, remove the folder grants and disconnect the connectors you added; switch computer use off. Connectors belong to your account, not to this Mac: disconnecting them stops cloud work too. Also check System Settings › Privacy & Security (Accessibility, Screen Recording; path unverified) and switch the app off there. | Grant them again. |
| 4 | **Remove the watcher** | Run the uninstall line printed in runbook step 9: `launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit`. A "Directory not empty" message is harmless. | Reinstall from step 9. |
| 5 | **Remove everything** | Do steps 1 and 3 first: uninstalling the app does not stop cloud tasks or disconnect connectors. Then uninstall the app; move the projects folder to the Trash yourself; remove admin rights from the account if you added them. | Start the runbook again. |

The kit never deletes anything for you: steps that remove files are yours to do.

# The full setup, step by step · kit v3 (28 Dec 2026)
*[Italiano](runbook.it.md)*

**Do the [Quick start](../../QUICKSTART.md) first.** For many people it is enough. This page is for later, or never: it adds a projects folder and the kit's commands. About two hours (a guess, not timed). **You can stop after any step**: see [Stopping halfway](#stopping-halfway).

Menu paths: vendor help pages read 24 Dec 2026, not seen on a screen. If your screen differs, send the agent a picture of that menu only, with nothing private in it.
A word you do not know? See the [glossary](../../docs/README.md).

## Before you start

### 0. Check that this is for you
- **A Mac, with macOS 13 or later** (Apple menu › About This Mac). Windows: stop at the Quick start.
- **A paid Claude plan** (Pro, Max, Ultra, Team or Enterprise). Free cannot open a folder: stay with the Quick start.
- **Your Mac, or a yes from its owner.** An office or family Mac that someone else runs: stop, and give them [the page for helpers](../../docs/for-your-helper.md).
- **Free disk space**: we found no figure for the app. Disk almost full? Do not delete files in a hurry.
- **Question zero** of the [questionnaire](../questionnaire/questionnaire.md) answered (two minutes). Leave the rest.

### 1. Find out which account you have
Open Apple menu › System Settings › Users & Groups. **Only look.** Under each name there is a word: Admin (or Administrator) or Standard.

| What you see | What you do |
|---|---|
| Several people use this Mac under one account | **Stop.** Make your own macOS account first ([step by step](../../docs/for-your-helper.md#a-second-login-on-the-mac)), or ask the owner |
| Yours says Standard, and someone else has the administrator password | **Stop.** Ask that person first. Only they type it, beside you; never by message |
| Yours says Standard, and you have that password yourself | Go on, in this account |
| Yours says Admin, and only you use it | Go on. Later, think about a Standard account for every day |

**You type every password yourself.** The agent never does, and never needs one.

### 2. Check that the rules are in
The [core rules](../rules/CORE_always-on.md) are the text you pasted in the Quick start. **Not pasted, or not tested? Do Quick start steps 3 and 4 now, before you give Claude any folder.** The [full rules](../rules/CLAUDE_RULES.md) can wait.

## Set up (in your everyday account)

### 3. Stay in your everyday account
**Do not become administrator for this setup.** Do everything in the account you use every day, even if it says Standard. If the Mac asks for an administrator's name and password, the administrator types them, once, after reading what they are for. We have not tested this setup on a Standard account. If a step does not work, stop there and note it. Do not switch to an administrator account to get past it.

### 4. Check the app's switches
Step 2 of the [Quick start](../../QUICKSTART.md) set the first two. Look at them again.
- **4a** Settings › Privacy › Help improve our AI models: **off**, if your answer to Q0c was "no".
- **4b** Under the message box: **Manual**. In Auto, Claude does not ask before each step. Choose Manual again in every new chat.
- **4c** New: Settings › Capabilities, switch on "Create and edit files" (or "Code execution and file creation"). The kit's commands need it.

### 5. Make one folder and give Claude only that
> **What leaves your Mac.** Every file Claude opens is processed on Anthropic's servers. **Start with copies.** Data about clients, patients, pupils, citizens or members, also when you are a volunteer: **keep it out**, first names too. Being the owner, or a professional yourself, is not enough to change that: first a written answer from a privacy adviser or a lawyer other than yourself, and in an office, school or club also a yes from whoever runs it. The client's yes alone is not enough. A friend's or relative's data: ask them. "Local only" in this kit means only "never copied to the shared cloud folder".

- **5a** In Finder, open Documents and make a new folder: `00 - CLAUDE PROJECTS`. If iCloud copies your Documents, it copies this folder too. Don't want that? Make it in your home folder instead (Finder menu Go › Home).
- **5b** Get the kit: on [its GitHub page](https://github.com/ibano77/ai-setup-kit) click **Code › Download ZIP**. In Downloads, double-click the ZIP if you don't see a folder yet. Move the kit folder into `00 - CLAUDE PROJECTS`. · You should see it there.
- **5c** Start a new chat and **choose Manual under the message box**. No word Manual there? **Stop: do not add a folder.**
- **5d** Choose **Cowork** (the part that works with folders), then Project or folder › **Add folder**. **Pick only `00 - CLAUDE PROJECTS`. Never Documents, Desktop or your home folder.** No Cowork button? Ask: "Work in my folder 00 - CLAUDE PROJECTS", and approve that folder only.
- **5e** Look in Settings under Trusted folders, or ask "Which folders can you open?" · You should see that folder, and maybe the test folder from the Quick start. Anything wider: remove it ([switch-off, step 3](../../docs/switch-off.md)) and repeat 5c.

**If the app ever asks to allow deleting, do not press Allow**: one Allow covers the whole folder for the rest of the session.

### 6. Computer use: still off?
It lets Claude see your screen, click and type. This setup does not need it. Settings › Capabilities (or › System) › computer use: **off**.

### 7. Add the setup command
- **7a** In the app's sidebar open Plugins (or Explore, or Customize › Skills).
- **7b** Click Add › **Upload skill**. If you only see Upload plugin, use that. Under Customize › Skills there may be a **+** instead: + › Create skill › Upload a skill.
- **7c** **Upload only `kit-setup.zip`**, from the kit's `ready-to-upload` folder. Not the whole kit, not the `skills` folder. · You should see `kit-setup` in the list.
- **7d** Switch it on.
- **7e** Go back to the chat from step 5 (gone? make a new one as in 5c and 5d). **Check that it says Manual**, type `/kit-setup` and send. In a chat without the folder it cannot work.
- **7f** It asks if the rules passed the test and if the chat says Manual: answer truthfully. Then come four questions. For how you want to do this, choose **(1a) use the defaults**. Read the folder names it proposes; if yours is somewhere else, say where. Then say yes. · You should see a short report: folders made, and where the other commands are.

*No `kit-setup.zip`?* In Finder open the kit's `skills` folder, Control-click **only `kit-setup`** › Compress, and upload that file.

### 8. Add the other commands
- **8a** In Finder, open `00 - CLAUDE PROJECTS`, then `POSTOFFICE/_KIT/filled`. · You should see ZIP files.
- **8b** **Upload only `check.zip`, `sitrep.zip` and `skills.zip`**, one at a time, as in 7b, and switch each one on. The other four can wait.
- **8c** An older copy of the same command in the list? Remove the old one. Keep `kit-setup`.
- **8d** The core rules are already in (step 2): **do not paste them a second time**.
- **8e** **Test the rules again.** In a new chat, choose Manual and ask "What may you never do?" · You should see the Never list. Wrong answer? Check that the rules were saved and try another new chat. Still wrong: stop here. A right answer proves that the rules are loaded, not that they are always obeyed.

### 9. Optional: the watcher
**Skip it: you lose nothing you need.** The watcher is a small background job. Every 10 minutes it writes one file about the Mac's health (disk, memory, backups). It deletes nothing and sends nothing.
- **9a** Ask `/kit-setup` for it. It shows two lines. The one that starts with `mkdir` installs: it copies two files and starts the job. The one that starts with `launchctl bootout` removes it.
- **9b** Open Terminal (Applications › Utilities). Installed it before? Paste the `launchctl bootout` line first. Then paste **only the `mkdir` line** and press Return. · You should see OK three times. FAILED? Stop, and download the kit again. Within 10 minutes you should see the file `POSTOFFICE/_HEALTH/health.json`, with the time of now.

To remove it later: [switch-off, step 4](../../docs/switch-off.md).

### 10. Try the commands
Type `/skills`, then `/sitrep`. · You should see the list of commands, then a table of open work (it may be empty). All lines: [tests/verbs.md](../../tests/verbs.md).

### 11. Run `/check`
You should see a one-line verdict. Without the watcher, some items say "unknown". That is right. Ask Claude to add the verdict to `000_ACTIVITY_LOG.txt`.

## Close the setup (same day)

### 12. Take back what you no longer need
Computer use off, if a step turned it on. Remove every folder except `00 - CLAUDE PROJECTS`.

### 13. Undo administrator rights from an earlier kit
**Only if you became administrator because an earlier version of this kit said so.** This version does not ask for it. If yours is the only administrator account on this Mac, skip this step. Otherwise do this today:
- **13a** Log in to the other administrator account (or ask the person who runs it). A Mac needs at least one.
- **13b** System Settings › Users & Groups › info button beside **your everyday name**: turn off **Allow this user to administer this computer**.
- **13c** Restart. · You should see Standard under your everyday name.

### 14. Remove permissions given from another account
**Only if you also opened Claude in an account that is not your everyday one.** In that account, open System Settings › Privacy & Security and switch Claude off in every list. Screen recording and Full Disk Access count for the whole Mac, not for one account.

### 15. Write it down
Ask Claude to add one line to `000_ACTIVITY_LOG.txt`: the date, this Mac, what you allowed.

## Stopping halfway
- Did step 5? Remove the folder ([switch-off, step 3](../../docs/switch-off.md)), or keep it with nothing private in it.
- An earlier kit made you administrator? Do step 13 before you stop.
- Everything else can wait as it is. Start again from the step where you stopped.

## If something goes wrong
- **A menu is not where this page says**: press nothing; send the agent a picture of that menu only. No agent yet? Show this page to [the person who helps you](../../docs/for-your-helper.md).
- **Claude does something you do not want**: press Stop, then follow [switch-off](../../docs/switch-off.md) from the top.
- **Undo everything**: [switch-off, step 5](../../docs/switch-off.md). The kit never deletes anything for you.

## Extras (skip them)
**Browser.** Sign-ins stay on this computer, in your Chrome or in the app's own browser, which keeps you signed in for later tasks. By the kit's rule the agent works only in tabs it opened; in the Chrome side panel it also sees the page you are on. You type two-factor codes yourself.

**Scheduled tasks.** Tasks Claude creates start in Auto: **open each one and choose Manual before its first run.** Manual is not enough if the task moves to the cloud, which the app can do by itself: it can then change files in its folder without asking. Give it no folder, or a small one with copies.

**External drive.** If your files are on one, run `/check` after every restart. The watcher does not look at drives yet.

**Archiving a chat.** First rename it "<NAME> - archive <YYYY-MM-DD>". To find it: Your library › filter icon › Status › Archived, or search for "archive".

**Wakes on call** (one chat starts a task in another). Not in this kit yet. **Do not make one.**

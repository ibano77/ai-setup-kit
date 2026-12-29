---
name: kit-setup
description: "Use when the user types /kit-setup (or asks to install, configure or re-run the AI Setup Kit skills): check that the core rules and Manual mode are in place, ask four safety questions, offer the defaults or all the questions, create the kit's message folders after a yes, fill the kit skills with the answers and hand them back as ZIP files for the user to upload."
---
# /kit-setup: set up the kit on this Mac and account (kit v3, 28 Dec 2026)
> Kit rules: this skill needs the core rules (Quick start, step 3) in place first. Until you have checked that, act at L1: ask before every action that writes or changes something.

Run it once; run it again when a Mac, a folder or a channel name changes. A second run shows the saved values and asks only what the user wants to change. It needs a chat linked to the Mac and the unzipped kit folder. Use plain words: a **channel** is one chat about one subject, with its own folder; explain any other kit word in ten words or less the first time.

*Menu paths: vendor help pages read 24 Dec 2026, not seen on a screen. If your screen differs, send the agent a picture of that menu only, with no names or messages in it.*

## What it makes
1. On the Mac, in `<PROJECTS_ROOT>/<POSTOFFICE>/`: per channel `<CHANNEL>/IN/`, `<CHANNEL>/DONE/` and `<CHANNEL>/000_ACTIVITY_LOG.txt`; then `_BROADCAST/`, `_HEALTH/`, `_BRIDGE-COPIES/`, `_KIT/`, `000_README.md`, `000_ACTIVITY_LOG.txt`.
2. In `_KIT/`: `kit-setup.json` (the answers), `channels.md` (the channel table that the skills read), `devices.md` (your Macs), `notes.md` (the hub's notes, unless Q10 names another file). No secrets, no list that links codes to people. Your macOS user name is in there (Q7).
3. In `_KIT/filled/`: the seven kit skills (`check`, `sitrep`, `skills`, `inbox`, `dis`, `merge`, `relink`) filled with the answers, each also as `<name>.zip`. The user uploads them; a kit skill cannot install another skill.
4. Only after a separate yes: `<cloud drive>/<BRIDGE>/` with `TO-<CODE>/` per code, `DONE/` and `000_README.md`.
5. Only if chosen: the health watcher; the user installs it with one line.

## Questions
Options to click, recommended first, **at most four per round**. The questions and defaults are those of `setup-kit/questionnaire/questionnaire.md`. Never ask for a password, account number, address or amount, and never save one that appears in an answer.

### Round 1: before anything is made
First call get_device_info. **No Mac linked:** say "The folder part of this kit is for a Mac linked to this chat. On other computers, Quick start steps 1 to 4 are all you need", and stop. If the user pastes the note from question zero, use it and ask only what is missing.

**Then this, before any folder is asked for or made:** "Are the core rules in your instructions, and did the test in the Quick start, step 4, pass? And does it say Manual under the message box of this chat?" (1a) Yes to both (1b) No, or not sure
- Rules missing or not tested → do Procedure, step 1, and stop there.
- Not Manual → "Choose Manual under the message box, here and in every new chat." The word is not there → **stop: no folder.**

Then the four questions:
- **How do you want to do this?** (1a) Use the defaults: one channel, no partners, no cloud folder, no watcher (1b) Ask me everything
- **Is this Mac yours to change?** (1a) Yes (1b) No, or not sure → **stop.** "Ask the owner first (family, office) and give them `docs/for-your-helper.md`." Go on only when the user says the owner agreed.
- **Do other people use it?** (1a) No (1b) Yes, each with their own macOS account (1c) Yes, all in one account → **stop.** "Everyone in this account could open these files. Make your own macOS account first, or ask the owner to."
- **Everything I open is processed on the vendor's servers. Will I see other people's data (clients, patients, pupils, donors)?** (1a) No (1b) Yes → say: "Data about clients, patients, pupils, citizens or members, also when you are a volunteer: keep it out, first names too. Being the owner, or a professional yourself, is not enough to change that: first a written answer from a privacy adviser or a lawyer other than yourself, and in an office, school or club also a yes from whoever runs it. The client's yes alone is not enough. A friend's or relative's data: ask them. Start with copies of files that hold none." Then ask: (1a) *That data stays out of this folder* (1b) *Stop here*. **Make no folder before (1a).**

**Defaults chosen:** ask nothing more. Take the defaults below, with the folder and naming rules of Q5, Q8 and Q12. Show them in one short table with the line beside Q7, and ask for one yes to create exactly those folders. Then go to Procedure, step 2.

### Round 2: you (from here, only for "ask me everything")
- Q1 A short code to use instead of your name in files and logs? [your initials; `ME` if not known]
- Q2 Other people whose Claude swaps files with yours? Codes only; not clients or colleagues without such a setup. [none]
- Q3 A cloud-only agent that runs tasks for you? Its name. [none]
- Q4 Time zone? [from current_time; confirm it]

### Round 3: places
- Q5 The projects folder on this Mac? [`~/Documents/00 - CLAUDE PROJECTS`] It is the one folder Claude may open. **If a projects folder is already granted in this chat, that folder is Q5, wherever it is; do not propose another one.** If it is not granted yet, ask for **that folder only** (one device_request_folder_access). All of Documents, the Desktop or the home folder does not count as one: say so and suggest removing that grant.
- Q6 Names of the two message folders? [`POSTOFFICE`, `BRIDGE`]
- Q7 Your Macs, as name = macOS user (e.g. `desk = alice, laptop = alice2`)? [this Mac, from get_device_info] Say beside it, with the defaults too: "The macOS user name is often your real name. It is saved in `_KIT/` and in the commands you upload to your Claude account. Say 'code' to save your code instead: `/check` then cannot confirm the user."
- Q8 Where is the kit folder now? [look for `setup-kit/rules/CORE_always-on.md` inside Q5; ask if it is not there. Without it, stop: the skills cannot be filled]

### Round 4: channels
- Q9 Main chat, the "hub", that gets the weekly review? [this chat]
- Q10 The hub's notes file? [`<POSTOFFICE>/_KIT/notes.md`]
- Q11 The chat for open questions? [same as the hub]
- Q12 Channels to create, and which are private? [one channel, `MAIN`] Say beside it: "The names become folder names. **Never a client's name: use a code such as C01.**" **If a name looks like a person or a company, ask for a code before making the folder.** Private = never copied to the cloud folder and never put in memory by the kit. Say also: "What I open there is still processed on the vendor's servers, and iCloud may copy it if it syncs your Documents."

### Round 5: extras
- Q13 A cloud folder shared with the people in Q2? [none] Say beside it: "**No client data in a shared cloud folder.**"
- Q14 Install the watcher, a small background job that checks the Mac's health every 10 minutes? (1a) Later (1b) Yes [later; it stays off unless the user picks yes]

Q15 (language) and Q16 (place) of the core rules belong to Procedure, step 1. **Skip them if the core is already pasted** (this chat's instructions contain "You follow the AI Setup Kit rules" or "Segui le regole dell'AI Setup Kit", or the user says so).

## Procedure
0. If `_KIT/kit-setup.json` exists, show its values and ask only the rounds the user wants to change. Repeat the question on other people's data. If the user only wants the watcher, go to step 7.
1. **Core rules (only if they are not in place).** Make no folder and ask for none.
   a. Ask Q15: which language, one only? (1a) English (1b) Italiano [the language of this chat]. Q16: where? (1a) The app's instructions: every chat (1b) The hub project's instructions: that project only.
   b. **The user pastes the text; never paste it yourself** (a settings change, rules section 2). It is the kit file `setup-kit/rules/CORE_always-on.md` or `CORE_always-on.it.md`, whole. Follow rules section 7: if you can open the settings page in the user's own app or browser, read the label live and write "paste into X, expect Y". If not, give this path: Settings › Your Claude › Instructions (older layout: Settings › Account › Instructions for Claude). If the message box shows Chat and Cowork: also Settings › Cowork › Global instructions › Edit. For one project: open it › Set project instructions › Save instructions.
   c. Then stop: "Open a new chat, choose Manual, ask the test questions of the Quick start, step 4. If they pass, type `/kit-setup` there." A good answer shows that the rules are loaded, not that they are a lock.
2. **Folders.** Show the full list of folders to create and wait for the yes. Create them with `mkdir -p` in the granted folder as this session sees it (often `$HOME/mnt/<granted folder>/`; look, do not assume). Never delete or rename. An existing folder is reused; say so. Write `000_README.md` from `templates/POSTOFFICE_000_README.md` (Q8). Add one line to each `000_ACTIVITY_LOG.txt`.
3. **Cloud folder.** Only if Q2, Q3 or Q13 is not "none" and a cloud-drive connector is present (two connectors: ask which). Name the drive, the folders and who can read them, and wait for a separate yes. Its `000_README.md` comes from `templates/BRIDGE_000_README.md`. No yes or no connector: set BRIDGE to `none`; everything works on the Mac alone.
4. **Fill the skills.** For each of the seven, read `skills/<name>/SKILL.md` from the kit folder and replace every `{{NAME}}` in the file with the answer (`none` where there is none). **HUB_NOTES is never `none`**: if the user named no file at Q10, write `<POSTOFFICE>/_KIT/notes.md` there and create that file with the line `# Hub notes`. Change nothing else. Write `_KIT/filled/<name>/SKILL.md`, then make the ZIP with the folder at its top: `cd _KIT/filled && python3 -m zipfile -c <name>.zip <name>/`. Check that no `{{` is left.
5. **Write the two lists:** `_KIT/devices.md`, and `_KIT/channels.md` in this form:
   ```
   | Channel | Chat title in the sidebar | Mailbox on this Mac | Cloud route |
   |---|---|---|---|
   | MAIN (hub, open questions) | <title> | POSTOFFICE/MAIN/IN | none |
   | C01 (private) | (private) | POSTOFFICE/C01/IN | none, never |
   | <CLOUD_AGENT> | cloud agent | none | BRIDGE/TO-<CLOUD_AGENT> |
   | <PARTNER_CODE> | partner's Claude | none | <PARTNER_SHARED_DRIVE>/BRIDGE/TO-<PARTNER_CODE> |
   ```
   Only the rows that exist, with the folder names from Q6. A private channel appears by its code alone.
6. **Save** `_KIT/kit-setup.json`: the answers and the language and place of the core rules. Show once the table "Where each rule lives" in `setup-kit/rules/edition_claude.md`.
7. **Watcher (only if Q14 = yes).** Say first that skipping it costs nothing: `/check` then answers UNKNOWN for disk, power and backups. Claude's shell does not run on the Mac itself, so the user installs it.
   a. Say in one line what the block does: "it checks that the two files are the kit's own, then installs a small background job that writes a health file every 10 minutes; it changes nothing else". Say that macOS may ask once whether the job may use Documents: allowing it may also cover other zsh background jobs (unverified), and Full Disk Access is not needed.
   b. Show ONE block for the user to paste in Terminal. Replace `<KIT FOLDER>` and `<POSTOFFICE>` with the Mac's own full paths (`/Users/<user>/…`), never the path this session sees, inside the quotes; leave neither placeholder in. In the `<POSTOFFICE>` path write each `&` as `\&amp;`. **If one of the two paths holds `"`, `$`, `` ` ``, `!`, `|`, `\`, `<` or `>`, show no block**: say that this folder name does not work with the watcher. Never change the two long numbers. Claude does not type into Terminal.
      ```
      mkdir -p ~/.claude-kit ~/Library/LaunchAgents && cd "<KIT FOLDER>/watcher" && printf '%s  %s\n' b3d73cf09fbc3cacd27e233043730c7037788984a3c6fa423537d3f82930f476 health.sh 004a0a7990846c34f94c7cf1e2c6eb7c5ae215a0917529332482d3e29d91e733 health-watcher.plist | shasum -a 256 -c - && cp health.sh ~/.claude-kit/ && chmod +x ~/.claude-kit/health.sh && sed -e "/^<plist/,\$s|__HOME__|$HOME|g" -e "/^<plist/,\$s|__POSTOFFICE__|<POSTOFFICE>|g" health-watcher.plist > ~/Library/LaunchAgents/com.claude-kit.health.plist && plutil -lint ~/Library/LaunchAgents/com.claude-kit.health.plist && launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.claude-kit.health.plist
      ```
      Say: "You should see OK three times. FAILED? Stop: the files were changed. Download the kit again."
      Right below it, the line that removes the job (the same as in `docs/switch-off.md`, step 4):
      ```
      launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit
      ```
      It removes only the watcher's own files; a "Directory not empty" message is harmless. If the watcher was installed before, the user runs this line first; otherwise the install can stop with "Bootstrap failed" and the old job keeps running.
   c. Look for `_HEALTH/health.json` for 60 seconds. **Report PASS only if its `written_at` is later than the moment you showed the block and its `schema` is `kit-health-4`.** An older file, or none, means "not yet: look at `~/.claude-kit/health.err` and at System Settings › Privacy & Security › Files & Folders".
8. **Report**, one line each: folders made · where the ZIPs are (a link to `_KIT/filled/`) · core rules · watcher · cloud folder or "this Mac only" · private channels by code · how to run it again. Then how to upload: Plugins (or Explore, or Customize › Skills) › Add › **Upload skill**; if only Upload plugin shows, use that. Then switch the skill on. Remove any unfilled copy of the same skill first. ONE picker:
   - (1a) *I'll upload `check`, `sitrep` and `skills` now* (recommended with the defaults: these three are enough)
   - (1b) *I'll upload all seven* (recommended with several channels)
   - (1c) *Something else*
   After the upload: open a new chat, type `/skills`, then `/check`.

## Rules
- Codes and paths only: no passwords, account numbers, addresses, amounts or people's names in any file it writes. The one exception is the user's own macOS user name (Q7).
- Never delete or rename an existing folder. On a second run, never overwrite a filled skill or a table the user has edited: list what would change and ask first.
- Private channels never get a BRIDGE folder.
- The answers live in `_KIT/` and in the filled skills, outside the kit folder. Never put them in a public copy of the kit.

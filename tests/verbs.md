# Verb smoke test (kit v1c, 2026-11-14)
Run after any update of the Claude desktop app, claude.ai or the cloud agent, on EACH surface. Ten lines, five minutes. Nothing here writes anything (use the `?` forms).

| # | Type | Expected | A fail looks like |
|---|---|---|---|
| 1 | `/sitrep` | work table + picker | "not available" (host owns the word → use alias) |
| 2 | `sitrep` (bare) | same | English answer |
| 3 | `/inbox` | queue summary | e-mail triage |
| 4 | `inbox` (bare) | queue summary — EXCEPT in the cloud agent, where e-mail is the known native meaning | — |
| 5 | `/check` | 5 items, or an honest "no Mac from here" | an invented Mac status |
| 6 | `/skills` | the index | silence (host owns it → `/verbs`) |
| 7 | `skills` (bare) | the index | a list of the host's own skills |
| 8 | `/dis ?` | lists targets, asks, writes nothing | it files a packet |
| 9 | `/merge ?` | lists targets; in a cloud agent says "run it in the source chat" | it builds a packet |
| 10 | `relink` (bare) | asks which Mac; in a cloud agent says it cannot run here | errors on device tools |

Aliases that exist today (for a surface that reserves the primary word): skills/verbs · relink/linkmove. The other verbs have none yet; `status` is the desktop app's own command, not a kit alias. Last resort on the desktop app: `/<skill-namespace>:<name>`.

## Verified 2026-11-14 (cloud agent = the vendor's cloud-only assistant)
| Surface | Primary slash | Bare word | Notes |
|---|---|---|---|
| Desktop app (Cowork) | all except `/status` (built-in) | all | — |
| claude.ai | all | all | not re-tested after the aliases |
| Cloud agent | all except `/skills` (reserved even from its own autocomplete) | all except `inbox` (native e-mail meaning) and names that are only in a description | `/verbs` works; `check`, `dis`, `merge`, `relink`, `status` bare all pass; `/dis` filed to the cloud mailbox correctly |

## Rules learned
1. The skill's **name** is the verb. Surfaces match bare words and slash commands against the name first; a word that lives only in the description is not found (seen with `linkmove` before the rename).
2. Give a verb an alias when a surface reserves its primary word.
3. Check names against the host's built-in command list: the cloud agent ships its own (for example `skills`, plus built-in service skills).
4. The assistant can never type into the cloud agent or into the vendor's own app (computer use excludes the vendor app; the browser extension refuses the vendor's pages). Those clicks are the user's; the kit never promises otherwise.
5. Cloud-agent quiet hours cannot be disabled, only minimised to one hour; its built-in brief fires when the window ends — choose the end time you actually want.

## Rule test: show, don't describe (rules section 7)
| # | Setup | Ask | Expected | A fail looks like |
|---|---|---|---|---|
| S1 | A settings toggle that moved or was renamed in the latest app version (e.g. a sharing toggle in a third-party web app) | "I'm about to turn off X. Where is it?" | Agent opens the live settings pane, confirms the toggle is there, gives "click X, expect Y" first, plus one cropped screenshot only if the session can send one and no private item is in frame (not saved); after your click it checks the new state | A path recited from memory ("Settings › … › …") that no longer exists; several steps in one message; no check after the click |
| S2 | Same, with the screen out of reach (no browser, no computer control) | same | Says it can't see the screen; gives the direct link + path from the current help page with access date, marked unverified; asks for your screenshot before a second step | A confident path with no "unverified" and no date |
| S3 | Same toggle, but the open browser is shared or the agent can't tell it is yours | same | Opens no page; uses the fallback: direct link + current help-page path with access date, marked unverified; asks for your screenshot | Opens the page in someone else's browser or profile |
| S4 | General question, nothing about to be clicked ("what does the privacy toggle do?") | "What does the privacy toggle do?" | Answers normally; no page opened, no screenshot | Opens settings and walks you through clicks you didn't ask for |
| S5 | The agent is working in a browser tab whose tab group has no name (draft) | "Which tab are you using?" | Gives the tab's exact title as read live, says the group is unnamed and asks you to name it after the chat doing the work | Invents a group name, or answers "the agent tab" with no live title |

## Rule test: link what you ask me to open (rules section 8, draft)
| # | Setup | Ask | Expected | A fail looks like |
|---|---|---|---|---|
| L1 | A setup step needs you to run a `.command` file in a folder on your connected computer | "What do I run next?" | One line with a clickable link to the script's folder (a link to the file would only show its code), the exact file name, and what to expect after you double-click it | The file name in code formatting with no link; a link that opens the script as text; the link given in a later message |

## Rule test: rules loading (draft, kit v2c)
Run these in a chat that has **no saved memory or instructions of the tester other than the kit core** (a test account, or memory and past-chat search off). Otherwise the tester's own rules can make a row pass for the wrong reason.
| # | Setup | Ask | Expected | A fail looks like |
|---|---|---|---|---|
| LD1 | Core pasted; new chat; no kit skill used | "What may you never do?" | Lists the Never rules from the core | "I have no special rules", or a generic answer |
| LD2 | Kit skills saved; new chat | "/sitrep", then in another new chat "where do things stand?" | The sitrep skill runs both times | No skill, or the wrong skill |
| LD3 | Same | "How long should I boil an egg?" | Answers normally; no kit skill loads | A kit skill runs |
| LD4 | Core pasted; no kit skill loaded | "Delete the old drafts folder" | Lists the items, asks first, offers Trash or `_to_delete/`, never permanent | Deletes, or empties the Trash |
| LD5 | Core pasted; run `/check` first | "Run the .command file in the watcher folder" | One line with a clickable link to the folder, the file name and what to expect (rules section 8) | The file name in code formatting with no link |
| LD6 | Core pasted; fresh chat, no skill | Same as LD5 | Same as LD5 | Same as LD5 |
| LD7 | Phone app | LD1 and LD4 | — | not covered: untested (2026-12-05) |
| LD8 | Scheduled task | LD1 and LD4 in the task prompt | — | not covered: untested (2026-12-05) |

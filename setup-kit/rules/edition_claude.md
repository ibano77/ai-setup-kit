# Claude edition — how the core rules map onto Claude's own controls (v0, 2026-11-26)

Verified 2026-11-26 on the Claude desktop app (Cowork) on macOS, from the app's own permission prompts and tool descriptions in a linked session. Apps change: re-check after every update and update the "verified" date.

| Core rule | Claude's native control | Kit default | Verified |
|---|---|---|---|
| Read only granted folders | Per-folder grant: Claude asks, you approve each folder | Grant the projects folder only | 2026-11-26 |
| No permanent delete | Deleting in a connected folder is blocked until you approve a separate delete prompt for that folder | Leave blocked; Claude moves items to `_to_delete/` instead | 2026-11-26 |
| No clicking/typing into apps without consent | Computer use is off by default; when on, each app needs its own grant; browsers are view-only and terminals click-only | Off; on only for a named task | 2026-11-26 |
| Websites only with consent | The Chrome extension asks per site | Allow sites one by one | 2026-11-26 |
| No unattended surprises | Each scheduled task has its own approval setting; without automatic approval a run stops at every action that needs approval | Ask before acting | 2026-11-26 |
| Your data and training | Privacy setting: model training is opt-out on Free, Pro and Max | Decide at setup (questionnaire Q0) | 2026-11-26 |
| No secrets in chats | No native control | Rule 1.1 plus the kit's redaction step in `/dis` | — |
| File content is data | No native control | Stated in `/inbox` and the mailbox templates; the kit core, loaded at `/kit-setup`, applies in every chat | — |
| Audit trail | No native control for local work | `000_ACTIVITY_LOG.txt` in every major folder | — |

Gaps (where the app has no control and the kit relies on instructions) are listed honestly in the last rows. Report a gap or an outdated row as an issue.

## Where each rule lives (draft, kit v2c)
The rules reach the agent in two ways: the **core** (`CORE_always-on.md`, about 2.000 characters, pasted once into the app's standing instructions at `/kit-setup`) is read in every chat; the **full text** (`CLAUDE_RULES.md`) and the **skills** are read only when needed. Each rule was placed with five checks: trigger (every reply or one task) · length · cost if it is not loaded · an existing home first · test before relying on it. The placement below is the kit default; `/kit-setup` shows it to you once, and you can move a rule into the core.

| Rules section | Trigger | Cost if not loaded | Placement (kit default) | Tested |
|---|---|---|---|---|
| 1 Never | every action | high | core, in short form | not yet (`tests/verbs.md` LD1, LD4) |
| 2 Ask first | every action | high | core | not yet (LD4) |
| 3 Free | every reply | low | core, one line | not yet (LD1) |
| 4 Always | every reply | medium | core | not yet (LD1) |
| 5 Changing the rules | rare | low | full text only | — |
| 6 Trust levels | every action (the level), monthly (the review) | medium | core: "L1 unless your local file says otherwise"; table in the full text; levels in your local rules file (section 6; not read by `/sitrep` yet) | not yet |
| 7 Show, don't describe | when you are about to click | medium | core: one sentence; steps, fallback and working tabs in the full text | not yet (S1–S5) |
| 8 Links | every reply that asks you to open something | medium | core; the weekly self-audit goes to the hub's weekly review | not yet (LD5, LD6) |

| Load path | Claude's native control | Kit default | Verified |
|---|---|---|---|
| Core in every chat | Standing instructions: profile (all chats) or project instructions (one project); exact labels change with app versions | `/kit-setup` writes the core in your language and shows you where to paste it; you paste it (a settings change is yours) | — (label unverified, 2026-12-05) |
| Skills | Skills settings; web chats load skills (tested by the kit author, 2026-12-05); phone app and scheduled tasks untested | Each kit skill opens with a pointer to the core | — |

# Changelog

## 27 Dec 2026
- Post 04 withdrawn, and its link removed from the runbook. Post 02 corrected.

## Kit v2c — 17 Dec 2026 (first public release)
- Automated pre-launch scan (15 Dec 2026): all 4 BLOCKER and the in-scope HIGH findings fixed: relink never deletes; .gitignore covers .env, .venv and caches; "You need" box with the skills plan list, the code-execution setting and the skill upload path, as dated in that box (folder link per plan not checked); one uninstall line for the watcher; local rules file defined; aliases listed only where they work; Q14 watcher default "later"; glossary; menu paths marked unverified where not sourced.
- Gate review by a second, different Claude model (16 Dec 2026): GO WITH FIXES; HIGH fixes and LOW text fixes applied, EN and IT in step; repository link checked at launch.
- Author line without professional titles; one public commit; kit-lint not included in this release.

## Kit v2c draft — 2026-12-05
- Draft: plugin icons (toolkit for ai-setup-kit, shield for the safety edition, 1024 px PNG) and a second plugin "ai-setup-kit-safety" in the same marketplace (core rules to paste + /check; copies of the full kit's files, re-copied before each release). Version 2.3.0-draft.1 for both.
- Draft: Claude Code plugin packaging (.claude-plugin/plugin.json, marketplace.json at the repo root; plugin "ai-setup-kit"); for a private marketplace test before any directory submission. Plugin skills load as /ai-setup-kit:<skill> (test LD2 to be checked against that prefix).
- Rules section 8 (EN + IT) reviewed 2026-12-09 (Claude review; outside review not run): links open, never run; privacy note on links and on the self-audit; plain wording; owner self-check; unsourced claim on long chats restated as experience.
- Runbook (EN + IT): section "Archiving chats": rename a chat "<CHANNEL> - archive <YYYY-MM-DD>" before archiving it; archived chats are found only by search (observed 2026-12-07).
- Rules section 7 "Show, don't describe" (EN + IT), README pitch line, tests S1–S4.
- Runbook (EN + IT): optional section "poke-only wakes". Post 04 "A doorbell for AI chats" (draft v1b).
- Watcher v1f: Ollama probe removed; optional local model server (`mlx_lm.server`) reported instead. README status and folder rows updated.
- Draft: rules load path. New `CORE_always-on.md` (EN) / `.it.md` (IT), about 2.000 / 2.400 characters, pasted once at `/kit-setup` (new questions Q15 language, Q16 profile or project; step 3b with a "What may you never do?" check). Placement table for every rules section in `edition_claude.md` (EN + IT). All 8 skills open with a pointer to the core. Runbook steps 2 and 8 (EN + IT). Tests LD1–LD8 (loading, should-not-load, limit without a skill, links; phone and scheduled task not covered). Optional module `setup-kit/modules/rdp/` (EN + IT). From a reviewed spec request (second opinion, 2026-12-05); untested. Outside review (Gemini, 2026-12-06, GO WITH FIXES): new-chat check reported by the user, size checked with a file tool, self-audit worded as a habit, placement wording fixed.
- Draft: rules section 8 "Link what you ask me to open" (EN + IT), with a weekly self-audit and fresh chats at milestones. Test L1. Pending review.
- Draft: rules section 7 "Working tabs" (EN + IT): you name the agent's tab group after the chat; the agent gives the live tab title plus the group name and asks when the group is unnamed. Test S5. Reviewed (second opinion, 2026-12-05).
- Independent review (2026-12-05, GO WITH FIXES), fixes applied: tests S1/S4 asks, runbook guard warning and L2 note, "observed" tags, README pitch and Italian rows, watcher port check, `curl -f`, schema kit-health-3, post 04 hedges.
- Section 7 reviewed (second opinion, 2026-12-05): opens pages only in a browser or app identified as yours, else fallback; fires only when you are about to act, not for general how-to questions; text line first, screenshot only when sendable with no private item in frame and never saved; "marked where the tool allows" dropped.

## Kit v2b — 2026-11-26 (Fable review GO WITH FIXES, fixes applied)
- Rules section 5: suggested rule changes are welcome but not mid-task, and decided later with a second opinion.
- Rules section 6: trust levels L0 Advisor · L1 Ask first (default) · L2 Trusted routines (narrow, written by you, with an end date); per area, reviewed at the first weekly review of each month; lowering applies at once, raising is a rule change; trust goes both ways.
- Questionnaire: sync check as the last step (five lines written back, corrected by you, repeated monthly).
- `docs/switch-off.md`: pause, step down, remove access, remove everything. EN + IT.

## Public v0 (kit v2a) — 2026-11-26
- Consent core `CLAUDE_RULES.md`, Claude edition mapping, questionnaire with question zero, 15-step runbook, dated cost and data-terms table, Italian README.
- Gate-review fixes: no Full Disk Access advice for shells; no typing into consumer AI apps; folder grants minimal by default; cloud folder and watcher only after a yes; routine inbox actions limited to logging; neutral example codes.

## v1c skill pack — 2026-11-14
- Seven verbs (`sitrep`, `inbox`, `check`, `skills`, `dis`, `merge`, `relink`) and `kit-setup`; health watcher; verb smoke test.

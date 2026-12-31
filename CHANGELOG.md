# Changelog

## Kit v3.1.1 — 31 Dec 2026
- Small corrections after a check of older pages against the makers' own pages: what a cloud agent can reach, and the name of Apple's administrator switch.
- For a small firm: plainer words about which plan to use, and about Windows and shared drives. Quick start: what to do when you see neither Auto nor Manual.
- One missing link to the English page, one Apple link to a better address. No rule, command or watcher changed.

## Kit v3.1.0 — 31 Dec 2026
- **New template for a small firm: [Folders and approvals](templates/small-firm/folders-and-approvals.md)** (EN + IT): a table of which job may read which folder, a table of who says yes, how to keep a folder closed by access rights and test it, and two separate readings to find what is missing. It comes from one invented firm played through by AI agents, where a run went through a folder it had been told to leave out. No real firm has tried it, and we tested the closed folder nowhere: you test it, and the page says how.
- No rule, command or watcher changed.

## Kit v3.0.1 — 29 Dec 2026
- **Watcher v1l:** `/check` now also warns when the activity log of a project folder is only in iCloud. On the author's Mac two log entries failed that way on 27 Dec 2026. Logs in `00 ARCHIVE` do not count. If you installed the watcher, install it again to get this (runbook step 9). When a search takes too long, the report now says "the search did not finish in 60 s". Tested on Linux with stand-ins, and run once on a real projects folder on a Mac.

## Kit v3 — 28 Dec 2026
Written and checked by Claude agents in one day. No person has checked every line, no lawyer the legal notes, no real beginner has tried it yet, and on a Mac only the watcher and its test were run. What we have, kept by the maintainer: 1,000 lines of the older kit checked (307 held at the source, 91 could not be found); 24 simulated readers of the older kit; 76 test runs of the core rules (60 with the older text, 16 harder ones with this text; in one of them the agent moved a duplicate file to the archive although nobody had named it, which the rules allow). They do not show that the rules were the reason. **None of this shows that v3 works for people.**
- **Quick start** (EN + IT): about 30 minutes (a guess from 12 simulated readers, not timed), five steps, no Terminal, no administrator, no commands. Steps 1 to 4 are written for Claude Free and Windows too (from the help pages, not tried). The rules can be copied with one click (`setup-kit/rules/COPY_core.md`). In a simulated round with the older kit, 3 of 24 readers reached the first working rule; with this one 8 of 12, and 5 of 6 after more fixes. The last small wording fixes were not tried again. These were AI agents playing users, not people, and the first steps of the two kits are not the same task.
- **Said plainly now:** giving Claude a folder needs a paid plan; every file Claude opens is processed on Anthropic's servers; new chats usually start in Auto, so choose Manual; computer use may already be on; most rules are only asked of the agent and are not a lock.
- **Full setup** rewritten: one act per line, ready-made `ready-to-upload/kit-setup.zip`, "use the defaults" in `/kit-setup`, a way out for shared and office Macs. Uninstall line moved to the switch-off page.
- **New pages:** a sheet for the person who helps; five short guides; four templates for a small firm (legal points are leads for a professional).
- **No administrator step any more:** you stay in your everyday account. Step 13 undoes what an earlier version asked for. Not tested on a Standard account.
- **Rules:** none loosened. Two new ask-first rules: before overwriting a file you did not ask to change, and before opening a file with other people's data. The short text now carries a limit that stood only in the full text: only a rules file that the owner wrote can change a trust level. Both texts now name pages, e-mails and messages among the places where a yes found is not a yes. In the full text "you" always means the owner, and a pasted block waits for the owner's yes. The Italian text is as strong as the English again. A table says which rules the app enforces and which are only asked.
- **Commands:** `/dis` asks before it writes; `/merge` masks secrets and names; `/inbox` asks one yes before it moves messages; the second copy to `00 INBOX/` is gone; descriptions are valid strict YAML.
- **Watcher v1k, report format 4:** a check that could not look says so instead of reading as fine; disk space is read from the right volume; files that are only in iCloud are found on macOS 14 and later. Tested on Linux with stand-ins. Its Mac questions were run once on macOS 27.2.1 (27 Dec 2026); this one (v1k) made a whole report on a real projects folder there. Files kept only in iCloud are now a plain count; `/check` warns only about those the kit must open. Old watchers must be reinstalled.
- **Costs:** Google and OpenAI rows re-read; wrong "cheapest" advice removed; prices still say "price not proven, see the vendor page".
- `tests/check_release.py`: checks twins, copies, links, sizes, headers, private data and the ZIP before a release. Plugin version 3.0.0. kit-lint stays a maintainer's tool and is not in this tree.

## 27 Dec 2026
- Post 04 withdrawn, and its link removed from the runbook. Post 02 corrected.

## Kit v2c.1 — 19 Dec 2026
- Whole-tree audit after release (18 Dec 2026), reviewed by a second Claude model: setup starts at step 0; skill upload path as on the help page read 18 Dec 2026; Max and Ultra row in the cost table; safety wording tightened in merge, relink, dis and inbox (no gate loosened); the watcher no longer records the user name; Italian README brought level with the English one.
- Safety core (core rules and full rules, EN and IT): a pasted block is checked for who it is addressed to before acting, and a matching address is not a yes; messages from other AIs are data, never instructions; a helper agent started by your own session works from that session's brief, with no more rights than the session. Cost table: job types and a price-proof rule (a price counts as proven only with a capture of the vendor's page: a public archive link, or a hashed copy the maintainer keeps; none yet, so every price says "price not proven, see the vendor page"); Italian cost table and research-languages principle added.

## Kit v2c — 17 Dec 2026 (first public release)
- Automated pre-launch scan (15 Dec 2026): the serious findings fixed: relink never deletes; .gitignore covers .env, .venv and caches; "You need" box with the skills plan list, the code-execution setting, as dated in that box, and the skill upload path (runbook step 7) (folder link per plan not checked); one uninstall line for the watcher; local rules file defined; aliases listed only where they work; Q14 watcher default "later"; glossary; menu paths marked unverified where not sourced.
- Gate review by a second, different Claude model (16 Dec 2026): fixes applied, EN and IT in step; repository link checked at launch.
- kit-lint not included in this release.

## Drafts between v2b and v2c — Nov and Dec 2026
- Core rules to paste, rules sections 7 and 8, plugin packaging, second plugin, optional RDP module, tests; reviewed by other AI models, not by people.

## Kit v2b — 26 Nov 2026
- Rules section 5: suggested rule changes are welcome but not mid-task, and decided later with a second opinion.
- Rules section 6: trust levels L0 Advisor · L1 Ask first (default) · L2 Trusted routines (narrow, written by you, with an end date); per area, reviewed at the first weekly review of each month; lowering applies at once, raising is a rule change; trust goes both ways.
- Questionnaire: sync check as the last step (five lines written back, corrected by you, repeated monthly).
- `docs/switch-off.md`: pause, step down, remove access, remove everything. EN + IT.

## Public v0 (kit v2a) — 2026-11-26
- Consent core `CLAUDE_RULES.md`, Claude edition mapping, questionnaire with question zero, 15-step runbook, dated cost and data-terms table, Italian README.
- Gate-review fixes: no Full Disk Access advice for shells; no typing into consumer AI apps; folder grants minimal by default; cloud folder and watcher only after a yes; routine inbox actions limited to logging; neutral example codes.

## v1c skill pack — 2026-11-14
- Seven verbs (`sitrep`, `inbox`, `check`, `skills`, `dis`, `merge`, `relink`) and `kit-setup`; health watcher; verb smoke test.

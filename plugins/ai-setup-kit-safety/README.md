# AI Setup Kit, safety edition · kit v3 (28 Dec 2026)

Two files from AI-SETUP-KIT, for people who already have their own setup: the core rules and the `/check` health check. The core rules are text the agent reads. They lower the risk; they are not a lock.

1. **Paste all of `CORE_always-on.md` once** into Settings › Your Claude › Instructions (older layout: Settings › Account › Instructions for Claude). The rules work only while they are there: this plugin does not load them for you.
2. Type `/ai-setup-kit-safety:check` for a health check of your Mac and the agent's setup. It repairs nothing. **Its folder and mailbox checks do not run** until the `## Setup values` block in the skill is filled in, by the full kit's `/kit-setup` or by you.

Menu path: vendor help page read 24 Dec 2026, not seen on a screen. If your screen differs, send the agent a picture of that menu only, with no names or messages in it.

**Not in this plugin:** `CLAUDE_RULES.md`, `/kit-setup` and `/dis`, which these two files mention. They come with the [full kit](https://github.com/ibano77/ai-setup-kit); start there with its Quick start.

To install this plugin in Claude Code (command from the vendor's docs, not tried by us with this version): `/plugin install ai-setup-kit-safety --marketplace ibano77/ai-setup-kit`

For the maintainer: `skills/check/` and `CORE_always-on.md` are exact copies of the full kit's files. Copy them again before every release; the full kit's `tests/check_release.py` fails if they differ.

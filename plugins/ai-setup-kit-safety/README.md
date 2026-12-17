# AI Setup Kit — safety edition (draft)

The guard rails of AI-SETUP-KIT without the full setup. It is not self-contained: the core points to `CLAUDE_RULES.md`, `/kit-setup` and `/dis`, and `/check` has an unfilled `## Setup values` block; all of these come with the full kit (below).

1. Paste `CORE_always-on.md` once into your Claude instructions (Settings; path unverified). The rules work only while they are there: a plugin cannot load them for you on every message.
2. Use `/ai-setup-kit-safety:check` for a read-only health check of your Mac and the agent's setup. Until the full kit's `/kit-setup` fills its values (`{{…}}`), or you fill the block by hand, its folder and channel checks cannot run.

The full kit, with the setup questionnaire, runbook and all skills, is the plugin `ai-setup-kit` in the same marketplace (draft; the documented install is the manual upload in skills/README.md).

Maintenance: `skills/check/` and `CORE_always-on.md` are copies of the full kit's `skills/check/` and `setup-kit/rules/CORE_always-on.md`. Re-copy them before every release.

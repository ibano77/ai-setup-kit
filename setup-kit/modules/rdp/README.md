# RDP: keep what your chats learned · kit v3 (28 Dec 2026)
*[Italiano](README.it.md)*

RDP stands for **Raw · Distilled · Pearls**. Optional, and **off until you turn it on**. Use it if you want decisions and findings to outlive a long or closed chat, so a new chat does not start from zero.

**First check whether iCloud syncs your projects folder.** By default it is inside Documents, which iCloud may copy to Apple's servers. What must stay on this Mac goes in a folder that no cloud service syncs.

## Distilled (recommended, if you use RDP)
- At each milestone (a task done, a decision made, a chat about to close) the agent writes a short summary file.
- Where: one plain folder outside any project, so every chat can read it: `<projects folder>/RDP/DISTILLED/<CHANNEL>/YYYYMMDD-HHMM_<slug>.md`. The channel is the area of work, for example HOME.
- Every line says where it came from:
  - `[you]` you said it;
  - `[you GO on AI proposal]` the AI proposed it and you approved it;
  - `[AI, not adopted]` the AI proposed it and it was not taken;
  - `[reviewer]` it came from a second opinion (another model or a person).
- Writing in a folder you granted needs no yes ([rules](../../rules/CLAUDE_RULES.md), section 3). The agent tells you it wrote the file and logs it.

## Raw (optional, not promised)
- Raw means full chat transcripts. They hold everything you said, so they **stay on this Mac**: never in a synced folder, never in a code repository, never in the app's memory. The agent's app still processes what it opens on the vendor's servers.
- The kit does **not** promise a way to capture them. Whether your app lets an agent read its own chat history depends on your plan and settings. We have not tested it.
- If you keep an online copy of every file, raw transcripts are the exception, unless you decide otherwise.

## Pearls
- Single lines worth keeping for good: a quote, a decision, a lesson. Only you pick them. The agent may suggest some, marked `[AI, not adopted]` until you choose.

## On and off
- To turn it on: say "Read setup-kit/modules/rdp/README.md in the kit folder and turn on RDP" in your main chat; the agent creates the folders. Then **paste this line into your Claude instructions**, or the other chats will not know: `At each milestone, write an RDP Distilled file: role codes instead of names, no passwords, nothing about clients or patients. Never for a private channel. In doubt, ask me first.`
- To turn it off: remove that line and say "turn off RDP". Nothing is deleted; the folders stay where they are.

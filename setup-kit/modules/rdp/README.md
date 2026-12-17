# RDP — keep what your chats learned (optional module, draft, kit v2c)
RDP stands for **Raw · Distilled · Pearls**. It is **off by default**. Turn it on if you want decisions and findings to survive long or retired chats, so a new chat does not reinvent them.

## Distilled (recommended, if you use RDP)
- At each milestone (a task done, a decision made, a chat about to be retired) the agent writes a short summary file.
- Where: one plain folder outside any project, so every chat can read it: `<projects folder>/RDP/DISTILLED/<CHANNEL>/YYYYMMDD-HHMM_<slug>.md`.
- Every line carries its origin:
  - `[you]` you said it;
  - `[you GO on AI proposal]` the AI proposed it and you approved it;
  - `[AI, not adopted]` the AI proposed it and it was not taken;
  - `[reviewer]` it came from a second opinion (another model or a person).
- Writing in your granted folder is free under rules section 3, so no yes is needed; the agent tells you it wrote the file and logs it.

## Raw (optional, not promised)
- Raw means full chat transcripts. They hold everything you said, so they stay **local only**: never synced to a cloud drive, never in a repo, never in the app's memory.
- The kit does **not** promise a way to capture them. Whether your app lets an agent read its own chat history depends on your plan and settings and is untested (2026-12-05).
- If you keep an "every file has an online copy" habit, raw transcripts are the exception: a private archive stays on your Mac unless you decide otherwise.

## Pearls
- Single lines worth keeping for good: a quote, a decision, a lesson. Only you pick them; the agent may suggest candidates, marked `[AI, not adopted]` until you choose.

## On and off
- On: say "turn on RDP" in your hub chat. The agent creates the folders (free) and adds "write Distilled" to its milestone habits.
- Off: say so. Nothing is deleted; the folders stay where they are.

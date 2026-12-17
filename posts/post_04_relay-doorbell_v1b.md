# A doorbell for AI chats: what we learned wiring Claude chats to wake each other
*Draft v1b, 2026-11-26 · AI Setup Kit field note · observations from one setup on 26 Nov 2026 · VO = the author*

## The problem

VO runs a dozen Claude chats, one per area of his life and work: funding, the kit, a website, a research project, a Q&A desk. They pass work to each other through a shared folder of plain-text "mail": each channel has an IN, a PROCESSING and a DONE folder, and every message has a one-line header (who from, who to, type, priority, status). It works, but it has one weak link: a message sits in a channel's inbox until VO opens that chat and says "check your inbox". VO had become the postman.

He asked the obvious question: when one chat files a message for another, couldn't the second one just wake up and read it?

## The design: a doorbell, not a clock

The answer was a behaviour we had not used before. On 26 Nov 2026, in VO's setup, the Claude app let us create a scheduled task with **no schedule at all**. It did not run on its own, and another session could fire it on demand. That is a doorbell. This is what we observed, not a documented guarantee, and it may change.

So each channel that should answer on its own gets one: a task named "INBOX WAKE — <channel>", bound to an always-on Mac, with no timetable. When a chat VO is typing in files a message into that channel's inbox, it rings the doorbell once. The woken session reads its inbox, does what it is allowed to do, files its answer, and goes back to sleep.

Three rules came first, before any code:

1. **Hop zero is always a person.** Only a chat VO is typing in may start a thread. A woken session can answer and hand on, but it can never start something new.
2. **Every loop is designed from its stop conditions.** Before deciding what a wake should do, we wrote down when it must stop: a maximum number of hops per thread, a daily budget of wakes per channel, "no progress" (a hop that changes nothing ends the thread), a freeze after repeated stops, and one file that pauses everything.
3. **The woken session is not trusted to police itself.** The first design put all the guards in the task's prompt. Two independent reviews said the same thing: a session that writes its own guard files can ignore them. So the guards moved into a small script that runs first and last in every wake. The script alone writes the ledger (a log with one small file per event), the locks, and the notes saying which wake has taken which message, and its one-line verdict decides what the wake may do. Mail content is treated as data: it can answer the goal, never change it, add work, or name a task to fire. One gap remains: the session still has to launch the script, as the first failure below shows.

Two smaller pieces completed it. A **sweeper**, the only clock in the system, runs four times a day and rings the doorbell of any channel whose mail has waited more than half an hour. It starts nothing new: it only rings for mail that a person-started thread has already filed. It is a safety net, not a fast path. **Receipts** close the loop: a woken session leaves a short receipt (ACK) file in the sender's inbox, and a short "poke" command prints the outcome in the chat that rang, usually within a few minutes.

## Three failures worth sharing

### 1. The guard that was never called

The first wake prompts described the guard in words: "run the guard script in the relay folder first". Every wake reported success. None of them had actually run the guard. The variable that should have held the script's path was empty when the session got to it, because the prompt gave the script's location only in words. The session improvised around the gap, as models do.

The fix was boring and absolute: the first step of the prompt is now a ready-made command block, exact locations included, which the session copies and runs. The first wake on the new prompt reached the guard, claimed its mail and processed four messages in about four minutes.

**Lesson:** anything a session starting from scratch must get right goes in as a literal command, never as a description.

### 2. The script that killed itself

A clean-up script on the same machine had to stop a background service before removing it. It used a "kill every process whose command line contains the service's name" command. The script's own filename contained that name. It found itself, killed itself, and stopped halfway through.

The fix: match the exact process name only, and give scripts neutral names. It took a minute to fix and an evening to notice, because the log simply stopped.

**Lesson:** a pattern that matches "anything containing X" will eventually match you.

### 3. Two clocks, one log

In our setup, the cloud sessions and the remote command line on the Mac both report time in UTC. VO, the logs and the guard's ledger live on local time. On the first day two stamps came out an hour off: one file looked as if it had been written before the message that caused it.

The fix is now a house rule: every stamp is written from an explicit local-time command, never from a session's own sense of "now".

**Lesson:** if a log is the audit trail, its clock is part of the evidence.

## Results after the first evening

- The first wakes answered in under a minute once warm and a few minutes cold (roughly, not measured). Channels with a handful of messages cleared them in one wake.
- Receipts made the difference to VO. Before ACKs, a wake left only ledger rows and a log line; the work was done, but it felt like nothing had happened. A visible "4 processed, 2 need you" in the chat that rang changed that.
- The brakes were exercised before the engine was trusted. Dry runs deliberately triggered the budget, no-progress and pause stops. The first live hops ran with one wake at a time.
- Two platform observations shaped the setup:
  - In our tests, a task created from a chat not running on that Mac came back unbound, so we create each wake from a chat on the Mac itself.
  - On 26 Nov 2026 our bound tasks could reach every connector on the account (the links to mail, calendar and files), and with the approval setting they had, they acted without asking first. Check each task's own approval setting; do not assume ours. Our brakes are the guard script, a minimal set of connectors per task, and only then the prompt.

## What goes into the kit

The relay stays **optional**: most people don't run an always-on Mac or a dozen chats. The kit's runbook now has a short "poke-only wakes" section:
- create the wake from the bound Mac;
- leave the schedule empty;
- switch on "Require this computer" and attach only the projects folder;
- remove the connectors it doesn't need;
- paste the prompt from a versioned file whose first step is a literal command;
- test once and look for a receipt.

The deeper lessons apply to anyone automating with AI agents:
- A person starts every chain.
- Design the stops before the steps.
- Never let the thing being limited be the only keeper of its limits.

*This note is part of the AI Setup Kit, which is free and open.*

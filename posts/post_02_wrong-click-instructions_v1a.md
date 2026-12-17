# Why Claude keeps giving you click-by-click instructions for a screen that doesn't exist — and the two-line fix

Ask Claude "where do I turn on X in the app" and you'll often get a confident path — Settings › Something › Toggle — that isn't there. Not approximately there: not there. I lost hours to this during a week of setting up Claude across two Macs and a cloud agent, and it took me embarrassingly long to understand why, because the answer is not "the model is bad at UI".

## What is actually happening

A language model's picture of an app's interface comes from its training data, which ends months before you open the app. Nothing patches that picture when the vendor ships a new layout — and Anthropic ships new layouts often. So the model is not lying; it is describing, fluently, the app as it was. The confidence is the problem: it reads as current knowledge, and there is no "this was true as of last spring" label on it.

This is structural and applies to every assistant describing every product, including its own. But it stings most when the assistant describes *itself*, because that is the one case where the vendor could obviously know better.

## What I'd ask of the vendor

Keep a small, dated "where things are" sheet for your own apps in the model's context — the kind of thing a support team maintains anyway — and have the model cite the date when it gives a UI path. "As of November 2026, it's under Settings › Capabilities" costs nothing and converts a wrong instruction into a checkable one. Right now the cost of each stale path is paid by the user, in time and in trust, and it is paid millions of times.

## The two-line fix you can apply today

1. **Tell it to date its UI knowledge.** A standing instruction in your preferences: *"When you describe where something is in an app's interface, say when that layout was last true to your knowledge, and ask me for a screenshot if it matters."* Mine has been in place since this week; the tone of the answers changed immediately from "click here" to "it used to be here, show me your screen".
2. **Feed it screenshots and make it file them as dated observations.** One screenshot of the real settings page, and the instruction "note where things are, dated, and never assume an older layout again". A good assistant stores that as *seen on 14 Nov 2026*, not as a fact about the app — so when the layout changes again, the note says when it was last true instead of silently misleading you a second time.

Neither of these makes the model know the current UI. They make it *honest about not knowing*, which is the part you can build on.

## For the record, this week's findings

- The desktop app and the cloud agent each reserve different slash-command words; a custom command that works in one can be silently swallowed in the other.
- The cloud agent cannot be driven by the assistant itself (computer use excludes the vendor's own app; the browser extension refuses the vendor's own pages) — so any "I'll click that for you" there is impossible by design, and the assistant should say so instead of giving the path.

Next in this series: the three verbs (`sitrep`, `inbox`, `check`) and the message header that makes a folder behave like a queue.


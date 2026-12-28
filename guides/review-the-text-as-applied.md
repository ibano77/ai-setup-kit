# Review the text as applied
*kit v3 (28 Dec 2026) · [Italiano](review-the-text-as-applied.it.md)*

You ask for a change, the agent shows it, you say yes. What you approved is a proposal. What your client reads is the file. **Check the file.**

## Why the proposal is not enough
A Microsoft Research team gave 19 models long editing jobs on documents, each edit followed by its reverse, so the original should have come back. After 20 steps the three strongest models had corrupted about 25% of the content on average [1]. Most of the damage came from a few big failures, not many small slips.

That test used long chains of edits; one small change should risk less. But an error can sit in a part you never asked to touch:

| You approved | In the file |
|---|---|
| a new price | the old price is still in the summary at the top |
| one new paragraph | the paragraph after it is gone |
| the right text | it was saved in another copy, not the one you send |

## The five-line routine
1. **Keep the old version** next to the new one, with the date in its name.
2. **Reopen the final file** and read it there: the PDF, the page, the e-mail draft. Not the chat.
3. **Compare old and new.** Every difference must be one you asked for.
4. **Count** what must not change: headings, table rows, prices, dates, names, links.
5. **Give the final file to a second reader** who has not seen the chat.

A two-line note needs only step 2. A quote, a contract or a web page needs all five.

## What to paste
After the edit:

> Open the saved file again from the folder. Don't use your memory of it. Compare it with the old version and list every difference, with the old and the new words. Then count headings, table rows, prices, dates and links in both. Change nothing. If you can't open one of the two, say so.

**Ask for evidence, not for "done".** For its coding tool, Anthropic says that "All tests pass" alone "tells you very little" [2].

No folder access? Paste the old and the final text into a new chat and ask for the same list.

Then check two or three points yourself: the agent can also miscount.

## The second reader
A person is best. A new chat also works: a "fresh reviewer does help", Anthropic writes, because it hasn't seen the reasoning behind the work [2]. Give it only two things: the final file, and what you had asked for.

> Here is what I asked for, and the final text. What is missing, wrong or changed without being asked? Skip matters of style. If you find nothing, say so.

Keep the last two sentences: a reviewer asked to find problems "will always find *something*" [2].

**If the second reader is another AI, its company receives the text.** For anything about clients or other people, use a person you trust.

**The second reader lists, you decide.** If you then change something, start again from step 2.

## When you can stop
Every difference is one you asked for, the counts match, and you read the final version where it will be used. Log it: date, file, who read it.

## Sources (read 24 Dec 2026 through a page reader)
[1] [LLMs Corrupt Your Documents When You Delegate](https://arxiv.org/pdf/2604.15597), April 2026, stored copy, part of the appendices not read · [2] [Anthropic: best practices for Claude Code](https://code.claude.com/docs/en/best-practices), the sections on checks and review

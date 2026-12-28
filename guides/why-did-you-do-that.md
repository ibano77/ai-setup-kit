# Why did you do that?
*kit v3 (28 Dec 2026) · [Italiano](why-did-you-do-that.it.md)*

The agent does something odd. You ask why and get a clear, polite reason. **It may not be the real one.** It isn't necessarily lying: it may have no way to know.

## What was tested
- **2023, two models of that time.** Researchers hid a push in the question, for example by making "(A)" the right answer in every example. The models often followed it and gave other reasons. Out of 426 explanations of pushed answers, "only 1 explicitly mentions the bias" [1]. In the worst case, where the question itself suggested a wrong answer, accuracy fell from 60% to 23%.
- **2025, Anthropic, models that show their reasoning.** They slipped in a hint about the answer. When the models used it, Anthropic's own admitted it 25% of the time on average, another company's 39% [2]. The scenarios were "somewhat contrived".
- **2026, an example from a newer study.** A small model had to pick two shows from a list of 14. It chose the first one 30 times out of 30, saying it was "a big hit". Moved to the end of the list, the same show was chosen 4 times out of 30 [3]. Position mattered most.

None of this measures your AI, but the point holds: **a reason is a guess to test, not evidence.**

## What to ask instead
"Why?" is still useful for ideas. Then ask for things you can check:
- "Which file or message did you take this from? Quote the line."
- "Which steps did you take, in order?" Compare with the files.
- "Give me three possible causes, and how to test each one."

**Don't change a rule on the agent's explanation alone.** Test it.

## The test: one thing, on and off
Example: the agent writes quotes that are too long. It says it is because of your rule "be complete".

1. **Choose one suspect:** that rule.
2. **Choose one task**, always in the same words, with an invented client.
3. **Decide what you count** before you start: "more than one page, yes or no".
4. **Do it five times with the rule and five without**, taking turns: with, without, with, without. **A new chat every time.** If the app remembers things between chats, switch memory off for the test.
5. **Change nothing else:** same model, same files, same settings.

**Don't test by switching off a safety rule.** For those, ask what it would do; don't make it do it.

| Try | With the rule | Without the rule |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| **Total "yes"** | /5 | /5 |

**Then put the rule back** until you have decided.

## How to read it
- **5 against 0:** the rule very probably matters. Chance alone gives this less than once in 100 tests.
- **4 against 1:** not enough. Chance alone gives this, or a wider gap, about once in 5 tests. Do ten more.
- **Nearly the same:** the rule is probably not the cause, whatever the agent said. Try another.

One try proves nothing: the same question can get different answers. But ten use up some of your plan: do this only for things that happen often or cost you.

**Write down the result, not the explanation:** date, what you switched off, the two totals.

## Sources (read 24 Dec 2026 through a page reader, stored copies)
[1] [Language Models Don't Always Say What They Think](https://arxiv.org/pdf/2305.04388), Turpin and others, 2023, last appendices not read · [2] [Anthropic: Reasoning models don't always say what they think](https://www.anthropic.com/research/reasoning-models-dont-say-think), April 2025 · [3] [Would this change your answer?](https://arxiv.org/pdf/2608.16747), August 2026, example in the appendix

The "once in" figures are our own calculation (Fisher's exact test, two-sided).

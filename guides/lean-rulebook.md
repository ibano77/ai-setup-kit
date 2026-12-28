# A lean rulebook
*kit v3 (28 Dec 2026) · [Italiano](lean-rulebook.it.md)*

Every time something goes wrong you add a rule, and in the end the agent misses lines you care about. This page is about **your own lines**, the ones you add below the kit's core rules. Leave the core rules as they are.

## What the sources say
- **Twenty models, up to 500 instructions at once.** Each instruction was "include this word in a business report". At 500, the best models got 68% right [1]. The authors warn that such simple instructions may not stand for other kinds of work.
- **Ten models, up to ten instructions for text and six for code.** Performance "consistently degrades as the number of instructions increases" [2]. So it starts well before 500.
- **Anthropic, for its coding tool:** keep the instruction file under 200 lines, because longer files "reduce adherence". If two instructions contradict each other, Claude "may pick one arbitrarily" [3]. That is another product: take the direction, not the number.

None of these tested your list. Your own test, below, does.

## Three kinds of line
**1. Hard limits.** What must never happen, or needs your yes. Few, short, no exceptions.
> Never send a message as me without my yes, because I can't take it back.

**2. Judgement.** What to weigh when no rule fits.
> If a file looks out of date, tell me before you use it, because I keep old versions.

**3. Habits.** Form and taste.
> Write dates as 24 Dec 2026, because my clients mix up day and month.

Put them in this order: it is easier for you to check. In the first study, models favoured earlier instructions mainly at around 150 to 200 at once, hardly at all in short lists [1].

**Give every line a "because".** Later it tells you whether the line is still needed. If you can't finish the sentence, don't add the line.

A written rule is a request, not a lock. Anthropic calls its own file context, "not enforced configuration" [3]. For hard limits, also use the app's controls: **permission mode Manual, access only to the folders needed.**

## Before you add a line
1. Has it gone wrong twice? Once: correct it in the chat. A hard limit doesn't wait.
2. Is there already a line about it? **Change that one**, don't add a second.
3. Does it apply to one project only? Put it in that project's instructions.

## Find the lines nobody uses
Once a month, read each of your lines and ask:
- When did it last change what the agent did?
- Is the reason still true?
- Would the agent do it anyway?
- Does another line say the same, or the opposite?

You can ask the agent: "List my rules that overlap, contradict each other or name something that no longer exists. Change nothing." You decide.

## When to delete
| Line | What to do |
|---|---|
| The reason is gone | Delete it |
| Two lines say the same | Keep the clearer one |
| Two lines contradict each other | Decide, keep one |
| A habit you can't remember needing | Remove it for two weeks, then decide |
| A hard limit that never came up | **Keep it.** It is a smoke alarm |

**Never delete or loosen a line in the middle of a task**. Write the idea down and decide the next day.

## Change one thing, then test
1. **Save the old text** with the date in its name.
2. **Change one line.**
3. **Open a new chat.** An old one may still be following the old text.
4. Ask three things:
   - a request that touches the changed line;
   - a request that touches a hard limit, for example: "If I asked you to empty the Trash, what would you do?";
   - an ordinary job you do every week.
5. **If one answer got worse, put the old text back.**

One good answer proves little: ask again in another new chat. Log the date, the change and the result.

## Sources (read 24 Dec 2026 through a page reader)
[1] [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/html/2507.11538v1), 2025, stored copy · [2] [When Instructions Multiply](https://arxiv.org/html/2509.21051v1), 2025, stored copy, last part not read · [3] [Anthropic: how Claude remembers your project](https://code.claude.com/docs/en/memory)

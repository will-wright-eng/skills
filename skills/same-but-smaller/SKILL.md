---
name: same-but-smaller
description: Use when asked to simplify, shrink or refactor existing code, cut lines or branches, question abstractions, or fix a bug without growing the code. Keep behavior the same, prove it, and report what changed.
compatibility: Requires Git.
metadata:
  author: will-wright-eng
  category: Refactoring
  short-description: Shrink code and prove it still behaves the same
---

<what-to-do>

Make the code I name smaller without changing what it does for its users. Accept an optional path and an optional target, such as `2x`. You decide how; the rules below are what must hold.

</what-to-do>

<supporting-info>

## Before editing

- Fetch, and work from the latest default branch unless I say otherwise. A large change on a stale base gets done twice.
- Settle what must stay the same: public interfaces, output formats, stored data. Infer it from the code and docs, and ask only if it is unclear.
- Keep the old version runnable if the change is large. It is the best test you will have.

## Match the effort to the change

- **Fix** — reproduce it with a failing test, then fix the cause with the smallest change.
- **Refactor** — one module, with the existing tests as proof. Add any that are missing first.
- **Rewrite** — several modules. Before editing, show me a plan under 30 lines: what goes, what replaces it, and the expected size. Wait for my OK.

## Finding what to cut

Question every abstraction, including the big ones. The large wins are usually whole pieces that need not exist:

- code that redoes what the platform, a dependency or a tool already in use does
- several types or layers carrying the same data
- options, parameters and extension points nobody uses
- branches guarding states that a stricter type would make impossible

Fewer lines is the result, not the method. Dense code, dropped error handling and deleted test coverage do not count.

## Proving it

Run old and new on the same real inputs and explain every difference. Each one is a regression to fix, an old bug, or a behavior change I need to hear about. If the old version disagrees with itself between runs, that is a bug too.

Then run the project's own tests and linters, and check that new files are tracked rather than hidden by an ignore rule.

## Spending tokens

Print differences and failures, not full output. Run independent checks together. Skip web research and subagents unless I ask.

## Report

Before and after size, bugs fixed, every behavior change, and anything left unchecked. Keep it ready to paste into a pull request.

</supporting-info>

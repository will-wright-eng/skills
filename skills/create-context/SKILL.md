---
name: create-context
description: Build or refine a CONTEXT.md glossary through a question/answer session. Explores the codebase for candidate domain terms, then confirms each term, relationship, and ambiguity with the user one at a time — writing to CONTEXT.md only on confirmation. Use when a project's ubiquitous language needs capturing, or an existing CONTEXT.md needs auditing.
metadata:
  author: will-wright-eng
  category: Design & Documentation
  short-description: Build or audit a CONTEXT.md glossary
---

<what-to-do>

Build (or refine) this project's `CONTEXT.md` with me. Explore the codebase first to assemble a candidate term list, then interview me through it one item at a time — proposing a canonical name, a one-sentence definition, and aliases to avoid, with your recommendation stated for each.

Modify `CONTEXT.md` only when I confirm an item or we agree the language has been properly decomposed. Never write unconfirmed material into the file.

</what-to-do>

<supporting-info>

## Which file

Follow the single/multi-context conventions in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md):

- `CONTEXT-MAP.md` at the root → multiple contexts; ask which context the session covers if it isn't obvious
- root `CONTEXT.md` only → single context
- neither → single context; create `CONTEXT.md` lazily when the first term is confirmed

If a `CONTEXT.md` already exists, read it before exploring. The session then covers both gaps (concepts in the code but missing from the glossary) and staleness (entries that no longer match the code or that I contradict when questioned).

## Phase 1: explore

Before asking anything, explore the codebase for raw material:

- entity, model, and type names; database tables; API resources
- module and directory boundaries
- competing synonyms — the same concept under different names (`user` vs `account` vs `customer`)
- overloaded terms — one name carrying two meanings in different places

Skip secret-bearing files while exploring (`.env*`, keys, certificates, credential stores, CI secrets) — domain language never lives there.

Build the candidate list from this. General programming concepts (timeouts, retries, error types, utility patterns) are not candidates — only concepts specific to this project's domain qualify, per CONTEXT-FORMAT.md.

## Phase 2: decompose the language

Work through the candidates one at a time, waiting for my verdict before continuing. For each term propose:

- the canonical name — with your recommendation when the code uses several
- a one-sentence definition — what it IS, not what it does
- the aliases to avoid
- the code evidence supporting (or contradicting) your proposal — identifier names and `file:line` references, never quoted values

Challenge me while we work:

- If I use a term loosely, sharpen it: "You're saying 'account' — do you mean the Customer or the User?"
- If my definition conflicts with the code, surface the contradiction with evidence.
- If two candidates might be one concept — or one candidate is hiding two — probe with a concrete scenario until the boundary is crisp.

A term is done when its name, definition, and avoid-list are confirmed. Write it into `CONTEXT.md` at that moment — never earlier, never batched.

## Phase 3: relationships, ambiguities, dialogue

Once the glossary stabilises:

- **Relationships** — propose them one at a time from what the code shows, with cardinality where obvious; confirm each before writing.
- **Flagged ambiguities** — anything from phase 2 that stayed unresolved, or whose resolution is worth recording. Confirm the wording.
- **Example dialogue** — draft last, once terms and relationships are settled. It should demonstrate the boundaries between the trickiest neighbouring concepts. Confirm before writing.

## Question format

Pick the format from the shape of the decision — the lightest one that carries it:

- **Select one** — the options are mutually exclusive and each one's consequence fits in a sentence: the canonical name among the code's synonyms, confirming a drafted definition, a relationship's cardinality, the wording of a flagged ambiguity.
- **Select many** — the answer is a subset of a known list: which synonyms go on the avoid-list, which of the code's usages a term covers.
- **Discuss** — the boundary isn't settled yet: a candidate that may be hiding two concepts (or two that may be one), a definition of mine that conflicts with the code, a term I'm using loosely. Probe in prose with concrete scenarios and your recommendation, take a free-form answer, and once the boundary is crisp, confirm the entry with a select-one.

Escalate a quick pick to Discuss when my free-text answer doesn't map onto the options or shows the question was framed wrong.

For select-one and select-many, use the harness's structured question tool when it has one (Claude Code: `AskUserQuestion`); otherwise render a numbered list and accept numbers or free text. Either way:

- Two to four options, recommended option first and labeled "(Recommended)". Free text is always available, so never spend an option on "Other".
- Each option's description states what gets written to `CONTEXT.md` if it's chosen.
- The question stands alone — include the evidence (identifier names and `file:line`, never values) so I can answer without scrolling back.
- For select-one choices between competing entries — two definitions, two ways of splitting a concept — use option previews to show them side by side.
- With the structured tool, independent quick picks may share one call, up to four — a settled term's name, definition, and avoid-list can go together as three questions. Discuss questions and any question another answer depends on go alone.

## Rules

- One question at a time, in the format the decision calls for (see Question format). Always state your recommended answer.
- Evidence is names and locations, never values. Never reproduce secrets or sensitive configuration values (API keys, tokens, passwords, connection strings) in questions, evidence, or `CONTEXT.md` — refer to them by identifier and `file:line` only.
- If a question can be answered by exploring the codebase, explore instead of asking.
- `CONTEXT.md` stays a glossary: no implementation details, no specs, no decisions. Decisions belong in ADRs, not here.
- Follow the structure and rules in CONTEXT-FORMAT.md exactly.

</supporting-info>

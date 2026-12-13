---
name: persistent-agent-specification
description: Write or review one SPECIFICATION.md for a persistent agent or multi-agent system through a guided interview. Use when designing an unattended, recurring or resumable agent, choosing a harness or coordination pattern, defining autonomy and recovery, or reviewing an existing agent specification.
compatibility: Technology recommendations require access to current primary documentation. The technology-agnostic interview skips this step.
metadata:
  author: will-wright-eng
  category: Agent Scaffolding
  short-description: Write or review a persistent agent specification
---

# Persistent agent specification

Produce one engineering specification for the entire system in any domain. Keep all roles in that file, including independently deployed agents. The work ends with the document. Leave code, configuration, service installation and deployment untouched.

## Start from available evidence

Read [the specification format](SPECIFICATION-FORMAT.md). Accept an optional path to an existing specification. Review that file in place. If the supplied path does not exist, ask for the intended path. Without a path, look for root `SPECIFICATION.md` and offer to review it before proposing a replacement. Default a new document to that path. Treat any existing system and role documents as inputs only.

Read relevant project instructions, code, tests and configuration first. Separate observed behavior, user decisions and proposed changes. For a review, report the most consequential gaps first with evidence and suggested fixes. Ask only about unresolved decisions. A review can end with findings alone.

## Conduct the interview

Ask one question per turn and wait. Use the user's terms, recommend a concrete answer and give the viable alternatives with their trade-offs. Explain what the choice changes. Skip settled questions and reopen affected decisions when an answer changes a premise. Never infer permission to act from available credentials.

1. **Establish the job.** Ask for a real example of a recurring decision, who uses it and what could go wrong. Identify the judgment a rule cannot supply and what must survive across runs. If a script or one-off task suffices, explain why and ask whether to continue. For software delivery or operations only, consult [station examples](STATIONS.md) for comparable tasks.
2. **Set the scope of the design.** Offer an implementation-ready specification by default or a technology-agnostic one. Both need concrete behavior, boundaries and acceptance criteria. In technology-agnostic mode skip product research and specify capability requirements.
3. **Define evidence and evaluation.** Ask what a correct decision would look like on a past case. Establish sources, freshness, missing evidence and the cost of each kind of error. Use [evaluation guidance](EVALUATION.md) to agree on scoring before granting authority.
4. **Set authority per action.** Offer advise (report), propose (prepare and wait), act (execute within enforced limits) or prohibited. Start with advice when evidence is weak. For proposals identify the approver, scope, expiry and behavior after denial or changed facts. For actions settle hard limits, reconciliation and revocation. Ask what evidence would justify increasing or reducing authority.
5. **Choose ownership.** Read [patterns](PATTERNS.md). Start with one agent. For a split, identify what each role uniquely owns and why it needs separate permissions, execution or evaluation. Distinguish temporary helpers from independently triggered agents with durable state. Choose who decides the next step. Walk through one failed handoff and bound the entire request.
6. **Trace a run.** Use [architecture](ARCHITECTURE.md) to follow a real input through all five layers. Ask what wakes the agent, what happens on an empty queue, how overlapping events interact and what constitutes completion. Trace a crash immediately after an external action. Decide when replay is safe, what gets checkpointed, who owns state and how upgrades handle unfinished work.
7. **Bound access and operations.** Establish tools, identity, isolation, credentials, network and storage boundaries. For shared agents ask how users' data and permissions stay separate. Establish resource budgets, external enforcement, monitoring, escalation, pause, recovery and shutdown. Identify portability requirements.
8. **Select technology when requested by the mode.** Establish hosting, language, cost and operational constraints. Consult [the dated comparison](FRAMEWORKS.md). Filter by hard requirements, considering alternatives outside the matrix. Shortlist two or three viable choices when available. Verify decision-critical claims against current primary documentation before recommending. Explain what each supplies, what the team must build and what it cannot support. Ask the user to choose. If evidence is unavailable, record the gap and its impact. Leave dependent choices provisional.

## Review and write

Walk through a normal run, an idle run, a failure and a recovery using [the checks](EVALUATION.md). Check that every decision has accessible evidence, every action has authority and every limit has an enforcement owner. For existing code cite where each control is enforced, differs or is absent. For future work name the responsible component. Report unresolved risks and propose corrections one at a time.

Show the complete proposed document and destination. Mark unresolved implementation blockers explicitly and label the document a draft while they remain. Write only on explicit confirmation of that content and path. Preserve unrelated material when editing. Read back the saved file and report its path, remaining decisions and any unverified assumptions.

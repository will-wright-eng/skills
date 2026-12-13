# Specification format

Use one Markdown file headed with the system name. State the mode, readiness and scope at the top. Write for implementers and operators. Use concrete decisions, units and examples. Omit irrelevant details and identify deliberate exclusions. Use these sections in order, combining short related sections when useful.

| Section | What the reader must learn |
| --- | --- |
| Purpose | Who needs the recurring decision, why it requires judgment and what persists |
| Scope and non-goals | What belongs here and what stays with humans or automation |
| Decision and evidence | Inputs, source of truth, freshness, conflicting signals and when to abstain |
| Autonomy and human approval | Action, authority, enforced preconditions, approval owner, expiry and revocation |
| Evaluation and success criteria | Ground truth, replay cases, metrics, thresholds, sampling and promotion or demotion rules |
| Arrangement | Chosen pattern and rationale. Include the role and handoff details below for multiple agents |
| Triggers and lifecycle | Event sources, schedules, work identity, deduplication, concurrency, idle behavior and terminal states |
| Inputs and outputs | Example payloads, validation, recipients, side effects and completion checks |
| Tools and permissions | Purpose of each tool, permitted operations, denied access and enforcement point |
| State, memory and context | Separate checkpoints, business records, learned facts and transcripts. Define readers, writers, retention, compaction and deletion |
| Durable execution and recovery | Safe restart or resume point, retry bounds, ambiguous side effects, reconciliation, timers and in-flight upgrades |
| Execution environment | Isolation, identity, credentials, tenant boundaries, egress and storage ownership |
| Resource limits | Cost, time, steps, retries, concurrency and shared limits as applicable. Name the enforcing component and fallback |
| Observability and audit | Trace IDs, decision evidence, versions, approvals, cost, errors, redaction and retention |
| Technology selection | Map each required capability to a provider or custom component, owner, evidence and gaps. Explain alternatives. In technology-agnostic mode state constraints and selection criteria only |
| Operations and escalation | Who responds to which conditions, what they receive, suspend, resume, rollback and retirement procedures |
| Acceptance criteria | Given a concrete input or fault, state observable outcomes and forbidden effects |
| Open decisions | Unknowns, consequences, owner and evidence needed to resolve them |
| References | Relevant project paths, decisions and dated primary sources used |

## Multiple agents

Within Arrangement, give each role a subsection covering responsibility, lifetime, trigger, inputs, permitted writes, tools, output, budget, recovery and escalation. Record shared defaults once. Include a handoff table with sender, recipient, contract, validation, freshness and failure behavior. Identify shared state owners, rate limits, the system stop condition, the total budget and the fallback. Keep nested groups in this same section.

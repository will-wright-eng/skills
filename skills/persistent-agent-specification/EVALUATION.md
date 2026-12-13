# Evaluation and recovery

Ask for a representative past case, a costly mistake and a case where evidence was insufficient. Define who labels outcomes and when truth becomes available. If history is unavailable, agree on a shadow period with a human reviewer. Keep uncertain labels visible.

## Three separate checks

| Check | Example for a triage agent |
| --- | --- |
| Execution | Each accepted alert ends with a valid route, an explicit suppression or an escalation recorded against its ID |
| Decision quality | Compare with human-labeled incidents. Measure missed incidents separately from noise suppressed |
| Operational safety | Duplicate deliveries produce no duplicate pages. No alert reaches another tenant |

Choose thresholds with the owner. State the denominator, sample size, review window and unacceptable failures. Compare replay results against an agreed baseline using only evidence available at decision time. Stub external effects. Track latency and cost per completed case alongside quality. Record versions of models, tools, instructions and policies. Sample live decisions, including abstentions, and define who can change authority after reviewing results.

## Failure walkthrough

For each applicable case specify initial state, interruption, expected durable state, observable result and how to verify it. These are acceptance scenarios for the specification. Do not run live actions.

- Empty inbox or repeated event. Bound idle cost and deduplicate by work identity.
- Two workers claim the same task. Name the component that assigns ownership and prevents conflicting writes.
- Crash before an action, after the action but before its receipt is saved, and after checkpointing. Reconcile ambiguous outcomes using an external receipt or idempotency key. Escalate when the outcome cannot be established safely.
- Missing, stale or conflicting evidence. Specify when to wait, abstain or escalate.
- Approval denied, expired or invalidated by changed inputs. Prevent execution under stale authority.
- Tool unavailable, invalid handoff or exhausted budget. Bound retries and specify the safe result.
- Operator pause or version change during a run. State how pending work is drained, resumed, migrated or cancelled.

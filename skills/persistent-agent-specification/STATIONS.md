# SDLC Agent Stations: Candidate Categories

Examples from 12 December 2026. The ownership assumptions, filter, rollout order and exclusions below reflect one platform team’s priorities. Use them as discussion prompts only for relevant SDLC work.

## 1. Purpose

This document names the parts of the software development lifecycle worth giving to a durable agent, and describes each one in enough detail to design it. It takes the platform and infrastructure engineer's seat. The harness analysis describes the chassis. This document describes what gets built on it.

## 2. Who owns what

| Phase | Owner | Reason |
| --- | --- | --- |
| Plan | Human | Judgment about what to build and why. |
| Design | Human | Trade-offs that depend on context an agent does not hold. |
| Build | Human, with a coding agent | Already served by general coding agents. |
| Test | Human | Flaky tests are a design problem. Fix the tests, do not automate around them. |
| Review | Agent assists | High attention cost, repeatable checks. |
| Release | Agent assists or acts | Multi-signal judgment under time pressure. |
| Operate | Agent assists or acts | Noisy data, constant attention. |
| Maintain | Agent assists | Long-running work with many verification steps. |

The split in the first four rows is an assumption to confirm.

## 3. The filter: agent or automation

A category earns a station only if it passes all three tests:

1. **Correlates several noisy sources.** Logs, traces, metrics, diffs, and change history, where most of the data is noise.
2. **Requires a judgment call.** No single rule or threshold gives the answer.
3. **Leads to a consequential action.** A verdict, a block, a rollback, a mitigation.

If a scheduled job or one rule covers it, it is an automation and stays one. A station is a new component that needs design, not a wrapper around an existing script.

## 4. Candidate stations

| Station | Phase | Trigger | Sources it correlates | Judgment | Output |
| --- | --- | --- | --- | --- | --- |
| Change risk assessor | Review, release | A change is proposed | Diff, dependencies, migrations, current system health, past incidents | How risky is this change, right now? | Risk verdict with reasons |
| Review guardian | Review | A change is ready for review | Diff, standards, ownership, test evidence, linked design | Does this meet the bar to merge? | Approve, request changes, or escalate |
| Deployment guardian | Release | A rollout starts | Rollout state, logs, metrics, traces across systems | Promote, hold, or roll back? | Promotion or rollback decision |
| Telemetry triage | Operate | An alert or anomaly fires | Alerts, logs, traces, recent changes | Is this real, how severe, and whose is it? | Classified, routed, deduplicated signal |
| Incident responder | Operate | A triaged incident opens | Everything triage saw, plus runbooks and topology | What is the likely cause and the safest mitigation? | Proposed or executed mitigation |
| Error budget steward | Operate | Burn rate crosses a line | Reliability targets, load, cost, release calendar | Throttle releases, scale, or accept the burn? | Release policy change or scaling action |
| Vulnerability sentinel | Maintain | A new advisory is published | Advisory, dependency graph, deployed versions, call paths, exposure | Is this reachable in what is deployed? | Prioritized verdict and proposed fix |
| Migration steward | Maintain | A migration is scheduled | Migration plan, backfill progress, verification checks, system health | Continue, pause, or cut over? | Stepwise progress over days, then cutover |

### Notes on each

#### Change risk assessor

- The pre-deploy twin of the deployment guardian. It judges before the change ships.
- Read-only. Its verdict can set how cautious the rollout is.

#### Review guardian

- Guards the bar, not the style. Style belongs to linters.
- Escalates to a human when the change touches something it cannot judge.

#### Deployment guardian

- The most multifaceted station. It weighs many systems at once, during a canary or staged promotion.
- May manage the rollout itself. Rollback authority is the highest-stakes permission in this document.

#### Telemetry triage

- The noise filter for everything in the operate phase. Its value is what it suppresses.
- Could be the first stage of the incident responder. Listed separately because it is safe to run alone.

#### Incident responder

- Starts by proposing mitigations. Executing them is a later, separate permission.
- Runs for the length of an incident and must hold context across hours.

#### Error budget steward

- Trades reliability against release speed and cost. Its decisions are policy, not single actions.
- Slow-moving. Runs on a schedule as much as on events.

#### Vulnerability sentinel

- Passes the filter only when it judges reachability. Matching versions against a list is an automation.
- Most advisories do not apply. The output that matters is the short list that does.

#### Migration steward

- Cluster upgrades and data migrations that run for days: backfill, verify, cut over.
- The station where durable execution matters most. A crash on day three must resume, not restart.

## 5. Station profiles

| Station | Blast radius | Run length | Autonomy at first | Human gate |
| --- | --- | --- | --- | --- |
| Telemetry triage | Low | Minutes | Advise | None needed |
| Vulnerability sentinel | Low | Minutes to hours | Advise | Before any fix is applied |
| Change risk assessor | Low | Minutes | Advise | None needed |
| Review guardian | Medium | Minutes | Advise | Before merge |
| Incident responder | Medium to high | Hours | Propose | Before any mitigation |
| Error budget steward | Medium | Days, recurring | Propose | Before a policy change |
| Migration steward | High | Days | Propose, then act per step | Before cutover |
| Deployment guardian | High | Minutes to hours | Propose, then act | Before rollback, until trusted |

Three autonomy levels apply to every station:

- **Advise:** emits a verdict. A human does everything else.
- **Propose:** prepares the action and waits for approval.
- **Act:** takes the action within deterministic limits, and reports.

A station moves up a level only after its scored record supports it.

## 6. What each station asks of the chassis

Component names follow the harness analysis.

| Station | Components it leans on hardest |
| --- | --- |
| Telemetry triage | Channels and webhooks, per-agent constraint, compaction, evaluation |
| Vulnerability sentinel | Schedules, sandbox, long-term memory, evaluation |
| Change risk assessor | Webhooks, per-agent constraint, long-term memory, tracing |
| Review guardian | Webhooks, human approval, skills, per-user identity |
| Incident responder | Multi-client steering, checkpoint and resume, subagents, human approval |
| Error budget steward | Schedules, long-term memory, governance controls |
| Migration steward | Checkpoint and resume, durable timers, human approval, tracing |
| Deployment guardian | Checkpoint and resume, governance controls, human approval, tracing |

All eight need per-agent constraint, tracing, and evaluation. Each also needs a recovery policy, even if a full restart is safe.

## 7. How to score each station

A station cannot improve, or earn more autonomy, without a way to score it.

| Station | Ground truth | Measure |
| --- | --- | --- |
| Telemetry triage | Human labels on past alerts | Agreement rate, and noise suppressed without missing a real incident |
| Vulnerability sentinel | Later confirmation of reachability | False positives and false negatives on the short list |
| Change risk assessor | Whether flagged changes later caused incidents | Risk ranking against actual outcomes |
| Review guardian | Human reviewer decisions | Agreement rate, and defects that passed |
| Incident responder | Postmortem root cause | Correct cause identified, and time to a correct proposal |
| Error budget steward | Budget outcome at period end | Budget kept without needless release freezes |
| Migration steward | Verification checks at each step | Steps completed without rework, and clean recovery after a forced crash |
| Deployment guardian | Replay of past rollouts, good and bad | Correct promote or rollback calls, and time to decision |

Replay against history is the cheapest way to start. Most stations can be scored on past data before they touch anything live.

## 8. Suggested order

1. **Telemetry triage, vulnerability sentinel, change risk assessor.** Read-heavy, low blast radius, easy to score on history.
2. **Review guardian.** Advisory, with a human before merge.
3. **Incident responder, error budget steward.** Proposal only.
4. **Migration steward.** Acts step by step, with a human at cutover.
5. **Deployment guardian.** Last, behind deterministic gates, after its replay record is strong.

The order follows blast radius, not leverage. The deployment guardian is likely the highest-leverage station and the last to gain authority.

## 9. Left out, and why

| Category | Reason |
| --- | --- |
| Flaky test and CI failure triage | A test design problem. Fix the tests. |
| Dependency upgrades | Already an automation. No multi-source judgment. |
| Infrastructure drift detection | A comparison, not a judgment. |
| Cost anomaly alerts | A threshold. Cost becomes an input to the error budget steward instead. |
| Certificate and secret expiry | A scheduled check. |
| Postmortem drafting, runbook upkeep | Useful, low stakes, and a by-product of the incident responder. |

## 10. Open questions

- Is the human and agent split in section 2 right?
- Are telemetry triage and the incident responder one station at two autonomy levels, or two stations?
- Does the change risk assessor feed the deployment guardian directly, or only inform a human?
- Which station has enough history today to be scored by replay?
- What are the deterministic limits around rollback and cutover?

## References

- [Harness components](ARCHITECTURE.md)
- [Evaluation and recovery checks](EVALUATION.md)

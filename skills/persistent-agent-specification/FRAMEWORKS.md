# Framework comparison

Research snapshot from 12 December 2026. Use these assessments to shortlist options. Verify every capability the decision depends on against current primary documentation. Record the edition, deployment mode, version where relevant, date checked and link. Distinguish documented support from tested behavior. Keep uncertain cells unverified.

## Legend

| Mark | Meaning |
| --- | --- |
| Provided | Ships with the framework and works without extra code. |
| Partial | A primitive or seam is supplied. You assemble the feature from it. |
| Bespoke | Nothing supplied. You build it or bring another tool. |
| Incompatible | The design or licence prevents it, or it works against the grain. |
| Unverified | Not confirmed in the sources reviewed. |

## Frameworks reviewed

| Framework | Altitude | Licence and status |
| --- | --- | --- |
| Pi Durable | Durable library | MIT, experimental. TypeScript. |
| Pi Durable on Cloudflare | Library plus host | Open SDK on a proprietary service. Integration in beta. |
| Deep Agents SDK | Harness kit | MIT. Python and TypeScript. |
| LangSmith Managed Agents | Managed host | Commercial, closed source, beta. Wraps Deep Agents. |
| OpenClaw | Finished assistant | MIT, foundation run, self-hosted only. |
| Hermes Agent | Finished assistant | MIT, self-hosted. Python. |

## Component matrix

| Component | Pi Durable | Pi Durable on Cloudflare | Deep Agents SDK | LangSmith Managed Agents | OpenClaw | Hermes Agent |
| --- | --- | --- | --- | --- | --- | --- |
| Schedules and timers | Partial | Provided | Bespoke | Provided | Provided | Provided |
| Channels and webhooks | Bespoke | Partial | Bespoke | Provided | Provided | Provided |
| Multi-client steering | Provided | Provided | Bespoke | Provided | Provided | Unverified |
| Checkpoint and resume | Provided | Provided | Partial | Provided | Partial | Unverified |
| Swappable state storage | Provided | Incompatible | Provided | Incompatible | Partial | Partial |
| Agent loop | Provided | Provided | Provided | Provided | Provided | Provided |
| Per-agent constraint | Provided | Provided | Provided | Provided | Partial | Partial |
| Compaction | Provided | Provided | Provided | Provided | Provided | Provided |
| Long-term memory | Partial | Partial | Provided | Provided | Provided | Provided |
| Skills | Partial | Partial | Provided | Provided | Provided | Provided |
| Learning loop | Bespoke | Bespoke | Partial | Provided | Partial | Provided |
| Subagents | Partial | Partial | Provided | Provided | Provided | Provided |
| Sandbox | Partial | Partial | Provided | Provided | Partial | Provided |
| Human approval | Partial | Partial | Provided | Provided | Provided | Unverified |
| Per-user identity | Bespoke | Bespoke | Bespoke | Provided | Partial | Partial |
| Governance controls | Bespoke | Bespoke | Partial | Provided | Partial | Partial |
| Tracing | Partial | Provided | Partial | Provided | Partial | Partial |
| Evaluation | Bespoke | Bespoke | Partial | Provided | Unverified | Partial |
| Self-hosting | Provided | Incompatible | Provided | Incompatible | Provided | Provided |

## Notes on the cells

### Pi Durable

- Every step is a task that checkpoints. A tool reruns after a crash only if it declares that safe.
- Ships memory, SQLite, and JSONL storage, plus a conformance suite for your own backend.
- Each conversation stores its own model, tools, and instructions, and tools can be removed per conversation.
- No built-in subagents, memory product, or channels. Subagents take a few lines. Durable timers exist, but cron-style scheduling is yours.
- Hooks are the seam for approvals and policy. Telemetry contracts exist, and you bring the backend.

### Pi Durable on Cloudflare

- The host adds alarms and scheduling, hibernating WebSockets, and built-in tracing and logs.
- The SDK has channels and sandboxed execution, but wiring them to the Pi harness is your code.
- Storage is fixed to the Durable Object's SQLite. The hosted service cannot be self-hosted, though its open runtime runs on a single machine.

### Deep Agents SDK

- Durable execution comes from the underlying graph runtime, and you supply the checkpointer.
- Filesystem backends are pluggable: in-memory, disk, a persistent store, or a sandbox.
- Memory loads from files at startup. The agent can update them, but there is no automated review loop.
- Tracing and evaluation rely on the vendor's commercial service.
- No schedules, channels, or per-user identity without a server around it.

### LangSmith Managed Agents

- All components provided, by the vendor's account. The learning loop and governance claims are untested here.
- The managed layer is closed. Self-hosting and bring-your-own-cloud are reserved for enterprise plans.
- The exit path is exporting project files and running the open harness elsewhere.

### OpenClaw

- Built around a long-running gateway that owns sessions, channels, and approvals.
- Recovers eligible interrupted work after a restart, which is weaker than step-level checkpointing.
- Tools run on the host unless sandboxing is configured. Scheduled check-ins ship disabled.
- Nightly consolidation promotes facts to memory, but it does not write skills.
- Per-agent tool policies exist. The design remains a general assistant.

### Hermes Agent

- The learning loop is the core feature: a background review writes or updates skills after long sessions.
- Six execution backends, including containers and remote sandboxes.
- Roles, toolsets, and administrator-pinned configuration allow restriction. The design remains a general assistant.
- Trajectory export and batch runs support evaluation, but no scoring product is included.

## Where incompatibility matters

- **Storage and hosting lock-in:** both hosted options fix where state lives. Portability depends on exporting definitions, not state.
- **Subtractive constraint:** the two finished assistants can be restricted, but only by policy on top of a general design.
- **Confounded experiments:** a harness kit's built-in planning and filesystem are hard to isolate when measuring what each component contributes.

## Implications for a software factory

- The candidate stations (telemetry triage, vulnerability sentinel, review guardian, deployment guardian) share one shape: an event arrives, the agent investigates with mostly read-only tools, and it emits a verdict or proposed action.
- That suggests one shared chassis of the five layers, with stations differing only in tools, instructions, and permissions.
- Specify constraints, tracing, evaluation and recovery for each station. Choose checkpoint granularity according to the cost and safety of replay.
- Evaluation is bespoke at the library altitude and should be chosen first, since improvement over time depends on scoring real runs.
- For experiments, treat memory, compaction, tool surface, delegation, and the durability layer as variables. Fix one narrow task, change one component at a time, and measure completion rate, cost per finished task, and recovery after a forced crash.
- Order stations by blast radius. Read-heavy stations come first. The deployment guardian comes last, behind deterministic gates.

## Caveats

- Three of the six are pre-release: Pi Durable is experimental, and both hosted options are in beta. Interfaces may change.
- Cells for LangSmith Managed Agents rest on vendor claims. No latency, cold-start, or cost-per-task figures are published.
- Cells marked Unverified need a check against each project's own documentation before any decision.
- Other managed runtimes exist from the large cloud and model vendors. They were not assessed.

## References

- [Pi Durable announcement (Earendil)](https://earendil.com/posts/pi-durable/)
- [Run the Pi Durable harness on Cloudflare (changelog)](https://developers.cloudflare.com/changelog/post/2026-10-02-pi-harness/)
- [Cloudflare Agents documentation](https://developers.cloudflare.com/agents/)
- [pi-durable-cloudflare example repository](https://github.com/earendil-works/pi-durable-cloudflare)
- [How to Deploy Pi Agents with Pi Durable (Omnara)](https://www.omnara.com/guides/deploy-pi-durable-agents)
- [Deep Agents overview (LangChain docs)](https://docs.langchain.com/oss/python/deepagents.md)
- [Deep Agents backends (LangChain docs)](https://docs.langchain.com/oss/javascript/deepagents/backends.md)
- [LangSmith Managed Agents (DEV)](https://dev.to/paullovelace/langchain-launches-langsmith-managed-agents-persistent-agents-without-the-runtime-plumbing-2k05)
- [LangSmith Managed Agents (explainx)](https://explainx.ai/blog/langsmith-managed-agents-persistent-agents-studio-mda-free-plus-through-2026-december-2026)
- [Agent Harnesses, Unfolded (DEV)](https://dev.to/amananandrai/agent-harnesses-unfolded-openclaw-vs-hermes-agent-vs-pi-vs-deepseek-harness-3a8k)
- [OpenClaw Architecture (Atlantic.Net)](https://www.atlantic.net/cloud-platform/openclaw-architecture/)
- [Hermes Agent documentation](https://hermes-agent.nousresearch.com/docs)
- [OpenClaw vs Hermes Agent (Composio)](https://composio.dev/content/openclaw-vs-hermes-agent)

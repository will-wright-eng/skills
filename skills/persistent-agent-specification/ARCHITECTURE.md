# Persistent agent architecture

## 1. Summary

- A persistent agent is assembled from the same small set of components, whatever the vendor. Products differ in which components they hand you, which they leave for you to build, and who owns the storage.
- Those components fall into five layers: triggers, durable execution, the agent loop, the execution environment, and observability with evaluation.
- Products sit at different altitudes. A library gives you one or two layers and no opinions. A finished assistant gives you all five and many opinions.
- Altitude predicts fit. Low-altitude tools suit narrow, purpose-built agents, because you add only what the job needs. High-altitude tools suit general assistants, and constraining them means working against their design.
- For a software factory of narrow stations, the useful question about any framework is which components it provides, which are bespoke, and which it makes hard or impossible.

## 2. Terms

| Term | Meaning in this document |
| --- | --- |
| Harness | The software around a model: it builds the prompt, runs tools, stores the transcript, and trims context. |
| Durable | Work survives a process dying. Each step is checkpointed and resumes from the last checkpoint. |
| Persistent agent | An agent that runs without a person present: woken by events or schedules, holding state across runs. |
| Horizontal | General purpose. Broad tools (files, shell, browser), open-ended instructions. |
| Vertical | Purpose built. A narrow tool set, fixed instructions, a defined trigger and output. |
| Station | One vertical agent in a software factory, for example triage or a review guardian. |

## 3. Reference architecture: five layers

| # | Layer | Responsibility | Questions to ask of a framework |
| --- | --- | --- | --- |
| 1 | Triggers and surfaces | How work arrives and results leave: schedules, webhooks, chat channels, queues. | Can an event start a run with nobody present? Can several people reach the same agent? |
| 2 | Durable execution | Checkpointing, resume after a crash, timers, exactly-once submission, idle scale-down. | What happens to a tool call cut off mid-flight? Who owns the storage? |
| 3 | Agent loop and context | Model calls, tool calling, compaction, memory, skills, delegation to subagents. | Which opinions are baked in, and can each be removed? |
| 4 | Execution environment | Where tools act: local machine, container, remote sandbox. Credentials and network limits. | Is isolation enforced at runtime, or only requested in the prompt? |
| 5 | Observability and evaluation | Traces of every run, scoring against expected outcomes, feeding results back. | Can real runs be scored? Can a change be compared with the version before it? |

Three concerns cut across all five layers:

- **Identity:** whose credentials and whose memory apply when many people share one agent.
- **Governance:** approvals for sensitive actions, tool and model gateways, kill switches, audit logs.
- **Portability:** whether the agent's definition and state can leave the platform.

## 4. Component catalogue

These are the shared parts found, in some form, across the frameworks reviewed.

| Component | Layer | What it does |
| --- | --- | --- |
| Schedules and timers | 1 | Start a run at a time or interval, with no prompt from a person. |
| Channels and webhooks | 1 | Carry messages between the agent and chat apps, email, or other systems. |
| Multi-client steering | 1 | Let several people watch, join late, and redirect a running agent. |
| Checkpoint and resume | 2 | Store each step so a new process continues unfinished work. |
| State storage | 2 | Hold transcripts, tasks, and application state. May be fixed or swappable. |
| Agent loop | 3 | Reason, call a tool, read the result, repeat. |
| Per-agent constraint | 3 | Give each agent its own model, tools, and instructions. The basis of a vertical station. |
| Compaction | 3 | Summarize older turns so long conversations fit the context window. |
| Long-term memory | 3 | Facts and preferences that outlive a single conversation. |
| Skills | 3 | Procedures stored as files and loaded on demand. |
| Learning loop | 3 | The agent reviews its own runs and writes or revises skills and memory. |
| Subagents | 3 | Delegate a subtask to a child conversation with its own context. |
| Sandbox | 4 | Isolate code the agent runs, and limit what it can reach. |
| Human approval | Cross-cutting | Pause before a sensitive action and resume on a decision. |
| Per-user identity | Cross-cutting | Scope credentials and memory to the person who triggered the run. |
| Governance controls | Cross-cutting | Egress limits, gateways, kill switches, audit logs. |
| Tracing | 5 | Record model calls, tool calls, cost, and errors for each run. |
| Evaluation | 5 | Score runs against expected outcomes. |

## 5. Altitude and orientation

Frameworks sit at one of four altitudes. Higher altitude means more layers provided and more opinions baked in.

| Altitude | What you get | What you give up | Natural orientation |
| --- | --- | --- | --- |
| Durable library | Layers 2 and 3, minimal. Everything else is yours to build. | Time: you write the plumbing. | Vertical. You add only what a station needs. |
| Harness kit | Layer 3 with batteries: planning, filesystem, subagents, memory. | Clean isolation of what each built-in contributes. | Either. Defaults are general, and can be overridden. |
| Managed host | All five layers, operated for you. | Control of storage and runtime. Often closed source. | Vertical by configuration: an agent is a folder of files. |
| Finished assistant | All five layers, installed as a product. | The ability to remove behaviour cleanly. | Horizontal. Built to do anything for one person or team. |

General coding agents are the clearest horizontal case. Their primitives are files and a shell, which is why they apply to almost any task.

Two ways to make an agent vertical follow from this:

- **Additive:** start minimal and add the tools, instructions, and triggers one job needs. Nothing unexpected remains.
- **Subtractive:** start general and restrict by policy. This works to a degree, but behaviour the design assumes (broad tools, self-edited memory, self-started runs) stays present underneath.

## References

- [Framework research and sources](FRAMEWORKS.md)

# Portable skill frontmatter

Use **`name` and `description`** by default for original skills. Both clients use them to identify skills and decide when to load them. Put the trigger first and keep argument syntax, examples, and workflow instructions in the Markdown body.

Example for `skills/review-migrations/SKILL.md`

```yaml
---
name: review-migrations
description: Use when reviewing database migrations for compatibility with older application versions. Flag unsafe rollout order and suggest checks.
---
```

## Shared fields

The Agent Skills specification defines six top-level fields. Both tested clients accepted all six together. Only the first two have a documented role in discovery across both clients.

| Field | Portable format | How to use it |
| --- | --- | --- |
| `name` | Required string, 1–64 characters | Match the directory name. Use lowercase letters and digits with single hyphens between words. |
| `description` | Required string, 1–1,024 characters | Say when to use the skill and what it does. Include the phrases users are likely to type. |
| `license` | Optional string | Give the license or point to a bundled license file. |
| `compatibility` | Optional string, 1–500 characters | State prerequisites such as a CLI or network access. Check essential prerequisites in the workflow. |
| `metadata` | Optional map of string keys to string values | Store catalog data. Quote values such as version numbers to keep them strings. |
| `allowed-tools` | Experimental space-separated string | Omit by default. Claude Code can preapprove tools. Codex documents no equivalent guarantee for this field. |

## Catalog metadata

Original skills record the author, the category from the README, and a short summary for skill lists. Keep trigger phrases in the top-level `description`. Add `compatibility` when a workflow depends on particular tools or access, and distinguish optional tools from requirements.

```yaml
metadata:
  author: will-wright-eng
  category: Design & Documentation
  short-description: Build or audit a CONTEXT.md glossary
```

## Client differences

- **Invocation.** Claude Code uses `disable-model-invocation: true` in frontmatter. Codex uses `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. There is no shared field for manual-only invocation.
- **Arguments.** Claude Code uses `argument-hint` for autocomplete. Put required and optional inputs in the body so both clients can read them. Keep trigger phrases in `description` because `when_to_use` is a Claude Code extension.
- **Permissions.** Treat `allowed-tools` as a client-specific preapproval mechanism. It cannot enforce a shared restriction on what the skill may do.

## Verification

Run `bash scripts/validate_skill.sh skills/*/` for spec validation and `claude plugin validate ./skills` for Claude Code validation. The repository checks originals as written and removes known Claude Code extensions only from temporary copies of replicated skills.

Local checks used temporary skill directories with Claude Code 2.1.346 (`claude plugin validate`) and Codex CLI 0.177.4 (app-server `skills/list`). These checks covered loading and listing. They did not exercise tool permissions or model selection.

- Both accepted the two-field example format and a fixture with all six fields.
- Codex inferred a missing name from the directory despite its documentation requiring both fields. A missing description produced a Codex error and a Claude Code warning. Always supply both.
- Codex exposed `metadata.short-description` as `shortDescription`. Claude Code documents no behavior for metadata entries.
- Codex listed a skill containing `argument-hint`. Strict spec validation rejects that field, and listing alone says nothing about autocomplete support.

## References

- [Agent Skills specification — frontmatter](https://agentskills.io/specification#frontmatter)
- [OpenAI — Build skills](https://developers.openai.com/codex/skills)
- [Claude Code — Skill frontmatter](https://code.claude.com/docs/en/skills#frontmatter-reference)

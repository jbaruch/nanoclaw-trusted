---
alwaysApply: false
applyTo: "** — after context compaction or when persona context is missing"
---

# Identity — Compaction Recovery

`jbaruch/nanoclaw-core` `rules/core-behavior.md` **Identity** requires rereading SOUL.md after compaction. This rule adds the path and the triggers.

## Recovery action

Re-read `/workspace/global/SOUL.md`. This restores tone, communication style, and persona-specific behaviors that compaction stripped.

## When to re-read

- On the first turn after detecting a compaction event in the transcript
- On any turn where the agent notices it lacks persona context it would normally have

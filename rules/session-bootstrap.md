---
alwaysApply: false
applyTo: "** — at session start (on the first interactive turn before answering), for bootstrap sentinel checks, and for scheduled-task registration"
---

# Session bootstrap

## When

- Scheduled-task prompts contain the host marker `[SCHEDULED TASK -`.
- Interactive sessions bootstrap before answering the first user prompt, after the host's `SessionStart` hook supplies context.

## Action

- For scheduled-task prompts, the first tool call is the task skill, with no bootstrap reads.
- After the task skill, invoke `Skill(skill: "tessl__trusted-memory")` Step 1 for registration only.
- For interactive sessions, invoke `Skill(skill: "tessl__trusted-memory")` Step 1. It keeps the memory reads and registration that the hook does not replace, and falls back to reading the runbook and today's group log when their content was not injected.

## Sentinel ownership

- The skill owns the sentinel check and the single `register-session.py` call; scheduled prompts skip the check.
- Sentinel `/tmp/session_bootstrapped` stores the resolved current session identity; its lookup contract is in the state-shape reference below.
- For interactive sessions, re-bootstrap on a missing or mismatched sentinel; skip on a match.
- Do NOT read or write the sentinel by hand.
- A hand-written value does NOT satisfy the session-id contract.

## Reference

- Sentinel and state shape: `skills/trusted-memory/state-schema.md`.

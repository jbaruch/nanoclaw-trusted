---
alwaysApply: true
---

# Reply Threading

`jbaruch/nanoclaw-core` `rules/telegram-protocol.md` **Reply threading** requires `reply_to` on every `mcp__nanoclaw__send_message` response to a user message. Background-agent results count as responses. Scheduled-task output has no user message to thread against.

## Heartbeat matching contract

Heartbeat tracks unanswered messages by walking outbound IDs and matching each one's `reply_to` against the inbound queue. An outbound message without `reply_to` is invisible to the match.

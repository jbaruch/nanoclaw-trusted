---
alwaysApply: true
---

# Async Tasks — Extended Protocol

`jbaruch/nanoclaw-core` `rules/core-behavior.md` **Async Tasks** and `rules/telegram-protocol.md` **Acknowledgement** cover reactions and the background `Agent`. See core `rules/default-silence.md` **Scheduled wakes** for no acknowledgement and no output on silent success. This rule adds the trusted-tier parts.

## Background agent prompt

Tell the background agent to send results via `mcp__nanoclaw__send_message` with `reply_to` set to the original `<message id="...">`.

## Post-compaction

Do NOT resume an async task inline. Restart with a fresh background agent.

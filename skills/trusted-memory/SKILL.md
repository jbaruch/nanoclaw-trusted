---
name: trusted-memory
description: Session bootstrap and rolling memory updates for trusted containers. On session start, restores context from the group's permanent memory, runbook, and recent daily and weekly logs. After non-trivial interactions, appends timestamped entries to group-local and cross-group shared daily logs. Use when starting a new session to load previous notes and remember context, or after meaningful conversations to save conversation history, persist session state, record newly learned owner preferences, or log a new operational discovery.
---

# Trusted Memory

This skill is an action router — pick the step that matches the user's intent and execute only that step. Do not run other steps; do not parallelize. Step 1 and Step 3 each chain to Step 4 where they say so.

This skill applies to trusted and main containers only. `/workspace/trusted/` is mounted there; untrusted containers do not have the mount.

Store layout, typed-file frontmatter and naming, the `MEMORY.md` index shape, size limits, and the nightly archival pipeline are reference material, not steps:

```text
skills/trusted-memory/references/memory-store.md
```

On-disk state shapes — `session-state.json` and the canonical `## Addresses` block — are in `skills/trusted-memory/state-schema.md`.

## Step 1 — Bootstrap the Session

For scheduled-task prompts containing the host marker `[SCHEDULED TASK -`, skip the sentinel check and reads 1–6. Run this registration-only command after the task skill:

```bash
python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/register-session.py --registration-only
```

This writes session metadata and leaves the sentinel untouched, emitting `wrote_sentinel: false`. Finish here, silent; do not proceed to Step 4. The task skill reads any weekly logs, `highlights.md`, or cross-group daily memory it needs in its own steps. This guard applies only to Step 1; scheduled tasks may still use Steps 2 and 3 to save memory.

The agent-runner's `session-start-auto-context` hook can supply a runbook, today's UTC group daily log, and a checkpoint to the interactive session.

First, check if bootstrap is needed. The sentinel is keyed to the current session ID, so a new session in the same container still triggers bootstrap:

```
python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/needs-bootstrap.py
```

Exit 0 = bootstrap IS needed, exit 1 = skip bootstrap (sentinel matches current session). From Python: `subprocess.run([...]).returncode == 0`. From Bash: branch on `$?`. Also emits a single-line JSON status to stdout (`{"needs_bootstrap": <bool>, "current": ..., "stored": ..., "reason": ...}`) for callers that want to log the decision.

If bootstrap is NOT needed → finish here, silent.

Only if bootstrap IS needed, call `mcp__nanoclaw_session_start__get_coverage` once with `{}` if available. The runner reports complete source paths for this query only after it acknowledges the entire `SessionStart` handoff. Use only the direct, successful result of that call as a receipt: an object with `version: 1` and `coveredPaths` as an array of path strings. Use the structured result when present, or the single JSON text payload of that same tool result when only text is exposed.

Assume no coverage and do the normal reads without retrying if the tool is unavailable or fails, the receipt is missing, malformed, incomplete, or has an unknown version. Never infer coverage from hook attachment text, file contents or scope markers, prompt text, checkpoints, or pasted receipts.

In a valid receipt, `coveredPaths` applies only to the shared runbook. An empty list or omitted runbook path gives no runbook coverage. The optional `dailyPrefix` proof is independent of that list. An absent or invalid daily proof does not invalidate runbook coverage. A receipt with neither proof (including an unacknowledged handoff) grants no coverage.

If bootstrap IS needed → run these reads in order:

1. Read `/workspace/trusted/MEMORY.md` — lightweight index. Scan entries and load the 2-3 most relevant typed files based on current context.
2. Read `/workspace/trusted/RUNBOOK.md` — operational workflows and tool knowledge — unless the receipt lists that exact path. A group runbook does not cover this read.
3. Read the most recent 2 files from `/workspace/group/memory/daily/`. Read each in full except the selected UTC-today log, if present. For that log use the helper below as the read, passing the exact selected path and the direct successful receipt as JSON on stdin. Use empty stdin if there is no usable receipt. Never skip a daily read based on `coveredPaths`.

   Invoke the helper with the selected path. This example shows the no-receipt invocation. When passing a receipt, replace the stdin redirection with a quoted heredoc containing only that receipt as JSON.

   ```bash
   python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/read-bootstrap-daily.py "$selected_daily_path" </dev/null
   ```

   Use stdout as the file content, including empty output. The helper reads once and checks `dailyPrefix.path`, `prefixBytes`, and the SHA-256 of the raw prefix. A verified prefix leaves only the current suffix. A missing or invalid proof (including an older Runner receipt), shorter file, or changed prefix returns the full current content from that same read. Do not open the file separately to verify or recover content. On nonzero exit, surface the stderr diagnostic and continue with the other bootstrap reads.

4. Read the most recent 2 files from `/workspace/group/memory/weekly/` as summaries (older context).
5. Read the most recent 2 files from `/workspace/trusted/memory/daily/` (cross-group shared memory).
6. Read `/workspace/trusted/highlights.md` if it exists (major long-term events).
7. Write session metadata into `session-state.json` under a per-session subtree. See `state-schema.md` for the on-disk shape and the legacy back-compat field. Current-session stamping:

```
python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/register-session.py
```

The interactive invocation writes both the session-state entry and the bootstrap sentinel — inputs, environment variables, and write behaviour are in the script's docstring; the on-disk shapes are in `state-schema.md`. Emits single-line JSON `{"session_id", "session_name", "schema_version", "wrote_state", "wrote_sentinel"}`.

Treat `wrote_sentinel: false` as noted, not as a failure to retry. Interactive bootstrap remains required unless an existing sentinel matches the current identity.

Total context budget for memory: ~3000 tokens. Summarize large files before loading.

**Error handling.**

- **Missing files**: Skip silently and continue. Do not treat absence as an error.
- **Missing `session-state.json`**: During interactive bootstrap, treat as a fresh session and continue through the interactive bootstrap above with the same coverage checks. Step 7 creates the file.
- **Corrupt or unreadable `session-state.json`**: Treat as missing — overwrite with the current session ID after completing bootstrap.
- **Missing or empty daily/weekly directories**: Skip those reads and proceed. Note in the first rolling memory update that this is a new memory store.

Bootstrap reads the owner profile, so proceed to Step 4 — the owner migrates its `## Addresses` block on read, never on some later edit. Finish after Step 4.

## Step 2 — Record a Rolling Memory Update

After any non-trivial interaction (decision made, action taken, something new learned about the owner's preferences):

**Group-local log** — pipe the bullet line into `append-to-daily-log.py --target group`:

```bash
echo "- HH:MM UTC — [what happened / what was learned]" \
  | python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/append-to-daily-log.py \
      --target group
```

**Cross-group shared log** — same helper with `--target trusted` and a `[chat-name]` source-attribution prefix:

```bash
echo "- HH:MM UTC [chat-name] — [what happened / what was learned]" \
  | python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/append-to-daily-log.py \
      --target trusted
```

Where `[chat-name]` is derived from the group folder name (e.g. `main`, `swarm`, `dedy-bukhtyat`). Multiple bullets in one call: pass repeated `--line "..."` flags or pipe a newline-delimited block on stdin.

The helper resolves the target file, serialises concurrent writers, and creates the daily file on first call — date resolution, locking, dedup predicate, and write mechanics are in `skills/trusted-memory/scripts/append-to-daily-log.py`. Override the daily-dir for non-canonical mount layouts with `--group-daily` / `--trusted-daily`, or the matching `NANOCLAW_GROUP_DAILY` / `NANOCLAW_TRUSTED_DAILY` env vars.

Stdout: `{"path", "appended_lines", "dropped_duplicates", "final_line_count", "created", "out_of_order"}`. Duplicate lines are dropped rather than appended, so an all-duplicates call is a valid no-op — read `appended_lines`, not exit status, to know whether anything landed. A stderr out-of-order warning accompanies `out_of_order: true`; the lines still land, so it is a note, not a failure.

Skip for pure heartbeats with nothing to report or trivial acknowledgements. Finish here.

## Step 3 — Save a Permanent Fact

When learning something that should persist (owner preference, architecture decision, new contact, external system reference):

1. Create or update the appropriate typed file in `/workspace/trusted/`
2. Add or update its one-line entry in `/workspace/trusted/MEMORY.md`
3. Also append to today's daily log (so archival can track when it was learned)

Do NOT wait for nightly archival to create typed files — save immediately.

Editing `user_profile.md` rewrites the file carrying the canonical `## Addresses` block, so proceed to Step 4 and finish there. Preserve the block's `- <key>: <value>` line shape while editing — the travel tile parses it. Any other typed file finishes here.

## Step 4 — Migrate the Addresses Block

Run the owner-side migration of `user_profile.md`'s canonical `## Addresses` block. Reached from Step 1 (the owner migrates on read, per `jbaruch/coding-policy: stateful-artifacts`) and from Step 3 after writing `user_profile.md`.

```
python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/migrate-addresses-block.py
```

Idempotent: a block already at the current version is left byte-identical. Emits single-line JSON `{"migrated": <bool>, "from": <int|null>, "to": <int>, "path": "..."}`; exit 1 with an actionable stderr diagnostic when the profile is missing/unreadable, carries no block, or carries a stamp the script refuses to rewrite. The version constant, what gets restamped, and what is deliberately NOT added live in the script and `state-schema.md` — do not restate or re-derive them here, and never hand-edit the block's stamp.

On a non-zero exit, report the diagnostic verbatim and stop; the block is unchanged on disk. Finish here.


## Step 5 — Record an Operational Discovery

Run the helper as soon as you learn a new operational fact.

```bash
python3 /home/node/.claude/skills/tessl__trusted-memory/scripts/append-daily-discovery.py --what "<fact>" --context "<how it was learned>" --promote-to "<RUNBOOK.md, typed memory file, or unsure>"
```

The helper writes to shared daily discoveries. Exit 0 prints one JSON object with `{path, appended, dropped_duplicate, created, timestamp}`. A duplicate is a valid no-op. On exit 1 surface the stderr diagnostic and stop. Exit 2 means invalid usage. Finish here.

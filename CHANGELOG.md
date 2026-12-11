# Changelog

## 0.1.150 — 2026-12-11

- fix(humanize): decide what the reader needs before the style pass (#155)

## 0.1.149 — 2026-12-07

- Read only verified daily-log additions at startup (#153)

## 0.1.148 — 2026-12-07

- chore(deps): update jbaruch/coding-policy digest to 464ad35 (#152)

## 0.1.147 — 2026-12-06

- docs(trusted): reuse complete SessionStart file coverage (#151)

## 0.1.146 — 2026-12-06

- docs(trusted): remove duplicate protocol guidance (#150)

## 0.1.145 — 2026-12-05

- fix(google): point OneCLI diagnostics at the host (#148)

## 0.1.144 — 2026-12-05

- test(system-status): Verify state-031 reader compatibility (#147)

## 0.1.143 — 2026-12-04

- docs(mail): Update Trusted state references (#146)

## 0.1.142 — 2026-12-03

- docs(system-status): describe updated Mini worker limits (#145)

## 0.1.141 — 2026-12-03

- docs(history): describe Telegram chat username after state-030 (#144)

## 0.1.140 — 2026-11-30

- Upgrade CI to Python 3.15.2 (#142)

## 0.1.139 — 2026-11-30

- Keep CI on Python 3.11 with patch updates (#141)

## 0.1.138 — 2026-11-30

- chore(deps): update non-major dependencies (#139)

## 0.1.137 — 2026-11-30

- Keep trusted tool contracts with their owning skills (#140)

## 0.1.136 — 2026-11-30

- chore(deps-dev): bump ruff from 0.17.4 to 0.17.5 (#137)

## 0.1.135 — 2026-11-18

- chore(deps): make Renovate the only dependency scanner (#135)

## 0.1.134 — 2026-11-17

- chore(deps-dev): bump ruff from 0.17.3 to 0.17.4 (#126)

## 0.1.133 — 2026-11-17

- docs(rules): merge duplicate trusted rules; schema to reference (#129)

## 0.1.132 — 2026-11-15

- fix(trusted-memory): skip the bootstrap on scheduled wakes (#130)

## 0.1.131 — 2026-11-15

- chore: refresh the Tessl-generated ignore block (#131)

## 0.1.130 — 2026-11-09

### Abstracts go through cfp-abstract as one text (#124)

`rules/humanize-outbound-prose.md` now covers a talk abstract or session description he rewrites or publishes, another speaker's included: run `tessl__cfp-abstract` before the blog-writer pass, keep the other speaker's facts and claims, and write one abstract text even when the form splits Summary and Description. On 2026-11-06 a PortCon abstract went through five versions without cfp-abstract and came back as Summary + Description.

## 0.1.129 — 2026-11-08

### Return every page from the Tasks list reads (#122)

`google-tasks.py list` and `list-tasklists` returned only Google's first page (20 tasks by default) and never followed `nextPageToken`. On 2026-11-08 My Tasks held 32 tasks, so 12 never reached the morning brief, including an overdue one. Both list ops now follow `nextPageToken` and print one resource with all `items` and no token. The output shape is unchanged for lists that fit on one page.

## 0.1.125 — 2026-10-21

### Reuse the current Claude Code session for memory bootstrap (#117)

The sentinel reader and writer now share one identity resolver: explicit legacy session IDs retain precedence, with Claude Code's current session ID as fallback. Repeated calls in one session skip bootstrap, and a changed or missing identity still requires it. The sentinel and session-state formats stay unchanged.

## 0.1.121 — 2026-10-19

### Anchor system-status stuck-task detection on the run's reference time

`system-status-checks.py` found stuck tasks with SQLite's wall clock (`datetime('now', ?)`) while the rest of the report honored `--now-utc`, and it compared the stored ISO `next_run` (`T` separator, `Z` suffix) as text against SQLite's space-separated output. A same-day overdue task therefore never counted as stuck. The query now takes the run's reference time and normalizes `next_run` with `datetime()`. Its tests pin `--now-utc`, use the stored ISO shape, and cover a task inside the grace window. Surfaced while reviewing the ruff 0.17 bump (`jbaruch/nanoclaw-trusted#112`), split out so that bump stays a focused dependency change.

## 0.1.120 — 2026-10-19

### Humanize email drafts before posting them (`jbaruch/nanoclaw#1019`)

New conditional rule `humanize-outbound-prose`, scoped to drafting prose the operator will send under their name. Email drafts the agent wrote for the operator read like AI output, and the operator increasingly sends them as written. Before posting any email draft, or other prose the operator will send under their name to someone else, the agent now runs `jbaruch/blog-writer`'s humanization pass (`tessl__blog-writer`) on it, keeping the draft's format, language and purpose and changing wording, never facts. blog-writer's scoped-edit route already treats an email as its own artifact; the rule names only the typed skill call and leaves that routing to the skill. `jbaruch/nanoclaw#1020` installs blog-writer in the main and trusted tile baselines, the same tiers that load this plugin; this rule shipped after that deployed, so it never names a skill a container lacks. If the skill is missing anyway, the draft is posted with a line saying the pass did not run. `tessl.json` declares `jbaruch/blog-writer` at `latest`, as every `jbaruch/*` dependency floats, so the plugin this rule calls is a declared dependency of the repo. Chat replies to the operator are out of scope, and no personal blog-writer identity is installed in containers yet, so voice calibration reports `not applicable` while the anti-pattern catalog and structural passes still run.

## 0.1.114 — 2026-09-23

### Trim skill descriptions that carry implementation detail (#965 sibling)

`google-ops` 509→266 B and `trusted-memory` 542→498 B. The skill listing rides the prompt on every interactive turn while SKILL.md bodies load only on invocation, so script invocation syntax and file manifests cost bytes every turn and buy nothing at discovery time. `google-ops` loses the `google-calendar.py` / `google-tasks.py` command forms and the Bearer-injection note from its description; both are already documented in the skill body. Trigger phrasing is unchanged.

## 0.1.110 — 2026-08-28

### Re-derive `docs/skill-execution-order.md` from what ships today (`#100`)

The doc still listed `check-orders` under Nightly Housekeeping, but patching that one line would have made a single line accurate inside a narrative that was wrong end to end — which is what `#100` asked to avoid.

Re-derived instead. Every skill the step-numbered narratives described has left this plugin: `heartbeat` / `morning-brief` / `check-calendar` to `nanoclaw-admin`, `check-travel-bookings` to `nanoclaw-travel`, `check-cfps` to `nanoclaw-conferences`, `check-watchlist` to `nanoclaw-media`, `check-orders` retired with the overlay, `nightly-housekeeping` split into 11 sub-skills by `jbaruch/nanoclaw#404`, and `task-tz-sync` gone from every repo in the fleet. This plugin ships `google-ops`, `status`, `system-status`, and `trusted-memory`, and **none declares `cadence:` frontmatter** — so the doc's "cron-driven trusted-tier flows" premise was false, not merely stale.

The narratives are replaced by a table of where each skill went, plus the `scheduled_tasks` query that reads the live cadence set. A chain spanning four repos cannot be kept current from inside one of them, which is exactly how the previous version rotted under its own currency note; the fix is to stop trying rather than to renumber.

The shared-state table stays — `#100` called it the authoritative part — but as an index of owning plugins rather than a second copy of their contracts. The column names the plugin, not the owner skill: `stateful-artifacts` puts the single-owner-skill declaration in that plugin's own `state-schema.md`, and naming it a second time from here is how this file went stale before. `session-state.json` is the exception, spelled out in full because its authority lives in this repo. `session-state.json`'s owner skill is this plugin's `tessl__trusted-memory` (contract in `skills/trusted-memory/state-schema.md`, implemented by `register-session.py`); `calendar-state.json`, `morning-brief-pending.json`, and `system-health-dismissed.json` are `nanoclaw-admin`'s; `cfp-state.json` is `nanoclaw-conferences`'. Added a note that cross-trust-tier skills belong under `/workspace/state/<skill-name>/` instead, since `/workspace/group/` is RO for untrusted.

A new section records what this plugin's own four skills actually touch, with each skill's role. The currency note is gone: it existed to disclaim content that no longer exists.

Two review findings corrected the first draft. It credited `system-status` with `/workspace/group/system-health-dismissed.json` on the strength of a filename grep that had in fact matched that skill's own "What this skill is NOT" disclaimer — the file is `nanoclaw-admin` `heartbeat`'s, and `system-status` writes no file at all, emitting its report on stdout. The draft also labelled its table a reader/writer contract while giving only plugin names and per-repo reference counts, which do not establish ownership. Counts are gone: the table is now explicitly an index, pointing at the plugin whose owner skill holds each contract, because `coding-policy: stateful-artifacts` puts the schema next to the owner skill and a second copy of a four-repo contract maintained from inside one repo is the exact rot this rewrite is undoing. Non-owner writers are recorded as such rather than as co-owners: admin's `heartbeat` and `check-email` write individual fields on `session-state.json` under a mandatory `fcntl.LOCK_EX` on the `.lock` file, and writing a field is not schema ownership — the shape change stays the owner skill's, and readers meeting an unrecognised `schema_version` take their no-usable-prior-state path. `travel-db.json` is not in the trusted row: its only mention in this plugin is a prose note about the travel plugin's own use, not a read. `/workspace/group/memory/` is read **and** write, since `append-to-daily-log.py` writes `memory/daily/<UTC-today>.md`.

## 0.1.109 — 2026-08-18

### Chore — commit `tessl.json` as the dependency manifest it is

`.gitignore` excluded `tessl.json`, so the repo carried no committed declaration of what it depends on, and `hooks/check-tessl-latest.sh` in `jbaruch/coding-policy` — the deterministic enforcement for the Runtime-Managed Manifest Carve-Out — took its "no manifest, not a consumer" silent no-op path every session. With nothing watching, the untracked local manifest drifted to `"mode": "vendored"` with literal version pins.

The manifest is now committed and `"mode": "managed"`. Every `jbaruch/*` dependency floats at `latest` under the carve-out; `finsi/codex-review` is third-party and stays pinned, with its renewal cadence recorded in `README.md`. The ignore file keeps the manifest out of the published package.

<!-- Top entries are un-headed `### ` blocks. The publish pipeline's
     `stamp-changelog` step inserts the `## <version> — <date>` heading above
     them before publishing — do not add it manually (jbaruch/coding-policy:
     context-artifacts). -->

## 0.1.107 — 2026-08-17

### Added — `home_metro`, so the travel brief stops nagging about a surgery

`Alice's surgery`, September 16–17, Nashville. The travel-bookings brief listed it under "nothing booked" — technically true, and useless: it is a placeholder trip filed in TripIt to block the day so the scheduling skills see it. There is no flight to book to the city you live in.

The `## Addresses` block goes to `schema_version: 2` with one new optional key, `home_metro`, spelled the way TripIt labels a trip destination (`Nashville, TN`). `jbaruch/nanoclaw-travel@0.2.116` compares each trip's destination against it and skips the local ones (`jbaruch/nanoclaw-travel#271`). Repeat the line to name more than one label — the value carries its own comma, so packing a separator into one value would be ambiguous.

Additive, so the reader needed no change to keep working: an absent `home_metro` means no trip is treated as local, which is exactly what the brief did before. That is also the rollout order `stateful-artifacts` asks for — the reader accepting v2 shipped first, and only then does a block get stamped v2.

The owner-side migration is `scripts/migrate-addresses-block.py` — restamp the block, touch no values, add no `home_metro` line, refuse a stamp above what this writer knows rather than downgrade it. It is a script and not a paragraph of instructions because a fixed parse of a fixed block is the definition of deterministic, and it runs from Step 1 (Bootstrap), so the block migrates when the owner READS it rather than whenever someone next happens to edit the profile. Idempotent, so running it every session costs nothing. It also refuses to stamp a block missing a required key — a record claiming the current shape while missing it sends readers down their block-is-readable path to find nothing, which is worse than the honest old stamp. Seventeen tests pin it, and the key table now marks required versus optional.

`SKILL.md` also stopped paraphrasing its own scripts. It described `register-session.py`'s two-write atomicity, `append-to-daily-log.py`'s lock mechanics and date resolution, and the dedup predicate down to whitespace normalization — every one of them a second copy of what the script already says, in a file that loads on every session. What survives is the contract: what to run, what comes back, and the two outcomes that actually change what the agent does next (an unwritten sentinel re-bootstraps; an all-duplicates append is a valid no-op). The `session-start-auto-context` incident note went to where incident notes go.

`SKILL.md` picked up the authoring shape it never had (#95, closed here): the action-router preamble it was missing, flat `## Step N` headings for the four things it actually does, explicit finish/chain between them, and the store layout, typed-file conventions, size limits, and archival pipeline moved to `references/memory-store.md` — reference material that was never a step. 175 lines down to 111.

The versioning section carried a line saying readers do not inspect `schema_version`. They do now, and the same PR that added the key made the travel side gate on it, so the section says what is true: deploy the reader that accepts a version before stamping a block with it. Two stale references fixed while in there — the reader has lived at `skills/drive-engine/home_address.py` since the drive-planner rename.

## 0.1.97 — 2026-07-18

### Add — `google-ops` skill: native Google Calendar/Tasks reads for trusted-tier verification (`jbaruch/nanoclaw-admin#456`)

Adds a `google-ops` skill holding the read-only Google op trio (`google-rest.py` transport + `google-calendar.py events-list` + `google-tasks.py list-tasklists`/`list`/`get`) so trusted containers resolve the `ground-truth-trusted.md` verification matrix natively, without co-loading the whole `nanoclaw-admin` tile. `ground-truth-trusted.md` repointed to the `tessl__google-ops` mount and its "needs the heartbeat mount" section rewritten (Calendar/Tasks are trusted-baseline now; only Gmail stays admin-only). Gmail intentionally excluded; the admin-side single-source repoint follows in `nanoclaw-admin`.

## 0.1.93 — 2026-07-17

### Fix — retire Composio rules; rules pointed agents at tools that no longer exist (`#79`)

`jbaruch/nanoclaw#793` (closing `#639`, merged `5f9becc6`) removed the Composio
MCP server from every container, so `mcp__composio__*` no longer resolves.
Several rules here still instructed agents to reach for it — including
`composio-vs-agents`, which was `alwaysApply: true` and therefore burned
context in every trusted container on every turn teaching a dead pattern.
Google (Calendar, Gmail, Tasks, Drive) now runs over native Google REST
brokered by the OneCLI gateway, which injects and refreshes the OAuth Bearer
on the wire so no credential sits in the container (`jbaruch/nanoclaw#638`);
GitHub is the `gh` CLI with a forwarded `GITHUB_TOKEN`.

**Deleted** `rules/composio-vs-agents.md` — its entire subject is gone. The
"single call vs spawn an `Agent`" judgment was not re-cut provider-neutrally:
the rule of thumb it taught (one call with a clear answer → direct tool; think
between steps → `Agent`) is generic agent-design sense that needs no always-on
rule to enforce. Re-cut it as its own rule if field evidence says otherwise.

**`rules/ground-truth-trusted.md`** — verification table now names the native
REST ops (`google-calendar.py events-list`, `google-tasks.py list`/`get`, the
sanitizing Gmail-fetch path), citing `jbaruch/nanoclaw-admin`
`rules/google-access.md` as the authority for op names and arg conventions
rather than restating them (`coding-policy: script-as-black-box`). A new
availability section records a gap found while writing this: the gateway grants
Google to both main and trusted, but the op scripts ship in `nanoclaw-admin`,
which `selectTiles` (`jbaruch/nanoclaw` `src/container-runner.ts`) installs as
baseline on **main only** — a trusted non-main container has a Google-capable
gateway and no scripts to drive it unless `tessl__heartbeat` is co-loaded via
its group's `containerConfig`. Naming the scripts unconditionally would have
reproduced the exact defect this issue is about under a new tool name, so the
rule tells the agent to report the claim unverified when they are absent.

**`rules/github-data-via-gh.md`** — `applyTo:` drops its Composio half;
`## Composio as Fallback Only` becomes `## No Fallback`. `gh` is not "preferred
over Composio" any more, it is the only path. The sub-agent note loses the
"sub-agents can't reach Composio MCP" caveat, which the move to CLI/script
surfaces makes moot.

**`rules/container-trust-levels.md`**, **`docs/trust-tier-capabilities.md`**,
**`docs/skill-execution-order.md`** — capability matrix restated around what
exists. The untrusted tier's "No Composio" line is reworded, not dropped: the
tier gating is still real, only its subject changed — untrusted is gated out of
Google by OneCLI `secretMode=selective`, which refuses with `access_restricted`.

Surface sync per `coding-policy: context-artifacts`: `.tessl-plugin/plugin.json`
rules array (26 → 25), README rules table (`composio-vs-agents` row removed,
`github-data-via-gh` description rewritten), this entry. Historical CHANGELOG
entries left alone as archive.

## 0.1.89 — 2026-07-08

### Chore — migrate legacy `tile.json` to `.tessl-plugin/plugin.json` (`#67`)

`tessl plugin lint` warned the `tile.json` manifest form was deprecated with
removal planned. `tessl plugin migrate` converted the manifest verbatim
(name, version, description, `private` flag, 3 skills, 26 rules; the unused
`entrypoint` field dropped) and `tile.json` is removed — lint now reports the
plugin valid with no deprecation warning. Residual package-sense "tile"
wording reconciled to "plugin" where it named the manifest or the
`tessl plugin lint` command: the publish workflow's lint step and comments,
`.gitignore`, `pyproject.toml`, `docs/skip-summary-schema.md`, `conftest.py`,
a script docstring, and the stale `tile.json` references in
`.github/copilot-instructions.md`. NanoClaw's own "tile" domain vocabulary
(cross-references to the core/admin/travel packages, the `tessl__promote-tiles`
skill, the `publish-tile.yml` filename) is left intact. Adds the
`.tesslignore` required by `context-artifacts` to keep CI, test, and dev-only
artifacts out of the published plugin (`tessl plugin pack` confirms the
shipped set is unchanged — only `rules/`, `skills/`, `README.md`, and the
manifest).

## 0.1.88 — 2026-07-08

### Docs — refresh `.github/copilot-instructions.md` to current repo policy (`#68`)

Three stale claims steered cloud agents wrong: "every rule uses
`alwaysApply: true`" (nine rules now use `alwaysApply: false` + `applyTo`
per `jbaruch/coding-policy: rule-frontmatter`), "CI is ruff + pytest"
(the pyright gate landed in `#55`), and "add CHANGELOG entries under
`## Unreleased`" (the stamp-changelog step expects un-headed `###` blocks).
Repo-layout section also caught up with reality: the three newer
trusted-memory scripts, their test files, `pyrightconfig.json`, and the
publish workflow's actual step order.

## 0.1.87 — 2026-07-07

### Skills — adopt `/status` from nanoclaw-core (`jbaruch/nanoclaw-trusted#71`, `jbaruch/nanoclaw-core#68`)

nanoclaw-core ships into every container, so its `/status` skill ("no access restrictions") let untrusted-group participants enumerate workspace mounts, group-folder filenames, IPC presence, and container restart timing — reconnaissance the untrusted tile's security rules exist to prevent. The task-metadata half of the original finding was already dead host-side (`writeTasksSnapshot` never writes `current_tasks.json` into untrusted containers); the environment-recon half is closed structurally by moving the skill here: tile placement is host-enforced mount scope, not prompt-level redaction. Skill, `container-uptime.py`, and its tests adopted verbatim apart from the scope note (was "works in any group") and fixture-loading adaptation; the `tessl__status` mount path is unchanged since the skill name is unchanged. Complements `system-status` (orchestrator-DB probe) — different jobs. Core-side removal: `jbaruch/nanoclaw-core#68`.

## 0.1.86 — 2026-07-07

### Fix — reconcile `messages-db-schema` rule with its consumers; repair recent-failures probe (`#69`)

`rules/messages-db-schema.md` omitted two tables shipped scripts rely on:
`sessions` (read by `register-session.py`) and `task_run_logs` (read by
`system-status-checks.py`). Both are now documented with columns verified
against the live host DB (2026-07-07). The verification surfaced a real
production bug: the recent-failures probe selected a `last_result` column
that doesn't exist on `task_run_logs` — every production run raised
`OperationalError` (surfaced only as a query-failed alert), so task-failure
detection was silently broken; its 24h window also compared ISO-8601 `T`/`Z`
`run_at` values against SQLite `datetime('now')` output. The probe now
filters `status IN ('error','killed')`, summarizes from
`coalesce(error, result)`, and takes the cutoff as a matching ISO string
computed in Python (new `--now-utc` test seam). `sessions` is keyed by
(`group_folder`, `session_name`); `register-session.py`'s single-row
`LIMIT 1` assumption is documented at the query site. Test fixtures for both
consumers now build the production table shapes so future schema drift fails
in tests.

## 0.1.85 — 2026-07-07

### Fix — harden `append-daily-discovery.py` input validation and dedup key (`#65`, `#66`)

Two fixes to the daily-discoveries writer. **Validation (`#66`):** field values
containing CR/LF could smuggle extra Markdown structure — a fake `## <ts>`
header or forged `**What:**` marker — into `daily_discoveries.md`, which is
loaded back as trusted operational memory. All three fields now reject
embedded CR/LF as a usage error (exit 2). **Dedup (`#65`):** the dedup key
included the `## <timestamp>` line, so a retry one minute later re-appended
the "duplicate" the script's own docstring promised to drop. The key is now
the normalized block body with the timestamp header stripped; `dedup_filter`
in `memory_write.py` gains a pluggable `normalize` callable (default
unchanged) so daily-log writers keep line-granularity behavior. Regression
tests cover per-field CR/LF rejection, same-fields/different-timestamp
dropped, and different-fields/same-timestamp appended.

## 0.1.80 — 2026-07-01

### Fix — rewrite `session-bootstrap.md`: defer to the skill, clear moderation

Two problems in one rule. **Correctness:** the always-on bootstrap rule
hand-rolled its own sentinel with `cat /tmp/session_bootstrapped` /
`echo "done" > /tmp/session_bootstrapped`. That predated and contradicted the
tile's real, tested contract: the sentinel stores `$CLAUDE_SESSION_ID` (see
`state-schema.md`), `needs-bootstrap.py` re-bootstraps on missing-or-mismatch,
and `register-session.py` writes it — all invoked internally by the
`tessl__trusted-memory` skill. Writing a literal `"done"` would clobber the
session-id value the skill relies on, breaking the next session's
needs-bootstrap comparison. The rule now defers entirely to the skill (which
self-gates and owns its sentinel) and no longer touches `/tmp/session_bootstrapped`
by hand. **Moderation:** the old framing failed the tessl registry's
intent-review — coercive language (`MANDATORY`, "not optional", "you are
violating this rule"), "before responding to ANY message", a sentinel described
as if to hide that the skill ran, and a `2>/dev/null` silent read — which
blocked every publish since `0.1.78` from becoming the served "latest" (installs
stayed pinned to `0.1.77`). The rewrite states the behavior plainly and drops
those patterns. README's rule table updated to match.

## 0.1.79 — 2026-07-01

### CI — gate pyright diagnostics at zero findings (`#55`)

Adopts `jbaruch/coding-policy: language-diagnostics` for this Python tile, which previously ran only `ruff` (format/lint, scoped to `tests/`) with no type/diagnostics gate. New `pyrightconfig.json` resolves the skill-bundle `sys.path.insert` layout via per-bundle `executionEnvironments` (each `skills/*/scripts` dir is its own root so `memory_write` resolves within `trusted-memory`; `tests/` gets both bundles on `extraPaths`) — the layout from `jbaruch/nanoclaw-travel#81`. A first-ever pyright run (`typeCheckingMode: standard`) surfaced 47 findings; all fixed at the source with no blanket `# type: ignore` / `# pyright: basic` suppression.

Four were real source-side holes: `__doc__.split("\n\n")[0]` in three argparse descriptions (`__doc__` is `str | None`, crashes if a module ever loses its docstring) now guard with `(__doc__ or "")`; `append-to-daily-log.py`'s `--lines-file` read had `raw` possibly-unbound because pyright doesn't model `argparse.error()` as `NoReturn` — an explicit `raise` after `parser.error()` states the abort invariant visibly. The 43 test findings were resolved with typed helpers per the rule's guidance (assert-not-None readers over scattered ignores): the `_run`/`_run_and_capture` capsys helpers return `{}` rather than `None` on empty stdout (narrowing 33 Optional-subscripts on `payload[...]`; no caller distinguished the `None` case), `conftest.load_script` and a self-contained `test_memory_write._load_memory_write` assert `spec`/`spec.loader` are non-None (`spec_from_file_location` returns `ModuleSpec | None`), and `os.kill` is guarded by `assert proc.pid is not None` (`Process.pid` is `int | None` before start).

`pyright==1.1.408` pinned in `requirements-dev.txt` (pyright is version-sensitive; the pin is the exact version the zero-findings result was verified against) and wired into `test.yml` as a `Types (pyright)` step before pytest, alongside the existing `ruff` step. Pyright's scope is the whole repo (scripts + tests), deliberately broader than ruff's tests-only scope, since the source-side findings are the point of the rule.

## 0.1.78 — 2026-06-24

### Skills — document canonical `## Addresses` block in `user_profile.md` (`#53`)

The new `drive-planner` skill in `jbaruch/nanoclaw-travel` (Epic `jbaruch/nanoclaw-travel#59` §4) routes every home-anchored drive leg from the operator's current residence and reads that address from the canonical owner profile this tile owns. `state-schema.md` previously documented only `session-state.json` + the bootstrap sentinel; it now gains a `## /workspace/trusted/user_profile.md — ## Addresses block` section defining the machine-readable block shape (`schema_version` + `current_home` / `home_airport` / `new_home_wip`), the owner/consumer split (trusted-tile-owned, travel is a read-only consumer per `jbaruch/coding-policy: stateful-artifacts`), a Schema versioning subsection (owner-only bumps, cross-pipeline coordination since writer and reader ship through separate pipelines, version-agnostic-reader rationale), and the travel-tile reader contract — including the verbatim `home_address.py` regex (`^\s*-\s*current_home\s*:\s*(?P<value>\S.*?)\s*$`, MULTILINE), the deliberate ignore of `new_home_wip`, and the fail-closed behavior on a missing block. The block separates the three address values the existing prose conflates ("home base / new build"); prose stays for the agent, the block exists for script reads. `user_profile.md` is documented as a canonical special-case filename (fixed name, not the general `{type}_{slug}.md` pattern) because the reader contract is filename-sensitive. `SKILL.md`'s `user` typed-file description gains a matching pointer.

Regex shape confirmed against the schema line (`- current_home: <addr>` extracts cleanly; padded colons, leading whitespace, a trailing `<!-- comment -->` line, the additive `schema_version` line, and sibling `home_airport`/`new_home_wip` lines are all tolerated). The repo ships placeholders only; the literal address values live in the runtime `/workspace/trusted/user_profile.md` on the NAS (populated out-of-band) and the merged `jbaruch/nanoclaw-travel` reader docstring/fixtures — adding the block with real values to the live profile is a NAS-runtime action, out of scope for this repo.

The schema doc states only the owner-side contract (`- current_home: <address>` under `## Addresses`) and points at the consumer script for parsing details, rather than restating the regex (`jbaruch/coding-policy: script-as-black-box`); rationale clauses were moved here from the skill/schema prose (`context-writing-style`). On cross-pipeline schema bumps: the writer ships in this tile and the drive-planner reader in `jbaruch/nanoclaw-travel`, so a breaking shape change deploys a dual-accept reader before the writer flips — the reader can otherwise lag the writer across the deploy-skew window.

### CI — wire `stamp-changelog` before publish + retire the `Unreleased` bucket

`publish-tile.yml` uses `tesslio/patch-version-publish` (bumps the manifest, publishes) but never stamped `CHANGELOG.md`, so entries accumulated under an `## Unreleased` heading that `jbaruch/coding-policy: context-artifacts` forbids. Wired `jbaruch/coding-policy/.github/actions/stamp-changelog@e27f699` immediately before publish: PR authors now add un-headed `### ` blocks at the top of the changelog and the step inserts the `## <version> — <date>` heading for the version being published (idempotent no-op once a `## ` heading is present). The legacy `## Unreleased` backlog was baselined to `## 0.1.77 — 2026-05-29` (the last published version — every entry in that bucket shipped on or before it; this is a one-time migration marker, not a per-entry re-dating).

## 0.1.77 — 2026-05-29

### Skills — apply-time dedup + shared atomic-write helper for memory writes (`jbaruch/nanoclaw#365`)

The `daily_discoveries.md` file, both daily-log targets, and (via the shared writer) `session-state.json` / the bootstrap sentinel previously had three slightly different inline `atomic_write_text` implementations and no dedup. The deer-flow review surfaced the symptom: rolling memory files grow unbounded because retries re-append the same line, and a partial write at the wrong moment could leave a half-written daily log.

New `skills/trusted-memory/scripts/memory_write.py` is the single home for the writer recipe — tempfile → flush → fsync → chmod (preserving the target's existing mode across overwrites) → `os.replace` — plus `normalize_for_comparison` and `dedup_filter` for the apply-time dedup. `append-to-daily-log.py` and `register-session.py` both import from it now, replacing their private copies. New `append-daily-discovery.py` wraps the same primitives for the `daily_discoveries.md` block format (`## YYYY-MM-DD HH:MM UTC` + `**What:** / **Context:** / **Promote to:**` quartet), and the `daily-discoveries-rule` now points the agent at the script instead of the prior LLM-driven Read/Write flow.

Dedup is whitespace-normalized (line endings, runs of whitespace, leading/trailing spaces) — semantic same-fact dedup across reworded entries is deliberately out of scope; the issue's deer-flow pattern only catches exact-byte duplicates that differ by whitespace. All-duplicate calls leave the file's mtime and inode untouched so idempotent retries don't churn the filesystem. Existing on-disk daily logs are never rewritten — the acceptance criterion ("no destructive migration") is enforced by a regression test asserting bit-for-bit content stability on the dedup-skip path.

Tests: 16 new cases (helper `normalize_for_comparison` / `dedup_filter` / `write_atomic` paths including a SIGKILL-based smoke test that proves an interrupted write leaves the file at its pre-call content, never partial) + 4 new dedup cases on the daily-log script + 12 cases on the new discovery script. Existing 28 tests pass against the refactor. Sync surfaces: SKILL.md updated to mention the new `dropped_duplicates` field on the daily-log JSON and the dedup contract; `daily-discoveries-rule.md` updated to invoke the script; this CHANGELOG entry. No `tile.json` change — the helper module lives inside the existing `trusted-memory` skill and isn't a separately-published surface; the new script ships alongside its siblings.

### Rules — 9 task-context rules switched from `alwaysApply: true` to conditional `applyTo:` (`jbaruch/nanoclaw#552`)

The CLAUDE.md @-include chain was loading 28 always-on rules into every agent turn (~932 lines, ~12-15K tokens baseline). Per `jbaruch/coding-policy: rule-frontmatter`'s conditional-rules contract, rules whose prescriptions only fire in specific task contexts should set `alwaysApply: false` and add an `applyTo:` clause so the agent's model loads them on-demand rather than carrying the full body in baseline. Nine trusted-tile rules qualified for the conversion:

- `messages-db-schema` — load when querying `messages.db` or referencing its column names
- `github-data-via-gh` — load when reading GitHub data via the `gh` CLI or related Composio tooling
- `wiki-awareness` — load when working with `/workspace/trusted/wiki/` or its raw sources
- `installed-content-immutable` — load when about to write under `/home/node/.claude/` or installed-tile paths
- `no-orphan-tasks` — load when creating, rescheduling, or cancelling `scheduled_tasks` rows
- `memory-file-locations` — load when writing or reading typed memory files or `memory/` subdirectory contents
- `compaction-aware-summaries` — load at compaction time or when authoring post-compaction summaries
- `ground-truth-trusted` — load when answering substantive trusted-tier questions or producing claims that need verification
- `daily-discoveries-rule` — load when learning something new worth recording in `daily_discoveries.md`

Each conditional rule keeps its body verbatim — only the frontmatter changed (`alwaysApply: false` + `applyTo: "** — <natural-language clause>"`). The glob is `**` because task-context scoping doesn't bind to a file set; the natural-language clause carries the discriminator per `rule-frontmatter`'s "the model reads both halves" guidance. Six previously-implicit always-on rules (`session-bootstrap`, `verification-protocol`, `proactive-fact-saving`, `no-silent-defer`, `identity-dual-handle`, `local-context-anchoring`) now have explicit `"alwaysApply": true` in `tile.json` to match their rule-file frontmatter — closing the split-value inconsistency `rule-frontmatter` warns against. Final shape across the tile's 26 rule entries: 17 always-on, 9 conditional. The 17 always-on ones (Telegram protocol, container trust levels, global memory, skills policy, identity/session-bootstrap/verification-protocol/proactive-fact-saving, etc.) stay loaded every turn because they govern decision quality or chat hygiene. README rules table gains a `Scope` column reflecting always-on vs conditional. Issue `#552` targets a 40-50% baseline reduction across the full chain; this PR is the trusted-tile portion, with `progress-updates` in `nanoclaw-core` covered separately.

### Rules — structural split of `trusted-behavior` per `coding-policy: context-artifacts`

Split the 13-H2 `trusted-behavior.md` into 11 single-concept rules per `Rules Are Prose → One concept per rule file`. Dropped two sections that duplicated already-loaded rules:

- "Boyscout Rule" — duplicates `jbaruch/coding-policy: boy-scout` (already auto-loaded); no trusted-tier-specific content worth preserving
- "Verification" — pointer to `jbaruch/nanoclaw-core: ground-truth` (already loads in trusted via the core dependency) plus the trusted-tier memory paths which `memory-file-locations.md` already governs

New per-concept rules:

- **identity-compaction-recovery** — SOUL.md re-read after context compaction
- **async-tasks-extended** — trusted-tier extension of core async-tasks protocol (reaction upgrade, background-agent spawn, scheduled-task silence, post-compaction restart)
- **skills-policy** — invoke skills via `Skill(skill: "name")`; never read SKILL.md manually; no improvising
- **composio-vs-agents** — when to use each
- **proactive-participation** — trusted-group participation model
- **reply-threading** — always reply-thread with `reply_to`
- **context-bootstrap-bg-agents** — workspace-context block to include in background-agent prompts
- **container-trust-levels** — runtime-detection contract; capability-matrix doc pointer
- **global-memory** — `/workspace/global/CLAUDE.md` for cross-group facts
- **duplicate-prevention** — check before create
- **pending-response-tracking** — `session-state.json` lifecycle for interruption recovery

`trusted-behavior.md` deleted (was 83 lines; 11 of its 13 sections distributed, 2 dropped as duplicates of already-loaded rules). Rule count: 16 → 26. Sync surfaces per `coding-policy: context-artifacts` Surface Sync: `tile.json` entry removed and 11 new entries added; README rules table extended.

### Rules — conciseness pass per `coding-policy: context-writing-style` (tier 3)

- **session-bootstrap** — dropped the `VERY` intensifier from "YOUR VERY FIRST ACTION". `very` here was carrying no constraint; the directive is "first action".

### Rules — conciseness pass per `coding-policy: context-writing-style`

Always-on rules are loaded into every agent invocation, so meta-justification prose and dated incident references inflate the per-invocation token budget for no operational gain. This pass strips that content while preserving the operative contracts. Cut content is archived here per the rule's "What to Cut → move to CHANGELOG" guidance.

- **identity-dual-handle** — renamed H1 from "Identity — Dual-Handle Reference Incident" (the file is now a rule, not an incident record); dropped the opening paragraph that framed the file as "the deploy-tier record of a concrete failure that motivated [the invariant]"; dropped `## Reference incident — 2026-04-27` section in full (debate-setup message routing the agent through both handles; re-triggered same morning; narrative + companion-mitigation context referenced `docs/adr/2026-04-27-dual-handle-role-splitting.md`). Operative `## How to Apply` bullets preserved verbatim.

- **installed-content-immutable** — dropped trailing sentence "See `docs/adr/2026-04-25-installed-content-erofs.md` for the motivating incident (`jbaruch/nanoclaw#247`) and the staging → promote → publish → update pipeline…"; the operative "Changes flow through staging → promote → publish → update" replaces it in one line without the incident pointer or cross-rule rationale shoulder-tap.

- **github-data-via-gh** — cut "49 distinct curl-against-`api.github.com` command shapes on the operator-observer chat 2026-04-28..05-03 (all in `telegram_old-wtf`) hit the unauthenticated public-API path and probed more URLs to triangulate after each 404" worked example with incident dates from `## Why Not curl`. Failure-mode list preserved as the operative content.

- **messages-db-schema** — cut "(the Python stdlib module is the path; 23 `sqlite3: command not found` events in the observer-chat audit 2026-04-28..05-03 drove this rule)" parenthetical; "values verified live on 2026-05-04" verification date; "Recurring failure mode this rule closes: `no such column: trigger_word` / `chat_jid` / `trusted` errors (18 hits / 9 distinct guesses in the same audit window)" worked-example sentence. Replaced with a compact "Common wrong guesses: …" enumeration that keeps the actionable column-name hints without the audit-window dates.

- **local-context-anchoring** — cut "(currently `segment` / `home_fallback` / `container_default` in this orchestrator version)" parenthetical that lists in-flight `timezone_source` enum values; rewrote the sentence to apply to any non-`location` source so the rule doesn't decay when the enum expands.

### Rules

- **Scrub dangling cross-tile references** (`jbaruch/nanoclaw-trusted#44`, PR `#45`) — Replace `nanoclaw-admin/skills/.../*.py` path leaks with contract-shaped wording; rewrite participating writer/reader identities in `state-schema.md` using stable `jbaruch/nanoclaw-admin: tessl__<skill>` qualifiers so the `stateful-artifacts` contract stays explicit without coupling to internal layouts. No skill-behaviour change; no rule-contract change.

- **New always-apply rule `local-context-anchoring`** (`jbaruch/nanoclaw-trusted#42`, paired with `jbaruch/nanoclaw#576`) — Directs the agent to anchor every relative time/place phrasing (`today` / `yesterday` / `tomorrow` / `now` / `сегодня` / `вчера` / `завтра` / `сейчас` / `here` / `where`) to the user's local frame from the orchestrator-injected `<context>` tag's enriched attrs (`local_datetime`, `local_date`, `weekday`, `timezone`, `timezone_source`, and `location_lat` / `location_lng` / `location_age_minutes` on the fresh-pin path). Driving symptom on 2026-05-16: the agent referred to a Friday `hack-a-team` event as "сегодняшний" (today's) for a user who had already crossed into Saturday morning in Nashville — the calendar payload was fresh in context but date framing was loose because the agent had no resolved local-date anchor to ground "today" on. The pre-#576 `<context>` tag carried only `timezone="..."` and forced the agent to re-derive the local frame on every turn; the paired `jbaruch/nanoclaw#576` host PR now emits the full anchor, and this rule tells the agent to actually use it. Three sub-sections: (1) **Anchor relative phrasings to the local frame** with two concrete pre-conversion examples (UTC reminder + `+02:00` event both rendered into the user's local "today"/"yesterday"/"tomorrow"); (2) **Surface uncertainty when the anchor is weak** — on `timezone_source="container_default"` the agent must say so (date frame may be wrong, user should correct), and on `segment` / `home_fallback` / `container_default` the agent has no `location_*` signal and must not pretend to know `here`; (3) **Trumps inline data formats** — if the output text uses a relative-time word, the local frame controls regardless of source data shape. Scoped to trusted (not core, not admin): core loads for untrusted too where neither `tz_state` nor location data is reachable, so the rule's anchor wouldn't exist; admin would scope to main-only and miss other trusted groups where the same framing slip applies. Trusted is where every group has `tz_state` + (post-#574) location reachable. Sync surfaces per `coding-policy: context-artifacts` Surface Sync: `tile.json` rules entry added (after `identity-dual-handle`; `tile.json` preserves historical insertion order rather than re-sorting); README rules table extended alphabetically between `installed-content-immutable` and `memory-file-locations`; this CHANGELOG entry. No skills change; no eval change (closed-loop carve-out applies to this tile). Tile rule count: 15 → 16.

- **`gh` CLI now installed + authenticated in main/trusted — pivot GitHub-data policy from Composio to `gh`** (`jbaruch/nanoclaw#565`) — Host PR #565 installed the GitHub CLI in the agent-runner image and forwarded `GITHUB_TOKEN` via the existing 0600-mode `--env-file` plumbing for `main || trusted` tier containers. The three rules added in the recent observer-chat-audit batch (`cli-tools-not-installed`, `github-data-via-composio`, plus the GitHub section of `ground-truth-trusted`) all encoded the prior "no gh, use Composio" reality and are now stale. Changes: **delete** `cli-tools-not-installed.md` — its sqlite3-CLI-absence paragraph folds into `messages-db-schema.md`'s opening (already the natural home for the `python3 -c 'import sqlite3; ...'` pattern), and its gh-CLI-absence paragraph is obsolete; **rename** `github-data-via-composio.md` → `github-data-via-gh.md` and rewrite to make `gh --json` the primary GitHub-data path, with Composio `GITHUB_*` retained as fallback only for operations `gh` can't express; **update** `ground-truth-trusted.md`'s GitHub section to point at `github-data-via-gh` and flip the sub-agent note (sub-agents inherit the parent's env so `gh` works inside them, in contrast to Composio MCP which they can't reach). The 49-curl-probe-shape audit number stays — that failure mode is still real; the rule now redirects to `gh` instead of Composio. Tile rule count: 16 → 15 (`cli-tools-not-installed` retired). Sync surfaces per `coding-policy: context-artifacts` Surface Sync: `tile.json` rules entries updated (one removed, one renamed); README rules table updated (row removed, row renamed and description rewritten, `ground-truth-trusted` description tightened to drop the "via Composio" phrase). Untrusted-tier containers are NOT in scope — they have `gh` on PATH (installed in the same image) but no token, so Composio remains their GitHub-data path; this tile loads only for trusted/main per its `tile.json` summary, so the rules' audience is exactly the tier where `gh` is authenticated.

- **Compress `no-silent-defer.md`** (`jbaruch/nanoclaw#552` step 2 of the `requires:` + compression + reorg plan) — Audit on `telegram_old-wtf` (trusted-tier baseline) measured RULES.md at 932 lines / 28 rules. The trusted-tile contribution is 422 lines / 16 rules. `no-silent-defer.md` 42 → 39 lines: folded the 4-step "What to do instead" enumeration into one paragraph (the steps don't have decision points between them — they're a single action). Kept the three concrete-handoff cases (resumable-cycle continuation, separately scheduled task, explicit owner message), the forbidden-patterns enumeration with its `last_verified` + `status: open` examples, the skip-summary file contract (`/workspace/group/.skip-summary-<tessl-skill-id>.json` naming convention is load-bearing — collision avoidance is the whole reason for the per-skill suffix), the writer/reader/surfacer ownership split, the `docs/skip-summary-schema.md` pointer, and the "applies to" enumeration of affected skills. `trusted-behavior.md` was initially in scope for this PR but was reverted after the OpenAI policy reviewer correctly flagged that compression alone doesn't satisfy `coding-policy: context-artifacts`'s "one concept per rule file" rule — at 13 sub-sections the rule is structurally a candidate for splitting, not compressing. A follow-up PR will split it, but that's a riskier change touching cross-references from the `nanoclaw-admin` tile and the orchestrator's container-runner, so it ships separately rather than blocking this targeted compression. Companion core-tile PR ships the `context-recovery` + `ground-truth` + `telegram-protocol` compressions. Step 1 of #552 (`requires:` frontmatter on the host orchestrator) merged separately as `jbaruch/nanoclaw#553`; step 3 (tile reorganization + `requires:` declarations) is a follow-up PR after step 1's mechanism is deployed and observed.

- **Three new always-applied rules for recurring agent hallucinations** (`jbaruch/nanoclaw-admin#193`, `#194`, `#195`) — Trusted-tier agents kept reaching for tools that aren't installed or aren't the right path even when the operational runbook on NAS documented it: 32 `gh: command not found` + 23 `sqlite3: command not found` events in the operator-observer-chat audit (2026-04-28..05-03), 49 distinct `curl https://api.github.com/...` command shapes (all unauthenticated, all probing 404s on guessed slugs), and 18 `no such column` SQL errors with 9 distinct guesses against `messages.db` (`trigger_word` for `trigger_pattern`, `trusted` as a column when it's actually inside `container_config` JSON, etc.). Originally the operator added the relevant prose to `/workspace/trusted/RUNBOOK.md` on the deployed NAS, but that runbook is gitignored host-local content (the broad `trusted/` gitignore meant to keep personal content out of the public fork swept in operational knowledge too), so accumulated lessons drift silently, fork into different per-deployment shapes, and never reach a fresh NanoClaw install. This PR moves the operational portion to versioned tile rules: `cli-tools-not-installed` (gh + sqlite3 absent, prescribes Composio `GITHUB_*` and `python3 -c 'import sqlite3'`), `github-data-via-composio` (60-vs-5000 rate limit, missing `{successful, error}` envelope, private-repo visibility gap, and the explicit "don't hand-roll auth" guard), `messages-db-schema` (authoritative `PRAGMA table_info`-style listings for `registered_groups`, `chats`, `messages`, `scheduled_tasks`, `tz_state`, `follow_me_tasks`, `phase_completions`, with the live PRAGMA dump from `/home/jbaruch/nanoclaw/store/messages.db` on 2026-05-04 + the cross-tile reference to `nanoclaw-admin: follow-me-two-phase-lock` for mutation-time concurrency). Each rule cites the observer-chat counts so the agent reading this sees the failure modes are recurring, not hypothetical. Sibling cross-references between the three rules so an agent landing on one can navigate to the others. Sync surfaces per `coding-policy: context-artifacts` Surface Sync: `tile.json` updated by promote pipeline, README rules table extended with three new rows in alphabetical position, this CHANGELOG entry. CI workflow is unchanged — the `tessl skill review` step is per-skill, and these are rules. Acceptance criterion in each issue: zero recurrence on the operator-observer chat for one full week starting today; the runbook prose stays on NAS as a follow-up cleanup once the new rules' install + auto-load are observed reaching agents in the field.

- **identity-dual-handle / installed-content-immutable — migrate postmortems to `docs/adr/`** (`jbaruch/nanoclaw-admin#183`, umbrella `jbaruch/nanoclaw-admin#180` RULES.md diet) — Two always-loaded rules contained incident postmortem narratives that don't change runtime behavior — they exist as historical context for *why* the rule exists. Moving them to `docs/adr/` removes them from the agent prefix while preserving the institutional memory. Each rule keeps the imperative + 1–2 line anchor pointing to the ADR. Verbatim transfer; no spec content changes. Files: `docs/adr/2026-04-27-dual-handle-role-splitting.md`, `docs/adr/2026-04-25-installed-content-erofs.md`. Measured: identity-dual-handle drops 2,142 → 1,242 bytes (-900); installed-content-immutable drops 2,339 → 1,038 bytes (-1,301); combined -2,201 bytes from the trusted-tier prefix.

- **`trusted-behavior.md` — compress core-overlap and relocate trust-tier matrix** (`jbaruch/nanoclaw-admin#180` trusted-tile bundled-cleanup half) — The "Async Tasks — Extended Protocol" preamble re-explained core's react → background → deliver pattern; replaced with a one-liner pointing at the core rule and tightened the numbered steps. The "Container Trust Levels" subsection's full capability matrix (mounts, plugins, Composio access, idle timeout, RAM/CPU caps) was reference data the agent doesn't need per-turn — moved to `docs/trust-tier-capabilities.md`. The runtime detection ("read-only-filesystem error on a write to the group folder → untrusted, don't retry") stays in the rule. The "Proactive Participation" 4-bullet enumeration collapses to one paragraph keeping the gate (participate but don't pad silence). Drop: 4,908 → 4,041 bytes (-867).

- **`skill-dependencies.md` — remove rule, relocate to `docs/skill-execution-order.md`** (`jbaruch/nanoclaw-admin#180`) — The rule was developer reference describing what skill calls what and which state files form the read/write contract between cron-driven skills (heartbeat, morning-brief, nightly-housekeeping). Reference material that skill authors read on demand, not a runtime gate the agent acts on per-turn — and `coding-policy: stateful-artifacts` already requires per-skill schema docs at `skills/<name>/state-schema.md`, so a central listing in the always-loaded prefix duplicates the schema homes. Verbatim transfer to `docs/skill-execution-order.md`; rule deleted; `tile.json` `rules.skill-dependencies` entry removed; no cross-references in any other rule or skill (verified with `grep -r`). The currency note in the new doc flags that the per-step descriptions reflect the pre-`jbaruch/nanoclaw#404` housekeeping split — content was moved verbatim, not re-derived; a follow-up PR can update it post-split. Drop: -1,922 bytes from the spawn prefix (full file).

- Combined trusted bundle 1: **-2,789 bytes** from the trusted-tier prefix.

- **`skill-dependencies` heartbeat-flow edit (`jbaruch/nanoclaw-core#38`) is folded into the rule retirement above** — earlier in the same `Unreleased` window, `nanoclaw-trusted#31` removed the `check-unanswered` Step 0.7 bullet from `rules/skill-dependencies.md` after the skill was deleted in `jbaruch/nanoclaw-core#38`. Since the rule itself is now retired in this PR (content relocated to `docs/skill-execution-order.md`), that prior bullet's edit lands as part of the relocated doc rather than the always-loaded rule.

- **4-rule compression cleanup** (`jbaruch/nanoclaw-admin#180` trusted-tile bundled-cleanup half, second batch) — Tighten tables, categories, and example lists in four trusted rules without changing any runtime gate:
  - `memory-file-locations.md`: 7-row directory-structure table collapses to one paragraph; the wiki/sources rows were off-topic for a memory-locations rule. The 3-numbered-invariants list keeps its substance (orphans get indexed, MEMORY.md paths must resolve, no duplicate files) — the typed-memory-root-vs-`memory/` constraint moved into the preceding paragraph. The common-mistake reminder stays. Drop: 1,663 → 1,150 bytes (-513).
  - `no-orphan-tasks.md`: 3-numbered cadence-check list collapses to one paragraph naming the existing flows (nightly-housekeeping, heartbeat, morning-brief). The "What belongs in nightly-housekeeping" criteria-bullets collapse to one sentence; the `tessl__nightly-housekeeping/SKILL.md` path reference replaced with a one-line note that post-`#404` the canonical pattern is an independent sub-skill row at the same cadence, not a numbered step in a monolith. Drop: 1,342 → 1,270 bytes (-72).
  - `compaction-aware-summaries.md`: "What compaction summaries naturally preserve (don't duplicate)" 3-bullet list collapses to one sentence — the gate ("focus the summary budget on the human context that only exists in conversation") and the 5-priority-list and pre-compaction-save sections are unchanged. Drop: 1,356 → 1,306 bytes (-50).
  - `proactive-fact-saving.md`: 7-row Categories table flattens to one paragraph; "How to save" 3-step retains the file-creation / index-update / daily-log-append sequence; "When NOT to save" 4-bullet list collapses to one sentence keeping the four exceptions. Aggression-level paragraph and the closing "context compaction is the enemy" line stay verbatim. Drop: 1,977 → 1,604 bytes (-373).
  - Combined trusted bundle 2: **-1,008 bytes** from the trusted-tier prefix.

### Skills

- **`trusted-memory` `append-to-daily-log.py` follow-up — header fix + production overrides** — Two regressions in the originally-shipped helper (post-merge audit found via comparison with `nanoclaw-trusted#21`, the parallel implementation that didn't merge):
  - **Header mismatch with archive-helper**. The original wrote `# Daily Log — YYYY-MM-DD`. The canonical convention is `# Daily Summary — YYYY-MM-DD` — matched by the regex at `nanoclaw-admin/skills/nightly-housekeeping/scripts/archive-helper.py:57` (`re.compile(r"^# Daily Summary — \d{4}-\d{2}-\d{2}\s*$")`). With the wrong header, archive-helper's nightly archival silently skipped trusted-memory's daily files — they would accumulate forever in `daily/`, never rolling into weekly. New `DAILY_HEADER_TEMPLATE` constant centralises the canonical wording with a comment pointing at the archiver regex; the new test `test_header_matches_archive_helper_regex` runs the actual regex against the helper's first-line output so a future "let's tighten the header style" change can't regress this without breaking a test.
  - **No production override mechanism**. Container deployments that mount the memory tree somewhere other than `/workspace/{group,trusted}/memory/daily` (test runners, alternate mount layouts, debugging) need a way to redirect the target dir. Add `--group-daily` / `--trusted-daily` CLI flags + `NANOCLAW_GROUP_DAILY` / `NANOCLAW_TRUSTED_DAILY` env-var fallbacks (flag wins over env wins over default constant). Four new tests cover the precedence chain.
  - SKILL.md updated to call out both the canonical header (citing the archive-helper regex) and the override mechanism.

- **`trusted-memory` Rolling Memory Updates — `append-to-daily-log.py` (`jbaruch/nanoclaw#275`, umbrella `jbaruch/nanoclaw#412`)** — replaces the LLM-driven `Read`/`Write` flow on `/workspace/group/memory/daily/YYYY-MM-DD.md` and `/workspace/trusted/memory/daily/YYYY-MM-DD.md` with a deterministic helper that holds `fcntl.LOCK_EX` on a sibling `<file>.lock` for the entire read-modify-write cycle. Concurrent writers (default container during a turn, maintenance container during a scheduled task, sub-skills mid-step) now serialise on the lock instead of clobbering each other's appends. The helper accepts lines via `--line` (repeatable), `--lines-file`, or stdin; resolves today's UTC date (overridable via `--date YYYY-MM-DD` for testability); creates the target file with `# Daily Log — YYYY-MM-DD` header on first call; appends at end-of-file regardless of timestamp ordering; and emits a stderr warning + `out_of_order: true` in the JSON result when the new line's HH:MM precedes the file's last entry (cross-group writers and clock-skew retries arrive late legitimately, but silent reorder would mask actual bugs). Atomic write via `tempfile + fsync + chmod-to-preserve-mode + os.replace` matches the `register-session.atomic_write_text` contract so file mode is preserved across overwrites. Stdout: single-line JSON `{"path", "appended_lines", "final_line_count", "created", "out_of_order"}`. Tests cover header creation on absent file, in-place append, multi-line via repeated `--line`, `--lines-file`, stdin, empty-input usage error, conflicting `--line`+`--lines-file` usage error, bad date format, out-of-order warn-and-append, file-mode preservation, JSON schema, the `--target trusted` path resolution, and a concurrent-subprocess clobber test that two writers each push 50 unique lines and asserts all 100 land. SKILL.md `Rolling Memory Updates` section rewritten to invoke the helper instead of describing the LLM `Write` flow. Tracked under script-delegation umbrella `jbaruch/nanoclaw#412`.

- **`system-status` SKILL.md content rewrite — finish #65** (`jbaruch/nanoclaw-admin#65`) — PR #14 (`d35ae5d`) shipped the directory rename, `tile.json` update, the new `scripts/system-status-checks.py`, and the test suite, but the new `skills/system-status/SKILL.md` was created with the **legacy content** verbatim — same `name: check-system-health` frontmatter, same three `python3 -c "..."` inline blocks the rewrite was supposed to remove. The CHANGELOG entry below describes the rewrite that PR #14 intended; this PR actually performs it: frontmatter `name` → `system-status`, body collapsed to Step 1 (run `system-status-checks.py`) / Step 2 (act on `alerts`), description tightened to read-only-trusted-tier scope, dismiss-mechanism section dropped (admin's domain), explicit "What this skill is NOT" section added. `tessl skill review skills/system-status` reports 100%.

- **`check-system-health` renamed to `system-status` + content rewritten** — Resolves the cross-tile name collision flagged in `nanoclaw-admin#52` / `#65` (admin and trusted both shipped a skill named `check-system-health`, both installing under `tessl__check-system-health/` so the second-installed copy shadowed the first silently). Per the owner-recorded split decision: admin keeps the full SQLite + filesystem + IPC + container probe with the dismiss-mechanism management; trusted gets a read-only narrower subset under the new non-colliding name. The three previous `python3 -c "..."` inline blocks (which violated `coding-policy: script-delegation`) move to `scripts/system-status-checks.py` as a single deterministic JSON-producing probe; SKILL.md becomes prose-and-action with explicit Step 1 (run script) / Step 2 (act on alerts). The dismiss-mechanism section is dropped — trusted is read-only with respect to admin's dismiss state. `tile.json` rule entry renamed `check-system-health` → `system-status`. `tests/test_system_status_checks.py` covers seven scenarios: missing DB → exit 1, clean DB → empty alerts, stuck-task threshold crossing, recent failure within 24h, old failure outside 24h excluded, message rowcount above threshold, DB size above threshold.

### Rules

- **no-silent-defer — extract skip-summary spec to `docs/skip-summary-schema.md`** (`jbaruch/nanoclaw-admin#182`, umbrella `jbaruch/nanoclaw-admin#180` RULES.md diet) — The `Skip-summary file contract` section was the single largest contributor to the compiled `RULES.md` prefix at ~3.2K. The schema is reference material — skill authors and pre-publish lint scripts read it; the rule's runtime gate is unchanged by where the spec lives. Field-by-field schema, lifecycle / actor responsibilities, and the planned pre-publish lint move to `docs/skip-summary-schema.md`. The rule keeps the imperative ("a skill that defers / skips writes the file at `/workspace/group/.skip-summary-<tessl-skill-id>.json` — `<tessl-skill-id>` is the full `tessl__<name>` form, one file per skill — owner writes, surfacer reads-sends-deletes") and points to the doc for the rest. Verbatim transfer of the moved content; no spec changes. Measured: rule drops 6,344 → 3,132 bytes (-3,212).

- **ground-truth-trusted — GitHub Composio-first; unauth 404 ≠ non-existence** (`jbaruch/nanoclaw-trusted#29`) — Extends `rules/ground-truth-trusted.md` with a section that names the Composio GitHub tools (`GITHUB_GET_A_PULL_REQUEST`, `GITHUB_GET_A_REPOSITORY`, `GITHUB_SEARCH_ISSUES_AND_PULL_REQUESTS`, `GITHUB_GET_FILE_CONTENT` via `mcp__composio__COMPOSIO_MULTI_EXECUTE_TOOL`) as the primary path for any owner-adjacent repo (`jbaruch/*`, `ligolnik/*`, `tessl-io/*`), and explicitly forbids treating a 404 from unauthenticated `curl https://api.github.com/...` as proof of non-existence — especially before retracting a prior statement. Sub-agent caveat noted: `Agent`-spawned sub-agents lack Composio MCP, so GitHub state must be fetched in the parent and passed via prompt. Triggered by a 2026-05-02 ~03:30 UTC incident where the agent retracted correctly-cited `ligolnik/nanoclaw-public` PRs after an unauth-curl 404; deploy-tier feedback at `/workspace/trusted/feedback_github-composio-first.md` generalises here for all trusted-tier containers.

- **no-silent-defer — structured skip-summary file contract (`jbaruch/nanoclaw#277` part A, umbrella `jbaruch/nanoclaw#412`)** — Adds a "Skip-summary file contract (deterministic surfacing)" section to `rules/no-silent-defer.md`. Prose enforcement of "remember to surface the skip" is itself prose under context pressure — the same shape that drove `jbaruch/nanoclaw#265` (CFP `tier3_skipped: nightly budget` buried in a daily summary). The new contract requires any sub-skill that defers or skips work to emit `/workspace/group/.skip-summary-<skill>.json` with a versioned shape (`{schema_version, skill, step, reason, items, technical_failure, occurred_at}`); the caller deterministically checks for the file's existence after the sub-skill returns and surfaces it via `mcp__nanoclaw__send_message`. The owner skill atomic-writes the file (per `coding-policy: stateful-artifacts`) and deletes it as soon as the surfacing call completes — a stale file would re-fire the message every subsequent run. `technical_failure: true|false` lets the owner route transient failures (API timeout, lock contention) differently from policy skips (budget exhausted, deferred-by-design). Linting that verifies skills citing this rule actually emit + delete the file is tracked separately as `jbaruch/nanoclaw#277` part B (lives in admin tile alongside the `follow-me-two-phase-lock.md` reference-citation lint).

- **identity-dual-handle** (new) — Companion to the abstract dual-handle invariant in the `jbaruch/nanoclaw-core` tile's `rules/core-behavior.md`. Records the 2026-04-27 incident where the agent received a single message that addressed it by both its display-name trigger AND its Telegram `@username`, parsed the two surface forms as two addressees, and took on two roles in one turn. The abstract invariant ("never split yourself based on surface form") stays in core; the deploy-tier concrete record lives here. Tracked by `jbaruch/nanoclaw-core#36` (the hygiene companion to that issue's core-side strip — cross-repo auto-close doesn't fire, the issue gets closed manually after both PRs merge). Note: the *identity-theft* form of the same confusion class — agents claiming an example handle as their own — is mitigated separately by the runtime identity preamble (`buildIdentityPreamble` from `ASSISTANT_NAME` / `ASSISTANT_USERNAME`) in `jbaruch/nanoclaw-public`; this rule covers the *role-splitting* form, which the preamble doesn't address.

- **installed-content-immutable** (new) — Codifies the kernel-level read-only contract on `/home/node/.claude/skills/` and `/home/node/.claude/.tessl/` introduced in `jbaruch/nanoclaw#247`. Two read-only bind-mounts layer on top of the writable `/home/node/.claude` parent so `Write`/`Edit` against installed content returns `EROFS` rather than silently mutating an in-memory copy that gets rebuilt at the next container spawn. Documents what's still writable (transcripts, debug, todos, telemetry, session-env, auto-memory overlay), and the canonical staging → promote (`tessl__promote-tiles`) → publish (`publish-tile.yml`) → update (`./scripts/deploy.sh`) → spawn pipeline operators must use to actually change a skill or rule.
- **no-silent-defer** (new) — Codifies that "deferred" is only legitimate when there's a concrete handoff (resumable-cycle continuation, separately-scheduled task with a different cadence, or an explicit message to the owner). Otherwise the work is skipped, and the skip MUST be surfaced via `mcp__nanoclaw__send_message` rather than buried in a daily summary. Triggered by an incident on 2026-04-27 where `nightly-housekeeping` Step 6 routed 9 unanalyzed CFP candidates to `status: open` + `last_verified: today` with `bot_notes: "AI relevance pass deferred (lean-relevant default)"` — none had been through the AI relevance pass, and the morning-brief `last_verified ≤7 days` safety net was actively defeated by the bogus stamp. Companion compliance updates to `check-cfps` and `nightly-housekeeping` ship in `nanoclaw-admin#63`.

### Test infrastructure

- **pytest baseline + CI gate** (new) — Mirrors the admin-tile scaffold (`nanoclaw-admin#59`): `pyproject.toml` carries `[tool.pytest.ini_options]` and a `tests/`-scoped ruff config; `requirements-dev.txt` pins `pytest==8.3.4` and `ruff==0.7.4`; `.github/workflows/test.yml` runs `ruff check tests/`, `ruff format --check tests/`, then `python -m pytest` on every PR and push to `main`. Initial coverage targets the two new scripts in this PR (`register-session.py`, `needs-bootstrap.py`). Folds the trusted slice of `nanoclaw-admin#55` into this PR per OpenAI policy reviewer requiring tests in the same PR as new modules.

### Scripts

- **register-session.py / needs-bootstrap.py emit JSON status** — Per `jbaruch/coding-policy: script-delegation` (JSON-producing). `register-session.py` prints `{"session_id", "session_name", "schema_version", "wrote_state", "wrote_sentinel"}`; `needs-bootstrap.py` prints `{"needs_bootstrap", "current", "stored", "reason"}`. Exit codes remain the authoritative success signal — JSON is for callers that want to log or inspect. SKILL.md updated to mention both contracts.

### Skills

- **trusted-memory: hook-aware bootstrap note** — Restores the 2-line clarification that the agent-runner's `session-start-auto-context` hook (jbaruch/nanoclaw#141) auto-injects MEMORY.md, RUNBOOK.md, and the most-recent daily log before this skill runs, so the bootstrap's value is the **broader** set the hook does NOT cover (group-shared `trusted/` memory, weekly logs, `highlights.md`) plus the per-session sentinel + state-stamping. The note originated in admin's deleted copy (`nanoclaw-admin@13de2a98`) and was lost when admin's `trusted-memory` was deleted in `nanoclaw-admin#60` (rebase resolved the modify/delete conflict by keeping the deletion). Trusted's canonical copy didn't carry it forward; this restores the context.

- **trusted-memory absorbs admin's improvements** — The admin tile carried a parallel `trusted-memory` copy that diverged after `nanoclaw-admin#31` extracted inline Python into helper scripts. Per audit decision (closes `nanoclaw-admin#52`), trusted is the canonical home for this skill. This change pulls admin's structural improvements into trusted's copy:
  - `scripts/needs-bootstrap.py` (new) — sentinel-vs-`$CLAUDE_SESSION_ID` check, replacing the inline 8-line block; exit 0 = bootstrap needed, exit 1 = skip.
  - `scripts/register-session.py` (new) — atomic `session-state.json` + `/tmp/session_bootstrapped` write under `fcntl.LOCK_EX`. Reads session_id from `/workspace/store/messages.db` with a 10s timeout; tolerates `sqlite3.Error` as `session_id=None` rather than crashing the whole bootstrap; refuses to write an empty sentinel (would silently disable bootstrap forever).
  - `scripts/sync-session-id.py` (deleted) — superseded by `register-session.py`. The new script subsumes its session-id mirroring AND adds the sentinel write that previously lived inline as Step 8.
  - `state-schema.md` (new) — documents `session-state.json` shape (`sessions.<name>` subtree + top-level `session_id` back-compat from `jbaruch/nanoclaw#55`) and the `/tmp/session_bootstrapped` sentinel contract per `jbaruch/coding-policy: stateful-artifacts`. Replaces the dangling `reference_session-state-migration.md` link in admin's SKILL.md (file was referenced but never written).
  - `SKILL.md` updated to admin's structure with two adjustments: dangling `reference_memory-types.md` link replaced by inlining the per-type frontmatter examples (the link target was likewise never written), and the `reference_session-state-migration.md` link redirected to the new `state-schema.md`.

  Removal from admin's tile lands in `nanoclaw-admin` separately. Refs `nanoclaw-admin#52`.

### Surface sync

- `tile.json` adds `entrypoint: README.md` per `jbaruch/coding-policy: context-artifacts`.
- `README.md` and `CHANGELOG.md` introduced (none existed previously). Both will be maintained going forward as required by the policy.

The README's rules-table summaries are auto-extracted first-paragraph excerpts from each rule file. Refine them per rule when the wording is misleading; this commit is a structural bootstrap, not authored prose.

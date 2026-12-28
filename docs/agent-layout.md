# Generated agent layout

Every harness starts from `AGENTS.md` (`CLAUDE.md` imports it). It holds
the gates, stack commands and skill triggers. Load the listed skills before
acting, including by path when the harness has no skill support.
`## Project specifics` comes last and belongs to the repository.

## Which rule applies

| Situation | Decision | Owner |
| --- | --- | --- |
| An operator names a conditional action | Wait while pending. Ask on failure or missing proof. Act once every condition holds. | *Autonomy and escalation* |
| A narrower local rule applies | Follow it. Ask if rules conflict or a wider exception is needed. | *When instructions and reality disagree* |
| Opening any PR or leaving draft | Require passing local tests and checks, clean independent review and clean local kit review and scan if the kit is installed on the trusted base. Apply the bot draft rule below when readying a bot PR. | `pull-requests` |
| Readying a bot draft | Verify the current head. Only routine Release Please PRs limited to generated release metadata skip independent review. All other gates still apply. Dependabot always requires independent review. | `pull-requests` and `fresh-eyes-review` |
| A check was skipped | Distinguish a satisfied status from evidence that a mandatory suite ran. Investigate and report advisory failures. | *Definition of done* and the branch protection runbook |
| Review covered only part of the change | Request the missing coverage. A partial review cannot clear the gate. | `review-guidelines` and `fresh-eyes-review` |
| A review finds an issue within scope | Verify it, fix every valid finding and repeat local review until clean. Escalate genuine blockers and operator decisions. | `fresh-eyes-review` |
| A PR is ready | Stop there unless the operator authorized the merge. Recheck live gates before acting. | *GitHub operations* |
| An issue tracker or review kit is installed | Follow its local rules within operator authority. Installation alone grants no new permissions. | `## Project specifics` |

## Skills

Each type generates these skills:

| Skill (`.agents/skills/<name>/SKILL.md`) | Types |
|---|---|
| `pull-requests`, `worktrees-and-scratch`, `verify-external-claims`, `fresh-eyes-review`, `review-guidelines`, `delegation` | all |
| `screenshot-review` | `nextjs`, `swift`, `android`, with `--screenshots` |
| `baseline-process`, `public-site-indexing` | `nextjs` |
| `local-validation-<type>` | `nextjs`, `swift`, `rust`, `python`, `android` |

Load `screenshot-review` before generating, reviewing or promoting screenshots,
or changing captured views or other user-facing visuals. Load any repository-owned
visual guidance named in `## Project specifics` first, then use the generated
`docs/screenshot-review.md` for the repository's platform. The shared skill and
platform doc come with `--screenshots`. Follow the repository's documented
process for tracked screenshots and captured views even without the shared
skill. Use optional inspection tools only when available. Every hub requires
visual and privacy review before committing regenerated assets and excludes
live or private data from capture.

In Next.js, the hub points to `baseline-process` for inline suppressions,
advisory acceptance, Dependabot alert dismissal and baseline edits. The skill
routes to `docs/lint-baseline.md` and `docs/advisory-baseline.md`. The weekly
Baseline review reports drift and review dates. Use `npm run audit:production`
and `npm run verify:baselines` for pre-push validation.

Each skill is mirrored as a relative symlink,
`.claude/skills/<name>` to `../../.agents/skills/<name>`, because Claude Code
doesn't scan `.agents/` but does follow symlinked skill folders. Codex,
OpenCode and Antigravity read `.agents/skills` directly. OpenCode also scans
`.claude/skills`, so it finds each skill twice and logs a `duplicate skill
name` warning for each one. Both copies are the same file, so the skill's text
is the same, but OpenCode loads them concurrently and lists the copy it kept,
by path, in its system prompt, so that path can differ between sessions and
cost a prompt cache miss (`skill/index.ts` and `session/system.ts` in
[OpenCode v1.19.3](https://github.com/anomalyco/opencode/tree/v1.19.3),
checked 2026-10-22). The generated
`.gitignore` ignores `.agents/*` and `.opencode/*` but re-includes
`!.agents/skills/` and `!.opencode/agents/`, so these files are committed.

Every type also gets `.claude/settings.json`, Claude Code's shared project
settings. It sets only `attribution.sessionUrl` to `false`, so commits and pull
requests from cloud or Remote Control sessions carry no claude.ai session link
(Claude Code settings reference, checked 2026-11-23). The file is the
repository's own: add permissions, hooks or other keys there, and `--check`
still judges only that one key.

Each `local-validation-<type>` skill describes CI tiers, test configuration
and formatter scope as generated, and says which repository file to check for
the current ones. It tells agents to load first a repository-owned validation
skill named in `## Project specifics`, which governs where it is narrower, so
a repository keeps its own tiers, ports and test-server notes there rather
than in `AGENTS.md`.

The lead session delegates by default and verifies integrated work. Use
`delegation` to check which models and reasoning effort levels the current
runtime supports before assigning work.

`verify-external-claims` grounds answers and changes in the project and task.
Check project files and authorized services where needed, and say which
findings apply and what remains unverified. Cite current primary evidence and
source dates for changeable claims. The skill separates installed skills from
unused dependency files and shared upstream corrections from project rules.
`--adopt` never updates or removes a third-party skill. See
[Checking and adopting](existing-repositories.md#checking-and-adopting)
for the `shadowed` check.

## Reviews

The implementer loads `fresh-eyes-review` to decide when review is
required, prepare the handoff and handle findings. Reviewers use
`review-guidelines`. Only the stack section varies. Add repository rules
under `### Code review rules` in `## Project specifics`.

Another person or agent reviews the work. A separate agent can use the
same harness and model as the implementer. Cross-family review is optional.
The independent fresh-eyes reviewer checks the operator request, linked
issue, PR metadata, validation evidence and all prior review findings.
Native local kit checks take the committed diff as their review input.

Check the trusted base for gh-agent-kit's installation, criteria and native
local checks for the selected runtime. If installed there, complete local
kit review and security scan before opening a PR. Run the native checks on
all supported inputs, using supported partitions for oversized changes.
Before running a check, use the trusted kit's documented support boundaries
to identify unsupported inputs or runtimes. Use a separate read-only agent
for each check with an explicit support gap or multiple native partitions.
The agents work independently of one another and of fresh-eyes review,
applying the trusted kit criteria to gaps and behaviour across coverage
boundaries, including interactions between partitions of every split check.
Complete required specialist visual and privacy checks. Record and verify full
coverage for each check on the same base and head before clearing the gate.
Missing coverage blocks readiness. Native failures still require recovery,
and hosted checks still apply.

When the base verifiably has no kit, including for first-install PRs, run
standard checks and fresh-eyes review without running the proposed head kit.
Unreadable or incomplete base information requires verified coverage before
proceeding.

Local rounds continue until coverage is complete, valid in-scope findings are
resolved and no decision is pending. The local verdict gives operator
decisions priority over findings the implementer can fix. Count local and
hosted rounds separately.
Escalate open blockers after three hosted rounds.

The supplied reviewers, `.claude/agents/fresh-eyes-reviewer.md` and
`.opencode/agents/fresh-eyes-reviewer.md`, have no built-in edit tool.
Both load `review-guidelines` from the base branch when the change edits
it. Use the head copy only on confirmed absence. Stop on read errors.
The implementer or a person can request a review of a branch or PR.

### The OpenCode reviewer

The OpenCode reviewer has no built-in edit, subagent or shell tool. MCP,
plugin and custom tools follow the user's OpenCode configuration, whose
default allows them, so a connected server's write tools stay available to it.
It reviews the diff and validation results the implementer or person hands
it, asks for the diff when it has none, and reads files with OpenCode's read
tools, which ask before reading most paths outside
the project, such as a diff saved to a scratch directory. It sets
`external_directory: ask` for that, since OpenCode V2 allows those reads
without asking by default, where V1 asks
([Migrate from V1](https://dev.opencode.ai/v2/docs/migrate-v1/), checked
2026-10-22). On V1 the agent's rule comes after OpenCode's defaults and the
user's own configuration, so the reviewer also asks for the directories those
allow, such as OpenCode's temporary directory, except its tool output
directory (`agent/agent.ts` and `permission/index.ts` in v1.19.3, checked
2026-10-22). It gets no shell
because OpenCode's shell rules see each command in a line separately and keep
a redirect only when it sits directly on one command, so an allowed `git log`
still writes in `git diff && git log > notes` (`tool/shell.ts`,
`session/tools.ts` and `agent/agent.ts` in
[OpenCode v1.19.3](https://github.com/anomalyco/opencode/tree/v1.19.3), the
current npm release, checked 2026-10-16). It denies both `bash` and `shell`.
OpenCode v1.19.3 keeps `bash` as the shell tool's permission key, says it will
be renamed (`tool/shell/id.ts`), and accepts and ignores a `shell` key. The
[permissions page](https://opencode.ai/docs/permissions/) for this agent
format names only `shell`. OpenCode V2 reads this format and maps its `bash`
to V2's `shell` action
([Migrate from V1](https://dev.opencode.ai/v2/docs/migrate-v1/)). All three
were checked 2026-10-22; under either key name, the reviewer has no shell.
OpenCode's free-tier models on its own provider currently refuse an agent
whose shell is denied, with "OpenCode's free tier can only be used from within
OpenCode" ([OpenCode issue 49723](https://github.com/anomalyco/opencode/issues/49723),
open on 2026-10-22), so run this reviewer with another model. `bash: ask` or a
narrow allow rule avoids that error, but a command that yields no pattern,
such as a bare `> file`, skips the shell check, so either would let the
reviewer write.

### The Claude Code reviewer

Claude Code could block a subagent's Bash commands with a `PreToolUse` hook in
its frontmatter, but it skips a project subagent's frontmatter hooks in a
folder whose workspace trust dialog was never accepted, such as a clone where
it has only run as `claude -p`, which never shows that dialog
([Claude Code subagents](https://code.claude.com/docs/en/sub-agents) and
[permissions](https://code.claude.com/docs/en/permissions), checked
2026-10-16). Whether such a hook runs would depend on the folder, and it would
also have to parse shell commands, which the OpenCode case shows is hard to do
completely. So the Claude Code reviewer is read-only by instruction: its file
tells it to use Bash only for read-only commands.

## `## Project specifics`

`## Project specifics` belongs to the repository. The guidance on what goes
there is in a generated section of the hub, *When instructions and reality
disagree*, so it stays current through `--adopt`: durable rules with
stop-and-ask items first, never edits to the generated sections or
template-owned files, reference material in a repository-owned skill, and dated status in
`docs/current-work.md`, a repository-owned file every type gets. The Next.js
App Router note sits outside the `next dev`-managed markers because `next dev`
rewrites everything between them; a repository on the Pages Router says so
under `## Project specifics` rather than editing the note.

## Why the hub is short

Why split it? Harnesses cut long instruction files off, and `## Project
specifics` is last, so it's lost first:

- Antigravity reads at most 24,000 B per rule file (its built-in rules
  documentation, checked 2026-10-03).
- Codex stops at `project_doc_max_bytes`, 32 KiB by default
  (`openai/codex` `agents_md.rs` at `c542fb9`, checked 2026-10-03).
- OmO Native, OMO's standalone `omo` command (npm `omo-ai` 5.1.41 on the
  senpi engine 2026.10.21-1; their packaged source, read 2026-10-22), loads
  `AGENTS.md` from the working folder and its ancestors at startup, up to
  64 KiB per file and 128 KiB in all. When it reads a file in a subfolder, it
  injects that folder's `AGENTS.md` as Directory Context, up to 32 KiB per
  file. Its built-in rules extension also adds a second copy of an
  `AGENTS.md` it did not load at startup, on edits and writes as well as
  reads, which it cuts at 12,000 characters (`PI_RULES_MAX_RULE_CHARS`) with
  a `[Rule truncated. Read full rule: <path>]` marker. OMO's OpenCode edition
  (npm `oh-my-openagent` 5.1.41) injects Directory Context on reads only, cut
  to fit the remaining context window, and adds no second copy.

The truncated OMO copy is a duplicate, so OMO needs no setting. To drop it,
run `omo` with `--pi-rules-mode static`. Directory Context still injects the
full file on reads, but an edit or write in a subfolder that wasn't read
first then gets no nested `AGENTS.md`. This only matters for sessions
started above the repository, since a repository root's `AGENTS.md` loads at
startup. Keep stop-and-ask rules first in `## Project specifics` for
the other harnesses. The 20,000 B `AGENTS.md` warning target stays the same.

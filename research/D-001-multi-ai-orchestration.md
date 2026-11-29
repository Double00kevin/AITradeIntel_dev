# Research Assignment D-001: Subscription-First Multi-AI Orchestration

**STATUS: PARTIAL**

Prepared 2026-11-29 in a Claude Duet thread. Research only. Nothing was installed or executed, no accounts were created, nothing on your computer was touched, and no paid API was used. Repository source files were read as text (READMEs, manifests, auth and launcher code).

**Tag legend used throughout**

- **VERIFIED**: seen in first-party docs or in the repository's own source, with a URL in section 10.
- **NEWS**: reported by a third party only; not confirmed by the vendor.
- **INFERENCE**: my reasoning from verified facts.
- **UNTESTED**: plausible from docs and source, never run.
- **UNKNOWN**: not found or conflicting.

Why PARTIAL: vendor terms and repository source were verified, and I personally re-checked the load-bearing quotes (Anthropic's legal page, Claude Code headless docs, both vendor plugin READMEs). Nothing was run on Windows 11, and xAI's terms for scripted subscription use could not be found.

---

## 1. Executive summary

**Bottom line (INFERENCE from VERIFIED parts):** you do not need a third-party orchestration platform. The simplest compliant setup is:

- **Claude Code as the lead agent**, signed in with your Ultra plan.
- **`openai/codex-plugin-cc`**, OpenAI's own Claude Code plugin, to hand tasks to Codex on your ChatGPT login.
- **`xai-org/grok-build-plugin-cc`**, xAI's own Claude Code plugin, to hand tasks to Grok Build on your xAI login.
- **One shared Git or Markdown knowledge repo** (`AGENTS.md`, a `CLAUDE.md` that imports it, shared skills, research outputs as files).

Both plugins are built by the vendors whose CLIs they call. They shell out to the official, unmodified binaries on your own logins, which is the one pattern all three vendors' docs clearly support.

**Key findings**

1. **Anthropic is the binding constraint (VERIFIED).**
   - Allowed: "an end user … signing in to the unmodified Claude Code binary with their own Claude subscription".
   - Forbidden: third-party developers routing requests "through Free, Pro, Max, or Ultra plan credentials", or collecting, storing or intermediating Claude.ai tokens.
   - Anthropic cut subscriptions off from OpenClaw-style tools in April 2026 (NEWS). OpenCode removed Claude login in February after legal requests (NEWS).
2. **OpenAI is the most permissive (VERIFIED).**
   - `codex exec` reuses your ChatGPT login.
   - Since 2026-09-29 "Sign in with ChatGPT" officially lets plan usage work in partner apps.
   - OpenAI still recommends API keys for CI/CD and automation.
   - `codex mcp-server` has been **removed**. Its replacement, `codex app-server`, is labelled experimental.
3. **Grok Build is real (VERIFIED).**
   - It launched 2026-05-25 as an official xAI terminal agent with headless `grok -p`, MCP, subagents and a PowerShell installer.
   - xAI documents API keys for CI and says **nothing** about third-party harnesses driving a subscription session (UNKNOWN).
4. **Of the 8 repos you listed:**
   - Fit the subscription-first pattern cleanly: **two**, Consilium and awslabs CLI Agent Orchestrator (CAO). Both need WSL on Windows.
   - Clean but without Grok: **two**, cezar and orchestrator-mcp.
   - **Rejected:** three of them reuse or spoof OAuth credentials in at least one code path (Hermes Agent, Clayrune, agentdeck). ryderderder/orchestrator is clean but dormant.
5. **Billing trap that applies to every option (VERIFIED):**
   - If `ANTHROPIC_API_KEY` is set, `claude -p` bills the API instead of your plan.
   - If an OpenAI API key is used, Codex bills separately from your ChatGPT allowance.
   - Keep those variables unset for subscription runs.
6. **Credit accounting check (INFERENCE):** claude.com/pricing says Ultra includes "$200/mo in API credits". Your "$200/month in Claude API credits" is very likely that same allowance, not an additional one.

**Recommended shortlist (detail in section 6):**

1. Native baseline plus the two vendor plugins (primary).
2. TemurTurayev/consilium (council-style cross-review across all three, WSL).
3. awslabs/cli-agent-orchestrator (heavier supervisor/worker platform with scheduling and memory, WSL2).

**Single biggest open uncertainty:** whether xAI considers a script or third-party tool driving a SuperGrok/Premium-authenticated `grok -p` session to be "authorized automated means" under its Acceptable Use Policy. Nothing first-party addresses it.

---

## 2. Verified candidate inventory

All eight listed repos exist (VERIFIED via the GitHub search API on 2026-11-29). Stars and dates are point-in-time.

### 2a. Your listed candidates

| # | Repo | License | Stars | Created | Last push | Language | What it actually is (VERIFIED from source) |
|---|---|---|---|---|---|---|---|
| 1 | open-mercato/cezar | MIT | 1,183 | 2026-05-19 | 2026-11-29 | TypeScript | Desktop/web agent dev environment; spawns `claude --print … stream-json` and `codex app-server`. npm 0.20.0 (2026-11-15). |
| 2 | ryderderder/orchestrator | MIT | 13 | 2026-07-12 | 2026-08-09 | Python | Single-file tmux "teammates" over `claude`, `codex`, `grok`, Gemini, Antigravity. Dormant ~3.5 months. |
| 3 | awslabs/cli-agent-orchestrator (CAO) | Apache-2.0 | 1,744 | 2025-07-29 | 2026-11-29 | Python | Supervisor/worker orchestration of interactive CLIs in tmux. v2.5.5 (2026-11-24), labelled "Beta". |
| 4 | crAK1644/orchestrator-mcp | MIT | 11 | 2026-08-02 | 2026-10-18 | Python | MCP server/plugin for one CLI to consult another. v0.12.0. No Grok. |
| 5 | NousResearch/hermes-agent | MIT | 266,961 (search API) | 2025-07-22 | 2026-11-29 | Python | Standalone general agent, **not** a CLI orchestrator. Calls vendor APIs itself. Release v0.22.5 seen (2026-10-22). |
| 6 | SanHsien/agentdeck | AGPL-3.0 | 1 | 2026-07-29 | 2026-11-29 | Python | Windows tray app: quota viewer plus read-only "council". v0.43.0. |
| 7 | clayrune-io/clayrune | MIT, except proprietary `mc_remote/` and `mc_tunnel/` | 18 | 2026-03-13 | 2026-11-26 | Python | Flask "mission control" for Claude Code only; scheduler, memory, phone tunnel. ~1,433 commits. |
| 8 | TemurTurayev/consilium | MIT | 9 | 2026-06-11 | 2026-11-22 | Rust | Council / cross-review / task-split orchestrator over `claude -p`, `codex exec`, `grok -p`, agy. v0.2.3 beta. |

Hermes' star and issue counts (about 267k stars, 54k open issues) are unusual. A page fetch showed about 264k stars, so the figure is probably real, but treat it as UNVERIFIED for quality signal.

### 2b. Additional candidates discovered (screened 25+, 8 viable)

| Repo | License | Stars | Last push | Providers | Invocation (VERIFIED unless noted) |
|---|---|---|---|---|---|
| openai/codex-plugin-cc | Apache-2.0 | 35,526 | 2026-07-08 | Codex from inside Claude Code | **Vendor-built (OpenAI).** Wraps the local `codex` binary and Codex app server; "uses your local Codex CLI authentication"; "ChatGPT subscription (incl. Free) or OpenAI API key". |
| xai-org/grok-build-plugin-cc | Apache-2.0 | 296 | 2026-11-07 | Grok Build from inside Claude Code | **Vendor-built (xAI).** "shells out to the real `grok` CLI"; needs "a logged-in Grok CLI session". Review mode is read-only. v0.2.1. |
| BeehiveInnovations/pal-mcp-server (`clink` tool) | Apache-2.0 per worker; GitHub reports NOASSERTION | 11,868 | 2026-11-23 | Claude, Codex, Gemini CLIs; Grok via custom preset (UNTESTED) | Official CLI subprocesses. But `server.py` refuses to start without at least one API configuration, and its other tools are API-billed. |
| olsenbrands/fable-foreman | MIT | 152 | 2026-10-22 | Claude lead; Codex and Grok workers | Claude Code skill plus agents dispatching to `codex exec` and `grok`; asks for consent before billable dispatch. Bash scripts, so Git Bash/WSL likely (INFERENCE). |
| nimbalyst/nimbalyst | MIT | 2,129 | 2026-11-29 | Claude (Agent SDK), Codex (Codex SDK) | Native Windows desktop app, Markdown-centric. No Grok. Claude Agent SDK on plan login is a gray zone (section 4). Telemetry on by default, opt-out. |
| Enderfga/claw-orchestrator | MIT | 625 | 2026-11-29 | Claude, Codex, Grok Build, Antigravity, OpenCode | Runtime over logged-in CLIs; `fanout --synthesize`; per-turn cost logging. **Red flag:** multi-account rotation feature. Windows support not stated. |
| hristo2612/jinn | MIT | 329 | 2026-11-13 | Claude, Codex, Grok, Hermes, Antigravity | Gateway daemon with cron and an MCP server. Mentions a "loopback proxy" whose role is UNKNOWN. |
| kbwo/ccmanager | MIT | 1,281 | 2026-10-27 | Claude, Codex, Gemini, and others | Interactive session manager without tmux. Not headless or scheduled. |

---

## 3. Detailed comparison matrix

Columns are condensed. "Win" means Windows 11. "Sub-auth" means it runs the official CLI on your own login without extracting or replaying tokens.

### 3a. Provider coverage, auth and platform

| Candidate | Claude Code | Codex | Grok Build | Sub-auth method | Windows 11 | Headless |
|---|---|---|---|---|---|---|
| **Native + vendor plugins** | Host | Plugin, via app server | Plugin, `grok -p` | Official CLIs, local logins (VERIFIED) | Claude native, sandbox needs WSL2. Codex native with a native sandbox. Grok: see section 9 (UNKNOWN). | `claude -p`; plugin background jobs |
| Consilium | `claude -p` stream-json | `codex exec --json` | `grok -p` streaming-json | Official CLIs; Claude headless via `claude setup-token` | WSL only | Yes |
| CAO | Interactive in tmux | Interactive in tmux | `grok`, interactive only | Official CLIs, screen-scraped | **WSL2 required**: refuses win32 | Via its API/MCP |
| cezar | `claude --print` | `codex app-server` | **No** (issue #584 open) | Official CLIs; reads credential files only to show identity | Native x64 installer; open Windows bugs | Yes |
| orchestrator-mcp | Yes | Yes | **No** | Official CLIs; **strips `*_API_KEY` from child env** | "Not currently tested" | Via MCP |
| ryderderder/orchestrator | Yes | Yes | Yes | Official CLIs; scrapes `/usage` | macOS/Linux, so WSL | Yes |
| Hermes Agent | **Spoofs Claude Code** (see 7) | Reuses Codex OAuth client ID against backend API; opt-in `codex app-server` mode | Own OAuth to api.x.ai | **Non-compliant paths by default** | Native | Yes |
| Clayrune | Yes | Yes | No | CLI, but reads Claude OAuth token for an undocumented usage endpoint | Native | Scheduler |
| agentdeck | Read-only council | Read-only council | Custom command only | CLI, but refreshes Antigravity OAuth against an internal Google endpoint | Windows only | Task Scheduler job |
| PAL `clink` | Yes | Yes | Custom preset | Official CLIs, but the server needs an API config | WSL guide | Via host |
| fable-foreman | Lead | `codex exec` | `grok` | Official CLIs | Git Bash/WSL (INFERENCE) | Via Claude |

### 3b. Orchestration features and fit

| Candidate | Parallel / delegation | Shared memory | Skills | Scheduling | MCP | Cost/usage tracking | Security notes | Non-coding fit | Setup burden |
|---|---|---|---|---|---|---|---|---|---|
| **Native + plugins** | Claude subagents (20 at once), workflows; `/codex:rescue`, `/grok-build:delegate` background jobs | Repo files, CLAUDE.md/AGENTS.md | Agent Skills (folders differ per tool) | Claude Desktop local tasks (app open, PC awake) or cloud routines (no local files); Windows Task Scheduler (INFERENCE) | Claude is host | Claude `/usage`, JSON cost, OTel; Grok JSON cost; Codex per-CLI | Vendor-built bridges; Grok plugin read-only by default for review; delegate is write-capable by policy | Good (UNTESTED for long memos) | **Lowest**: 2 plugin installs |
| Consilium | Council, peer review, synthesis, task split | No | No | No | MCP server | Local SQLite run count | Web UI 127.0.0.1 with origin check; `setup-token` stored in plain-text `~/.consilium/secrets.env`; agy edits use bypass flag | **Strong** for cross-review of research | Medium (WSL, Rust binary, beta) |
| CAO | Supervisor/worker (`handoff`, `assign`, `send_message`) | Markdown wiki plus SQLite | Yes | `cao schedule` cron | Fleet MCP server | None found | Runs `claude --dangerously-skip-permissions` and `codex --yolo`; API on :9889 with no auth by default; screen-scraping breaks when CLIs change | Good | High |
| cezar | Worktree-parallel, child tasks, YAML workflows | No | Markdown skills | Automations | MCP client | Token/cost plus plan-limit dashboard | Web UI 127.0.0.1, no built-in auth; Codex defaults to `danger-full-access` | Weak (built around diffs and PRs) | Medium |
| orchestrator-mcp | One-to-one consultations | No | No | No | MCP server | SQLite turns, cost, dollar ceilings | Read-only and network-off sandboxes; refuses bypass flags; localhost dashboard with token | Medium | Low–medium |

---

## 4. Subscription and billing compatibility

### 4a. Anthropic (Claude Ultra)

**Allowed (VERIFIED):**

- `claude` and `claude -p` signed in with your plan. The unmodified binary on your own login is explicitly allowed.
- `claude setup-token` creates a one-year OAuth token "for CI pipelines, scripts, or other environments where interactive browser login isn't available" (Pro, Max, Team, Enterprise).
- Cloud scheduled tasks (routines) "draw down subscription usage the same way interactive sessions do", capped at 100 runs per hour.
- Usage limits "assume ordinary, individual usage of Claude Code and the Agent SDK".

**Forbidden (VERIFIED):**

- Third-party apps offering Claude.ai login.
- Routing requests through plan credentials on behalf of their users.
- "collect, store, or intermediate Claude.ai credentials or session tokens".
- Consumer Terms ban "automated or non-human means, whether through a bot, script, or otherwise", except via API key or "where we otherwise explicitly permit it". The Claude Code headless, `setup-token` and routines docs are that explicit permission for Claude Code itself (INFERENCE).

**Gray zone (VERIFIED conflict):**

- The support article says "Claude Agent SDK, `claude -p`, and third-party app usage still draw from your subscription limits".
- The legal page tells Agent SDK developers to use API keys.
- Nimbalyst and similar Agent-SDK apps on plan login fall here. Avoid that pattern until Anthropic reconciles the two pages.

**Billing traps (VERIFIED):**

- With `ANTHROPIC_API_KEY` set, "In non-interactive mode (`-p`), the key is always used when present".
- `--bare` mode "never reads OAuth credentials" and "will become the default for `-p` in a future release". Subscription-based `claude -p` scripts must then avoid `--bare`, and may need changes when that default flips (INFERENCE).

**API credits:**

- Ultra's included API credits apply when the SDK or `claude -p` run with an API key (2026-10-07 support notice, per worker; VERIFIED there).
- Use that key only for runs you deliberately want billed to credits.

### 4b. OpenAI (ChatGPT Pro, $100 tier)

- **Plan (VERIFIED):** the $100 Pro tier exists ("Plans at $100, $200, or $500 USD per month"). "Pro plans currently have no five-hour limit."
- **Codex on your login (VERIFIED):** `codex login` (ChatGPT) or `--device-auth`; "`codex exec` reuses saved CLI authentication by default."
- **Separate billing (VERIFIED):** "API-key sessions use separate API pricing, not your ChatGPT allowance."
- **Automation guidance (VERIFIED):**
  - OpenAI recommends API keys for "programmatic Codex CLI workflows, such as CI/CD jobs".
  - ChatGPT-login CI is "an advanced workflow for enterprise and other trusted private automation"; "Do not use this workflow for public or open-source repositories."
  - The Codex GitHub Action documents API-key auth only.
  - Codex access tokens for automation are Enterprise-only.
- **Third-party apps (VERIFIED):** ChatGPT Plus/Pro subscribers can use their plan in participating apps via Sign in with ChatGPT (terms effective 2026-11-04). Partners per NEWS include Hermes Agent, OpenCode, Warp and Conductor.
- **app-server (VERIFIED):** "experimental and isn't supported for production workloads"; "App-server authentication has never been permitted for commercial or hosted services". INFERENCE: personal local use through `codex-plugin-cc` is the intended use case.

### 4c. xAI (SuperGrok / X subscription)

- **Plan names (VERIFIED, conflicting):**
  - Since 2026-10-12, the $30/mo tier is sold as X Subscription "Premium", including "the benefits of SuperGrok".
  - The current pricing page lists Build from the $8 Plus tier upward.
  - The launch post said "SuperGrok and X Premium Plus subscribers".
  - Which tier your account is on, and whether it includes Build, is UNKNOWN until you check your account.
- **Auth (VERIFIED):** browser login, device code, external provider, or `XAI_API_KEY`. "For CI/CD and headless automation, set the `XAI_API_KEY` environment variable." The signed-in session takes precedence over the env var (per worker reading of docs).
- **Terms:**
  - The Acceptable Use Policy bans "Accessing the Services through unauthorized automated or non-human means" and circumventing rate limits (VERIFIED).
  - Nothing says whether `grok -p` on a subscription session counts as authorized (UNKNOWN).
  - INFERENCE: xAI shipping both `-p` headless mode and its own Claude Code plugin is strong evidence that scripted use of the official CLI is intended. It is not a terms statement.

### 4d. Your other line items

- **Claude Duet:** "included in Pro, Max, and Ultra plans" and "shares your plan's usage limits" (VERIFIED, claude.com/blog/claude-duet). The "$500/week promotional credits" were **not found** on any first-party page read (UNKNOWN; may be an account-level offer).
- **ChatGPT Work:** real, launched 2026-07-09 (VERIFIED).
- **Alfred / ChatGPT Dot:** "Alfred" is not an OpenAI product name. OpenAI's "dots" are personal agents users name themselves (NEWS, TechCrunch). "Alfred" is most likely your dot's name (INFERENCE).
- **Grok Bot:** real; on Premium and above; has scheduled routines (VERIFIED, docs.x.ai/grok-bot/faq).

---

## 5. Native orchestration alternatives

### 5a. Claude Code (VERIFIED, code.claude.com docs)

- **Agents:** subagents (`.claude/agents`, up to 20 concurrent, nested 3 deep), dynamic workflows, background agents (`claude --bg`), and cross-session messaging.
- **Agent teams:** experimental and interactive only; "In non-interactive mode with the -p flag … Claude doesn't spawn teammates".
- **Docs statement that decides the architecture:** "In every approach the workers are Claude sessions. To involve a different tool, expose it to Claude as an MCP server." Other tools can also be called through Bash or plugins.
- **Headless:** `-p` with JSON or stream-JSON output, `--resume`/`--continue`; hooks; skills (Agent Skills standard); plugins; MCP client; Claude Code as an MCP server.
- **Scheduling:**
  - Cloud routines run on the subscription but can't see local files.
  - Desktop local scheduled tasks run only while the app is open and the PC awake.
  - `/loop` runs inside a session.
- **Usage tracking:** `/usage`, `total_cost_usd` in JSON output (an estimate), and OpenTelemetry.
- **Windows:** native install; Git Bash optional. "On native Windows, Claude Code runs commands unsandboxed"; sandboxing needs WSL2. WSL and native sessions can't message each other.

### 5b. Codex (VERIFIED, learn.chatgpt.com docs)

- `codex exec`: headless, read-only by default, `--json`, `--output-schema`, `resume`. `--full-auto` has been removed.
- Reads AGENTS.md; supports skills (`.agents/skills`), subagents and an MCP client.
- **`codex mcp-server` removed**, replaced by the experimental JSON-RPC `codex app-server`. The removal version is UNKNOWN; one blog says v0.149.1.
- Codex SDK. Cloud tasks. Automations run in the ChatGPT app only, not the CLI.
- Windows: **native Windows sandbox**, recommended by default.
- Usage tracking: per-CLI. A `/status` command was not confirmed (UNKNOWN).

### 5c. Grok Build (VERIFIED, x.ai / docs.x.ai)

- Launched 2026-05-25 in early beta. Open-sourced 2026-07-15; the Apache-2.0 license is NEWS only. Latest version seen: v1.0.92 (2026-11-19); another worker saw a changelog stopping at v1.0.46, likely a stale page.
- `grok -p` headless with `--output-format plain|json|streaming-json`; JSON output includes cost. Resumable sessions.
- Subagents, Workflows (2026-07-23), Memory (2026-09-16), MCP "out of the box", ACP.
- `/loop` tasks expire after 7 days; local only.
- Reads AGENTS.md and CLAUDE.md. Claims to read Claude Code skills, plugins, agents and MCP config automatically.
- **Windows (UNKNOWN, conflicting):** a PowerShell installer (`irm https://x.ai/cli/install.ps1 | iex`) and `grok.exe` exist. One overview read lists only macOS and Linux as supported; another says Windows works via PowerShell, Git Bash or WSL. The sandbox is documented for Linux and macOS only.

### 5d. Shared standards

- **AGENTS.md (agents.md):**
  - Codex reads it natively; Grok reads it plus CLAUDE.md.
  - Claude Code reads AGENTS.md only when there is no CLAUDE.md. Otherwise put `@AGENTS.md` inside CLAUDE.md, and use that import rather than a symlink on Windows.
- **Agent Skills (agentskills.io):** Claude Code and Codex both follow it, but the folders differ: `.claude/skills` and `.agents/skills`. Grok reads `.grok/skills`, `~/.agents/skills` and Claude's skills. INFERENCE: keep one canonical folder and copy or sync it.

### 5e. The "shared knowledge repo" baseline

Can a shared repo plus native workflows replace an orchestration platform? **Yes, for your four workstreams (INFERENCE).**

- **VERIFIED, piece by piece:** each tool has an official headless CLI that emits JSON, resumes sessions, and runs on your own login. Both cross-vendor bridges are vendor-built plugins.
- **UNTESTED:** the end-to-end chain from Claude Code calling Codex and Grok on Windows 11, outside a git repo, with long research prompts.
- **Proposed layout (INFERENCE):**
  - One Git repo (private GitHub, so Duet and cloud sessions can read it too).
  - `AGENTS.md` holds the canonical conventions and source-citation rules; `CLAUDE.md` contains `@AGENTS.md` plus Claude-only notes.
  - `skills/` is the canonical folder, mirrored to `.claude/skills` and `.agents/skills`.
  - Folders: `briefs/premarket/YYYY-MM-DD.md`, `explainers/`, `education/`, `research/`.
- **Scheduling (INFERENCE):** a Windows Task Scheduler job calling `claude -p` is the only fully local, durable scheduler that covers all three tools. Cloud routines suit tasks that need only the repo and connectors, not local files.
- **Duet, Alfred and Grok Bot integration (INFERENCE):** no candidate integrates with Duet, Alfred or Grok Bot. The repo, or a Drive folder, is the integration point: each assistant reads and writes the same Markdown files.

---

## 6. Recommended shortlist (maximum three)

### #1 Native baseline + `openai/codex-plugin-cc` + `xai-org/grok-build-plugin-cc` (primary)

- **Why:** simplest; vendor-built bridges; official CLIs on your own logins (VERIFIED). It covers all three providers. Claude Code and Codex run natively on Windows.
- **Weaknesses:**
  - The Codex plugin was last pushed 2026-07-08 and wraps the experimental app server.
  - The Grok plugin is v0.2.1. Grok on Windows is UNKNOWN.
  - Both bridges are framed around code review and "rescue" tasks. Free-form research delegation is plausible but UNTESTED.
  - Claude Code runs unsandboxed on native Windows.
- **Confidence:** about 70% (INFERENCE) that it covers the pre-market, explainer and education workstreams with no third-party platform. The main risks are Grok on Windows and the plugins' code-centric prompts.

### #2 TemurTurayev/consilium (structured cross-review)

- **Why:** the only third-party tool found that drives `claude -p`, `codex exec` and `grok -p` all on subscription logins with a council, peer-review and synthesis pattern (VERIFIED from source). That pattern suits independent quant research and fact-checking a pre-market brief. MCP server; loopback-only web UI.
- **Weaknesses:** WSL only; beta (v0.2.3); single maintainer; 9 stars; no scheduler. `CLAUDE_CODE_OAUTH_TOKEN` is stored in plain text, so you would need to harden its file permissions.
- **Use if:** #1's ad-hoc delegation proves too unstructured for research cross-checks.

### #3 awslabs/cli-agent-orchestrator (CAO) (full platform, if one is ever needed)

- **Why:** most mature multi-provider option with Grok Build support (AWS Labs, Apache-2.0, v2.5.5, active). Supervisor/worker delegation, cron scheduling, persistent memory, skills, fleet MCP server.
- **Weaknesses:**
  - Requires WSL2.
  - Launches Claude with `--dangerously-skip-permissions` and Codex with `--yolo`.
  - Unauthenticated local API on :9889.
  - Screen-scrapes interactive CLIs, which breaks easily when a CLI updates. No cost tracking.
- **Use if:** only if #1 and #2 can't meet scheduling and delegation needs, and only inside an isolated WSL distro.

**Runner-up, not shortlisted:** open-mercato/cezar. It is the most polished and runs natively on Windows, but it has no Grok support and is coding-centric. Reconsider it if you drop Grok, or if issue #584 lands.

---

## 7. Evidence-based reasons for rejecting candidates

| Candidate | Decision | Evidence |
|---|---|---|
| NousResearch/hermes-agent | **Reject** (Claude/Codex subscription paths) | `agent/anthropic_credentials.py` reads `~/.claude/.credentials.json` with Claude Code's OAuth client ID. `agent/anthropic_adapter.py` sends "You are Claude Code…", `user-agent: claude-code/…`, `x-app: cli` and renames tools to avoid Anthropic's third-party check. This directly conflicts with Anthropic's "may not … intermediate Claude.ai credentials". Its Codex path calls `chatgpt.com/backend-api/codex` with Codex's client ID. Usable only through its official-CLI modes or API keys, which defeats its purpose here. It is also a standalone agent, not an orchestrator. |
| clayrune-io/clayrune | **Reject** | `mc/claude_usage_source.py` reads the Claude OAuth token and calls undocumented `api.anthropic.com/api/oauth/usage` with a faked `claude-code` User-Agent. Its own audit says interactive sessions always use `--dangerously-skip-permissions` and `--dangerously-bypass-approvals-and-sandbox`. Listens on all interfaces (`0.0.0.0`/`::`) by default. Daily phone-home on by default. Unsigned `iwr \| iex` installer. Proprietary folders. No Grok. |
| SanHsien/agentdeck | **Reject** | `providers/agy_quota_probe.py` refreshes Antigravity's OAuth token with Antigravity's embedded client ID and secret, then calls Google's internal `v1internal:retrieveUserQuotaSummary`. 1 star; unsigned exe; quota viewer, not an orchestrator. |
| ryderderder/orchestrator | **Reject** (maturity) | Compliant: reads credential files only to check a login exists. But dormant since 2026-08-09, 13 stars, no releases, tmux and Unix locks so WSL only (untested by the author), no MCP or scheduler. |
| crAK1644/orchestrator-mcp | Not shortlisted; **keep as reference design** | Best billing hygiene found: it strips `*_API_KEY` from child processes and refuses bypass flags. No Grok, no scheduler, Windows untested. |
| open-mercato/cezar | Not shortlisted | No Grok; open Windows bugs; Codex `danger-full-access` default; no shared memory; built for code. |
| BeehiveInnovations/pal-mcp-server | Not shortlisted | `server.py` won't start without an API configuration; its consensus and chat tools are API-billed; permissive bypass presets; WSL guide. |
| Enderfga/claw-orchestrator | Not shortlisted | Account-rotation feature (several Claude accounts on limit hit) conflicts with individual-use and anti-circumvention terms. Windows unstated. Never enable rotation. |
| happier-dev/happier, slopus/happy-agent (native mode) | Reject | Account pools; native mode re-implements clients and sends Grok's native identity headers. |
| router-for-me/CLIProxyAPI, lidge-jun/opencodex, grok2api-type projects | Reject | OAuth proxying, credential extraction or multi-account pooling. |
| musistudio/claude-code-router; anomalyco/opencode | Reject for this goal | API-key routing; OpenCode removed Claude subscription login. |
| BloopAI/vibe-kanban; steipete/claude-code-mcp; coder/agentapi | Reject | Sunsetting (company shut down 2026-04-10) or archived. |
| Conductor; imbue-ai/sculptor; golutra | Reject | macOS-only with no public source found; no Windows build; BSL-1.1, not open source. |
| claude-squad, agent-deck, agent-of-empires, uzi | Reject | tmux-bound (WSL only); mostly Claude- or coding-centric session managers. |
| ruvnet/ruflo, SuperClaude, stellarlinkco/myclaude | Reject | Heavy and Claude-centric; myclaude is AGPL and stale since May 2026. |
| nimbalyst/nimbalyst | Not shortlisted | No Grok; Claude via Agent SDK on plan login is the gray zone in 4a; telemetry on by default. Good Markdown UX, though. |

---

## 8. Proposed controlled evaluation criteria

Run this only after you approve installs. This is a plan, not something performed.

**Phase 0: isolation and billing guardrails (before any test)**

- Use a separate Windows user profile or Windows Sandbox / Hyper-V VM for third-party tools. Run CAO or Consilium only inside a dedicated WSL distro.
- Confirm `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `XAI_API_KEY` are **unset** in the test environment.
- Record each vendor's usage meter before and after every run: Claude `/usage`, Codex usage page, Grok `/usage`.
- Record API console balances (Anthropic Console, OpenAI platform) before and after. **Pass condition: zero API spend.**
- Block network listeners except loopback. Verify with `Get-NetTCPConnection -State Listen` in PowerShell, which needs no admin rights.

**Phase 1: fixed task suite (same inputs for every candidate)**

1. **Pre-market brief** for a fixed past date (frozen inputs: economic calendar, overnight futures and news saved as files). Claude drafts, Codex fact-checks, Grok gives an independent take, Claude synthesizes.
2. **Live explainer:** "Why did QQQ drop 1.2% between 10:00 and 10:30 on <fixed date>?" using saved bars and news only.
3. **Education lesson:** a 600-word lesson on gamma exposure with three quiz questions.
4. **Quant research:** a written methodology plus a small backtest spec for ORB on a saved CSV. Read-only; no live data.

**Scoring per run (0–5 each unless stated)**

- Completed without manual intervention (yes/no).
- Factual accuracy against a pre-written answer key.
- Citations traceable to the input files.
- Cross-model disagreement surfaced rather than averaged away.
- Wall-clock time, and plan usage consumed per vendor.
- API spend: must be **$0**.

**Operational criteria**

- Windows-native operation (yes/no), install steps count, and files touched outside the repo.
- Behaviour when one vendor hits a limit: fails cleanly, or retries or rotates (rotating is disqualifying).
- Permission posture: any bypass flag required = fail for unattended use.
- Repeatability: run each task 3 times and report the variance.
- Maintenance: does a minor CLI update break it? Re-run after the next Claude, Codex and Grok release.

**Decision rule (proposed):** adopt #1 unless it scores below 3/5 average on tasks 1–3, or fails Windows operation for Grok. Only then trial #2, then #3.

---

## 9. Remaining uncertainties

1. **xAI terms for scripted subscription use** (largest). The AUP bans "unauthorized automated … means", and nothing defines authorized. xAI's own headless mode and Claude Code plugin suggest it is intended; no statement confirms it. UNKNOWN.
2. **Grok Build on Windows.** The installer and `grok.exe` exist, but docs disagree on official support, and the sandbox is Linux/macOS only. UNKNOWN.
3. **Your xAI tier.** "SuperGrok $30" now maps to X Subscription "Premium" (VERIFIED rename). Whether your account includes Build with an adequate weekly pool is UNKNOWN until you check your account.
4. **Claude `--bare` default flip.** It will become the default for `-p` "in a future release", and bare mode ignores subscription login. Scripts must pin behaviour. Timing UNKNOWN.
5. **Anthropic Agent SDK on plan login.** The support article and the legal page conflict; Anthropic has not reconciled them. UNKNOWN.
6. **Codex app server.** Experimental; the plugin depends on it; the `mcp-server` removal version is unconfirmed.
7. **Plugin fitness for non-code research.** `/codex:rescue` and `/grok-build:delegate` accept free-form prompts, but both are designed around repos and code. UNTESTED.
8. **Duet $500/week promo credits.** Not found on first-party pages; how they interact with plan limits is UNKNOWN. Duet itself shares plan limits (VERIFIED).
9. **"$200/month Claude API credits."** Very likely the Ultra plan's included credits, not an extra allowance (INFERENCE).
10. **Repo statistics** are point-in-time GitHub search values. Hermes' counts look anomalous; some page-cached star counts differed (cezar 748 and CAO 1.2k on cached pages versus 1,183 and 1,744 from the API).
11. **Research environment limits.** `gh api repos/...` endpoints were refused in this session, and some docs.x.ai pages were unreachable from my own fetches, so some details rest on a single worker read. Nothing was executed, so all runtime behaviour is UNTESTED.

---

## 10. Direct source URLs

### Vendor terms, policy and pricing

- Anthropic: https://code.claude.com/docs/en/legal-and-compliance
- Anthropic: https://code.claude.com/docs/en/authentication
- Anthropic: https://code.claude.com/docs/en/headless
- Anthropic: https://code.claude.com/docs/en/agent-sdk/overview
- Anthropic: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
- Anthropic: https://www.anthropic.com/legal/consumer-terms
- Anthropic: https://claude.com/pricing
- Anthropic: https://claude.com/blog/claude-duet
- OpenAI: https://learn.chatgpt.com/docs/auth.md
- OpenAI: https://learn.chatgpt.com/docs/auth/ci-cd-auth.md
- OpenAI: https://learn.chatgpt.com/docs/non-interactive-mode.md
- OpenAI: https://learn.chatgpt.com/docs/github-action.md
- OpenAI: https://learn.chatgpt.com/docs/pricing.md
- OpenAI: https://learn.chatgpt.com/docs/app-server.md
- OpenAI: https://learn.chatgpt.com/docs/mcp-server.md
- OpenAI: https://learn.chatgpt.com/docs/codex-sdk.md
- OpenAI: https://learn.chatgpt.com/docs/windows/windows-sandbox.md
- OpenAI: https://learn.chatgpt.com/docs/automations.md
- OpenAI: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- OpenAI: https://openai.com/policies/sign-in-with-chatgpt-terms/
- OpenAI: https://openai.com/policies/terms-of-use/
- OpenAI: https://openai.com/index/chatgpt-for-your-most-ambitious-work
- xAI: https://x.ai/news/grok-build-cli
- xAI: https://x.ai/cli
- xAI: https://x.ai/pricing
- xAI: https://x.ai/news/x-subscription
- xAI: https://docs.x.ai/x-subscription/pricing
- xAI: https://docs.x.ai/build/overview
- xAI: https://docs.x.ai/build/enterprise
- xAI: https://docs.x.ai/build/cli/headless-scripting
- xAI: https://docs.x.ai/build/features/sandbox
- xAI: https://docs.x.ai/build/features/skills-plugins-marketplaces
- xAI: https://docs.x.ai/grok-bot/faq
- xAI: https://x.ai/legal/acceptable-use-policy
- xAI: https://x.ai/changelog/build

### Native features

- Claude Code: https://code.claude.com/docs/en/agents
- Claude Code: https://code.claude.com/docs/en/sub-agents
- Claude Code: https://code.claude.com/docs/en/agent-teams
- Claude Code: https://code.claude.com/docs/en/workflows
- Claude Code: https://code.claude.com/docs/en/skills
- Claude Code: https://code.claude.com/docs/en/hooks
- Claude Code: https://code.claude.com/docs/en/mcp
- Claude Code: https://code.claude.com/docs/en/routines
- Claude Code: https://code.claude.com/docs/en/desktop-scheduled-tasks
- Claude Code: https://code.claude.com/docs/en/costs
- Claude Code: https://code.claude.com/docs/en/sandboxing
- Claude Code: https://code.claude.com/docs/en/memory
- Claude Code: https://code.claude.com/docs/en/github-actions
- Standards: https://agents.md
- Standards: https://agentskills.io

### Repositories

- Listed candidates:
  - https://github.com/open-mercato/cezar
  - https://github.com/ryderderder/orchestrator
  - https://github.com/awslabs/cli-agent-orchestrator
  - https://github.com/crAK1644/orchestrator-mcp
  - https://github.com/NousResearch/hermes-agent
  - https://github.com/SanHsien/agentdeck
  - https://github.com/clayrune-io/clayrune
  - https://github.com/TemurTurayev/consilium
- Discovered and evaluated:
  - https://github.com/openai/codex-plugin-cc
  - https://github.com/xai-org/grok-build-plugin-cc
  - https://github.com/xai-org/grok-build
  - https://github.com/BeehiveInnovations/pal-mcp-server
  - https://github.com/olsenbrands/fable-foreman
  - https://github.com/nimbalyst/nimbalyst
  - https://github.com/Enderfga/claw-orchestrator
  - https://github.com/hristo2612/jinn
  - https://github.com/kbwo/ccmanager
  - https://github.com/sendbird/cc-plugin-codex
- Rejected (screened):
  - https://github.com/router-for-me/CLIProxyAPI
  - https://github.com/lidge-jun/opencodex
  - https://github.com/slopus/happy-agent
  - https://github.com/happier-dev/happier
  - https://github.com/musistudio/claude-code-router
  - https://github.com/anomalyco/opencode
  - https://github.com/BloopAI/vibe-kanban
  - https://github.com/steipete/claude-code-mcp
  - https://github.com/coder/agentapi
  - https://github.com/imbue-ai/sculptor
  - https://github.com/golutra/golutra
  - https://github.com/smtg-ai/claude-squad
  - https://github.com/asheshgoplani/agent-deck
  - https://github.com/agent-of-empires/agent-of-empires
  - https://github.com/devflowinc/uzi
  - https://github.com/ruvnet/ruflo
  - https://github.com/SuperClaude-Org/SuperClaude_Framework
  - https://github.com/stellarlinkco/myclaude

### News (third-party, not vendor-confirmed)

- https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access
- https://venturebeat.com/technology/anthropic-cuts-off-the-ability-to-use-claude-subscriptions-with-openclaw-and
- https://thenewstack.io/sign-in-with-chatgpt/
- https://techcrunch.com/2026/09/29/openai-launches-dots-its-bubbly-agentic-avatar/
- https://www.vibekanban.com/blog/shutdown
- https://codex.danielvaughan.com/2026/08/25/codex-mcp-server-deprecated-app-server-migration-claude-code-plugin-v0149/

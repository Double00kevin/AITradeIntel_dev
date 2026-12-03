# AITradeIntel — operating guide

This is the I-004 workflow entry point. Kevin asks a normal question; Claude selects the relevant procedure and delivers the answer. No automatic multi-assistant orchestration is implied.

**Active assistants since 2026-12-03 (DEC-013 as amended):** Claude Code works locally; Claude Duet uses the published Drive references; Grok Build and Grok Bot remain active. ChatGPT, Codex and Alfred are retired (2026-12-03), and so is the scheduled Alfred briefing. Mentions of them below are marked as retired or historical.

## Access and routing

- **Local assistants:** read AGENTS.md, README.md, tasks/STATUS.md and skills/README.md. Canonical procedures remain in skills/. Project discovery adapters named `ait-<canonical-name>` under .agents/skills and .claude/skills point to those files. They add no permissions or tools. An assistant must actually retrieve the canonical procedure, not stop at the adapter.
- **Cloud assistants:** read the existing published project README.md and STATUS.md through the already-authorized Drive connection. The README's Cloud workflow entry point routes to D-003-09 F1–F10 and carries the operational safeguards. Use corrected knowledge versions; the current publication receipt is described in the shared status. Local file paths in a Drive copy do not establish local filesystem access.
- **Context:** the local repository is authoritative. A familiar answer or prior conversation is not evidence of fresh retrieval. Record whether a procedure was read, only listed, unavailable or supplied as text. Never claim future-session/scheduled access from a successful current read.
- **Required-reading checkpoint:** before analysis, open the chosen canonical procedure's required knowledge sections as well as the shared conventions. Reading its wrapper or citing an unopened reference is insufficient. A curriculum lesson's Read line is required; Stretch is optional. If a required section is inaccessible, say which one and keep source compliance partial while returning the useful supported answer. For the I-004 examples, F3 needs D-003-09 §0/F3 and relevant D-003-04 mechanisms; F4 needs §0/F4 and mechanisms actually used; L0.2 requires D-003-01 A1.1 and D-003-09 §0.3 rule2. Start with D-003-00 and check relevant D-003-11 §3/5 gaps. Do not load all twelve knowledge files for every question.
- **Normal requests:** "Give me the market context" → briefing/F3; "Why did NQ just move?" → F4; "What does this release mean?" → F1; "Explain this company news" → F2; "Is this headline true?" → F9; "Teach me today's lesson" → education below. Other questions use the skills index. Within one request, reuse relevant steps without spawning another assistant unless that request calls for delegation.

## Independent review for ranked movers and forecasts (DEC-012)

When Kevin asks which movers deserve attention, asks for a ranked shortlist, or requests a market forecast, use one independent second model by default. A plain quote or factual lookup stays with one assistant. This is standing owner approval for those two request types, including plain-language requests like “which are most interesting?”

1. Fix the question, criteria, horizon and CT cutoff. For movers, check each issuer's fresh announcement and timing, comparable peer or sector returns over the same window, price, spread, float, the specified relative-volume calculation and the actual breakout condition. Distinguish chart interest from a verified catalyst and screen eligibility. Identify where a broad ETF is a weak peer comparison. Report fewer names when warranted. For forecasts, define the starting observation, horizon, scoring criterion, assumptions and invalidation.
2. Give a fresh second model the same instruments, cutoff, horizon, neutral evidence and primary-source links, in neutral order, without either analyst's conclusions or chat history. Share only permitted market inputs. Let the reviewer check public evidence available by cutoff, challenge the shortlist or forecast and identify omissions. Complete the first assessment separately.
3. Use a fresh Claude session or subagent as the reviewer, preferably a different Claude model, through the existing Claude subscription. Give it only the neutral packet from step 2. Both reviewers come from one provider, so state that this is same-provider review, not cross-provider corroboration. Never use an API-key or billed fallback. A readiness check, historical test or failed launch is not a completed review. *(Retired 2026-12-03: the ChatGPT in-conversation reviewer and local Codex CLI routes.)*
4. Read the actual reviewer response. Identify both participants, the cutoff, the material disagreement or omission, and what changed or why the first conclusion stands. Check any new source before adopting it. Reviewers using the same feed or filing do not independently corroborate that input. If a reviewer cannot finish through an authorized route, lead with **single-model review**, name the blocker, and deliver the supported analysis.

## Briefing workflow

**Owner-facing use:** ask Claude for a briefing for a named date/session. There is no scheduled briefing: the Alfred weekday 07:00 CT task was retired on 2026-12-03 (DEC-013), and a new schedule needs its own owner approval. The former T-001 run was one-time.

1. Establish requested date/session, actual cutoff, current time and delivery destination. If the pre-market window has passed, label an on-demand update with its real cutoff; never backdate it to 7 a.m.
2. Retrieve the primary event calendar and meaningful overnight/company developments. Use F3 for backdrop, F1/F2 for substantive catalysts and F9 for uncertain headlines. Use F6 for a relevant cross-asset claim and F7 only for levels with verified contract/session/time provenance. Inverse products require F8 and current issuer verification.
3. Cover market narrative, today's sourced CT catalysts, up to five substantiated stock investigations (no quota), bearish context/products if verifiable, futures context, one educational takeaway and data availability. The short main briefing should be readable in under five minutes. Material claims carry links and source/as-of times; delayed/stale information is labelled.
4. Missing prices, breadth, consensus or private apps means a useful verified partial briefing. Do not sign in, add a connector, buy data, use paid APIs, invent a price/level or wait for missing access. Do not include account information or trading instructions.
5. Deliver once to the requested destination. Scheduling changes, sending to third parties or a new delivery channel need their own explicit scope. A draft/interactive test is not evidence of scheduled execution.

## On-demand explanation workflow

Identify instrument/event and the relevant interval/cutoff. Ask one concise clarification only when ambiguity changes the answer; otherwise proceed with stated scope. For a move with unknown cause, build the timeline (F4) before choosing a headline. For an identified release, read its original primary source (F1); for a company, the relevant filing/IR document (F2). Test a narrative (F9/F6) only to the extent relevant.

Return: what was observed; what changed versus sourced expectations; a plain causal mechanism labelled as theory/interpretation; contrary evidence and plausible alternatives; what would invalidate the reading; missing/stale inputs and qualitative confidence. Primary confirmation of an announcement is not proof that it caused a price move. "Cause unknown" is useful. Do not pad missing observations with invented participants, positioning or probabilities.

## Education workflow

Use D-003-10's curriculum and its knowledge cross-references. With no preserved progress, start at the first lesson or the topic Kevin requests; do not invent completed lessons or mastery. A real event may select a relevant lesson through the curriculum's calendar overlay, without claiming every earlier lesson completed.

Deliver a short plain-English concept, causal chain, clearly hypothetical example when real data is unavailable, one practical observation in the owner's existing platform, and one knowledge-check question. Wait for the owner's actual answer before assessing it. Teach in a 10–20 minute session when requested; do not silently create a daily task. Use F10 for a session debrief, preserve the original plan and separate outcome from reasoning quality. Lesson/progress logging needs explicit storage scope; never include brokerage/account data in repository records.

## Validation and operating boundaries

**Offline/currentness boundary:** the curriculum's calendar overlay and historical examples are teaching material, not primary verification of today's schedule or market facts. With external retrieval disabled, leave all current calendar/quote claims unverified, omit their numeric values, and use explicitly hypothetical educational numbers. Do not label a current date, event time, forecast or historical example figure VERIFIED FACT merely because it appears in a knowledge file. Read the shared conventions before applying a canonical procedure; a citation to an unopened reference does not establish compliance.

Deployment and validation are separate: adapter presence, live catalog discovery, content retrieval, behavioral output and scheduled execution are different evidence. I-004's deployment/result record must distinguish them per assistant. Do not rerun every AI for routine market questions.

Use a focused read-only test per available assistant, with synthetic inputs where no licensed data is needed. Cover one useful briefing fallback, one explanation with a known missing/late input, and one education response that does not invent the owner's answer. Actual current facts need primary verification. Keep raw private conversations and market datasets out of result records; preserve only task-specific evidence and qualitative findings.

No charges, trade execution, new credentials/connections, broad account access, new schedules or market-data archives are authorized by this guide. Existing API-key environment variables must not become a billing fallback for desktop checks; verify subscription authentication using status commands only. Do not read credentials or authentication files.

## Closeout and recovery

Continue an already authorized assignment from STATUS and its assignment/result records. Read only relevant settled decisions; do not repeatedly ask the owner to restate the plan, choose a source already selected, or approve ordinary in-scope steps. A new-chat restart is source retrieval, not permission to reopen settled decisions. A real access, safety or scope problem must name the actual failing route and evidence.

Update the result/status records, finalize the published references, commit the source and refresh the existing Drive README/STATUS under DEC-008. Verify raw byte equality, SHA-256, IDs, names, format, parent and permissions; record receipts outside the references. Run scripts/Test-ReferencePublication.ps1 and back up the committed closeout to origin. An unresolved access/discovery/run failure remains explicit; do not claim all assistants deployed or workflows passed if only files were installed.

Rollback is removal of only this assignment's generated project adapters and restoration of the recorded prior reference versions/source commits. No user authentication, global settings, original knowledge or prior results need alteration.

DEC-009 separately records Kevin's approved Grok trust for this project and one read-only check (Grok kept active under DEC-013 as amended). That native vendor trust persists outside Git; restoring repository files does not revoke it. If Kevin requests revocation, use the vendor's supported trust controls for this folder, without disabling trust globally or editing its private store directly.

## Quantitative research: existing data route

Use `C:\Users\doubl\Projects\SchwabGateway\src\mcp.mjs` in its default market-only profile for authorized local market reads. I-005 directly demonstrated `/NQZ26` minute history; do not repeat D-002's untested no-futures-history claim as a current limit. Moomoo US futures access must not be assumed from a reported cloud-MCP measurement. Check this study's recorded actual coverage before promising a long sample. Account profiles, credentials files and account tools are outside analytical-study scope.

The supported gateway health tool distinguishes authentication from safety/ownership and freshness. In I-005 (historical, before DEC-013), inline Codex JavaScript workers caused ownership-conflict; resetting this chat's own JavaScript session restored access without weakening the guard. Use named calculation scripts, not persistent inline Node workers, during gateway reads. After browser-based publication, reset this chat's JavaScript session and confirm gateway health; do not kill other applications or change the guard. If that does not restore access, name the actual blocker and stop dependent reads.

Record the hypothesis, fixed dates/contract, calendar, bar convention, exclusions, model, holdout and limits before a study. Preserve failed attempts and method amendments. Keep raw bars in memory unless retention is specifically permitted and assigned; save only approved aggregate results and provenance. Missing coverage or an unsupported hypothesis is an acceptable result, not a reason to change the test after seeing outcomes. Use the I-005 specification and results as the concrete example; it does not authorize a second experiment.

## I-006 daily operation and data readiness

The owner approved activation on 2026-12-01. **Retired (2026-12-03, DEC-013):** the recurring 07:00 CT weekday brief in Alfred's ChatGPT conversation. It was a ChatGPT-side task, not a Windows task; no replacement schedule exists. I-006's on-demand, learning and data-client parts continue.

For normal questions, use the Claude project conversation; choose and apply one relevant procedure. Briefings are on request. The original prohibition on a custom orchestration engine remains. *(Retired 2026-12-03: Alfred's briefing role, ChatGPT's planning/coordination role and the other non-Claude assistants.)*

For a local live-market request:

1. Identify actual cutoff/session and exact symbols. Before local gateway work, reset this chat's JavaScript session using the supported tool if it is active; this releases this chat's inline workers. Do not stop another application's process or modify any guard.
2. Use the named `scripts/Read-MarketGateway.ps1` client: `-Action Health`, then the required `-Action Quotes -Symbols ...`, `History` or `Hours` read. It invokes only the existing default market adapter, never an account profile. Quotes/history/hours perform their own health check and refuse blocked or unauthenticated reads. A historical candle time is not a current quote time.
3. On ownership-conflict, reset only this chat's JavaScript session, retry health once and proceed only if recovered. Authentication failures require the existing owner-operated login flow; never extract credentials or add a connection. Other conflicts stay explicit instead of disabling the guard. Closed-market staleness must be distinguished from transport failure; do not relabel yesterday's last trade as current.
4. Inspect per-symbol provider timestamps, freshness and real-time/delay flags. The provider's real-time flag is not independent exchange entitlement verification. Match contracts, sessions and reference types before comparing. Use primary calendars/releases and leave unavailable consensus or attribution unknown.
5. Finish data reads before browser work; release this chat's JavaScript workers and check health after browser activity. **This is verified sequential operation, not a change allowing simultaneous browser/gateway use.** New browser workers can reproduce the guard conflict. Do not promise uninterrupted streaming during browser maintenance or call the workaround a permanent guard repair.

`scripts/Test-MarketGatewayClient.ps1` runs nine isolated fake-adapter checks without network/credentials. The actual I-006 client check at 14:19:11Z confirmed streaming/auth OK, no stale/error and a successful NQ/ES quote read. The gateway's own files/configuration were not changed.

For education, read `tasks/LEARNING.md` and the curriculum's actual required sections before selecting the next lesson. Kevin passed I-006's adapted L0.1 attribution check; the actual answer and assessment are saved. Observation/source-tier exercises remain open, and L0.2 is next. Do not repeat a passed check, infer broader mastery or invent an answer. Save actual answers and concise assessments under this owner-approved scope. Carry the learning checkpoint into published STATUS so Drive-only assistants can see it; do not imply they can edit the local file. One concept and one question are enough; teaching does not block assignment closeout.

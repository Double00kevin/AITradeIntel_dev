# Assignment status

Last updated: 2026-11-30 (I-005 bounded NQ study complete through the existing SchwabGateway; original scope and evidence limits retained).

| ID | Assignment | Status | Record in this repository |
|---|---|---|---|
| D-001 | Multi-AI orchestration research | **Complete** | `research/D-001-multi-ai-orchestration.md` |
| D-002 | Market data discovery | **Complete** (the document labels itself PARTIAL; see its "Why PARTIAL" note) | `research/D-002-market-data-discovery.md` |
| D-003 | Financial market knowledge base, 12 documents (00–11) | **Complete** | `knowledge/` (current); `research/archive/D-003-superseded-originals/` (superseded six) |
| V-001 | Validation of D-003 | **Complete**; four material findings (F01–F04) | No V-001 report on file. Findings are described in `research/D-004-changelog.md` |
| D-004 | Corrections to six D-003 documents | **Complete**; corrections applied (32 edits) | `research/D-004-changelog.md`; corrected files in `knowledge/` |
| T-001 | Alfred pre-market pilot | **Delivered once (owner-confirmed); review complete, PARTIAL**. Exact delivery time and full quote accuracy unverified; calendar-estimate discrepancy unresolved | `tasks/T-001.md`; `tasks/results/T-001-review.md` |
| T-002 | Cross-AI delegation test | **Passed**; native Codex and Grok Build delegation demonstrated | `tasks/results/T-002 Cross-AI Delegation Report.md` |
| P-001 | Initial architecture | **Approved; original text recovered**. I-004 adds operating procedures and partial deployment; unified automatic coordination is not implemented | `tasks/P-001.md`; rendered source text in `tasks/P-001-source.txt` |
| I-001 | Establish the authoritative project repository | **PASS** | `tasks/I-001.md`; baseline commit `481d7e7` |
| I-002 | Cross-agent knowledge access | **Complete for the recorded access/publication scope**. Alfred interactive retrieval PASS; Publication 2 complete. Existing evidence limitations retained | See breakdown below; `tasks/results/I-002-Alfred-knowledge-access.md`; `tasks/PUBLICATION.md` |
| I-003 | Analytical skills | **Complete for repository conversion — PASS**. Ten F1–F10 skills, shared conventions, structural validation and twelve offline same-agent exercises. Live/independent-agent performance and cloud deployment are not established | `tasks/I-003.md`; `skills/README.md`; `tasks/results/I-003-economic-release-validation.md`; `tasks/results/I-003-suite-validation.md` |
| I-004 | Operational workflows | **PASS / COMPLETE for approved deployment and bounded offline validation**. Genuine Duet confirmation closes the last required-read gap; seven assistant outcomes recorded with their evidence limits | `tasks/I-004.md`; `workflows/OPERATIONS.md`; `tasks/results/I-004-workflow-validation.md` |
| I-005 | Initial quantitative research | **Complete for one bounded historical pilot**. H6-11 NQ adaptation; 26 usable dates, negative slope; no established trading edge or full multi-year replication | `tasks/I-005.md`; `tasks/results/I-005-study.md`; `tasks/results/I-005-metrics.json`; `scripts/Run-I005.py` |

## Current checkpoint and next action

- **Authoritative continuation:** I-005 was owner-authorized and its real-data pilot is now complete. Do not restart I-004, ask the owner to restate the architecture or treat all data access as unconfigured. The exact study and route are below and in `tasks/I-005.md`. Finish/verify the two-reference publication closeout using the ledger/manifest; the publication gate, not a planning message, establishes local reference equality with recorded readback. No second study or next assignment is authorized by this closeout.
- **Actual first study:** existing market-only SchwabGateway, dated `/NQZ26`, one-minute bars in memory, fixed targets October 19–November 27. Returned coverage begins October 20 at 08:35 CT; missing October 19/20, closed November 26 and early-close November 27 are explicitly excluded. Twenty-six complete cash-aligned sessions remain, October 21–November 25. Predictor is log(previous cash close → 09:00 CT); target is log(14:30 → 15:00 CT), retaining overnight in the predictor. Cash-calendar/DST and exact contract checks passed. The primary NYSE calendar replaced a failed historical Schwab-hours request without changing dates/model; that amendment is recorded before the successful computation.
- **Bounded empirical result:** beta -0.0601466; approximate HAC-five-lag normal 95% interval [-0.0997049, -0.0205882]; R-squared 0.157932; fixed training/holdout 18/8 dates, holdout MSE 0.0000109363 versus training-mean baseline 0.0000135043 (19.0% reduction). The negative slope does not support positive momentum in this sample. Twenty-six dates and an eight-date holdout do not establish a durable reversal effect, profitability or 2019+ replication. Twelve synthetic calculation/input checks passed; source prices and bar conventions were not independently tick/exchange-verified. Only aggregate metrics, dates, exclusions and response checksums were retained.
- **Working data access and conflict fix:** gateway `C:\Users\doubl\Projects\SchwabGateway`, market-only adapter `src\mcp.mjs`, existing localhost service 18740. Use supported health/history/hours tools without an account profile or credential-file access. In I-005, ownership-conflict coincided with two inline Codex JavaScript workers and cleared on resetting this chat's JavaScript session; streaming/auth returned OK without a restart or guard/configuration change. Browser publication requires a session reset and final gateway-health check so that conflict is not left behind. Do not disable the guard or stop other applications.
- **Data-source correction:** the owner corrected moomoo's futures premise and its current regional authority table lists futures unavailable for Moomoo US. D-002's reported cloud-MCP measurement does not establish US account entitlement. Conversely its third-party/unverified claim that Schwab has no futures history is superseded operationally by the directly observed `/NQZ26` response and successful bounded study. Do not rewrite original research to hide this; use I-005's current evidence. No licensed raw-bar archive, new source, paid API, connection, account read or trade was added.

- The project purpose and boundaries remain in AGENTS.md §1; this is a research, explanation and education operation, with no trade execution or untested claims of an edge.
- Publication 2 is the historical baseline. Subsequent README/STATUS publication evidence is recorded in `tasks/PUBLICATION.md` and `tasks/reference-publication.json`; do not infer the latest reference version from the old Publication 2 commit.
- T-001's briefing and source links were supplied by the owner, who confirmed one delivery. The focused review is recorded in `tasks/results/T-001-review.md` with a PARTIAL result. Timing, exact price/session verification and a calendar-estimate discrepancy remain unresolved. The saved instructions and historical reported schedule remain in `tasks/T-001.md`.
- P-001's original text has been recovered. ChatGPT handles planning and coordination in the approved plan; Claude Code handles native desktop delegation. No permanent lead AI was selected, and a unified automatic workflow across all assistants is not implemented. See `tasks/P-001.md`.
- I-003 conversion is complete: all ten D-003-09 frameworks now have repository skill files with common source/evidence conventions. They cover economic releases, company catalysts, session direction, sudden moves, sector rotation, cross-asset confirmation, futures levels, inverse products, narratives and session education. Structural checks passed for all ten; twelve same-agent synthetic exercises are recorded. This is not live-data, independent-agent or trading-edge validation.
- Alfred passed the separate read-only retrieval check: three section-specific answers and the AGENTS.md rules matched the authoritative local files, with the expected Drive IDs. See `tasks/results/I-002-Alfred-knowledge-access.md`. I-002 is complete for its recorded scope; this does not verify future scheduled-run access or full automatic coordination.
- For a normal analytical question, a repository-capable assistant reads `skills/README.md` and `workflows/OPERATIONS.md`, chooses the matching procedure and applies it within the approved request. Ten project discovery adapters per .agents/skills and .claude/skills directory reference the canonical bodies. The generator's read-only check passed for all twenty. No global installation was made. The owner need not memorize skill names.
- Drive-only assistants use the **Cloud workflow entry point — I-004 adapter v1** in the existing README, routing to D-003-09 F1–F10 and corrected knowledge. No new Drive skills folder or individual skill-file copies were created. Relative links to local result records do not establish cloud access to them.
- **Alfred and ChatGPT:** their existing project conversations completed three bounded offline cases: useful missing-data briefing, a synthetic move preceding a later article with cause unresolved, and hypothetical expectations-versus-prior education with one unanswered knowledge check. Observed answers passed those behavioral checks. Both reported retrieving the current adapter and relevant knowledge sections; full provider retrieval traces were not exposed. They accepted the route for subsequent authorized questions in those conversations only. This does not establish cross-chat persistence, live-market accuracy or scheduled execution.
- **Claude Code:** the initial currentness/source failures remain in history. Corrective read-only runs passed the core cases and opened missing knowledge. After the explicit entry-file fix, actual Read events also cover AGENTS/README/STATUS/skills index, guide/conventions, canonical F3, D-003-00/11, D-003-09 §0/F3 and relevant D-003-04 mechanisms. PASS for the demonstrated source-reading correction and bounded prior behavior; no universal compliance, live scenario accuracy or all-ten-procedure performance claim.
- **Codex:** a fresh ChatGPT-authenticated read-only native session reported all ten adapters in its loaded catalog and read the relevant canonical/knowledge sections. The three offline cases passed the observed behavioral checks. No live-market, future-session persistence or scheduled-run claim follows from this result.
- **Grok Build:** discovery blocker identified directly: projectTrusted false. Kevin explicitly approved trust for this project folder and one read-only validation (DEC-009), including the effect on existing bridge hooks. The vendor diagnostic now lists all ten project skills and projectTrusted true. The approved native run reported the same injected catalog before directory listing, read relevant procedures/knowledge and passed all three offline cases with correct arithmetic and causation limits. PASS within that scope. Earlier authentication/discovery/arithmetic failures are historical. No additional trust entries, global trust disabling, authentication or server configuration changes were made.
- **Duet:** PASS for the owner-relayed bounded check and reported required reading. The genuine replacement follow-up explicitly confirms 01 A1.1 and 09 §0.3 rule2; five categories, quotation wording and interpretation match local sources and L0.2's required Read list. Earlier core cases passed, including missing-data/attribution limits, separate +10/-15 arithmetic and one unanswered question. Revisions' practical influence remains untested. The earlier wrong-thread reply remains excluded; premature local completion was corrected before any publication. Retrieval/routing remain owner-relayed without provider traces; live accuracy and persistence are not verified.
- **Grok Bot:** Kevin similarly supplied the reply on 2026-11-30. PASS for the owner-relayed offline behavioral check and reported required reading, including D-003-01 A1.1. Its README quotation matches the adapter. It preserved missing-data/causation limits, calculated the two differences separately and did not invent an answer. Reported truncation recovery was not independently observed. The optional D-002 stretch reference was not required. Current-conversation routing only; no native installation, live accuracy or scheduled/persistent access claim.
- **Revisions clarification:** D-003-09 F1 step2's revisions wording concerns the broader information surprise of a release. Headline first print minus matching consensus remains separate arithmetic; prior-period revisions are reported separately. A named revision-adjusted metric needs its own definition/benchmark. The README/shared conventions clarify this without changing original knowledge documents.
- **Required-reading guard:** project adapters explicitly name the four entry files, require the selected canonical procedure's knowledge sections, and distinguish required curriculum Read from optional Stretch. README carries the same cloud safeguard and a direct link to L0.2's required macro section. Missing retrieval stays PARTIAL; listing/citing is insufficient.
- **I-004 closeout:** the genuine Duet confirmation has been checked against 01 A1.1, 09 §0.3 rule2 and L0.2. No further reply or conversation link is needed. The conditional publication hold is satisfied; final README/STATUS receipts belong in PUBLICATION.md and reference-publication.json with the local gate passing against verified readback.
- **Current handoff:** I-004 is complete within its approved deployment/offline-check scope; I-005's first real-data pilot is also complete within the bounded scope above. A longer study would need a separately approved sample with verified coverage; it has not been started. Live analytical performance, future scheduled retrieval, persistent cross-chat state and independent behavior of all ten procedures remain unverified broader limits. No new schedule, connection, account, paid API use or automatic orchestration was introduced; approved project trust is recorded in DEC-009. Publication receipts stay outside README/STATUS so recording them does not make references stale again.

For a new chat, use the restart checklist in README.md. No earlier chat should be treated as complete project memory.

**Required publication closeout (DEC-008):** when an approved assignment changes README.md or this file, refresh the same existing Drive files and verify raw readback before reporting all references current. The owner authorized this narrow closeout step on 2026-11-30. Preserve IDs, names, Markdown MIME, parents and sharing; other Drive changes require approved scope. Run `& .\scripts\Test-ReferencePublication.ps1` locally before closeout. A failure means **Drive publication pending** and must be surfaced. Record receipts in the publication ledger/manifest, not by repeatedly editing the published references. This is manual publication within the approved assignment; no background sync is authorized. Drive-only agents should read the current checkpoint above; linked local-only result records are not automatically published.

## I-002 breakdown: cross-agent knowledge access

| ID / check | Agent | Access path | Result |
|---|---|---|---|
| I-002A | Codex | Local repository | **PASS** |
| I-002B | Grok Build | Local repository | **PASS**. Fresh read-only thread via the official plugin; grok.com login; no API key; 32.1 s; job `run-mx2fuygx-l2ndc5` |
| I-002C | Duet | Google Drive | **PASS** |
| I-002D | Grok Bot | Google Drive | **PASS** |
| Check | ChatGPT | Google Drive | **Verified** |
| Check | Claude Code | Local repository | **Verified** |
| Check | Alfred | Existing read-only Google Drive access | **PASS (2026-11-30), interactive retrieval**. AGENTS.md plus D-003-00/07/11 section checks matched local sources; twelve listed, three knowledge files read. See `tasks/results/I-002-Alfred-knowledge-access.md` |
| I-002E | Claude Code | Private GitHub backup and documentation | **PASS**. Commit `159c792`; subsequent Drive republication and verification recorded as Publication 2 |

Remaining for I-002: none within the recorded access/publication scope. Scheduled-run persistence, the other nine knowledge files' content access and cloud byte integrity were not established by Alfred's bounded interactive check.

Publication 2 is complete: AGENTS.md, README.md and tasks/STATUS.md were republished from commit `159c792ffb6de50a6d05f00c00f19d399d633bbc`, preserving their IDs with matching raw readback and hashes. Later README/STATUS refreshes preserve the same IDs and are tracked separately in the publication ledger/manifest. AGENTS.md and the twelve knowledge files are outside the current two-file refresh.

The results for I-002A, C and D and the ChatGPT check are as confirmed by the owner. Their run reports are not in this repository.

## Unresolved limitations and research gaps

This section only records limitations already documented in the deliverables. No new research was done to produce it.

**Repository records**
- The V-001 report is not in the repository. P-001's architecture text has been recovered from the original project chat; approval was already recorded in DEC-003. T-001's review is now in the repository with a PARTIAL result: single delivery is owner-confirmed; exact timing, full price/session verification and a calendar-estimate discrepancy remain unresolved.
- The Google Drive reference copies are published manually and can lag behind the local repository. Publication 2 verified exact bytes and SHA-256 for the three reference files against commit `159c792`; the twelve knowledge copies' cloud-side byte integrity remains unverified. See `tasks/PUBLICATION.md` for publication versions and subsequent local tracking changes.

**D-001: multi-AI orchestration** (see D-001 §9, "Remaining uncertainties")
- xAI's terms for scripted use of a subscription are UNKNOWN.
- Grok Build support on Windows is UNKNOWN.
- Some Claude and Codex behaviours are experimental or about to change, such as the `--bare` default and the Codex app server.

**D-002: market data** (see D-002 "Why PARTIAL", §5 "Historical data gaps", §8 and §9 "Unresolved questions")
- moomoo's terms for storing API data were not found.
- TradingView and MenthorQ terms forbid building archives from their data.
- There is no licensed source of historical consensus.
- Nothing was tested on the owner's PC (SchwabGateway, OpenD, thinkorswim).

**I-005 operational update:** D-002's preceding limits describe its original research date, not current access. The existing SchwabGateway has now been tested locally and returned dated NQ minute history for the bounded study. OpenD/thinkorswim were not validated by this run. Moomoo US futures access is not assumed. The original data-use/archive unknowns do not authorize a stored dataset; I-005 kept bars in memory and retained aggregate results only.

**D-003: knowledge base** (see D-003-11 §3 "Open conflicts", U1–U14, and §5 "Research gaps")
- No historical reaction was checked against minute-level ES or NQ data, so intraday sequences are UNVERIFIED.
- No archived consensus or market-implied expectations were retrieved.
- Several primary documents remain unread: NYSE Rule 7.12, CME Rules 358/359, seven inverse ETF prospectuses.
- About 90 research hypotheses exist; none has been tested.

**I-005 research update:** the preceding statement describes D-003's original state. H6-11 now has one limited NQ pilot recorded separately; its negative recent-sample result is not a validated edge or a full replication. Other hypotheses remain untested.
- D-003-11 §5.4 lists a recommended verification pass. It has not been started.

**T-002: delegation** (see the report's "Limitations, failures and manual interventions")
- Codex needs an explicit `--model` override.
- The Grok plugin's readiness check can report ready when the CLI is not signed in.
- Relayed text from the subagents is not audit-grade.
- `OPENAI_API_KEY` is set at user level and should be watched under the no-API-billing rule.

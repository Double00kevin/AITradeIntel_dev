# AITradeIntel_dev

An AI-assisted trading intelligence project. It supports pre-market intelligence, on-demand market explanations, daily market education and independent quantitative research.

It is **not** a trading platform, an execution system or a signal generator. Nothing here places trades.

## Where the project lives

| Role | Location |
|---|---|
| **Authoritative repository** | This local folder, `C:\Users\doubl\Projects\AITradeIntel_dev`. All edits happen here. |
| **Private backup** | [github.com/Double00kevin/AITradeIntel_dev](https://github.com/Double00kevin/AITradeIntel_dev) (private; remote `origin`) |
| **Published reference copies** | Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev. Publication is an owner-approved manual action; README and STATUS refreshes are included in approved assignment closeouts under DEC-008. There is no automatic sync. See [tasks/PUBLICATION.md](tasks/PUBLICATION.md). |

## Directory structure

```
AITradeIntel_dev/
├── README.md            Project overview (this file)
├── AGENTS.md            Shared instructions for every AI agent (start here)
├── CLAUDE.md            Pointer to AGENTS.md for Claude Code
├── knowledge/           The 12 authoritative D-003 knowledge documents (active use)
├── research/            Research deliverables, correction history, file inventory
│   ├── D-001-multi-ai-orchestration.md
│   ├── D-002-market-data-discovery.md
│   ├── D-004-changelog.md
│   ├── INVENTORY.md     Source → destination mapping with SHA-256 hashes
│   └── archive/
│       └── D-003-superseded-originals/   ARCHIVED, NOT AUTHORITATIVE
├── skills/              Ten analytical skills and shared conventions (I-003)
├── .claude/skills/      Claude discovery adapters pointing to skills/ (I-004)
├── .agents/skills/      Grok Build adapters (Codex, also served here, retired 2026-12-03)
├── scripts/             Market-data client, I-005 study, adapter sync, publication check
├── workflows/
│   └── OPERATIONS.md    Briefing, explanation, education and data operating guide
├── tasks/
│   ├── STATUS.md        Assignment status, limitations, research gaps
│   ├── LEARNING.md      Kevin's lesson progress (local only)
│   ├── PUBLICATION.md   Google Drive publication log and republication list
│   ├── reference-publication.json  Last verified README/STATUS Drive hashes (DEC-008)
│   ├── I-001.md, I-003.md … I-006.md  Implementation assignment records
│   ├── P-001.md         Recovered approved architecture and role map
│   ├── P-001-source.txt Rendered architecture message preserved from the original chat
│   ├── T-001.md         Alfred pilot instructions (retired 2026-12-03)
│   └── results/         Test, validation, study and review results
└── decisions/
    └── DECISIONS.md     Decision log (DEC-001 to DEC-013)
```

## Current status (2026-12-03)

- **Active assistants (DEC-013 as amended, 2026-12-03).** Claude Code (local), Claude Duet (Drive references), Grok Build and Grok Bot. **Retired (2026-12-03):** ChatGPT, Codex, Alfred and the Alfred weekday 07:00 CT briefing. Their past results stay on record below as history. There is no scheduled briefing now; ask Claude when you want one.
- Research phase complete: D-001, D-002 and D-003, validated by V-001 and corrected by D-004.
- Cross-AI delegation test T-002 passed.
- Initial architecture (P-001) approved; its original text is now recovered in [tasks/P-001.md](tasks/P-001.md). Its ChatGPT (planning/coordination), Alfred (briefings) and Codex (engineering) roles were retired on 2026-12-03; Claude now does that work. Grok Build and Grok Bot keep their P-001 roles. No automatic multi-agent workflow exists.
- I-001 (this repository): **PASS**.
- I-002 (cross-agent knowledge access): **complete for the recorded access/publication scope**. Earlier checks retain their recorded provenance. Alfred passed a directly observed [interactive retrieval check](tasks/results/I-002-Alfred-knowledge-access.md): AGENTS.md and three knowledge documents matched local sources. Future scheduled-run access and full automatic coordination remain unverified.
- Publication 2 established the earlier reference snapshot. Current README/STATUS publication versions, dates and readback hashes are recorded in [tasks/PUBLICATION.md](tasks/PUBLICATION.md) and [tasks/reference-publication.json](tasks/reference-publication.json). AGENTS.md and the knowledge files are unchanged by the current reference refresh.
- The repository is backed up to a private GitHub repository (I-002E).
- I-003 (analytical skills): **complete for repository conversion**. [All ten skills](skills/README.md) implement D-003-09 F1–F10 with common evidence rules. All ten passed structural validation; twelve offline same-agent exercises cover their main boundaries. I-004 records subsequent deployment and assistant checks separately. See [tasks/I-003.md](tasks/I-003.md).
- I-004 (operational deployment): **PASS / COMPLETE for approved deployment and bounded offline validation.** Twenty local adapters and the [operating guide](workflows/OPERATIONS.md) are implemented; all seven assistants have recorded outcomes. Claude's source-reading correction is verified by Read events; approved Grok trust resolved native discovery and its offline check passed. The genuine replacement Duet reply confirms both required L0.2 references and matches the local sources, closing the last scoped gap. The earlier wrong-thread reply remains excluded. No further reply or link is needed. Cloud retrieval retains its assistant-reported/owner-relayed provenance. See STATUS.md and [the result record](tasks/results/I-004-workflow-validation.md). No live-market, scheduled-run, universal compliance or permanent cross-chat deployment is established. Of those seven assistants, ChatGPT, Codex and Alfred were retired on 2026-12-03 (DEC-013); their results here and in I-002 are history. Claude Code, Duet, Grok Build and Grok Bot remain active.
- I-005 (first quantitative study): **complete for one bounded real-data pilot**. The existing SchwabGateway returned dated `/NQZ26` history. The fixed H6-11 test had 26 usable sessions (October 21–November 25): beta -0.06015, approximate HAC-five-lag normal 95% interval [-0.09970, -0.02059]. This sample does not support positive first-to-last-half-hour momentum. Twelve synthetic calculation/input checks passed; an eight-date frozen holdout is too small to establish durable predictability. No trading edge, full 2019+ replication or independent exchange-price verification is claimed. [Specification](tasks/I-005.md), [result](tasks/results/I-005-study.md), [aggregate metrics](tasks/results/I-005-metrics.json).
- I-006 (daily operation): **live acceptance recorded; Alfred briefing retired 2026-12-03 (DEC-013).** Historical: Alfred's ChatGPT task was set to weekdays at 07:00 Central; its first scheduled run (December 2) was never confirmed. Today's actual-source briefing and this project's live explanation were delivered with explicit data limits. Kevin passed the adapted L0.1 attribution check; L0.2 is next. The named market-only client passed nine fake-adapter checks and a live NQ/ES read. Simultaneous browser/gateway operation remains blocked by the existing guard; the verified sequential workflow releases this chat's JavaScript workers before data reads and after browser work. No guard change or future scheduled-delivery guarantee. See [I-006](tasks/I-006.md), [live acceptance](tasks/results/I-006-live-acceptance.md) and [learning progress](tasks/LEARNING.md).
- T-001 (retired 2026-12-03), the Alfred pre-market pilot, was delivered once according to the owner. Its [focused review](tasks/results/T-001-review.md) is complete with a **PARTIAL** result: several facts and the requested structure check out; exact timing, full price/session verification and a calendar-estimate discrepancy remain unresolved. [tasks/T-001.md](tasks/T-001.md) preserves the instructions and historical schedule report.

`tasks/STATUS.md` has the full status table.

## How Kevin uses it now

**Ranked movers and forecasts (DEC-012, amended by DEC-013):** Ask once in the project chat. A fresh Claude session, preferably a different Claude model, independently reviews the same tickers, horizon and cutoff through the existing Claude subscription. This is same-provider review, and the answer says so. The answer identifies the participants, missing evidence and what the review changed. For movers it distinguishes fresh company news, matched peer/sector performance and actual scanner eligibility. If the handoff fails, the answer starts with **single-model review**. Quick factual questions use one assistant.

- **Morning:** ask Claude in the project chat for a briefing ("Give me the pre-market briefing"). The scheduled Alfred 07:00 CT briefing in ChatGPT was **retired on 2026-12-03 (DEC-013)**; there is no replacement schedule. A new one needs your approval.
- **During the session:** ask normally in the repository-backed project chat: “What matters now?”, “Explain that NQ move,” or “What does this release mean?” The assistant chooses the procedure and verifies the data it actually has. You need not name a skill or carry prompts between assistants. Cloud access to local SchwabGateway is not assumed.
- **Education:** ask “Teach me the next lesson.” The local assistant reads `tasks/LEARNING.md`, uses the curriculum's required references and saves actual answers. Kevin passed the adapted L0.1 attribution check on December 1; its observation/source-tier exercises remain open, and L0.2 is next. Do not repeat the passed question or infer mastery of the full curriculum. Cloud assistants use STATUS's summary; the local progress file is not automatically on Drive.
- **Research:** assign one specific hypothesis and approved sample. I-005 demonstrated that route. Another experiment, a paid feed or raw-data archive needs its own scope; a negative result is retained rather than optimized away.

P-001's ChatGPT, Codex and Alfred roles are retired (2026-12-03, DEC-013); Claude handles their work. Grok Build and Grok Bot keep their P-001 roles. There is no automatic message sharing or dispatcher. Live quote availability differs by assistant. The approved two-reference closeout keeps the shared checkpoint current; no background synchronization was added.

## How an AI agent should begin

1. Read [AGENTS.md](AGENTS.md). Its rules apply to every agent and every task.
2. Check [tasks/STATUS.md](tasks/STATUS.md) for the current assignment and its limits.
3. For market knowledge, start with [knowledge/D-003-00-executive-summary.md](knowledge/D-003-00-executive-summary.md). Then check gaps and conflicts in [knowledge/D-003-11-source-index-and-research-gaps.md](knowledge/D-003-11-source-index-and-research-gaps.md).
4. For data-source questions, read [research/D-002-market-data-discovery.md](research/D-002-market-data-discovery.md). For agent-orchestration questions, read [research/D-001-multi-ai-orchestration.md](research/D-001-multi-ai-orchestration.md).
5. Use only `knowledge/` as current knowledge. Never quote files from `research/archive/` as current.
6. For an analytical request, read [skills/README.md](skills/README.md) and [workflows/OPERATIONS.md](workflows/OPERATIONS.md), select the closest procedure and apply it while answering the owner's normal question. The owner need not name a file or framework ID. Project adapters under .agents/skills and .claude/skills reference the canonical files; runtime discovery evidence is recorded per assistant. Cloud assistants use the adapter below. There is no global installation or automatic cross-chat routing.

## Resume in a new chat

The project must be recoverable from the repository without relying on a previous assistant's conversation memory. Start a new chat with an assistant that can read this repository and ask it to:

1. Read AGENTS.md and this README, then [tasks/STATUS.md](tasks/STATUS.md), [decisions/DECISIONS.md](decisions/DECISIONS.md) and [tasks/PUBLICATION.md](tasks/PUBLICATION.md).
2. Read [tasks/P-001.md](tasks/P-001.md), the current assignment record and relevant results. [tasks/T-001.md](tasks/T-001.md) is the retired Alfred briefing pilot, for history only.
3. Identify the four intended activities from AGENTS.md §1, the current authorized assignment and its exact next action. If the owner already authorized continued work, proceed within that scope; do not restart planning, reopen settled decisions or ask for the same authorization again. Retrieve only the relevant supporting records.
4. Distinguish direct evidence from owner-relayed reports. A saved schedule is not a completed run; an accessible reference file is not a tested workflow.
5. Identify missing records explicitly. Use the recovered P-001 source and provenance rather than reconstructing its contents or promoting an earlier research recommendation into a permanent leadership decision.

I-001 through I-005 are complete within their recorded scopes. I-006 completed the recorded live explanation/learning checks; its weekday Alfred briefing was retired on 2026-12-03 (DEC-013). Use Claude, Grok Build or Grok Bot; ChatGPT, Codex and Alfred are retired. Kevin's L0.1 adapted knowledge check passed; L0.2 is next. The current operating entry points are above. The four original activities remain the purpose. Future scheduled-run reliability, full market accuracy and automatic all-assistant routing are not established; no further research assignment or paid data purchase was started.

**Existing data route:** local market-data reads use the market-only adapter at `C:\Users\doubl\Projects\SchwabGateway\src\mcp.mjs`. I-005 directly verified NQ history; D-002's older untested Schwab restriction must not override that evidence. Moomoo US futures access is not established and the vendor's regional table lists it unavailable. Keep raw bars out of the repository. A gateway ownership-conflict can be caused by inline JavaScript workers (in I-005 they were Codex's, before DEC-013): I-005 restored service by resetting this chat's JavaScript session, without changing the guard or credentials. The operating guide records the required gateway check after browser publication. Cloud assistants do not gain access to this local gateway from a Drive link.

## Cloud workflow entry point — I-004 adapter v1

Cloud assistants use this section with the existing published knowledge files; no new Drive folder or skill-file copies are required. Read current STATUS.md for deployment results. This is shared-file procedural deployment, not a claim that native custom-skill settings or future scheduled runs were configured.

**Authoritative references:** [project folder](https://drive.google.com/drive/folders/1C4t7iP3A7ARvbZav1re2F15qY-vJqZVH), [STATUS.md](https://drive.google.com/file/d/1NdX4bzaqscTLqlukchaDhOi8Cqa97kvj/view), [AGENTS.md](https://drive.google.com/file/d/1AF3yaK2T76_JcDhinVAcjhNGadwzHfLL/view), [knowledge folder](https://drive.google.com/drive/folders/1rIsdT7Sxtu6LjFHMVWGGFbVC9AkwH_m5). Start with [D-003-00](https://drive.google.com/file/d/1o-eUbScI8u_gOc8jjVkMsAdGdRLtJfIc/view); check relevant conflicts/gaps in [D-003-11](https://drive.google.com/file/d/1Mw7noVdynukdoe-tv_viIjLZgI6ePYfs/view). The ten cloud procedure bodies are sections F1–F10 of [D-003-09](https://drive.google.com/file/d/1L4xRVv9__FI3y1yKsJY7L6C7UI3YPCuN/view); its §0 is the shared standard. Retrieve the needed sections once when possible, not all twelve knowledge files for every question. Relative local links elsewhere in this README do not establish cloud filesystem access.

### Shared operating safeguards

Use one assistant for normal factual questions. DEC-012 supplies standing authority for one independent reviewer on ranked mover lists and forecasts through existing subscription access. Give the reviewer the same cutoff and neutral evidence without the first conclusion. Report its actual contribution, or lead with **single-model review** if unavailable. Retrieve the relevant procedure and cite what was actually read. Follow the owner's read-only/no-charge/no-trade rules. New logins, connectors, paid requests, data archives and schedules remain outside this adapter's scope.

Before answering, complete the selected procedure's required knowledge readings. For a curriculum lesson, its Read references are required and Stretch references are optional. If a required section cannot be opened, name it and keep source compliance PARTIAL while delivering the supported answer. Reading only an index, wrapper or syllabus does not complete the underlying reading.

Identify question, instrument/dated contract, session, reference period, horizon and actual cutoff. Use primary/official documents for release, filing, event and issuer facts; timestamped comparable observations for prices. Begin STATUS: VERIFIED/PARTIAL/UNVERIFIED, then label material claims with the project evidence categories. Keep theory, observed facts, interpretation, model outputs and unknowns separate; scenarios are not probabilities or edges.

Verify **current** schedules and facts at the primary source. Curriculum calendar overlays, historical examples and dates in research files are not primary verification of today's calendar. In an offline check, current calendar/quote fields stay unverified and numeric teaching examples must be explicitly hypothetical. Never invent the current time, a URL or a source vintage. Show source/as-of times next to material claims; an unknown quote time/session cannot establish a timed numerical reaction. Daily series do not confirm a minute-level move. Distinguish last/settlement, cash/ETF/futures, market price/NAV, matching adjustments and bar conventions.

Return the strongest concise partial answer if inputs are missing. Do not delay for future +15/+60-minute windows, hunt indefinitely for access, invent participant activity or force a single cause. Include contrary evidence, material alternatives, observable invalidation and D-003-09 §0.5's uncertainty block. Do not log licensed data, account information or learning progress without approved storage scope.

### Choose the procedure for the owner's normal question

| Request | Procedure and required guard |
|---|---|
| Explain a macro release | **F1:** primary first print, matching sourced consensus vintage, components and same-release revisions separately. Headline surprise is first print minus matching consensus; prior-period revisions add information without changing that subtraction. D-003-09's phrase that revisions are part of the surprise concerns the release's broader information content. A net/revision-adjusted measure needs an explicit definition and benchmark. Consensus, nowcast, market pricing and prior actual are different. Conflicting/unavailable forecasts leave surprise unquantified; differences between percentages are percentage points. Composition can outweigh the headline; no universal core/headline or equity-direction rule. |
| Evaluate company news | **F2:** original filing/IR/regulatory terms, materiality and comparable expectations. Separate new issuance from secondary resale, pre/post denominators and shelf/ATM capacity from actual use. No inferred institution buying, squeeze or short-interest claim from price/short-sale volume. |
| Assess session conditions | **F3:** aligned index/rates/volatility/participation, verified event calendar and conditional scenarios with falsifiers. A cap-weight gain does not prove breadth; volatility does not specify direction. Missing levels remain missing. |
| Investigate a sudden move | **F4:** timeline before explanation. A later article cannot itself trigger an earlier move; a separately sourced earlier announcement may still matter. Primary confirmation is not causal proof. Trigger and amplification are separate; cause unknown is valid. |
| Compare sectors/styles | **F5:** same return windows, session and adjustment before ranking. Relative performance is not fund flow, and one session is not a proven regime. |
| Test cross-asset consistency | **F6:** state expected fingerprint and disclose retrospective analysis; use synchronized legs, preserve key contradictions, and do not vote-count correlated assets into a score. Yesterday's daily credit data is background, not intraday confirmation. |
| Analyze a futures level | **F7:** level origin, dated contract/roll/session and publication before the touch. Use specified hold/break criteria or describe the path without inventing K. Model positioning remains a model; a single touch is anecdote n=1, not dealer defense or an edge. No unauthorized level/bar logging. |
| Evaluate an inverse product | **F8:** separate underlying thesis from product risks. Verify current issuer objective, benchmark, daily horizon, ETF/ETN type, costs, liquidity and termination terms. Multi-day returns are path-dependent. Correct fixed-unit intraday leverage is L*(1+r)/(1+L*r), assuming positive model NAV and fixed units between rebalances; actual exposure can differ. Use corrected [D-003-07](https://drive.google.com/file/d/14mDp7rewdgcqwC_x6PwW5Cbt0s_aYwta/view) §§2.3/3/14. |
| Check a headline/story | **F9:** trace original provenance; reposts are one lineage. Separate factual status from price impact. Confirmation/denial resolves only its scope; absence is not disproof and price response is not proof of truth or participant belief. |
| Learn from a session | **F10:** confirm actual session boundaries and preserve original scenarios. Later information cannot establish what was knowable earlier; P&L does not validate reasoning. Teach one concept, ask one question, and do not invent the owner's answer or execute an untested hypothesis. |

### Deliver the three operating workflows

**Briefing:** for the requested date/session provide market context, CT catalyst map, substantiated stock investigations (up to five, no quota), bearish/product context if verified, futures context if contract/session/time are confirmed, one educational takeaway and data availability. Keep the main briefing under five minutes. Use F3 with F1/F2/F9 and other procedures only as needed. Report real cutoff/delivery time and deliver once. If it is already after the requested pre-market time, label a current on-demand update; never backdate it. The prior T-001 task was one-time. A new recurring schedule requires separate explicit instructions.

**Explanation:** select F1 for an identified release, F2 for company news or F4 for an unexplained move; test claims with F9/F6 when relevant. Explain observations → expectations/mechanism → support/contradiction → remaining unknowns, without a trade instruction or forced cause.

**Education:** use [D-003-10](https://drive.google.com/file/d/1Ym4807Dy97A6WF_ox1471gNiOz4Mz2Il/view) and its required knowledge cross-references. L0.2 requires [D-003-01 §A1.1](https://drive.google.com/file/d/1fpQnGEIqKqIeJvTK36Hz38N9Sff9AWSa/view) and D-003-09 §0.3 rule2; D-002 §10 is optional Stretch reading. With no preserved progress, use the first lesson or requested topic; do not invent prior completion. Give a plain-English concept, causal chain, hypothetical example if needed, one observation exercise and one knowledge-check question. Wait for the owner's answer before grading. A 10–20-minute lesson request does not authorize a recurring task. Local assistants have the fuller guide at workflows/OPERATIONS.md.

## Required assignment closeout: keep the shared status current

The owner's 2026-11-30 direction makes refreshing the two existing Drive references part of an approved assignment whenever README.md or tasks/STATUS.md changes (DEC-008). Preserve these IDs: README.md `1PwPYdXBRWiiXP5evNBguPRalbTIr-uXp`; STATUS.md `1NdX4bzaqscTLqlukchaDhOi8Cqa97kvj`. Other Drive writes need their own approved scope.

1. Finish the result and status edits locally, then commit the exact source files. Include enough findings and next-action context in STATUS for Drive-only agents; result links may point to records available only in the local repository/private backup.
2. Run the read-only PowerShell check `& .\scripts\Test-ReferencePublication.ps1` from the repository root. Exit 1 means publication is pending; a local commit or GitHub push alone does not close that gap.
3. Replace the content of each changed reference in its existing Drive file. Verify raw readback bytes and SHA-256 against the committed source, plus IDs, names, MIME types, parents, permissions and absence of duplicates.
4. Update only the local publication ledger/manifest with the verified source commit, hashes and publication time, then commit and back up the closeout. Run the check again. Keep verification receipts outside README/STATUS so recording them does not make the just-published files stale again.
5. If access or verification fails, report **Drive publication pending** explicitly and keep the assignment's publication closeout open. Never describe all copies as current. Resume from the verified receipts without repeating successful writes.

The check compares local bytes with the last verified readback; it does not contact Drive or detect later external Drive edits. There is no background sync, scheduled publisher, additional account or paid API. Publication history and historical result records remain intact.

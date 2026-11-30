# AITradeIntel_dev

An AI-assisted trading intelligence project. It supports pre-market intelligence, on-demand market explanations, daily market education and independent quantitative research.

It is **not** a trading platform, an execution system or a signal generator. Nothing here places trades.

## Where the project lives

| Role | Location |
|---|---|
| **Authoritative repository** | This local folder, `C:\Users\doubl\Projects\AITradeIntel_dev`. All edits happen here. |
| **Private backup** | [github.com/Double00kevin/AITradeIntel_dev](https://github.com/Double00kevin/AITradeIntel_dev) (private; remote `origin`) |
| **Published reference copies** | Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev. The owner publishes these manually; there is no automatic sync. See [tasks/PUBLICATION.md](tasks/PUBLICATION.md). |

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
├── skills/              Analytical skills (I-003, pending)
├── tasks/
│   ├── STATUS.md        Assignment status, limitations, research gaps
│   ├── PUBLICATION.md   Google Drive publication log and republication list
│   ├── I-001.md         Repository-setup assignment record
│   ├── P-001.md         Recovered approved architecture and role map
│   ├── P-001-source.txt Rendered architecture message preserved from the original chat
│   ├── T-001.md         Alfred pilot instructions and reported schedule
│   └── results/         Operational results (T-001, T-002, Alfred access)
└── decisions/
    └── DECISIONS.md     Decision log
```

## Current status (2026-11-30)

- Research phase complete: D-001, D-002 and D-003, validated by V-001 and corrected by D-004.
- Cross-AI delegation test T-002 passed.
- Initial architecture (P-001) approved; its original text is now recovered in [tasks/P-001.md](tasks/P-001.md). ChatGPT's initial role is planning and coordination; Claude Code's is native desktop delegation. No permanent lead AI was selected, and the full automatic multi-agent workflow remains unfinished.
- I-001 (this repository): **PASS**.
- I-002 (cross-agent knowledge access): **complete for the recorded access/publication scope**. Earlier checks retain their recorded provenance. Alfred passed a directly observed [interactive retrieval check](tasks/results/I-002-Alfred-knowledge-access.md): AGENTS.md and three knowledge documents matched local sources. Future scheduled-run access and full automatic coordination remain unverified.
- Publication 2 of AGENTS.md, README.md and tasks/STATUS.md is complete, with exact-byte and SHA-256 readback verification against commit `159c792`. Drive retains that snapshot while local tracking documents are updated. See [tasks/PUBLICATION.md](tasks/PUBLICATION.md).
- The repository is backed up to a private GitHub repository (I-002E).
- T-001, the Alfred pre-market pilot, was delivered once according to the owner. Its [focused review](tasks/results/T-001-review.md) is complete with a **PARTIAL** result: several facts and the requested structure check out; exact timing, full price/session verification and a calendar-estimate discrepancy remain unresolved. [tasks/T-001.md](tasks/T-001.md) preserves the instructions and historical schedule report.

`tasks/STATUS.md` has the full status table.

## How an AI agent should begin

1. Read [AGENTS.md](AGENTS.md). Its rules apply to every agent and every task.
2. Check [tasks/STATUS.md](tasks/STATUS.md) for the current assignment and its limits.
3. For market knowledge, start with [knowledge/D-003-00-executive-summary.md](knowledge/D-003-00-executive-summary.md). Then check gaps and conflicts in [knowledge/D-003-11-source-index-and-research-gaps.md](knowledge/D-003-11-source-index-and-research-gaps.md).
4. For data-source questions, read [research/D-002-market-data-discovery.md](research/D-002-market-data-discovery.md). For agent-orchestration questions, read [research/D-001-multi-ai-orchestration.md](research/D-001-multi-ai-orchestration.md).
5. Use only `knowledge/` as current knowledge. Never quote files from `research/archive/` as current.

## Resume in a new chat

The project must be recoverable from the repository without relying on a previous assistant's conversation memory. Start a new chat with an assistant that can read this repository and ask it to:

1. Read AGENTS.md and this README, then [tasks/STATUS.md](tasks/STATUS.md), [decisions/DECISIONS.md](decisions/DECISIONS.md) and [tasks/PUBLICATION.md](tasks/PUBLICATION.md).
2. Read [tasks/P-001.md](tasks/P-001.md), the current assignment record and relevant results. For the scheduled briefing pilot, read [tasks/T-001.md](tasks/T-001.md).
3. Summarize the four intended activities from AGENTS.md §1, verified progress, outstanding work, missing evidence and the next proposed assignment before making changes.
4. Distinguish direct evidence from owner-relayed reports. A saved schedule is not a completed run; an accessible reference file is not a tested workflow.
5. Identify missing records explicitly. Use the recovered P-001 source and provenance rather than reconstructing its contents or promoting an earlier research recommendation into a permanent leadership decision.

At this checkpoint, I-002 is complete for its recorded scope and T-001's qualified review is recorded. The next proposed assignment is the first scoped I-003 analytical skill using P-001's recovered sequence; skill implementation and I-004/I-005 remain pending. No recurring briefing or duplicate schedule was created.

When an authorized assignment changes project state, keep the applicable status, decision and result records consistent within that assignment's scope. Follow the repository's commit, backup and publication rules. Later local tracking updates do not silently update the published Drive snapshot; check the publication log for its exact source version.

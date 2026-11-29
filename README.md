# AITradeIntel_dev

An AI-assisted trading intelligence project. It supports pre-market intelligence, on-demand market explanations, daily market education and independent quantitative research.

It is **not** a trading platform, an execution system or a signal generator. Nothing here places trades.

This local folder is the authoritative repository. A cloud reference copy is planned in Google Drive (Master Trading / 08 - Projects / AITradeIntel_dev) but is not synchronized yet.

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
│   ├── I-001.md         This repository-setup assignment
│   └── results/         Operational test results (T-002)
└── decisions/
    └── DECISIONS.md     Decision log
```

## Current status (2026-11-29)

- Research phase complete: D-001, D-002 and D-003, validated by V-001 and corrected by D-004.
- Cross-AI delegation test T-002 passed.
- Initial architecture (P-001) approved.
- I-001 (this repository) is complete. Next up is I-002, cross-agent knowledge access.
- T-001, the Alfred pre-market pilot, is scheduled for 2026-11-30 at 7:00 AM Central. Results are pending.

`tasks/STATUS.md` has the full status table.

## How an AI agent should begin

1. Read [AGENTS.md](AGENTS.md). Its rules apply to every agent and every task.
2. Check [tasks/STATUS.md](tasks/STATUS.md) for the current assignment and its limits.
3. For market knowledge, start with [knowledge/D-003-00-executive-summary.md](knowledge/D-003-00-executive-summary.md). Then check gaps and conflicts in [knowledge/D-003-11-source-index-and-research-gaps.md](knowledge/D-003-11-source-index-and-research-gaps.md).
4. For data-source questions, read [research/D-002-market-data-discovery.md](research/D-002-market-data-discovery.md). For agent-orchestration questions, read [research/D-001-multi-ai-orchestration.md](research/D-001-multi-ai-orchestration.md).
5. Use only `knowledge/` as current knowledge. Never quote files from `research/archive/` as current.

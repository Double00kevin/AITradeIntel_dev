# AGENTS.md — Shared instructions for every AI agent

This file is the entry point for any AI agent working in this repository. Vendor-specific files such as `CLAUDE.md` only point here; they do not add or override rules.

**Active assistants (DEC-013 as amended, 2026-12-03): Claude, Grok Build and Grok Bot.** Claude Code works in the local repository; Claude Duet reads the published Drive references; Grok Build and Grok Bot remain active in their P-001 roles. ChatGPT, Codex and Alfred are **retired (2026-12-03)**. Their past work stays on record and valid within its recorded scope, but do not route work to them, hand off to them or describe them as current participants.

## 1. Project purpose and scope

AITradeIntel_dev is an AI-assisted trading intelligence operation for one owner (Kevin). It supports four activities:

1. **Pre-market intelligence**: what matters before the US session opens and why.
2. **On-demand market explanations**: explaining a move, a release or a catalyst when the owner asks.
3. **Daily market education**: lessons built from the knowledge base (see `knowledge/D-003-10-education-curriculum.md`).
4. **Independent quantitative research**: testing hypotheses on data, with methods and limits stated openly.

**Out of scope:** this project is not a trading platform, an automated execution system or a signal generator. Agents explain, educate and research. They never decide or place trades.

## 2. Repository locations

| Role | Location | What it is |
|---|---|---|
| **Authoritative repository** | `C:\Users\doubl\Projects\AITradeIntel_dev` (local) | The source of truth. All edits happen here. |
| **Private version-controlled backup** | `https://github.com/Double00kevin/AITradeIntel_dev` (private; Git remote `origin`) | A mirror of the local Git history. It is not edited directly. |
| **Published reference copies** | Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev | Read-only copies for agents that can only reach Drive (currently Claude Duet). Published manually by the owner, or by an agent closing an approved assignment under DEC-008. |

- If any copy disagrees with the local repository, the local repository wins. Drive copies can lag behind; `tasks/PUBLICATION.md` records what was last published and what needs republishing.
- **GitHub rules:** push committed work to `origin` only. Never force-push, rewrite published history or change the repository's visibility.
- **Drive rules:** publication is manual. There is no automatic sync; do not set one up. The owner publishes, except that DEC-008 lets an agent republish README.md and tasks/STATUS.md to their existing Drive files when closing an approved assignment that changed them. Any other Drive change needs an owner-approved assignment.

## 3. Knowledge retrieval and version rules

1. **Active knowledge lives only in `knowledge/`.** It holds exactly twelve documents, `D-003-00` through `D-003-11`. Retrieve facts from these files.
2. **Version state.** `D-003-00`, `01`, `05`, `07`, `08` and `10` are the D-004 corrected versions. `D-003-02`, `03`, `04`, `06`, `09` and `11` are the original D-003 versions; D-004 did not change them. `research/INVENTORY.md` records the SHA-256 hash of every file.
3. **Archived files are not authoritative.** `research/archive/D-003-superseded-originals/` holds the pre-correction versions of the six corrected documents. They are kept for history and diffing only. Never quote them as current knowledge.
4. **The correction history** is in `research/D-004-changelog.md`. It covers findings F01–F04 from V-001.
5. **Start with `D-003-00-executive-summary.md`.** Before relying on a claim, check `D-003-11-source-index-and-research-gaps.md` to see whether it sits in a known gap (§5) or an open source conflict (§3).
6. **Do not edit research or knowledge documents in place.** Corrections need an owner-approved assignment. They produce a new version and a changelog entry, and the version they replace moves to the archive.
7. **Cite the file and section** (for example, "D-003-05 §6.3") when you use knowledge-base content.

## 4. Evidence labels: separate what is known from what is assumed

Every analytical output must keep these categories apart and label them. The labels match the ones used throughout D-003:

| Label | Meaning |
|---|---|
| **VERIFIED FACT** | Checked against a primary or official source, which is cited. |
| **EMPIRICAL FINDING** | The result of a cited study or dataset, with its scope (instrument, period). |
| **ESTABLISHED THEORY** | A textbook mechanism or identity. |
| **MODEL ASSUMPTION** | An assumption built into a model, method or vendor tool. |
| **PLAUSIBLE INTERPRETATION** | Reasoned but not tested. |
| **UNVERIFIED / UNKNOWN** | Not confirmed, or sources conflict. Say so plainly. |
| **RESEARCH HYPOTHESIS** | A testable claim. It is never an edge and never carries a probability until it is tested. |

Do not generalize an empirical finding beyond its stated instrument and period. See the D-004 F03 correction for an example.

## 5. Non-negotiable rules

- **No invented data, probabilities or trading edges.** If a number was not measured or sourced, do not present it as if it were. Untested ideas are labelled RESEARCH HYPOTHESIS.
- **No trade execution.** Never place, modify or cancel orders. This includes simulated or paper orders, unless the owner explicitly assigns them. Never move money or securities.
- **No unauthorized charges.** Do not buy, subscribe, upgrade, open accounts or use pay-per-use API billing without the owner's explicit approval.
- **No unauthorized data collection or storage.** Respect each data vendor's terms. D-002 documents restrictions for TradingView, MenthorQ and Investing.com. Do not store market data in this repository unless an assignment approves it and its license allows it. Never store credentials, tokens or account data.
- **No scope expansion without owner approval.** Do the assigned task and stop. Propose follow-ups; do not start them.
- **No unnecessary multi-agent delegation.** Delegate only to another Claude session or subagent, and only when the assignment calls for it, the owner approves it, or DEC-012 applies. Do not run repetitive cross-verification loops. One focused verification is enough unless the owner asks for more.

## 6. How work is organized

- **Assignments** have IDs: D (deliverable/research), V (validation), T (test), P (plan/architecture) and I (implementation). Their status is tracked in `tasks/STATUS.md`.
- **Decisions** are recorded in `decisions/DECISIONS.md`.
- **Operational test results** are in `tasks/results/`.
- **Drive publication history** is tracked in `tasks/PUBLICATION.md`.
- **Analytical skills** are in `skills/` (I-003, complete). Claude's discovery adapters are in `.claude/skills/`. `.agents/skills/` holds the adapters Grok Build reads (Codex, retired under DEC-013, also used them).
- Work on one assignment at a time. When it is complete, report the result and stop.

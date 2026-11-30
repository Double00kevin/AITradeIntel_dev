# skills/

Ten repository analytical skills converted from D-003-09 under I-003. For a natural-language request, the assistant reads this index and applies the closest procedure; the owner need not memorize framework IDs or filenames. Read only additional skills needed by the question, in the same assistant.

| Skill | Framework | Use |
|---|---|---|
| [Economic release interpretation](economic-release-interpretation/SKILL.md) | D-003-09 §0 and F1 | Prepare for a macro release or explain its first print, expectations gap, components, revisions and conditional NQ/ES implications. |
| [Corporate catalyst evaluation](corporate-catalyst-evaluation/SKILL.md) | F2 | What does this company announcement/filing actually change? |
| [Market direction assessment](market-direction-assessment/SKILL.md) | F3 | What conditions matter for today's NQ/ES backdrop? |
| [Sudden market movement investigation](sudden-market-movement-investigation/SKILL.md) | F4 | Why did this instrument just move? |
| [Sector rotation analysis](sector-rotation-analysis/SKILL.md) | F5 | Are sectors/styles diverging, and what does that establish? |
| [Intermarket confirmation](intermarket-confirmation/SKILL.md) | F6 | Do rates, FX and other assets support this narrative? |
| [Futures key-level reaction](futures-key-level-reaction/SKILL.md) | F7 | What happened at this predefined futures level? |
| [Inverse ETF evaluation](inverse-etf-evaluation/SKILL.md) | F8 | How do this inverse product's mechanics differ from the underlying thesis? |
| [Market narrative validation](market-narrative-validation/SKILL.md) | F9 | Is this headline/rumor true, and can it explain the move? |
| [End-of-session educational review](end-of-session-educational-review/SKILL.md) | F10 | What can we learn from the session without rewriting the original plan? |

To use it with an assistant that can read this repository, ask:

> Read and apply skills/economic-release-interpretation/SKILL.md to explain [release and date]. Show what changed versus sourced expectations, what is observed, and what remains unknown. Use existing authorized sources only.

For an offline exercise, supply a clearly labelled hypothetical fixture and request no external retrieval. The skill remains usable with missing forecasts or market observations; the output must state its limits.

Each procedure uses [shared conventions](references/analytical-conventions.md) and the authoritative knowledge sources. The assistant should perform this selection as part of answering a matching question; it does not need a new permission request for every analytical step within the user's approved scope.

I-004 adds ten project discovery adapters in each of .agents/skills and .claude/skills, named `ait-<canonical-name>`. They reference these canonical bodies, the shared conventions and [operating guide](../workflows/OPERATIONS.md). Run `python scripts/Sync-AnalyticalAdapters.py --check` from the repository root to check the twenty wrappers without writing. Omit `--check` only to regenerate this assignment's adapters after a deliberate canonical description/routing change.

Claude Code's fresh runtime reported all ten adapters and invoked F3/F4; the later reading correction is verified by Read events. Grok's direct diagnostic now lists all ten project skills after the specifically owner-approved folder trust (DEC-009), and its approved offline runtime passed. [I-004 validation](../tasks/results/I-004-workflow-validation.md) retains failed initial findings and exact corrective scopes. Presence alone is not discovery. No global scan/trust disabling or new connection was added; the project-specific trust was an explicit owner decision.

Drive-only assistants use the Cloud workflow entry point in the existing published README and D-003-09's F1–F10 source frameworks, with the corrected knowledge files. They do not gain access to these local skill files or a native custom-skill installation. [I-003 record](../tasks/I-003.md) and [suite validation](../tasks/results/I-003-suite-validation.md) retain the earlier repository-only scope; I-004 adds separate deployment evidence.

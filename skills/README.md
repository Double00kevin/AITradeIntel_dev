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

These are repository skills with file-based invocation and same-agent offline exercises documented in the validation records. No app-native automatic discovery, global installation, new connection or access to these new files for Drive-only assistants is claimed. The skill files have not been published to Drive; D-003-09's ten source frameworks remain available there. [I-003 record](../tasks/I-003.md) and [suite validation](../tasks/results/I-003-suite-validation.md) describe the scope and limits.

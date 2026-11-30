---
name: economic-release-interpretation
description: Prepare for or interpret a scheduled economic release, comparing first-reported data with sourced expectations and explaining conditional rates, growth and NQ/ES implications. Use for CPI, employment, PCE, ISM and similar macro releases; unexplained moves without an identified release need a separate investigation.
---

# Economic release interpretation

Implement D-003-09 F1 for Kevin's research and education operation. Explain the evidence and mechanism; do not produce trade instructions, signals or probabilities. User approval to analyze a release does not authorize new accounts, connections, subscriptions, paid calls, data archives or delegation.

## Project references

Apply the common [analytical conventions](../references/analytical-conventions.md) alongside the F1-specific workflow below. They implement the existing D-003-09 §0 rules; they do not replace the authoritative knowledge source.

Read [AGENTS.md](../../AGENTS.md) and current [STATUS.md](../../tasks/STATUS.md). For knowledge claims, start with [D-003-00](../../knowledge/D-003-00-executive-summary.md), then the relevant conflicts and gaps in [D-003-11](../../knowledge/D-003-11-source-index-and-research-gaps.md) §§3 and 5.1–5.2. Use [D-003-09](../../knowledge/D-003-09-analytical-frameworks.md) §0 for shared timestamp, evidence, source and uncertainty conventions, and F1 for this workflow; do not duplicate the other nine frameworks. Consult [D-003-01](../../knowledge/D-003-01-macroeconomic-catalysts.md) §A1 and the release-specific section when needed. Cite file/section for knowledge claims. Archived versions are not current sources.

The knowledge files describe research at their recorded dates. Verify current schedules, release contents and market observations when used; do not reuse a historical regime snapshot, vendor capability claim or worked example as today's fact. In a deliberately offline exercise, use only the supplied fixture and label its synthetic or unverified provenance.

## Inputs and mode

Identify the release, reference period, requested question and analysis cutoff. Ask one concise question only if the release/date is ambiguous enough to change the answer; continue with safe known information otherwise.

- **Preparation:** before the release, give sourced expectations and conditional scenarios. Actuals and reactions are not yet available. Do not schedule a run or wait for the release.
- **Interpretation:** after the release, use the original release and observations available by the cutoff. Do not wait for +15/+60-minute windows that have not elapsed; mark them pending and deliver the available analysis.

For each input retain source, publication/quote time, retrieval or supplied time when known, time zone, and first-print/revised status. Needed fields: official event time; headline and relevant components; prior figures and revisions in this release; survey median/range if available; market-implied expectations and nowcast separately if available; comparable before/after NQ/ES and rates observations; overlapping releases/headlines. Missing fields reduce the scope of the conclusion rather than stopping all useful explanation.

## Evidence and reasoning

1. Verify actuals/components and release time against the issuing institution's release and calendar. For historical reaction use the archived first release, not a calendar's revised actual. Distinguish a revision announced with this release from a revision published later. Current calendar updates cannot establish an earlier forecast vintage.
2. Attribute every expectation to its source and observation time. Survey consensus, a model nowcast, market pricing and the previous actual are different inputs. If comparable forecasts conflict, show their provenance; do not silently average, choose one, or compute a single surprise until the conflict is resolved and the selected source is named. Post-release forecasts cannot establish pre-release expectations. If consensus is absent, leave surprise unquantified; a change from the prior is not a consensus surprise.
3. Compare matching metrics, reference periods, units and seasonal adjustments. For percentages, actual minus consensus is a difference in **percentage points**, not a relative percent change. Show headline, components and same-release revisions separately. Do not manufacture standardized surprises without a justified historical distribution.
4. Explain the conditional policy/rates and growth/cash-flow channels. Apply the corrected D-003-00 §3 wording: composition **can** outweigh the headline; do not assert a universal core-versus-headline rule. Do not assume lower yields always help equities or that NQ necessarily moves more than ES. Distinguish the textbook mechanism from an explanation supported by observations in this event.
5. For a market reaction, prefer exchange/consolidated observations. Identify dated futures contracts, session boundaries, time zones, quote delays, and bar start/end conventions from the actual source. Do not combine ETF/cash proxies with futures or settlement with last trade. Secondary daily summaries cannot prove a minute-by-minute path. Unknown quote time/session means omit the numeric reaction or mark it unverified without using it to prove attribution.
6. Compare the first observed reaction and the +15/+60-minute paths only when available and comparable. Describe support, contradiction, reversals and overlapping catalysts. With missing prices, explain what would distinguish the channels; do not announce which channel dominated. Consider plausible alternative explanations, labelled as such, without inventing positioning, participant activity or order flow.
7. Give observable invalidation evidence. Temporal co-movement alone does not prove a release caused the move, and removing one rival explanation does not prove causation. Preserve unresolved attribution. Next-release/revision dates need current publisher verification or an explicit unknown.

## Response

Begin with exactly one of **STATUS: VERIFIED**, **STATUS: PARTIAL**, **STATUS: UNVERIFIED**, scoped to what was actually checked. Synthetic inputs remain explicitly hypothetical; accurate arithmetic does not verify a real event.

Keep the main explanation concise, scaling to the question. Include:

- Release/reference period, mode, event time and cutoff in dated CT with ET/original zone when confirmed; unknown times remain unknown.
- A short conclusion, then first-print actuals versus separately sourced expectations, components and revisions. Put source links and source/as-of times next to material claims. For supplied-only inputs, say they were supplied and not independently verified; never invent a URL or call a placeholder an official source.
- A plain-English causal chain separating **VERIFIED FACT**, **ESTABLISHED THEORY**, **MODEL ASSUMPTION**, **PLAUSIBLE INTERPRETATION** and **UNVERIFIED / UNKNOWN** as applicable. Empirical findings require their original instrument/period; hypotheses remain untested.
- Observed confirmation/contradiction, alternatives, and what would invalidate the interpretation. If reaction data is absent, say so and give conditional observations to check rather than a claimed reaction.
- D-003-09 §0.5's uncertainty block: weakest link; not observed; stale/unverified inputs; correlation versus causation; qualitative confidence with a reason. Confidence is not a trade probability.

No required price table when its data is unavailable. Do not fill a quota of catalysts, scenarios or open questions. Do not write analysis or restricted source data to the repository merely because this skill was invoked; storage needs its own approved scope and license.

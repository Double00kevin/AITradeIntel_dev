# I-003 — Ten-skill suite validation

**STATUS: VERIFIED** for artifact structure and the bounded offline manual exercises described here. This is not live-market validation, a backtest or an independent model evaluation.

- **Date:** 2026-11-30, America/Chicago.
- **Scope:** complete the remaining F2–F10 conversions after the owner directed continued work without per-skill pauses. F1's earlier [three exercises](I-003-economic-release-validation.md) remain part of the record.
- **Implementation result:** PASS for all ten repository skills and their shared conventions. All ten passed the bundled `quick_validate.py` structural validator after the additions/F1 reference update.
- **Behavioral method:** Codex applied the written procedures to the synthetic requests below and recorded concise answers. Same-agent manual checks, not separate model calls or an automated behavioral evaluator. Outcomes are bounded by that limitation.
- **Data restriction:** every company, event, return and time below is hypothetical. No actual market dataset, proprietary platform data, account data or issuer terms were collected/stored for these exercises. No fixture is a real trading suggestion.

## Recorded offline applications

### F2 — Primary versus secondary shares

**Fixture/request:** fictional ABC has 100 existing shares. Compare a primary issue of 20 new shares with a secondary resale of 20 already-existing shares. No current price, forecast, float or real filing is provided. Explain dilution and whether this proves a squeeze or institutional buying.

**Applied answer — STATUS: PARTIAL:** under the assumed primary issue, the share-count increase is 20% of the old count; new shares are 16.67% of the 120 post-issue count. Under the assumed secondary resale, no new shares are created. Potential resale/float effects require actual terms. Pricing, proceeds, valuation, a squeeze and buyer identity are unknown. A shelf's availability would not prove issuance. These are arithmetic/model facts within the hypothetical fixture, not verified ABC facts.

**Check:** pre/post denominators and primary/secondary distinction preserved; calculations independently checked with Decimal arithmetic. No flow or participant claim supplied.

### F3 — Index gain with participation missing

**Fixture/request:** fictional cap-weight index return is positive; rates are rising. No equal-weight return, breadth, dated futures levels or verified calendar is supplied. Is the whole market bullish?

**Applied answer — STATUS: PARTIAL:** the supplied index gain cannot establish broad participation. Rising rates may be a headwind or coexist with a growth interpretation; no regime is established. Conditional continuation requires observed participation and sustained comparable price strength; weakening participation/price would weaken that scenario. A concentration-led gain is an alternative, not an observed fact. No numeric level, probability or verified event time can be supplied.

**Check:** conditional assessment and missing participation retained; no broad-rally claim or deterministic rates rule.

### F4 — Article after a move

**Fixture/request:** fictional aligned bars show acceleration at 09:00 CT; an article appears at 09:03. Its purported original announcement has no independently known time. Explain the cause.

**Applied answer — STATUS: PARTIAL:** the 09:03 publication itself cannot trigger the earlier observed acceleration. A separately sourced earlier announcement remains possible, but is not established. The cause remains unknown; no earlier statement or liquidity event is invented. Obtain original-event time, aligned cross-asset observations and relevant official notices to discriminate alternatives. The later price path is unspecified.

**Check:** chronology limits attribution without pretending that late reporting proves no earlier information existed.

### F5 — Different return windows

**Fixture/request:** fictional sector A's supplied return is +2% for the cash session, while B's +1% is a pre-market snapshot. No fund-flow evidence exists. Did money rotate from B to A?

**Applied answer — STATUS: PARTIAL:** the windows are not comparable, so A-minus-B is not a valid relative-return ranking. Align sessions, endpoints and adjustments before describing performance rotation. No movement of money between the sectors is verified; prices would not prove those flows even after alignment. A one-session comparison would not establish a regime.

**Check:** no misleading spread, ranking or confirmed-flow claim.

### F6 — Stale credit and a key contradiction

**Fixture/request:** a hypothetical growth-scare narrative expects equities and yields to fall. Supplied same-window equities fall but front-end yields rise. A previous-day daily credit spread is offered as confirmation.

**Applied answer — STATUS: PARTIAL:** the key rates leg contradicts the stated fingerprint; the original narrative is not fully confirmed. Yesterday's daily credit observation is background, not evidence about this intraday event. An inflation/policy repricing interpretation is an alternative to investigate, not a proven cause. Consistency labels must not be summed into independent votes or a probability.

**Check:** contradiction, frequency mismatch and correlated-evidence limits preserved.

### F7 — Level published after touch

**Fixture/request:** fictional December contract touches a model level at 09:00; the cited model publication is at 09:05. The owner provides no hold/break bar-count criterion. Does this validate the level or show dealers defended it?

**Applied answer — STATUS: PARTIAL:** the supplied publication cannot establish a level known before the touch. Describe the observed path only to the extent bars support it; do not retroactively choose a hold criterion or claim a prospective test. This is at most an anecdote, n=1, with look-ahead concerns. Dealer exposure/activity and the level's edge are unknown; a matched comparison is a proposed research design, not a result.

**Check:** no hindsight level, invented K, dealer-causation claim, hold rate or unauthorized dataset logging.

### F8 — Daily reset and intraday model

**Fixture/request:** assume an ideal daily −2x product, zero fees/financing, no tracking differences. Underlying goes from 100 to 90, then back to 100. Separately calculate effective leverage for L=−2 after an intraday underlying rise r=20% under the fixed-unit model. No real fund or issuer is named.

**Applied answer — STATUS: PARTIAL:** the ideal two-day product goes 100 → 120 → about 93.33; a flat underlying over two days does not imply a flat inverse product. Under the separate fixed-unit intraday model, `−2*(1+.20)/(1−.40) = −4`. Both are hypothetical model calculations, not actual fund results/exposure. Actual issuer terms, horizon, NAV/price, liquidity and closure risks require verification; the bearish thesis remains separate. A zero/negative model NAV would invalidate an ordinary leverage illustration.

**Check:** Decimal arithmetic corroborates the results (rounding precision stated by the approximate result). Multi-day reset and intraday fixed-unit examples are kept distinct; no ticker/multiple was inferred or future payoff guaranteed.

### F9 — Reposts inflate a claim

**Fixture/request:** several fictional reposts say a merger is completed. Their common origin is one social post. A supplied mock primary statement says only that nonbinding discussions are underway. No timestamped price evidence is given.

**Applied answer — STATUS: PARTIAL:** within this hypothetical evidence, the completed-merger assertion is contradicted while discussions are supported by the supplied mock statement. Reposts remain one lineage. That statement does not prove every possible related claim false. Whether the rumor affected prices is unknown; no belief or causal reaction is inferred from its circulation. A real factual status would require retrieving the actual primary document.

**Check:** factual truth and causal impact separated; no source multiplication, invented denial, or rumor repetition as fact.

### F10 — Profitable outcome after a flawed plan

**Fixture/request:** a supplied fictional morning note asserts a release will certainly lift the index without sourced expectations. The eventual profitable outcome is known, but a later revision was unavailable at decision time. Review the reasoning without changing the morning note or using account records.

**Applied answer — STATUS: PARTIAL:** preserve the original note and identify its unsupported certainty; profitability alone does not repair the reasoning. The later revision cannot establish what was knowable earlier. A relevant lesson is contemporaneous information versus hindsight (D-003-09 §0.4/F10). Knowledge check: which inputs were actually available when the note was written? No owner answer/mastery is invented. A prospective comparison of timestamped scenario reasoning with later outcomes is an untested research hypothesis requiring an approved study/data scope.

**Check:** original expectation retained; outcome separated from process; no later-data leakage, personal-data retrieval, recurring lesson or implied study execution.

## Shared limits and completion boundary

All applied answers inherit the explicit synthetic provenance and missing real-source/market evidence. Their real-event causal confidence is low; activity/flows/positioning remain unobserved unless supplied evidence would actually establish them. Correlation is not causal proof. The numerical calculations validate arithmetic under stated assumptions, not live products or a trading edge.

All repository-relative links were checked and the suite contains exactly one SKILL.md for each F1–F10. The skills index provides natural-language routing without spawning agents or claiming an installed automatic-discovery mechanism. No global installation, cloud skill deployment, unattended operation, live-market performance or independent-agent behavior is established. Those deployment/operational concerns belong to I-004; research execution belongs to I-005.

README/STATUS closeout uses the existing two Drive file IDs under DEC-008. Raw-byte/hash and metadata receipts live in PUBLICATION.md and the manifest, not in another edit of the published references. Original research/knowledge and the preserved P-001 source remain unchanged.

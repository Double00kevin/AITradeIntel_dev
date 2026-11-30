---
name: futures-key-level-reaction
description: Describe and evaluate NQ/ES behavior at a predefined exchange, price-derived or model-derived level while checking contract, session and look-ahead consistency. Use for holds, breaks and reclaims; a touch does not validate a level or trading edge.
---

# Futures key-level reaction — F7

Read [shared conventions](../references/analytical-conventions.md), [D-003-09 F7](../../knowledge/D-003-09-analytical-frameworks.md), relevant mechanics in corrected [D-003-05](../../knowledge/D-003-05-options-and-futures-mechanics.md), and source conflicts in D-003-11 §§3/5.2. Its unresolved exchange rules require current primary verification if used.

Identify the dated contract, roll/adjustment method, session boundaries, bar convention, level value/type/origin, source publication/as-of time, touch window and cutoff. Obtain comparable before/after bars and volume, concurrent events and context when available. Never substitute an ETF/cash level or an adjusted continuous series for the stated contract without a justified mapping.

- Classify the level: exchange-defined (verify applicable current rule/notice), price-derived (show input window/calculation), or vendor/model-derived (MODEL ASSUMPTION; vendor methodology and timing matter). A verified model publication does not verify its positioning assumptions. Do not transfer historical SPX gamma findings to current NQ dealer exposure.
- Establish whether the level was known before the touch. A level published afterward cannot support a claim of a usable pre-existing reference. Historical daily OI does not become current intraday positioning. Respect vendor access/storage restrictions; no platform automation is authorized.
- Use the owner's specified hold/break/reclaim criteria, horizon and bar count. If unspecified, describe the observed path without inventing a standard threshold or retrofitting one. Ask for a definition only when classification is essential to the request. Do not convert retrospective criteria into an apparent forward test.
- Describe timestamps and observed excursions, follow-through, session/event context and contrary evidence. If contract/time/session cannot be established, withhold a numerical reaction/causal classification and explain the mismatch.
- A single touch is an anecdote, n=1. Competing causes include news, another nearby level and ordinary price variation. A comparison with matched/random levels is an untested research design, not an observed edge. Do not claim dealers defended a level, a hold rate or causal support/resistance without the required evidence.

Return level provenance and pre-touch availability, criteria or descriptive scope, observed path, alternatives/invalidation, and shared uncertainty. Any systematic logging/backtest is a separate approved data task; do not store licensed bars/levels merely because F7 originally suggests logging an observation.

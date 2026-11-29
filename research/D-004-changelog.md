# D-004 changelog — final corrections to the D-003 library

- **Date:** 29 Nov 2026
- **Scope:** findings F01–F04 from Grok Bot's V-001 validation, as specified in Kevin's D-004 brief. No new research, no new hypotheses, no curriculum expansion.
- **Method:** the six affected D-003 files were copied here and corrected; the D-003 originals in research/D-003 are unchanged, so a diff of the two folders shows every edit. Every other line, heading, identifier, link and reference is preserved.
- **Corrected files (original filenames):** D-003-00-executive-summary.md, D-003-01-macroeconomic-catalysts.md, D-003-05-options-and-futures-mechanics.md, D-003-07-inverse-etf-mechanics.md, D-003-08-historical-case-studies.md, D-003-10-education-curriculum.md.
- **Unchanged:** D-003-02, 03, 04, 06, 09 and 11 (no occurrences found in the consistency check).

## Summary

| Finding | Correction | Files | Edits |
|---|---|---|---|
| F01 Inverse ETF intraday effective leverage | Replaced L / (1 + L·r) with L·(1 + r) / (1 + L·r) under a stated fixed-unit exposure model; recomputed the worked example, table, causal chain, practical-use line, key takeaway, lesson #53, flashcard and answer key; added a theoretical-vs-actual exposure note. Check: L = −2, r = +20% gives −2.40 / 0.60 = −4.0x. | D-003- | 16 |
| F02 0DTE open interest | Prior-day OI includes today-expiring contracts opened on earlier days; it cannot capture positioning opened or changed during today's session before the next clearing update. | D-003- | 7 |
| F03 SPX dealer gamma (Cboe 2023) | The Cboe evidence is now identified as SPX-specific research from Sep 2023 and is not generalized to current conditions or other instruments. | D-003- | 4 |
| F04 Macro composition versus headlines | The claim is relabelled PLAUSIBLE INTERPRETATION, not a verified frequency; the individual examples keep their VERIFIED FACT labels. | D-003- | 5 |

Total edits: 32.

## F01 — Inverse ETF intraday effective leverage

### F01.1 D-003-07-inverse-etf-mechanics.md — §2.3 Intraday entry changes your effective leverage (first bullet)

**Old:**

```text
- The exposure is fixed at the prior close and is not re-set intraday. So if you buy after the stock has already moved, your exposure relative to *further* moves is not L **[ESTABLISHED THEORY]**.
```

**New:**

```text
- The fund's position is set at the prior close and is not re-set intraday. So if you buy after the stock has already moved, your exposure relative to *further* moves is not L **[ESTABLISHED THEORY]**.
```

### F01.2 D-003-07-inverse-etf-mechanics.md — §2.3 formula

**Old:**

```text
**Formula** **[ESTABLISHED THEORY]**: after an intraday underlying move r (since prior close), effective leverage = L / (1 + L·r).
```

**New:**

```text
**Model assumption** **[MODEL ASSUMPTION]**: between rebalances the fund holds a fixed number of underlying units (shares, or share-equivalents through swaps or futures) set at the prior close. Its dollar exposure therefore moves with the underlying's price, while its NAV moves by L·r.

**Formula** **[ESTABLISHED THEORY]** (arithmetic under that model): after an intraday underlying move r since the prior close, exposure per $1 of prior-close NAV = L·(1 + r) and NAV = 1 + L·r, so effective leverage = L·(1 + r) / (1 + L·r).

Worked check: a −2x fund after the stock is +20% has exposure −2 × 1.20 = −2.40 and NAV 1 − 0.40 = 0.60, so effective leverage = −2.40 / 0.60 = **−4.0x**.
```

### F01.3 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, row −4%

**Old:**

```text
| -4% | 1.08 | about -1.85x (less than advertised) |
```

**New:**

```text
| -4% | 1.08 | about -1.78x (less than advertised) |
```

### F01.4 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, row +5%

**Old:**

```text
| +5% | 0.90 | about -2.22x |
```

**New:**

```text
| +5% | 0.90 | about -2.33x |
```

### F01.5 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, row +10%

**Old:**

```text
| +10% | 0.80 | -2.5x |
```

**New:**

```text
| +10% | 0.80 | -2.75x |
```

### F01.6 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, row +20%

**Old:**

```text
| +20% | 0.60 | about -3.33x |
```

**New:**

```text
| +20% | 0.60 | -4.0x |
```

### F01.7 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, row +25%

**Old:**

```text
| +25% | 0.50 | -4.0x |
```

**New:**

```text
| +25% | 0.50 | -5.0x |

**Theoretical vs actual exposure** **[PLAUSIBLE INTERPRETATION]**: these multiples are theoretical, under the fixed-unit model above. A fund's actual exposure can differ because of its swap and futures contract terms, any intraday rebalancing it does, its cash and collateral, fees and financing, and the gap between its market price and NAV. Holdings pages show positions with a lag, so the actual intraday multiple cannot be observed directly.
```

### F01.8 D-003-07-inverse-etf-mechanics.md — §2.3 causal chain

**Old:**

```text
Causal chain: stock rallies against the fund -> NAV shrinks but notional exposure does not -> effective leverage rises
```

**New:**

```text
Causal chain: stock rallies against the fund -> NAV shrinks while the dollar size of the short grows with the stock price -> effective leverage rises
```

### F01.9 D-003-07-inverse-etf-mechanics.md — §14.1 Step-by-step method (stop and target bullet)

**Old:**

```text
adjusted for your entry (effective leverage L/(1 + L·r), §2.3) **[ESTABLISHED THEORY]**.
```

**New:**

```text
adjusted for your entry (effective leverage L·(1 + r)/(1 + L·r) under the fixed-unit model, §2.3) **[ESTABLISHED THEORY]**.
```

### F01.10 D-003-07-inverse-etf-mechanics.md — Key takeaways

**Old:**

```text
- Buying mid-day changes effective leverage to L/(1 + L·r); when the stock squeezes against you, effective leverage rises **[ESTABLISHED THEORY]**.
```

**New:**

```text
- Buying mid-day changes effective leverage to L·(1 + r)/(1 + L·r) under the fixed-unit model **[MODEL ASSUMPTION]**; when the stock squeezes against you, effective leverage rises (−2x fund, stock +20%: −4.0x) **[ESTABLISHED THEORY]**. This is a theoretical multiple; the fund's actual exposure can differ.
```

### F01.11 D-003-10-education-curriculum.md — #53 L11.1 Chain

**Old:**

```text
- **Chain:** the stock rallies against a −2x fund → NAV shrinks but notional does not → effective leverage = L/(1 + L·r) rises **[ESTABLISHED THEORY]** (07 §2.3).
```

**New:**

```text
- **Chain:** the stock rallies against a −2x fund → NAV shrinks while the short's dollar size grows with the stock → effective leverage = L·(1 + r)/(1 + L·r) rises **[ESTABLISHED THEORY]**, assuming the fund holds a fixed number of underlying units between rebalances **[MODEL ASSUMPTION]** (07 §2.3).
```

### F01.12 D-003-10-education-curriculum.md — #53 L11.1 Example

**Old:**

```text
a −2x fund bought after a +10% move behaves like −2.5x, and after +25% like −4.0x.
```

**New:**

```text
a −2x fund bought after a +10% move behaves like −2.75x, and after +25% like −5.0x. These are theoretical multiples; the fund's actual exposure can differ.
```

### F01.13 D-003-10-education-curriculum.md — #53 L11.1 Observe

**Old:**

```text
and compute L/(1 + L·r).
```

**New:**

```text
and compute L·(1 + r)/(1 + L·r).
```

### F01.14 D-003-10-education-curriculum.md — #56 R11 flashcards

**Old:**

```text
  - Effective leverage formula? → L / (1 + L·r).
```

**New:**

```text
  - Effective leverage formula? → L·(1 + r) / (1 + L·r) (fixed-unit model).
```

### F01.15 D-003-10-education-curriculum.md — Unit 11 answer key, L11.1

**Old:**

```text
- **L11.1:** (1) At each close. (2) About −3.33x. (3) It adds short exposure (sells).
```

**New:**

```text
- **L11.1:** (1) At each close. (2) −4.0x (−2 × 1.20 / 0.60). (3) It adds short exposure (sells).
```

### F01.16 D-003-07-inverse-etf-mechanics.md — §2.3 hypothetical table, header

**Old:**

```text
| Stock move since prior close when you buy | Fund NAV per $1 | Your effective multiple for the rest of the day |
```

**New:**

```text
| Stock move since prior close when you buy | Fund NAV per $1 | Your effective multiple at entry (theoretical) |
```

## F02 — 0DTE open interest

### F02.1 D-003-05-options-and-futures-mechanics.md — §6.3 0DTE (OI bullet)

**Old:**

```text
- **Why OI misses 0DTE entirely:** a contract opened and closed (or expired) the same day *never appears* in any end-of-day OI file. OI-based GEX therefore cannot see intraday 0DTE positioning at all. **[ESTABLISHED THEORY]** (follows from the OI definition in §3)
```

**New:**

```text
- **What end-of-day OI can and cannot see on 0DTE:** OI is counted once a day at clearing. Prior-day OI *does* include contracts expiring today that were opened on earlier trading days. What it cannot capture is positioning that changes during today's session: contracts opened today, and contracts opened and closed (or expired) today, do not appear before the next clearing update. OI-based GEX therefore sees the carried-over book in today's expiry, not intraday 0DTE positioning changes. **[ESTABLISHED THEORY]** (follows from the OI definition in §3)
```

### F02.2 D-003-05-options-and-futures-mechanics.md — §8.8 heading

**Old:**

```text
### 8.8 0DTE is invisible to OI
```

**New:**

```text
### 8.8 OI cannot see intraday 0DTE positioning
```

### F02.3 D-003-05-options-and-futures-mechanics.md — §8.8 body

**Old:**

```text
Restated because it matters most for day trading: same-day positions never enter OI files (§6.3).
```

**New:**

```text
Restated because it matters most for day trading: positions opened during today's session do not enter OI before the next clearing update, although prior-day OI does include today-expiring contracts opened on earlier days (§6.3).
```

### F02.4 D-003-00-executive-summary.md — Key conclusions #7 (last sentence)

**Old:**

```text
End-of-day gamma maps can't see same-day 0DTE positions at all; D-003-05.
```

**New:**

```text
End-of-day gamma maps include today-expiring contracts opened on earlier days, but can't see positioning opened or changed during today's session; D-003-05.
```

### F02.5 D-003-10-education-curriculum.md — #39 L8.4 Today's one thing

**Old:**

```text
**Today's one thing:** OI has no side and never shows same-day 0DTE trades.
```

**New:**

```text
**Today's one thing:** OI has no side and can't show 0DTE positioning that changes during today's session.
```

### F02.6 D-003-10-education-curriculum.md — #39 L8.4 Chain

**Old:**

```text
- **Chain:** a contract opened and closed the same day never appears in end-of-day OI → OI-based GEX cannot see intraday 0DTE **[ESTABLISHED THEORY]**.
```

**New:**

```text
- **Chain:** prior-day OI includes today-expiring contracts opened on earlier days, but contracts opened (or opened and closed) today don't appear until the next clearing update → OI-based GEX cannot see intraday 0DTE positioning changes **[ESTABLISHED THEORY]**.
```

### F02.7 D-003-05-options-and-futures-mechanics.md — Key takeaways (EOD gamma maps)

**Old:**

```text
- EOD gamma maps cannot see same-day 0DTE positioning; intraday maps
```

**New:**

```text
- EOD gamma maps cannot see 0DTE positioning opened or changed during today's session (prior-day OI does include today-expiring contracts opened on earlier days); intraday maps
```

## F03 — SPX dealer gamma (Cboe 2023)

### F03.1 D-003-00-executive-summary.md — Key conclusions #7

**Old:**

```text
7. **0DTE is the majority of SPX volume, but its measured dealer gamma is small and balanced** in Cboe's data, and one study finds it does not propagate volatility **[VERIFIED FACT]** + **[EMPIRICAL FINDING]**.
```

**New:**

```text
7. **0DTE is the majority of SPX volume, and Cboe's 2023 SPX study measured small, balanced dealer gamma in it.** Cboe's research (Sep 2023) covers SPX 0DTE options only, and one 2024 seminar abstract finds 0DTE gamma does not propagate volatility **[VERIFIED FACT]** (volume share) + **[EMPIRICAL FINDING]** (SPX, 2023). Whether this still holds today, or for SPY, QQQ, NDX, ES/NQ futures options or single stocks, has not been shown **[UNVERIFIED]**; don't generalize it without newer evidence.
```

### F03.2 D-003-10-education-curriculum.md — #39 L8.4 Chain (Cboe citation)

**Old:**

```text
Big gamma per contract × a small net dealer position = small hedge flow **[EMPIRICAL FINDING]** (Cboe 2023) (05 §6.3).
```

**New:**

```text
Big gamma per contract × a small net dealer position = small hedge flow **[EMPIRICAL FINDING]** (Cboe 2023, SPX only; not shown for current conditions or other products) (05 §6.3).
```

### F03.3 D-003-05-options-and-futures-mechanics.md — §4.2 Positive vs negative gamma regimes (0DTE gamma bullet)

**Old:**

```text
- 0DTE gamma specifically has *not* been shown to propagate volatility (Vilkov et al. seminar abstract, 2024; Cboe 2023). **[EMPIRICAL FINDING]**
```

**New:**

```text
- 0DTE gamma specifically has *not* been shown to propagate volatility (Vilkov et al. seminar abstract, 2024; Cboe 2023, SPX only). **[EMPIRICAL FINDING]**
```

### F03.4 D-003-05-options-and-futures-mechanics.md — Key takeaways (0DTE)

**Old:**

```text
yet Cboe's own data show small, balanced dealer 0DTE gamma, and an academic study
```

**New:**

```text
yet Cboe's 2023 SPX study found small, balanced dealer 0DTE gamma (SPX-specific; not shown for current conditions or other instruments), and an academic study
```

## F04 — Macro composition versus headlines

### F04.1 D-003-00-executive-summary.md — Key conclusions #5

**Old:**

```text
5. **Composition beats the headline.** Core vs headline, revisions to prior months, components and simultaneous releases decide the reaction more often than the headline number **[VERIFIED FACT]** examples in D-003-01.
```

**New:**

```text
5. **Composition can outweigh the headline.** Core vs headline, revisions to prior months, components and simultaneous releases can decide the reaction instead of the headline number **[PLAUSIBLE INTERPRETATION]**. No study here measures how often that happens; the individual examples in D-003-01 are **[VERIFIED FACT]**.
```

### F04.2 D-003-00-executive-summary.md — Key takeaways

**Old:**

```text
- First prints, components and revisions decide reactions more often than headlines; 2025–26 data quality needs extra care.
```

**New:**

```text
- First prints, components and revisions can matter more than the headline **[PLAUSIBLE INTERPRETATION]** (drawn from examples, not a measured frequency); 2025–26 data quality needs extra care.
```

### F04.3 D-003-01-macroeconomic-catalysts.md — A1.4 generic list, item 2

**Old:**

```text
2. **Composition beats headline.** Headline hot,
```

**New:**

```text
2. **Composition can outweigh the headline.** Headline hot,
```

### F04.4 D-003-01-macroeconomic-catalysts.md — Part A, Key takeaways (after A6)

**Old:**

```text
- **Composition and revisions often matter more than headlines.** NFP Aug 1, 2025: +73k headline but −258k revisions. PPI July 2025: half of the services jump was trade margins. Retail sales Oct 2026: +0.2% was statistically insignificant **[VERIFIED FACT]**.
```

**New:**

```text
- **Composition and revisions can matter more than headlines** **[PLAUSIBLE INTERPRETATION]**; this comes from examples, not a measured frequency. NFP Aug 1, 2025: +73k headline but −258k revisions. PPI July 2025: half of the services jump was trade margins. Retail sales Oct 2026: +0.2% was statistically insignificant **[VERIFIED FACT]** (the examples).
```

### F04.5 D-003-08-historical-case-studies.md — C09 Hot core CPI (13 Sep 2022), plausible mechanisms

**Old:**

```text
for why core beats headline in market interpretation).
```

**New:**

```text
for why core can outweigh headline in market interpretation).
```

## Mechanical consistency check

Searched all twelve documents (the corrected copies here plus the six unchanged D-003 files) for: the old formula `L/(1 + L·r)` and `L / (1 + L·r)`; `3.33`; the old table values `1.85x`, `2.22x`, `-2.5x`; "notional does not"; "misses 0DTE", "invisible to OI", "never appears/enters/shows" and "same-day" near OI or 0DTE; unqualified "Cboe's data" on 0DTE gamma; and "beats headline", "more often than the headline", "matter more than headlines". After the edits above, the only remaining hit is unrelated (13F filings never show shorts, D-003-02). Every remaining "effective leverage" mention in D-003-07 and D-003-10 is consistent with the new formula.

## Not changed

- Daily-return, compounding and volatility-drag text in D-003-07 §3 was already correct and is untouched.
- D-003-06 §8 already identified the Cboe evidence as SPX and 2023, so it needed no change.
- All previously documented noncritical research gaps (D-003-11 §5) stay in the backlog. D-003-11 itself was not edited, because none of the four findings occurs in it.

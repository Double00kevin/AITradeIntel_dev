# D-003-00 — Executive Summary

**What this file covers / how to use it.** This is the entry point to D-003, a twelve-file knowledge base on what actually moves the instruments you trade: momentum stocks on catalysts, NQ/MNQ/ES/MES futures at key levels, and single-stock inverse ETFs. It gives you:
- the file map and a reading order;
- the core model that ties all the files together;
- the twelve conclusions that matter most for your trading, each with its evidence label;
- the current regime snapshot (as of 27 Nov 2026);
- what is solid, what is not, and where to start.

Read this file once. After that, use D-003-10 (curriculum) to learn and D-003-09 (frameworks) to work live events.

**Evidence labels** (used in every D-003 file): **[VERIFIED FACT]** checked against a primary or official page · **[EMPIRICAL FINDING]** result of a cited study or dataset · **[ESTABLISHED THEORY]** textbook mechanism or identity · **[MODEL ASSUMPTION]** assumption built into a model or vendor tool · **[PLAUSIBLE INTERPRETATION]** reasoned, not tested · **[UNVERIFIED]** not confirmed · **[RESEARCH HYPOTHESIS]** testable claim, never an edge. "Trading-community belief" marks conventional wisdom, which is not evidence.

---

## 1. Status of the research

- **Research date:** 29 Nov 2026. Public sources only (Fed, FRED/ALFRED, BLS, BEA, Census, Treasury, SEC, FINRA, CFTC, CME, Cboe, Nasdaq, NYSE, fund prospectuses, company releases, peer-reviewed and working papers, plus news for timestamps).
- **Coverage:** every section of the brief is answered. D-003-11 §1 has the requirement-by-requirement audit.
- **Main limit:** the shared web-search and page-fetch budgets ran out partway through. Facts that could not be checked are labelled **[UNVERIFIED]** or left out. Nothing was filled in from memory as fact. D-003-11 §5 ranks the gaps.
- **Most important caveat:** every historical market reaction in D-003 is at daily resolution or from news reports. No intraday ES or NQ timestamp was verified against minute data. So "the release hit at 7:30 and NQ dropped in the first five minutes" type claims are directionally sourced but **[UNVERIFIED]** in timing and size. Treat the case studies as structured hypotheses to check against your own 1-minute data, not as tick-accurate history.
- **Constraints kept:** no brokerage, MooMoo, TradingView, Schwab or MenthorQ account or tool was queried; nothing was installed, configured or bought; D-001 and D-002 were not changed; no hypothesis is presented as an edge; no probability was invented.

---

## 2. File map and reading order

| # | File | What it answers | Size | Read when |
|---|---|---|---|---|
| 00 | D-003-00-executive-summary.md | This overview | short | First |
| 01 | D-003-01-macroeconomic-catalysts.md | Every scheduled and unscheduled macro catalyst, each major one against the 18 questions in your brief, with Central Time release map | ~29k words, reference | Release mornings; Units 1–4 |
| 02 | D-003-02-stock-catalysts.md | 25+ stock catalyst types, dilution mechanics, how to read 8-Ks and 424B5s, halts, checklist | ~15k, reference | Before trading a news gapper |
| 03 | D-003-03-market-participants.md | 15 participant types: why they trade, what is observable, what is only inferred | ~10k | Before believing any "who's selling" story |
| 04 | D-003-04-intermarket-and-sector-rotation.md | Rates, real yields, dollar, oil, gold, VIX, credit, sectors, breadth, concentration; dashboard and falsifier table | ~8k | Pre-session routine |
| 05 | D-003-05-options-and-futures-mechanics.md | Greeks for a non-options trader, dealer hedging, gamma regimes, 0DTE, GEX limits, MenthorQ concepts, ES/NQ futures specs, fair value, roll | ~11k | Before using any gamma or "wall" level |
| 06 | D-003-06-intraday-market-behavior.md | Time-of-day map in CT, auctions, opening range, close, opex, rebalances, roll; evidence vs belief; 26 hypotheses | ~9k | Building session plans |
| 07 | D-003-07-inverse-etf-mechanics.md | Daily reset, compounding and volatility drag, swaps, gap risk, fund closures, thesis vs instrument method | ~10k | Before any inverse ETF trade |
| 08 | D-003-08-historical-case-studies.md | 18 reconstructed cases (2010 Flash Crash to Apr 2025 tariffs) with coverage matrix | ~15k | Unit 12 labs; examples for every concept |
| 09 | D-003-09-analytical-frameworks.md | 10 reusable templates (release interpretation to end-of-session review), ready to turn into AI skills later | ~11k | Live use |
| 10 | D-003-10-education-curriculum.md | Daily 10–20 minute lessons, knowledge checks, spaced repetition, platform exercises | — | Daily |
| 11 | D-003-11-source-index-and-research-gaps.md | Completeness and source-quality audit, open conflicts, hypothesis register, every URL | — | Before relying on a claim |

**Suggested order:** 00 → 10 (start Lesson 1) → the files the curriculum points to. Use 09 when an event is live, and 11 when something matters enough to check.

---

## 3. The core model in one page

Every file hangs off one chain. Learn this and the rest is detail.

1. **Prices move on surprises relative to what was priced, not on news itself.** News → compare with the *priced* expectation (consensus, nowcast and market-implied pricing are three different things) → the surprise → repricing **[ESTABLISHED THEORY]**; D-003-01 §A1.
2. **The surprise moves rate expectations first, then everything else.** For macro news, the main route into equities is the front end and real yields: data → expected Fed path (2-year) → real yields and the discount rate → equity multiples, most for long-duration growth (NQ) **[ESTABLISHED THEORY]**, with the size of the duration effect more complicated in the evidence **[EMPIRICAL FINDING]**; D-003-04.
3. **The regime sets the sign.** The same surprise can push equities either way. Bad labor news helps stocks when inflation is the fear and hurts them when growth is the fear **[EMPIRICAL FINDING]** (Boyd, Hu & Jagannathan; Elenev et al.); D-003-01 §A1, D-003-08 C13 vs C15.
4. **Positioning and mechanics set the size and path.** Dealer hedging, vol-targeting, leveraged-ETF rebalancing, index flows and liquidity can amplify or damp a move. The direction of each mechanism follows from its rules **[ESTABLISHED THEORY]**; its size at any moment is almost always estimated **[MODEL ASSUMPTION]**; D-003-03, D-003-05.
5. **Composition can outweigh the headline.** Core vs headline, revisions to prior months, components and simultaneous releases can decide the reaction instead of the headline number **[PLAUSIBLE INTERPRETATION]**. No study here measures how often that happens; the individual examples in D-003-01 are **[VERIFIED FACT]**.
6. **Attribution is hard.** When several catalysts land in one window, a single-cause story is usually untestable without timestamps and cross-asset evidence **[PLAUSIBLE INTERPRETATION]**; D-003-08, D-003-09 F4.

---

## 4. Twelve conclusions that matter most for your trading

**Macro and futures**
1. **Check the first print, not the calendar "actual".** Revisions are large and routine (e.g. a −911k preliminary payroll benchmark for March 2025; −258k two-month revisions on 1 Aug 2025). A calendar's "actual" can already be a revised figure **[VERIFIED FACT]**; D-003-01 §A1, D-003-09 §0.
2. **2025–26 is a degraded-data regime.** Missing October 2025 data means no official y/y CPI for October 2026, and BLS modified the birth-death model in Jan 2026. Know what a headline actually measures before trading it **[VERIFIED FACT]**; D-003-01 §A1.
3. **The Fed is less pre-signalled now.** Hike on 16 Sep 2026 to 3.75–4.00%, a hold on 28 Oct with two dissents for a hike, and a chair who says he doesn't believe in routine forward guidance. "The Fed never surprises" is a weaker heuristic than in 2010–2024 **[VERIFIED FACT]** for the facts, **[PLAUSIBLE INTERPRETATION]** for the implication; D-003-01 §B0.
4. **Yields and stocks have no fixed relationship.** Same-direction moves point to inflation or term-premium stress; opposite moves to a growth scare. April 2025 showed a third pattern: stocks down, long yields up and the dollar down **[VERIFIED FACT]** (FRED and Treasury closes in D-003-08 C18), **[EMPIRICAL FINDING]** (regime-dependent stock–bond correlation); D-003-04, D-003-08 C18.
5. **Split every 10-year move into real yield and breakeven** before deciding what it means for NQ vs ES **[ESTABLISHED THEORY]**; D-003-04.

**Options, gamma and levels**
6. **Greeks are maths; dealer positioning is a guess.** Gamma peaks at the money near expiry, and long-gamma hedging leans against moves while short-gamma hedging chases them **[ESTABLISHED THEORY]**. But public open interest has no buyer/seller side and updates once a day, so "dealers are long calls, short puts" is an assumption every GEX product makes **[MODEL ASSUMPTION]**; D-003-05.
7. **0DTE is the majority of SPX volume, and Cboe's 2023 SPX study measured small, balanced dealer gamma in it.** Cboe's research (Sep 2023) covers SPX 0DTE options only, and one 2024 seminar abstract finds 0DTE gamma does not propagate volatility **[VERIFIED FACT]** (volume share) + **[EMPIRICAL FINDING]** (SPX, 2023). Whether this still holds today, or for SPY, QQQ, NDX, ES/NQ futures options or single stocks, has not been shown **[UNVERIFIED]**; don't generalize it without newer evidence. End-of-day gamma maps include today-expiring contracts opened on earlier days, but can't see positioning opened or changed during today's session; D-003-05.
8. **MenthorQ's levels map onto real mechanisms but their formulas are unpublished**, and its public pages contradict themselves in five places. Use its levels only after your own logged test shows they beat plain price levels (D-003-05 H5-1) **[VERIFIED FACT]** / **[RESEARCH HYPOTHESIS]**; D-003-05 §9.

**Intraday**
9. **The best-supported time-of-day pattern is momentum into the close**: the first half-hour, and the rest of the day, predict the last half-hour, more so on volatile and macro-news days **[EMPIRICAL FINDING]** (Gao et al. 2018; Baltussen et al. 2021). "Afternoon reversals" and opening-range breakouts are mostly community beliefs that are untested here **[UNVERIFIED]**; D-003-06.

**Stocks and inverse ETFs**
10. **In small-cap momentum, the company is often the seller.** An effective shelf, ATM program, warrants or variable-price converts turn a spike into a financing window. Read the 8-K item numbers, exhibits and the 424B5 cover before the headline **[ESTABLISHED THEORY]** + **[VERIFIED FACT]** for the rules; D-003-02.
11. **A −2x inverse ETF is a one-day product.** Volatility drag ≈ −((L² − L)/2)·σ², so a −2x fund decays like a +3x long; the formula reproduces SQQQ's prospectus table exactly. A +50% gap in the stock wipes out a −2x fund, as the prospectuses state **[ESTABLISHED THEORY]** + **[VERIFIED FACT]**; D-003-07.
12. **Judge the thesis and the instrument separately.** A correct bearish call on the stock can still lose money in the inverse ETF through chop, a gap, a late entry that raises effective leverage, a reverse split or a fund closure **[ESTABLISHED THEORY]** + **[VERIFIED FACT]** (2026 Direxion closures, reverse splits); D-003-07 §14, D-003-09 F8.

**And one rule across everything:** nearly every "CTAs are selling" or "dealers are trapped" story is an inference, often from a bank or vendor model. The only participant-level evidence comes from regulator reports published long after the event, and those sometimes contradict the popular story (the SEC found no gamma squeeze in GameStop) **[EMPIRICAL FINDING]**; D-003-03.

---

## 5. Regime snapshot (as of 27 Nov 2026)

This will go stale. Re-check before using it. All **[VERIFIED FACT]** from D-003-01 §B0 unless noted.

| Item | Reading |
|---|---|
| Fed funds target | 3.75–4.00% (hike 16 Sep 2026; hold 28 Oct 2026, two dissents for a hike) |
| Chair | Kevin Warsh; rejects routine forward guidance |
| Sep 2026 dot medians | 2026 4.1 · 2027 4.1 · 2028 3.9 · longer run 3.2 |
| Inflation | PCE 3.6% y/y, core ~3.1% (Sep 2026, staff estimate in Oct minutes); energy is the driver |
| Geopolitics | A Middle East conflict cited by the Fed as a source of uncertainty; oil price levels **[UNVERIFIED]** |
| Treasury curve (27 Nov) | 2-year 4.69% · 10-year 4.94% · 30-year 5.33%; 10-year real 2.79% |
| Liquidity | QT ended 1 Dec 2025; reserve management purchases began 12 Dec 2025 and were set to zero by Oct 2026; ON RRP near exhausted, so a TGA rebuild drains reserves directly |
| Next FOMC | 8–9 Dec 2026, with projections |

**Regime read [PLAUSIBLE INTERPRETATION]:** a hiking Fed, energy-driven inflation, a 10-year near 5% and minimal forward guidance make data days and Fed days carry more information than in 2010–2024. Long-end Treasury auctions and refunding news are live intraday catalysts for NQ in this regime (testable: D-003-01 Part B hypotheses).

---

## 6. What is solid and what is not

| Solid (lean on it) | Not solid (check first) |
|---|---|
| Release schedules and CT times from BLS, BEA, Census, Fed, Treasury, EIA, CFTC (D-003-01) | Several survey release times (UMich, Chicago PMI, NAR, Case-Shiller), the FOMC press-conference start, European cash hours (D-003-11 §5.2) |
| First-reported figures for the case studies (BLS archives, company filings) | Consensus figures (news only, sometimes conflicting) and all market-implied expectations (none retrieved) |
| Exchange rules and specs: CME contract specs, roll date, auction mechanics, SSR, LULD, Nasdaq halt codes | Some rule details: circuit-breaker halt length (two official sources differ), NYSE halt codes, 10-Q deadlines (D-003-11 §3, §5.2) |
| Inverse ETF prospectus terms for TSLS, AAPD, TSLQ, NVD, SQQQ, SH, TSLZ, SOXS | Prospectuses for NVDQ, NVDS, AMZD, MSFD, PSQ, SPXS, TZA; swap counterparties for most single-stock funds |
| Greeks and hedging direction; futures fair value | Any estimate of dealer positioning, GEX, "walls", charm/vanna flow size |
| Peer-reviewed direction of effects (intraday momentum, PEAD, SEO declines, index-inclusion shrinkage) | Their magnitudes, and whether any of them transfers to intraday NQ or small-cap momentum (all **[RESEARCH HYPOTHESIS]**) |

---

## 7. Where to start

1. **Today:** D-003-10 lesson #1, L0.1 "What kind of claim is this?" (12 minutes), then #2, L0.2 on first prints and the five numbers around every release.
2. **Next release morning:** run the D-003-09 F1 template (economic release interpretation) alongside the D-003-01 card for that release. Write the falsifier before 7:30 a.m. CT.
3. **Before your next inverse ETF trade:** the D-003-07 §14 pre-trade checklist.
4. **First research project:** pick one hypothesis from the "feasible first" list in D-003-11 §4. Replicating intraday momentum on NQ (D-003-06 H6-11/H6-15) uses only data D-002 shows you already have.
5. **When budgets allow:** the verification pass in D-003-11 §5.4, starting with NYSE Rule 7.12 and CME rulebook chapters, then 1-minute bars for the 18 case dates from your own feeds.

---

## Key takeaways

- Markets trade the surprise against what was priced, routed mostly through rate expectations, with the regime setting the sign and positioning setting the size.
- First prints, components and revisions can matter more than the headline **[PLAUSIBLE INTERPRETATION]** (drawn from examples, not a measured frequency); 2025–26 data quality needs extra care.
- The current Fed regime (hiking, minimal forward guidance, 10-year near 5%) makes scheduled events more informative than the 2010s playbook assumes.
- Options greeks are maths; dealer positioning and vendor levels are model outputs until your own test says otherwise.
- Momentum into the close has the strongest intraday evidence; most other time-of-day folklore is untested.
- In small-cap momentum, check dilution capacity before believing the move; in inverse ETFs, check the instrument separately from the thesis.
- Every historical reaction here is daily or news-sourced; verify intraday timing against your own minute data before building rules on it.
- All hypotheses are untested. None is an edge.

## Sources

This file summarises D-003-01 to D-003-11; every factual claim here is sourced in the file it points to. Key primary sources behind the regime snapshot (accessed 2026-11-29):
- https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm — Sep 2026 FOMC statement.
- https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm — Oct 2026 FOMC statement and dissents.
- https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf — Oct 2026 press conference transcript (forward guidance quote).
- https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm — Sep 2026 SEP medians.
- https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm — Oct 2026 minutes (PCE estimate, energy, RMPs).
- https://www.federalreserve.gov/releases/h41/current/ — H.4.1 balance sheet, 27 Nov 2026.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611 — Treasury par yield curve, Nov 2026.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202611 — Treasury real yield curve, Nov 2026.
- https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm — FOMC calendar.
- https://www.bls.gov/news.release/archives/prebmk_09092025.htm — preliminary benchmark revision (Mar 2025).
- https://www.bls.gov/news.release/archives/empsit_08012025.htm — Jul 2025 jobs report with revisions.

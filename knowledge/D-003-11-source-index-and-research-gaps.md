# D-003-11 — Source Index and Research Gaps

**What this file covers / how to use it.** This is the audit file for the D-003 knowledge base. It holds:
- the completeness audit (every requirement in the D-003 brief checked against the file that answers it);
- the source-quality audit (how much of each file rests on primary sources, and where it is weak);
- the open conflicts between sources that were found and not settled;
- the research gaps, ranked by how much they matter to your trading;
- a register of every research hypothesis in D-003;
- the full source index: every URL cited in D-003-01 to D-003-10, grouped by source class, with the files that cite it.

Use it before you rely on a D-003 claim for a decision: check whether the claim sits in a gap or a conflict listed here. Use §5 as the to-do list for a later verification pass.

**Evidence labels** (the same as every D-003 file): **[VERIFIED FACT]** checked against a primary or official page · **[EMPIRICAL FINDING]** result of a cited study or dataset · **[ESTABLISHED THEORY]** textbook mechanism or identity · **[MODEL ASSUMPTION]** assumption built into a model or vendor tool · **[PLAUSIBLE INTERPRETATION]** reasoned, not tested · **[UNVERIFIED]** not confirmed · **[RESEARCH HYPOTHESIS]** a testable claim, never an edge.

**How the research was done.** All sources are public and were read on 2026-11-29 with web search and page fetches. No brokerage account, trading tool, MooMoo, TradingView, Schwab or MenthorQ account was queried, nothing was installed, configured or bought, and no restricted dataset was collected. D-001 and D-002 were not modified (D-002 was read for context on your data sources).

**The limit that shaped this research.** The shared web-search budget (200 searches) and then the page-fetch budget (about 400 per hour) ran out partway through drafting. Every claim the drafts could not check was labelled **[UNVERIFIED]** or left out; nothing was filled in from memory as a fact. That is why the gap list in §5 is long. Most gaps are "not yet checked", not "checked and found absent".

---

## 1. Completeness audit against the brief

Status key: **Complete** = every listed item is covered with sources and labels. **Complete, with gaps** = every item is covered, but some facts or examples inside it are UNVERIFIED (listed in §5). **Partial** = an item the brief asked for is missing or thin.

| Brief section | Requirement | Where | Status | Notes |
|---|---|---|---|---|
| §3 Macro inventory | Inflation, labor, growth groups | 01 Part A | Complete, with gaps | All listed releases, plus Challenger, NFIB, productivity/ULC, factory orders, trade balance, personal income/spending, ECI, Atlanta Fed wage tracker, NY Fed SCE, breakevens. |
| §3 Macro inventory | Monetary policy, liquidity, Treasury, unscheduled | 01 Part B | Complete, with gaps | All listed items, plus Beige Book, SLOOS, SRF/discount window, foreign central banks, COT, Treasury FX report, sovereign ratings, Jackson Hole, Humphrey-Hawkins, elections, EIA reports, debt ceiling. |
| §3 | Discover catalysts not listed | 01 A4 minor table, B4 | Complete | See the extras above. |
| §4 | 18-item explanation for every major catalyst | 01 A2–A4 (13 major), B3 (14 major) | Complete, with gaps | Same numbered structure for each. Item 18 (timestamped historical example): first-reported figures are verified for most; the market reaction is often from secondary news at daily resolution, and several examples are UNVERIFIED (see §5.1). |
| §4 | Consensus vs market-implied vs model vs first print vs revisions | 01 A1 | Complete | Includes ALFRED vintages, benchmark and seasonal revisions, birth-death model, nowcasts. |
| §4 | Regimes, positioning, opposite reactions | 01 A1, B5; 08 | Complete | |
| §5 | All 25 stock catalyst types, 8 questions each | 02 | Complete, with gaps | Plus index changes, spin-offs, dividends, lock-ups, IPOs, uplisting/delisting, going-concern, Reg SHO threshold list. Some rule details UNVERIFIED (§5.2). |
| §5 | Catalyst evaluation checklist, no scores | 02 | Complete | |
| §6 | 15 participants, 6 questions each, observability | 03 | Complete, with gaps | Summary table, data-lag toolkit, attribution cases. Rule 605/606 contents UNVERIFIED. |
| §7 | Intermarket mechanisms and investigation items | 04 | Complete, with gaps | Several trade-relevant measurements UNVERIFIED (2022 stock–bond flip size, gold–real yield breakdown, Russell floating-rate share). |
| §7 | Cross-market observation frameworks | 04, 09 (F6) | Complete | |
| §8 | Greeks, OI, dealer hedging, gamma regimes, expiry, 0DTE, futures options, GEX, walls, vol–liquidity | 05 | Complete, with gaps | |
| §8 | Limits of estimating dealer positioning | 05 | Complete | |
| §8 | Maths vs model assumptions | 05 | Complete | |
| §8 | MenthorQ concepts without invented formulas | 05 §9 | Complete | Only publicly documented concepts; all computation methods UNVERIFIED; five internal inconsistencies in MenthorQ's own pages listed. |
| §9 | 15 intraday behaviours, evidence vs belief, hypotheses | 06 | Complete, with gaps | European hours and several classic papers only verified at citation level. 26 hypotheses. |
| §10 | Inverse ETF mechanics, prospectuses, thesis vs instrument | 07 | Complete, with gaps | 8 funds from primary documents; 7 other funds' prospectuses unread; no spread data. |
| §11 | ≥15 case studies, 7 required types, full reconstruction | 08 | Complete, with gaps | 18 cases with a coverage matrix. No single-stock inverse ETF case and no 0DTE/opex case could be documented to standard. Intraday magnitudes UNVERIFIED in several cases (§5.1). |
| §12 | 10 frameworks with inputs, steps, sources, uncertainty, output | 09 | Complete | Each has a real worked example; no skills created or registered. |
| §13 | Curriculum: 10–20 min lessons, checks, spaced repetition, reviews, platform exercises, quant links | 10 | Complete | Built only from D-003/D-002 content. |
| §14 | Prioritised sources, direct URLs, labels, causation vs correlation | all | Complete, with gaps | See §2 for primary-source shares. |
| §15 | 12 separate self-contained files | 00–11 | Complete | |
| §16 | Constraints | all | Complete | No trading tools, installs, purchases or file changes outside D-003. |
| §16 | Completeness and source-quality audit | this file | Complete | |

**Net:** every section the brief asked for is present. Nothing is missing outright. The weakness is evidence depth inside sections, not coverage.

---

## 2. Source-quality audit

Counts are distinct URLs in each file's Sources section, classified by domain. "Primary" means government, central bank, regulator, exchange, index provider, fund issuer, company IR, or the publisher of the statistic (FRED counts as primary data). Figures are approximate.

| File | URLs | Primary share | Main strengths | Main weaknesses |
|---|---|---|---|---|
| 01 Macro | ~140 | ≈79% | BLS, BEA, Census, Fed, NY Fed, Treasury, EIA and CFTC pages; first-reported release texts | Historical equity reactions are from secondary news; no minute-level futures timestamps; several release times unverified |
| 02 Stock catalysts | ~48 | ≈50% (plus ~20 academic) | SEC, FINRA, CFR rule text, Nasdaq/NYSE rules; classic event studies | Many studies read via abstract or summary; research on ATMs, convert-arb pressure, rumours, biotech events not found; some rule details unverified |
| 03 Participants | ~39 | ≈64% | Regulator account-level reports (CFTC-SEC Flash Crash, SEC GameStop); CFTC, FINRA, ICI, Fed Z.1 | Rule 605/606 described from prior knowledge; BIS Bulletin 90 summary only; AQR and bank flow material is interested-party |
| 04 Intermarket | ~27 | ≈44% | Peer-reviewed anchors (Campbell-Sunderam-Viceira, Bernanke-Kuttner, Kilian-Park) | Most trade-relevant measurements unverified; fewest sources for a broad topic |
| 05 Options/futures | ~47 | ≈60% | Current CME and Cboe specs and FAQs; textbook maths | Heavy use of vendor pages for GEX concepts; several papers only via abstracts; OI timing not from OCC |
| 06 Intraday | ~36 | ≈56% | NYSE and Nasdaq auction documents, CME, Cboe, NDX methodology | Classic papers cited at citation level; no closing-auction volume share; European hours unverified |
| 07 Inverse ETFs | ~49 | ≈78% | Dated prospectuses, issuer holdings pages, SEC/FINRA releases, 8-Ks, Nasdaq notices | 7 prospectuses unread; swap counterparties unknown for single-stock funds; no spread history |
| 08 Cases | ~70 | ≈71% | First-reported BLS and company figures; FRED daily closes for every % change | Intraday reactions and most consensus figures secondary; no market-implied expectations; several primary documents unread |
| 09 Frameworks | ~34 | ≈41% | Vendor-independent templates; clear source tiers | Worked examples lean on news and live blogs; fine for a method file, not citable as data |
| 10 Curriculum | internal | n/a | Built from 01–09 and D-002 | Inherits every gap above |

**Top five source-quality weaknesses across D-003**
1. **Price reactions are secondary and daily.** Nearly every historical reaction (01, 08, 09) comes from news reports or FRED daily closes. No file verified a minute-level ES or NQ timestamp, so every "release → move" sequence inside a session is **[UNVERIFIED]**.
2. **Expectations data are missing.** Economist consensus comes only from news reports, which sometimes disagree (U2 below). Market-implied pricing (FedWatch, fed funds or SOFR futures) was not retrieved for any case, so no surprise is measured against an archived expectation.
3. **Research read at abstract level.** Many studies were read as abstracts, citation pages or second-hand summaries (02, 04, 05, 06). Their direction is reported; their magnitudes are mostly not.
4. **Primary documents left unread** when the budgets ran out: NYSE Rule 7.12 text, BoJ 31 Jul 2024 and Fitch 1 Aug 2023 statements, several fund prospectuses and swap counterparty lists, the current S&P DJI methodology, European exchange hours.
5. **Vendor and interested-party sources carry mechanism claims.** GEX and "walls" (MenthorQ, SqueezeMetrics) and vol-target or risk-parity flow views (AQR, bank estimates) are labelled correctly, but nothing independent validates them.

**What the audit changed.** A cross-file audit made 37 small edits before delivery. The main ones:
- one Treasury par value now used for the 10-year on 10 Nov 2022 (4.12% → 3.82%, −30 bp), with news snapshots labelled as such;
- XIV dates aligned to Nasdaq's notice (halt after the close on 15 Feb 2018, payment 21 Feb);
- two unsourced figures removed from 01;
- AQR views relabelled as PLAUSIBLE INTERPRETATION because AQR is an interested party;
- broken section cross-references fixed and about 12 new cross-references added;
- one duplicated rule list (Rule 10b-18) cut back to a pointer.

---

## 3. Open conflicts between sources

These were found and not settled. Where a D-003 file uses one of these facts, it shows both values or labels the fact **[UNVERIFIED]**.

| # | Item | Values found | What would settle it |
|---|---|---|---|
| U1 | Market-wide circuit-breaker halt length | Investor.gov: 15 minutes (cash market). CME FAQ: index futures resume 10 minutes after the halt starts | Read NYSE Rule 7.12 and CME Rule 589 text |
| U2 | Nov 10 2022 CPI y/y consensus | NBC 7.9% vs AP/Fortune 8.0% | An archived consensus source |
| U3 | FOMC press-conference start | 1:30 p.m. CT by convention; the Fed calendar gives no times | Transcript or video timestamps |
| U4 | ES contract listing cycle | CME specs page "21 consecutive quarters" vs CME options FAQ "nine consecutive quarters and 3 additional December months" | CME rulebook chapter 358 |
| U5 | NQ price-limit wording | Differs from the S&P page wording | CME rulebook chapter 359 |
| U6 | MenthorQ futures pause window | 6–10 p.m. vs 6–11 p.m. ET on MenthorQ's own pages | Ask MenthorQ support |
| U7 | Futures roll convention | "~8 days before expiry (second Thursday)" community rule vs CME's current "Monday prior to the third Friday" | Treated as settled in favour of CME's current page; the older rule is UNVERIFIED as current guidance |
| U8 | Label for Sept 2019 repo-spike facts | VERIFIED FACT in 01, EMPIRICAL FINDING in 08 | Values match; only the label differs. Standard here: facts stated in a Fed staff note are VERIFIED FACT; the note's analysis is EMPIRICAL FINDING |
| U9 | S&P 500 on 5 Feb 2018 | −4.2% per a BIS box; not cross-checked | FRED SP500 close |
| U10 | Sahm rule on 2 Aug 2024 | 01: "triggered" as reported by Kiplinger; 08: calculation not verified | Compute from ALFRED UNRATE vintage |
| U11 | 10-year real yield snapshot | 2.73% (FRED DFII10, 25 Nov 2026) in 04 vs 2.79% (Treasury real par, 27 Nov 2026) in 01 | Not a contradiction: different series and dates. Don't compare them directly |
| U12 | Item 703 buyback table fields | Detailed in 02, UNVERIFIED in 03 | Read Regulation S-K Item 703 |
| U13 | 2010 Flash Crash time zone | 08 reads the CFTC-SEC report times as ET | The report's own time-zone statement |
| U14 | Nov 10 2022 10-year close | Settled: Treasury par 3.82%; news snapshots kept and labelled | — |

---

## 4. Hypothesis register

Every **[RESEARCH HYPOTHESIS]** in D-003 is a testable claim. None has been tested, none is an edge, and none carries a probability. Each one names the data it needs and what would falsify it in its home section.

| File | IDs | Count | Home section | Theme |
|---|---|---|---|---|
| 01 Part A | H1–H6 | 6 | §A6 | CPI vs retail-sales NQ/ES sensitivity, revision-adjusted NFP surprise, regime-dependent sign, nowcast vs consensus surprise, pre-release drift, data-quality discount |
| 01 Part B | H-B1–H-B7 | 7 | inline in §B3 and §B5 | Auctions, refunding, liquidity plumbing, FOMC communication |
| 02 | 1–10 | 10 | §17 | Shelf-effective spikes, offering-price magnet, definitive vs non-binding PRs, halt reopens, SSR, warrant strikes, CRL second leg, 10b5-1 filter, post-reverse-split dilution, intraday PEAD |
| 03 | H3-1–H3-6 | 6 | §6 | Attention reversal, month-end rebalancing, TFF trend-following, spread and breakout failure, short-volume ratio, vol-target lag |
| 04 | H4-1–H4-8 | 8 | §14 | Real vs breakeven yield moves, IWM/QQQ and 2-year, gold–real yield, oil vs credit, ES–ZN correlation, EBP sector signal, megacap earnings days, credit confirmation |
| 05 | H5-1–H5-6 | 6 | §12 | Options levels vs plain levels, gamma regime and last-30-minute momentum, post-opex volatility, weekly exercise into futures, pinning, range per volume vs VIX |
| 06 | H6-1–H6-26 | 26 | §5 | Overnight, Europe, pre-market, FOMC drift, release days, SOQ, ORB, intraday momentum, midday, close, opex, rebalances, month-end, quarter-end, roll |
| 07 | H1–H4 | 4 | §14.6 | Variance drag on TSLQ, TSLQ vs TSLZ tracking, late-entry leverage, spread widening |
| 08 | one per case | 18 | each case, item 10 | One per case study |
| 09 | — | — | §0.6 | Rule: hypotheses go in a log and are never presented as edges |

**Feasible first with data you already have (per D-002).** These need only intraday futures or ETF bars plus official release calendars:
1. D-003-06 H6-11 and H6-15: replicate intraday momentum (Gao et al.; Baltussen et al.) on NQ.
2. D-003-01 H2: revision-adjusted NFP surprise vs headline surprise for 2-year yield moves.
3. D-003-06 H6-7: pre-FOMC drift in 2019–2026.
4. D-003-05 H5-1: do options-derived levels add information beyond plain price levels (needs logging levels going forward, since historical vendor levels can't be verified).
5. D-003-07 H1: variance drag on a −2x single-stock fund over 5-day windows (needs issuer NAV history).

---

## 5. Research gaps, ranked by how much they matter to your trading

Each file has its own "Incomplete / research gaps" section with the full detail. This is the ranked roll-up.

### 5.1 High impact: affects how you read live events
- **No minute-level reaction data anywhere.** Every intraday sequence in 01, 08 and 09 is UNVERIFIED. Fix: pull 1-minute NQ/ES bars for the 18 case dates from your own feeds and re-check each "first 15 minutes" claim (this is a data task, not a web task).
- **No archived consensus or market-implied expectations.** Fix: one archived consensus source, plus CME FedWatch history for FOMC cases.
- **Historical reaction examples with figures or moves unverified** (01): PPI 14 Aug 2025; PCE 20 Dec 2024; NFP 10 Jan 2025; JOLTS 4 Sep 2024; claims 8 Aug 2024; ADP 6 Jul 2023; Q1 2025 advance GDP; ISM manufacturing 3 Sep 2024; ISM services 7 Jan 2025; retail sales 15 Aug 2024; and in Part B the 16 Sep and 28 Oct 2026 decisions, 18 Dec 2024 equities, Jackson Hole 2022 equities, the 3 Mar 2020 cut and 4 Apr 2025.
- **Case-study gaps** (08): Russell 2000 move on 11 Jul 2024; Nikkei and intraday VIX on 5 Aug 2024; NVDA's own move after 28 Aug 2024 and on 27 Jan 2025; KRE in March 2023; the exact times of the 2 and 9 Apr 2025 tariff announcements; futures reaction to the Fitch downgrade.
- **Missing case types** (08): no single-stock inverse ETF case and no 0DTE/opex case.

### 5.2 Medium impact: rule and timing details
- **Release times not confirmed from the publisher:** UMich, Chicago PMI, Richmond and KC Fed surveys, NAR existing and pending home sales, Case-Shiller, FHFA, NFIB, Challenger, FOMC press conference, Beige Book, SLOOS, foreign central bank decisions, European cash open and close.
- **Stock-catalyst rule details** (02): 10-Q/10-K deadlines and Form 12b-25; going-concern wording; Wells process; SEC suspension length; spin-off when-issued trading; ex-date under T+1; LULD bands at the open; NYSE halt codes; quote-only period before a reopen; bankruptcy delisting; what daily short-sale volume files count; borrow-fee data (vendor-only).
- **Inverse ETF documents** (07): prospectuses for NVDQ, NVDS, AMZD, MSFD, PSQ, SPXS and TZA; swap counterparties for TSLQ, TSLS, NVD, TSLZ and SOXS; spread and premium history; the Dec 2025 SEC staff letters on funds above 2x; full Rule 18f-4 conditions.
- **Futures and options rule text:** NYSE Rule 7.12, CME Rules 358/359, OCC open-interest publication time.

### 5.3 Lower impact: depth of evidence
- **Intermarket measurements** (04): size of the 2022 stock–bond correlation flip; post-2022 gold–real-yield relationship; Russell 2000 floating-rate debt share; S&P 500 foreign revenue share; DXY weights; Nasdaq-100 July 2023 special rebalance details.
- **Research not read beyond the citation or abstract:** Admati & Pfleiderer 1988; Wood, McInish & Ord 1985; Ariel 1987; Shleifer 1986; Lakonishok & Smidt 1988; Cliff, Cooper & Gulen; Zarattini & Aziz 2023; later pre-FOMC drift papers; Ni, Pearson & Poteshman 2005 (findings second-hand); Bernard & Thomas 1989 magnitudes; Andrade, Mitchell & Stafford figures (via a course reading); Kuttner 2001.
- **Research not found:** ATM offering studies; convertible-arbitrage price pressure; rumour studies; price-target studies; biotech AdCom and PDUFA event studies; peer-reviewed tests of business-cycle sector rotation, breadth divergences and "credit leads equities"; empirical size of charm and vanna flows; roll-week behaviour; European-session influence on US futures.
- **Term premium values** (ACM, Kim-Wright) were not retrieved; only methods.
- **Curriculum** (10): 2027 CPI, NFP, PPI and PCE dates are not in D-003, so its calendar overlay says to check the BLS and BEA schedules; the +1/+3/+7/+21 review intervals are a design choice, not sourced from learning-science research; platform exercises are worded generically because menu paths and symbols were not verified.

### 5.4 Recommended verification pass (when budgets reset)
In this order, because each step unlocks the most downstream claims:
1. NYSE Rule 7.12, CME Rules 358/359 and the OCC OI timing page (settles U1, U4, U5).
2. Publisher pages for the unconfirmed release times in §5.2.
3. The seven unread inverse ETF prospectuses and their schedules of investments.
4. ALFRED vintages for the §5.1 macro examples, then 1-minute bars from your own data for reaction timing.
5. Full texts of the abstract-only papers that underpin 05 and 06 (Baltussen et al., Gao et al., Ni et al., Lucca & Moench and its follow-ups).

---

## Key takeaways

- Every section of the brief is covered; the weakness is evidence depth inside sections, not missing coverage (§1).
- Primary-source share ranges from about 79% (macro, inverse ETFs) down to about 41–44% (frameworks, intermarket) (§2).
- The single biggest gap: no historical reaction was checked against minute-level ES or NQ data, and no market-implied expectations were retrieved (§2, §5.1).
- Fourteen source conflicts are listed with what would settle each; one is resolved (§3).
- About 90 research hypotheses exist across the files; none is tested, and five are feasible first with data you already have (§4).
- A focused verification pass of roughly five steps would clear most medium-impact gaps (§5.4).

## Sources (6. Source index)

Every URL cited in D-003-01 to D-003-10, deduplicated and grouped by source class, with the files that cite it. The class is assigned by domain, so a few entries may sit in a neighbouring class (for example, a company IR page under "Other"). Each URL's description and access date are in the citing file's Sources section; all were accessed on 2026-11-29. Entries marked "search result only" in the citing file were seen in a search result, not read in full.

| Source class | Unique URLs |
|---|---|
| Official statistical agencies & central banks | 158 |
| Regulators & rule texts | 66 |
| Exchanges & clearing | 51 |
| Fund issuers & index providers | 24 |
| Academic & research | 72 |
| Survey, data & rating publishers | 10 |
| Company investor relations | 3 |
| Vendors (commercial) | 10 |
| News & secondary | 46 |
| Other | 0 |
| **Total** | **440** |

### Official statistical agencies & central banks (158)

- <https://alfred.stlouisfed.org/> — cited in D-003-01
- <https://alfred.stlouisfed.org/series?seid=ICSA> — cited in D-003-01
- <https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32000L0084> — cited in D-003-06
- <https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm> — cited in D-003-00, D-003-01
- <https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm> — cited in D-003-00, D-003-01
- <https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm> — cited in D-003-00, D-003-01
- <https://fiscal.treasury.gov/reports-statements/dts/index.html> — cited in D-003-01
- <https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/> — cited in D-003-01
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS&cosd=2024-07-01&coed=2024-08-16> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2018-01-31&coed=2020-03-17> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2023-03-01&coed=2023-03-31> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2023-07-28&coed=2023-11-08> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2025-03-31&coed=2025-04-15> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2022-06-08&coed=2022-11-11> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2023-03-01&coed=2023-03-24> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2024-07-01&coed=2024-08-16> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DJIA&cosd=2025-01-21&coed=2025-04-15> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS&cosd=2025-03-31&coed=2025-04-15> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2023-03-01&coed=2023-03-31> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2024-07-01&coed=2024-09-06> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2025-01-21&coed=2025-04-15> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2019-09-12&coed=2019-09-20> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2023-03-01&coed=2023-03-31> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2023-07-28&coed=2023-11-08> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2024-07-01&coed=2024-09-06> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2025-01-21&coed=2025-04-15> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=2018-01-26&coed=2018-02-09> — cited in D-003-08
- <https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=2024-07-29&coed=2024-08-16> — cited in D-003-08
- <https://fred.stlouisfed.org/series/BAMLH0A0HYM2> — cited in D-003-04, D-003-10
- <https://fred.stlouisfed.org/series/DFII10> — cited in D-003-04, D-003-10
- <https://fred.stlouisfed.org/series/DTWEXBGS> — cited in D-003-04, D-003-10
- <https://fred.stlouisfed.org/series/T10YIE> — cited in D-003-01, D-003-04, D-003-10
- <https://home.treasury.gov/news/press-releases/jy1337> — cited in D-003-01
- <https://home.treasury.gov/news/press-releases/jy1662> — cited in D-003-01, D-003-08
- <https://home.treasury.gov/news/press-releases/jy1671> — cited in D-003-01, D-003-08
- <https://home.treasury.gov/news/press-releases/jy1864> — cited in D-003-01, D-003-08
- <https://home.treasury.gov/news/press-releases/sb0675/> — cited in D-003-01
- <https://home.treasury.gov/news/press-releases/sb0678> — cited in D-003-01
- <https://home.treasury.gov/news/press-releases/sb0680> — cited in D-003-01
- <https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/cash-and-debt-forecasting/> — cited in D-003-01
- <https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding/quarterly-refunding-archives> — cited in D-003-08
- <https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding/quarterly-refunding-archives/official-remarks-on-quarterly-refunding-by-calendar-year> — cited in D-003-08
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202611> — cited in D-003-00, D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211> — cited in D-003-01, D-003-08, D-003-09
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202303> — cited in D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202307> — cited in D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202308> — cited in D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202412> — cited in D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202504> — cited in D-003-01
- <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611> — cited in D-003-00, D-003-01
- <https://home.treasury.gov/system/files/221/TBACRecommendedFinancingTableByRefundingQuarter-11042026.pdf> — cited in D-003-01
- <https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf> — cited in D-003-01, D-003-10
- <https://ir.eia.gov/ngs/schedule.html> — cited in D-003-01
- <https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html> — cited in D-003-06, D-003-09
- <https://libertystreeteconomics.newyorkfed.org/2023/09/reintroducing-the-new-york-fed-staff-nowcast> — cited in D-003-01
- <https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/> — cited in D-003-01
- <https://treasurydirect.gov/instit/annceresult/press/preanre/2026/A_20260108_1.pdf> — cited in D-003-01
- <https://treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20260512_3.pdf> — cited in D-003-01
- <https://www.atlantafed.org/chcs/wage-growth-tracker> — cited in D-003-01
- <https://www.atlantafed.org/cqer/research/gdpnow> — cited in D-003-01, D-003-10
- <https://www.bea.gov/data/personal-consumption-expenditures-price-index> — cited in D-003-01
- <https://www.bea.gov/help/faq/555> — cited in D-003-01
- <https://www.bea.gov/news/2022/gross-domestic-product-first-quarter-2022-advance-estimate> — cited in D-003-01
- <https://www.bea.gov/news/2024/personal-income-and-outlays-november-2024> — cited in D-003-01
- <https://www.bea.gov/news/schedule> — cited in D-003-01, D-003-10
- <https://www.bis.org/publ/bisbull90.htm> — cited in D-003-03, D-003-08
- <https://www.bis.org/publ/bisbull90.pdf> — cited in D-003-08
- <https://www.bis.org/publ/qtrpdf/r_qt1803t.htm> — cited in D-003-03, D-003-04
- <https://www.bis.org/publ/qtrpdf/r_qt2303.htm> — cited in D-003-05
- <https://www.bis.org/publ/qtrpdf/r_qt2303a.htm> — cited in D-003-05
- <https://www.bis.org/publ/qtrpdf/r_qt2403x.htm> — cited in D-003-05
- <https://www.bls.gov/cpi/factsheets/approximating-missing-data.htm> — cited in D-003-01
- <https://www.bls.gov/eci/> — cited in D-003-01
- <https://www.bls.gov/news.release/archives/cpi_06102022.htm> — cited in D-003-01, D-003-08
- <https://www.bls.gov/news.release/archives/cpi_07112024.htm> — cited in D-003-08, D-003-09
- <https://www.bls.gov/news.release/archives/cpi_09132022.htm> — cited in D-003-01, D-003-08, D-003-10
- <https://www.bls.gov/news.release/archives/cpi_11102022.htm> — cited in D-003-01, D-003-08, D-003-09
- <https://www.bls.gov/news.release/archives/empsit_01102025.htm> — cited in D-003-01
- <https://www.bls.gov/news.release/archives/empsit_02022018.htm> — cited in D-003-08
- <https://www.bls.gov/news.release/archives/empsit_08012025.htm> — cited in D-003-00, D-003-01, D-003-10
- <https://www.bls.gov/news.release/archives/empsit_08022024.htm> — cited in D-003-01, D-003-08
- <https://www.bls.gov/news.release/archives/empsit_08022024.pdf> — cited in D-003-09
- <https://www.bls.gov/news.release/archives/empsit_11032023.htm> — cited in D-003-08
- <https://www.bls.gov/news.release/archives/jolts_09042024.htm> — cited in D-003-01
- <https://www.bls.gov/news.release/archives/ppi_08142025.htm> — cited in D-003-01
- <https://www.bls.gov/news.release/archives/prebmk_09092025.htm> — cited in D-003-00, D-003-01
- <https://www.bls.gov/news.release/cpi.nr0.htm> — cited in D-003-01
- <https://www.bls.gov/news.release/empsit.nr0.htm> — cited in D-003-01
- <https://www.bls.gov/news.release/prebmk.nr0.htm> — cited in D-003-01
- <https://www.bls.gov/schedule/2026/12_sched.htm> — cited in D-003-01, D-003-10
- <https://www.bls.gov/schedule/news_release/> — cited in D-003-01
- <https://www.bls.gov/web/empsit/cesbd.htm> — cited in D-003-01
- <https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240731a.pdf> — cited in D-003-08
- <https://www.census.gov/economic-indicators/calendar-listview.html> — cited in D-003-01
- <https://www.census.gov/manufacturing/m3/adv/pdf/durgd.pdf> — cited in D-003-01
- <https://www.census.gov/retail/index.html> — cited in D-003-01
- <https://www.census.gov/retail/marts/www/marts_current.pdf> — cited in D-003-01
- <https://www.chicagofed.org/publications/chicago-fed-letter/2021/464> — cited in D-003-04
- <https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting> — cited in D-003-01, D-003-10
- <https://www.dallasfed.org/research/surveys/tmos> — cited in D-003-01
- <https://www.dol.gov/ui/data.pdf> — cited in D-003-01
- <https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html> — cited in D-003-01
- <https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.en.html> — cited in D-003-03
- <https://www.eia.gov/petroleum/supply/weekly/schedule.php> — cited in D-003-01
- <https://www.federalreserve.gov/data/sloos.htm> — cited in D-003-01
- <https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm> — cited in D-003-01
- <https://www.federalreserve.gov/econres/feds/are-concerns-about-leveraged-etfs-overblown.htm> — cited in D-003-07
- <https://www.federalreserve.gov/econres/feds/is-the-intrinsic-value-of-macroeconomic-news-announcements-related-to-their-asset-price-impact.htm> — cited in D-003-01
- <https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/econresdata/feds/2015/files/2015046r1pap.pdf> — cited in D-003-01
- <https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html> — cited in D-003-04
- <https://www.federalreserve.gov/faqs/economy_14400.htm> — cited in D-003-01
- <https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20260617.pdf> — cited in D-003-01
- <https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf> — cited in D-003-00, D-003-01
- <https://www.federalreserve.gov/mediacenter/files/fomcpresconf20181219.pdf> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/monetarypolicy/beige-book-default.htm> — cited in D-003-01
- <https://www.federalreserve.gov/monetarypolicy/files/FOMC_ExtCommunicationParticipants.pdf> — cited in D-003-01
- <https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm> — cited in D-003-00, D-003-01, D-003-06, D-003-10
- <https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm> — cited in D-003-01
- <https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20241218.htm> — cited in D-003-01, D-003-09
- <https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm> — cited in D-003-00, D-003-01
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm> — cited in D-003-08
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20241218a.htm> — cited in D-003-09
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20250409a.htm> — cited in D-003-01
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm> — cited in D-003-01
- <https://www.federalreserve.gov/newsevents/pressreleases/monetary20251210a.htm> — cited in D-003-01
- <https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf> — cited in D-003-01
- <https://www.federalreserve.gov/newsevents/speech/powell20220826a.htm> — cited in D-003-01, D-003-08
- <https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf> — cited in D-003-08
- <https://www.federalreserve.gov/pubs/feds/2013/201348/> — cited in D-003-07
- <https://www.federalreserve.gov/releases/g17/> — cited in D-003-01
- <https://www.federalreserve.gov/releases/h10/weights/> — cited in D-003-04
- <https://www.federalreserve.gov/releases/h41/> — cited in D-003-01
- <https://www.federalreserve.gov/releases/h41/current/> — cited in D-003-00, D-003-01
- <https://www.federalreserve.gov/releases/z1/20250911/html/introductory_text.htm> — cited in D-003-03
- <https://www.govinfo.gov/content/pkg/FR-2025-01-23/html/2025-01621.htm> — cited in D-003-02
- <https://www.govinfo.gov/content/pkg/FR-2025-09-08/html/2025-17106.htm> — cited in D-003-02
- <https://www.kansascityfed.org/surveys/manufacturing-survey/> — cited in D-003-01
- <https://www.newyorkfed.org/markets/desk-operations/reverse-repo> — cited in D-003-01
- <https://www.newyorkfed.org/markets/opolicy/operating_policy_190917> — cited in D-003-08
- <https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a> — cited in D-003-01
- <https://www.newyorkfed.org/markets/repo-agreement-ops-faq> — cited in D-003-01
- <https://www.newyorkfed.org/markets/reserve-management-reinvestment-purchases-faq> — cited in D-003-01
- <https://www.newyorkfed.org/markets/rrp_faq> — cited in D-003-01
- <https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.pdf> — cited in D-003-06
- <https://www.newyorkfed.org/microeconomics/sce> — cited in D-003-01
- <https://www.newyorkfed.org/research/data_indicators/term-premia-tabs> — cited in D-003-01
- <https://www.newyorkfed.org/research/policy/nowcast> — cited in D-003-01
- <https://www.newyorkfed.org/research/staff_reports/sr512.html> — cited in D-003-06
- <https://www.newyorkfed.org/survey/empire/empiresurvey_overview> — cited in D-003-01
- <https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst> — cited in D-003-06
- <https://www.philadelphiafed.org/surveys-and-data/regional-economic-analysis/manufacturing-business-outlook-survey> — cited in D-003-01
- <https://www.richmondfed.org/region_communities/regional_data_analysis/surveys/manufacturing> — cited in D-003-01
- <https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/SPL_20260423_1.pdf> — cited in D-003-01
- <https://www.whitehouse.gov/fact-sheets/2025/04/fact-sheet-president-donald-j-trump-declares-national-emergency-to-increase-our-competitive-edge-protect-our-sovereignty-and-strengthen-our-national-and-economic-security/> — cited in D-003-08

### Regulators & rule texts (66)

- <https://SEC.GOV/files/marketevents-report.pdf> — cited in D-003-03
- <https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf> — cited in D-003-03
- <https://fda.gov/media/151712/download> — cited in D-003-02
- <https://finra.org/rules-guidance/notices/09-53> — cited in D-003-07
- <https://open.fda.gov/apis/transparency/completeresponseletters> — cited in D-003-02
- <https://sec.gov/Archives/edgar/data/1415311/000119312518059052/d503117d8k.htm> — cited in D-003-07
- <https://sec.gov/files/ic-35308-fact-sheet.pdf> — cited in D-003-03
- <https://sec.gov/investor/pubs/regsho.htm> — cited in D-003-02, D-003-03
- <https://sec.gov/newsroom/whats-new/further-announcement-regarding-share-repurchase-disclosure-modernization-rule> — cited in D-003-03
- <https://www.Fda.gov/advisory-committees/advisory-committee-calendar> — cited in D-003-02
- <https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm> — cited in D-003-01
- <https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm> — cited in D-003-03
- <https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_flashcrash0314.pdf> — cited in D-003-03, D-003-08
- <https://www.fda.gov/consumers/consumer-updates/advisory-committees-give-fda-critical-advice-and-public-voice> — cited in D-003-02
- <https://www.fda.gov/news-events/press-announcements/fda-embraces-radical-transparency-publishing-complete-response-letters> — cited in D-003-02
- <https://www.federalregister.gov/documents/2020/12/21/2020-24781/use-of-derivatives-by-registered-investment-companies-and-business-development-companies> — cited in D-003-07
- <https://www.finra.org/filing-reporting/short-interest> — cited in D-003-03, D-003-10
- <https://www.finra.org/filing-reporting/short-interest/short-interest-reporting-due-dates> — cited in D-003-02
- <https://www.finra.org/filing-reporting/trade-reporting-and-compliance-engine-trace/trace-reporting-timeframes> — cited in D-003-03
- <https://www.finra.org/finra-data/browse-catalog/equity-short-interest> — cited in D-003-02
- <https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files> — cited in D-003-03
- <https://www.finra.org/investors/alerts/leveraged-and-inverse-etfs-specialized-products-extra-risks-buy-and-hold-investors> — cited in D-003-07
- <https://www.finra.org/investors/lowdown-leveraged-and-inverse-exchange-traded-products> — cited in D-003-07
- <https://www.finra.org/rules-guidance/key-topics/etf/non-traditional-etf-faq> — cited in D-003-07
- <https://www.finra.org/rules-guidance/notices/09-31> — cited in D-003-07
- <https://www.finra.org/rules-guidance/notices/information-notice-051019> — cited in D-003-03
- <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/sec> — cited in D-003-09
- <https://www.investor.gov/introduction-investing/investing-basics/glossary/form-144> — cited in D-003-02
- <https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers> — cited in D-003-09
- <https://www.investor.gov/introduction-investing/investing-basics/glossary/threshold-securities> — cited in D-003-02
- <https://www.investor.gov/news-alerts/investor-alerts/sec-finra-investor-alert-leveraged-inverse-etfs> — cited in D-003-07
- <https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k> — cited in D-003-02
- <https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-insider-transactions-forms-3-4-5> — cited in D-003-02
- <https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility> — cited in D-003-02, D-003-05, D-003-06
- <https://www.investor.gov/statement-single-stock> — cited in D-003-07
- <https://www.law.cornell.edu/cfr/text/17/230.415> — cited in D-003-02
- <https://www.law.cornell.edu/cfr/text/17/230.424> — cited in D-003-02
- <https://www.law.cornell.edu/cfr/text/17/240.10b-18> — cited in D-003-02, D-003-03
- <https://www.law.cornell.edu/cfr/text/42/11.44> — cited in D-003-02
- <https://www.luldplan.com/> — cited in D-003-06
- <https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/0001689873/000149315226049088/form497k.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/1045810/000104581023000087/q1fy24pr.htm> — cited in D-003-09
- <https://www.sec.gov/Archives/edgar/data/1327068/000117120020000259/i20262_uso-8k.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/1415311/000119312520098168/d912076dex991.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/1424958/000119312526078557/d70678d497k.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm> — cited in D-003-07
- <https://www.sec.gov/Archives/edgar/data/1424958/000119312526106262/d111775d497.htm> — cited in D-003-07
- <https://www.sec.gov/divisions/investment/13ffaq> — cited in D-003-02, D-003-03
- <https://www.sec.gov/divisions/marketreg/disclosure.htm> — cited in D-003-03
- <https://www.sec.gov/divisions/marketreg/rule201faq.htm> — cited in D-003-02
- <https://www.sec.gov/files/investment/private-funds-statistics-2025-q1.pdf> — cited in D-003-03
- <https://www.sec.gov/files/marketevents-report.pdf> — cited in D-003-08
- <https://www.sec.gov/files/s3f3-secg.htm> — cited in D-003-02
- <https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf> — cited in D-003-08
- <https://www.sec.gov/investment/exchange-traded-funds-small-entity-compliance-guide> — cited in D-003-03
- <https://www.sec.gov/litigation/admin/2021/33-11006.pdf> — cited in D-003-07
- <https://www.sec.gov/news/press-release/2019-190> — cited in D-003-07
- <https://www.sec.gov/news/press-release/2020-269> — cited in D-003-07
- <https://www.sec.gov/news/press-release/2022-225> — cited in D-003-03
- <https://www.sec.gov/newsroom/speeches-statements/schock-statement-single-stock-levered-or-inverse-etfs-071122> — cited in D-003-07
- <https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/use-derivatives-registered-investment-companies-business-development-companies-small-entity> — cited in D-003-07
- <https://www.sec.gov:443/files/33-11138-fact-sheet.pdf> — cited in D-003-02
- <https://www.sec.gov:443/files/33-11216-fact-sheet.pdf> — cited in D-003-02
- <https://www.sec.gov:443/files/33-11253-fact-sheet.pdf> — cited in D-003-02

### Exchanges & clearing (51)

- <https://cdn.cboe.com/api/global/us_indices/governance/SOQ-Settlement-of-Standard-AM-Settled-Index-Futures-and-Options.pdf> — cited in D-003-05
- <https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf> — cited in D-003-04
- <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> — cited in D-003-05
- <https://cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html> — cited in D-003-05
- <https://datashop.cboe.com/cboe-options-open-close-volume-summary> — cited in D-003-05
- <https://finance.yahoo.com/news/live/stock-market-today-nasdaq-futures-tank-dow-tumbles-350-points-as-ai-fears-rock-tech-stocks-112807488.html> — cited in D-003-09
- <https://fortune.com/2022/11/10/stock-market-best-day-in-two-years-sp-dow-jones-nasdaq/> — cited in D-003-01
- <https://indexes.nasdaqomx.com/docs/methodology_NDX.pdf> — cited in D-003-06
- <https://listingcenter.nasdaq.com/assets/RuleBook/Nasdaq/rules/Issuer_Alert_2025-001.pdf> — cited in D-003-02
- <https://listingcenter.nasdaq.com/assets/rulebook/nasdaq/filings/SR-NASDAQ-2025-065_Approval.pdf> — cited in D-003-02
- <https://m.nasdaqtrader.com/content/MarketRegulation/LULD_FAQ.pdf> — cited in D-003-02
- <https://menthorq.com/guide/cboe-market-maker-tagged-data-explained/> — cited in D-003-05
- <https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes> — cited in D-003-02
- <https://www.axios.com/2025/04/09/stocks-trump-tariffs-pause-dow-nasdaq> — cited in D-003-09
- <https://www.cashmarket.deutsche-boerse.com/cash-en/> — cited in D-003-06
- <https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-limit-updown-faq/general-questions> — cited in D-003-02
- <https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-61-share-on-retail-resurgence/> — cited in D-003-05
- <https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-record-62-share-in-august> — cited in D-003-05
- <https://www.cboe.com/insights/posts/the-state-of-the-options-industry-2025> — cited in D-003-05
- <https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options> — cited in D-003-05, D-003-06
- <https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/> — cited in D-003-05, D-003-06
- <https://www.cboe.com/us/options/market_statistics/daily/> — cited in D-003-03
- <https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133> — cited in D-003-05, D-003-06
- <https://www.cmegroup.com/articles/2022/volatility-spikes-vs-liquidity-a-longer-term-perspective.html> — cited in D-003-05
- <https://www.cmegroup.com/articles/2023/understanding-the-cme-group-fedwatch-tool-methodology.html> — cited in D-003-01, D-003-10
- <https://www.cmegroup.com/articles/2025/equity-index-options-state-of-play.html> — cited in D-003-05
- <https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html> — cited in D-003-05
- <https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement> — cited in D-003-05, D-003-06
- <https://www.cmegroup.com/education/courses/understanding-the-e-mini-nasdaq-100/monday-and-wednesday-weekly-options-on-e-mini-nasdaq-100-futures-european-style> — cited in D-003-05
- <https://www.cmegroup.com/education/frequently-asked-questions-micro-e-mini-equity-index-futures.html> — cited in D-003-05
- <https://www.cmegroup.com/education/lessons/product-e-mini-s-and-p.html> — cited in D-003-05
- <https://www.cmegroup.com/market-regulation/rule-filings/2020/9/20-392_1.pdf> — cited in D-003-09
- <https://www.cmegroup.com/markets/interest-rates/us-treasury/10-year-us-treasury-note/specs> — cited in D-003-04
- <https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html> — cited in D-003-05, D-003-06
- <https://www.cmegroup.com/trading/equity-index/files/emini-nasdaq-100-futures-options.pdf> — cited in D-003-05
- <https://www.cmegroup.com/trading/equity-index/rolldates.html> — cited in D-003-05, D-003-06, D-003-10
- <https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html> — cited in D-003-05, D-003-06, D-003-09
- <https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html> — cited in D-003-05, D-003-06, D-003-09
- <https://www.cmegroup.com/trading/equity-index/weekly-equity-index-options-on-futures.html> — cited in D-003-05
- <https://www.fox13seattle.com/news/dow-sp-500-nasdaq-drop-august-2> — cited in D-003-09
- <https://www.ice.com/products/194/US-Dollar-Index-Futures> — cited in D-003-04
- <https://www.kitco.com/news/off-the-wire/2024-08-02/nasdaq-pace-confirm-correction-after-weak-jobs-report-amazon-intel> — cited in D-003-09
- <https://www.londonstockexchange.com/equities-trading/business-days> — cited in D-003-06
- <https://www.nasdaq.com/articles/2-year-treasury-yield-posts-largest-3-day-decline-since-1987-stock-crash> — cited in D-003-01
- <https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13> — cited in D-003-07, D-003-08, D-003-09
- <https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf> — cited in D-003-06
- <https://www.npr.org/2020/03/09/813619387/dow-dives-1-900-points-nyse-halts-trading-as-stock-indexes-plummet> — cited in D-003-09
- <https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Opening_and_Closing_Auctions_Fact_Sheet.pdf> — cited in D-003-06
- <https://www.optionseducation.org/news/open-interest-why-it-matters> — cited in D-003-05
- <https://www.theocc.com/newsroom/views/2026/09-02-august-2026-monthly-volume-report> — cited in D-003-03
- <https://www.tradingview.com/symbols/NASDAQ-NVDS/analysis> — cited in D-003-07

### Fund issuers & index providers (24)

- <https://press.spglobal.com/2025-12-18-S-P-500-Q3-2025-Buybacks-Post-Modest-6-2-Gain-to-249-0-Billion-After-Declining-20-1-Amidst-Uncertainty-in-Q2-Q4-2025-Expenditures-Expected-to-Post-Similar-Growth,-As-2025-Anticipates-a-Record-1-Trillion> — cited in D-003-03
- <https://rexshares.com/tslz/> — cited in D-003-07
- <https://www.direxion.com/press-release/direxion-announces-date-change-for-reverse-split-of-mud-tsls> — cited in D-003-07
- <https://www.direxion.com/press-release/direxion-announces-reverse-split-nvdd-edz-faz-labd-spxs> — cited in D-003-07
- <https://www.direxion.com/press-release/direxion-closing-two-etfs> — cited in D-003-07
- <https://www.direxion.com/press-release/direxion-to-split-nine-etfs> — cited in D-003-07
- <https://www.direxion.com/product/daily-semiconductor-bear-3x-etf> — cited in D-003-07
- <https://www.direxion.com/uploads/6-ETFs-Reverse-Split-Press-Release-02.04.26_.pdf> — cited in D-003-07
- <https://www.direxion.com/uploads/SOXL-SOXS-Fact-Sheet.pdf> — cited in D-003-07
- <https://www.globenewswire.com/news-release/2026/03/13/3255820/0/en/Direxion-Closing-Ten-ETFs.html> — cited in D-003-07
- <https://www.ici.org/doc-server/pdf%3Appr_15_aps_etfs.pdf> — cited in D-003-03
- <https://www.ici.org/research/stats/combined_flows> — cited in D-003-03
- <https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=RSP> — cited in D-003-04
- <https://www.msci.com/our-solutions/indexes/gics> — cited in D-003-04
- <https://www.pmi.spglobal.com/Public/Release/ReleaseDates> — cited in D-003-01
- <https://www.proshares.com/our-etfs/leveraged-and-inverse/sh> — cited in D-003-07
- <https://www.proshares.com/our-etfs/leveraged-and-inverse/sqqq> — cited in D-003-07
- <https://www.proshares.com/press-releases/proshares-announces-benchmark-change-for-its-oil-etfs> — cited in D-003-07
- <https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf> — cited in D-003-06
- <https://www.spglobal.com/spdji/en/indices/equity/sp-500-equal-weight-index/> — cited in D-003-04
- <https://www.spglobal.com/spdji/en/indices/equity/sp-500/> — cited in D-003-04
- <https://www.ssga.com/us/en/intermediary/capabilities/equities/sector-investing/select-sector-etfs> — cited in D-003-04
- <https://www.ssga.com/us/en/intermediary/etfs/spdr-sp-500-etf-trust-spy> — cited in D-003-04
- <https://www.tradretfs.com/tslq> — cited in D-003-07

### Academic & research (72)

- <https://abarbon.com/papers/gamma-fragility> — cited in D-003-05, D-003-06
- <https://academicweb.nd.edu/~zda/intramom.pdf> — cited in D-003-05, D-003-06
- <https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again> — cited in D-003-02
- <https://arxiv.org/pdf/2608.03703> — cited in D-003-07
- <https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_231733398/Details> — cited in D-003-02
- <https://clsbluesky.law.columbia.edu/2022/02/22/an-academic-critique-of-the-secs-gamestop-report/> — cited in D-003-08
- <https://core.ac.uk/download/189344259.pdf> — cited in D-003-05
- <https://data.sca.isr.umich.edu/faq.php> — cited in D-003-01
- <https://data.sca.isr.umich.edu/fetchdoc.php?docid=79628> — cited in D-003-01
- <https://data.sca.isr.umich.edu/fetchdoc.php?docid=81621> — cited in D-003-01
- <https://data.sca.isr.umich.edu/survey-description.php> — cited in D-003-01
- <https://data.sca.isr.umich.edu/survey-info.php> — cited in D-003-01
- <https://econpapers.repec.org/RePEc:bla:jfinan:v:52:y:1997:i:1:p:35-55> — cited in D-003-03
- <https://econpapers.repec.org/RePEc:bla:jfinan:v:72:y:2017:i:3:p:967-998> — cited in D-003-03
- <https://econpapers.repec.org/RePEc:bla:jfinan:v:76:y:2021:i:5:p:2249-2305> — cited in D-003-03
- <https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:6:p:3141-3190> — cited in D-003-03
- <https://econpapers.repec.org/RePEc:cup:jfinqa:v:54:y:2019:i:01:p:449-479_00> — cited in D-003-01
- <https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250> — cited in D-003-03, D-003-04
- <https://econpapers.repec.org/RePEc:oup:rfinst:v:27:y:2014:i:8:p:2267-2306> — cited in D-003-03
- <https://epubs.siam.org/doi/10.1137/090760805> — cited in D-003-07
- <https://fairmodel.econ.yale.edu/ec439/hurst.pdf> — cited in D-003-03
- <https://ideas.repec.org/a/aea/aecrev/v102y2012i4p1596-1618.html> — cited in D-003-04
- <https://ideas.repec.org/a/aea/jecper/v15y2001i2p103-120.html> — cited in D-003-02
- <https://ideas.repec.org/a/bla/jfinan/v40y1985i3p723-39.html> — cited in D-003-06
- <https://ideas.repec.org/a/bla/jfinan/v41y1986i3p579-90.html> — cited in D-003-06
- <https://ideas.repec.org/a/bla/jfinan/v51y1996i1p137-67.html> — cited in D-003-02
- <https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html> — cited in D-003-02
- <https://ideas.repec.org/a/bla/jfinan/v56y2001i6p2135-2175.html> — cited in D-003-02
- <https://ideas.repec.org/a/bla/jfinan/v60y2005i3p1221-1257.html> — cited in D-003-04
- <https://ideas.repec.org/a/bla/jfinan/v70y2015i1p329-371.html> — cited in D-003-06
- <https://ideas.repec.org/a/cup/jfinqa/v48y2013i02p343-375_00.html> — cited in D-003-01
- <https://ideas.repec.org/a/eee/finmar/v41y2018icp36-56.html> — cited in D-003-07
- <https://ideas.repec.org/a/eee/jfinec/v128y2018i3p486-503.html> — cited in D-003-04
- <https://ideas.repec.org/a/eee/jfinec/v129y2018i2p394-414.html> — cited in D-003-06
- <https://ideas.repec.org/a/eee/jfinec/v134y2019i1p192-213.html> — cited in D-003-06
- <https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html> — cited in D-003-05, D-003-06
- <https://ideas.repec.org/a/eee/jfinec/v153y2024ics0304405x24000138.html> — cited in D-003-01
- <https://ideas.repec.org/a/eee/jfinec/v18y1987i1p161-174.html> — cited in D-003-06
- <https://ideas.repec.org/a/eee/jfinec/v78y2005i1p49-87.html> — cited in D-003-05
- <https://ideas.repec.org/a/eee/jfinec/v86y2007i2p479-512.html> — cited in D-003-03
- <https://ideas.repec.org/a/ier/iecrev/v50y2009i4p1267-1287.html> — cited in D-003-04
- <https://ideas.repec.org/a/now/jnlcfr/104.00000122.html> — cited in D-003-02
- <https://ideas.repec.org/a/oup/revfin/v20y2016i6p2379-2409..html> — cited in D-003-07
- <https://ideas.repec.org/a/oup/rfinst/v14y2001i1p79-111.html> — cited in D-003-02
- <https://ideas.repec.org/a/oup/rfinst/v1y1988i1p3-40.html> — cited in D-003-06
- <https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4463-4492.html> — cited in D-003-04
- <https://ideas.repec.org/a/taf/ufajxx/v77y2021i3p35-51.html> — cited in D-003-08
- <https://ideas.repec.org/a/ucp/jnlbus/v70y1997i3p409-33.html> — cited in D-003-02
- <https://ideas.repec.org/p/fip/fedgfe/2025-07.html> — cited in D-003-01
- <https://ideas.repec.org:443/a/bla/joares/v27y1989ip1-36.html> — cited in D-003-02
- <https://jkatz.caltech.edu/documents/28622/peads.pdf> — cited in D-003-02
- <https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf> — cited in D-003-07
- <https://maloney.people.clemson.edu/855/18.pdf> — cited in D-003-02
- <https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf> — cited in D-003-07
- <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html> — cited in D-003-04
- <https://ou.edu/dam/price/Finance/CFS/paper/pdf/pearsonPoteshmanWhite.pdf> — cited in D-003-05
- <https://www.aqr.com/Insights/Research/Journal-Article/A-Changing-Stock-Bond-Correlation> — cited in D-003-04
- <https://www.aqr.com/library/aqr-publications/not-risk-parity-funds> — cited in D-003-03
- <https://www.aqr.com/library/journal-articles/a-century-of-evidence-on-trend-following-investing> — cited in D-003-03
- <https://www.biz.uiowa.edu/faculty/elie/SEO%20JB.pdf> — cited in D-003-02
- <https://www.fuqua.duke.edu/duke-fuqua-insights/what-do-pensions-lose-from-rebalancing> — cited in D-003-03
- <https://www.joim.com/the-dynamics-of-leveraged-and-inverse-exchange-traded-funds/> — cited in D-003-07
- <https://www.maths.ox.ac.uk/node/67396> — cited in D-003-05, D-003-06
- <https://www.nber.org/papers/w14701> — cited in D-003-04
- <https://www.nber.org/papers/w16454> — cited in D-003-02
- <https://www.nber.org/papers/w22208> — cited in D-003-03
- <https://www.nber.org/papers/w30748> — cited in D-003-06
- <https://www.nber.org/papers/w3169.bib> — cited in D-003-02
- <https://www.nber.org/papers/w33554> — cited in D-003-03
- <https://www.nber.org/papers/w4965> — cited in D-003-02
- <https://www.nber.org/papers/w8092> — cited in D-003-01
- <https://www.nber.org/papers/w8959> — cited in D-003-09

### Survey, data & rating publishers (10)

- <https://fedprimerate.com/docs/Conference-Board/Fed-Prime-Rate---Conference-Board---CONSUMER---CONFIDENCE---INDEX---SEPTEMBER---2026.pdf> — cited in D-003-01
- <https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/> — cited in D-003-01, D-003-10
- <https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence> — cited in D-003-01
- <https://www.conference-board.org/topics/consumer-confidence> — cited in D-003-01
- <https://www.conference-board.org/topics/us-leading-indicators> — cited in D-003-01
- <https://www.fitchratings.com/research/sovereigns/fitch-downgrades-united-states-long-term-ratings-to-aa-from-aaa-outlook-stable-01-08-2023> — cited in D-003-08
- <https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024> — cited in D-003-04
- <https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/> — cited in D-003-01
- <https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/> — cited in D-003-01
- <https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/> — cited in D-003-06

### Company investor relations (3)

- <https://credit-suisse.com/articles/media-releases/2018/02/en/credit-suisse-announces-event-acceleration-xiv-etn.html> — cited in D-003-07, D-003-08
- <https://mondovisione.com/news/credit-suisse-ag-announces-event-acceleration-of-its-daily-inverse-vix-short-ter-201826> — cited in D-003-07
- <https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2025> — cited in D-003-08

### Vendors (commercial) (10)

- <https://menthorq.com/guide/blind-spots-levels/> — cited in D-003-05
- <https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/> — cited in D-003-05
- <https://menthorq.com/guide/gamma-levels-for-futures-trading/> — cited in D-003-05
- <https://menthorq.com/guide/gamma-levels-on-es/> — cited in D-003-05
- <https://menthorq.com/guide/gamma-levels-on-futures-options/> — cited in D-003-05
- <https://menthorq.com/guide/how-to-use-liquidity-levels/> — cited in D-003-05
- <https://menthorq.com/guide/key-levels-and-key-terms/> — cited in D-003-05, D-003-10
- <https://menthorq.com/guide/menthorq-asset-coverage/> — cited in D-003-05, D-003-06
- <https://menthorq.com/guide/the-menthor-q-score/> — cited in D-003-05
- <https://menthorq.com/guide/understanding-0dte-gamma-exposure/> — cited in D-003-05

### News & secondary (46)

- <https://abcnews.go.com/Business/wireStory/latest-sp-500-soars-95-biggest-gains-wwii-120624593> — cited in D-003-01
- <https://abcnews.go.com/Business/wireStory/major-us-stock-indexes-fared-thursday-7112024-111860377> — cited in D-003-09
- <https://amp.cnn.com/cnn/2018/12/19/investing/stock-market-today-dow> — cited in D-003-08
- <https://fortune.com/2019/01/04/dow-surges-750-points-strong-hiring-data-fed-chair/> — cited in D-003-08
- <https://investinglive.com/news/u-s-treasury-sells-42-billion-of-10-year-notes-at-a-high-yield-of-5-02/> — cited in D-003-01
- <https://investinglive.com/news/university-of-michigan-consumer-sentiment-final-numbers-to-be-released-at-10-am-et-20240524/> — cited in D-003-01
- <https://komonews.com/news/nation-world/dow-sinks-29-after-rate-cut-fails-to-stem-markets-dread-03-03-2020> — cited in D-003-08
- <https://money.cnn.com/2018/02/05/investing/stock-market-today-dow-jones/> — cited in D-003-08
- <https://news.bgov.com/capital-markets/fed-survey-sees-about-220-billion-in-bill-buying-over-12-months> — cited in D-003-01
- <https://ny1.com/nyc/all-boroughs/ap-top-news/2023/05/25/nvidia-stuns-markets-and-signals-how-artificial-intelligence-will-reshape-technology-sector> — cited in D-003-09
- <https://ph.investing.com/news/stock-market-news/us-stockswall-street-rises-as-oil-fears-recede-market-awaits-fed-53046> — cited in D-003-08
- <https://primerates.com/?p=14087> — cited in D-003-01
- <https://slopeofhope.com/wp-content/uploads/2020/11/GEX-white_paper.pdf> — cited in D-003-05
- <https://virginiabusiness.com/fed-holds-rates-steady-ahead-of-us-midterm-elections/> — cited in D-003-01
- <https://wolfstreet.com/2018/12/19/stocks-tank-3-after-fed-refuses-to-flip-flop/> — cited in D-003-01
- <https://www.axios.com/2025/04/03/stock-market-tariffs-trump-trade-war> — cited in D-003-01
- <https://www.boston.com/news/business/2024/12/18/us-stocks-fall-sharply-and-dow-loses-1100-points-after-the-fed-hints-at-just-2-rate-cuts-for-2025/> — cited in D-003-09
- <https://www.cbsnews.com/news/stock-market-today-dow-jones-china-tariffs-trump-04-09-25> — cited in D-003-01, D-003-09
- <https://www.cbsnews.com/news/stocks-down-us-inflation-report-2022-09-13> — cited in D-003-01
- <https://www.clearygottlieb.com/-/media/files/alert-memos-2022/20220606-alternative-capital-raising-for-public-companies-2022-ed.pdf> — cited in D-003-02
- <https://www.cnbc.com/2020/03/09/circuit-breakers-triggered-for-the-first-time-in-20-years-pass-a-crucial-test.html> — cited in D-003-09
- <https://www.cnbc.com/2020/03/15/traders-await-futures-open-after-fed-cuts-rates-launches-easing-program.html> — cited in D-003-08
- <https://www.cnbc.com/2022/06/13/fed-reportedly-may-hike-rates-by-three-quarters-of-a-point-this-week.html> — cited in D-003-08
- <https://www.cnbc.com/2022/08/25/stock-market-futures-open-to-close-news.html> — cited in D-003-08
- <https://www.cnbc.com/2023/05/25/nvidia-on-track-for-record-high-driven-by-ai-chip-demand.html> — cited in D-003-09
- <https://www.cnbc.com/amp/2018/02/02/us-futures-move-lower-as-investors-worry-about-rising-yields.html> — cited in D-003-08
- <https://www.cnbc.com/amp/2022/09/12/stock-futures-are-higher-as-wall-street-awaits-key-inflation-report-.html> — cited in D-003-08
- <https://www.dailymaverick.co.za/article/2024-08-02-sp-500-is-set-for-worst-jobs-day-in-two-years-markets-wrap/> — cited in D-003-09
- <https://www.etf.com/sections/features/sec-says-no-5x-etfs> — cited in D-003-07
- <https://www.etf.com/sections/news/vix-etns-closure-accelerated> — cited in D-003-08, D-003-09
- <https://www.hklaw.com/en/insights/publications/2025/09/fda-announces-prompt-disclosure-of-complete-response-letters> — cited in D-003-02
- <https://www.investing.com/news/stock-market-news/nvidia-forecasts-secondquarter-revenue-above-estimates-3090225?ampMode=1> — cited in D-003-09
- <https://www.kiplinger.com/investing/stocks/stock-market-today-dow-sinks-611-points-on-rising-recession-fears> — cited in D-003-01
- <https://www.morganstanley.com/campaigns/wealth-management/move-report/move-report2022june16> — cited in D-003-08
- <https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670> — cited in D-003-08, D-003-09
- <https://www.nbcnews.com/business/markets/stock-market-open-to-close-september-13-rcna47504> — cited in D-003-01
- <https://www.nbcnews.com/business/markets/stocks-jump-powell-signals-fed-will-stay-tough-inflation-dow-snaps-5-d-rcna33806> — cited in D-003-08
- <https://www.npr.org/2018/12/26/680119113/after-big-losses-investors-keep-a-look-out-for-santa-claus-rally> — cited in D-003-08
- <https://www.npr.org/2022/11/10/1135755585/inflation-prices-october-stocks-economy> — cited in D-003-01
- <https://www.npr.org/2023/08/01/1191481666/fitch-credit-rating-aaa-debt-default-debt-ceiling> — cited in D-003-01
- <https://www.pbs.org/newshour/economy/dow-dives-2997-points-on-fears-pandemic-will-cause-recession> — cited in D-003-08
- <https://www.pbs.org/newshour/economy/tech-stocks-fall-sharply-after-chinese-ai-company-announces-inexpensive-large-language-model> — cited in D-003-09
- <https://www.pbs.org/newshour/economy/u-s-hiring-slows-with-just-114000-jobs-added-in-july-unemployment-rate-hits-4-3-percent> — cited in D-003-09
- <https://www.pbs.org/newshour/economy/u-s-stocks-shoot-to-historic-gains-after-trump-pauses-most-of-his-tariffs> — cited in D-003-09
- <https://www.pbs.org/newshour/economy/wall-street-slumps-and-bond-yields-sink-following-weak-hiring-numbers-and-new-tariffs> — cited in D-003-01
- <https://www.politifact.com/factchecks/2025/apr/08/tweets/trump-hassett-tariff-pause-stock-market-rally-x/> — cited in D-003-09


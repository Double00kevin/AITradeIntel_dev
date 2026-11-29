# D-003-06 — Intraday Market Behaviour: Sessions, Auctions, Flows and What the Evidence Supports

**What this file covers / how to use it**

- A time-of-day map of the trading day in **US Central Time (CT)**, from the 5:00 p.m. CT Globex reopen to the 4:00 p.m. CT close, with every time checked against the publisher where I could.
- For each intraday behaviour (overnight, Europe, pre-market, release windows, opening auction and drive, opening range, midday, afternoon, close, expiration days, rebalances, month/quarter-end, roll): the **mechanism**, the **empirical support**, the **trading-community belief**, how **regimes and events** change it, and 1–3 **testable hypotheses** with the data they need.
- Use §2 as a desk reference. Use §3 when you catch yourself saying "the market always does X at time Y" — check what kind of evidence X actually has. §5 collects every hypothesis into one research backlog.
- Option mechanics (gamma, 0DTE, SOQ, futures specs, price limits) are explained in D-003-05-options-and-futures-mechanics.md; this file only uses them. Macro release content is in D-003-01; who the participants are is in D-003-03.

**Evidence labels used**

| Label | Meaning here |
|---|---|
| **[VERIFIED FACT]** | Checked on a primary/official page (exchange, CME, Fed, ISM, NIST, index provider) read on 2026-11-29 |
| **[EMPIRICAL FINDING]** | Result reported by a cited study (only what I read in its abstract/text) |
| **[ESTABLISHED THEORY]** | Textbook microstructure mechanism |
| **[MODEL ASSUMPTION]** | An assumption made by a model or vendor |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned, not tested |
| **[UNVERIFIED]** | Could not confirm from a source read this session (including papers whose citation I verified but whose content I could not read) |
| **[RESEARCH HYPOTHESIS]** | A claim for you to test, not an edge |

**One rule for the whole file:** time-of-day "tendencies" are averages over many days. An average that is statistically real can still be useless on a given day, and many community patterns have never been tested at all. Causation is rarely established; most findings are correlations with a proposed mechanism. **[PLAUSIBLE INTERPRETATION]**

---

## 1. Why time of day matters at all (the three mechanisms)

Almost every intraday pattern in the literature traces back to one of three mechanisms:

1. **Information arrives on a schedule.** Economic releases (7:30 a.m. and 9:00 a.m. CT), the FOMC (1:00 p.m. CT), earnings (outside regular hours) and the overnight news cycle -> price discovery clusters around those times. **[VERIFIED FACT]** for the schedules (§2); **[ESTABLISHED THEORY]** that prices adjust when information arrives.
2. **Liquidity clusters.** Traders who can choose when to trade prefer to trade when others do (cheaper), so volume and depth concentrate near the open and close. This is the core idea of Admati & Pfleiderer's (1988) theory of intraday patterns (citation verified, content not read this session — see §3.7). **[UNVERIFIED]** that this is their exact argument; **[ESTABLISHED THEORY]** in the sense that it is the standard textbook story.
3. **Mechanical flows have deadlines.** Closing auctions, index rebalances, option expiries, leveraged-ETF rebalancing, futures settlement windows, month-end fixings and the quarterly roll all force trades at known times. **[VERIFIED FACT]** for the deadlines (§2); whether the flow moves price depends on whether it is anticipated and offset. **[PLAUSIBLE INTERPRETATION]**

When you see a pattern, ask which of the three it is. If you cannot name one, treat the pattern as noise until tested. **[PLAUSIBLE INTERPRETATION]**

---

## 2. Time-of-day map (US Central Time)

**DST note:** US exchanges, the Fed, BLS and CME all run on US Eastern/Central local time, so US release and session times are the **same CT clock time all year** (ET = CT + 1 hour year-round). **[VERIFIED FACT]** (each publisher states times in ET/CT local time; US DST begins 2:00 a.m. on the second Sunday of March and ends 2:00 a.m. on the first Sunday of November, 2026 transitions March 8 and November 1, per [NIST](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)). European times shift against CT for a few weeks a year (§3.2).

Times below are **CT**; ET in brackets. "Status" says whether I verified the time this session.

| CT | ET | Event | Status / source |
|---|---|---|---|
| **5:00 p.m.** (Sun–Thu) | 6:00 p.m. | CME Globex reopens for ES/NQ/MES/MNQ after the 4:00–5:00 p.m. CT maintenance break; Sunday 5:00 p.m. CT is the weekly open | **[VERIFIED FACT]** [CME ES specs](https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133) |
| 5:00 p.m.–8:30 a.m. | 6:00 p.m.–9:30 a.m. | Overnight futures: hard ±7% limits around the 3:00 p.m. CT fixing; ±3.5%-in-an-hour dynamic circuit breaker (2-minute pause) | **[VERIFIED FACT]** [CME S&P limits FAQ](https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html); [CME index limits FAQ](https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html) |
| 7:15 p.m. | 8:15 p.m. | Cboe SPX/SPXW Global Trading Hours begin (to 8:25 a.m. CT) | **[VERIFIED FACT]** [Cboe SPX specs](https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/) |
| ~6:00–7:00 p.m. | ~7:00–8:00 p.m. | Tokyo cash open (9:00 JST); depends on US DST because Japan has none | **[UNVERIFIED]** (not fetched) |
| ~9:30 p.m. / ~10:00 p.m. | ~10:30 p.m. / ~11:00 p.m. | MenthorQ futures intraday refresh starts / futures EOD levels published (their estimates, "not guaranteed") | **[VERIFIED FACT]** (their stated schedule) [MenthorQ coverage](https://menthorq.com/guide/menthorq-asset-coverage/) |
| **~2:00 a.m.** (3:00 a.m. in DST-mismatch weeks) | ~3:00 a.m. | European cash open (Xetra 09:00 CET; London 08:00 UK) | **[UNVERIFIED]** (exchange pages fetched did not show hours) |
| 5:30 a.m. | 6:30 a.m. | NYSE Pillar gateways open for order entry | **[VERIFIED FACT]** [NYSE auctions fact sheet](https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Opening_and_Closing_Auctions_Fact_Sheet.pdf) |
| 7:00 a.m. | 8:00 a.m. | NYSE opening imbalance/paired-off information begins (updates every second when changed); MenthorQ stock-level first intraday snapshot with updated OI | **[VERIFIED FACT]** NYSE fact sheet; MenthorQ coverage page |
| **7:30 a.m.** | 8:30 a.m. | Main US data window (CPI, NFP, PPI, retail sales, claims, GDP…) | **[VERIFIED FACT]** per D-002 §2.2 (BLS schedules show 08:30/10:00 ET); details in D-003-01 |
| 8:25 a.m. | 9:25 a.m. | Nasdaq begins Net Order Imbalance Indicator (NOII) for the Opening Cross; Nasdaq opening-cross orders can no longer be modified/cancelled; SPX GTH ends | **[VERIFIED FACT]** [Nasdaq cross FAQ](https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf); Cboe SPX specs |
| 8:28 a.m. / 8:29:30 a.m. | 9:28 / 9:29:30 a.m. | Nasdaq MOO cutoff / LOO cutoff; NOII every second from 9:28 ET | **[VERIFIED FACT]** Nasdaq FAQ |
| **8:30 a.m.** | 9:30 a.m. | US cash open: Nasdaq Opening Cross, NYSE DMM openings; CME RTH limit regime (7/13/20% downside) starts; on quarterly 3rd Fridays ES/NQ stop trading and settle to the SOQ formed from opening prints | **[VERIFIED FACT]** Nasdaq FAQ; NYSE fact sheet; CME limits FAQ; [CME ES specs](https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133) |
| **9:00 a.m.** | 10:00 a.m. | ISM Manufacturing (1st business day) and Services (3rd business day); other 10:00 ET releases | **[VERIFIED FACT]** [ISM calendar](https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/) |
| ~10:30 a.m. (11:30 a.m. in mismatch weeks) | ~11:30 a.m. | European cash close (Xetra 17:30 CET; London 16:30 UK) | **[UNVERIFIED]** |
| **1:00 p.m.** | 2:00 p.m. | FOMC statement on decision days (2026: Dec 8–9; 2027: Jan 26–27, Mar 16–17, Apr 27–28, Jun 8–9, Jul 27–28, Sep 14–15, Oct 26–27, Nov 16–17); press conference shortly after | Dates **[VERIFIED FACT]** [Fed FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm); 2:00 p.m. ET **[VERIFIED FACT]** per D-002 ("2:00 PM ET since 2013-03"); press-conference start **[UNVERIFIED]** this session |
| 2:25 p.m. | 3:25 p.m. | CME limits narrow to the 20% downside limit only | **[VERIFIED FACT]** CME limits FAQ |
| 2:35 p.m. | 3:35 p.m. | LULD bands double for Tier 1 and sub-$3 Tier 2 stocks ("last 25 minutes") | **[VERIFIED FACT]** [LULD plan](https://www.luldplan.com/) |
| **2:50 p.m.** | 3:50 p.m. | NYSE: MOC/LOC entry cutoff and "MOC/LOC Significant Imbalance publication"; after this, only contra-side orders, no cancels. Nasdaq: closing NOII begins; closing-cross orders can no longer be modified/cancelled | **[VERIFIED FACT]** NYSE fact sheet; Nasdaq FAQ |
| 2:55 p.m. / 2:58 p.m. | 3:55 / 3:58 p.m. | Nasdaq MOC cutoff / LOC cutoff; NOII every second from 3:55 ET | **[VERIFIED FACT]** Nasdaq FAQ |
| 2:59:30–3:00 p.m. | 3:59:30–4:00 p.m. | CME 3:00 p.m. CT fixing window (next-day limit reference, month-end settlement, ESF/NQF weekly-option fixing) | **[VERIFIED FACT]** CME limits FAQ; [CME EOM FAQ](https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html); see D-003-05 §11.3 |
| **3:00 p.m.** | 4:00 p.m. | Cash close: Nasdaq Closing Cross, NYSE close; SPXW (incl. 0DTE) stops trading; CME limits switch to hard ±7%; dynamic circuit breaker active 3:00–4:00 p.m. CT | **[VERIFIED FACT]** Nasdaq FAQ; Cboe SPX specs; CME limits FAQ |
| 3:14:30–3:15 p.m. | 4:14:30–4:15 p.m. | CME daily settlement VWAP window (stated for E-mini Nasdaq-100; Micro FAQ gives the same window for E-mini counterparts) | **[VERIFIED FACT]** [CME settlement course](https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement) |
| 3:15 p.m. | 4:15 p.m. | SPX options regular session ends; curb session to 4:00 p.m. CT | **[VERIFIED FACT]** Cboe SPX specs |
| **4:00 p.m.** | 5:00 p.m. | Globex daily close; maintenance break until 5:00 p.m. CT | **[VERIFIED FACT]** CME ES specs |
| 4:15 p.m. | 5:15 p.m. | S&P 500 / 400 / 600 additions and deletions announced (per Aug 2020 methodology) | **[VERIFIED FACT]** as of that document [S&P DJI methodology](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf); current practice **[UNVERIFIED]** |

**Calendar overlays on the map:**
- **Monthly options expiration:** third Friday (D-003-05 §6.1).
- **Quarterly:** third Friday of Mar/Jun/Sep/Dec — ES/NQ final settlement at the SOQ, AM SPX, Nasdaq-100 quarterly rebalance effective the next trading day's open (§3.11).
- **CME roll date:** the Monday before the third Friday of Mar/Jun/Sep/Dec (Dec 2026: Mon 12/14; Mar 2027: Mon 3/15) ([CME roll dates](https://www.cmegroup.com/trading/equity-index/rolldates.html)). **[VERIFIED FACT]**
- **Half days:** SPXW stops at 1:00 p.m. ET (12:00 p.m. CT) on half-day holidays (Cboe SPX specs). **[VERIFIED FACT]** Full holiday schedule not fetched. **[UNVERIFIED]**

---

## 3. Behaviour by behaviour

Each subsection uses the same five parts: Mechanism -> Evidence -> Community belief -> Regime/event modifiers -> Hypotheses.

### 3.1 The overnight futures session (5:00 p.m.–8:30 a.m. CT)

**Mechanism**
- Global news, Asian and European trading, and US after-hours earnings arrive while US cash equities are closed -> ES/NQ are the main US-equity price-discovery venue overnight. **[PLAUSIBLE INTERPRETATION]**
- Fewer liquidity providers are active -> each order moves price further. **[ESTABLISHED THEORY]** (liquidity–impact relation) — overnight depth itself not measured here. **[UNVERIFIED]**
- Rules differ overnight: hard ±7% limits and the 3.5%/one-hour dynamic circuit breaker, vs downside-only 7/13/20% during RTH (D-003-05 §11.5). **[VERIFIED FACT]**

**Empirical support**
- **Overnight vs intraday returns differ systematically in the cross-section of stocks.** Lou, Polk & Skouras (2019), "A tug of war: Overnight versus intraday expected returns", *JFE* 134(1), 192–213 ([RePEc](https://ideas.repec.org/a/eee/jfinec/v134y2019i1p192-213.html)): at the firm level, overnight and intraday return components each persist over multiple years, with a cross-period reversal; profits of 14 strategies come "almost entirely" from either the overnight or the intraday period, often with opposite signs; momentum's split between the two periods is tied to an institutional trading pattern. **[EMPIRICAL FINDING]** (abstract)
- Cliff, Cooper & Gulen ("Return differences between trading and non-trading hours: Like night and day") is commonly cited for the claim that US equity returns accrue mostly overnight. I could not open it this session. **[UNVERIFIED]** — do not rely on that claim until read.
- Lou et al. study *individual stocks* (close-to-open vs open-to-close), not ES/NQ overnight futures bars. Applying it to your futures day is an extrapolation. **[PLAUSIBLE INTERPRETATION]**

**Trading-community belief**
- "Overnight highs/lows are magnets for the RTH session"; "the overnight range defines the day"; "gaps fill". **[UNVERIFIED]** — none tested in sources I read.

**Regime and event modifiers**
- Earnings season: after-hours reports of mega-caps (NVDA, AAPL, MSFT…) move NQ overnight because they are large index weights (index weights: D-003-04). **[PLAUSIBLE INTERPRETATION]**
- Weekend gap risk: Sunday 5:00 p.m. CT reopen absorbs two days of news. **[VERIFIED FACT]** (schedule) / effect size **[UNVERIFIED]**.
- The dynamic circuit breaker and ±7% limits matter only in extreme sessions; ordinary overnight moves are far smaller. **[PLAUSIBLE INTERPRETATION]**

**Hypotheses**
- **H6-1 [RESEARCH HYPOTHESIS]:** The share of NQ's close-to-close variance occurring 5:00 p.m.–8:30 a.m. CT is larger on days after a mega-cap earnings release than on other days. *Data:* moomoo NQ 1m (2019+; confirm overnight bars are included and note the bar-end timestamp convention in D-002 §4.1); earnings dates from EDGAR 8-K Item 2.02 acceptance times (D-002 §2.2).
- **H6-2 [RESEARCH HYPOTHESIS]:** "Overnight high/low acts as a magnet": the probability that RTH trades through the overnight high or low by 10:00 a.m. CT is higher than for a randomly placed level at the same distance from the 8:30 open. *Data:* moomoo NQ/ES 1m; build matched placebo levels.

### 3.2 European session influence (~2:00–10:30 a.m. CT)

**Mechanism**
- European cash markets open (~2:00 a.m. CT normally) and close (~10:30 a.m. CT normally) — both **[UNVERIFIED]** this session (Deutsche Börse and LSE pages I fetched pointed to other documents for hours).
- European opens bring cash-equity price discovery, European macro data and ECB/BoE communication into the futures overnight session; the European close removes a pool of liquidity mid-morning US time. **[PLAUSIBLE INTERPRETATION]**

**DST mismatch (worth knowing):** **[PLAUSIBLE INTERPRETATION]** arithmetic, with the EU rule itself **[UNVERIFIED]** (I could not read the EU directive page).
- US DST: second Sunday of March to first Sunday of November (**[VERIFIED FACT]**, NIST).
- EU summer time: commonly the last Sunday of March to the last Sunday of October (**[UNVERIFIED]**).
- Normal weeks: 09:00 CET/CEST = 2:00 a.m. CT; 17:30 CET/CEST = 10:30 a.m. CT.
- Mismatch weeks (US already on DST in March; Europe already off in late Oct/early Nov): 09:00 CET = 08:00 UTC = **3:00 a.m. CDT**; 17:30 CET = **11:30 a.m. CDT**.
- -> For ~2–3 weeks in March and ~1 week around the start of November, European open and close arrive one hour *later* on your CT clock, while all US times stay fixed. Any study of "European close effects" that uses a fixed CT time will be misaligned in those weeks.

**Empirical support**
- I read no study on European session influence on US index futures this session. **[UNVERIFIED]**

**Trading-community belief**
- "London open sets the overnight trend"; "the European close at 10:30 CT causes a midday reversal". **[UNVERIFIED]**

**Regime and event modifiers**
- ECB/BoE decision days, European data surprises, European bank stress (2023) or energy shocks can make Europe the price-setter overnight. **[PLAUSIBLE INTERPRETATION]** (see D-003-04 for cross-market links).

**Hypotheses**
- **H6-3 [RESEARCH HYPOTHESIS]:** NQ realised volatility per minute in the 60 minutes after the European cash open is higher than in the 60 minutes before it, and the jump moves by one hour in DST-mismatch weeks (a natural experiment: if the bump moves with the European clock, the European open is the cause rather than a fixed-CT habit). *Data:* moomoo NQ 1m; a timezone-aware calendar (compute UTC from each region's DST rule).
- **H6-4 [RESEARCH HYPOTHESIS]:** NQ reversal frequency (sign change in 30-minute returns) around the European close exceeds that around a placebo time 60 minutes earlier; again test whether it shifts in mismatch weeks.

### 3.3 US pre-market (stocks) and pre-market liquidity thinness

**Mechanism**
- NYSE accepts orders from 6:30 a.m. ET (5:30 a.m. CT) and publishes opening imbalance information from 8:00 a.m. ET (7:00 a.m. CT). **[VERIFIED FACT]** (NYSE fact sheet)
- Extended-hours stock trading has fewer participants, wider spreads, and many orders that will instead be routed to the opening auction. **[PLAUSIBLE INTERPRETATION]** — no spread data read this session.
- LULD bands apply during regular hours (the plan's bands are stated for 9:30 a.m.–4:00 p.m. ET windows), so pre-market stock moves do not get LULD pauses. **[VERIFIED FACT]** for the stated windows ([LULD plan](https://www.luldplan.com/)); **[PLAUSIBLE INTERPRETATION]** that this leaves pre-market moves unprotected.
- For momentum stocks: pre-market gappers on news (D-003-02) trade on thin books -> pre-market highs and lows can be set by very small volume. **[PLAUSIBLE INTERPRETATION]**

**Empirical support**
- None read this session for pre-market liquidity or for the reliability of pre-market levels. **[UNVERIFIED]**

**Trading-community belief**
- "Pre-market high is the key breakout level"; "pre-market volume predicts the day's range". **[UNVERIFIED]**

**Regime and event modifiers**
- 7:30 a.m. CT data releases move the whole tape during the stock pre-market; a stock's pre-market move may then be market beta, not its own news. **[PLAUSIBLE INTERPRETATION]**
- Earnings days and FDA/halts (D-003-02) dominate single-stock pre-market.

**Hypotheses**
- **H6-5 [RESEARCH HYPOTHESIS]:** For gap-up momentum stocks, a break of the pre-market high in the first 30 minutes of RTH is followed by a higher 60-minute return when pre-market volume exceeds N% of 20-day average daily volume than when it does not. *Data:* moomoo stock 1m (2015+) *with extended hours requested* (D-002 notes an `extended_time` parameter; whether pre-market bars are returned for all names must be checked); survivorship caveat for delisted names (D-002 §5).
- **H6-6 [RESEARCH HYPOTHESIS]:** Pre-market high–low range is a noisier predictor of RTH range than the first 5-minute RTH bar. *Data:* same.

### 3.4 Scheduled release windows (7:30 a.m., 9:00 a.m., 1:00 p.m. CT)

**Mechanism**
- New public information arrives at an exact second -> price jumps, spreads widen briefly, then liquidity returns. **[ESTABLISHED THEORY]**
- The *expected* event also changes behaviour beforehand: option IV for the expiry containing the event rises, and some participants reduce positions before the release. **[PLAUSIBLE INTERPRETATION]** (option mechanics in D-003-05 §2.6)

**Empirical support**
- **Intraday momentum is stronger on major macro news days.** Gao, Han, Li & Zhou (2018), "Market intraday momentum", *JFE* 129(2), 394–414: the first half-hour return (from the previous close) predicts the last half-hour return in S&P 500 ETF data 1993–2013; the effect is stronger on more volatile days, higher-volume days, recession days and days with major macroeconomic news ([RePEc](https://ideas.repec.org/a/eee/jfinec/v129y2018i2p394-414.html)). **[EMPIRICAL FINDING]**
- **Pre-FOMC announcement drift.** Lucca & Moench (2015), *Journal of Finance* 70(1), 329–371 ([RePEc](https://ideas.repec.org/a/bla/jfinan/v70y2015i1p329-371.html)); NY Fed Staff Report 512 version: the S&P 500 "has on average increased 49 basis points in the 24 hours before scheduled FOMC announcements" (2 p.m. the day before to 2 p.m. ET on the day, ending ~15 minutes before the release), intraday sample September 1994–March 2011; "about 80% of annual realized excess stock returns since 1994 are accounted for by the pre-FOMC announcement drift"; not seen before other major US macro announcements, nor in Treasuries or money-market futures ([NY Fed SR 512 PDF](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.pdf)). **[EMPIRICAL FINDING]**
- **Later fading:** several later papers report the drift weakened or disappeared after the original sample (e.g. work titled "The disappearing pre-FOMC announcement drift"). I could not open any of them this session. **[UNVERIFIED]** One update is cited in D-003-09 F3 §5: NY Fed Liberty Street (Nov 2018) found the drift persisted only at press-conference meetings through mid-2018 ([Liberty Street](https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html)) **[EMPIRICAL FINDING]** (as summarised there; not re-read here). Treat the 49 bp figure as a historical 1994–2011 result, not a current expectation.
- Release-day content and surprise mechanics: D-003-01.

**Trading-community belief**
- "Don't trade the first 5 minutes after CPI"; "the first move after a release is a fake-out". **[UNVERIFIED]**
- "Markets drift up into Fed days." That was true on average in the 1994–2011 sample. **[EMPIRICAL FINDING]**; true now **[UNVERIFIED]**.

**Regime and event modifiers**
- Whether the release matters depends on what the market is focused on (inflation vs labour regimes; D-003-01). **[PLAUSIBLE INTERPRETATION]**
- SEP meetings (marked * in the Fed calendar: 2026 Mar, Jun, Sep, Dec) carry more information than non-SEP meetings. **[VERIFIED FACT]** that SEP meetings are flagged ([Fed calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)); larger reaction **[UNVERIFIED]**.
- The 9:00 a.m. CT ISM release lands 30 minutes into the cash session, when opening-auction flow is finished and the opening range is still forming — so ISM days can distort any "opening range" statistic. **[PLAUSIBLE INTERPRETATION]**

**Hypotheses**
- **H6-7 [RESEARCH HYPOTHESIS]:** The pre-FOMC drift (NQ and ES, 1:00 p.m. CT day before -> 12:45 p.m. CT on decision day) is not distinguishable from zero in 2019–2026. *Data:* moomoo NQ/ES 1m (2019+); Fed calendar dates (only scheduled meetings). Compare with all other 24-hour windows; report the confidence interval, not just the mean (the sample is ~60 meetings — small).
- **H6-8 [RESEARCH HYPOTHESIS]:** Gao et al.'s first-half-hour -> last-half-hour predictability holds in NQ 2019+ and is concentrated on 7:30 a.m. CT release days. *Data:* moomoo NQ 1m; release dates/times from BLS/BEA/Census schedules (D-002 §3.4).

### 3.5 Opening auctions (8:30 a.m. CT)

**Mechanism**
- Both primary exchanges open stocks with a call auction that matches accumulated orders at one price. **[VERIFIED FACT]** (Nasdaq Opening Cross at 9:30 a.m. ET; NYSE DMM-led opening from 9:30 a.m. ET)
- Imbalance information is published before the open (NYSE from 8:00 a.m. ET; Nasdaq NOII from 9:25 a.m. ET, every 10 seconds then every second from 9:28) -> other traders can see and offset imbalances. **[VERIFIED FACT]** (exchange docs)
- Nasdaq: MOO orders by 9:28 a.m. ET, LOO by 9:29:30; no modify/cancel after 9:25 ([Nasdaq FAQ](https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf)). **[VERIFIED FACT]**
- On quarterly expiration Fridays the **SOQ** for ES/NQ futures and AM SPX options is built from these opening prints, and it "is not anchored to a specific time of day" because it waits until all constituents have opened (D-003-05 §6.2). **[VERIFIED FACT]**

**Empirical support**
- I read no study this session on opening-auction price efficiency or opening-auction volume share. **[UNVERIFIED]**

**Trading-community belief**
- "Large opening imbalances predict the first 15 minutes' direction." **[UNVERIFIED]**

**Regime and event modifiers**
- Expiration Fridays (SOQ), index-rebalance effective dates (Nasdaq-100 changes take effect "at market open" on the first trading day after the third Friday; §3.11), and big overnight gaps all put extra size into the open. **[VERIFIED FACT]** for the schedules; effect size **[UNVERIFIED]**.

**Hypotheses**
- **H6-9 [RESEARCH HYPOTHESIS]:** On quarterly expiration Fridays, the gap between the NQ last trade before 8:30 a.m. CT and the final settlement (SOQ-based) is larger in absolute terms than on non-expiration days' equivalent gap between futures and the index's first value. *Data:* NQ 1m (moomoo; quarterly contracts — check how `NQmain` handles expiry day, D-002 notes it is spliced); CME final settlement prices (published by CME; not checked this session).

### 3.6 Opening drive and opening-range behaviour (8:30–9:30 a.m. CT)

**Mechanism**
- The first 30–60 minutes combine (a) overnight information being priced into stocks for the first time, (b) the opening auction's leftovers, (c) traders who were waiting for the auction or for the 7:30 a.m. CT data to settle. **[PLAUSIBLE INTERPRETATION]**
- An "opening drive" (a sustained one-way move from the open) is consistent with informed or rebalancing flow that keeps arriving; an opening range breakout (ORB) bets that a move beyond the first N minutes' high/low continues. **[PLAUSIBLE INTERPRETATION]**

**Empirical support**
- **Gao et al. (2018):** the first half-hour return (previous close to 10:00 a.m. ET) predicts the last half-hour return for the S&P 500 ETF, 1993–2013, and similar patterns in ten other active ETFs; consistent with models of infrequent rebalancing and late-informed trading near the close. **[EMPIRICAL FINDING]** Note what this does *not* say: it says nothing about whether the first-30-minute *range breakout* continues *intraday*.
- **ORB evidence is mostly practitioner work.** Zarattini & Aziz (2023, SSRN) is often cited for a profitable 5-minute ORB on QQQ/TQQQ. I could not open the SSRN page this session. **[UNVERIFIED]** — and even if read, an SSRN working paper by practitioners is not peer-reviewed; check costs, leverage and sample before trusting it.
- Baltussen et al. (2021) and Barbon & Buraschi (2021) link continuation vs reversal to dealer gamma (D-003-05 §5) — momentum on estimated negative-gamma days, reversal on positive (stock level). **[EMPIRICAL FINDING]** (with the sign-assumption caveat in D-003-05 §8)

**Trading-community belief**
- "The first 30 minutes set the high or low of the day"; "ORB works best on trend days"; "fade the opening drive on gap days". **[UNVERIFIED]**
- "Opening range" definitions vary (5, 15, 30, 60 minutes; cash open vs futures overnight range) — any claim without the definition is untestable. **[PLAUSIBLE INTERPRETATION]**

**Regime and event modifiers**
- High-volatility regimes: Gao et al. find intraday momentum stronger on volatile and high-volume days. **[EMPIRICAL FINDING]**
- Gamma regime: continuation more likely if dealers are short gamma (estimate only). **[EMPIRICAL FINDING]** on average / **[MODEL ASSUMPTION]** for the input.
- 9:00 a.m. CT releases (ISM) can create a second "open" inside your 60-minute range. **[PLAUSIBLE INTERPRETATION]**

**Hypotheses**
- **H6-10 [RESEARCH HYPOTHESIS]:** On NQ (2019+), a 15-minute ORB's next-90-minute return after the breakout is positive on average only on days where the prior-day VIX close is above its 1-year median. *Data:* moomoo NQ 1m; Cboe free VIX history (D-002 §2.2). Include realistic MNQ costs (commission + 1 tick slippage) and report the result on days with and without a 9:00 a.m. CT release.
- **H6-11 [RESEARCH HYPOTHESIS]:** Replicate Gao et al. on QQQ (2015+) and NQ (2019+): regress 2:30–3:00 p.m. CT return on prior close -> 9:00 a.m. CT return. *Data:* moomoo QQQ/NQ 1m.
- **H6-12 [RESEARCH HYPOTHESIS]:** The probability that the session high or low is set in the first 30 minutes of RTH is higher than a random-walk benchmark would give (simulate the benchmark with the same intraday volatility profile). *Data:* moomoo NQ/ES 1m. This tests the belief with the right null — under a random walk, extremes are *naturally* more likely near the start and end of the window.

### 3.7 Midday liquidity (roughly 10:30 a.m.–1:30 p.m. CT)

**Mechanism**
- With information shocks absorbed and the close far away, discretionary traders have less reason to trade -> volume and volatility dip. **[ESTABLISHED THEORY]** (the standard "U-shape" story)
- Thinner volume can mean lower *activity* without lower *depth*; volume and depth are different measures (CME makes the same distinction for futures in its liquidity research, D-003-05 §10.2). **[PLAUSIBLE INTERPRETATION]**

**Empirical support**
- The U-shaped intraday pattern in volume and volatility is a long-standing result usually cited to **Wood, McInish & Ord (1985)**, "An investigation of transactions data for NYSE stocks", *Journal of Finance* 40(3), 723–739 ([RePEc](https://ideas.repec.org/a/bla/jfinan/v40y1985i3p723-39.html)), with the theory in **Admati & Pfleiderer (1988)**, "A theory of intraday patterns: volume and price variability", *Review of Financial Studies* 1(1), 3–40 ([RePEc](https://ideas.repec.org/a/oup/rfinst/v1y1988i1p3-40.html)). I verified both citations but could not read their content this session (no abstracts on the listings; full text behind JSTOR). **[UNVERIFIED]** for what exactly each paper shows; the U-shape itself is something you can verify directly in your own data (H6-13).

**Trading-community belief**
- "Lunch is chop — don't trade 11–1"; "midday breakouts fail". **[UNVERIFIED]**

**Regime and event modifiers**
- FOMC days move the "quiet" period earlier and replace the afternoon with an event window. **[PLAUSIBLE INTERPRETATION]**
- European close (~10:30 a.m. CT normally) sits at the start of the midday window (§3.2). **[UNVERIFIED]** that it matters.
- Breaking news (tariffs, geopolitics; D-003-01) overrides any time-of-day average. **[PLAUSIBLE INTERPRETATION]**

**Hypotheses**
- **H6-13 [RESEARCH HYPOTHESIS]:** NQ 1-minute volume and absolute return follow a U-shape across the RTH session (8:30 a.m.–3:00 p.m. CT), and the midday trough is shallower on high-VIX days. *Data:* moomoo NQ 1m.
- **H6-14 [RESEARCH HYPOTHESIS]:** Breakouts of the morning range (8:30–10:30 a.m. CT) that occur 11:00 a.m.–1:00 p.m. CT have lower 60-minute follow-through than breakouts occurring 1:30–2:30 p.m. CT. *Data:* moomoo NQ/ES 1m.

### 3.8 Afternoon behaviour: reversals vs momentum into the close

**Mechanism**
- Two competing forces into the last hour: (a) traders closing or hedging positions before the overnight risk, (b) mechanical flows — leveraged/inverse ETF rebalancing, option-dealer hedging, MOC orders. **[PLAUSIBLE INTERPRETATION]**
- If those flows are in the direction of the day's move (as negative-gamma hedging and LETF rebalancing are), they produce continuation; if traders fade extremes, they produce reversal. **[ESTABLISHED THEORY]** for the sign of LETF and short-gamma hedging (D-003-05 §2.3; D-003-07).

**Empirical support**
- **Momentum, not reversal, is the average index finding.** Baltussen et al. (2021): the last-30-minute return is positively predicted by the rest-of-day return across 60+ futures (1974–2020), reverting over the next days; for the S&P 500 present when estimated net gamma is negative, absent when positive; leveraged-ETF hedging demand drives the magnitude ([paper](https://academicweb.nd.edu/~zda/intramom.pdf)). **[EMPIRICAL FINDING]**
- Gao et al. (2018): first half-hour predicts last half-hour positively. **[EMPIRICAL FINDING]**
- **Reversal appears conditionally:** Barbon & Buraschi find intraday *reversal* when gamma imbalance is positive, mostly in single stocks and more so in illiquid ones ([abstract](https://abarbon.com/papers/gamma-fragility)). **[EMPIRICAL FINDING]**

**Trading-community belief**
- "Afternoon reversals" (the 2:00 p.m. CT "turn") are widely believed. The averaged academic evidence above points the other way for the index (continuation into the close), with reversal more likely in positive-gamma conditions and across days. **[PLAUSIBLE INTERPRETATION]** — the belief may be a memory bias towards dramatic reversal days.

**Regime and event modifiers**
- FOMC days: the 1:00 p.m. CT statement and the press conference replace the normal afternoon. **[VERIFIED FACT]** (schedule)
- Expiration days: 0DTE and weekly gamma concentrated near strikes until 3:00 p.m. CT (D-003-05 §6.3). **[ESTABLISHED THEORY]** for the gamma concentration; effect on afternoon path **[UNVERIFIED]**.
- LULD bands double from 2:35 p.m. CT for many stocks, so single-stock pauses are less frequent but larger moves are tolerated in the last 25 minutes. **[VERIFIED FACT]** (band doubling) / **[PLAUSIBLE INTERPRETATION]** (consequence)

**Hypotheses**
- **H6-15 [RESEARCH HYPOTHESIS]:** On NQ (2019+), the sign of the 8:30 a.m.–2:30 p.m. CT return predicts the 2:30–3:00 p.m. CT return (Baltussen replication), and the effect is stronger on days when the day's absolute move exceeds its 20-day average (a proxy for LETF rebalancing size). *Data:* moomoo NQ 1m; optionally TQQQ/SQQQ daily AUM from fund sites to size LETF rebalancing (D-003-07).
- **H6-16 [RESEARCH HYPOTHESIS]:** "2:00 p.m. CT reversals" occur no more often than at placebo times (1:00 or 1:30 p.m. CT) on non-FOMC days. *Data:* moomoo NQ 1m; define reversal ex ante (e.g. a 30-minute return opposite in sign to the 8:30–2:00 return and at least 30% of its size).

### 3.9 Closing auctions and end-of-day positioning (2:50–3:00 p.m. CT)

**Mechanism**
- Index funds, ETF creations/redemptions, benchmarked managers and many institutions want the *official close*, so they send market-on-close (MOC) and limit-on-close (LOC) orders. **[PLAUSIBLE INTERPRETATION]** (participants in D-003-03)
- Exchange rules create a visible end-game: **[VERIFIED FACT]**
  - **NYSE:** MOC/LOC entry, modify and cancel until 3:50 p.m. ET (2:50 p.m. CT); at 3:50 p.m. the "MOC/LOC Significant Imbalance publication" is released; afterwards orders may only be entered on the contra side of a significant imbalance and cannot be modified or cancelled; informational imbalance updates every second until 4:00 p.m. ET ([NYSE fact sheet](https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Opening_and_Closing_Auctions_Fact_Sheet.pdf), ©2024 — confirm against current NYSE rules before building on it).
  - **Nasdaq:** closing NOII from 3:50 p.m. ET (every 10 seconds, then every second from 3:55); MOC by 3:55 p.m. ET; LOC by 3:58 p.m. ET; no modify/cancel after 3:50 ([Nasdaq FAQ](https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf)).
- The published imbalance invites offsetting liquidity -> the auction often absorbs large size with a limited price effect, but an unexpected, unoffset imbalance can move the close. **[PLAUSIBLE INTERPRETATION]**
- Futures keep trading after the 3:00 p.m. CT cash close until 4:00 p.m. CT, with the daily settlement taken at ~3:15 p.m. CT and the 3:00 p.m. CT fixing used for limits and month-end (D-003-05 §11.3). **[VERIFIED FACT]**

**Empirical support**
- **Closing-auction share of daily volume:** I could not verify a figure from an exchange or study this session. **[UNVERIFIED]**
- **A measured data point (D-002 §1, §4.1):** on 2026-11-24, TradingView's QQQ 15:59 ET 1-minute bar had 39% of moomoo's volume and was missing 1,545,412 shares, almost certainly the closing cross, because TradingView's intraday history omits some prints that appear in its end-of-day totals. **[VERIFIED FACT]** per D-002 (MEASURED). -> Any closing-auction study must use moomoo or another feed that includes the cross.
- Leveraged/inverse ETF rebalancing into the close contributes to last-30-minute momentum (Baltussen et al.). **[EMPIRICAL FINDING]**

**Trading-community belief**
- "Watch the 2:50 p.m. CT imbalance for direction into the close"; "big MOC buy imbalances mean a strong close". **[UNVERIFIED]** — the information is public at 2:50 p.m. CT, so any predictable price effect should be competed away unless the imbalance is large relative to available contra-side liquidity. **[PLAUSIBLE INTERPRETATION]**

**Regime and event modifiers**
- Index rebalance days, quarter-end, Russell reconstitution (not researched here), and expiration days concentrate volume in the close. **[PLAUSIBLE INTERPRETATION]**
- High-volatility days: larger LETF rebalancing and larger dealer re-hedging (if short gamma). **[ESTABLISHED THEORY]** for LETFs (rebalancing scales with the day's move; D-003-07).

**Hypotheses**
- **H6-17 [RESEARCH HYPOTHESIS]:** The closing cross's share of QQQ, SPY and leveraged-ETF daily volume (from moomoo's 3:59 p.m. ET bar vs daily total) is higher on rebalance and quarter-end days than on other days. *Data:* moomoo 1m and daily (2015+). This is study #4 in D-002 §7.
- **H6-18 [RESEARCH HYPOTHESIS]:** NQ's 2:50–3:00 p.m. CT return has the same sign as its 8:30 a.m.–2:50 p.m. CT return more often on days with a large absolute daily move (LETF rebalancing proxy). *Data:* moomoo NQ 1m. Published NYSE/Nasdaq imbalance messages are *not* in your listed data sources; without them you cannot condition on the imbalance itself. **[UNVERIFIED]** availability.

### 3.10 Options expiration sessions

**Mechanism** (details in D-003-05 §6)
- Monthly: third Friday; AM SPX and quarterly ES/NQ settle to the SOQ at the open; PM SPXW and single-stock options at the close. **[VERIFIED FACT]**
- Daily: SPXW lists every weekday; CME lists ES and NQ weekly options Monday–Friday. **[VERIFIED FACT]**
- Near expiry, gamma concentrates at strikes near spot -> if dealers are net long that gamma, hedging pins price; if short, it accelerates moves through strikes. **[ESTABLISHED THEORY]** + **[MODEL ASSUMPTION]** about the sign.
- CME weekly options exercise into futures at the 3:00 p.m. CT fixing (D-003-05 §7.2). **[VERIFIED FACT]**

**Empirical support**
- Single-stock pinning at strikes on expiration Fridays (Ni, Pearson & Poteshman 2005), attributed to hedge rebalancing and manipulation (via secondary descriptions; D-003-05 §5.1). **[EMPIRICAL FINDING]**
- 0DTE: Cboe's 2023 data show small, balanced SPX 0DTE market-maker gamma; Vilkov's 2024 seminar abstract finds 0DTE gamma does not propagate into later volatility (D-003-05 §5.5). **[EMPIRICAL FINDING]**

**Trading-community belief**
- "OPEX week is volatile, the week after is a 'window of weakness'"; "price pins to the biggest strike on Friday"; "0DTE makes afternoons crazy". **[UNVERIFIED]** — the 0DTE claim is contradicted on average by the two sources above.

**Regime and event modifiers**
- When a monthly OPEX coincides with a CPI or FOMC week, attribution is impossible without a control group. **[PLAUSIBLE INTERPRETATION]**
- Quad-witching (quarterly) also coincides with index rebalances (§3.11) and the end of the futures roll. **[VERIFIED FACT]** (calendars)

**Hypotheses**
- **H6-19 [RESEARCH HYPOTHESIS]:** QQQ's distance from the nearest high-OI strike at the 3:00 p.m. CT close is smaller on monthly OPEX Fridays than on other Fridays. *Data:* forward-collected moomoo/Schwab QQQ chain OI (stamp as known at T−1, D-002 §6); moomoo QQQ 1m.
- **H6-20 [RESEARCH HYPOTHESIS]:** NQ's realised range over the week after monthly OPEX is no different from the week before, once CPI/FOMC weeks are excluded. *Data:* moomoo NQ 1m; release calendars.

### 3.11 Index rebalancing

**Mechanism**
- Index funds must hold index weights; when weights or members change, they trade at (usually) the close before the effective date -> predictable demand. **[ESTABLISHED THEORY]** (index replication)
- Schedules: **[VERIFIED FACT]**
  - **Nasdaq-100** ([NDX methodology, ©2026](https://indexes.nasdaqomx.com/docs/methodology_NDX.pdf)): quarterly rebalances effective "at market open on the first trading day after the third Friday" of March, June, September and December, announced after the close six trading days before; annual reconstitution in December (ranking by full market cap, reference date last trading day of November); special rebalance possible if a single weight exceeds 24% or weights above 4.5% sum to more than 48%.
  - **S&P 500** ([S&P DJI US indices methodology, Aug 2020 version](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf)): "Changes to index composition are made on an as-needed basis. There is no scheduled reconstitution"; additions/deletions announced with at least three business days' notice, at 5:15 p.m. ET; share counts updated quarterly. Current version not checked. **[UNVERIFIED]** for any changes since 2020.
- Implication: rebalance trades for NDX changes effective Monday open are executed mostly in Friday's closing cross — which on quarterly months is also expiration Friday. **[PLAUSIBLE INTERPRETATION]**

**Empirical support**
- **Shleifer (1986)**, "Do demand curves for stocks slope down?", *Journal of Finance* 41(3), 579–590 — the classic S&P 500 inclusion study (citation verified via [RePEc](https://ideas.repec.org/a/bla/jfinan/v41y1986i3p579-90.html); content not read). **[UNVERIFIED]** details.
- **The effect has shrunk.** Greenwood & Sammon, "The Disappearing Index Effect", NBER WP 30748 (Dec 2022): abnormal return for S&P 500 additions fell from 3.4% (1980s) and 7.6% (1990s) to 0.8% over the past decade; deletions from large negative to −0.6% (2010–2020), even as index-linked assets grew ([NBER](https://www.nber.org/papers/w30748)). **[EMPIRICAL FINDING]**

**Trading-community belief**
- "Buy stocks announced for S&P inclusion." The average effect is now small (above). **[EMPIRICAL FINDING]** contradicts the strong form.
- "Nasdaq-100 December reconstitution moves NQ." **[UNVERIFIED]** — changes are among constituents and largely offset at the index level. **[PLAUSIBLE INTERPRETATION]**

**Regime and event modifiers**
- Concentrated indices (mega-cap weights) make special rebalances more likely (the 24%/48% rule). **[VERIFIED FACT]** (rule) / timing **[UNVERIFIED]**.

**Hypotheses**
- **H6-21 [RESEARCH HYPOTHESIS]:** Stocks added to the Nasdaq-100 in December reconstitutions show no significant abnormal return from announcement to effective date in 2015–2026. *Data:* Nasdaq announcements (public press releases; not fetched); moomoo daily/1m for the stocks (survivorship caveat).
- **H6-22 [RESEARCH HYPOTHESIS]:** Closing-cross volume share in NQ-heavy names (NVDA, MSFT, AAPL…) on quarterly rebalance Fridays is higher than on monthly-only OPEX Fridays. *Data:* moomoo 1m.

### 3.12 Month-end and quarter-end flows

**Mechanism**
- Pension funds and balanced funds rebalance to target equity/bond weights near month- and quarter-end; payroll-related inflows and window dressing are also cited. **[PLAUSIBLE INTERPRETATION]** (participants: D-003-03)
- CME uses a special month-end procedure: month-end settlement equals the 3:00 p.m. CT fixing, the last business day's session closes at 4:00 p.m. CT with a 3:15–3:30 p.m. CT halt, and MOC orders fill between 3:14:30 and 3:15:00 p.m. CT ([CME EOM FAQ](https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html)). **[VERIFIED FACT]**

**Empirical support**
- **Turn-of-month effect:** Ariel (1987), "A monthly effect in stock returns", *JFE* 18(1), 161–174 (citation verified via [RePEc](https://ideas.repec.org/a/eee/jfinec/v18y1987i1p161-174.html); no abstract available; content not read). Lakonishok & Smidt (1988, *Review of Financial Studies*) on seasonal anomalies in a long daily sample — citation could not be opened this session. **[UNVERIFIED]** for the exact findings of both; they are the standard citations for "returns concentrate around the turn of the month".
- Whether the effect survived after publication: not checked. **[UNVERIFIED]**

**Trading-community belief**
- "Pension rebalancing sells equities at quarter-end after a big rally." **[UNVERIFIED]** — direction depends on the quarter's stock/bond performance; sizes are estimated by sell-side desks, not published. **[PLAUSIBLE INTERPRETATION]**

**Regime and event modifiers**
- Quarter-end coincides with window dressing and, in March/June/September/December, with OPEX and rebalances — three overlapping flows. **[PLAUSIBLE INTERPRETATION]**

**Hypotheses**
- **H6-23 [RESEARCH HYPOTHESIS]:** NQ's average return over the window from the last trading day of the month through the third trading day of the next month exceeds its average return over other 4-day windows (2019–2026; and on TradingView daily NQ back to 2000 for a longer, viewing-only check). *Data:* moomoo NQ 1m/daily; TradingView daily for interactive checks only (D-002 terms).
- **H6-24 [RESEARCH HYPOTHESIS]:** After quarters in which equities outperformed bonds by a large margin, ES's return over the last 3 trading days of the quarter is lower than after quarters with the opposite. *Data:* moomoo ES; a bond proxy (TLT daily from moomoo). Small sample (~30 quarters since 2019 is too few — use longer daily data).

### 3.13 Futures rollover

**Mechanism**
- Quarterly ES/NQ contracts expire on the third Friday; traders holding positions move them to the next quarter, and liquidity migrates. **[VERIFIED FACT]** (contract terms in D-003-05 §11.1)
- CME's roll date: "the Monday prior to the third Friday of the expiration month" ([CME roll dates](https://www.cmegroup.com/trading/equity-index/rolldates.html)). Upcoming: Dec 2026 — roll Mon 12/14, expiration Fri 12/18; Mar 2027 — 3/15 and 3/19; Jun 2027 — 6/14 and 6/18; Sep 2027 — 9/13 and 9/17; Dec 2027 — 12/13 and 12/17. **[VERIFIED FACT]**
- The commonly quoted "~8 days before expiration" rule is the older/common convention (Thursday of the prior week). CME's page does not state it. **[UNVERIFIED]** as current guidance — in practice volume crossover is gradual and happens around these days.
- The next contract trades at a different price (fair-value carry, D-003-05 §11.2) -> continuous charts show an artificial gap at the roll unless back-adjusted. **[ESTABLISHED THEORY]**
- Data caveat: moomoo's `NQmain` is spliced and unadjusted; TradingView rolls on volume crossover with back-adjustment off by default (D-002 §10). **[VERIFIED FACT]** per D-002.

**Empirical support**
- No study read this session on intraday behaviour during roll week. **[UNVERIFIED]**

**Trading-community belief**
- "Roll week is choppy"; "levels from the old contract don't apply to the new one". The second is true *mechanically* for price levels on unadjusted charts (the basis gap) — any level must be translated by the calendar spread. **[ESTABLISHED THEORY]**

**Regime and event modifiers**
- Roll week contains the quarterly OPEX, rebalances and often an FOMC meeting (Dec 2026 FOMC Dec 8–9 is the week before the 12/14 roll). **[VERIFIED FACT]** (dates)

**Hypotheses**
- **H6-25 [RESEARCH HYPOTHESIS]:** Key levels (prior-day high/low) measured on the front contract produce the same reaction statistics when translated into the next contract by the prevailing calendar spread as they do outside roll weeks. *Data:* contract-level NQ bars (needed to measure the spread; moomoo dated contracts untested per D-002, Databento has them).
- **H6-26 [RESEARCH HYPOTHESIS]:** NQ intraday range per unit volume is no different in roll week than in other non-event weeks. *Data:* moomoo NQ 1m (beware the spliced continuous series on roll day).

### 3.14 Halts and circuit breakers (event modifiers, not patterns)

- **Single stocks — LULD:** for Tier 1 stocks (and Tier 2 stocks below $3) the band is 5% when the prior close is above $3.00, 20% for $0.75–$3.00, and the lesser of $0.15 or 75% below $0.75; Tier 2 stocks above $3.00 have a 10% band; doubled in the last 25 minutes; a Limit State that is not resolved within 15 seconds leads to a five-minute Trading Pause (extendable) ([LULD plan](https://www.luldplan.com/)). **[VERIFIED FACT]** The page I read did not mention band doubling at the open.
- **Market-wide — NYSE Rule 7.12:** S&P 500 down 7%, 13%, 20% from the prior close triggers coordinated halts in cash and all US equity index futures and options (7% and 13% before 3:25 p.m. ET = 2:25 p.m. CT: halt; 20%: trading ends for the day) — as described by CME's FAQs (D-003-05 §11.5). **[VERIFIED FACT]** (via CME; I did not read the NYSE rule text itself). Halt length: [Investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility) gives **15 minutes** for the cash market (D-003-02 §11.3); CME's FAQ says index futures "resume 10 minutes after the trading halt commenced". The two official pages differ; which applies to futures in practice is **[UNVERIFIED]**.
- **Futures-only:** overnight ±7% hard limits and the ±3.5% one-hour dynamic circuit breaker. **[VERIFIED FACT]**
- **For momentum stocks:** LULD pauses are common in low-priced, high-volatility names; a pause is a forced auction that can gap either way. **[PLAUSIBLE INTERPRETATION]** (halts as catalysts: D-003-02)

---

## 4. How regimes and scheduled events modify time-of-day tendencies

| Condition | What changes | Evidence |
|---|---|---|
| **High volatility (e.g. VIX elevated)** | Intraday momentum stronger; liquidity thinner (larger impact per order); midday trough shallower (hypothesis) | **[EMPIRICAL FINDING]** Gao et al. (volatile days); **[EMPIRICAL FINDING]** CME 2022 (liquidity falls in vol spikes); H6-13 **[RESEARCH HYPOTHESIS]** |
| **Estimated negative dealer gamma** | Continuation into the close; trend days | **[EMPIRICAL FINDING]** Baltussen et al. (S&P), Barbon & Buraschi (stocks) — with **[MODEL ASSUMPTION]** sign inputs |
| **Estimated positive dealer gamma** | Reversal / pinning; smaller ranges | **[EMPIRICAL FINDING]** (same papers; Pearson-Poteshman-White for volatility) |
| **Macro release days (7:30 / 9:00 a.m. CT)** | Information shock at a fixed second; stronger first->last half-hour link | **[EMPIRICAL FINDING]** Gao et al. (major macro news days) |
| **FOMC days** | Pre-announcement drift (historically); 1:00 p.m. CT shock; afternoon replaced by event | **[EMPIRICAL FINDING]** Lucca & Moench 1994–2011; current status **[UNVERIFIED]** |
| **Expiration Fridays** | SOQ at the open (quarterly), pinning tendencies, exercise into futures at 3:00 p.m. CT | **[VERIFIED FACT]** mechanics; **[EMPIRICAL FINDING]** pinning in stocks |
| **Rebalance / quarter-end days** | Closing auction size; overlapping flows | **[VERIFIED FACT]** schedules; **[EMPIRICAL FINDING]** index effect now small |
| **Roll week** | Liquidity migration; price-level translation needed | **[VERIFIED FACT]** CME dates; behaviour **[UNVERIFIED]** |
| **DST-mismatch weeks** | European open/close shift one hour later in CT | **[PLAUSIBLE INTERPRETATION]** (arithmetic; EU rule **[UNVERIFIED]**) |
| **Holiday half-days** | SPXW stops 12:00 p.m. CT; thin volume | **[VERIFIED FACT]** (SPXW cutoff) |
| **Earnings season** | Overnight futures moves from mega-cap reports | **[PLAUSIBLE INTERPRETATION]** |

**Key point:** an average time-of-day pattern measured across all days mixes these regimes. Splitting by regime before testing (and keeping the split rule fixed in advance) is the single most useful discipline for H6-x tests. **[PLAUSIBLE INTERPRETATION]**

---

## 5. Research backlog (all hypotheses in one place)

All are **[RESEARCH HYPOTHESIS]**. "Data" lists only sources documented in D-002. Defaults for every test: define events and windows *before* looking; report effect size with confidence intervals; include costs for anything framed as a trade; keep a holdout period (e.g. 2025–2026) untouched until the end.

| ID | Behaviour | Claim to test | Data (per D-002) |
|---|---|---|---|
| H6-1 | Overnight | Overnight variance share higher after mega-cap earnings | moomoo NQ 1m; EDGAR 8-K times |
| H6-2 | Overnight | Overnight high/low beats placebo levels as RTH "magnet" | moomoo NQ/ES 1m |
| H6-3 | Europe | Vol bump after European open shifts with DST mismatch | moomoo NQ 1m; DST calendar |
| H6-4 | Europe | Reversal around European close exceeds placebo | moomoo NQ 1m |
| H6-5 | Pre-market | Pre-market-high breaks work better with heavy pre-market volume | moomoo stock 1m incl. extended hours (confirm) |
| H6-6 | Pre-market | Pre-market range is a noisier RTH-range predictor than first 5-min bar | same |
| H6-7 | FOMC | Pre-FOMC drift ≈ 0 in 2019–2026 | moomoo NQ/ES 1m; Fed calendar |
| H6-8 | Releases | First->last half-hour link concentrated on release days | moomoo NQ 1m; BLS/BEA/Census schedules |
| H6-9 | Open/SOQ | Expiry-Friday futures-to-SOQ gap larger | NQ 1m; CME final settlements (not checked) |
| H6-10 | ORB | 15-min ORB positive only in high-VIX regime, after costs | moomoo NQ 1m; Cboe VIX CSV |
| H6-11 | Momentum | Gao et al. replication on QQQ/NQ | moomoo QQQ/NQ 1m |
| H6-12 | Opening range | First-30-min extremes vs random-walk null | moomoo NQ/ES 1m |
| H6-13 | Midday | U-shape in NQ, shallower trough on high-VIX days | moomoo NQ 1m |
| H6-14 | Midday | Midday breakouts follow through less than early-afternoon ones | moomoo NQ/ES 1m |
| H6-15 | Close | Baltussen replication on NQ; stronger on big-move days | moomoo NQ 1m; LETF AUM |
| H6-16 | Afternoon | "2:00 p.m. reversal" no more frequent than placebo | moomoo NQ 1m |
| H6-17 | Close | Closing-cross share higher on rebalance/quarter-end days | moomoo 1m + daily |
| H6-18 | Close | Last-10-min continuation on big-move days | moomoo NQ 1m |
| H6-19 | OPEX | QQQ closes nearer high-OI strikes on monthly OPEX | moomoo/Schwab chain snapshots (forward); moomoo QQQ 1m |
| H6-20 | OPEX | Post-OPEX week range not different, ex-CPI/FOMC | moomoo NQ 1m |
| H6-21 | Rebalance | No significant NDX addition effect 2015–2026 | Nasdaq announcements; moomoo |
| H6-22 | Rebalance | Closing-cross share higher on quarterly rebalance Fridays | moomoo 1m |
| H6-23 | Month-end | Turn-of-month window outperforms other 4-day windows | moomoo NQ; TradingView daily (viewing only) |
| H6-24 | Quarter-end | Quarter-end ES return lower after equity-outperformance quarters | moomoo ES, TLT; longer daily data needed |
| H6-25 | Roll | Translated levels behave the same across the roll | contract-level NQ (Databento) |
| H6-26 | Roll | Roll-week range/volume not different | moomoo NQ 1m |

Data-integrity checklist for all of them (from D-002 §10): align bar timestamps (moomoo = bar end, TradingView = bar start); use unadjusted prices and a documented roll rule; use feeds that include the closing cross for any end-of-day volume study; beware survivorship in stock universes; never store TradingView MCP data or MenthorQ levels in bulk without permission. **[VERIFIED FACT]** per D-002.

---

## Key takeaways

- Every US session time is fixed on the CT clock year-round (5:00 p.m. Globex open, 7:30 a.m. data, 8:30 a.m. open, 9:00 a.m. ISM, 1:00 p.m. FOMC, 2:50 p.m. NYSE imbalance, 3:00 p.m. close and CME fixing, ~3:15 p.m. CME settlement, 4:00 p.m. Globex close); European times shift by an hour in DST-mismatch weeks. **[VERIFIED FACT]** (US) / **[UNVERIFIED]** (European hours)
- The best-supported intraday pattern is **momentum into the close**: the first half-hour (Gao et al. 2018) and the rest of the day (Baltussen et al. 2021) predict the last half-hour, more so on volatile, high-volume, macro-news and estimated negative-gamma days. **[EMPIRICAL FINDING]**
- "Afternoon reversals" are mainly a community belief; reversal evidence I read is conditional (positive gamma, single stocks). **[EMPIRICAL FINDING]** + **[UNVERIFIED]** belief
- The pre-FOMC drift was large in 1994–2011 (49 bp in 24 hours, ~80% of annual excess returns) but later fading is unverified here — test it on 2019+ data before using it. **[EMPIRICAL FINDING]** / **[RESEARCH HYPOTHESIS]**
- Index-inclusion returns have shrunk to under 1% on average in the last decade. **[EMPIRICAL FINDING]**
- Opening-range-breakout evidence is mostly practitioner work I could not verify; treat ORB as an untested hypothesis on NQ until your own cost-inclusive test says otherwise. **[UNVERIFIED]**
- Closing-auction mechanics are precise and public (NYSE 3:50 p.m. ET imbalance and cutoff; Nasdaq NOII 3:50, MOC 3:55, LOC 3:58 ET); a reliable closing-auction volume share figure was not found. **[VERIFIED FACT]** / **[UNVERIFIED]**
- Expiration days, rebalances, quarter-ends, OPEX and the futures roll overlap on the same few days each quarter, so attributing a move to one flow needs a control group. **[PLAUSIBLE INTERPRETATION]**
- CME's current roll date is the Monday before the third Friday (Dec 2026: 12/14), not the "8 days before" convention. **[VERIFIED FACT]**
- Data hygiene decides whether any of this can be tested: use feeds that include the closing cross, align timestamps, document rolls. **[VERIFIED FACT]** per D-002

---

## Incomplete / research gaps

- **European cash hours (Xetra, LSE) and EU DST rule:** the exchange and EU pages I fetched did not show them; times given are UNVERIFIED.
- **Closing-auction share of volume:** no exchange or research figure verified.
- **Content of Admati & Pfleiderer (1988), Wood, McInish & Ord (1985), Ariel (1987), Shleifer (1986):** citations verified via RePEc, but no abstracts or full text read.
- **Lakonishok & Smidt (1988), Cliff, Cooper & Gulen, Zarattini & Aziz (2023), later "disappearing pre-FOMC drift" papers:** pages failed to load; nothing about them is verified.
- **FOMC press-conference time and minutes release time:** not on the Fed calendar page read; see D-003-01.
- **Current S&P DJI methodology:** only an August 2020 version read.
- **NYSE Rule 7.12 text itself:** read only via CME's description.
- **Pre-market liquidity, European influence, roll-week behaviour:** no empirical study read.
- **Session limits:** this session's web-search budget and then its web-fetch budget ran out, which is why the gaps above were not closed.

---

## Sources

All accessed 2026-11-29.

- [D-002-market-data-discovery.md](/mnt/project-files/research/D-002-market-data-discovery.md) — local project file; data sources, MEASURED closing-cross volume gap, timestamp and roll conventions, FOMC 2:00 p.m. ET and BLS times.
- https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133 — ES Globex hours and maintenance break, termination time.
- https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html — ES/MES limits, overnight limits, DCB, Rule 7.12 coordination.
- https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html — NQ and other index futures limits, DCB hours.
- https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement — daily settlement window, SOQ.
- https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html — month-end settlement procedure, 3:00 p.m. CT fixing, MOC window.
- https://www.cmegroup.com/trading/equity-index/rolldates.html — CME roll-date rule and 2025–2027 dates.
- https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/ — SPX/SPXW hours, GTH, expiration cutoffs, half-day cutoff.
- https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf — Nasdaq Opening/Closing Cross times, NOII, order cutoffs.
- https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Opening_and_Closing_Auctions_Fact_Sheet.pdf — NYSE auction times, 3:50 p.m. imbalance publication and cutoff.
- https://www.luldplan.com/ — LULD bands, doubling, limit state and pause durations.
- https://indexes.nasdaqomx.com/docs/methodology_NDX.pdf — Nasdaq-100 rebalance/reconstitution schedule.
- https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf — S&P US indices methodology (Aug 2020 version).
- https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/ — ISM 10:00 a.m. ET release time and 2026 dates.
- https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm — FOMC 2026–2027 meeting dates; minutes three weeks after.
- https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst — US DST rule and 2026 dates.
- https://www.cashmarket.deutsche-boerse.com/cash-en/ — fetched; did not contain Xetra hours.
- https://www.londonstockexchange.com/equities-trading/business-days — fetched; hours only in a linked file.
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32000L0084 — fetched; did not return the directive text.
- https://ideas.repec.org/a/eee/jfinec/v129y2018i2p394-414.html — Gao, Han, Li & Zhou (2018) citation and abstract.
- https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html — Baltussen et al. (2021) citation.
- https://academicweb.nd.edu/~zda/intramom.pdf — Baltussen et al. author PDF.
- https://abarbon.com/papers/gamma-fragility — Barbon & Buraschi abstract.
- https://ideas.repec.org/a/eee/jfinec/v134y2019i1p192-213.html — Lou, Polk & Skouras (2019) citation and abstract.
- https://ideas.repec.org/a/bla/jfinan/v70y2015i1p329-371.html — Lucca & Moench (2015) citation and abstract.
- https://www.newyorkfed.org/research/staff_reports/sr512.html — NY Fed SR 512 abstract page.
- https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.pdf — SR 512 full text (49 bp, sample, 2pm-to-2pm window, ~80%).
- https://ideas.repec.org/a/eee/jfinec/v18y1987i1p161-174.html — Ariel (1987) citation (no abstract).
- https://ideas.repec.org/a/bla/jfinan/v41y1986i3p579-90.html — Shleifer (1986) citation (no abstract).
- https://www.nber.org/papers/w30748 — Greenwood & Sammon, The Disappearing Index Effect.
- https://ideas.repec.org/a/oup/rfinst/v1y1988i1p3-40.html — Admati & Pfleiderer (1988) citation (no abstract).
- https://ideas.repec.org/a/bla/jfinan/v40y1985i3p723-39.html — Wood, McInish & Ord (1985) citation (no abstract).
- https://menthorq.com/guide/menthorq-asset-coverage/ — MenthorQ update schedule (stated times).
- https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options — Cboe 2023 0DTE study (used via D-003-05).
- https://www.maths.ox.ac.uk/node/67396 — Vilkov 0DTE seminar abstract (used via D-003-05).
- https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility — Investor.gov: 15-minute cash-market MWCB halt (used via D-003-02; added in cross-file audit, accessed 2026-11-29).
- https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html — NY Fed Liberty Street, pre-FOMC drift update to 2018 (used via D-003-09; added in cross-file audit, accessed 2026-11-29).

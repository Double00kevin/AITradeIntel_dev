# D-003-08 — Historical Case Studies

**What this file covers / how to use it**
- 18 reconstructed market episodes (2010–2025) across macro releases, Fed policy, Treasury/funding, single-stock catalysts, options/volatility, sector rotation, inverse/volatility products and intraday microstructure.
- Each case follows the same 10-part template, so you can read one case per session (about 10–15 minutes) and compare cases side by side.
- Use it as evidence, not as rules: each case shows *what was knowable at the time*, *what happened* and *why more than one explanation fits*.
- Mechanisms are not re-taught here. Each case points to the file that explains them (for example `D-003-01-macroeconomic-catalysts.md`, `D-003-05-options-and-futures-mechanics.md`).
- Start with the coverage matrix (§2), pick a case type you trade around, and read the takeaway and research hypothesis first if time is short.

## Evidence-label legend

| Label | Meaning in this file |
|---|---|
| **[VERIFIED FACT]** | Checked against a primary or official source read for this file (BLS/Fed/Treasury/SEC/CFTC release, company release, or FRED data series). |
| **[VERIFIED FACT] (secondary)** | A market level, time or consensus figure read in a contemporaneous news report (CNBC, NBC, AP-syndicated, PBS, Fortune, CNN). It was read in the source but not cross-checked against primary data. |
| **[EMPIRICAL FINDING]** | Result of a cited study or official staff analysis (for example the SEC GameStop staff report, the CFTC-SEC flash-crash report, BIS Bulletin 90). |
| **[ESTABLISHED THEORY]** | Textbook mechanism (for example the bond price–yield inverse). |
| **[MODEL ASSUMPTION]** | An assumption a model or vendor makes. |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned but untested explanation. |
| **[UNVERIFIED]** | Could not be confirmed from a source read for this file. Magnitudes and times marked this way must not be used as data. |
| **[RESEARCH HYPOTHESIS]** | A testable claim for Kevin to test with the data listed. Not a trading edge. |

**Conventions used in every case**
- Times are given in US Central Time (CT) with ET in brackets. ET and CT shift together for daylight saving, so "8:30 a.m. ET" is always "7:30 a.m. CT".
- "First-reported" means the figure in the original release text (BLS archive page or company release), not today's revised value.
- Daily closes marked "FRED" come from the St. Louis Fed's FRED database: `SP500`, `NASDAQCOM`, `DJIA`, `VIXCLS`, `DGS2`, `DGS10`, `DEXJPUS` and `DTWEXBGS`. Percentage changes were computed for this file from those closes **[VERIFIED FACT]** (inputs) / arithmetic only.
- FRED's `DGS2`/`DGS10` are Treasury constant-maturity yields (an end-of-day par-curve estimate). News reports quote dealer screen yields at a snapshot time. Expect a few basis points of difference between the two. That is a methodology difference, not an error **[ESTABLISHED THEORY]**.
- "Consensus" means an economist survey reported by a named outlet at the time. "Market-implied" means pricing in futures (for example CME FedWatch). The two are kept separate. Where neither could be found, the field says so.
- No intraday price is given unless a source stated it. Where a source gave only direction, the magnitude is marked **[UNVERIFIED]**.

---

## 1. Why case studies (and their limits)

- A case study is **one draw from a distribution**. It shows that a mechanism *can* operate. It does not show how often it does **[ESTABLISHED THEORY]** (basic statistics: n = 1).
- Almost every large move in this file has **more than one plausible cause in the same window**. Attribution by narrative ("stocks fell because of X") is correlation in time, not causation **[PLAUSIBLE INTERPRETATION]**.
- Post-event explanations are written by people who already know the outcome (hindsight bias). That is why each case lists *alternative explanations* and *evidence against*.
- The research hypotheses at the end of each case turn a story into something you can test across many events. That is the only route from anecdote to evidence (see `D-003-09-analytical-frameworks.md` for the event-review templates).

---

## 2. Coverage matrix

**Required case types**
- **T1** Market reacted as convention suggested
- **T2** Market reacted opposite to convention
- **T3** A strong corporate (or stock-specific) catalyst failed to sustain momentum
- **T4** A weak economic release produced an equity rally
- **T5** Yields and equities moved in an unexpected combination
- **T6** Sector rotation materially changed the interpretation of index behaviour
- **T7** Several catalysts at once made attribution difficult

| # | Case (date) | T1 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|---|---|
| C01 | Flash Crash (6 May 2010) | | | | | | | ● |
| C02 | Wage-growth scare and "Volmageddon" (2–5 Feb 2018) | ● | | | | ● | | ● |
| C03 | "Autopilot" FOMC to Christmas rebound (19 Dec 2018 – 4 Jan 2019) | | ● | | | ● | | ● |
| C04 | Repo-rate spike (16–17 Sep 2019) | | ● | | | | | ● |
| C05 | Emergency cuts sold (3 and 15–16 Mar 2020) | | ● | | | | | ● |
| C06 | GameStop squeeze and reversal (Jan 2021) | | | ● | | | | ● |
| C07 | May CPI, WSJ report, 75 bp hike (10–16 Jun 2022) | ● | ● | | | | | ● |
| C08 | Jackson Hole "some pain" (26 Aug 2022) | ● | | | | | | ● |
| C09 | Hot core CPI (13 Sep 2022) | ● | | | | | | |
| C10 | Soft CPI rally (10 Nov 2022) | ● | | | | | ● | |
| C11 | SVB failure and the Nasdaq (Mar 2023) | | ● | | | ● | ● | ● |
| C12 | Fitch downgrade and refunding (1–4 Aug 2023) | | | | | ● | | ● |
| C13 | 10-year near 5%, then refunding + FOMC + weak payrolls (Oct–Nov 2023) | | | | ● | | | ● |
| C14 | Soft June CPI, Nasdaq falls (11 Jul 2024) | | ● | | | ● | ● | |
| C15 | BoJ hike, weak payrolls, yen-carry unwind (31 Jul – 5 Aug 2024) | ● | | | | | | ● |
| C16 | NVIDIA Q2 FY25 beat that did not lift the index (28 Aug 2024) | | | ● | | | ● | |
| C17 | DeepSeek shock (27 Jan 2025) | | | ● | | | ● | |
| C18 | "Liberation Day" tariffs and the 90-day pause (2–11 Apr 2025) | ● | ● | | | ● | | ● |

**Domain coverage**

| # | Macro release | Fed / policy | Treasury / liquidity | Stock catalyst | Options / expiry / vol | Sector rotation | Inverse / vol products | Intraday microstructure |
|---|---|---|---|---|---|---|---|---|
| C01 | | | ● | | ● | | ● | ● |
| C02 | ● | | ● | ● | ● | | ● | ● |
| C03 | ● | ● | | ● | | | | ● |
| C04 | | ● | ● | | | | | ● |
| C05 | | ● | ● | | ● | | | ● |
| C06 | | | ● | ● | ● | | | ● |
| C07 | ● | ● | ● | | | | | |
| C08 | ● | ● | ● | | | ● | | ● |
| C09 | ● | ● | ● | ● | | ● | | |
| C10 | ● | ● | ● | ● | | ● | | |
| C11 | | ● | ● | ● | | ● | | |
| C12 | | | ● | | | | | |
| C13 | ● | ● | ● | | | | | |
| C14 | ● | | ● | | | ● | | |
| C15 | ● | ● | ● | | ● | | ● | ● |
| C16 | | | | ● | ● | ● | | |
| C17 | | | | ● | | ● | | |
| C18 | | ● | ● | | ● | | | |

Note on the inverse/vol-product column: C02 is the core case (inverse-VIX ETN termination). C01 (ETFs hit by stub quotes) and C15 (VIX spike) are secondary examples. Single-stock inverse ETF mechanics are in `D-003-07-inverse-etf-mechanics.md`. No single-stock inverse ETF episode could be documented to the standard of this file (see §5, gaps).

---

## 3. Case studies

### C01 — The Flash Crash (Thursday 6 May 2010)

**Domains:** intraday microstructure, futures/ETF liquidity · **Types:** T7

**1. Pre-event conditions**
- The CFTC-SEC staff report says the day opened with "unsettling" European sovereign-debt news, including rising protection costs against a Greek default ([CFTC-SEC report](https://www.sec.gov/files/marketevents-report.pdf)) **[EMPIRICAL FINDING]**.
- By about 2:30 p.m. (report time; see the time-zone note below), the report records the following **[EMPIRICAL FINDING]**:
  - The VIX was up 22.5% from its open.
  - 10-year Treasury yields had fallen (flight to quality).
  - The DJIA was down about 2.5%.
  - Buy-side depth in the E-mini S&P 500 had fallen about 55%, from nearly $6 billion to $2.65 billion.

**2. Information available at the time**
- Public: the European debt headlines, a falling market and rising implied volatility.
- Not public: the size and execution style of the large sell order described below. Only exchange and regulator data (later) showed it **[VERIFIED FACT]** (per the report's data sources).

**3. Expectations**
- Not a scheduled event, so there was no consensus or market-implied expectation.

**4. Actual event (per the report)**
- At **2:32 p.m.** a "large fundamental trader" (a mutual-fund complex) began selling **75,000 E-mini contracts (≈$4.1 billion)** as a hedge **[EMPIRICAL FINDING]**.
- It used an algorithm targeting 9% of the prior minute's volume, "without regard to price or time". The order executed in about 20 minutes **[EMPIRICAL FINDING]**.
- HFTs first accumulated a net long position, then "aggressively sold about 2,000 E-Mini contracts" between 2:41 and 2:44 p.m. The report then describes "hot potato" trading among HFTs between 2:45:13 and 2:45:27 p.m. **[EMPIRICAL FINDING]**.

**5. Timestamped reactions (report times)**

| Time | Event | Label |
|---|---|---|
| 2:32 p.m. | Sell program starts | [EMPIRICAL FINDING] |
| 2:41–2:44 p.m. | E-mini and SPY each fall about 3% in four minutes | [EMPIRICAL FINDING] |
| 2:41–2:45:27 p.m. | E-mini falls more than 5%; SPY more than 6% | [EMPIRICAL FINDING] |
| 2:45:28 p.m. | CME Stop Logic pauses E-mini trading for 5 seconds; low printed at 1056 | [EMPIRICAL FINDING] |
| 2:45:33 p.m. | E-mini trading resumes; recovery begins | [EMPIRICAL FINDING] |
| 2:40–3:00 p.m. | More than 20,000 trades in more than 300 securities (many of them ETFs) execute 60% or more away from 2:40 prices; some at $0.01 or $100,000 (stub quotes); later broken | [EMPIRICAL FINDING] |
| ~3:00 p.m. | Most securities back to "consensus" prices | [EMPIRICAL FINDING] |
| 3:08 p.m. | E-mini back near its pre-drop level | [EMPIRICAL FINDING] |
| Close | Major indices about 3% lower on the day | [EMPIRICAL FINDING] |

- **Time-zone note:** the report's summary does not state a zone, and the one figure it labels explicitly is marked "time is in CT". The surrounding times line up with NYSE hours in ET, so this file reads them as ET: 2:32 p.m. ET = 1:32 p.m. CT **[PLAUSIBLE INTERPRETATION]**. Confirm against the report body before using the times to the second.

**6. Plausible mechanisms**
- Liquidity was already thin → a large price-insensitive, volume-paced seller met falling depth → the algorithm's volume target rose as HFT "hot potato" volume rose. That made the order *more* aggressive as the market fell **[EMPIRICAL FINDING]** (the report's narrative).
- Cross-market arbitrage carried E-mini selling into SPY and individual stocks. Market makers then withdrew or fell back to stub quotes → prints at absurd prices **[EMPIRICAL FINDING]**.
- The 5-second Stop Logic pause gave liquidity time to return **[EMPIRICAL FINDING]**. Futures halt and price-limit rules are in `D-003-05-options-and-futures-mechanics.md`.

**7. Alternative explanations**
- The European debt news alone does not explain a 5–6% fall in minutes followed by a quick recovery **[PLAUSIBLE INTERPRETATION]**.
- Later work, including a CFTC Office of the Chief Economist paper listed in the search results (`oce_flashcrash0314.pdf`, search result only), and outside critics put more weight on HFT behaviour or order-book imbalance than on the single sell order. The causal weighting is still debated **[UNVERIFIED]** (not read for this file).

**8. Evidence for / against**
- *For the liquidity-cascade reading:* the report's depth figures, the HFT inventory flip and the recovery after a 5-second pause **[EMPIRICAL FINDING]**.
- *Against a pure "one seller" story:* the same type of hedge, executed in a calm market, would likely not have done this. The pre-existing stress was a necessary condition **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- Price can move far without new fundamental information when **depth vanishes**.
- For futures key levels: a level "holding" or "breaking" in a liquidity vacuum tells you about *who is quoting*, not about value.
- ETFs and stocks with stub quotes were the worst hit. Stop orders converted to market orders filled at those prices (intraday mechanics: `D-003-06-intraday-market-behavior.md`).

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On days when E-mini top-of-book depth in the first hours is in the bottom decile of its 60-day range, the next-hour realised range of ES is larger than on normal-depth days, after controlling for VIX level.
- **Data needed:** CME market-depth (MBP) history for ES, 1-minute ES OHLC, VIX daily. Cost note: depth data is a paid CME DataMine product; Kevin's existing platforms may only give live depth.

---

### C02 — Wage-growth scare to "Volmageddon" (Fri 2 Feb – Mon 5 Feb 2018)

**Domains:** macro release, Treasury yields, volatility/inverse-vol products, intraday · **Types:** T1, T5, T7

**1. Pre-event conditions**
- The VIX closed at 11.08 on 26 Jan 2018 and rose through the following week (FRED `VIXCLS`) **[VERIFIED FACT]**.
- The 10-year yield had risen from about 2.4% at the start of 2018 to a four-year high of 2.85% on 2 Feb, per CNN ([CNN, 5 Feb 2018](https://money.cnn.com/2018/02/05/investing/stock-market-today-dow-jones/)) **[VERIFIED FACT] (secondary)**. FRED `DGS10` shows 2.84% on 2 Feb **[VERIFIED FACT]**.
- The inverse-VIX ETN XIV held about $1.8 billion in assets at end-January ([ETF.com](https://www.etf.com/sections/news/vix-etns-closure-accelerated)) **[VERIFIED FACT] (secondary)**.

**2. Information available at the time**
- The January jobs report, released 2 Feb at 7:30 a.m. CT (8:30 a.m. ET), first-reported ([BLS archive](https://www.bls.gov/news.release/archives/empsit_02022018.htm)) **[VERIFIED FACT]**:
  - Payrolls +200,000.
  - Unemployment 4.1%.
  - Average hourly earnings +9 cents to $26.74; **+2.9% over the year**.
- Same day, per CNBC ([CNBC, 2 Feb 2018](https://www.cnbc.com/amp/2018/02/02/us-futures-move-lower-as-investors-worry-about-rising-yields.html)) **[VERIFIED FACT] (secondary)**:
  - Apple fell 4.4% after margin guidance below expectations.
  - Alphabet fell 5.3% after an EPS miss.
  - Exxon reported weaker-than-expected earnings and energy was the worst sector.
  - Amazon hit an all-time high.

**3. Expectations**
- Payrolls: 180,000 expected (Reuters poll, per CNBC) **[VERIFIED FACT] (secondary)**.
- Wage-growth consensus: not stated in the sources read **[UNVERIFIED]**.
- Market-implied rate path: not retrieved **[UNVERIFIED]**.

**4. Actual event**
- Payrolls beat; wage growth of 2.9% y/y was described in coverage as the strongest in years. The exact "strongest since" claim was not checked **[UNVERIFIED]**.
- After the close on 5 Feb, XIV's indicative value fell by more than 80% in a day, an "acceleration event" under its terms. Credit Suisse moved to redeem it. ETF.com reported a last trading day of 20 Feb, but Nasdaq's notice says trading halted after the close on Thu 15 Feb, with cash equal to the 15 Feb closing indicative value paid on 21 Feb ([Nasdaq Trader ETA2018-13](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13)) **[VERIFIED FACT]**; the exchange notice wins (see D-003-07 §10.1, D-003-09 F8 §8). The Credit Suisse release now redirects to UBS and could not be read **[UNVERIFIED]** (primary text; D-003-07 used a reproduction).

**5. Timestamped reactions**

| When | Market | Level / move | Label |
|---|---|---|---|
| 2 Feb close | Dow | −665.75 to 25,520.96 | [VERIFIED FACT] (secondary, CNBC) |
| 2 Feb close | S&P 500 | −2.1% to 2,762.13 | [VERIFIED FACT] (secondary) |
| 2 Feb close | Nasdaq | −1.96% to 7,240.95 | [VERIFIED FACT] (secondary) |
| 2 Feb close | VIX | 17.31 (from 13.47 on 1 Feb) | [VERIFIED FACT] (FRED) |
| 5 Feb, 3:00 p.m. ET (2:00 p.m. CT) | Dow | down about 800 | [VERIFIED FACT] (secondary, CNN) |
| 5 Feb, final hour | Dow | intraday low −1,597 | [VERIFIED FACT] (secondary, CNN) |
| 5 Feb close | Dow | −1,175 (−4.6%) | [VERIFIED FACT] (secondary, CNN) |
| 5 Feb close | VIX | 37.32, +115.6% vs 17.31 (CNN: "record 116%") | [VERIFIED FACT] (FRED) |
| 5 Feb close | 10-year (DGS10) | 2.77%, down from 2.84% | [VERIFIED FACT] (FRED) |

**6. Plausible mechanisms**
- **Day 1 (2 Feb):**
  - Faster wages → higher expected inflation and Fed path → higher yields → lower equity valuations.
  - This is the "conventional" chain, and the direction matched (T1) **[PLAUSIBLE INTERPRETATION]**.
  - Mechanism detail: `D-003-01-macroeconomic-catalysts.md` (AHE) and `D-003-04-intermarket-and-sector-rotation.md` (rates and equity multiples).
- **Day 2 (5 Feb):** the move turned into a volatility event.
  - Short-volatility products (XIV, SVXY) must buy VIX futures when VIX rises, to rebalance their daily-reset exposure.
  - The rebalancing was concentrated near the close → buying pressure in VIX futures → higher VIX → more rebalancing.
  - Augustin, Cheng and Van den Bergen (2021) analyse this rebalancing-and-concentration loop and compare it to portfolio insurance ([FAJ abstract via RePEc](https://ideas.repec.org/a/taf/ufajxx/v77y2021i3p35-51.html)) **[EMPIRICAL FINDING]**.
  - Daily-reset compounding mechanics: `D-003-07-inverse-etf-mechanics.md`.
- **Unexpected yield–equity combination (T5):**
  - On Friday, yields up and stocks down (the "rates scare" regime).
  - On Monday, yields *down* and stocks down far more (flight to quality).
  - The sign of the yield–equity relationship flipped within one session **[VERIFIED FACT]** (FRED closes) / **[PLAUSIBLE INTERPRETATION]** (reason).

**7. Alternative explanations**
- Mega-cap earnings disappointments on the same Friday (Apple, Alphabet, Exxon) could explain part of the drop. That is T7: the jobs report and earnings arrived together **[PLAUSIBLE INTERPRETATION]**.
- A crowded, stretched market "due for a correction" (analysts quoted by CNN). This is trading-community belief, not evidence.

**8. Evidence for / against**
- *For the vol-product feedback loop:* the timing (the late-session collapse) and the XIV acceleration fit the rebalancing account **[EMPIRICAL FINDING]**.
- *Against "wages caused the crash":* the 10-year *fell* on 5 Feb, so a pure rates-repricing story does not explain Monday **[VERIFIED FACT]** (FRED) / **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- A macro surprise can be the **spark** while a positioning or product structure is the **fuel**.
- If you hold leveraged or inverse products overnight, their daily-reset mechanics can produce losses that do not match the underlying's move (see `D-003-07-inverse-etf-mechanics.md`).
- Check whether yields and equities move the *same* way or *opposite* ways on a sell-off day. It tells you which regime you are in.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On days when VIX rises more than 50% from the prior close, a disproportionate share of the S&P 500's daily decline occurs in the last 60 minutes, compared with other down days of similar size.
- **Data needed:** 1-minute ES or SPY bars (thinkorswim/TradingView export), daily VIX (FRED `VIXCLS`), and a list of event days.

---

### C03 — "Autopilot" FOMC, Christmas Eve low, December 26 rebound, January 4 pivot (19 Dec 2018 – 4 Jan 2019)

**Domains:** Fed policy, macro release, stock catalyst, intraday · **Types:** T2, T5, T7

**1. Pre-event conditions**
- Q4 2018 sell-off, with several background issues in coverage: US–China trade dispute, a looming partial shutdown, concern about global growth ([NPR, 26 Dec 2018](https://www.npr.org/2018/12/26/680119113/after-big-losses-investors-keep-a-look-out-for-santa-claus-rally)) **[VERIFIED FACT] (secondary)**.

**2. Information available at the time (19 Dec)**
- The FOMC raised the target range by 25 bp to **2¼–2½%** **[VERIFIED FACT]** ([press conference transcript](https://www.federalreserve.gov/mediacenter/files/fomcpresconf20181219.pdf)).
- Per CNN, most officials projected only two hikes in 2019 and the Fed cut its 2019 growth forecast ([CNN, 19 Dec 2018](https://amp.cnn.com/cnn/2018/12/19/investing/stock-market-today-dow)) **[VERIFIED FACT] (secondary)**.
- In the press conference, Powell said: "we would effectively have the balance sheet runoff on automatic pilot" **[VERIFIED FACT]** (transcript).

**3. Expectations**
- The hike itself was broadly expected, per coverage. The exact market-implied probability was not retrieved **[UNVERIFIED]**.

**4. Actual event and follow-on catalysts**
- **19 Dec:** a hike plus fewer projected 2019 hikes. On paper this was a *dovish* shift in the dots, delivered with a message that QT would continue unchanged.
- **24 Dec:** the Dow fell nearly 3%, per NPR. Before that, Treasury Secretary Mnuchin had met the CEOs of the six largest banks and tweeted that banks had "ample liquidity". The response was widely seen as bungled (NPR) **[VERIFIED FACT] (secondary)**.
- **26 Dec:** White House adviser Hassett said Powell's job was "100 percent" safe (NPR) **[VERIFIED FACT] (secondary)**.
- **4 Jan 2019:** December payrolls +312,000, beating forecasts. At the American Economic Association meeting, Powell said "we will be patient as we watch to see how the economy evolves" ([Fortune, 4 Jan 2019](https://fortune.com/2019/01/04/dow-surges-750-points-strong-hiring-data-fed-chair/)) **[VERIFIED FACT] (secondary)**. The BLS archive text for that release was not read **[UNVERIFIED]** (first-reported AHE/unemployment cross-check).

**5. Timestamped reactions**

| When | Market | Level / move | Label |
|---|---|---|---|
| 19 Dec, before the 2:00 p.m. ET (1:00 p.m. CT) statement | Dow | up as much as 382 | [VERIFIED FACT] (secondary, CNN) |
| 19 Dec close | Dow / S&P / Nasdaq | −352 (−1.5%) / −1.5% / −2.2% | [VERIFIED FACT] (secondary, CNN) |
| 19 Dec close | 10-year (DGS10) | 2.77% vs 2.82% on 18 Dec | [VERIFIED FACT] (FRED) |
| 24 Dec close | Dow | nearly −3% | [VERIFIED FACT] (secondary, NPR) |
| 26 Dec close | Dow | +1,086.25 (nearly 5%); Nasdaq +5.8% | [VERIFIED FACT] (secondary, NPR) |
| 4 Jan close | Dow / S&P / Nasdaq | 24,433.16 (+3.3%) / 2,531.94 (+3.4%) / 6,738.86 (+4.3%) | [VERIFIED FACT] (secondary, Fortune) |
| 4 Jan close | 10-year (DGS10) | 2.67% vs 2.56% on 3 Jan | [VERIFIED FACT] (FRED) |

- CNN said the selloff "deepened" during the press conference. The minute-by-minute path was not retrieved **[UNVERIFIED]** (intraday magnitudes).

**6. Plausible mechanisms**
- The market heard the press conference as *inflexible* (QT on "automatic pilot") even though the dots were lower. The tone of the message outweighed the projections **[PLAUSIBLE INTERPRETATION]**.
- **Yield–equity combination (T5):** on a "hawkish" day you might expect yields up and stocks down. Instead the 10-year *fell* while stocks fell **[VERIFIED FACT]** (FRED). That pattern fits a growth-scare or policy-mistake reading (the Fed tightening into weakness) better than an inflation reading **[PLAUSIBLE INTERPRETATION]**. Framework: `D-003-04-intermarket-and-sector-rotation.md`.
- **4 Jan:** strong data *and* a dovish Fed together. That is the rare case where good news and policy relief point the same way **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- A thin holiday market, tax-loss selling, the government shutdown, the Defense Secretary's resignation and trade headlines all overlapped (NPR lists several) (T7).
- The 26 Dec rebound could be oversold mean-reversion or year-end flows rather than Hassett's comment **[PLAUSIBLE INTERPRETATION]**.

**8. Evidence for / against**
- *For "Fed communication mattered":* the turn from an early rally to a loss on 19 Dec happened in the statement and press-conference window (CNN) **[VERIFIED FACT] (secondary)**.
- *Against a single-cause story:* the 24–26 Dec swing had several political catalysts and no Fed event.

**9. Educational takeaway**
- On FOMC days, the press conference can reverse the statement-time reaction (session mechanics: `D-003-06-intraday-market-behavior.md`).
- Read the **10-year** alongside the indices. Stocks down with long yields down suggests "growth scare / policy error". Stocks down with long yields up suggests "inflation / term premium".

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On FOMC days, the sign of the ES move from 1:00 p.m. CT to 1:30 p.m. CT (statement to press-conference start; the 1:30 p.m. CT start is convention, **[UNVERIFIED]** per D-003-01 §B1 — check each transcript) does not predict the sign of the move from 1:30 p.m. CT to 3:00 p.m. CT better than chance.
- **Data needed:** a list of FOMC dates with press conferences (federalreserve.gov calendars), 1-minute ES bars.

---

### C04 — The repo-rate spike (Mon 16 – Tue 17 Sep 2019)

**Domains:** Treasury/funding liquidity, Fed operations · **Types:** T2 (relative to the belief that "liquidity crisis = stocks fall"), T7

**1. Pre-event conditions**
- Reserves were at a multi-year low. A Fed staff note puts the lowest reading at $1.34 trillion, the lowest since 2012 ([FEDS Notes, 27 Feb 2020](https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html)) **[EMPIRICAL FINDING]**.
- The backdrop was balance-sheet normalisation plus heavy Treasury issuance **[EMPIRICAL FINDING]**.

**2. Information available at the time**
- Mid-September corporate tax payments were due 16 Sep. They moved cash from bank and money-fund accounts to the Treasury's account at the Fed **[EMPIRICAL FINDING]**.
- About $54 billion of coupon Treasuries settled on 16 Sep, increasing dealer financing needs **[EMPIRICAL FINDING]**.
- The FOMC was meeting 17–18 Sep (the policy decision fell inside this window).
- Separately, oil was in the news after a weekend attack on Saudi facilities. A search-result headline from 17 Sep reads "Wall Street rises as oil fears recede, market awaits Fed" (search result only) **[UNVERIFIED]** (details not read).

**3. Expectations**
- The scheduled tax date and settlement were known in advance. That they would cause a spike was *not* widely expected; the Fed note calls the size unusual at low reserve levels **[EMPIRICAL FINDING]**.

**4. Actual event**
- SOFR rose to 2.43% on 16 Sep and "to above 5 percent" on 17 Sep. EFFR printed 2.30% on 17 Sep, *above* the 2–2¼% target range **[EMPIRICAL FINDING]** (FEDS Note).
- Reserves fell about $100–120 billion over two business days **[EMPIRICAL FINDING]**.
- **17 Sep:** the New York Fed announced an overnight repo operation of up to **$75 billion**. It was scheduled for 9:30–9:45 a.m. ET, delayed by technical problems to **9:55–10:10 a.m. ET (8:55–9:10 a.m. CT)**, with the stated purpose "to help maintain the federal funds rate within the target range" ([NY Fed statement](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917)) **[VERIFIED FACT]**. It added about $53 billion of reserves (FEDS Note) **[EMPIRICAL FINDING]**.
- Follow-up: repo operations every morning that week; a 5 bp technical IOER adjustment on 19 Sep; on 11 Oct, about $60 billion per month of T-bill purchases (FEDS Note) **[EMPIRICAL FINDING]**.

**5. Timestamped reactions**

| Date | S&P 500 close (FRED) | Change | Label |
|---|---|---|---|
| 13 Sep (Fri) | 3,007.39 | — | [VERIFIED FACT] |
| 16 Sep (Mon) | 2,997.96 | −0.31% | [VERIFIED FACT] |
| 17 Sep (Tue) | 3,005.70 | +0.26% | [VERIFIED FACT] |
| 18 Sep (Wed) | 3,006.73 | +0.03% | [VERIFIED FACT] |
| 20 Sep (Fri) | 2,992.07 | — | [VERIFIED FACT] |

- 10-year (DGS10): 1.84% on 16 Sep, 1.81% on 17 Sep **[VERIFIED FACT]** (FRED).

**6. Plausible mechanisms**
- Reserves near the level where banks stop lending them freely → a predictable cash drain (taxes plus settlement) → inelastic repo demand → a price spike.
- Banks did not step in despite higher rates. The note cites uncertainty, the temporary nature of the spike and supervisory, regulatory and internal risk-management frictions **[EMPIRICAL FINDING]**.
- Plumbing detail (TGA, reserves, RRP): `D-003-01-macroeconomic-catalysts.md` (liquidity section) and `D-003-03-market-participants.md`.

**7. Alternative explanations for the *equity* non-reaction**
- The Fed responded within hours, so the stress never reached risk assets **[PLAUSIBLE INTERPRETATION]**.
- Equity traders were focused on the FOMC decision and on oil **[PLAUSIBLE INTERPRETATION]** (the oil link is UNVERIFIED in detail).

**8. Evidence for / against**
- *For "the plumbing matters":* the Fed changed its balance-sheet policy within four weeks (bill purchases) **[EMPIRICAL FINDING]**.
- *Against "repo stress = equity crash":* the S&P 500's daily moves stayed within ±0.31% across the spike **[VERIFIED FACT]** (FRED).

**9. Educational takeaway**
- Funding-market stress is a **slow variable** for equities. It matters when it changes Fed balance-sheet policy (QT pace, bill purchases), not necessarily on the day.
- "Liquidity" means different things in different markets. Repo-market liquidity is not the same as order-book depth in ES.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Daily spikes in SOFR minus the IORB/IOER rate above a fixed threshold are not followed by abnormal next-5-day S&P 500 returns, unless the Fed announces a balance-sheet change within that window.
- **Data needed:** FRED `SOFR`, `IORB` (and the earlier `IOER`), `SP500`; the Fed's press-release archive.

---

### C05 — Emergency cuts that were sold (Tue 3 Mar and Sun 15 – Mon 16 Mar 2020)

**Domains:** Fed policy, Treasury, futures limits, intraday · **Types:** T2, T7

**1. Pre-event conditions**
- COVID-19 was spreading outside China. In the prior week, several Fed officials had seen no urgent need to cut. Powell said on 3 Mar "we have seen a broader spread of the virus" since then (AP via [KOMO](https://komonews.com/news/nation-world/dow-sinks-29-after-rate-cut-fails-to-stem-markets-dread-03-03-2020)) **[VERIFIED FACT] (secondary)**.
- 10-year yield: 1.10% on 2 Mar (FRED `DGS10`) **[VERIFIED FACT]**.

**2. Information available at the time**
- **3 Mar:** an unscheduled 50 bp cut announced at **10:00 a.m. ET (9:00 a.m. CT)** (AP) **[VERIFIED FACT] (secondary)**; the time is also stamped on the [Fed release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm) read for D-003-01 §B3.1 **[VERIFIED FACT]**.
- **15 Mar (Sunday):** at **5:00 p.m. EDT (4:00 p.m. CDT)** the FOMC cut to **0–¼%** and said it would increase holdings of Treasuries by at least $500 billion and agency MBS by at least $200 billion ([Fed press release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm)) **[VERIFIED FACT]**.

**3. Expectations**
- Between meetings: there was no consensus survey for an emergency cut. Market-implied cut probabilities were not retrieved **[UNVERIFIED]**.

**4. Actual event**
- The 50 bp cut on 3 Mar was the "steepest since 2008" (AP) **[VERIFIED FACT] (secondary)**.
- The 15 Mar package added zero rates plus large-scale asset purchases.

**5. Timestamped reactions**

| When | Market | Move | Label |
|---|---|---|---|
| 3 Mar, minutes after 10:00 a.m. ET | S&P 500 | +1.5%; gains gone "within about 15 minutes" | [VERIFIED FACT] (secondary, AP) |
| 3 Mar, mid-afternoon low | S&P 500 | −3.7% | [VERIFIED FACT] (secondary, AP) |
| 3 Mar close | Dow / S&P / Nasdaq | −785.91 (−2.9%) / −86.86 (−2.8%) to 3,003.37 / −268.07 (−3.0%) | [VERIFIED FACT] (secondary, AP) |
| 3 Mar | 10-year | briefly below 1% for the first time; settled 1.01% (AP); DGS10 1.02% | [VERIFIED FACT] (secondary + FRED) |
| 15 Mar, Sunday night | Stock-index futures | "limit down" (5%); Dow futures off more than 1,000 | [VERIFIED FACT] (secondary, CNBC) — exact time UNVERIFIED |
| 16 Mar | Cash market | circuit-breaker halt (the third in about two weeks); time not stated in source | [VERIFIED FACT] (secondary, PBS/AP) / time UNVERIFIED |
| 16 Mar close | Dow / S&P / Nasdaq | −2,997.10 (−12.9%) / −324.89 (−12.0%) to 2,386.13 / −970.28 (−12.3%) | [VERIFIED FACT] (secondary, PBS/AP) |
| 16 Mar, last 30 minutes | Indices | losses accelerated after the President said the economy may be headed for recession | [VERIFIED FACT] (secondary, PBS/AP) |
| 16 Mar | 10-year | 0.73% (AP; DGS10 also 0.73%) | [VERIFIED FACT] |

**6. Plausible mechanisms**
- A rate cut cannot fix a supply/health shock. AP quoted the logic that cuts "can't reopen shut factories" **[PLAUSIBLE INTERPRETATION]**.
- **Signalling:** an emergency move read as "the Fed knows something worse" (AP lists this reading) **[PLAUSIBLE INTERPRETATION]**.
- **Sell-the-news:** after the policy card was played, the remaining risk was unhedged virus risk **[PLAUSIBLE INTERPRETATION]**.
- Futures price limits and equity circuit breakers: `D-003-05-options-and-futures-mechanics.md` and `D-003-06-intraday-market-behavior.md`.

**7. Alternative explanations**
- Forced deleveraging across assets in March 2020 (dash for cash) could explain price action regardless of policy news. This was not researched for this file **[UNVERIFIED]**.
- Health-news flow (case counts, travel bans) during the same sessions (T7).

**8. Evidence for / against**
- *For "the cut was overwhelmed by the shock":* the initial +1.5% pop faded within about 15 minutes on 3 Mar **[VERIFIED FACT] (secondary)**.
- *Against "the Fed is irrelevant":* this file does not cover later facilities (for example the 23 Mar 2020 announcements). The eventual market bottom is outside its scope **[UNVERIFIED]**.

**9. Educational takeaway**
- Convention says rate cuts are bullish for stocks. That assumes the problem is the *price of money*. When the problem is something rates cannot fix, a cut can be read as a distress signal.
- Watch the first 15–30 minutes after an unscheduled policy action. An initial pop that cannot hold is information.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Across inter-meeting (unscheduled) Fed cuts since 1990, the S&P 500 return from announcement to close is more often negative than its return from the same clock time to close on scheduled-meeting cut days.
- **Data needed:** the Fed's historical press releases (dates and times), intraday S&P data for older events (likely a paid source). Expect a small sample.

---

### C06 — GameStop: squeeze, broker restrictions and reversal (11 Jan – early Feb 2021)

**Domains:** stock catalyst, short interest, options, clearing/liquidity, intraday · **Types:** T3, T7

**1. Pre-event conditions**
- GME short interest peaked at 109.26% of shares outstanding on 31 Dec 2020. The SEC staff report also cites January short interest of 122.97% of float ([SEC staff report, Oct 2021](https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf)) **[EMPIRICAL FINDING]**.

**2. Information available at the time**
- 11 Jan 2021: board-change news involving Ryan Cohen. Intraday high of $20.65 that day; the 12 Jan close is given as $19.95 **[EMPIRICAL FINDING]** (SEC report).
- Public social-media discussion and options activity were visible. Short-interest data is published with a lag (FINRA twice-monthly; mechanics in `D-003-02-stock-catalysts.md`).

**3. Expectations**
- There was no consensus expectation. This was a positioning and sentiment event.

**4. Actual event — price path (SEC staff report)**

| Date | Price | Label |
|---|---|---|
| 12 Jan close | $19.95 | [EMPIRICAL FINDING] |
| 22 Jan | rose from $43 to $72 in about three hours; close $65.01 | [EMPIRICAL FINDING] |
| 27 Jan close | $347.51 | [EMPIRICAL FINDING] |
| 28 Jan intraday high | $483.00 | [EMPIRICAL FINDING] |
| by 3 Feb | below $100 | [EMPIRICAL FINDING] |

**5. Timestamped reactions — clearing and broker actions (SEC staff report)**
- **27 Jan:** NSCC made intraday margin calls of $6.9 billion across 36 members. Total required margin reached $25.5 billion **[EMPIRICAL FINDING]**.
- **28 Jan:**
  - Several brokers restricted new purchases (position-closing only) in GME and other stocks.
  - One clearing broker's restriction on AMC, GME and KOSS was lifted at **2:55 p.m.** (zone as in the report; read as ET = 1:55 p.m. CT) **[PLAUSIBLE INTERPRETATION]**.
  - NSCC waived a special charge for members on 28 Jan and removed the waiver on 2 Feb **[EMPIRICAL FINDING]**.

**6. Plausible mechanisms**
- Sentiment-driven buying in a heavily shorted stock → forced covering by some shorts → higher price → more attention.
- **But:** SEC staff found that buying by short sellers was a "small fraction" of overall buy volume. They concluded positive sentiment, not covering, sustained the rise **[EMPIRICAL FINDING]**.
- Clearing-margin spikes → broker purchase restrictions → buy-side demand removed → price reversal **[PLAUSIBLE INTERPRETATION]** (the restrictions are documented; their share of the reversal is not quantified in the parts read).

**7. Alternative explanations**
- **"Gamma squeeze"** (dealers buying stock to hedge short calls). SEC staff "did not find evidence of a gamma squeeze". Options-volume growth was mostly put buying, and market makers were *buying* calls rather than writing them **[EMPIRICAL FINDING]**. This directly contradicts a widely repeated trading-community story. Theory: `D-003-05-options-and-futures-mechanics.md`.

**8. Evidence for / against**
- *For sentiment:* the price was sustained for weeks while short interest was already falling (from 22–27 Jan onward, per the report) **[EMPIRICAL FINDING]**.
- *Against "short squeeze as main driver":* the staff findings above.
- *Limit:* the SEC report is one analysis. Academic critiques exist (for example the CLS Blue Sky piece in the search results, not read) **[UNVERIFIED]**.

**9. Educational takeaway**
- A stock catalyst (here, board change plus extreme short interest) can launch momentum that **fails** when the *market structure* (clearing margins, broker restrictions) removes buyers. That failure had nothing to do with fundamentals.
- Do not accept "gamma squeeze" or "short squeeze" labels without positioning evidence.
- For momentum entries in crowded names: the risk of a halt, restriction or clearing-driven liquidity shock is part of position sizing (`D-003-02-stock-catalysts.md`, halts and short squeezes).

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Among US stocks with short interest above 50% of float that gain more than 100% within 5 sessions, the median 20-session forward return from the 5-day peak is negative.
- **Data needed:** FINRA short-interest files (twice-monthly), daily OHLC for the universe, a float source. Note the survivorship and delisting bias.

### C07 — May CPI, the WSJ report and the 75 bp hike (Fri 10 – Thu 16 Jun 2022)

**Domains:** macro release, Fed policy, Treasury yields · **Types:** T1 (CPI day and 16 Jun), T2 (FOMC day), T7

**1. Pre-event conditions**
- The Fed had hiked 50 bp in May. Powell said a 50 or 75 bp move was possible in July, so this was not a quiet regime.
- 2-year yield: 2.83% on 9 Jun (FRED `DGS2`) **[VERIFIED FACT]**.

**2. Information available at the time**
- **10 Jun, 7:30 a.m. CT (8:30 a.m. ET):** May CPI, first-reported ([BLS archive](https://www.bls.gov/news.release/archives/cpi_06102022.htm)) **[VERIFIED FACT]**:
  - Headline +1.0% m/m, 8.6% y/y.
  - Core +0.6% m/m, 6.0% y/y.
- **13 Jun (Monday afternoon):** the WSJ reported that officials were "entertaining the idea of a 75 basis point increase" ([CNBC, 13 Jun 2022](https://www.cnbc.com/2022/06/13/fed-reportedly-may-hike-rates-by-three-quarters-of-a-point-this-week.html)) **[VERIFIED FACT] (secondary)**. The calendar date is inferred from "Monday" before the 14–15 Jun meeting **[PLAUSIBLE INTERPRETATION]**.
- **15 Jun:** the FOMC raised rates by 75 bp. Powell said the Committee had reacted to "the CPI data and also some data on inflation expectations late last week" ([transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf)) **[VERIFIED FACT]**.

**3. Expectations**
- CPI consensus for May: not in the sources read **[UNVERIFIED]**.
- Before the WSJ report, CNBC said 50 bp "remains the most likely case". By 15 Jun, NBC said traders expected 75 bp **[VERIFIED FACT] (secondary)**.
- FedWatch probabilities were not retrieved **[UNVERIFIED]**. The key point: **the expectation moved from 50 to 75 bp over the weekend and Monday, before the meeting.**

**4. Actual event**
- 75 bp, the largest since 1994. Powell said: "I do not expect moves of this size to be common" **[VERIFIED FACT]** (transcript). He also flagged "either a 50 basis point or a 75 basis point increase" for July (NBC) **[VERIFIED FACT] (secondary)**.

**5. Timestamped reactions**

| Date | Market | Level / move | Label |
|---|---|---|---|
| 10 Jun | 2-year (DGS2) | 3.06% (from 2.83%) | [VERIFIED FACT] (FRED) |
| 13 Jun | 2-year | DGS2 3.40%; CNBC: 3.34%, "nearly 30 bp" jump; 10-year 3.37% (+21 bp) | [VERIFIED FACT] (FRED + secondary) |
| 14 Jun | S&P 500 | about 21% below its January record (bear market) | [VERIFIED FACT] (secondary, NBC) |
| 15 Jun close | Dow / S&P / Nasdaq | +303.70 to 30,668.53 / +1.46% to 3,789.99 / +2.5% to 11,099.15 | [VERIFIED FACT] (secondary, NBC) |
| 15 Jun | 2-year (DGS2) | 3.20% (from 3.45%) | [VERIFIED FACT] (FRED) |
| 16 Jun close | S&P 500 | −3.2% to 3,667 | [VERIFIED FACT] (secondary, Morgan Stanley) |
| 16 Jun | 2-year (DGS2) | 3.14% | [VERIFIED FACT] (FRED) |

**6. Plausible mechanisms**
- **CPI day (T1):** hot core → higher expected Fed path → higher 2-year yield → lower equities. That is the conventional chain (detail in `D-003-01-macroeconomic-catalysts.md`, CPI).
- **FOMC day (T2):** the biggest hike in 28 years and stocks *rallied*.
  - The hike was priced *before* the meeting (the WSJ report plus repricing).
  - The marginal news was "not common", a softer message than feared.
  - The 2-year *fell* 25 bp on the day **[VERIFIED FACT]** (FRED) / **[PLAUSIBLE INTERPRETATION]** (cause).
- **16 Jun (back to T1):** other central banks tightened (Morgan Stanley's note cites the BoE and SNB) → global tightening → equities down. The 2-year fell slightly, which is consistent with growth worries, but the source did not cite recession **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- A relief rally from oversold, bear-market conditions after five straight down days (NBC) **[PLAUSIBLE INTERPRETATION]**.
- Option and volatility dynamics after the event (implied vol falling once the event passed). These were not measured here **[UNVERIFIED]** (see `D-003-05-options-and-futures-mechanics.md` for the vol-crush mechanism).

**8. Evidence for / against**
- *For "the surprise was absorbed in advance":* the 2-year moved more on 10 and 13 Jun than on 15 Jun, and in the opposite direction on 15 Jun **[VERIFIED FACT]** (FRED).
- *Against reading 15 Jun as a lasting signal:* the full reversal the next day.

**9. Educational takeaway**
- **Size of the move is not the surprise; the surprise is the difference from what was priced.**
- An important leak or guided report (here, the WSJ) can be the real catalyst, days before the official event.
- A post-FOMC rally can be gone within 24 hours. Treat it as conditional information, not a regime change.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On FOMC days, the S&P 500's close-to-close return is more strongly related to the change in the 2-year yield on the day than to the size of the rate change announced.
- **Data needed:** FOMC decision dates and sizes (federalreserve.gov), FRED `DGS2`, `SP500`.

---

### C08 — Jackson Hole: "some pain" (Fri 26 Aug 2022)

**Domains:** Fed communication, macro release (PCE), sector reaction, intraday · **Types:** T1, T7 (minor)

**1. Pre-event conditions**
- The market had rallied from the June low (C07). There was debate about whether the Fed would "pivot". Not researched quantitatively here **[UNVERIFIED]**.

**2. Information available at the time**
- **7:30 a.m. CT (8:30 a.m. ET):** July PCE data. CNBC reported the PCE price index −0.1% m/m and +6.3% y/y, against expectations of flat and 6.4%. Personal income +0.2% vs 0.6% expected ([CNBC, 26 Aug 2022](https://www.cnbc.com/2022/08/25/stock-market-futures-open-to-close-news.html)) **[VERIFIED FACT] (secondary)**. The BEA first-release text was not read **[UNVERIFIED]** (first-reported cross-check).
- **9:00 a.m. CT (10:00 a.m. ET):** Powell's speech ([Fed text](https://www.federalreserve.gov/newsevents/speech/powell20220826a.htm)) **[VERIFIED FACT]**:
  - "my remarks will be shorter, my focus narrower, and my message more direct".
  - Policy "will also bring some pain to households and businesses".
  - "We will keep at it until we are confident the job is done".

**3. Expectations**
- There is no consensus for a speech. The 2-year was "slightly lower at 2.38%" before the speech (CNBC). Note that this differs from FRED's DGS2 of 3.37% for that date, so the 2.38% is probably a typo in the source **[UNVERIFIED]** (pre-speech level). Treat the news figure as unreliable.

**4. Actual event**
- A short, direct speech that rejected an early pivot.

**5. Timestamped reactions**

| When | Market | Move | Label |
|---|---|---|---|
| Open | S&P / Nasdaq / Dow | −0.03% / −0.08% / +0.21% | [VERIFIED FACT] (secondary, CNBC) |
| ~9:42 a.m. CT (10:42 a.m. ET) | Communication services sector | −2.5% (Alphabet nearly −4%) | [VERIFIED FACT] (secondary, CNBC) |
| Close | Dow / S&P / Nasdaq | −1,008.38 (−3.03%) to 32,283.40 / −3.37% to 4,057.66 / −3.94% to 12,141.71 | [VERIFIED FACT] (secondary, CNBC) |
| Close | 2-year (DGS2) | 3.37% vs 3.35% on 25 Aug | [VERIFIED FACT] (FRED) |

- A Wolfe Research quote in CNBC says the 2-year and March 2023 fed funds futures were up "roughly 0.5%". It is unclear whether that means percent or a yield change, and FRED shows only +2 bp close-to-close **[UNVERIFIED]**.

**6. Plausible mechanisms**
- Hawkish communication → higher expected terminal rate and less hope of cuts → lower valuations, with long-duration (growth/tech) stocks hit hardest. The sector order (communication services, Nasdaq worst) fits the duration channel **[PLAUSIBLE INTERPRETATION]** (`D-003-04-intermarket-and-sector-rotation.md`).

**7. Alternative explanations**
- A late-August, low-liquidity Friday with weekend-risk reduction. The "broadened and accelerated into the close" description fits intraday de-risking **[PLAUSIBLE INTERPRETATION]**.
- The soft PCE print did **not** produce a rally. A softer inflation number was outweighed by policy guidance, which is a counterexample to "soft data = stocks up" (T7).

**8. Evidence for / against**
- *For the speech as the cause:* the market was flat at the open and fell after 9:00 a.m. CT (CNBC timing).
- *Against a pure rates channel:* the 2-year closed only +2 bp (FRED). The equity move may reflect a change in *pivot narrative* and risk premium more than in near-term rate pricing **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- When a scheduled data release and a scheduled speech fall in the same morning, the later, policy-defining event can dominate.
- Check what moved: the front end (rates), the long end (growth/term premium) or only equities (risk premium).

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On days with both a 7:30 a.m. CT data release and a scheduled Fed-chair speech, the ES move from the speech time to the close has a larger absolute size than the ES move from 7:30 to 8:30 a.m. CT.
- **Data needed:** the Fed speeches calendar, BLS/BEA release calendars, 1-minute ES bars.

---

### C09 — Hot core CPI (Tue 13 Sep 2022)

**Domains:** macro release, Fed expectations, Treasury yields, single stocks · **Types:** T1

**1. Pre-event conditions**
- The FOMC meeting was a week away (20–21 Sep). CNBC described a 75 bp hike as the consensus view ([CNBC](https://www.cnbc.com/amp/2022/09/12/stock-futures-are-higher-as-wall-street-awaits-key-inflation-report-.html)) **[VERIFIED FACT] (secondary)**.
- 2-year (DGS2): 3.58% on 12 Sep **[VERIFIED FACT]** (FRED).

**2. Information available at the time**
- 7:30 a.m. CT (8:30 a.m. ET), first-reported ([BLS archive](https://www.bls.gov/news.release/archives/cpi_09132022.htm)) **[VERIFIED FACT]**:
  - Headline +0.1% m/m, 8.3% y/y.
  - Core +0.6% m/m, 6.3% y/y.
  - Embargo line: "embargoed until 8:30 a.m. (ET)".

**3. Expectations (economist consensus, Dow Jones survey via CNBC)**
- Headline −0.1% m/m; core +0.3% m/m **[VERIFIED FACT] (secondary)**.
- Market-implied pricing: not retrieved **[UNVERIFIED]**. After the release, Nomura raised its September call to 100 bp (CNBC).

**4. Actual event**
- Headline +0.2 pp above consensus; core +0.3 pp above (double the expected monthly pace).

**5. Timestamped reactions**

| When | Market | Move | Label |
|---|---|---|---|
| Close | Dow | −1,276.37 (−3.94%) to 31,104.97 | [VERIFIED FACT] (secondary, CNBC) |
| Close | S&P 500 | −4.32% to 3,932.69 | [VERIFIED FACT] (secondary, CNBC) |
| Close | Nasdaq | −5.16% to 11,633.57 | [VERIFIED FACT] (secondary, CNBC) |
| Close | 2-year (DGS2) | 3.75% (+17 bp) | [VERIFIED FACT] (FRED) |
| Close | Selected stocks | Meta −9.4%, Nvidia −9.5%; homebuilders −7 to −8%; Albemarle record high | [VERIFIED FACT] (secondary, CNBC) |
| 7:30 a.m. CT print to the open | ES/NQ path | not retrieved | [UNVERIFIED] |

**6. Plausible mechanisms**
- Core surprise → higher terminal-rate expectations (front-end yields up) → lower valuations. The largest falls came in long-duration tech and in rate-sensitive housing (homebuilders) **[PLAUSIBLE INTERPRETATION]** (`D-003-01-macroeconomic-catalysts.md` for why core can outweigh headline in market interpretation).
- Positioning: equities had rallied into the print. A "soft print" narrative was being unwound. CNBC's prior-day headline was "Stock futures are higher as Wall Street awaits key inflation report" **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- None strong for the day. There was no other major scheduled event in the sources read.

**8. Evidence for / against**
- *For:* a single dominant catalyst, a large consensus miss, the expected cross-asset signature (2-year up, equities down, rate-sensitive sectors worst) **[VERIFIED FACT]** + **[PLAUSIBLE INTERPRETATION]**.
- *Against:* nothing material found.

**9. Educational takeaway**
- Convention works best when (a) the surprise is large in the component the Fed is watching (core), (b) it pushes against crowded positioning, and (c) there is no competing catalyst.
- That is the clean template. Use it to judge messier days.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** In 2022–2024, the core CPI m/m surprise (actual minus consensus) explains more of the same-day S&P 500 return than the headline surprise.
- **Data needed:** BLS archive releases (first-reported), a consensus history (a news archive or a paid calendar), FRED `SP500`. Consensus history is the hard part.

---

### C10 — Soft CPI rally (Thu 10 Nov 2022)

**Domains:** macro release, Treasury, FX, sector rotation · **Types:** T1, T6

**1. Pre-event conditions**
- 2-year (DGS2): 4.61% on 9 Nov **[VERIFIED FACT]** (FRED).
- The US midterm elections had been held on 8 Nov. The source read does not mention them **[UNVERIFIED]** (whether they mattered).

**2. Information available at the time**
- 7:30 a.m. CT (8:30 a.m. ET), October CPI first-reported ([BLS archive](https://www.bls.gov/news.release/archives/cpi_11102022.htm)) **[VERIFIED FACT]**:
  - Headline +0.4% m/m, 7.7% y/y.
  - Core +0.3% m/m, 6.3% y/y.

**3. Expectations (Dow Jones survey via NBC/CNBC)**
- Headline +0.6% m/m and 7.9% y/y ([NBC News](https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670)) **[VERIFIED FACT] (secondary)**. D-003-01 §A2.1 cites AP/Fortune giving 8.0% y/y; the two secondary reports differ, so the exact y/y consensus is **[UNVERIFIED]**.
- Core: reported only as "below expectations" (no figure in the source) **[UNVERIFIED]**.

**4. Actual event**
- Headline and core both below consensus.

**5. Timestamped reactions**

| When | Market | Move | Label |
|---|---|---|---|
| Close | Dow | +1,201.43 (+3.7%) to 33,715.37 | [VERIFIED FACT] (secondary, NBC) |
| Close | S&P 500 | +5.54% to 3,956.37 | [VERIFIED FACT] (secondary, NBC) |
| Close | Nasdaq | +7.35% to 11,114.15 | [VERIFIED FACT] (secondary, NBC) |
| Close | 2-year | DGS2 4.34% (−27 bp); NBC: −23 bp to 4.395% | [VERIFIED FACT] (FRED + secondary) |
| Close | 10-year | Treasury par curve 3.82% (−30 bp from 4.12%) ([Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211)); NBC: −18 bp to 3.946% (snapshot time not stated) | [VERIFIED FACT] (primary + secondary) |
| Close | US dollar | "worst day since 2015" against a basket | [VERIFIED FACT] (secondary, NBC) |
| Close | Leaders | Amazon +13%; Apple, Microsoft > +6%; semis (Lam, AMAT > +5%) | [VERIFIED FACT] (secondary, NBC) |

**6. Plausible mechanisms**
- Soft core → lower expected terminal rate → front-end yields down → dollar down → long-duration equities up most. This is the mirror image of C09 **[PLAUSIBLE INTERPRETATION]**.
- **T6 point:** the Nasdaq (+7.35%) beat the Dow (+3.7%) by more than double. Tech had been "hardest hit by inflation and rising rates" (NBC). The index *spread* tells you this was a duration/rates trade, not a broad growth-upgrade trade **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- Short covering in a heavily de-risked market. Not measured here **[UNVERIFIED]**.
- Post-election uncertainty resolution (8 Nov midterms) **[UNVERIFIED]** (no source read).

**8. Evidence for / against**
- *For the rates channel:* the coordinated move across 2-year, dollar and Nasdaq leadership.
- *Caution:* a 0.1–0.2 pp CPI miss producing a 5.5% index move is far larger than the information alone suggests. Positioning likely amplified it **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- Convention again worked (soft inflation → stocks up), but the **size** came from positioning.
- Compare Nasdaq vs Dow (or NQ vs YM) to classify the move: duration-led or growth-led.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On CPI days with an absolute S&P 500 move above 2%, the Nasdaq-minus-Dow return spread has the same sign as the negative of the 2-year yield change in more than 70% of cases.
- **Data needed:** BLS CPI release dates, FRED `NASDAQCOM`, `DJIA`, `DGS2`. The 70% threshold is a test criterion chosen for this hypothesis, not a finding.

---

### C11 — SVB failure: yields collapse and the Nasdaq outperforms (8–31 Mar 2023)

**Domains:** banking/credit event, Fed facility, Treasury yields, sector rotation · **Types:** T2, T5, T6, T7

**1. Pre-event conditions**
- The 2-year (DGS2) was 5.05% on 8 Mar, its high for the window **[VERIFIED FACT]** (FRED).
- About 94% of SVB's deposits were uninsured at end-2022, against a large-bank average of about 41% ([Fed review of SVB supervision, Apr 2023](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf)) **[EMPIRICAL FINDING]**.

**2. Information available at the time**
- **8 Mar:** SVB announced the sale of $21 billion of AFS securities at a $1.8 billion after-tax loss and a $2.25 billion capital raise **[EMPIRICAL FINDING]** (Fed review).
- **9 Mar:** more than $40 billion of deposits withdrawn in one day; management expected about $100 billion more on 10 Mar **[EMPIRICAL FINDING]**.
- **10 Mar:** SVB closed by California regulators; FDIC appointed receiver **[EMPIRICAL FINDING]**.
- **12 Mar (Sunday), 6:15 p.m. EDT (5:15 p.m. CDT):** the Fed announced the Bank Term Funding Program, with collateral valued at par and up to $25 billion of Treasury ESF backstop. Depositors of SVB and Signature were to be "fully" protected ([Fed press release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm)) **[VERIFIED FACT]**.

**3. Expectations**
- Unscheduled. Pre-event, the market was pricing further Fed hikes. Fed-funds futures levels were not retrieved **[UNVERIFIED]**.

**4. Actual event**
- A bank run, two bank failures and an emergency liquidity facility, all within five days.

**5. Timestamped reactions (FRED closes; % changes computed)**

| Date | 2-year | 10-year | S&P 500 | Nasdaq Comp. |
|---|---|---|---|---|
| 8 Mar | 5.05% | 3.98% | 3,992.01 | 11,576.00 |
| 9 Mar | 4.90% | 3.93% | 3,918.32 | 11,338.35 (−2.05%) |
| 10 Mar | 4.60% | 3.70% | 3,861.59 | 11,138.89 (−1.76%) |
| 13 Mar | 4.03% | 3.55% | 3,855.76 | 11,188.84 |
| 17 Mar | 3.81% | 3.39% | 3,916.64 | 11,630.51 |
| 31 Mar | — | 3.48% | 4,109.31 | 12,221.91 |

- 8 Mar → 13 Mar: 2-year −102 bp, 10-year −43 bp; S&P −3.41%, Nasdaq −3.34% **[VERIFIED FACT]** (FRED; computed).
- 8 Mar → 31 Mar: S&P **+2.94%**, Nasdaq **+5.58%** **[VERIFIED FACT]** (FRED; computed).
- Regional-bank stock and ETF moves: not retrieved **[UNVERIFIED]**.

**6. Plausible mechanisms**
- A banking stress → expectation that the Fed stops hiking sooner (or cuts) → collapsing front-end yields. Flight to quality adds to the fall in Treasury yields **[PLAUSIBLE INTERPRETATION]**.
- Lower discount rates favour long-duration equities. Large-cap tech is also seen as balance-sheet-strong (cash-rich, not bank-dependent) → capital rotates *within* equities from banks to mega-cap tech **[PLAUSIBLE INTERPRETATION]** (rotation framework: `D-003-04-intermarket-and-sector-rotation.md`).
- **T5:** in a financial crisis you might expect "yields down, stocks down". By month-end it was "yields down, Nasdaq up". The yield move became a *tailwind* for part of the index **[VERIFIED FACT]** (direction) / **[PLAUSIBLE INTERPRETATION]** (cause).

**7. Alternative explanations**
- The BTFP and deposit guarantees removed tail risk, so equities recovered on policy support rather than rotation **[PLAUSIBLE INTERPRETATION]**.
- Other events in the window (Credit Suisse's takeover over the weekend of 18–19 Mar; the 22 Mar FOMC) were not researched for this file **[UNVERIFIED]** (T7).

**8. Evidence for / against**
- *For rotation:* the Nasdaq's month-end gain was nearly double the S&P's **[VERIFIED FACT]** (FRED).
- *Against reading the index as "all clear":* the cap-weighted index can rise while banks (and possibly the median stock) fall. This file did not verify bank-sector or breadth data **[UNVERIFIED]**.

**9. Educational takeaway**
- During a sector-specific crisis, **the index can mislead**. Compare a sector ETF (KRE/XLF), an equal-weight index and the Nasdaq before you call it "risk-on" or "risk-off".
- Fast falls in the 2-year are information about *policy expectations*, not only about fear.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** In 5-day windows where the 2-year yield falls by more than 50 bp, the Nasdaq-100 outperforms the S&P 500 Equal Weight index over the following 15 sessions.
- **Data needed:** FRED `DGS2`, `NASDAQ100`; equal-weight index history (S&P or the RSP ETF from a charting platform).

---

### C12 — Fitch downgrade, quarterly refunding and the rise in long yields (Tue 1 – Fri 4 Aug 2023)

**Domains:** Treasury supply / term premium, sovereign credit · **Types:** T5, T7

**1. Pre-event conditions**
- 10-year (DGS10): 3.97% on 31 Jul; S&P 500 4,588.96 **[VERIFIED FACT]** (FRED).
- On 31 Jul, Treasury published its marketable borrowing estimates ([Treasury press release jy1662](https://home.treasury.gov/news/press-releases/jy1662)) **[VERIFIED FACT]** (title and date only; the figures were not extracted).

**2. Information available at the time**
- **1 Aug:** Fitch downgraded the US long-term rating from AAA to AA+. The date is commonly reported as after the US close on 1 Aug. **The Fitch site was blocked from this environment, so the rating text and timing were not read [UNVERIFIED].**
- **2 Aug:** Quarterly refunding statement ([Treasury jy1671](https://home.treasury.gov/news/press-releases/jy1671)) **[VERIFIED FACT]**:
  - $103 billion refunding.
  - Monthly auction-size increases: 2-year +$3bn, 3-year +$2bn, 5-year +$3bn, 7-year +$1bn; 10-year new issue and reopenings each +$3bn; 30-year +$2bn.
  - "Further gradual increases will likely be necessary in future quarters".

**3. Expectations**
- Dealer expectations for the refunding sizes were not retrieved **[UNVERIFIED]**. Without them you cannot say whether the sizes were a *surprise*. Treat supply-as-catalyst claims accordingly.

**4. Actual event**
- A credit-rating action on the sovereign plus larger-than-before coupon supply, within about 24 hours.

**5. Timestamped reactions (FRED closes; % changes computed)**

| Date | 10-year | S&P 500 | S&P daily % |
|---|---|---|---|
| 31 Jul | 3.97% | 4,588.96 | — |
| 1 Aug | 4.05% | 4,576.73 | −0.27% |
| 2 Aug | 4.08% | 4,513.39 | −1.38% |
| 3 Aug | 4.20% | 4,501.89 | −0.25% |
| 4 Aug | 4.05% | 4,478.03 | −0.53% |

- Intraday timing of the downgrade reaction (futures after 1 Aug close): not retrieved **[UNVERIFIED]**.

**6. Plausible mechanisms**
- **Supply/term premium:** more duration for the market to absorb → higher term premium → higher long yields → lower equity multiples **[PLAUSIBLE INTERPRETATION]** (term premium: `D-003-01-macroeconomic-catalysts.md`, Treasury section).
- **T5:** a downgrade of the "risk-free" issuer would naively cause flight *out of* Treasuries (yields up). But in most risk-off episodes Treasuries are the haven (yields down, as in C01, C02 Monday, C05). Here yields **rose** and stocks fell together. The safe-haven relationship did not operate **[VERIFIED FACT]** (direction, FRED) / **[PLAUSIBLE INTERPRETATION]** (why).

**7. Alternative explanations**
- Strong US data in the same window (for example an ADP report or a jobs report on 4 Aug) and moves in other countries' yields. Not researched for this file **[UNVERIFIED]** (T7).
- On 4 Aug the 10-year fell back to 4.05% while stocks kept falling. That suggests a different driver that day, possibly the July jobs report **[UNVERIFIED]** (the release was not read).

**8. Evidence for / against**
- *For supply/term premium:* the biggest daily 10-year rise in the window (+12 bp on 3 Aug) came the day after the refunding statement, not the day after the downgrade **[VERIFIED FACT]** (FRED).
- *Against "Fitch caused the sell-off":* the 10-year rose only 3 bp on 2 Aug. The downgrade alone does not explain the yield path **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- Treasury *supply* (refunding statements, auction sizes) is a scheduled catalyst for NQ/ES through long yields. Treasury publishes the schedule (`D-003-01-macroeconomic-catalysts.md`, refunding).
- Headline events (a downgrade) attract the narrative. The data can point to the less dramatic, scheduled event.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Over 2022–2025, the 10-year yield change from the day before to two days after each quarterly refunding statement is larger in absolute terms than the median 3-day change on non-refunding weeks.
- **Data needed:** the Treasury refunding archive (dates), FRED `DGS10`.

### C13 — 10-year near 5%, then refunding, FOMC and weak payrolls (19 Oct – 3 Nov 2023)

**Domains:** Treasury supply, Fed policy, macro release · **Types:** T4, T7

**1. Pre-event conditions**
- 10-year (DGS10) closed at **4.98% on 19 Oct**, the high of the window on FRED's constant-maturity basis. Reports of an intraday touch of 5% were not checked **[UNVERIFIED]**.
- S&P 500 fell from 4,314.60 (18 Oct) to 4,117.37 (27 Oct), −4.57% **[VERIFIED FACT]** (FRED; computed).

**2. Information available at the time (three catalysts in three days)**
- **1 Nov, morning:** Quarterly refunding statement ([Treasury jy1864](https://home.treasury.gov/news/press-releases/jy1864)) **[VERIFIED FACT]**:
  - $112 billion refunding.
  - 10-year sizes +$2bn, 30-year +$1bn, 3-year +$2bn per month. These long-end increases were smaller than August's (+$3bn 10-year, +$2bn 30-year; see C12).
  - "One additional quarter of increases to coupon auction sizes will likely be needed".
- **1 Nov, 1:00 p.m. CT (2:00 p.m. ET):** FOMC decision. That the Fed held rates at this meeting was not verified from the statement for this file **[UNVERIFIED]**.
- **3 Nov, 7:30 a.m. CT (8:30 a.m. ET):** October jobs report, first-reported ([BLS archive](https://www.bls.gov/news.release/archives/empsit_11032023.htm)) **[VERIFIED FACT]**:
  - Payrolls +150,000.
  - Unemployment 3.9%.
  - AHE +0.2% m/m, +4.1% y/y.
  - August + September revised down a combined 101,000.

**3. Expectations**
- Payroll consensus: not retrieved **[UNVERIFIED]**. Do not assume the "miss" size.
- Refunding: dealer expectations not retrieved **[UNVERIFIED]**.

**4. Actual event**
- Smaller long-end supply increases + a Fed decision + a softer jobs report with downward revisions.

**5. Timestamped reactions (FRED closes)**

| Date | 10-year | S&P 500 | S&P daily % |
|---|---|---|---|
| 31 Oct | 4.88% | 4,193.80 | — |
| 1 Nov | 4.77% | 4,237.86 | +1.05% |
| 2 Nov | 4.67% | 4,317.78 | +1.89% |
| 3 Nov | 4.57% | 4,358.34 | +0.94% |
| 31 Oct → 3 Nov | −31 bp | | **+3.92%** |

**6. Plausible mechanisms**
- **T4 (weak release → rally):** softer jobs and wage growth → lower expected policy path → lower yields → higher equity valuations. In a regime where *inflation and rates* are the main equity risk, weak data is "good news" **[PLAUSIBLE INTERPRETATION]** (regime logic: `D-003-04-intermarket-and-sector-rotation.md`).
- **Supply channel:** smaller long-end increases than the market had feared → lower term premium **[PLAUSIBLE INTERPRETATION]**. The "feared" part is UNVERIFIED without dealer surveys.

**7. Alternative explanations (T7)**
- The rally started on **1 Nov**, before the jobs data. Attribution to the payroll print alone is wrong: it was the third leg of a three-day move.
- Month-end and early-month flows after a sharp October drawdown **[PLAUSIBLE INTERPRETATION]**.

**8. Evidence for / against**
- *For multiple causes:* the 10-year fell 10–11 bp on *each* of the three days, so no single day dominates **[VERIFIED FACT]** (FRED).
- *Against "weak data is always bullish":* contrast C15 (August 2024), where a weak jobs report coincided with a sharp equity fall. The sign depends on whether the market fears inflation or recession more.

**9. Educational takeaway**
- "Bad news is good news" is **regime-dependent**. Ask: is the market currently pricing inflation risk or growth risk? The bond market's reaction is the tiebreaker.
- When three catalysts stack up, record the yield move after *each* one separately before naming the cause.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** The sign of the same-day correlation between the payroll surprise and the S&P 500 return flips depending on whether trailing 3-month core PCE is above or below 3% annualised.
- **Data needed:** BLS employment-situation archives (first-reported), consensus history, BEA PCE vintages (ALFRED), FRED `SP500`.

---

### C14 — Soft June CPI, yet the Nasdaq falls (Thu 11 Jul 2024)

**Domains:** macro release, sector rotation, Treasury yields · **Types:** T2, T5, T6

**1. Pre-event conditions**
- The Nasdaq Composite closed at 18,647.45 on 10 Jul (FRED) after a strong mega-cap-led run. Concentration is discussed in `D-003-04-intermarket-and-sector-rotation.md` **[VERIFIED FACT]** (level).
- 2-year (DGS2): 4.62% on 10 Jul **[VERIFIED FACT]** (FRED).

**2. Information available at the time**
- 7:30 a.m. CT (8:30 a.m. ET), June CPI first-reported ([BLS archive](https://www.bls.gov/news.release/archives/cpi_07112024.htm)) **[VERIFIED FACT]**:
  - Headline **−0.1%** m/m, 3.0% y/y.
  - Core +0.1% m/m, 3.3% y/y.
  - Shelter +0.2% m/m.

**3. Expectations**
- Consensus: not retrieved (web-search budget exhausted) **[UNVERIFIED]**. That the print was "soft" is inferred from the market reaction (2-year −12 bp) and the negative headline m/m, not from a consensus figure.

**4. Actual event**
- Headline CPI fell on the month (−0.1%) and core rose only 0.1%. Any "first decline since …" claim was not checked **[UNVERIFIED]**.

**5. Timestamped reactions (FRED closes)**

| Market | 10 Jul | 11 Jul | Change |
|---|---|---|---|
| 2-year | 4.62% | 4.50% | −12 bp |
| S&P 500 | 5,633.91 | 5,584.54 | −0.88% |
| Nasdaq Comp. | 18,647.45 | 18,283.41 | **−1.95%** |
| USD/JPY (DEXJPUS, noon NY) | 161.73 | 158.58 | yen stronger |

- Russell 2000 / small-cap move: the widely reported surge **could not be verified** (no Russell series on FRED; web search exhausted) **[UNVERIFIED]** (direction and magnitude).

**6. Plausible mechanisms**
- **T2 + T5:** convention says soft CPI → lower yields → Nasdaq up (as in C10). Here yields fell *and* the Nasdaq fell **[VERIFIED FACT]** (FRED).
- **T6 reading:** lower expected rates help rate-sensitive, more indebted small caps and cyclicals more than cash-rich mega-caps → investors sell crowded mega-cap winners to fund broadening trades → the cap-weighted Nasdaq falls even as "the average stock" may rise **[PLAUSIBLE INTERPRETATION]** (the small-cap leg is UNVERIFIED here).
- **FX leg:** the yen strengthened sharply the same day (DEXJPUS 161.73 → 158.58) **[VERIFIED FACT]**. This was three weeks before C15. A carry-trade unwind starting here is possible but not shown **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- Profit-taking in semiconductors and mega-caps unrelated to CPI (a crowded-trade exit that happened to coincide) **[PLAUSIBLE INTERPRETATION]**.

**8. Evidence for / against**
- *For rotation:* the S&P fell less than the Nasdaq. That is consistent with non-tech sectors doing better, but it is weak evidence without sector or Russell data.
- *Missing evidence:* equal-weight, Russell and sector returns for the day.

**9. Educational takeaway**
- **Index direction ≠ market direction** when leadership is concentrated. A down NQ on a "good" macro print may be rotation, not risk-off.
- Before shorting NQ on such a day, check the Russell 2000 (RTY futures), the equal-weight S&P and breadth. If they are up, the "sell-off" is a funding trade.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** On CPI days when the 2-year yield falls by 10 bp or more, the Nasdaq-100-minus-Russell-2000 return is negative more often in periods when the top-10 Nasdaq-100 weight share is above its 2-year median.
- **Data needed:** BLS release dates, FRED `DGS2`, `NASDAQ100`; Russell 2000 daily (charting platform export); Nasdaq-100 constituent weights (Nasdaq/Invesco QQQ holdings history).

---

### C15 — BoJ hike, weak US payrolls and the yen-carry unwind (Wed 31 Jul – Mon 5 Aug 2024)

**Domains:** FX/carry, Fed and BoJ policy, macro release, volatility, intraday · **Types:** T1, T7

**1. Pre-event conditions**
- USD/JPY (DEXJPUS, noon NY buying rate) was 161.73 on 10 Jul and 153.72 on 30 Jul **[VERIFIED FACT]** (FRED). The yen was already strengthening.
- VIX: 16.36 on 31 Jul **[VERIFIED FACT]** (FRED).

**2. Information available at the time**
- **31 Jul:** the Bank of Japan raised its policy rate. **The BoJ statement could not be fetched (fetch budget exhausted), so the rate level and JGB-purchase details are UNVERIFIED here.** The same day, USD/JPY moved from 153.72 to 150.38 **[VERIFIED FACT]** (FRED). The FOMC also met on 31 Jul; its statement was not read for this file **[UNVERIFIED]**.
- **2 Aug, 7:30 a.m. CT (8:30 a.m. ET):** July jobs report, first-reported ([BLS archive](https://www.bls.gov/news.release/archives/empsit_08022024.htm)) **[VERIFIED FACT]**:
  - Payrolls +114,000.
  - Unemployment **4.3%**.
  - AHE +0.2% m/m, +3.6% y/y.
  - May + June revised down a combined 29,000.
  - BLS: "Hurricane Beryl had no discernible effect on the national employment and unemployment data for July".
- The rise to 4.3% was widely discussed as triggering the "Sahm rule" recession indicator. That calculation was not verified for this file **[UNVERIFIED]**.

**3. Expectations**
- Payroll and unemployment consensus: not retrieved for this file **[UNVERIFIED]**. D-003-01 §A3.1 (Kiplinger) and D-003-09 F6 §8 (PBS) both cite a 175,000 payroll forecast **[VERIFIED FACT] (secondary)**.
- Market-implied Fed path: not retrieved **[UNVERIFIED]**.

**4. Actual event**
- A hawkish foreign central bank, a weak US labour print and a rapid unwind of leveraged positions.
- BIS Bulletin 90: volatility returned as "leveraged positions in equity and currency markets were unwound", which "amplified" the reaction to a weak US macro release. FX carry positions going in were put at a "rough middle ballpark of ¥40 trillion ($250 billion)", likely an underestimate ([BIS Bulletin 90](https://www.bis.org/publ/bisbull90.htm)) **[EMPIRICAL FINDING]**.

**5. Timestamped reactions (FRED closes; % computed)**

| Date | S&P 500 | Nasdaq Comp. | VIX | 2-year | USD/JPY |
|---|---|---|---|---|---|
| 31 Jul | 5,522.30 (+1.58%) | 17,599.40 (+2.64%) | 16.36 | 4.29% | 150.38 |
| 1 Aug | 5,446.68 (−1.37%) | 17,194.15 (−2.30%) | 18.59 | 4.16% | 150.06 |
| 2 Aug | 5,346.56 (−1.84%) | 16,776.16 (−2.43%) | 23.39 | **3.88%** | 146.98 |
| 5 Aug | 5,186.33 (−3.00%) | 16,200.08 (−3.43%) | **38.57** | 3.89% | **143.95** |
| 9 Aug | 5,344.16 | 16,745.30 | 20.37 | 4.05% | 146.49 |

- 31 Jul → 5 Aug: S&P −6.08%, Nasdaq −7.95%. 5 Aug → 9 Aug: S&P +3.04% **[VERIFIED FACT]** (FRED; computed).
- The VIX close rose +64.9% on 5 Aug (23.39 → 38.57) and was back to 14.80 by 16 Aug **[VERIFIED FACT]** (FRED).
- Japanese equity (Nikkei) fall on 5 Aug and the pre-market VIX print: widely reported but **not verified** here **[UNVERIFIED]**. Do not use remembered figures.

**6. Plausible mechanisms**
- **Carry unwind:** borrowing in yen to buy higher-yielding or high-momentum assets → yen rises (BoJ hike plus a narrowing rate gap after weak US data) → losses and margin calls → forced selling of the funded assets → higher volatility → vol-targeting and risk-parity de-risking → more selling **[EMPIRICAL FINDING]** (the BIS summary describes procyclical deleveraging and margin increases) / **[MODEL ASSUMPTION]** (specific roles of CTAs and vol-targeters, which the BIS summary page did not detail; see `D-003-03-market-participants.md`).
- **T1:** weak payrolls → growth scare → yields down, stocks down. In this regime bad news was bad news (contrast C13) **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations (T7)**
- Mega-cap earnings that week and AI-capex worries. Not researched here **[UNVERIFIED]**. D-003-01 §A3.1 cites Kiplinger: Intel −26% and Amazon −8.8% on earnings on 2 Aug **[VERIFIED FACT] (secondary)**.
- Thin August liquidity and the measurement quirks of VIX in the early session. The BIS summary does not cover VIX computation; the full PDF was not reachable **[UNVERIFIED]**.

**8. Evidence for / against**
- *For carry/deleveraging:* the yen's fastest moves (31 Jul, 2 Aug, 5 Aug) line up with the largest equity falls; the BIS bulletin supports deleveraging amplification **[VERIFIED FACT]** + **[EMPIRICAL FINDING]**.
- *Against a fundamental recession repricing:* volatility normalised within about two weeks (VIX 14.80 on 16 Aug) and the S&P recovered +3% within the same week. A lasting shift in growth expectations would usually take longer to reverse **[PLAUSIBLE INTERPRETATION]**.

**9. Educational takeaway**
- **Cross-asset early warning:** USD/JPY was falling for three weeks before the equity break (C14 → C15). Watch FX funding currencies alongside NQ.
- A positioning-driven crash can **mean-revert fast**. Inverse ETFs bought at the spike low lose quickly in that rebound (decay and path dependence: `D-003-07-inverse-etf-mechanics.md`).

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** When USD/JPY falls more than 5% over 10 sessions, the next-10-session realised volatility of the Nasdaq-100 is higher than its unconditional 10-session realised volatility.
- **Data needed:** FRED `DEXJPUS`, `NASDAQ100` (or NQ futures daily), a realised-vol calculation.

---

### C16 — NVIDIA Q2 FY2025: big beat, flat index reaction, sector slide (Wed 28 Aug – Tue 3 Sep 2024)

**Domains:** single-stock earnings catalyst, index concentration, options implied move · **Types:** T3, T6

**1. Pre-event conditions**
- NVIDIA was among the largest index weights and was viewed as the AI bellwether. Weight figures were not retrieved **[UNVERIFIED]**.
- Nasdaq Comp.: 17,754.82 on 27 Aug; 17,556.03 on 28 Aug (−1.12%, before the after-close report) **[VERIFIED FACT]** (FRED).

**2. Information available at the time (after the close on 28 Aug)**
- From the [NVIDIA release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2025) **[VERIFIED FACT]**:
  - Revenue **$30.0 billion**, +122% y/y; Data Center $26.3 billion, +154% y/y.
  - GAAP gross margin 75.1%, non-GAAP 75.7%.
  - Q3 outlook: revenue **$32.5 billion ±2%**; GAAP / non-GAAP gross margin 74.4% / 75.0% ±50 bp.
  - Additional **$50 billion** buyback authorisation.
  - Blackwell samples shipping.

**3. Expectations**
- Analyst consensus (LSEG or similar) and the options-implied earnings move: **not retrieved** **[UNVERIFIED]**. Without the consensus and the whisper number you cannot say how big the "beat" was relative to what was priced.

**4. Actual event**
- Triple-digit revenue growth, guidance above the prior quarter's revenue and a large buyback.

**5. Timestamped reactions (FRED closes)**

| Date | Nasdaq Comp. | S&P 500 |
|---|---|---|
| 28 Aug (report after close) | 17,556.03 (−1.12%) | 5,592.18 |
| 29 Aug | 17,516.43 (−0.23%) | 5,591.96 (≈0.00%) |
| 30 Aug | 17,713.62 (+1.13%) | 5,648.40 |
| 3 Sep | 17,136.30 (−3.26%) | 5,528.93 (−2.12%) |

- **NVDA's own after-hours and 29 Aug move: not verified** (no price source reachable) **[UNVERIFIED]**. Widely reported as a decline; magnitude UNVERIFIED.
- 3 Sep causes (ISM manufacturing, semiconductor weakness, other NVDA news): not researched **[UNVERIFIED]**.

**6. Plausible mechanisms**
- **Expectations hurdle:** when a stock has re-rated on repeated beats, the priced-in outcome is "beat and raise by a lot". A beat that is merely large can be a relative disappointment **[PLAUSIBLE INTERPRETATION]** (earnings mechanics: `D-003-02-stock-catalysts.md`).
- **Implied-move absorption:** if options price a large move, dealers and vol sellers profit when the realised move is smaller, and implied vol collapses after the event (vol crush). This *can* dampen follow-through **[ESTABLISHED THEORY]** (vol crush definition) / **[MODEL ASSUMPTION]** (that dealer flows damped this specific event). See `D-003-05-options-and-futures-mechanics.md`.
- **T6:** the index barely moved on 29 Aug even though its bellwether reported a blow-out quarter. Either the stock's move was offset by other sectors, or the information was already priced **[PLAUSIBLE INTERPRETATION]**.

**7. Alternative explanations**
- Margin guidance (non-GAAP Q3 gross margin 75.0% vs 75.7% in Q2) was read as peak margins **[PLAUSIBLE INTERPRETATION]** (the numbers are verified; the market's reading is not).
- Blackwell timing concerns. The release says samples are shipping. Any production-delay narrative was not verified **[UNVERIFIED]**.

**8. Evidence for / against**
- *For "strong catalyst, weak follow-through":* the index was flat to down on the reaction day and fell 3.26% within three sessions **[VERIFIED FACT]** (FRED).
- *Limit:* this file cannot show NVDA's own price path, so the T3 classification rests on reported (unverified) stock behaviour plus verified index behaviour.

**9. Educational takeaway**
- For a momentum trader, the **reaction to the news**, not the news itself, is the signal. A beat that cannot hold the first 30–60 minutes of the next session (`D-003-06-intraday-market-behavior.md`, opening range) is information about positioning.
- Before trading a bellwether's earnings, write down three things: the consensus, the options-implied move and what "good enough" means.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** For mega-cap stocks reporting revenue growth above 50% y/y, the next-day return is unrelated to the size of the revenue beat versus consensus, but negatively related to the pre-earnings 20-day return.
- **Data needed:** company IR releases, a consensus history (paid: LSEG/FactSet, or the moomoo/Schwab research fields if available), daily prices.

---

### C17 — DeepSeek: an AI shock inside the index (Mon 27 Jan 2025)

**Domains:** stock/sector catalyst (external), sector rotation, index composition · **Types:** T3, T6

**1. Pre-event conditions**
- Nasdaq Comp. 19,954.30; Dow 44,424.25; S&P 6,101.24 on Fri 24 Jan **[VERIFIED FACT]** (FRED).
- Over the weekend and on Monday, coverage centred on Chinese AI lab DeepSeek's low-cost model and what it meant for AI-hardware demand. **The primary DeepSeek materials and contemporaneous news were not retrieved (search budget exhausted) [UNVERIFIED].**

**2. Information available at the time**
- A competitor model claim that challenged the "more compute = more demand for US AI chips" thesis. This is the narrative as widely reported **[UNVERIFIED]** (not read here).

**3. Expectations**
- Unscheduled; no consensus.

**4. Actual event**
- A sector-specific shock (AI hardware and power-infrastructure names), not a macro shock.

**5. Timestamped reactions (FRED closes; % computed)**

| Index | 24 Jan | 27 Jan | Change |
|---|---|---|---|
| Nasdaq Comp. | 19,954.30 | 19,341.83 | **−3.07%** |
| S&P 500 | 6,101.24 | 6,012.28 | −1.46% |
| Dow | 44,424.25 | 44,713.58 | **+0.65%** |

- Next day: Nasdaq +2.03% (28 Jan) **[VERIFIED FACT]** (FRED; computed).
- NVIDIA's own one-day decline and market-value loss: widely reported as record-setting, but **not verified** here **[UNVERIFIED]**. D-003-09 F10 §8 cites a Yahoo Finance live blog (secondary): down almost 17%, a $589B fall in market value.

**6. Plausible mechanisms**
- A threat to the AI-capex demand thesis → semis and AI-infrastructure stocks sold → because those stocks are a large share of the Nasdaq, the index falls heavily → the money partly rotates into defensives and value names in the price-weighted Dow → **Dow up while Nasdaq down 3%** **[VERIFIED FACT]** (index divergence) / **[PLAUSIBLE INTERPRETATION]** (the rotation reason).

**7. Alternative explanations**
- Pre-existing crowding in AI names (any trigger would have done) **[PLAUSIBLE INTERPRETATION]**.
- Other news on 27 Jan (macro or policy) was not researched **[UNVERIFIED]**.

**8. Evidence for / against**
- *For a sector shock rather than risk-off:* the Dow rose. In a broad risk-off day, all three indices would usually fall **[VERIFIED FACT]** (divergence) / **[PLAUSIBLE INTERPRETATION]**.
- *For limited follow-through:* the Nasdaq recovered about two-thirds of the fall the next day **[VERIFIED FACT]** (FRED; computed).

**9. Educational takeaway**
- **NQ vs YM divergence is a diagnostic.** NQ down hard with YM up = sector shock or rotation. Both down hard = macro or risk-off.
- For long-only momentum in AI names: a sector-wide narrative shock can gap every name in the theme at once, so correlation between positions jumps to near 1.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Days on which the Nasdaq Composite falls more than 2% while the Dow rises are followed by a smaller 5-day Nasdaq drawdown than days on which both fall more than 2%.
- **Data needed:** FRED `NASDAQCOM`, `DJIA` (daily, about 10 years available).

---

### C18 — "Liberation Day" tariffs, the bond sell-off and the 90-day pause (Wed 2 – Fri 11 Apr 2025)

**Domains:** unscheduled policy (trade), Treasury yields, US dollar, volatility · **Types:** T1, T2, T5, T7

**1. Pre-event conditions**
- S&P 500 5,670.97, Nasdaq 17,601.05, 10-year 4.20%, broad trade-weighted dollar (DTWEXBGS) 126.38 on 2 Apr **[VERIFIED FACT]** (FRED).

**2. Information available at the time**
- **2 Apr:** a White House fact sheet declared a national emergency under IEEPA ([White House fact sheet](https://www.whitehouse.gov/fact-sheets/2025/04/fact-sheet-president-donald-j-trump-declares-national-emergency-to-increase-our-competitive-edge-protect-our-sovereignty-and-strengthen-our-national-and-economic-security/)) **[VERIFIED FACT]**:
  - A **10% baseline tariff** from 5 Apr, 12:01 a.m. EDT.
  - Higher country-specific "reciprocal" tariffs from **9 Apr, 12:01 a.m. EDT**.
- The exact time of the announcement (widely reported as after the US cash close) was not verified **[UNVERIFIED]**. Country rates were not in the fact sheet text read **[UNVERIFIED]**.
- **9 Apr:** a 90-day pause on the higher reciprocal rates was announced during the US session. **The announcement's time and text were not retrieved [UNVERIFIED].**

**3. Expectations**
- Tariffs had been trailed for weeks; the *scale* was the surprise, per widespread coverage **[UNVERIFIED]** (no survey or market-pricing source read).

**4. Actual event**
- Broad tariffs → an equity crash → a bond sell-off → a partial reversal of policy.

**5. Timestamped reactions (FRED closes; % computed)**

| Date | S&P 500 | Nasdaq | Dow | 10-year | Broad USD |
|---|---|---|---|---|---|
| 2 Apr | 5,670.97 | 17,601.05 | 42,225.32 | 4.20% | 126.38 |
| 3 Apr | −4.84% | −5.97% | −3.98% | 4.06% | 124.73 |
| 4 Apr | −5.97% | −5.82% | −5.50% | 4.01% | 125.81 |
| 7 Apr | 5,062.25 | 15,603.26 | 37,965.60 | 4.15% | 126.83 |
| 8 Apr | 4,982.77 | 15,267.91 | 37,645.59 | 4.26% | 126.87 |
| 9 Apr | **+9.52%** | **+12.16%** | +7.87% | 4.34% | 126.63 |
| 10 Apr | −3.46% | −4.31% | −2.50% | 4.40% | 125.09 |
| 11 Apr | 5,363.36 | 16,724.46 | 40,212.71 | **4.48%** | 124.02 |

- 2 Apr → 8 Apr: S&P **−12.14%**, Nasdaq −13.26% **[VERIFIED FACT]** (FRED; computed).
- 4 Apr → 11 Apr: 10-year **+47 bp** (4.01% → 4.48%) while the broad dollar fell 1.43% **[VERIFIED FACT]** (FRED; computed).

**6. Plausible mechanisms**
- **3–4 Apr (T1):** a growth shock → equities down, yields down (a haven bid). This is the conventional risk-off signature **[VERIFIED FACT]** (directions) / **[PLAUSIBLE INTERPRETATION]**.
- **7–11 Apr (T5):** the yield **rose** sharply while equities stayed weak and the dollar **fell**. That combination (stocks down, Treasury yields up, dollar down) is the opposite of the usual US risk-off pattern. Plausible readings, none of them verified here **[PLAUSIBLE INTERPRETATION]**:
  - Foreign selling of US assets.
  - Deleveraging of leveraged Treasury positions (swap-spread or basis trades).
  - Inflation-from-tariffs repricing.
  - A higher US risk premium.
- **9 Apr (T2 for the bond-market link):** commentators linked the pause to the bond-market stress. That causal claim is not verified here **[UNVERIFIED]**. The 9 Apr equity rally is among the largest daily gains in the FRED data read for this file.

**7. Alternative explanations (T7)**
- China's retaliation, other tariff announcements and Treasury auction results in the same week were not researched **[UNVERIFIED]**.

**8. Evidence for / against**
- *For a "safe-haven failure" interpretation:* yields up and dollar down at the same time as equity stress **[VERIFIED FACT]** (FRED).
- *Against reading it as a lasting regime change:* the window is one week; there is no evidence here on later weeks.

**9. Educational takeaway**
- **Read the three-asset pattern** (ES/NQ, 10-year, dollar):
  - Stocks↓ yields↓ USD↑ = classic risk-off.
  - Stocks↓ yields↑ USD↓ = stress on US assets themselves. That is a more dangerous signal, and policy may respond to it.
- A policy reversal can produce a historic intraday rally. Inverse and short positions held through an unscheduled policy event can suffer gap losses that stops cannot control.

**10. RESEARCH HYPOTHESIS**
- **[RESEARCH HYPOTHESIS]** Since 2000, days with S&P 500 down, 10-year yield up more than 5 bp and the broad dollar down are followed by higher 5-day realised S&P volatility than days with S&P down, 10-year down and the dollar up.
- **Data needed:** FRED `SP500` (10-year limit; use another index source for earlier years), `DGS10`, `DTWEXBGS`.

---

## 4. Cross-case patterns

| Pattern | Cases | What to watch next time |
|---|---|---|
| The surprise is relative to what was **priced**, not to the headline | C07, C09, C10, C16 | Consensus vs actual; market-implied path the night before |
| The **yield–equity sign** changes with the regime | C02, C03, C11, C12, C13, C15, C18 | Same-direction (inflation/term-premium) vs opposite-direction (growth scare) moves |
| **Index vs constituents** diverge in rotation | C10, C11, C14, C16, C17 | NQ vs YM vs RTY; equal-weight vs cap-weight |
| **Positioning/structure** amplifies a modest spark | C01, C02, C06, C15 | Depth, vol-product rebalancing, short interest, FX carry |
| Several catalysts in **one window** | C03, C04, C05, C07, C12, C13, C15, C18 | Record the reaction after *each* catalyst separately |
| Policy **support can be sold** | C05 | First 15–30 min after an unscheduled policy action |
| Funding stress ≠ immediate equity stress | C04 | Fed balance-sheet response rather than the spike itself |

---

## Key takeaways

- **A reaction tells you about expectations and positioning, not only about the news.** C07 (75 bp hike rallied) and C16 (record quarter, flat index) are the clearest examples.
- **Convention works in clean cases**: a large surprise in the component that matters (core CPI), against crowded positioning, with no competing catalyst (C09, C10). Use those as the benchmark for messier days.
- **The yield–equity relationship has no fixed sign.** Same-direction moves point to inflation or term-premium stress; opposite-direction moves point to a growth scare or flight to quality. C18 showed a third pattern: stocks down, yields up and the dollar down.
- **"Weak data = rally" depends on the regime.** It worked in Nov 2023 (C13) when inflation was the fear and failed in Aug 2024 (C15) when growth was the fear.
- **Cap-weighted indices can mislead during rotation.** Compare NQ, YM and RTY plus equal-weight before calling the day risk-on or risk-off (C11, C14, C17).
- **Structure and leverage turn sparks into crashes**: depth (C01), short-vol rebalancing (C02), clearing margins (C06), carry unwinds (C15). Such crashes can mean-revert fast, which is dangerous for inverse ETFs bought late.
- **Popular narratives can be contradicted by official evidence.** The SEC found no gamma squeeze in GME (C06). Refunding supply, not the Fitch headline, lines up with the biggest yield jump (C12).
- **Many catalysts in one window make single-cause attribution unreliable.** Record the cross-asset reaction after each catalyst separately (C03, C13, C18).
- **Each case is n = 1.** The value is in the research hypotheses. Test them across many events before treating any pattern as an edge.

---

## Incomplete / research gaps

The shared web-search budget ran out partway through, and the web-fetch budget was then throttled. The items below could not be verified and are labelled UNVERIFIED in the text. A follow-up session could close them.

- **Consensus figures not retrieved:** C02 (AHE), C07 (May 2022 CPI), C10 (core), C13 (Oct 2023 payrolls), C14 (June 2024 CPI), C15 (July 2024 unemployment; the 175,000 payroll forecast is cited as secondary in D-003-01 and D-003-09), C16 (NVIDIA revenue/EPS and implied move).
- **Market-implied pricing (FedWatch / fed funds futures) not retrieved for any case.** Treat every "the market expected" statement as qualitative.
- **Price reactions not verified:**
  - C14 Russell 2000 move (direction and magnitude).
  - C15 Nikkei fall and the intraday/pre-market VIX on 5 Aug 2024.
  - C16 NVDA's own after-hours and next-day move.
  - C17 NVDA's one-day fall and market-value loss (only a secondary live-blog figure, in D-003-09 F10 §8).
  - C11 regional-bank (KRE) moves.
  - C09 intraday ES/NQ path.
  - C03 intraday path on 19 Dec 2018.
  - C05 exact futures limit-down time (15 Mar 2020) and the circuit-breaker time (16 Mar 2020).
- **Primary documents not read:**
  - Fitch's 1 Aug 2023 rating action (site blocked from this environment).
  - The BoJ 31 Jul 2024 statement (fetch budget).
  - The Credit Suisse XIV release (redirects to UBS).
  - BEA's July 2022 PCE release (C08).
  - BLS December 2018 jobs release (C03).
  - FOMC statements for 1 Nov 2023 and 31 Jul 2024.
  - DeepSeek materials.
  - The 9 Apr 2025 pause announcement.
  - The full BIS Bulletin 90 PDF.
- **Source discrepancy:** CNBC's 26 Aug 2022 article gives a pre-speech 2-year yield of 2.38%, against FRED's DGS2 of 3.37% that day. The news figure is likely a typo; it was not used.
- **No single-stock inverse ETF episode** was documented to this file's standard. A case using a prospectus plus a documented large underlying move would complete the inverse-ETF domain (see `D-003-07-inverse-etf-mechanics.md`).
- **No 0DTE or opex case** was included. No episode with official or peer-reviewed documentation of an expiry-driven move was found within budget.
- Further candidates not attempted: the Jan 2016 China/oil episode, the Oct 1987 crash (Brady Report), Aug 2015 (24 Aug ETF halts; SEC staff research exists).

---

## Sources

All accessed 2026-11-29.

**Official / primary (BLS, Fed, Treasury, SEC/CFTC, company, White House)**
- https://www.bls.gov/news.release/archives/cpi_09132022.htm — BLS August 2022 CPI, first-reported text (C09).
- https://www.bls.gov/news.release/archives/cpi_11102022.htm — BLS October 2022 CPI, first-reported (C10).
- https://www.bls.gov/news.release/archives/cpi_06102022.htm — BLS May 2022 CPI, first-reported (C07).
- https://www.bls.gov/news.release/archives/cpi_07112024.htm — BLS June 2024 CPI, first-reported (C14).
- https://www.bls.gov/news.release/archives/empsit_02022018.htm — BLS January 2018 Employment Situation (C02).
- https://www.bls.gov/news.release/archives/empsit_11032023.htm — BLS October 2023 Employment Situation (C13).
- https://www.bls.gov/news.release/archives/empsit_08022024.htm — BLS July 2024 Employment Situation (C15).
- https://www.sec.gov/files/marketevents-report.pdf — CFTC-SEC staff report on 6 May 2010 (C01).
- https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf — SEC staff report on GameStop/early-2021 conditions (C06).
- https://www.federalreserve.gov/mediacenter/files/fomcpresconf20181219.pdf — FOMC press conference transcript, 19 Dec 2018 (C03).
- https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf — FOMC press conference transcript, 15 Jun 2022 (C07).
- https://www.federalreserve.gov/newsevents/speech/powell20220826a.htm — Powell Jackson Hole speech, 26 Aug 2022 (C08).
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm — FOMC 15 Mar 2020 emergency action (C05).
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm — Fed BTFP announcement, 12 Mar 2023 (C11).
- https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf — Fed review of SVB supervision, Apr 2023 (C11).
- https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html — FEDS Notes on the Sep 2019 repo spike (C04).
- https://www.newyorkfed.org/markets/opolicy/operating_policy_190917 — NY Fed repo operation statement, 17 Sep 2019 (C04).
- https://home.treasury.gov/news/press-releases/jy1671 — Treasury quarterly refunding statement, 2 Aug 2023 (C12).
- https://home.treasury.gov/news/press-releases/jy1864 — Treasury quarterly refunding statement, 1 Nov 2023 (C13).
- https://home.treasury.gov/news/press-releases/jy1662 — Treasury marketable borrowing estimates, 31 Jul 2023 (title and date only) (C12).
- https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding/quarterly-refunding-archives — Treasury refunding archive index (navigation).
- https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding/quarterly-refunding-archives/official-remarks-on-quarterly-refunding-by-calendar-year — refunding statement links by year (navigation).
- https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2025 — NVIDIA Q2 FY2025 results release (C16).
- https://www.whitehouse.gov/fact-sheets/2025/04/fact-sheet-president-donald-j-trump-declares-national-emergency-to-increase-our-competitive-edge-protect-our-sovereignty-and-strengthen-our-national-and-economic-security/ — White House tariff fact sheet, 2 Apr 2025 (C18).
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211 — Treasury daily par yield curve, Nov 2022 (official 10-year close for C10; added in cross-file audit, accessed 2026-11-29).
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm — Fed press release, 3 Mar 2020 intermeeting cut, time stamp (C05; via D-003-01, added in cross-file audit, accessed 2026-11-29).
- https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13 — Nasdaq Trader alert ETA2018-13: XIV halt after 15 Feb 2018 close, payment 21 Feb (C02; via D-003-07/09, added in cross-file audit, accessed 2026-11-29).

**FRED data (St. Louis Fed; daily closes used for computed changes)**
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2023-03-01&coed=2023-03-24 — 2-year CMT, Mar 2023 (C11).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2023-03-01&coed=2023-03-31 — S&P 500, Mar 2023 (C11).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2023-03-01&coed=2023-03-31 — Nasdaq Composite, Mar 2023 (C11).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2023-03-01&coed=2023-03-31 — 10-year CMT, Mar 2023 (C11).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2023-07-28&coed=2023-11-08 — 10-year CMT, Aug and Oct–Nov 2023 (C12, C13).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2023-07-28&coed=2023-11-08 — S&P 500, Aug and Oct–Nov 2023 (C12, C13).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=2024-07-29&coed=2024-08-16 — VIX, Jul–Aug 2024 (C15).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS&cosd=2024-07-01&coed=2024-08-16 — USD/JPY, Jul–Aug 2024 (C14, C15).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2024-07-01&coed=2024-09-06 — Nasdaq Composite, Jul–Sep 2024 (C14–C16).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2024-07-01&coed=2024-09-06 — S&P 500, Jul–Sep 2024 (C14–C16).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2024-07-01&coed=2024-08-16 — 2-year CMT, Jul–Aug 2024 (C14, C15).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=2025-01-21&coed=2025-04-15 — Nasdaq Composite, Jan and Apr 2025 (C17, C18).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DJIA&cosd=2025-01-21&coed=2025-04-15 — Dow, Jan and Apr 2025 (C17, C18).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2025-01-21&coed=2025-04-15 — S&P 500, Jan and Apr 2025 (C17, C18).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2025-03-31&coed=2025-04-15 — 10-year CMT, Apr 2025 (C18).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS&cosd=2025-03-31&coed=2025-04-15 — broad trade-weighted dollar, Apr 2025 (C18).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2022-06-08&coed=2022-11-11 — 2-year CMT, Jun–Nov 2022 (C07–C10).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2018-01-31&coed=2020-03-17 — 10-year CMT, 2018–2020 dates (C02–C05).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2019-09-12&coed=2019-09-20 — S&P 500, Sep 2019 (C04).
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=2018-01-26&coed=2018-02-09 — VIX, Jan–Feb 2018 (C02).

**Research / institutional**
- https://www.bis.org/publ/bisbull90.htm — BIS Bulletin 90, Aug 2024 turbulence and carry unwind (summary page) (C15).
- https://www.bis.org/publ/bisbull90.pdf — BIS Bulletin 90 PDF (fetch returned only the summary text) (C15).
- https://ideas.repec.org/a/taf/ufajxx/v77y2021i3p35-51.html — Augustin, Cheng and Van den Bergen (2021), "Volmageddon" FAJ abstract (C02).

**News (secondary; reaction levels, times and consensus as reported)**
- https://www.cnbc.com/amp/2022/09/12/stock-futures-are-higher-as-wall-street-awaits-key-inflation-report-.html — CNBC, 13 Sep 2022 close and CPI consensus (C09).
- https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670 — NBC, 10 Nov 2022 close, consensus and yields (C10).
- https://www.cnbc.com/amp/2018/02/02/us-futures-move-lower-as-investors-worry-about-rising-yields.html — CNBC, 2 Feb 2018 close and earnings (C02).
- https://money.cnn.com/2018/02/05/investing/stock-market-today-dow-jones/ — CNN, 5 Feb 2018 intraday and close (C02).
- https://www.etf.com/sections/news/vix-etns-closure-accelerated — ETF.com on the XIV acceleration (C02).
- https://amp.cnn.com/cnn/2018/12/19/investing/stock-market-today-dow — CNN, 19 Dec 2018 FOMC-day reaction (C03).
- https://www.npr.org/2018/12/26/680119113/after-big-losses-investors-keep-a-look-out-for-santa-claus-rally — NPR, 24–26 Dec 2018 (C03).
- https://fortune.com/2019/01/04/dow-surges-750-points-strong-hiring-data-fed-chair/ — Fortune, 4 Jan 2019 (C03).
- https://komonews.com/news/nation-world/dow-sinks-29-after-rate-cut-fails-to-stem-markets-dread-03-03-2020 — AP via KOMO, 3 Mar 2020 (C05).
- https://www.pbs.org/newshour/economy/dow-dives-2997-points-on-fears-pandemic-will-cause-recession — AP via PBS, 16 Mar 2020 (C05).
- https://www.cnbc.com/2020/03/15/traders-await-futures-open-after-fed-cuts-rates-launches-easing-program.html — CNBC, 15 Mar 2020 futures limit-down (C05).
- https://www.cnbc.com/2022/06/13/fed-reportedly-may-hike-rates-by-three-quarters-of-a-point-this-week.html — CNBC on the WSJ 75 bp report (C07).
- https://www.nbcnews.com/business/markets/stocks-jump-powell-signals-fed-will-stay-tough-inflation-dow-snaps-5-d-rcna33806 — NBC, 15 Jun 2022 close (C07).
- https://www.morganstanley.com/campaigns/wealth-management/move-report/move-report2022june16 — Morgan Stanley "1% Move Report", 16 Jun 2022 (C07).
- https://www.cnbc.com/2022/08/25/stock-market-futures-open-to-close-news.html — CNBC, 26 Aug 2022 Jackson Hole session (C08).

**Search results only (titles seen, content not read)**
- https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_flashcrash0314.pdf — CFTC OCE flash-crash paper (search result only) (C01).
- https://ph.investing.com/news/stock-market-news/us-stockswall-street-rises-as-oil-fears-recede-market-awaits-fed-53046 — headline about 17 Sep 2019 oil and Fed (search result only) (C04).
- https://clsbluesky.law.columbia.edu/2022/02/22/an-academic-critique-of-the-secs-gamestop-report/ — academic critique of the SEC GameStop report (search result only) (C06).

**Attempted but not readable**
- https://www.fitchratings.com/research/sovereigns/fitch-downgrades-united-states-long-term-ratings-to-aa-from-aaa-outlook-stable-01-08-2023 — blocked from this environment (C12).
- https://credit-suisse.com/articles/media-releases/2018/02/en/credit-suisse-announces-event-acceleration-xiv-etn.html — redirects to a UBS landing page (C02).
- https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240731a.pdf — fetch budget exhausted (C15).

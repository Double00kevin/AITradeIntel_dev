# D-003-04 — Intermarket Relationships and Sector Rotation

## What this file covers / how to use it

- The causal mechanisms that link Treasuries, real and nominal rates, the US dollar, the Nasdaq-100 / S&P 500 / Russell 2000, gold, crude oil, the VIX complex, credit spreads, sectors, growth vs value, and defensives vs cyclicals.
- Each link is written as a short causal chain with an evidence label, plus the conditions under which it breaks.
- Regimes (risk-on/off, inflationary vs disinflationary, growth scare vs recovery), stock-bond correlation regimes, breadth and index concentration.
- A practical cross-market dashboard and a narrative-falsification method you can run before and during the session.
- Use it to **challenge** a narrative, not to generate signals. Macro release details are in D-003-01-macroeconomic-catalysts.md; options/VIX-futures mechanics in D-003-05-options-and-futures-mechanics.md; time-of-day and breadth-tick behaviour in D-003-06-intraday-market-behavior.md; inverse/volatility ETPs in D-003-07-inverse-etf-mechanics.md; who trades and why in D-003-03-market-participants.md.

## Evidence-label legend

| Label | Meaning in this file |
|---|---|
| **[VERIFIED FACT]** | Checked against a primary/official source read for this file (FRED, Fed, Cboe, MSCI, index provider, fund sponsor) |
| **[EMPIRICAL FINDING]** | Result of a cited study or dataset |
| **[ESTABLISHED THEORY]** | Textbook mechanism, identity or definition |
| **[MODEL ASSUMPTION]** | An assumption a model or vendor makes |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned, consistent with evidence, not directly tested |
| **[UNVERIFIED]** | Could not be confirmed from a source read this session |
| **[RESEARCH HYPOTHESIS]** | A testable claim for Kevin to test |

"Trading-community belief" marks conventional wisdom that is not evidence.

---

## 0. Ground rules for intermarket reasoning

### 0.1 Three kinds of links

| Kind | Example | Stability |
|---|---|---|
| **Identity / arithmetic** | Bond price falls when its yield rises; nominal yield = real yield + breakeven inflation (by construction of the breakeven) | Always holds **[ESTABLISHED THEORY]** |
| **Economic mechanism** | Higher real rates raise the discount rate on future cash flows; a stronger dollar lowers the dollar value of foreign earnings | Holds *other things equal*; other things are rarely equal **[ESTABLISHED THEORY]** |
| **Statistical co-movement** | "Stocks and bonds move opposite"; "gold tracks real yields"; "small caps lead" | Regime-dependent; can flip sign **[EMPIRICAL FINDING]** where documented |

Most intermarket "rules" on social media are the third kind presented as if they were the first. **[PLAUSIBLE INTERPRETATION]**

### 0.2 Why correlations are not causal and not permanent

1. **Common cause.** Two markets can move together because the same news hits both (e.g., a weak payrolls print lowers yields *and* lowers cyclicals). Neither caused the other. **[ESTABLISHED THEORY]**
2. **Sign depends on the shock type.** AQR's model: stocks and bonds react in opposite directions to growth news and in the same direction to inflation news, so the stock-bond correlation "depends not on the level of inflation, but on the relative volatility of growth and inflation." **[EMPIRICAL FINDING]** ([Brixton et al., *JPM*, Feb 2023](https://www.aqr.com/Insights/Research/Journal-Article/A-Changing-Stock-Bond-Correlation)). When the dominant shock changes, the correlation changes.
3. **History shows sign changes.** Campbell, Sunderam & Viceira: the covariance of Treasury and stock returns was slightly positive on average over 1953–2009, unusually high in the early 1980s, and negative in the 2000s. **[EMPIRICAL FINDING]** ([NBER w14701](https://www.nber.org/papers/w14701))
4. **Weak fit at short horizons.** The AQR macro model explains about 70% of long-term variation in the US stock-bond correlation but short-term fluctuations "less well". **[EMPIRICAL FINDING]** A daily trader lives at the short horizon.
5. **Low explanatory power even where a link is real.** The Chicago Fed finds the daily gold-TIPS-yield relationship is negative and significant, but with an R² of only 0.012. **[EMPIRICAL FINDING]** ([Chicago Fed Letter 464](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464)). "Significant" ≠ "useful for today."

**Rule:** for every intermarket claim, write which kind of link it is, and what shock type it assumes.

---

## 1. Treasury prices, yields and the curve

### 1.1 Bond price ↔ yield

- Price of a fixed-coupon bond = present value of fixed cash flows discounted at its yield → **yield up ⇒ price down**, and the price change is larger for longer maturity / longer duration. **[ESTABLISHED THEORY]**
- Treasury futures (ZT, ZF, ZN, ZB, etc.) are priced off deliverable Treasuries → ZN *price* falls when 10-year-area yields rise. **[ESTABLISHED THEORY]** (contract specs not retrieved this session — the CME spec page returned no values; **[UNVERIFIED]** for deliverable ranges and tick sizes)

Chain: **stronger data / hawkish Fed repricing → expected policy path up → front-end yields up (2y) → ZT/ZF prices down; 10y moves depending on term premium and growth view.** **[ESTABLISHED THEORY]** (expectations component); size and the 10y response are empirical and vary.

### 1.2 What each part of the curve mostly reflects

| Tenor | Mostly reflects | Watch | Label |
|---|---|---|---|
| 2-year (FRED DGS2; ZT) | Expected Fed policy path over ~2 years | Moves on CPI, payrolls, FOMC | **[ESTABLISHED THEORY]** |
| 10-year (DGS10; ZN) | Expected short rates over 10 years + term premium | Growth, inflation, supply/auctions, global rates | **[ESTABLISHED THEORY]** |
| 30-year (ZB/UB) | Long-run inflation/growth + larger term premium | Supply, pension/insurer demand | **[ESTABLISHED THEORY]** |
| 2s10s slope | Policy stance vs long-run expectations | Inversion historically preceded recessions — the timing is unreliable for trading | **[PLAUSIBLE INTERPRETATION]** |

Curve "shapes" (bear steepener = long yields rising faster; bull flattener = long yields falling faster, etc.) are descriptions, not causes. A bear steepener on a supply story and a bear steepener on a growth story have different equity implications. **[PLAUSIBLE INTERPRETATION]** Auction details: D-003-01-macroeconomic-catalysts.md.

### 1.3 Nominal vs real rates (Fisher) and breakevens

- Fisher relation: nominal yield ≈ real yield + expected inflation (+ an inflation risk premium and liquidity effects in market data). **[ESTABLISHED THEORY]**
- TIPS give a market real yield: FRED **DFII10** is the 10-year Treasury inflation-indexed constant-maturity yield (source: Federal Reserve H.15), daily, from 2003. **[VERIFIED FACT]** ([FRED DFII10](https://fred.stlouisfed.org/series/DFII10))
- FRED **T10YIE** (10-Year Breakeven Inflation Rate) is "derived from 10-Year Treasury Constant Maturity Securities (DGS10) and 10-Year Treasury Inflation-Indexed Constant Maturity Securities (DFII10)"; FRED describes it as implying "what market participants expect inflation to be in the next 10 years, on average." **[VERIFIED FACT]** ([FRED T10YIE](https://fred.stlouisfed.org/series/T10YIE))
- Caveat: breakevens also contain inflation risk premium and TIPS liquidity premium, so "breakeven = expected inflation" is an approximation. **[ESTABLISHED THEORY]**
- Snapshot at research time (not a forecast): DFII10 2.73% on 2026-11-25; T10YIE 2.15 on 2026-11-27. **[VERIFIED FACT]** (FRED pages above)

**Decomposition you should do every time "yields are up":**

| Nominal 10y up because… | Real yield (DFII10) | Breakeven (T10YIE) | Typical equity reading |
|---|---|---|---|
| Growth optimism / hawkish real-rate repricing | Up | Flat | Pressure on long-duration growth valuations; cyclicals can do fine **[PLAUSIBLE INTERPRETATION]** |
| Inflation scare | Flat/up | Up | Stocks and bonds can fall together **[EMPIRICAL FINDING]** (AQR mechanism) |
| Term premium / supply | Up | Flat | Rate-sensitive equities under pressure without a growth offset **[PLAUSIBLE INTERPRETATION]** |

---

## 2. Rates → equities: the discount-rate channel and its caveats

### 2.1 The mechanism

- Equity value = present value of expected cash flows. Higher discount rate → lower present value; the effect is larger for cash flows far in the future ("long equity duration"). **[ESTABLISHED THEORY]** (dividend-discount / DCF arithmetic)
- Growth stocks (Nasdaq-heavy) have more value in distant cash flows → more sensitive to real-rate changes, other things equal. **[ESTABLISHED THEORY]**

Chain: **real yields up (DFII10) → discount rate up → long-duration equity value down more than short-duration → NQ underperforms ES; growth underperforms value.** **[ESTABLISHED THEORY]** for the direction *holding cash-flow expectations fixed*.

### 2.2 Evidence

- Bernanke & Kuttner: a surprise 25 bp cut in the fed funds target is associated with a gain of about 1% in broad stock indexes; most of the response is attributed to changes in **expected excess returns** (risk premia), not to changes in real rates or expected dividends directly. **[EMPIRICAL FINDING]** ([*JF* 60(3), 2005](https://ideas.repec.org/a/bla/jfinan/v60y2005i3p1221-1257.html)) — so the "rates → stocks" link runs largely through risk appetite, not just discounting.
- Weber: stocks with high cash-flow duration earn about 1.10% lower returns per month than short-duration stocks; the gap is roughly three times larger after high investor sentiment, and exists only among short-sale-constrained stocks. **[EMPIRICAL FINDING]** ([*JFE* 128(3), 2018](https://ideas.repec.org/a/eee/jfinec/v128y2018i3p486-503.html))
- van Binsbergen, Brandt & Koijen: short-term dividend claims have *higher* expected returns, Sharpe ratios and volatility than the index, which they say is "inconsistent with many leading theories." **[EMPIRICAL FINDING]** ([*AER* 102(4), 2012](https://ideas.repec.org/a/aea/aecrev/v102y2012i4p1596-1618.html))

### 2.3 Caveats (why "yields up = tech down" fails)

1. **Cash-flow news moves with rates.** If yields rise because growth is stronger, earnings expectations rise too. The net effect on equities can be positive. **[ESTABLISHED THEORY]**
2. **Which yield?** Nominal yields rising on breakevens (inflation) and nominal yields rising on real rates have different implications (§1.3). **[ESTABLISHED THEORY]**
3. **Risk premium dominates in the data** (Bernanke-Kuttner). A "rate" move that coincides with a risk-appetite shift may hit stocks for risk-premium reasons. **[EMPIRICAL FINDING]**
4. **Mega-cap "growth" is not a long-duration cash-flow bet in the textbook sense** when the companies already generate large current cash flows. How much of NQ's rate sensitivity is "duration" vs "sentiment/positioning" is not settled in sources read here. **[UNVERIFIED]**
5. **Intraday attribution is noisy.** NQ and ZN may both react to the same headline within the same second; neither "caused" the other. **[PLAUSIBLE INTERPRETATION]**

**[RESEARCH HYPOTHESIS] H4-1:** On days when DFII10 changes by more than its own 90th-percentile absolute daily move while T10YIE is roughly unchanged, NQ/ES relative return has the sign predicted by the duration channel more often than on days when the nominal move is breakeven-driven. Falsified if the sign agreement is no better than on other days.

---

## 3. The US dollar

### 3.1 What "the dollar" means

- **Fed Nominal Broad Dollar Index** (FRED DTWEXBGS; H.10), daily since 2006, trade-weighted. 2026 total-trade weights: Euro Area 21.007, Mexico 14.801, Canada 12.769, China 10.891, Japan 5.182. **[VERIFIED FACT]** ([FRED DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS); [Fed H.10 weights](https://www.federalreserve.gov/releases/h10/weights/))
- **ICE US Dollar Index (DXY / USDX)**: settled against six currencies — euro, yen, pound, Canadian dollar, Swedish krona, Swiss franc. **[VERIFIED FACT]** ([ICE USDX futures](https://www.ice.com/products/194/US-Dollar-Index-Futures)). Weights not retrieved this session. **[UNVERIFIED]** (commonly cited as euro-dominated; check the ICE spec PDF)
- Consequence: DXY has no Mexico or China; the Fed broad index has both. For multinational earnings exposure, the broad index is closer to trade reality. **[PLAUSIBLE INTERPRETATION]**

### 3.2 Mechanisms

1. **Translation effect (accounting):** company with foreign-currency revenue → dollar strengthens → those revenues translate into fewer dollars → reported revenue/EPS lower (before hedging). **[ESTABLISHED THEORY]**
2. **Competitiveness:** stronger dollar → US exports dearer → volume pressure for exporters over quarters. **[ESTABLISHED THEORY]**
3. **Global financial conditions:** stronger dollar often coincides with tighter global dollar funding and risk-off. **[PLAUSIBLE INTERPRETATION]** (no study read this session quantifies this for US equities)
4. **Rate-differential driver:** US yields up relative to others → capital into dollar assets → dollar up. So dollar and US yields often rise together on US-specific hawkish news. **[ESTABLISHED THEORY]** (uncovered interest parity does not hold exactly; direction is the common case, not a rule)

Chains:
- **Hawkish US surprise → 2y up → dollar up → multinational EPS translation headwind (next quarters) + tighter financial conditions (now) → equities down, multinationals more than domestic-revenue firms.** **[PLAUSIBLE INTERPRETATION]**
- **Risk-off global shock → safe-haven dollar bid → equities down.** Here the dollar is a symptom, not a cause. **[PLAUSIBLE INTERPRETATION]**

**Data gap:** the share of S&P 500 revenue earned abroad (a figure S&P DJI publishes) was not retrieved this session. **[UNVERIFIED]** Primary-source route: company 10-K geographic segment notes.

**For Kevin:** earnings-season guidance often cites FX. A company's "constant currency" vs reported growth gap tells you how much of a miss was translation, which is more likely to be treated as transitory. **[PLAUSIBLE INTERPRETATION]** (cross-ref D-003-02-stock-catalysts.md)

---

## 4. Nasdaq-100 vs S&P 500 vs Russell 2000

### 4.1 Composition differences drive "intermarket" behaviour between indices

| Index | What it is | Why it behaves differently | Label |
|---|---|---|---|
| S&P 500 (ES/MES; SPY) | 500 leading US companies, ~80% of available US market cap; cap-weighted | Broad but top-heavy | **[VERIFIED FACT]** (S&P DJI index page: "approximately 80% of available market capitalization") ([S&P 500 page](https://www.spglobal.com/spdji/en/indices/equity/sp-500/)) |
| Nasdaq-100 (NQ/MNQ; QQQ) | 100 largest non-financial Nasdaq-listed companies, modified cap-weighted | Heavier tech/communication/consumer-discretionary megacaps → more growth/"duration" and AI-theme sensitivity | **[UNVERIFIED]** for methodology wording (Nasdaq methodology PDF fetch failed) |
| Russell 2000 (RTY/M2K; IWM) | Small caps | More domestic revenue, more leverage and floating-rate debt (claimed), more unprofitable firms | **[UNVERIFIED]** for quantitative debt claims (see §4.3) |

### 4.2 Concentration

- SPY top-10 holdings on Nov 25, 2026 (fund weights from State Street): Apple 8.37%, Microsoft 5.86%, NVIDIA 5.82%, Amazon 3.87%, Alphabet A 2.58%, Broadcom 2.31%, Meta 2.17%, Alphabet C 2.08%, Eli Lilly 1.80%, Berkshire B 1.74%. Sum of these ten lines = **36.60%** (this file's own sum; the page does not report a total). Alphabet appears twice because of two share classes, so the top-10 *companies* weigh slightly more. **[VERIFIED FACT]** for the lines ([SSGA SPY page](https://www.ssga.com/us/en/intermediary/etfs/spdr-sp-500-etf-trust-spy))
- **Equal weight:** the S&P 500 Equal Weight Index holds the same constituents with each allocated "0.2% of the index total at each quarterly rebalance." **[VERIFIED FACT]** ([S&P DJI equal-weight index page](https://www.spglobal.com/spdji/en/indices/equity/sp-500-equal-weight-index/)). RSP is the Invesco S&P 500 Equal Weight ETF. **[VERIFIED FACT]** ([Invesco RSP page](https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=RSP)) (fund objective/fees not shown on the page read)

Chains:
- **A handful of megacaps rally → SPY/ES up while the median stock is flat → RSP/SPY ratio falls → "index strength" is narrow.** **[ESTABLISHED THEORY]** (arithmetic of cap weighting)
- **Megacaps sell off while the rest rises → ES flat/down, RSP up → rotation, not broad risk-off.** **[ESTABLISHED THEORY]**

### 4.3 Russell 2000 sensitivity: floating-rate debt and domestic growth

- Mechanism: firms with more floating-rate or short-maturity debt → higher short rates raise interest expense quickly → earnings hit → small caps more sensitive to the policy-rate path. **[ESTABLISHED THEORY]** (cash-flow arithmetic)
- Mechanism: more domestic revenue → more sensitive to US growth surprises, less to dollar translation. **[PLAUSIBLE INTERPRETATION]**
- **Data status:** no primary or peer-reviewed source read this session quantifies the floating-rate debt share or unprofitable-company share of the Russell 2000. Statements like "X% of R2K debt is floating" circulating in media are **[UNVERIFIED]**. Route to verify: FTSE Russell constituent data plus company 10-K debt footnotes; or central-bank research on small-firm interest-rate sensitivity.

**[RESEARCH HYPOTHESIS] H4-2:** IWM/QQQ daily relative return is more negatively related to 2-year yield changes (DGS2) than to 10-year real-yield changes (DFII10). Falsified if the 10-year real-yield coefficient is the larger, more stable one.

### 4.4 Nasdaq-100 special rebalance, July 2023

- What is commonly reported: Nasdaq announced a special rebalance of the Nasdaq-100 in early July 2023, effective before the open on July 24, 2023, because the aggregate weight of companies individually above 4.5% exceeded the methodology's 48% threshold. **[UNVERIFIED]** — the Nasdaq press release and methodology PDF could not be retrieved this session (rate-limited / fetch error). Confirm against Nasdaq's own release before using dates. The *rule* itself (special rebalance if one weight exceeds 24% or weights above 4.5% sum to more than 48%) is verified from the current NDX methodology in D-003-06 §3.11 **[VERIFIED FACT]** (2026 methodology; the 2023 wording was not checked).
- Why it matters (mechanism, independent of the exact numbers): index rules that cap concentration → forced selling of the largest weights and buying of the rest by NDX-tracking funds on the effective date → QQQ/NQ composition changes, not fundamentals. **[ESTABLISHED THEORY]** (index replication). Closing-auction effects: D-003-06.

---

## 5. Gold

### 5.1 Theory

- Gold pays no coupon → holding it costs the real yield you give up → **real yields up ⇒ opportunity cost up ⇒ gold down**, other things equal. **[ESTABLISHED THEORY]**
- Additional demand channels: inflation hedge, crisis/pessimism hedge, central-bank reserve diversification, jewellery/industrial demand. **[ESTABLISHED THEORY]** (categories)

### 5.2 Evidence (through ~2021)

- Chicago Fed (Barsky, Epstein, Lafont-Mueller & Yoo, Nov 2021): real interest rates have a consistently negative relationship with gold prices across annual, quarterly and daily data; in daily data a TIPS-yield change is negatively associated with the gold price change (coefficient −0.011, significant at 1%) but R² is only 0.012. Inflation-hedge evidence is mixed; after 2001 real rates and pessimism appear dominant. **[EMPIRICAL FINDING]** ([Chicago Fed Letter 464](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464))

### 5.3 The post-2022 breakdown — what is and isn't verified

- **Verified:** central banks (and other institutions) bought more than 1,000 tonnes of gold per year for three consecutive years: 1,050.8t in 2023 and 1,044.6t in 2024, with 2022 also above 1,000t. **[VERIFIED FACT]** ([World Gold Council, Gold Demand Trends FY2024](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024))
- **Widely reported but not verified here:** that gold rose strongly from 2022 onward *despite* much higher TIPS yields, i.e., that the negative gold–real-yield relationship weakened or broke. The WGC page read does not discuss real yields, and no gold price series was retrieved. **[UNVERIFIED]**
- **Interpretation (if the breakdown is confirmed):** a large, price-insensitive buyer (official reserve managers) whose motive is not real-yield opportunity cost can dominate the marginal price → the real-yield channel still exists but is swamped. **[PLAUSIBLE INTERPRETATION]**
- **How Kevin can check it himself:** plot DFII10 against a gold price (GC futures or a gold ETF) from 2015 to now; compute the rolling 1-year correlation of daily changes before and after 2022. **[RESEARCH HYPOTHESIS] H4-3:** the rolling correlation of daily gold returns with daily DFII10 changes is less negative after 2022 than in 2015–2021. Falsified if it is equally or more negative.

**For Kevin:** gold rising alongside equities and real yields is not a "contradiction" requiring a story; it may simply mean a non-rate buyer dominates. Don't use gold as a real-rate proxy without checking the current relationship. **[PLAUSIBLE INTERPRETATION]**

---

## 6. Crude oil: inflation input vs growth signal

### 6.1 Two opposite readings of the same move

| Oil up because… | Inflation | Growth | Equity reading | Label |
|---|---|---|---|---|
| **Supply shock** (outage, OPEC+ cut, sanctions) | Up (headline CPI, breakevens) | Down (tax on consumers) | Negative for broad equities ex-energy; XLE up | **[EMPIRICAL FINDING]** (direction; Kilian & Park) |
| **Demand shock** (global growth stronger) | Up | Up | Can be positive for equities | **[EMPIRICAL FINDING]** |

- Kilian & Park: US real stock returns respond very differently to oil price changes depending on whether they are driven by demand or supply shocks; together these shocks account for 22% of the long-run variation in US real stock returns; industry responses are consistent with transmission through lower domestic final demand. **[EMPIRICAL FINDING]** ([*International Economic Review* 50(4), 2009](https://ideas.repec.org/a/ier/iecrev/v50y2009i4p1267-1287.html))

### 6.2 How to tell which one you are seeing (in real time, roughly)

- Supply-shock fingerprint: oil up on a specific supply headline; breakevens up; cyclicals ex-energy down; airlines/transports down; equities down. **[PLAUSIBLE INTERPRETATION]**
- Demand fingerprint: oil up with copper/industrial metals, cyclicals up, credit spreads tighter, equities up. **[PLAUSIBLE INTERPRETATION]**
- Oil *down* can be good (lower inflation, consumer relief) or bad (growth scare). Same ambiguity. **[ESTABLISHED THEORY]**

**[RESEARCH HYPOTHESIS] H4-4:** On days with a large CL move, the sign of the ES response is predicted better by the simultaneous sign of the HY OAS change (demand vs stress) than by the sign of the oil move itself. Falsified if oil's own sign is the better predictor.

---
## 7. The VIX complex

### 7.1 What the VIX is (construction)

- Objective: "the market's expectation of 30-day forward looking volatility of the U.S. equity market." **[VERIFIED FACT]** ([Cboe VIX methodology](https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf))
- Inputs: standard AM-settled SPX options and PM-settled SPXW weeklies (excluding SPXW that expire on the same date as AM-settled SPX), Cboe Options Exchange quotes only, bid/ask midpoints; near- and next-term expirations chosen by a "Bracket Method" and interpolated to 30 days. **[VERIFIED FACT]**
- Strike selection: moving outward from the at-the-money strike, zero-bid options are excluded, and after two consecutive zero-bid strikes no further strikes are used in that direction. **[VERIFIED FACT]**
- Formula: per term, σ² = (2/T) Σ (ΔKᵢ/Kᵢ²) e^(RT) Q(Kᵢ) − (1/T)(F/K₀ − 1)²; VIX = 100 × √(30-day interpolated variance), annualised. **[VERIFIED FACT]** (variance-swap-style, "model-free"; it is not Black-Scholes IV of one option)

Implications:
- VIX is a **price of options** (insurance), not a forecast of direction. It rises when demand for SPX options rises *or* when supply of option liquidity falls. **[ESTABLISHED THEORY]**
- Because the formula weights out-of-the-money puts heavily (1/K²), heavy put demand and skew moves push VIX up even if at-the-money IV changes less. **[ESTABLISHED THEORY]** (from the formula)
- VIX can rise in a rally if call demand and realized volatility rise (e.g., a melt-up). "VIX up = stocks down" is a strong statistical tendency, not an identity. **[PLAUSIBLE INTERPRETATION]**

### 7.2 VIX vs realized volatility (the variance risk premium)

- Implied variance usually exceeds subsequently realized variance; the gap is the **variance risk premium (VRP)**. **[ESTABLISHED THEORY]**
- Bollerslev, Tauchen & Zhou: the VRP (implied minus realized variance) explains a nontrivial share of aggregate US stock return variation after 1990; higher VRP predicts higher future returns, strongest at a quarterly horizon, outperforming P/E, the default spread and the consumption-wealth ratio; results depend on model-free implied vol and high-frequency realized variance. **[EMPIRICAL FINDING]** ([*RFS* 22(11), 2009](https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4463-4492.html))

Practical reading:
- VIX far above recent realized vol → market paying up for protection (fear or event premium). **[PLAUSIBLE INTERPRETATION]**
- VIX close to or below realized → insurance is "cheap" relative to what is happening; often seen when realized vol spikes faster than options reprice. **[PLAUSIBLE INTERPRETATION]**
- These are quarterly-horizon findings. Do not assume a same-day signal. **[EMPIRICAL FINDING]** (horizon)

### 7.3 VIX term structure and VIX futures (summary; mechanics in 05/07)

- VIX futures (VX) settle to a special opening quotation of VIX at expiry; futures for later months normally trade above spot in calm markets (contango) and below spot in stress (backwardation). **[ESTABLISHED THEORY]** (settlement detail not re-read this session — see D-003-05)
- Chain: **shock → spot VIX jumps more than later-month futures → front of the curve inverts (VX1 > VX2) → term-structure inversion is a stress signal.** **[PLAUSIBLE INTERPRETATION]**
- VIX ETPs hold VIX futures, not spot VIX; leveraged and inverse ETPs rebalance daily. February 5, 2018: leveraged long and inverse VIX ETPs both had to buy VIX futures before their 16:15 NAV; VIX rose 20 points; XIV fell 84%; VIX futures volume hit 115,862 contracts; dealers hedged by selling E-minis. **[EMPIRICAL FINDING]** ([BIS Quarterly Review, March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm)). See D-003-07-inverse-etf-mechanics.md and D-003-03-market-participants.md §5.3.

**For Kevin:** treat VIX level, VIX-vs-realized, and VX1/VX2 as three different readings: price of insurance, premium vs reality, and urgency of near-term demand.

---

## 8. Credit spreads as risk appetite

### 8.1 Data

- **ICE BofA US High Yield Index OAS** (FRED BAMLH0A0HYM2): option-adjusted spread of USD below-investment-grade corporate bonds over a spot Treasury curve; daily close; constituents need >1 year to maturity, fixed coupon, ≥ $100 million outstanding; rebalanced on the last calendar day of each month. Latest observation at research time: 3.77 on 2026-11-26. **Since April 2026 FRED shows only three years of history for this series.** **[VERIFIED FACT]** ([FRED BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2))
- **Excess Bond Premium (EBP)** (Gilchrist & Zakrajšek): the component of corporate spreads "not directly attributable to expected default risk"; described by the Fed as "an effective measure of investor sentiment or risk appetite in the corporate bond market"; used to estimate 12-month recession probability; CSV updated monthly, generally after 10:00 a.m. on the fourth business day (time zone not stated on the page — presumably ET = 9:00 a.m. CT, **[UNVERIFIED]**); a staff research product, subject to revision. **[VERIFIED FACT]** ([Fed FEDS Note on EBP](https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html))

### 8.2 Mechanism

- Structural credit theory (Merton-type): equity is a call option on firm assets; debt is risk-free debt minus a put → falling equity value and rising asset volatility raise default risk → spreads widen. So equity and credit should move together, with credit spreads reacting to the same fundamentals. **[ESTABLISHED THEORY]** (Merton 1974; not re-read this session)
- Chains:
  - **Growth scare → expected defaults up + risk appetite down → HY OAS widens → equities down, small caps and leveraged firms most.** **[ESTABLISHED THEORY]**
  - **Equity sell-off with HY OAS stable → stress is equity-specific (positioning, valuation, one sector), not a credit event.** **[PLAUSIBLE INTERPRETATION]**
  - **Spreads widening while equities rise → divergence; one market is wrong or reacting to different information.** **[PLAUSIBLE INTERPRETATION]** (trading-community belief that "credit leads equities" is not verified by a study read here — **[UNVERIFIED]**)

### 8.3 HYG / LQD as intraday proxies

- FRED OAS is daily; for intraday, traders watch credit ETFs (e.g., HYG for high yield, LQD for investment grade) and their ratio to Treasury ETFs. **[PLAUSIBLE INTERPRETATION]** (fund details not retrieved this session — **[UNVERIFIED]** for index, duration, and holdings)
- Caveats: credit ETF prices mix spread changes and Treasury-rate changes (duration); in stress, ETF prices can deviate from NAV (premium/discount disclosure under Rule 6c-11, see D-003-03 §1.8). **[ESTABLISHED THEORY]** (duration); **[VERIFIED FACT]** (disclosure rule)
- Better proxy for *spread* vs *rate*: compare HYG to a Treasury ETF of similar duration, or use LQD vs a Treasury ETF for IG. **[PLAUSIBLE INTERPRETATION]**

---

## 9. Stock–bond correlation regimes

### 9.1 Why the sign changes

- AQR model: growth news → stocks and bonds move **opposite** (good growth: stocks up, yields up/bond prices down) → negative stock–bond return correlation; inflation news → both move **the same way** (higher inflation: stocks down, bonds down) → positive correlation. The correlation depends on the relative volatility of growth vs inflation shocks. **[EMPIRICAL FINDING]** ([Brixton et al. 2023](https://www.aqr.com/Insights/Research/Journal-Article/A-Changing-Stock-Bond-Correlation))
- The stock–bond correlation "was consistently negative" over the first two decades of the 21st century (AQR). **[EMPIRICAL FINDING]**
- Over 1953–2009 the covariance was slightly positive on average, high in the early 1980s, negative in the 2000s (Campbell, Sunderam & Viceira). **[EMPIRICAL FINDING]** ([NBER w14701](https://www.nber.org/papers/w14701))
- AQR (writing with data through 2022) argued that higher inflation uncertainty could keep the correlation elevated this decade. That a positive correlation actually prevailed in 2022 is widely reported; a measured figure for 2022 was not retrieved this session. **[UNVERIFIED]** (the brief's "sign flipped around 2022" — consistent with AQR's framing but not numerically verified here)

### 9.2 Why it matters to an index futures trader

| Regime | Bad-news day looks like | What hedges | Implication |
|---|---|---|---|
| Negative correlation (growth shocks dominate) | ES down, ZN up (yields down) | Treasuries hedge equities | "Flight to quality" days; risk parity comfortable **[PLAUSIBLE INTERPRETATION]** |
| Positive correlation (inflation shocks dominate) | ES down, ZN down (yields up) | Neither; cash, maybe commodities | CPI/PCE days hit both; diversified and risk-parity portfolios de-risk **[MODEL ASSUMPTION]** (ECB stylised model, D-003-03 §3.11) |

**[RESEARCH HYPOTHESIS] H4-5:** The 60-day rolling correlation between daily ES returns and daily ZN returns is more positive in months with higher CPI-surprise magnitude. Falsified if no relation. (Use first-reported CPI surprises; see D-003-01.)

### 9.3 Practical check before a session

1. Look at the last 20–60 days: did ES and ZN prices mostly move opposite (negative regime) or together (positive)?
2. If together, expect inflation releases (CPI, PCE, wages) to matter more for equities than growth releases, and expect "yields up" to read as "bad for stocks". **[PLAUSIBLE INTERPRETATION]**
3. If opposite, expect growth releases (payrolls, ISM, claims) to drive both, and "yields down" to coincide with "stocks down" on weak data. **[PLAUSIBLE INTERPRETATION]**

---

## 10. Sectors, growth vs value, defensive vs cyclical

### 10.1 Classification and instruments

- **GICS** (jointly developed by MSCI and S&P Dow Jones Indices): four tiers — Sectors, Industry Groups, Industries, Sub-Industries — with 11 sectors: Energy, Materials, Industrials, Consumer Discretionary, Consumer Staples, Health Care, Financials, Information Technology, Real Estate, Communication Services, Utilities. **[VERIFIED FACT]** ([MSCI GICS](https://www.msci.com/our-solutions/indexes/gics))
- **Select Sector SPDR ETFs:** XLC (Communication Services), XLY (Consumer Discretionary), XLP (Consumer Staples), XLE (Energy), XLF (Financials), XLV (Health Care), XLI (Industrials), XLB (Materials), XLRE (Real Estate), XLK (Technology), XLU (Utilities). **[VERIFIED FACT]** ([State Street Select Sector ETFs](https://www.ssga.com/us/en/intermediary/capabilities/equities/sector-investing/select-sector-etfs))
- Note: Alphabet and Meta sit in Communication Services, Amazon and Tesla-type names in Consumer Discretionary under GICS, so "tech" exposure is spread across XLK, XLC and XLY. **[PLAUSIBLE INTERPRETATION]** (sector assignment of specific companies not verified this session — **[UNVERIFIED]**)

### 10.2 Defensive vs cyclical (mechanism)

| Group | Sectors (typical) | Why | Sensitivity |
|---|---|---|---|
| Defensive | Utilities, Consumer Staples, Health Care | Demand less tied to the cycle; stable cash flows | Lower growth beta; utilities also rate-sensitive (bond-like) **[ESTABLISHED THEORY]** |
| Cyclical | Industrials, Materials, Consumer Discretionary, Financials, Energy | Revenue tied to growth, capex, credit, commodity prices | Higher growth beta **[ESTABLISHED THEORY]** |
| Rate-sensitive | Utilities, Real Estate (yield proxies); Financials (net interest margin, curve-sensitive) | Discount rate and funding cost; banks benefit from steeper curves | Direction depends on *which* rate and curve shape **[PLAUSIBLE INTERPRETATION]** |

Ratios to watch: **XLY/XLP** (cyclical vs defensive consumer), **XLK/XLU** (growth/duration vs defensive yield), **XLI/XLU**, **XLF vs curve slope**. These are trader-constructed gauges; their predictive value is not established by a study read here. **[PLAUSIBLE INTERPRETATION]**

### 10.3 Growth vs value

- Fama-French data library provides HML (value minus growth by book-to-market) and size factors, daily and monthly, plus 5–49 industry portfolios with daily versions; updated monthly (table through September 2026 at research time). **[VERIFIED FACT]** ([Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html))
- Mechanism link: growth = longer equity duration → more negative sensitivity to real-yield rises **in theory** (§2). Value = more financials/energy/industrials → more cyclical and commodity exposure. **[ESTABLISHED THEORY]** with caveats from Weber (2018) and van Binsbergen et al. (2012) above.
- Growth/value ETF pairs (e.g., IVW/IVE, VUG/VTV) are practical proxies; not verified this session. **[UNVERIFIED]**

### 10.4 Business-cycle sector rotation: belief vs evidence

- The "sector rotation clock" (early cycle: financials/discretionary; mid: tech/industrials; late: energy/materials; recession: staples/utilities/health care) is a **trading-community belief** and practitioner framework.
- Its known weak point: business-cycle phases are identified with hindsight (NBER dating lags), so "rotate at the turn" assumes knowledge traders don't have in real time. **[PLAUSIBLE INTERPRETATION]**
- No peer-reviewed test was read this session. **[UNVERIFIED]** Research route: Fama-French industry portfolios + NBER dates or real-time indicators (EBP, claims).
- **[RESEARCH HYPOTHESIS] H4-6:** Using only information available in real time (e.g., the EBP rising above its 12-month average), a defensive-minus-cyclical sector portfolio earns positive returns over the next 3 months. Falsified if returns are ≤ 0 after costs out-of-sample.

---

## 11. Regimes: risk-on/off, inflation, growth

### 11.1 Growth × inflation regime matrix (expected sign patterns)

Signs are **directional tendencies implied by mechanism** — **[PLAUSIBLE INTERPRETATION]** unless marked; they will not hold every day.

| Regime (surprise direction) | 2y yield | 10y real (DFII10) | Breakeven (T10YIE) | Dollar | ES/NQ | IWM vs QQQ | HY OAS | Oil | Gold | Defensives vs cyclicals |
|---|---|---|---|---|---|---|---|---|---|---|
| **Growth up, inflation calm** ("goldilocks") | Up a bit | Up | Flat | Mixed | Up | IWM can outperform | Tighter | Up (demand) | Mixed | Cyclicals lead |
| **Growth up, inflation up** (reflation/overheating) | Up | Up | Up | Up | Mixed (rate pressure vs earnings) | Mixed | Tighter/flat | Up | Mixed | Energy/materials/financials lead |
| **Growth down, inflation up** (stagflation scare) | Up or mixed | Up/mixed | Up | Up | Down | IWM lags | Wider | Up (supply) | Up? (**[UNVERIFIED]**) | Defensives lead, but utilities hurt by rates |
| **Growth down, inflation down** (growth scare / disinflation) | Down | Down | Down | Up (haven) or down (Fed cuts) | Down at first; NQ may outperform ES as yields fall | IWM lags | Wider | Down | Up if real yields fall (theory) | Defensives lead |

Stock–bond correlation links: rows 1 and 4 are growth-dominated (negative correlation); rows 2 and 3 are inflation-dominated (positive correlation). **[EMPIRICAL FINDING]** (AQR mechanism)

### 11.2 "Risk-on / risk-off" as a measurable bundle

"Risk-off" is not a single variable. Define it as **co-movement of several gauges** and require most of them:

| Gauge | Risk-off reading |
|---|---|
| ES/NQ | Down |
| VIX and VX1–VX2 | VIX up; front of curve flattening or inverted |
| HY OAS / HYG vs Treasuries | Spreads wider / HYG underperforms |
| Treasuries | Up (in negative-correlation regimes only) |
| Dollar | Up (haven), especially vs EM |
| Defensives vs cyclicals | XLP/XLU outperform XLY/XLI |
| Breadth | Declines dominate; % above moving averages falling (D-003-06) |

If only ES and VIX move and credit/breadth don't confirm, the move is narrower (positioning, single-sector, event hedge). **[PLAUSIBLE INTERPRETATION]**

### 11.3 Inflationary vs disinflationary regimes

- Inflationary regime markers: breakevens rising, front-end yields rising on inflation data, positive stock–bond correlation, energy/materials outperforming, inflation releases moving equities more than growth releases. **[PLAUSIBLE INTERPRETATION]** (built on AQR mechanism)
- Disinflationary regime markers: breakevens falling or stable, negative stock–bond correlation, growth releases dominating, long-duration growth outperforming as yields fall. **[PLAUSIBLE INTERPRETATION]**

### 11.4 Recession and growth expectations

- Market-implied: 2y yield path and fed funds futures (policy-cut expectations; see D-003-01), HY OAS and EBP (credit stress / recession probability), curve shape, cyclical vs defensive ratios. **[VERIFIED FACT]** for EBP's use in recession probability.
- Trap: falling yields can mean "growth scare" (bad for stocks) or "inflation relief" (good for stocks). Check breakevens and credit to tell which. **[PLAUSIBLE INTERPRETATION]**

---

## 12. Relative strength, capital flows, breadth and concentration

### 12.1 Relative strength

- Relative strength (RS) of A vs B = price ratio A/B over time. Rising ratio = A outperforming. **[ESTABLISHED THEORY]** (definition)
- Evidence on persistence: time-series momentum exists in index, bond, currency and commodity futures over 1–12 months (Moskowitz, Ooi & Pedersen 2012). **[EMPIRICAL FINDING]** ([JFE abstract](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250)). Cross-sectional sector/industry momentum studies were not read this session. **[UNVERIFIED]**
- RS tells you **what** is leading, not **why**. Pair every RS observation with a mechanism from §§1–11 and a falsifier. **[PLAUSIBLE INTERPRETATION]**

### 12.2 Capital flows

- Observable flow data (ICI weekly fund flows, ETF net issuance, CFTC TFF positions) and their lags are covered in D-003-03-market-participants.md §1. Use them as weekly background; they cannot explain intraday rotation. **[VERIFIED FACT]** for lags.
- "Money rotating from tech to small caps" is a description of relative returns unless backed by flow data. Relative price moves can occur with zero net flow (prices adjust, holders don't change). **[ESTABLISHED THEORY]** (every trade has a buyer and seller)

### 12.3 Breadth (summary; intraday details in D-003-06)

- Definitions: advance/decline (A/D) count and cumulative A/D line; up/down volume; % of index members above their 50- or 200-day moving average; new highs vs new lows; NYSE TICK = number of NYSE stocks last trading on an uptick minus those on a downtick at that moment. **[ESTABLISHED THEORY]** (definitions; data-vendor symbol names not verified)
- Mechanism: cap-weighted index can rise while most stocks fall (concentration). Breadth measures the *median* stock's experience. **[ESTABLISHED THEORY]**
- Claim "breadth divergences precede index tops": **trading-community belief**; no study read this session. **[UNVERIFIED]**

### 12.4 Index concentration

- Top 10 SPY holdings ≈ 36.6% of the fund (Nov 25, 2026, own sum of State Street lines; §4.2). **[VERIFIED FACT]** (lines) / own calculation (total).
- Consequences:
  - ES/SPY and NQ/QQQ moves can be dominated by a few earnings reports or one theme. **[ESTABLISHED THEORY]**
  - "Market up" with RSP/SPY falling = narrow advance; "market down" with RSP/SPY rising = megacap-specific selling. **[ESTABLISHED THEORY]**
  - Index rules that cap concentration (e.g., Nasdaq-100 special rebalance, §4.4) can force mechanical trades. **[ESTABLISHED THEORY]** (dates **[UNVERIFIED]**)
- **[RESEARCH HYPOTHESIS] H4-7:** On megacap earnings days (top-5 S&P weights), ES's intraday range is explained more by the reporting stock's move × its index weight than by macro gauges. Falsified if macro gauges (ZN, DXY, VIX) explain more.

---
## 13. Practical cross-market observation framework

### 13.1 The dashboard (what to watch and why)

Keep it to one screen. Each row: what it proxies, the causal chain it lets you test, and what would confirm or contradict a narrative.

| # | Instrument / series | Proxies | Main chain it tests | Confirms risk-on if… | Contradicts risk-on if… |
|---|---|---|---|---|---|
| 1 | **2-year yield** (DGS2; ZT futures) | Expected Fed path | Data/Fed → policy path → equities | Rising on good growth data with stocks up | Rising on inflation data with stocks down |
| 2 | **ZN / 10-year yield** (DGS10) | Growth + inflation + term premium | Discount-rate channel | Yields up modestly with ES up (growth) | Yields up sharply with NQ down (rate shock) |
| 3 | **ZB / 30-year** | Long-run inflation/term premium, supply | Supply/term premium | Stable | Long-end selling on supply headlines |
| 4 | **10y real yield** (DFII10, daily) and **breakeven** (T10YIE) | Real vs inflation decomposition | §1.3 table | Breakevens stable | Breakevens jumping (inflation scare) |
| 5 | **Dollar**: DXY (6 currencies) or Fed broad index | Global financial conditions, translation | §3 | Dollar flat/down | Dollar up sharply with equities down (haven) |
| 6 | **CL** (crude) | Inflation input / growth | §6 supply vs demand | Oil up with cyclicals and credit tightening (demand) | Oil up on supply headline, breakevens up, equities down |
| 7 | **GC** (gold) | Real rates, fear, official demand | §5 | — (ambiguous) | Use only after checking current gold–real-yield correlation |
| 8 | **VIX**, **VX1/VX2** (front two VIX futures) | Price of insurance; urgency | §7 | VIX falling; contango | VIX up; VX1 ≥ VX2 (inversion) |
| 9 | **HYG vs LQD / Treasuries**; HY OAS (daily) | Credit risk appetite | §8 | HY outperforming; spreads tighter | Spreads widening while equities rise (divergence) |
| 10 | **RSP/SPY** | Breadth vs concentration | §4.2, §12.4 | Ratio rising (broad participation) | Index up, ratio falling sharply (narrow) |
| 11 | **IWM/QQQ** | Small/domestic/levered vs megacap growth | §4.3 | IWM outperforming on growth news | IWM lagging on rate rises (financing cost) |
| 12 | **XLK/XLU**, **XLY/XLP**, **XLI/XLU** | Growth/cyclical vs defensive | §10 | Cyclicals leading | Defensives leading while index rises (hedged rally) |
| 13 | **Breadth**: A/D, up/down volume, NYSE TICK (D-003-06) | Median stock | §12.3 | Broad advances | Index up on negative A/D |
| 14 | **ES–ZN correlation** (20–60 day) | Stock–bond regime | §9 | — (sets interpretation) | Positive correlation → treat yields up as equity-negative |

Snapshot values at research time for calibration only (do not trade on them): DFII10 2.73% (2026-11-25), T10YIE 2.15 (2026-11-27), HY OAS 3.77 (2026-11-26). **[VERIFIED FACT]**

### 13.2 Pre-session routine (10 minutes, one step at a time)

1. **Regime check.** Note the sign of the recent ES–ZN relationship (row 14). Write "growth-dominated" or "inflation-dominated". **[PLAUSIBLE INTERPRETATION]**
2. **Overnight move decomposition.** If yields moved, decompose with DFII10/T10YIE from the prior close (daily data). Write "real-rate move", "inflation move" or "term premium/supply". (Intraday real yields are not on FRED; you are using prior-day context.) **[VERIFIED FACT]** for FRED's daily frequency.
3. **Stress gauges.** VIX level, VX1 vs VX2, HY OAS direction over the last week. Write "stress rising / falling / flat".
4. **Leadership.** RSP/SPY, IWM/QQQ, XLK/XLU direction over the last 5 days. Write the leadership in one line.
5. **Today's scheduled catalysts.** From D-003-01: which release hits which part of the dashboard first (e.g., CPI → 2y and breakevens → NQ).
6. **Write one narrative and its falsifier** (§13.3) before the open.

### 13.3 How to form a narrative and the evidence that would falsify it

Write each narrative as: **cause → first market to react → transmission → equity outcome**, then list what you would see if it were *wrong*.

| Narrative | Should see (all or most) | Falsified by |
|---|---|---|
| **"Rate shock is hitting tech"** | Real yields (DFII10/2y) up; ZN down; NQ underperforms ES; XLK/XLU down; IWM also weak (financing) | NQ down while ZN is **up** (yields falling) → growth/risk-off story instead; or NQ down with yields flat → company/theme-specific |
| **"Inflation scare"** | Breakevens up; 2y up; ES and ZN down together; XLE up; CL often up | Breakevens flat while nominal up → real-rate/term-premium story; stocks up with yields up → growth story |
| **"Growth scare"** | 2y down; curve moves; oil down; HY OAS wider; XLY/XLP and XLI/XLU down; IWM lags | Credit tight and cyclicals stable → probably positioning, not growth; oil down on supply news → not a demand signal |
| **"Risk-off flight to safety"** | VIX up; VX1 ≥ VX2; ZN up (if negative-correlation regime); dollar up; HY wider; breadth weak | Credit flat, breadth fine, VIX up only modestly → event hedging or single-sector move |
| **"Rotation, not risk-off"** | SPY flat/down but RSP up; IWM up; A/D positive; VIX flat; HY flat | RSP down too, VIX up, credit wider → broad de-risking |
| **"Megacap-led / narrow rally"** | SPY/QQQ up; RSP/SPY down; A/D flat/negative | RSP/SPY up, A/D strong → broad rally |
| **"Dollar strength hurting multinationals"** | Dollar up; large multinationals lag domestic-revenue names; IWM/QQQ up relatively | Dollar up but multinationals outperform → dollar not the driver today |
| **"Oil supply shock"** | Supply headline; CL up; breakevens up; airlines/transports and consumer discretionary down; XLE up | Oil up with cyclicals, copper and credit improving → demand story |
| **"Vol-product / dealer flow drove it"** | Move concentrated near known mechanical clocks (expiry, ETP rebalance near close), VIX futures volume spike | No unusual VIX futures volume; move persists into next day with credit confirmation → fundamental (see D-003-03 §4–5, D-003-05) |

Discipline:
- One narrative at a time; write the falsifier **before** looking for confirmation. **[PLAUSIBLE INTERPRETATION]** (guards against confirmation bias)
- If two gauges disagree, write "unresolved" instead of choosing the one that fits your position.
- At end of session, record which narrative survived. This is the input for the end-of-session review framework in D-003-09-analytical-frameworks.md.

### 13.4 Worked example (structure only — no prices invented)

Scenario type: a hotter-than-consensus CPI print in a regime where the recent ES–ZN correlation has been positive.

1. **Cause:** CPI above consensus (first-reported figure, see D-003-01). **[PLAUSIBLE INTERPRETATION]**
2. **First reaction (seconds):** 2y yield up; ZT/ZF/ZN down; NQ/ES down; dollar up. Chain: inflation surprise → policy path up → front-end yields up. **[ESTABLISHED THEORY]**
3. **Transmission (minutes):** check breakevens (prior-day DFII10/T10YIE only daily on FRED; intraday you rely on ZN and the 2y), VIX up?, HYG vs LQD?, XLK/XLU down?
4. **Equity outcome:** if positive-correlation regime, stocks and bonds both down is the *expected* pattern, not a "contradiction". **[EMPIRICAL FINDING]** (AQR mechanism)
5. **Falsifier:** if NQ recovers fully within the first hour while ZN keeps falling, the market is not treating the print as a valuation shock — look for competing information (components, revisions, Fed speaker, positioning). **[PLAUSIBLE INTERPRETATION]**
6. **Log:** time stamps (CT), gauges, which narrative survived.

Release-specific detail (components, consensus vs market-implied expectations, revisions): D-003-01-macroeconomic-catalysts.md. Historical timestamped episodes: D-003-08-historical-case-studies.md.

### 13.5 What you can watch in your platforms (not verified feature-by-feature)

- Futures (ES, NQ, RTY, ZT, ZN, ZB, CL, GC, VX), ETFs (SPY, RSP, QQQ, IWM, XLK, XLU, XLY, XLP, XLI, XLE, XLF, HYG, LQD) and the VIX index are standard instruments; you should be able to chart them in thinkorswim and TradingView. **[PLAUSIBLE INTERPRETATION]**
- **Not verified for this file:** exact symbols for continuous VIX futures, DXY, NYSE TICK, A/D, % above moving average; whether each platform supports ratio/spread charts (e.g., RSP/SPY) and correlation studies; whether FRED series (DFII10, T10YIE, BAMLH0A0HYM2) are available inside either platform. **[UNVERIFIED]** — check in-platform, or see D-002-market-data-discovery.md (not read for this file).
- FRED (fred.stlouisfed.org) is free and has all daily rates/credit series in this file; note the HY OAS three-year history limit since April 2026. **[VERIFIED FACT]**

---

## 14. Research hypotheses (consolidated)

| ID | Hypothesis | Data | Falsified if |
|---|---|---|---|
| H4-1 | Real-yield-driven 10y moves produce NQ-vs-ES relative moves with the duration-predicted sign more often than breakeven-driven moves | FRED DFII10, T10YIE; NQ/ES daily | Sign agreement no better |
| H4-2 | IWM/QQQ relative return is more sensitive to 2y yield changes than to 10y real yield changes | FRED DGS2, DFII10; IWM/QQQ daily | 10y real coefficient larger and more stable |
| H4-3 | Gold's daily correlation with DFII10 changes is less negative after 2022 than in 2015–2021 | Gold prices; FRED DFII10 | Equally or more negative after 2022 |
| H4-4 | On large CL-move days, ES direction is better predicted by HY OAS change than by oil's own sign | CL, ES daily; HY OAS (3-yr FRED limit) | Oil's sign predicts better |
| H4-5 | ES–ZN rolling correlation is more positive in months with larger CPI surprises | ES, ZN daily; first-reported CPI vs consensus | No relation |
| H4-6 | A real-time credit signal (EBP rising) improves defensive-minus-cyclical sector returns over the next 3 months | Fed EBP CSV; Fama-French industry portfolios or sector ETFs | Returns ≤ 0 out-of-sample after costs |
| H4-7 | On megacap earnings days, ES range is explained more by the reporting stock × index weight than by macro gauges | ES intraday; stock moves; SPY weights | Macro gauges explain more |
| H4-8 | Days when ES falls with HY OAS unchanged (no credit confirmation) show more next-day mean reversion than days with credit confirmation | ES daily; HY OAS | No difference |

Test one at a time, write the test before looking at the result, and keep out-of-sample data aside.

---

## Key takeaways

- Separate **identities** (bond price/yield; nominal = real + breakeven), **mechanisms** (discount rate, translation, supply vs demand oil shocks, structural credit) and **co-movements** (stock–bond, gold–real yield, VIX–SPX). Only identities always hold. **[ESTABLISHED THEORY]**
- The stock–bond correlation sign depends on whether growth or inflation shocks dominate; it was consistently negative for two decades and has been positive in other eras. Check the current regime before reading "yields up". **[EMPIRICAL FINDING]**
- Always decompose a nominal yield move into real yield (DFII10) and breakeven (T10YIE); rate effects on equities run largely through risk premia (Bernanke-Kuttner), and duration evidence is more complicated than "long duration = more rate-sensitive". **[EMPIRICAL FINDING]**
- Oil's equity signal depends on whether the shock is supply or demand (Kilian & Park); gold's real-yield link is real but explains little day to day, and heavy central-bank buying since 2022 is a competing driver. **[EMPIRICAL FINDING]** / **[VERIFIED FACT]**
- VIX is a model-free price of 30-day SPX variance; compare it with realized vol (variance risk premium) and with VX1/VX2 term structure. **[VERIFIED FACT]** / **[EMPIRICAL FINDING]**
- Credit (HY OAS, EBP) is the best single confirmation of whether an equity move is a broad risk-appetite shift. **[VERIFIED FACT]** (EBP as risk-appetite measure) / **[PLAUSIBLE INTERPRETATION]** (as confirmation tool)
- Index concentration is high (top-10 SPY lines ≈ 36.6% on Nov 25, 2026); use RSP/SPY and breadth to tell narrow from broad moves. **[VERIFIED FACT]** / **[ESTABLISHED THEORY]**
- Business-cycle sector rotation is a trading-community framework; treat it as a hypothesis to test, not a map. **[UNVERIFIED]**
- For every narrative, write the falsifier first, and accept "unresolved" when gauges disagree. **[PLAUSIBLE INTERPRETATION]**

## Incomplete / research gaps

The session's shared web-search budget and web-fetch budget were exhausted before these could be checked:

- **Nasdaq-100 special rebalance (July 2023):** dates and targets not verified from Nasdaq (fetch rate-limited/failed). **[UNVERIFIED]** The 48%/4.5% trigger is verified in the current methodology (D-003-06 §3.11).
- **Russell 2000 floating-rate debt / unprofitable share:** no primary or peer-reviewed figure retrieved. **[UNVERIFIED]**
- **S&P 500 foreign revenue share:** S&P DJI global sales report not retrieved. **[UNVERIFIED]**
- **DXY currency weights:** not retrieved (ICE spec PDF not read). **[UNVERIFIED]**
- **Measured 2022 stock–bond correlation sign flip:** not numerically verified (an attempt to compute from FRED data was blocked by the network proxy). **[UNVERIFIED]**
- **Gold–real-yield breakdown after 2022:** central-bank purchases verified; the price-relationship breakdown itself not verified with data. **[UNVERIFIED]**
- **CME ZN/ZB/ZT contract specifications** and **VIX futures settlement details**: not retrieved (cross-ref D-003-05).
- **HYG/LQD and growth/value ETF details**: not retrieved.
- **Peer-reviewed tests of business-cycle sector rotation, breadth divergences, and "credit leads equities"**: not found this session.
- **Merton (1974)** structural model: cited as theory, not re-read.
- **Platform features** (thinkorswim, TradingView symbols, ratio charts, FRED integration): not verified.

## Sources

All accessed 2026-11-29.

- https://fred.stlouisfed.org/series/T10YIE — FRED 10-Year Breakeven Inflation Rate: definition, source, latest value.
- https://fred.stlouisfed.org/series/DFII10 — FRED 10-Year TIPS constant-maturity yield: source H.15, latest value, start date.
- https://fred.stlouisfed.org/series/BAMLH0A0HYM2 — FRED ICE BofA US High Yield OAS: definition, composition, 3-year history limit, latest value.
- https://fred.stlouisfed.org/series/DTWEXBGS — FRED Nominal Broad U.S. Dollar Index (H.10).
- https://www.federalreserve.gov/releases/h10/weights/ — Fed H.10 broad dollar index trade weights (2026).
- https://www.ice.com/products/194/US-Dollar-Index-Futures — ICE US Dollar Index futures: six component currencies.
- https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf — Cboe VIX methodology: inputs, strike rule, formula, 30-day interpolation.
- https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4463-4492.html — Bollerslev, Tauchen & Zhou (2009), variance risk premia and expected returns, abstract.
- https://www.bis.org/publ/qtrpdf/r_qt1803t.htm — BIS Quarterly Review March 2018 box: 5 February 2018 and VIX ETPs.
- https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html — Fed FEDS Note: excess bond premium definition, recession-probability use, monthly CSV.
- https://www.aqr.com/Insights/Research/Journal-Article/A-Changing-Stock-Bond-Correlation — Brixton et al. (AQR, JPM 2023), drivers of the stock–bond correlation.
- https://www.nber.org/papers/w14701 — Campbell, Sunderam & Viceira, Inflation Bets or Deflation Hedges?, abstract (1953–2009 covariance history).
- https://www.chicagofed.org/publications/chicago-fed-letter/2021/464 — Chicago Fed Letter 464 (2021), What Drives Gold Prices?
- https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024 — World Gold Council Gold Demand Trends FY2024: central-bank purchases.
- https://ideas.repec.org/a/ier/iecrev/v50y2009i4p1267-1287.html — Kilian & Park (2009), oil price shocks and US stocks, abstract.
- https://ideas.repec.org/a/bla/jfinan/v60y2005i3p1221-1257.html — Bernanke & Kuttner (2005), stock market reaction to Fed policy, abstract.
- https://ideas.repec.org/a/eee/jfinec/v128y2018i3p486-503.html — Weber (2018), cash flow duration and equity returns, abstract.
- https://ideas.repec.org/a/aea/aecrev/v102y2012i4p1596-1618.html — van Binsbergen, Brandt & Koijen (2012), timing and pricing of dividends, abstract.
- https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250 — Moskowitz, Ooi & Pedersen (2012), time series momentum, abstract.
- https://www.msci.com/our-solutions/indexes/gics — MSCI GICS: four tiers, 11 sectors, MSCI/S&P DJI joint development.
- https://www.ssga.com/us/en/intermediary/capabilities/equities/sector-investing/select-sector-etfs — State Street Select Sector SPDR ETF list and tickers.
- https://www.ssga.com/us/en/intermediary/etfs/spdr-sp-500-etf-trust-spy — SPY top-10 holdings and weights as of Nov 25, 2026.
- https://www.spglobal.com/spdji/en/indices/equity/sp-500/ — S&P 500 index page: ~80% of available market cap.
- https://www.spglobal.com/spdji/en/indices/equity/sp-500-equal-weight-index/ — S&P 500 Equal Weight Index: 0.2% weights at quarterly rebalance.
- https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=RSP — Invesco S&P 500 Equal Weight ETF (RSP) product page.
- https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html — Ken French Data Library: factors and industry portfolios.
- https://www.cmegroup.com/markets/interest-rates/us-treasury/10-year-us-treasury-note/specs — CME 10-Year T-Note specs page (fetched, but no specification values returned; not used for facts).

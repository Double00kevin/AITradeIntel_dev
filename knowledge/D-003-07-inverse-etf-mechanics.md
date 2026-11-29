# D-003-07 — Inverse ETF Mechanics

**What this file covers / how to use it**
- How inverse and leveraged-inverse ETFs (single-stock, sector, index) actually produce their returns: daily reset, compounding, volatility drag, derivatives (swaps, futures), collateral, counterparties, costs.
- What official prospectuses for funds you are likely to use say, quoted with dates (TSLS, AAPD, TSLQ, TSLZ, NVD, SQQQ, SH, SOXS).
- What regulators (SEC, FINRA) and peer-reviewed research say, and what has gone wrong historically (XIV, SVXY, USO, fund closures, reverse splits).
- The core practical section is §14 "Thesis vs instrument": a step-by-step method, a pre-trade checklist and a decision table for intraday vs overnight vs multi-day use.
- Read §2–§4 once (mechanics), then use §14 before trades. All numerical examples are **hypothetical** and labelled; no example is market data.

**Evidence-label legend**
- **[VERIFIED FACT]** checked against a primary/official source read for this file (prospectus, SEC/FINRA page, issuer release).
- **[EMPIRICAL FINDING]** result of a cited study.
- **[ESTABLISHED THEORY]** textbook maths/mechanism.
- **[MODEL ASSUMPTION]** an assumption inside a model or a prospectus table.
- **[PLAUSIBLE INTERPRETATION]** reasoned, not tested.
- **[UNVERIFIED]** could not confirm in this session.
- **[RESEARCH HYPOTHESIS]** testable claim for you to test.

---

## 1. The product families

### 1.1 Four families, one engine

| Family | Example tickers (verified below unless marked) | Underlying | Typical daily target |
|---|---|---|---|
| Single-stock inverse (-1x) | TSLS, AAPD, NVDD | One stock | -100% of the stock's daily return |
| Single-stock leveraged inverse | TSLQ, TSLZ, NVD (-2x); NVDS (-1.5x) | One stock | -150% to -200% of daily return |
| Index inverse / leveraged inverse | SH, PSQ (-1x); SQQQ, SPXS, TZA (-3x) | S&P 500, Nasdaq-100, Russell 2000 | -100% to -300% |
| Sector leveraged inverse | SOXS (-3x) | NYSE Semiconductor Index | -300% |

- All of these are built on the same engine: **a daily exposure target, reset at each close, delivered mostly through swaps (plus futures for index funds), with the fund's cash parked in T-bills/money-market instruments** **[VERIFIED FACT]** for the funds quoted in §5 (each prospectus/holdings page cited there).
- NVDS's name ("Tradr 1.5X Short NVDA Daily ETF") appears in search results only; its prospectus was not read this session **[UNVERIFIED]** for objective details beyond the name. PSQ, SPXS and TZA prospectuses were not read this session; their -1x/-3x objectives are stated here from fund names and the Direxion/ProShares split releases cited in §11 **[UNVERIFIED]** for fee and risk details. NVDQ, AMZD and MSFD were not checked at all **[UNVERIFIED]**.

### 1.2 What changes between families (causal chain)

- Single stock -> no diversification -> higher volatility and larger single-day gaps (earnings, news, halts) -> bigger compounding effects and bigger gap-to-zero risk.
  - SEC staff: these funds "track the price of a single stock rather than an index, eliminating the benefits of diversification", and holders "will experience even greater volatility and risk than investors who hold the underlying stock itself" ([SEC OIEA statement, 8 Jul 2022 (investor.gov)](https://www.investor.gov/statement-single-stock); [Schock statement, 11 Jul 2022 (sec.gov)](https://www.sec.gov/newsroom/speeches-statements/schock-statement-single-stock-levered-or-inverse-etfs-071122)) **[VERIFIED FACT]**.
- Higher leverage multiple -> volatility drag grows roughly with L² (§3) -> holding-period sensitivity rises sharply from -1x to -2x to -3x **[ESTABLISHED THEORY]**.
- Index funds -> can use exchange-traded futures (NQ, ES) as well as swaps -> part of the exposure is centrally cleared **[VERIFIED FACT]** for SQQQ and SH holdings (§5.3).
- Single-stock funds -> mainly OTC total return swaps with banks -> counterparty and swap-capacity dependence **[VERIFIED FACT]** for TSLQ, NVD, TSLS prospectus wording (§5).

---

## 2. Daily reset: what the fund promises and what it does not

### 2.1 The promise is one day long

- TSLS: "seeks daily investment results, before fees and expenses, of 100% of the inverse" of TSLA's daily performance; returns over longer periods "may have no resemblance to -100% of the return" of TSLA ([TSLS summary prospectus, 27 Feb 2026](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.
- TSLQ: seeks daily results "that correspond to two times the inverse (-200%)" of TSLA; the single-day objective runs "from one NAV calculation to the next" ([TSLQ summary prospectus, 31 Jul 2026](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]**.
- SQQQ: seeks "three times the inverse (-3x)" of the Nasdaq-100's daily performance and states it does not seek that multiple for any other period ([SQQQ summary prospectus, 28 Sep 2026](https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm)) **[VERIFIED FACT]**.
- SEC/FINRA: most leveraged and inverse ETFs "'reset' daily, meaning that they are designed to achieve their stated objectives on a daily basis" and longer-period performance "can differ significantly" ([SEC Investor Bulletin, updated 29 Aug 2023](https://www.investor.gov/news-alerts/investor-alerts/sec-finra-investor-alert-leveraged-inverse-etfs)) **[VERIFIED FACT]**.

### 2.2 What the reset physically is

- At the close, the adviser re-sizes derivative exposure so that tomorrow's exposure = L × today's closing NAV. Direxion: "At the close of the markets each trading day, the Adviser rebalances the Fund's portfolio" ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.
- Rebalance direction (derived in Cheng & Madhavan 2009, §9): the required trade is A·(x² − x)·r, where A = NAV, x = leverage multiple, r = underlying's daily return. Because (x² − x) > 0 for every x except 0 and 1, **inverse and leveraged-inverse funds rebalance in the same direction as the day's move** ([Cheng & Madhavan, JOIM 2009, PDF](https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf)) **[ESTABLISHED THEORY]**.

**Hypothetical worked example (illustrative only, not market data)** **[ESTABLISHED THEORY]**
- -2x fund, NAV $100 at yesterday's close -> swap exposure -$200.
- Stock falls 5% today -> fund gains 10% -> NAV $110; existing exposure is now -$190 (the short shrank as the stock fell).
- Target for tomorrow = -2 × $110 = -$220 -> fund must **add $30 of short exposure** into the close, i.e. sell when the stock is already down.
- Check against formula: (x² − x) = (4 + 2) = 6; 6 × 0.05 × $100 = $30. ✓
- If the stock had instead risen 5%: NAV $90, exposure -$210, target -$180 -> fund must **cover $30** (buy) into an up day.

### 2.3 Intraday entry changes your effective leverage

- The fund's position is set at the prior close and is not re-set intraday. So if you buy after the stock has already moved, your exposure relative to *further* moves is not L **[ESTABLISHED THEORY]**.
- TSLQ prospectus: "When shares are bought intraday, the performance of the Fund's Shares relative to TSLA" may differ from the stated multiple until the next NAV calculation ([TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]**. TSLS lists "Intra-Day Investment Risk" ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.

**Model assumption** **[MODEL ASSUMPTION]**: between rebalances the fund holds a fixed number of underlying units (shares, or share-equivalents through swaps or futures) set at the prior close. Its dollar exposure therefore moves with the underlying's price, while its NAV moves by L·r.

**Formula** **[ESTABLISHED THEORY]** (arithmetic under that model): after an intraday underlying move r since the prior close, exposure per $1 of prior-close NAV = L·(1 + r) and NAV = 1 + L·r, so effective leverage = L·(1 + r) / (1 + L·r).

Worked check: a −2x fund after the stock is +20% has exposure −2 × 1.20 = −2.40 and NAV 1 − 0.40 = 0.60, so effective leverage = −2.40 / 0.60 = **−4.0x**.

**Hypothetical numbers for a -2x fund (illustrative only)**

| Stock move since prior close when you buy | Fund NAV per $1 | Your effective multiple at entry (theoretical) |
|---|---|---|
| -4% | 1.08 | about -1.78x (less than advertised) |
| +5% | 0.90 | about -2.33x |
| +10% | 0.80 | -2.75x |
| +20% | 0.60 | -4.0x |
| +25% | 0.50 | -5.0x |

**Theoretical vs actual exposure** **[PLAUSIBLE INTERPRETATION]**: these multiples are theoretical, under the fixed-unit model above. A fund's actual exposure can differ because of its swap and futures contract terms, any intraday rebalancing it does, its cash and collateral, fees and financing, and the gap between its market price and NAV. Holdings pages show positions with a lag, so the actual intraday multiple cannot be observed directly.

Causal chain: stock rallies against the fund -> NAV shrinks while the dollar size of the short grows with the stock price -> effective leverage rises -> each further 1% up-move costs a larger % of your position. **This is the mechanical reason adverse moves "accelerate" in a -2x single-stock fund during a squeeze** **[ESTABLISHED THEORY]**.

---

## 3. Compounding and volatility drag (the maths)

### 3.1 One-period identity

- Daily fund gross return ≈ 1 + L·rₜ − cₜ, where cₜ = daily costs (expenses, financing) **[ESTABLISHED THEORY]**.
- Over n days: Fund(n)/Fund(0) = Π (1 + L·rₜ) (ignoring costs). This is a **product**, not L × (sum of returns). That single fact drives everything below.

### 3.2 Deriving the drag term (small-return approximation)

Using ln(1 + y) ≈ y − y²/2 for small y **[ESTABLISHED THEORY]**:

1. Fund log return per day: ln(1 + L·r) ≈ L·r − L²·r²/2.
2. Underlying log return per day: ln(1 + r) ≈ r − r²/2, so r ≈ ln(1 + r) + r²/2.
3. Substitute (2) into (1): ln(1 + L·r) ≈ L·ln(1 + r) + (L/2)·r² − (L²/2)·r² = L·ln(1 + r) − ((L² − L)/2)·r².
4. Sum over days: ln(Fund_n/Fund_0) ≈ L·ln(S_n/S_0) − ((L² − L)/2)·Σ rₜ².
5. With annualised volatility σ over T years, Σ rₜ² ≈ σ²·T, so:

**Fund_T/Fund_0 ≈ (S_T/S_0)^L · exp( −((L² − L)/2) · σ² · T )**

- **Per-period drag in log terms ≈ −(L² − L)·σ²/2** **[ESTABLISHED THEORY]**.
- Avellaneda & Zhang give the exact continuous-time version (their Eq. 10): L_t/L_0 = (S_t/S_0)^β · exp( ((1 − β)r − f)·t + β∫λ ds + ((β − β²)/2)·∫σ² ds ), where β = leverage, r = reference interest rate, f = expense ratio, λ = borrowing cost ([Avellaneda & Zhang 2009 working paper (NYU)](https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf); published as "Path-dependence of leveraged ETF returns", SIAM J. Financial Mathematics — [DOI page, search result only](https://epubs.siam.org/doi/10.1137/090760805)) **[ESTABLISHED THEORY]**. Note (β − β²)/2 = −(L² − L)/2: same term.

### 3.3 The drag coefficient by fund type

| Multiple L | (L² − L)/2 = drag coefficient on σ²T | Example funds |
|---|---|---|
| +1 | 0 | plain ETF / stock |
| +2 | 1 | (long 2x, for comparison) |
| +3 | 3 | (long 3x, for comparison) |
| -1 | 1 | TSLS, AAPD, SH |
| -1.5 | 1.875 | NVDS (objective from name only) |
| -2 | 3 | TSLQ, TSLZ, NVD |
| -3 | 6 | SQQQ, SOXS, SPXS, TZA |

**[ESTABLISHED THEORY]**. Key reading:
- A **-1x fund has the same variance drag as a +2x fund**.
- A **-2x fund has the same drag as a +3x fund** (coefficient 3). Avellaneda & Zhang note the coefficient is "−3" for a double-short fund ([NYU PDF](https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf)) **[VERIFIED FACT]** (as stated in the paper).
- Inverse funds are structurally more exposed to volatility drag than long funds of the same absolute multiple.

### 3.4 Two important subtleties

1. **The benchmark in the formula is (S_T/S_0)^L, not L × the simple return.** For inverse funds these differ a lot even without volatility. Example (hypothetical): stock falls 50% -> (0.5)^-1 = 2.0, i.e. a "-1x" fund would be +100% on a smooth path, not +50%. Trend in your direction *helps* a daily-reset inverse fund **[ESTABLISHED THEORY]**.
2. **The approximation degrades with large daily moves** (the y²/2 expansion drops higher-order terms). On single stocks with 10–20% days it is a guide, not a calculator **[ESTABLISHED THEORY]**.

### 3.5 Validation against a prospectus table

The SQQQ summary prospectus publishes a hypothetical one-year table (assumes no dividends, no fund expenses, zero borrowing/lending rates; hypothetical, not actual returns) ([SQQQ SP, 28 Sep 2026](https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm)) **[MODEL ASSUMPTION]** (the table's own assumptions). Plugging L = -3, flat index, into the formula above:

| Index volatility (annual) | Prospectus: fund return, index flat | Formula exp(−6σ²) − 1 |
|---|---|---|
| 10% | -5.8% | -5.8% |
| 25% | -31.3% | -31.3% |
| 50% | -77.7% | -77.7% |
| 75% | -96.6% | -96.6% |
| 100% | -99.8% | -99.8% |

- Prospectus example: index **+20%** with 50% volatility -> fund **-87.10%**; formula: 1.2^-3 × exp(−1.5) − 1 ≈ -87.1% **[VERIFIED FACT]** (prospectus values) / **[ESTABLISHED THEORY]** (reconciliation).
- TSLS and AAPD prospectuses state the fund "would be expected to lose 6.04%" if the stock "provided no return over a one year period", assuming 25% annualised volatility ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm); [AAPD SP, 27 Feb 2026](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078557/d70678d497k.htm)) **[VERIFIED FACT]**. Formula for L = -1: exp(−0.0625) − 1 ≈ -6.06%; the small gap is consistent with the prospectus using discrete daily steps rather than the continuous approximation **[PLAUSIBLE INTERPRETATION]**.
- Important caveat: Direxion's assumed 25% volatility in that sentence is a table assumption, not TSLA's actual volatility **[MODEL ASSUMPTION]**. The prospectus adds that "At higher ranges of volatility, there is a chance of a significant loss of value in the Fund" even if TSLA is flat **[VERIFIED FACT]**.

### 3.6 Hypothetical worked examples (all illustrative, invented paths)

**A. Two-day chop: +10% then -10% (stock $100 -> $110 -> $99, stock -1%)** **[ESTABLISHED THEORY]**

| Fund | Day 1 | Day 2 | 2-day result | "Naive" L × (-1%) |
|---|---|---|---|---|
| -1x | -10% -> 90 | +10% -> 99 | **-1.0%** | +1% |
| -2x | -20% -> 80 | +20% -> 96 | **-4.0%** | +2% |
| -3x | -30% -> 70 | +30% -> 91 | **-9.0%** | +3% |

- Stock is down, yet every inverse fund is down. Formula check for -2x: 0.99^-2 × exp(−3 × 0.02) − 1 ≈ -3.9% (vs exact -4.0%).
- Same structure as the SEC bulletin's two-day 2x example (index -1%, 2x ETF -4%) ([SEC bulletin](https://www.investor.gov/news-alerts/investor-alerts/sec-finra-investor-alert-leveraged-inverse-etfs)) **[VERIFIED FACT]**.

**B. Steady downtrend: stock -5% on each of 5 days (stock -22.6%)**
- -2x fund: 1.10^5 − 1 = **+61.1%**, versus naive 2 × 22.6% = +45.2%. Trending in your favour -> compounding **helps** **[ESTABLISHED THEORY]**.

**C. Steady uptrend: stock +5% on each of 5 days (stock +27.6%)**
- -2x fund: 0.90^5 − 1 = **-41.0%**, versus naive -55.3%. Compounding **cushions** a trend against you (exposure shrinks as NAV falls) **[ESTABLISHED THEORY]**.

**D. Long smooth decline: stock -1% per day for 69 days (stock ≈ -50%)**
- -1x fund: 1.01^69 − 1 ≈ **+98.7%**, not +50% **[ESTABLISHED THEORY]**.

**Lesson**: Over more than one day, the result depends on **path**: trend favours you, chop destroys you. The same total move can yield very different fund outcomes. "Is my thesis right?" and "Will the path be smooth enough?" are two separate questions (§14).

### 3.7 Empirical support

- Avellaneda & Zhang tested their formula on 56 US-listed LETFs (44 ProShares double, 12 Direxion triple) over quarterly horizons from January 2008 (or inception) and report "excellent agreement between the formula and the empirical data" ([NYU PDF](https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf)) **[EMPIRICAL FINDING]**.
- Same paper: for long ProShares funds average tracking error was typically under 100 bp; **short funds showed larger errors, particularly July–November 2008, when short-selling restrictions were in place**, with financial and energy sectors largest; triple-leveraged FAS/FAZ had the largest errors **[EMPIRICAL FINDING]**. Implication: inverse funds are more exposed to disruptions in the ability to short/hedge **[PLAUSIBLE INTERPRETATION]**.
- Cheng & Madhavan: multi-day gross return is "the xth power of the gross return of the ETF's underlying index" times a scalar below one when x² > x; fund volatility is "just x times the volatility of its underlying index" ([JOIM PDF](https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf)) **[ESTABLISHED THEORY]**.
- Regulator historical examples: FINRA Regulatory Notice 09-31 reports that between 1 Dec 2008 and 30 Apr 2009 the Dow Jones U.S. Oil & Gas Index rose about 2% while a 2x fund fell 6% and a -2x fund fell 26%; a 3x Russell 1000 Financial Services fund fell 53% while the index gained roughly 8% ([FINRA RN 09-31, 11 Jun 2009](https://www.finra.org/rules-guidance/notices/09-31)) **[VERIFIED FACT]** (figures as stated by FINRA; the SEC bulletin repeats the pattern as "fell by 25 percent" for the inverse fund — minor wording difference between the two regulator pages).

---

## 4. Path dependence in one picture (text)

- Daily-reset fund = a strategy that **rebalances to constant leverage every day** -> it is short realised variance (drag term) and long trend (convexity in trending paths) **[ESTABLISHED THEORY]**.
- Cheng & Madhavan describe this as "an embedded path-dependent option" in the gross return ([JOIM PDF](https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf)) **[ESTABLISHED THEORY]**.
- Practical translation **[PLAUSIBLE INTERPRETATION]**:
  - Fast, one-directional breakdown in the stock -> inverse fund can beat L × the move.
  - Range-bound, high-volatility stock (e.g. before earnings, around big news) -> inverse fund bleeds even if the stock finishes slightly lower.
  - Squeeze / gap against you -> effective leverage rises intraday (§2.3), then a full reset at the close locks the loss in.

---

## 5. What the prospectuses actually say (fund-by-fund)

All figures are as stated in the cited document on the stated date. Expense ratios change; always re-check the current summary prospectus.

### 5.1 Comparison table

| Fund (issuer) | Objective (daily) | Underlying | Expense ratio as stated | Doc / date | "Total loss" trigger language |
|---|---|---|---|---|---|
| TSLS (Direxion) | -100% | TSLA | Mgmt 0.75%; total 0.95%; no waiver shown | SP 27 Feb 2026 | "if the level of TSLA approaches a 100% increase at any point in the day, an investor could lose their entire investment" |
| AAPD (Direxion) | -100% | AAPL | Mgmt 0.75%; total 0.96% (incl. 0.05% acquired fund fees) | SP 27 Feb 2026 | same wording for AAPL "approaches a 100% increase" |
| TSLQ (Tradr) | -200% | TSLA | Mgmt 0.95%; other 0.26%; total 1.21%; waiver (0.06)%; net 1.15%, cap through 31 Jul 2027 (excludes e.g. swap fees, leverage interest) | SP 31 Jul 2026 | "a single day movement in TSLA approaching 50% at any point in the day could result in the total loss" |
| TSLZ (REX/T-Rex) | ~-200% | TSLA | Total 1.05% "as of 11/25/2026" | Fund page | if TSLA moves more than 50% against the fund in one day, investors could lose everything |
| NVD (GraniteShares) | -200% | NVDA | Mgmt 1.30%; other 0.09%; AFFE 0.03%; total 1.42%; waiver -0.12%; net 1.30% | SP 28 Oct 2026 | "could lose the full principal value ... within a single day"; fund "could theoretically lose an amount greater than its net assets" if NVDA rises more than 50% |
| SQQQ (ProShares) | -300% | Nasdaq-100 | Mgmt 0.75%; other 0.19%; total 0.94%; waiver cap 0.95% through 30 Sep 2027 | SP 28 Sep 2026 | "If the Index approaches a 33% gain at any point in the day, you could lose your entire investment" |
| SH (ProShares) | -100% | S&P 500 | Gross 0.88% / net 0.88% | Fund page, accessed 29 Nov 2026 | not read in prospectus this session |
| SOXS (Direxion) | -300% | NYSE Semiconductor Index (ICESEMIT) | Gross 1.00% / net 1.00% | Fact sheet "as of 09/30/2026" | not read in prospectus this session |

Sources: [TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm); [AAPD SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078557/d70678d497k.htm); [TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm); [TSLZ fund page](https://rexshares.com/tslz/); [NVD SP](https://www.sec.gov/Archives/edgar/data/0001689873/000149315226049088/form497k.htm); [SQQQ SP](https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm); [SH fund page](https://www.proshares.com/our-etfs/leveraged-and-inverse/sh); [SOXL/SOXS fact sheet](https://www.direxion.com/uploads/SOXL-SOXS-Fact-Sheet.pdf). **[VERIFIED FACT]** for every cell above.

**Why the trigger numbers differ (100% / 50% / 33%)** **[ESTABLISHED THEORY]**: a fund with multiple L loses 100% when L × r = -100%, i.e. r = 100%/|L|. -1x -> +100%; -2x -> +50%; -3x -> +33.3%. The prospectus language is simply this arithmetic, applied to the **intraday** move from the prior close, not only the closing move.

**Documentation hygiene example** **[VERIFIED FACT]**: the [TSLQ fund page](https://www.tradretfs.com/tslq) showed gross 1.23% / net 1.17% with a cap "effective until July 31, 2025", while the 31 Jul 2026 summary prospectus shows 1.21% / 1.15% with a cap through 31 Jul 2027. Web pages can lag; the dated prospectus is the controlling document **[PLAUSIBLE INTERPRETATION]**.

### 5.2 Principal risks that matter most for a trader

Headings quoted from the cited prospectuses **[VERIFIED FACT]**:

| Risk heading (fund) | What it means for you |
|---|---|
| Effects of Compounding and Market Volatility Risk (TSLS, NVD); Compounding Risk and Market Volatility Risk (TSLQ); Holding Period Risk (SQQQ) | §3: multi-day result ≠ L × period return |
| Intra-Day Investment Risk (TSLS); Intraday Price Performance Risk (TSLQ, SQQQ) | §2.3: buying mid-day changes effective leverage |
| Counterparty Risk (all read) | §6: swap bank may fail to pay or terminate |
| Rebalancing Risk (TSLS, TSLQ, NVD) | fund may not be able to rebalance fully at the close |
| Early Close/Trading Halt Risk (TSLS); Early Close/Late Close/Trading Halt Risk (SQQQ); Trading Halt Risk (TSLQ, NVD) | §8: a halted underlying breaks the hedge and the price signal |
| Market Price Variance Risk (SQQQ); ETF Structure Risks incl. Authorized Participant Concentration, Market Maker, Cash Transaction (TSLQ) | §7: ETF price can diverge from NAV |
| Non-Diversification Risk (TSLS, TSLQ, NVD) | single issuer drives the whole fund |
| Collateral Investments Risk (TSLQ); US Treasury Risk, Box Spread ETF Risk, Reverse Repurchase Agreement Risk, Affiliated ETFs Risk (NVD) | collateral isn't only plain T-bills in every fund |
| Tax Risk (TSLQ, NVD) | §12 |

- TSLQ also states over periods longer than one day "the Fund will lose money if TSLA's performance is flat" ([TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]**. TSLS says it can lose money even if TSLA falls ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.
- TSLZ's issuer page says the fund is designed for short-term trading and is not suitable for investors who won't actively monitor their positions ([TSLZ page](https://rexshares.com/tslz/)) **[VERIFIED FACT]**.

### 5.3 Holdings: what's actually inside (dated snapshots)

**SQQQ, holdings as of 27 Nov 2026** ([ProShares SQQQ page](https://www.proshares.com/our-etfs/leveraged-and-inverse/sqqq)) **[VERIFIED FACT]**
- Ten Nasdaq-100 total return swaps; exposure weights: Societe Generale -39.31%, Nomura Capital -37.60%, Goldman Sachs International -31.07%, Bank of America NA -29.57%, UBS AG -28.25%, Morgan Stanley & Co. International -27.40%, BNP Paribas -25.73%, Barclays Capital -25.16%, JPMorgan Chase Bank NA -22.80%, Citibank NA -21.21%.
- Futures: Nasdaq-100 E-mini Dec 2026 (NQZ6), -306 contracts, -11.96%.
- Cash side: ProShares money market ETF (IQMM) about $680.6m; nine Treasury bills about $1.17bn combined; net assets about $1.505bn (page gives no as-of date for this figure).
- Arithmetic check (mine): swap weights sum to about -288.1%, plus futures -11.96% ≈ -300%, matching the -3x target **[ESTABLISHED THEORY]** (simple sum).
- Reading: about 96% of the exposure was OTC swaps, with the largest single counterparty ≈ 39% of net assets **[VERIFIED FACT]** (weights) / **[PLAUSIBLE INTERPRETATION]** (that concentration is meaningful for stress scenarios).

**SH, holdings as of 27 Nov 2026** ([ProShares SH page](https://www.proshares.com/our-etfs/leveraged-and-inverse/sh)) **[VERIFIED FACT]**
- S&P 500 E-mini Dec 2026 (ESZ6) -367 contracts, -14.41%; ten swaps totalling about -85.59% (Bank of America, Citibank, JPMorgan, UBS, Wells Fargo, Barclays, Societe Generale, Goldman Sachs International, BNP Paribas, Morgan Stanley & Co. International); T-bills and IQMM on the cash side.

**TSLZ, as of 25 Nov 2026** ([REX TSLZ page](https://rexshares.com/tslz/)) **[VERIFIED FACT]**
- About $20.21m assets; cash and equivalents 107.28% of net assets; six TSLA total return swap lines shown as receivable/payable values; **counterparties not named on the page**. The page's receivable/payable presentation does not directly show notional exposure, so I do not derive leverage from it **[UNVERIFIED]** (exposure from this page).

**TSLQ / NVD / TSLS / SOXS**
- TSLQ: swaps with "major global financial institutions", terms "from one day to more than one year"; uncleared OTC swaps typically face a single bank; **40% to 80%** of the portfolio may be in Treasuries, money market funds, short-term bond ETFs and investment-grade corporate debt depending on counterparty collateral requirements ([TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]**. The fund page links to schedules of investments dated 31 Dec 2025 and 30 Jun 2026; I did not read them, so TSLQ's named counterparties are **[UNVERIFIED]**.
- NVD: swaps (primary) and options on NVDA; expected to post **between 25% and 50%** of assets as collateral; counterparties described only as "major financial institutions" ([NVD SP](https://www.sec.gov/Archives/edgar/data/0001689873/000149315226049088/form497k.htm)) **[VERIFIED FACT]**.
- TSLS: "one or more swap agreements with major global financial institutions"; may be required to post collateral ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.
- SOXS: fact sheet and product page do not name counterparties ([fact sheet](https://www.direxion.com/uploads/SOXL-SOXS-Fact-Sheet.pdf); [product page](https://www.direxion.com/product/daily-semiconductor-bear-3x-etf)) **[VERIFIED FACT]** (absence on those pages).

**Pattern** **[PLAUSIBLE INTERPRETATION]**: ProShares index funds publish named counterparties daily; single-stock fund pages read here mostly do not, so you need the periodic schedule of investments (N-CSR / semi-annual) to see them.

---

## 6. Derivative exposure: swaps, futures, collateral, counterparties, financing

### 6.1 How a total return swap delivers -2x

**[ESTABLISHED THEORY]** (generic structure; fund documents confirm swaps are used, not exact terms):
1. Fund receives investor cash -> holds it as collateral/cash (T-bills, money market).
2. Fund enters a swap with a bank: on notional N = 2 × NAV, the fund **pays** the stock's total return and **receives** a floating rate minus a spread (the economic equivalent of being short the stock).
3. Bank hedges itself, typically by shorting/borrowing the stock or via other positions **[MODEL ASSUMPTION]** (banks' actual hedges are not disclosed).
4. Every day the swap is marked to market; collateral moves between fund and bank.
5. At the close the fund resizes N to L × new NAV.

### 6.2 What it costs you beyond the expense ratio

- **Financing term**: Avellaneda & Zhang's formula includes ((1 − β)r − f)·t and β∫λ ds. For β = -2: (1 − (−2)) = 3 -> in the model the fund earns about 3 × the reference rate on cash-plus-short-proceeds, while β·λ (negative × positive borrow cost) **subtracts** borrowing cost ([NYU PDF](https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf)) **[MODEL ASSUMPTION]**. In real swaps, the bank sets the spread; hard-to-borrow stocks plausibly carry wider spreads **[PLAUSIBLE INTERPRETATION]**.
- TSLQ's expense cap excludes items such as **swap fees and leverage interest** ([TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]** -> the headline net expense ratio is not the full cost of carry **[PLAUSIBLE INTERPRETATION]**.
- SQQQ's hypothetical table explicitly assumes "zero borrowing or lending rates" and states that including them would change results ([SQQQ SP](https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm)) **[VERIFIED FACT]**.
- Daily cost in a trade: expense ratio is charged daily (ER/≈252 per trading day). For a 1.15% ER that is ≈0.0046% per day — negligible intraday, material over months **[ESTABLISHED THEORY]** (arithmetic).

### 6.3 Counterparty risk and termination

- TSLQ: counterparty "may be unable or unwilling to make timely principal, interest or settlement payments, or otherwise honor its obligations" ([TSLQ SP](https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm)) **[VERIFIED FACT]**.
- SQQQ: swap terms may let a counterparty **close out a transaction, including intraday** ([SQQQ SP](https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm)) **[VERIFIED FACT]**.
- Causal chain **[PLAUSIBLE INTERPRETATION]**: extreme move or stress at a bank -> counterparty reduces capacity or terminates -> fund cannot hold target exposure -> tracking breaks, creations may be limited, fund may change objective or close. §10 shows documented cases of products changing or terminating after extreme moves.
- Mitigants visible in documents: multiple counterparties (SQQQ, SH: ten each), daily collateral, Treasury/money-market collateral **[VERIFIED FACT]**. Residual: OTC swaps are uncleared bilateral contracts (TSLQ wording) **[VERIFIED FACT]**.

### 6.4 ETF vs ETN (credit structure)

- FINRA: geared ETNs "do not hold any underlying portfolio of assets but instead are debt issued by a financial institution" ([FINRA Lowdown, 28 Jul 2022](https://www.finra.org/investors/lowdown-leveraged-and-inverse-exchange-traded-products)) **[VERIFIED FACT]**. The funds in this file are ETFs (portfolios with collateral and swaps), not ETNs **[VERIFIED FACT]** (each is described as an ETF in its prospectus). XIV (§10.1) was an ETN.

---

## 7. Liquidity, spreads, creation/redemption, premiums/discounts

### 7.1 Two layers of liquidity

**[ESTABLISHED THEORY]**:
1. **Secondary market** (what you trade): bids/offers from market makers on the exchange. Visible as quoted spread and depth.
2. **Primary market** (creation/redemption): Authorized Participants (APs) create or redeem shares with the fund at NAV. Single-stock inverse funds typically create/redeem for **cash**, because the fund holds swaps, not the shares **[PLAUSIBLE INTERPRETATION]**, consistent with TSLQ's "Cash Transaction Risk" heading **[VERIFIED FACT]**.
- Causal chain: AP/market maker can hedge the ETF exposure cheaply (short the stock, or swap capacity) -> tight spread and price near NAV. If hedging becomes hard (borrow scarce, halt, extreme volatility, swap capacity limits) -> wider spreads and larger premiums/discounts **[PLAUSIBLE INTERPRETATION]**.
- **A small fund is not automatically illiquid**: the hedge-ability of the underlying matters more than the ETF's own volume **[PLAUSIBLE INTERPRETATION]** (common industry argument; not tested here). Counterpoint: TSLQ lists "Authorized Participant Concentration" risk — few APs means creations can stall **[VERIFIED FACT]** (risk heading).

### 7.2 Disclosure you can check

- SEC Rule 6c-11 (adopted Sept 2019) requires ETFs relying on it to post daily holdings, historical premium/discount data and bid-ask spread information; leveraged/inverse ETFs initially "will not be able to rely on the rule" ([SEC press release 2019-190](https://www.sec.gov/news/press-release/2019-190)) **[VERIFIED FACT]**.
- The 2020 derivatives rule amended 6c-11 so leveraged/inverse ETFs can operate under it if they comply with Rule 18f-4 ([SEC press release 2020-269](https://www.sec.gov/news/press-release/2020-269)) **[VERIFIED FACT]**. Whether each specific fund in §5 now posts median spread/premium data on its website was not checked fund-by-fund **[UNVERIFIED]**.
- Direxion fact sheet for SOXS (as of 30 Sep 2026) lists intraday indicative value tickers (SOXS.IV) but no spread/premium data ([fact sheet](https://www.direxion.com/uploads/SOXL-SOXS-Fact-Sheet.pdf)) **[VERIFIED FACT]**.
- I did not obtain spread or premium/discount figures for any fund in this session -> no numbers given **[UNVERIFIED]**.

### 7.3 Pre-market / after-hours

- Fund NAV is struck at the close; outside regular hours the ETF trades on market-maker quotes hedged against a thin underlying -> spreads typically wider **[PLAUSIBLE INTERPRETATION]** (not verified with data here; see D-003-06-intraday-market-behavior.md for session liquidity).
- **[RESEARCH HYPOTHESIS]**: For TSLQ/TSLS, the quoted spread as % of price in the first 5 minutes after 8:30 a.m. CT (9:30 a.m. ET) and in pre-market is several times the midday median. Test with thinkorswim/TradingView tick or 1-minute data; compare the same metric in TSLA.

### 7.4 Documented capacity shock: USO, April 2020 (commodity ETP, not an inverse fund)

- On 20 Apr 2020 the May WTI contract settled at -$37.63; USO saw record inflows and suspended new creations on 21 Apr; on 22 Apr its sole futures commission merchant imposed a "New Creations Limit"; the SEC later found USO's filings from 24 Apr to 21 May 2020 "failed to fully disclose material information regarding the New Creations Limit" and imposed a $2.5m penalty ([SEC order, 8 Nov 2021](https://www.sec.gov/litigation/admin/2021/33-11006.pdf)) **[VERIFIED FACT]**.
- USO also shifted its futures allocation on 21 Apr 2020 (to about 40% June, 55% July, 5% August), citing "super contango" ([USO 8-K, 21 Apr 2020](https://www.sec.gov/Archives/edgar/data/1327068/000117120020000259/i20262_uso-8k.htm)) **[VERIFIED FACT]**.
- Lesson **[PLAUSIBLE INTERPRETATION]**: an exchange-traded product's structure (creations, exposure, even the contracts held) depends on third parties (FCMs, swap banks). In stress, those parties can limit capacity, and the product can change mid-trade. The same dependency exists for swap-based single-stock inverse funds.

---

## 8. Overnight and gap risk

### 8.1 Mechanics

- The fund's exposure set at today's close carries through the overnight gap into tomorrow's open. Nothing rebalances overnight **[ESTABLISHED THEORY]**.
- A gap in the underlying of +G% at the open -> -2x fund opens around -2G% (before spread effects) **[ESTABLISHED THEORY]**.
- **Hypothetical**: stock gaps +25% on earnings -> -2x fund ≈ -50% at the open; if the stock then runs to +50% from the prior close during the day -> fund ≈ -100% (prospectus "total loss" language, §5.1). A -1x fund in the same path ≈ -50% **[ESTABLISHED THEORY]** (illustrative).
- You cannot stop out inside a gap: a stop order becomes a market order at the first print, which may be far through the stop **[ESTABLISHED THEORY]** (order mechanics).

### 8.2 Prospectus language on total loss and halts

- "An investor could lose the full principal value of his/her investment within a single day" (TSLS, NVD) **[VERIFIED FACT]** ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm); [NVD SP](https://www.sec.gov/Archives/edgar/data/0001689873/000149315226049088/form497k.htm)).
- Early close / trading halt: "An exchange or market may close early and unexpectedly or issue trading halts" (TSLS) **[VERIFIED FACT]**. If TSLA is halted (e.g. news pending), the ETF may still trade on wider spreads with no live hedge reference, or be halted too **[PLAUSIBLE INTERPRETATION]**.

### 8.3 Overnight catalysts specific to single stocks

- Earnings (after close / before open), guidance, analyst actions, FDA/regulatory news, M&A, CEO comments, index inclusion. See D-003-02-stock-catalysts.md for each catalyst type. Index funds face macro releases at 7:30 a.m. CT and overnight futures moves; see D-003-01-macroeconomic-catalysts.md and D-003-06-intraday-market-behavior.md.
- Causal chain **[PLAUSIBLE INTERPRETATION]**: holding a -2x single-stock fund over earnings = taking twice the stock's earnings-gap risk, without the option to exit at a price inside the gap, with an expense of daily drag on top.

### 8.4 Fund-level events that can hit you while holding

- **Objective change** (e.g. leverage reduced), **closure/liquidation**, **reverse split**, **counterparty termination**: all documented in §10–§11 **[VERIFIED FACT]** for the cited cases.

---

## 9. Do LETF rebalancing flows move the close? (empirical)

This matters because your inverse ETF's rebalancing trades happen near the closing auction (see D-003-06-intraday-market-behavior.md for closing-auction mechanics).

| Study | Finding (as read) | Label |
|---|---|---|
| Cheng & Madhavan, J. of Investment Management 7(4), 2009 ([JOIM page](https://www.joim.com/the-dynamics-of-leveraged-and-inverse-exchange-traded-funds/); [PDF](https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf)) | Daily re-leveraging "can exacerbate volatility towards the close"; regression: "$1 billion of re-balancing flow adds 0.54% to the closing period's return"; simulations: a 1% index move implies roughly 17% of median market-on-close volume, a 5% move roughly 50% | **[EMPIRICAL FINDING]** (2009 sample/simulations) |
| Tuzun, Fed FEDS 2013-48 ([Fed page](https://www.federalreserve.gov/pubs/feds/2013/201348/)) | Estimates a 1% index move induces about $1.04bn of rebalancing flow; finds flows contributed to stock volatility in 2008–09 and 2H 2011; LETFs smaller than 1980s portfolio insurers, not shown to disrupt markets, but concentrated trading could be destabilising in volatile periods (paraphrase of abstract) | **[EMPIRICAL FINDING]** |
| Shum, Hejazi, Haryanto & Rodier, Review of Finance 20(6), 2016, pp. 2379–2409 ([RePEc](https://ideas.repec.org/a/oup/revfin/v20y2016i6p2379-2409..html)) | End-of-day volatility "positively and statistically significantly correlated with the ratio of potential rebalancing trades to total trading volume"; impacts "not all economically significant, but largest during the most volatile days"; explores predatory trading implications | **[EMPIRICAL FINDING]** (correlation, not proven causation) |
| Ivanov & Lenkey, Fed FEDS 2014-106 ([Fed page](https://www.federalreserve.gov/econres/feds/are-concerns-about-leveraged-etfs-overblown.htm)); Journal of Financial Markets 41, 2018, pp. 36–56 ([RePEc](https://ideas.repec.org/a/eee/finmar/v41y2018icp36-56.html)) | Capital flows "substantially reduce ETF rebalancing demand, even during periods of severe market stress"; after accounting for flows and risk factors, impact on late-day returns and volatility "is economically insignificant" (US equity ETFs 2006–2014) | **[EMPIRICAL FINDING]** |
| Zhao, "Preying on Leveraged ETFs", arXiv working paper, Aug 2026 ([arXiv](https://arxiv.org/pdf/2608.03703)) | Argues speculators trading ahead of predictable LETF closing rebalances contributed to Korean market volatility in 2026 (e.g. SK Hynix); preliminary, not peer-reviewed | **[RESEARCH HYPOTHESIS]** (unreviewed) |

**How to read the conflict** **[PLAUSIBLE INTERPRETATION]**:
- Mechanical rebalance demand is real arithmetic (§2.2). Whether it *moves prices* depends on net flows (investors buying the inverse fund after a drop offset the fund's need to add short exposure), on fund size relative to closing volume, and on the day's volatility.
- Older index-level studies (index LETFs) do not settle the question for **single-stock** funds, where fund size relative to the stock's closing volume can differ greatly by name.
- Correlation ≠ causation: high end-of-day volatility and large rebalancing ratios both occur on big-move days.

**[RESEARCH HYPOTHESIS]** for you: "On days when TSLA's return from prior close to 2:45 p.m. CT exceeds ±5%, the last-15-minute TSLA return has the same sign more often than on ±1–2% days." Data: TSLA 1-minute bars; control for market (QQQ) move. Note: aggregate single-stock LETF assets on TSLA would be needed to test the rebalancing channel properly — not gathered here **[UNVERIFIED]**.

---

## 10. Historical cases: when the product, not the thesis, decided the outcome

### 10.1 XIV (inverse VIX ETN), February 2018

- Credit Suisse announced (6 Feb 2018) that an **acceleration event** had occurred because "the intraday indicative value of XIV on February 5, 2018 was equal to or less than 20% of the prior day's closing" indicative value; the 2 Feb 2018 closing indicative value was USD 108.3681; accelerated valuation date expected 15 Feb 2018 and acceleration date 21 Feb 2018 ([Credit Suisse release, reproduced by Mondo Visione](https://mondovisione.com/news/credit-suisse-ag-announces-event-acceleration-of-its-daily-inverse-vix-short-ter-201826)) **[VERIFIED FACT]** (secondary reproduction of the issuer release; the original Credit Suisse URL now redirects to UBS's media index and could not be read).
- Nasdaq: trading in XIV to be halted after market close on Thursday 15 Feb 2018; investors to receive a cash payment per ETN on 21 Feb 2018 equal to the closing indicative value on 15 Feb ([Nasdaq Trader alert ETA2018-13, 14 Feb 2018](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13)) **[VERIFIED FACT]**.
- Exact XIV intraday price path on 5 Feb 2018: not verified here **[UNVERIFIED]**.
- Lesson: an inverse-volatility product can hit a **contractual termination trigger** in one session; holders get the terminal value, not a chance to "wait for the thesis to work" **[PLAUSIBLE INTERPRETATION]**.

### 10.2 SVXY / UVXY leverage cut, February 2018

- ProShares Trust II 8-K dated 26 Feb 2018: effective close of business 27 Feb 2018, UVXY changed from 2x to 1.5x and SVXY from "the inverse (-1x)" to "one-half the inverse (-0.5x)" of the S&P 500 VIX Short-Term Futures Index's daily performance; no reason stated ([ProShares 8-K](https://sec.gov/Archives/edgar/data/1415311/000119312518059052/d503117d8k.htm)) **[VERIFIED FACT]**.
- Lesson: **a fund's leverage objective can change with about one day's notice** after an extreme event **[VERIFIED FACT]** (dates) / **[PLAUSIBLE INTERPRETATION]** (generalisation).

### 10.3 Oil ETPs, 2020

- USO: creations limit, allocation shift, SEC disclosure order (§7.4) **[VERIFIED FACT]**.
- ProShares: reverse splits of UCO (1:25), BOIL (1:10), DIG (1:10), OILK (1:5), TTT (1:4), SMDD (1:4), effective before market open 21 Apr 2020 ([ProShares Trust II 8-K exhibit, 3 Apr 2020](https://www.sec.gov/Archives/edgar/data/1415311/000119312520098168/d912076dex991.htm)) **[VERIFIED FACT]**.
- ProShares UCO and SCO changed benchmark to the Bloomberg Commodity Balanced WTI Crude Oil Index (one-third monthly roll, one-third June annual, one-third December annual) after the close on 16 Sep 2020 ([ProShares release](https://www.proshares.com/press-releases/proshares-announces-benchmark-change-for-its-oil-etfs)) **[VERIFIED FACT]**.
- Lesson: in an extreme regime, issuers change **what the fund holds** — your instrument after the change is not the one you analysed **[PLAUSIBLE INTERPRETATION]**.

### 10.4 Single-stock inverse fund closures, 2025–2026

- Direxion supplement dated 13 Mar 2026: closing and liquidating Direxion Daily SHOP Bear 1X (SHPD), LMT Bear 1X (LMTS), F Bear 1X (FRDD), F Bull 2X (FRDU), BA Bear 1X (BOED), XOM Bear 1X (XOMZ), LLY Bear 1X (ELIS), BRKB Bear 1X (BRKD); closing date 10 Apr 2026, liquidation date 17 Apr 2026; reason: funds "could not conduct its business and operations in an economically efficient manner over the long term" / inability to attract assets ([Direxion 497 supplement](https://www.sec.gov/Archives/edgar/data/1424958/000119312526106262/d111775d497.htm)) **[VERIFIED FACT]**. The same-day press release headline says "Ten ETFs"; the supplement read lists eight, so the other two may be in a different filing **[UNVERIFIED]** ([GlobeNewswire release, 13 Mar 2026](https://www.globenewswire.com/news-release/2026/03/13/3255820/0/en/Direxion-Closing-Ten-ETFs.html)).
- Between closing and liquidation, shares "may only be able to sell their shares to certain broker-dealers"; from the closing date the funds build cash and "will likely depart from their investment objectives"; remaining holders get a pro-rata cash distribution, and "These distributions are taxable events" **[VERIFIED FACT]** (same sources).
- Direxion also announced closure of two ETFs on 27 Jun 2025 (last trading 24 Jul 2025, liquidation 30 Jul 2025); the fund names were in a table not captured **[UNVERIFIED]** (names) ([Direxion release](https://www.direxion.com/press-release/direxion-closing-two-etfs)).
- Lesson **[PLAUSIBLE INTERPRETATION]**: single-stock inverse funds on less-traded names are commercially fragile. Before a multi-day hold, check AUM trend and any pending supplement on EDGAR.

---

## 11. Reverse splits (why inverse ETFs keep shrinking in price)

- Direxion, announced 4 Feb 2026, effective after the close 4 Mar 2026: JDST 1-for-20, **SOXS 1-for-20**, DUST 1-for-10, HIBS 1-for-10, MUD 1-for-10, **TSLS 1-for-10** ([Direxion release PDF](https://www.direxion.com/uploads/6-ETFs-Reverse-Split-Press-Release-02.04.26_.pdf)) **[VERIFIED FACT]**. On 26 Feb 2026 Direxion moved the MUD and TSLS effective date to after the close on 9 Mar 2026 (split-adjusted trading from 10 Mar 2026) ([Direxion date-change release](https://www.direxion.com/press-release/direxion-announces-date-change-for-reverse-split-of-mud-tsls)) **[VERIFIED FACT]**.
- Direxion, announced 10 Jun 2026, effective after the close 14 Jul 2026: 1-for-10 reverse splits of **TZA**, TECS, **SOXS** (again), DRIP, AIBD, GGLS (GOOGL Bear 1X), AMDD (AMD Bear 1X); forward 20-for-1 splits of KORU and MUU ([Direxion release](https://www.direxion.com/press-release/direxion-to-split-nine-etfs)) **[VERIFIED FACT]**.
- Direxion, announced 29 Aug 2025, effective after the close 26 Sep 2025: 1-for-10 reverse splits of Direxion Daily NVDA Bear 1X (NVDD), MSCI Emerging Markets Bear 3X, Financial Bear 3X, S&P Biotech Bear 3X, **S&P 500 Bear 3X (SPXS)** ([Direxion release](https://www.direxion.com/press-release/direxion-announces-reverse-split-nvdd-edz-faz-labd-spxs)) **[VERIFIED FACT]**.
- Fractional shares from reverse splits are redeemed for cash at split-adjusted NAV; no transaction fee; may have tax consequences; split itself otherwise not a taxable event (Aug 2025 and Jun 2026 releases) **[VERIFIED FACT]**.

**Why it keeps happening** **[ESTABLISHED THEORY]** + **[PLAUSIBLE INTERPRETATION]**: long-run equity drift upward + variance drag (§3) -> inverse fund NAV trends toward zero over long horizons -> share price gets small -> issuer reverse-splits to keep the price tradable. SOXS needing two reverse splits within about five months of 2026 is an example of the cumulative effect, though the split ratios alone don't tell you the fund's return (they change share count, not value) **[VERIFIED FACT]** (dates/ratios).

**Practical implications** **[PLAUSIBLE INTERPRETATION]**:
- Chart levels before the split date are adjusted in most platforms; old alerts and drawn levels may be wrong after a split — re-check after the effective date.
- New CUSIP (Jun 2026 release) can disrupt some broker/automation workflows briefly **[VERIFIED FACT]** (new CUSIP) / **[PLAUSIBLE INTERPRETATION]** (disruption).

---

## 12. Distributions and tax (high-level only — not tax advice)

**Label for this whole section: high-level, general; verify with a tax professional.**

- Inverse funds can pay distributions even though they are "short": income comes from interest on T-bill/money-market collateral and realised gains. SOXS paid income dividends of $0.43641 (ex 22 Sep 2026), $0.03750 (23 Jun 2026), $0.28685 (24 Mar 2026), $0.04087 (23 Dec 2025) per Direxion's product page ([Direxion SOXS page](https://www.direxion.com/product/daily-semiconductor-bear-3x-etf)) **[VERIFIED FACT]** (amounts are per share at the time, pre/post split basis not stated **[UNVERIFIED]**).
- TSLZ distributions: Dec 2025 $0.0813 (short-term capital gains), Dec 2024 $0.0500 (page footnote shows a conflicting $0.0518 income figure), Dec 2023 $2.76 ($2.13 income + $0.63 STCG per footnote) ([REX TSLZ page](https://rexshares.com/tslz/)) **[VERIFIED FACT]** (as displayed, including the inconsistency).
- TSLS prospectus: distributions "may be taxed as ordinary income or long-term capital gains"; "Distributions by the Fund may be significantly higher than those of most other ETFs"; "the Fund is not expected to be tax efficient"; daily rebalancing "typically results in high portfolio turnover" ([TSLS SP](https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm)) **[VERIFIED FACT]**.
- FINRA: daily resets "can cause the ETP to realize significant short-term capital gains that may not be offset by a loss"; geared ETPs "may be less tax-efficient than traditional ETFs" ([FINRA Lowdown](https://www.finra.org/investors/lowdown-leveraged-and-inverse-exchange-traded-products)) **[VERIFIED FACT]**.
- For a day trader: holding through an ex-date matters (price drops by the distribution) **[ESTABLISHED THEORY]**; whether switching between two inverse funds on the same stock (e.g. TSLQ ↔ TSLZ) raises wash-sale "substantially identical" questions was not researched **[UNVERIFIED]**.
- Liquidation payouts and fractional-share cash-outs are taxable events per issuer releases (§10.4, §11) **[VERIFIED FACT]**.

---

## 13. Regulation that shapes the products

### 13.1 SEC Rule 18f-4 (derivatives rule, adopted Oct 2020)

- Relative VaR limit: "The fund's VaR must not exceed 200% of the VaR of the fund's designated reference portfolio"; absolute VaR limit 20% of net assets; compliance date 19 Aug 2022 ([SEC small-entity compliance guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/use-derivatives-registered-investment-companies-business-development-companies-small-entity)) **[VERIFIED FACT]**.
- SEC press release: this "will effectively limit leveraged or inverse funds' targeted daily return to 200% of the return" of the underlying; exception for leveraged/inverse funds "currently in operation" seeking more than 200%, subject to conditions ([SEC press release 2020-269](https://www.sec.gov/news/press-release/2020-269)) **[VERIFIED FACT]**.
- Compliance guide: the exception covers "leveraged or inverse funds in operation as of October 28, 2020 that seek an investment return above 200%" **[VERIFIED FACT]**. The adopting release (Federal Register) says the conditions "prohibit them from changing their index or increasing the amount of their leveraged or inverse market exposure" ([Federal Register, 21 Dec 2020](https://www.federalregister.gov/documents/2020/12/21/2020-24781/use-of-derivatives-by-registered-investment-companies-and-business-development-companies)) **[VERIFIED FACT]**. The full verbatim text of the conditions was beyond the portion read **[UNVERIFIED]** (exact wording).
- The SEC also "determined not to adopt" the proposed sales-practice rules at that time and directed staff to review whether existing rules protect investors in leveraged/inverse and other complex products, "particularly those with self-directed accounts" (same Federal Register document) **[VERIFIED FACT]**.
- Consequence for your instrument set **[PLAUSIBLE INTERPRETATION]**: -3x index/sector funds such as SQQQ (inception 9 Feb 2010) and SOXS (inception 11 Mar 2010) predate 2020 and fit the grandfathered category; inception dates **[VERIFIED FACT]** from ProShares and Direxion pages; that these specific funds rely on the exception is my inference **[PLAUSIBLE INTERPRETATION]**. Single-stock inverse funds cluster at -1x to -2x, consistent with the 200% cap.
- December 2025: ETF.com reported that SEC staff sent "nearly identical comment letters to nine issuers" proposing products above 2x (up to 5x), stating the rule "does not permit funds to offer leverage above 200% once the correct 'designated reference portfolio' is applied", and asking issuers to revise or withdraw ([ETF.com, 3 Dec 2025](https://www.etf.com/sections/features/sec-says-no-5x-etfs)) — **secondary source; the SEC letters themselves were not read** **[UNVERIFIED]** (primary).

### 13.2 FINRA

- RN 09-31 (11 Jun 2009): inverse and leveraged ETFs that reset daily "typically are unsuitable for retail investors who plan to hold them for longer than one trading session," particularly in volatile markets; firms must have supervisory systems ([FINRA RN 09-31](https://www.finra.org/rules-guidance/notices/09-31)) **[VERIFIED FACT]**.
- RN 09-53 (31 Aug 2009, effective 1 Dec 2009): in strategy-based margin accounts, maintenance margin for leveraged ETFs increases "by a percentage commensurate with the leverage of the ETF, not to exceed 100% of the value of the ETF" ([FINRA RN 09-53](https://finra.org/rules-guidance/notices/09-53)) **[VERIFIED FACT]**. Your broker's house requirements may be stricter **[PLAUSIBLE INTERPRETATION]**.
- FINRA FAQ: not all leveraged/inverse ETFs are unsuitable for all retail customers; they "typically are inappropriate as an intermediate or long-term investment" but may fit a "closely monitored trading or hedging strategy" ([FINRA non-traditional ETF FAQ](https://www.finra.org/rules-guidance/key-topics/etf/non-traditional-etf-faq)) **[VERIFIED FACT]**.

### 13.3 SEC investor materials

- SEC/FINRA investor alert (Aug 2009; updated bulletin 29 Aug 2023) with the investor questions: "What happens if I hold longer than one trading day?", "Is there a risk that an ETF will not meet its stated daily objective?", "What are the costs?", "What are the tax consequences?" ([SEC bulletin](https://www.investor.gov/news-alerts/investor-alerts/sec-finra-investor-alert-leveraged-inverse-etfs); [FINRA alert page](https://www.finra.org/investors/alerts/leveraged-and-inverse-etfs-specialized-products-extra-risks-buy-and-hold-investors)) **[VERIFIED FACT]**.
- SEC single-stock statements, July 2022 (§1.2) **[VERIFIED FACT]**. No newer SEC statement specific to single-stock leveraged ETFs (2024–2025) was located in this session other than the Dec 2025 staff letters reported secondarily **[UNVERIFIED]** (absence not proven).

---

## 14. Thesis vs instrument (the critical section)

**Core idea**: two independent questions must both pass.
- **Q1 — Thesis**: Is there evidence the underlying (TSLA, NVDA, NQ...) will fall, over what horizon, by roughly how much, and what invalidates it?
- **Q2 — Instrument**: Given that horizon and expected path, does *this* inverse ETF deliver the exposure I want, at acceptable gap, liquidity, product and cost risk, at a size I can survive?
- A right thesis in the wrong instrument can lose money (§3.6 A). A wrong thesis in the right instrument still loses. Evaluate them separately, then combine **[PLAUSIBLE INTERPRETATION]**.

### 14.1 Step-by-step method

**Step 1 — Write the thesis on the underlying, not the ETF.**
- "TSLA fails at level X after catalyst Y; target Z; invalid above W; expected time T." Use D-003-02 (stock catalysts) and D-003-09 (frameworks) templates.
- Chart and levels on the **underlying** (TSLA, NVDA, NQ). The ETF chart is a distorted mirror (daily reset, reverse splits) **[ESTABLISHED THEORY]**.

**Step 2 — Classify the expected path.**
- Trend (clean breakdown) vs chop (range with high volatility) vs event gap (earnings, macro).
- Path type decides whether compounding helps or hurts (§3.6) **[ESTABLISHED THEORY]**.

**Step 3 — Set the holding period honestly.**
- Intraday only / overnight / multi-day. If "maybe I'll hold if it works", plan for the multi-day case.

**Step 4 — Translate the thesis into fund terms.**
- Stop and target on the underlying -> approximate fund move = L × underlying move **for same-day moves measured from the prior close**, adjusted for your entry (effective leverage L·(1 + r)/(1 + L·r) under the fixed-unit model, §2.3) **[ESTABLISHED THEORY]**.
- For multi-day: estimate drag with exp(−((L² − L)/2)·σ²·T) using a realised or implied volatility you can cite (thinkorswim shows IV; you can compute realised volatility in TradingView) **[ESTABLISHED THEORY]** + **[MODEL ASSUMPTION]** (that future volatility ≈ the input).

**Step 5 — Check the instrument's documents (once per fund, refresh quarterly).**
- Objective & multiple; total-loss trigger (100/50/33%); expense ratio with date; waivers and what's excluded (swap fees, leverage interest); swap vs futures; counterparties (named?); collateral range; pending supplements (closure, objective change, split) on EDGAR.

**Step 6 — Check live tradability (each session).**
- Spread vs your planned stop distance; depth at your size; premium/discount vs indicative value (e.g. .IV ticker where available); underlying halt status; pre-market vs regular hours.

**Step 7 — Size for the gap, not the stop.**
- Overnight: worst plausible gap × L × position ≤ the loss you accept. Do not rely on the stop overnight (§8.1) **[ESTABLISHED THEORY]**.
- Note: you cannot lose more than the ETF position's value in a cash account, but a -2x fund can approach -100% on a +50% stock day (§5.1) **[VERIFIED FACT]** (prospectus language).

**Step 8 — Compare with alternatives (factual comparison only, §14.5).**

**Step 9 — Post-trade review: separate the two scores.**
- Thesis score: did the underlying do what you said, by when?
- Instrument score: fund return vs L × underlying return over your actual holding window; how much was drag, spread, entry-timing leverage drift? Log both. See D-003-09 end-of-session review template.

### 14.2 Pre-trade checklist

**Thesis (underlying)**
- [ ] Thesis written on the underlying with catalyst, level, target, invalidation, time.
- [ ] Market context checked (NQ/ES direction, sector — D-003-04).
- [ ] Known scheduled events before planned exit (earnings, CPI/FOMC, OpEx) listed.

**Instrument (fund)**
- [ ] Fund multiple (−1x / −1.5x / −2x / −3x) and its total-loss trigger known.
- [ ] Current summary prospectus date and net expense ratio noted; excluded costs noted.
- [ ] Swap-based or futures-based? Counterparty concentration visible?
- [ ] No pending closure/liquidation, objective change or reverse split (check issuer news + EDGAR supplements).
- [ ] Entry timing: how far has the underlying already moved since prior close? Effective leverage computed.

**Liquidity**
- [ ] Spread acceptable relative to stop distance; size small relative to displayed depth.
- [ ] Not trading the ETF while the underlying is halted.
- [ ] If pre/post-market: wider spreads accepted explicitly.

**Risk**
- [ ] Holding period decided: intraday / overnight / multi-day.
- [ ] If overnight: position sized to a gap scenario, not to the stop.
- [ ] If multi-day: volatility input chosen and drag estimated; trend-vs-chop expectation stated.
- [ ] Exit plan includes "thesis still right but instrument decaying" condition (e.g. time stop).

### 14.3 Decision table (no probabilities — qualitative only)

| Dimension | Intraday (flat by close) | Overnight (1 close) | Multi-day (2+ closes) |
|---|---|---|---|
| Compounding / drag | Not applicable within the day; effective leverage drifts with entry (§2.3) | One reset; drag small, gap risk dominates | Drag accumulates with σ² × T × (L² − L)/2; path decides |
| Main risk | Entry after a big move (leverage drift), spread, squeeze acceleration | Earnings/news/macro gap; no stop protection | Chop decay; fund events (split, closure, objective change); financing costs |
| -1x funds (TSLS, AAPD, SH) | Usable; behaves closest to short stock | Gap risk ≈ stock gap | Drag coefficient 1 — same as a +2x long fund |
| -2x single-stock (TSLQ, TSLZ, NVD) | Usable if sized to 2× stock volatility | Gap ×2; +50% day ≈ total loss | Drag coefficient 3; chop can erase a correct thesis |
| -3x index/sector (SQQQ, SOXS, SPXS, TZA) | Usable; index more diversified but ×3 | Overnight futures gaps ×3; +33% index day = total loss | Drag coefficient 6; prospectus table shows large losses in flat high-vol years |
| Instrument fit when thesis = clean trend | Good | Acceptable if gap-sized | Can outperform L × move (§3.6 B) |
| Instrument fit when thesis = "lower but choppy" | Acceptable | Questionable | Poor (§3.6 A) |
| What to monitor | Underlying levels, tape, spread | Calendar, after-hours news, futures | Realised vol, cumulative fund vs L × underlying, issuer notices |

Labels: drag and leverage rows **[ESTABLISHED THEORY]**; fit judgments **[PLAUSIBLE INTERPRETATION]**; trigger levels **[VERIFIED FACT]** from prospectuses.

### 14.4 Worked hypothetical: same thesis, two instruments (illustrative only)

- Thesis: stock falls from $100 to $90 over 3 days (−10%).
- Path 1 (trend): −3.5%, −3.5%, −3.4% (≈ −10%). -1x fund ≈ (1.035)(1.035)(1.034) − 1 ≈ +10.8%; -2x fund ≈ (1.07)(1.07)(1.068) − 1 ≈ +22.3% (> 2 × 10%).
- Path 2 (chop to same endpoint): +6%, −8%, −7.7% (≈ −10%). -1x fund: (0.94)(1.08)(1.077) − 1 ≈ +9.3%; -2x fund: (0.88)(1.16)(1.154) − 1 ≈ +17.8%.
- Path 3 (squeeze first): +20% then −25% (≈ −10%). -2x fund: (0.60)(1.50) − 1 = **−10%** even though the thesis endpoint was right; -1x fund: (0.80)(1.25) − 1 = 0%.
- Lesson: the thesis can be "right" at the endpoint while the instrument outcome ranges from strongly positive to negative, depending on path and multiple **[ESTABLISHED THEORY]** (arithmetic on invented paths).

### 14.5 Alternatives (comparison only, not recommendations)

| Feature | Inverse ETF (cash account) | Short the stock | Buy puts |
|---|---|---|---|
| Max loss | Position value (prospectus: can lose full principal in a day) **[VERIFIED FACT]** | Theoretically unlimited (stock can rise without bound) **[ESTABLISHED THEORY]** | Premium paid **[ESTABLISHED THEORY]** |
| Daily reset / drag | Yes (§3) | No; exposure in shares constant, dollar exposure changes with price **[ESTABLISHED THEORY]** | No reset; time decay (theta) and IV changes instead **[ESTABLISHED THEORY]** — see D-003-05-options-and-futures-mechanics.md |
| Borrow needed | No (fund/bank handles it) | Yes: broker must locate shares; hard-to-borrow fees and recalls possible **[UNVERIFIED]** (Reg SHO locate rule and fee mechanics not re-read this session) | No |
| Margin account | Not required (cash account works); leveraged ETF margin rules higher if margined (FINRA 09-53) **[VERIFIED FACT]** | Required **[ESTABLISHED THEORY]** | Options approval required (broker) **[PLAUSIBLE INTERPRETATION]** |
| Gap behaviour | Gap × L | Gap × 1 | Loss capped at premium; gains convex **[ESTABLISHED THEORY]** |
| Costs | Expense ratio + swap financing + spread | Borrow fee + margin interest + spread | Premium (incl. IV) + spread |
| Fund-event risk | Closure, split, objective change, counterparty | Corporate actions only | Contract adjustments on corporate actions |

### 14.6 Research hypotheses for you to test

- **[RESEARCH HYPOTHESIS] H1**: Over 5-trading-day windows, the gap between TSLQ's return and −2 × TSLA's return is explained mostly by TSLA's realised variance over that window (slope near −3 on Σr² in a regression of log(TSLQ gross) − (−2)·log(TSLA gross)). Data: daily closes; compute from your own data.
- **H2**: TSLQ and TSLZ (both −2x TSLA) have daily NAV-based tracking differences of similar size; any persistent difference relates to expense ratio and financing. Data: daily NAVs from issuer sites.
- **H3**: Intraday entries in −2x funds after the underlying is already up >5% on the day show larger subsequent % losses per 1% further rally than entries near the open (effective-leverage effect, §2.3). Data: your own trade log + 1-minute bars.
- **H4**: Bid-ask spreads in single-stock inverse ETFs widen around underlying halts and in the first and last minutes of the session relative to midday. Data: Level I history from thinkorswim.

---

## 15. Tracking error vs tracking difference

**[ESTABLISHED THEORY]** (standard definitions applied to daily funds):
- **Tracking difference** = fund return − target return over a period. For a daily-reset fund, the correct target is **L × the underlying's daily return each day**, compounded — not L × the period return.
- **Tracking error** = the standard deviation of the daily differences (fund daily NAV return − L × underlying daily return). Measures consistency, not average cost.
- Two price bases: NAV-based (what the fund delivered) vs market-price-based (what you got, including premium/discount and spread).
- Sources of daily differences: expenses, swap financing/spread, imperfect rebalancing at the close, futures basis (index funds), collateral returns, dividends on the underlying (short exposure pays them), halts **[PLAUSIBLE INTERPRETATION]** (list), with prospectus headings Correlation Risk (SQQQ, TSLQ), Tracking Error Risk (NVD), Rebalancing Risk (TSLS, TSLQ, NVD) **[VERIFIED FACT]**.
- Common error: calling compounding drag "tracking error". If a −2x fund is down while the stock is down over a month, that is usually **compounding**, which the fund discloses and is designed to produce — not tracking error **[ESTABLISHED THEORY]**.
- Empirically, Avellaneda & Zhang found short funds had larger tracking errors in July–November 2008 (short-sale restrictions) (§3.7) **[EMPIRICAL FINDING]**.

---

## 16. Volatility-related performance differences across your fund set

- Same underlying, different multiples: drag coefficients 1 (−1x), 3 (−2x) → a −2x fund's variance drag is about **3×** that of a −1x fund on the same stock, not 2× **[ESTABLISHED THEORY]**.
- Same multiple, different underlyings: drag scales with σ². A stock with twice the volatility has about 4× the drag per day **[ESTABLISHED THEORY]**. Single stocks generally have higher volatility than broad indices **[PLAUSIBLE INTERPRETATION]** (no specific volatility figures sourced here).
- Hypothetical table (one year, underlying flat, no costs; formula exp(−((L² − L)/2)σ²) − 1) **[ESTABLISHED THEORY]**:

| Annual volatility | −1x | −2x | −3x |
|---|---|---|---|
| 10% | −1.0% | −3.0% | −5.8% |
| 25% | −6.1% | −17.1% | −31.3% |
| 50% | −22.1% | −52.8% | −77.7% |
| 75% | −43.0% | −81.5% | −96.6% |
| 100% | −63.2% | −95.0% | −99.8% |

- The −3x column reproduces the SQQQ prospectus table; the −1x 25% cell is close to the TSLS/AAPD prospectus −6.04% (§3.5). The −2x column is computed, not taken from a prospectus **[ESTABLISHED THEORY]**.
- Per-day intuition **[ESTABLISHED THEORY]**: at 25% annual vol, daily σ ≈ 1.57%; for a −2x fund the expected daily log drag ≈ 3 × (0.0157)² ≈ 0.074% per day — invisible intraday, compounding to ≈17% over a flat year.

---

## 17. Fund-specific leverage objectives (don't assume −1/−2/−3)

- Non-integer multiples exist: SVXY moved to −0.5x in 2018 **[VERIFIED FACT]** (§10.2); NVDS's name indicates −1.5x NVDA (search-result only) **[UNVERIFIED]** (prospectus not read).
- The reset point is defined in the prospectus: Direxion rebalances "at the close"; Tradr defines the single-day objective from one NAV calculation to the next **[VERIFIED FACT]** (§2).
- Some issuers have offered funds with weekly or monthly reset periods **[UNVERIFIED]** — no such prospectus was read this session; if you use one, the drag maths in §3 applies with the reset period as the "period" (fewer resets -> different path dependence) **[ESTABLISHED THEORY]** (generalisation of the product formula).
- Objective can change (SVXY/UVXY 2018) or the fund can close (Direxion 2026) **[VERIFIED FACT]**.

---

## Key takeaways

- A daily-reset inverse ETF promises L × the underlying's return **for one day only**, from close to close; anything longer is a path-dependent product **[VERIFIED FACT]** (prospectuses) / **[ESTABLISHED THEORY]**.
- Volatility drag ≈ −((L² − L)/2)·σ² per unit time: coefficient 1 for −1x, 3 for −2x, 6 for −3x. A −2x fund decays like a +3x long fund. This formula reproduces the SQQQ prospectus table exactly **[ESTABLISHED THEORY]**.
- Trend in your direction helps; chop hurts — a correct endpoint thesis can still lose money in a −2x fund **[ESTABLISHED THEORY]**.
- Buying mid-day changes effective leverage to L·(1 + r)/(1 + L·r) under the fixed-unit model **[MODEL ASSUMPTION]**; when the stock squeezes against you, effective leverage rises (−2x fund, stock +20%: −4.0x) **[ESTABLISHED THEORY]**. This is a theoretical multiple; the fund's actual exposure can differ.
- Total-loss triggers are arithmetic: +100% (−1x), +50% (−2x), +33% (−3x) intraday from the prior close — all stated in prospectuses **[VERIFIED FACT]**.
- Single-stock funds are mostly OTC swaps with banks; counterparties may be unnamed on fund pages; collateral ranges 25–50% (NVD) to 40–80% (TSLQ) of assets; SQQQ's largest counterparty was ≈39% of net assets on 27 Nov 2026 **[VERIFIED FACT]**.
- Products change under stress: XIV terminated (2018), SVXY cut to −0.5x (2018), USO restructured (2020), Direxion closed several single-stock bear funds (2026) and reverse-split TSLS, SOXS (twice), TZA, SPXS **[VERIFIED FACT]**.
- Rule 18f-4 effectively caps new leveraged/inverse funds at 200% of the reference portfolio's VaR; pre-Oct-2020 −3x funds were allowed to continue under conditions **[VERIFIED FACT]**.
- Evidence on LETF rebalancing moving the close is mixed: correlation with end-of-day volatility found (Shum et al.), but flows largely offset it (Ivanov & Lenkey) **[EMPIRICAL FINDING]**.
- Always score thesis and instrument separately, before and after the trade (§14) **[PLAUSIBLE INTERPRETATION]**.

---

## Incomplete / research gaps

- Web-search budget for the session ran out before these could be fetched; no figures are given for them:
  - Prospectuses for NVDQ, NVDS, AMZD, MSFD, PSQ, SPXS, TZA (objectives for NVDS/SPXS/TZA/PSQ taken from fund names/split releases only).
  - Named swap counterparties for TSLQ, TSLS, NVD, TSLZ, SOXS (needs N-CSR / schedules of investments).
  - Median bid-ask spreads and premium/discount histories for any fund.
  - Original Credit Suisse XIV release (now redirects to UBS); used a reproduction (Mondo Visione) plus Nasdaq's notice.
  - Primary SEC staff comment letters of Dec 2025 (only ETF.com's report read).
  - Full verbatim 18f-4 grandfathering conditions (only summary wording read).
  - Reg SHO locate/borrow rules for the short-selling comparison.
  - The names of the two Direxion funds closed in July 2025, and the two extra funds implied by the "Ten ETFs" headline in March 2026.
  - Any weekly/monthly-reset inverse fund prospectus.
  - Any 2024–2025 SEC statement specific to single-stock leveraged ETFs (none found among pages read).

---

## Sources

All accessed 2026-11-29.

- https://www.sec.gov/Archives/edgar/data/1424958/000119312526078583/d98717d497k.htm — Direxion TSLS summary prospectus (27 Feb 2026): objective, fees, risks, 6.04% hypothetical, tax wording.
- https://www.sec.gov/Archives/edgar/data/1424958/000119312526078557/d70678d497k.htm — Direxion AAPD summary prospectus (27 Feb 2026): objective, fees, 100% trigger, 25% vol assumption.
- https://www.sec.gov/Archives/edgar/data/0001587982/000121390026085837/ea0297224-10_497k.htm — Tradr TSLQ summary prospectus (31 Jul 2026): objective, fees/waiver, collateral 40–80%, 50% trigger, intraday risk.
- https://www.tradretfs.com/tslq — Tradr TSLQ fund page: expense figures with stale cap date, inception.
- https://rexshares.com/tslz/ — REX T-Rex TSLZ fund page: expense ratio (25 Nov 2026), holdings, distributions, risks.
- https://www.sec.gov/Archives/edgar/data/0001689873/000149315226049088/form497k.htm — GraniteShares NVD summary prospectus (28 Oct 2026): objective, fees, collateral 25–50%, risks.
- https://www.sec.gov/Archives/edgar/data/0001174610/000117461026001036/f46039d1.htm — ProShares SQQQ summary prospectus (28 Sep 2026): objective, fees, 33% trigger, volatility table, counterparty close-out.
- https://www.proshares.com/our-etfs/leveraged-and-inverse/sqqq — SQQQ holdings 27 Nov 2026 with named counterparties, futures, T-bills.
- https://www.proshares.com/our-etfs/leveraged-and-inverse/sh — SH objective, expenses, holdings 27 Nov 2026.
- https://www.direxion.com/product/daily-semiconductor-bear-3x-etf — SOXS/SOXL page: objective, expenses (30 Sep 2026), distributions, split announcements.
- https://www.direxion.com/uploads/SOXL-SOXS-Fact-Sheet.pdf — SOXL/SOXS fact sheet (30 Sep 2026).
- https://www.investor.gov/news-alerts/investor-alerts/sec-finra-investor-alert-leveraged-inverse-etfs — SEC updated investor bulletin (29 Aug 2023).
- https://www.investor.gov/statement-single-stock — SEC OIEA statement on single-stock levered/inverse ETFs (8 Jul 2022).
- https://www.sec.gov/newsroom/speeches-statements/schock-statement-single-stock-levered-or-inverse-etfs-071122 — Lori Schock statement (11 Jul 2022).
- https://www.finra.org/rules-guidance/notices/09-31 — FINRA Regulatory Notice 09-31 (11 Jun 2009).
- https://finra.org/rules-guidance/notices/09-53 — FINRA Regulatory Notice 09-53, leveraged ETF margin (31 Aug 2009).
- https://www.finra.org/rules-guidance/key-topics/etf/non-traditional-etf-faq — FINRA non-traditional ETF FAQ.
- https://www.finra.org/investors/lowdown-leveraged-and-inverse-exchange-traded-products — FINRA "Lowdown" (28 Jul 2022): reset, ETNs, taxes.
- https://www.finra.org/investors/alerts/leveraged-and-inverse-etfs-specialized-products-extra-risks-buy-and-hold-investors — FINRA investor alert page (now redirects to Lowdown content).
- https://www.sec.gov/news/press-release/2020-269 — SEC adoption of Rule 18f-4: 200% VaR, exception for existing funds.
- https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/use-derivatives-registered-investment-companies-business-development-companies-small-entity — 18f-4 compliance guide: VaR limits, Oct 28 2020 exception, Aug 19 2022 compliance date.
- https://www.federalregister.gov/documents/2020/12/21/2020-24781/use-of-derivatives-by-registered-investment-companies-and-business-development-companies — 18f-4 adopting release (partially read): exception conditions summary, sales-practice rules not adopted.
- https://www.sec.gov/news/press-release/2019-190 — SEC Rule 6c-11 adoption; leveraged/inverse excluded at that time.
- https://www.etf.com/sections/features/sec-says-no-5x-etfs — ETF.com report on Dec 2025 SEC staff letters (secondary).
- https://www.joim.com/the-dynamics-of-leveraged-and-inverse-exchange-traded-funds/ — Cheng & Madhavan, JOIM 7(4) 2009, citation page.
- https://joim.com/wp-content/uploads/emember/downloads/p0283.pdf — Cheng & Madhavan paper PDF: rebalancing formula, closing-flow findings.
- https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf — Avellaneda & Zhang working paper (19 May 2009): exact formula, empirical test.
- https://epubs.siam.org/doi/10.1137/090760805 — SIAM journal page for Avellaneda & Zhang (search result only; fetch failed).
- https://ideas.repec.org/a/oup/revfin/v20y2016i6p2379-2409..html — Shum, Hejazi, Haryanto & Rodier, Review of Finance 2016 abstract.
- https://www.federalreserve.gov/econres/feds/are-concerns-about-leveraged-etfs-overblown.htm — Ivanov & Lenkey, FEDS 2014-106 abstract.
- https://ideas.repec.org/a/eee/finmar/v41y2018icp36-56.html — Ivanov & Lenkey, Journal of Financial Markets 2018 abstract.
- https://www.federalreserve.gov/pubs/feds/2013/201348/ — Tuzun, FEDS 2013-48 abstract.
- https://arxiv.org/pdf/2608.03703 — Zhao, "Preying on Leveraged ETFs" (arXiv, Aug 2026, unreviewed).
- https://mondovisione.com/news/credit-suisse-ag-announces-event-acceleration-of-its-daily-inverse-vix-short-ter-201826 — reproduction of Credit Suisse XIV acceleration release (6 Feb 2018).
- https://credit-suisse.com/articles/media-releases/2018/02/en/credit-suisse-announces-event-acceleration-xiv-etn.html — original XIV release URL (redirects to UBS media index; content not available).
- https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13 — Nasdaq trader alert on XIV halt/redemption (14 Feb 2018).
- https://sec.gov/Archives/edgar/data/1415311/000119312518059052/d503117d8k.htm — ProShares Trust II 8-K (26 Feb 2018): SVXY −0.5x, UVXY 1.5x.
- https://www.sec.gov/Archives/edgar/data/1415311/000119312520098168/d912076dex991.htm — ProShares 8-K exhibit (3 Apr 2020): oil/gas fund reverse splits.
- https://www.proshares.com/press-releases/proshares-announces-benchmark-change-for-its-oil-etfs — UCO/SCO benchmark change (Sep 2020).
- https://www.sec.gov/Archives/edgar/data/1327068/000117120020000259/i20262_uso-8k.htm — USO 8-K (21 Apr 2020): contract allocation change.
- https://www.sec.gov/litigation/admin/2021/33-11006.pdf — SEC order vs USCF/USO (8 Nov 2021): New Creations Limit, −$37.63 settle, penalty.
- https://www.sec.gov/Archives/edgar/data/1424958/000119312526106262/d111775d497.htm — Direxion supplement (13 Mar 2026): eight funds closing.
- https://www.globenewswire.com/news-release/2026/03/13/3255820/0/en/Direxion-Closing-Ten-ETFs.html — Direxion "Closing Ten ETFs" release (13 Mar 2026).
- https://www.direxion.com/press-release/direxion-closing-two-etfs — Direxion closure release (27 Jun 2025).
- https://www.direxion.com/uploads/6-ETFs-Reverse-Split-Press-Release-02.04.26_.pdf — Direxion reverse splits incl. TSLS 1:10, SOXS 1:20 (4 Feb 2026).
- https://www.direxion.com/press-release/direxion-announces-date-change-for-reverse-split-of-mud-tsls — TSLS/MUD split date change (26 Feb 2026).
- https://www.direxion.com/press-release/direxion-to-split-nine-etfs — Direxion splits incl. TZA, SOXS 1:10 (10 Jun 2026).
- https://www.direxion.com/press-release/direxion-announces-reverse-split-nvdd-edz-faz-labd-spxs — Direxion reverse splits incl. NVDD, SPXS (29 Aug 2025).
- https://www.tradingview.com/symbols/NASDAQ-NVDS/analysis — NVDS fund name "Tradr 1.5X Short NVDA Daily ETF" (search result only).

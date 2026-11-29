# D-003-05 — Options Positioning, Dealer Hedging and Futures Mechanics

**What this file covers / how to use it**

- Explains, for someone who does not trade options, the option concepts that can move NQ, ES and single stocks: delta, gamma, charm, vanna, implied volatility, open interest, dealer hedging, gamma regimes, expirations, 0DTE, futures options, GEX, "walls", and the volatility–liquidity loop.
- For each concept: a plain-English definition, the maths that is established theory, then how it *might* affect what you trade, with an evidence label on every claim.
- §8 is the most important section for practical use: why dealer positioning *cannot* be read directly from public data, and what that means for any GEX level (MenthorQ's included).
- §9 maps MenthorQ's publicly documented concepts to the underlying mechanisms without guessing their formulas. §10 covers the volatility–liquidity loop; §11 covers the futures contract mechanics you trade every day (specs, fair value, roll, limits, settlement, hours).
- Read §1–§3 once, then use §6–§9 as reference before trusting any gamma level. Intraday timing (open, close, expiry sessions, rebalances) lives in D-003-06-intraday-market-behavior.md.

**Evidence labels used**

| Label | Meaning here |
|---|---|
| **[VERIFIED FACT]** | Checked on a primary/official page (CME, Cboe, OCC/OIC, exchange or vendor doc) read on 2026-11-29 |
| **[EMPIRICAL FINDING]** | Result reported by a cited study (only what I read in its abstract/text) |
| **[ESTABLISHED THEORY]** | Textbook option-pricing maths or mechanism (Black-Scholes-Merton greeks, cost of carry) |
| **[MODEL ASSUMPTION]** | An assumption a model or vendor makes (e.g. "dealers are long calls / short puts") |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned from the above, not tested |
| **[UNVERIFIED]** | Could not confirm from a source read this session |
| **[RESEARCH HYPOTHESIS]** | A testable claim for you to test, not an edge |

---

## 1. The 60-second mental model

The whole file reduces to one causal chain:

1. Someone buys or sells an option -> a market maker (dealer) usually takes the other side. **[PLAUSIBLE INTERPRETATION]** (who actually takes the other side is the unknown at the heart of §8)
2. The dealer does not want a directional bet -> it hedges the option's **delta** with futures, ETFs or stock. **[ESTABLISHED THEORY]** (delta hedging is the textbook replication argument)
3. As price, time and volatility change, the option's delta changes (that is **gamma**, **charm** and **vanna**) -> the dealer must re-hedge. **[ESTABLISHED THEORY]**
4. If the dealer is **long** gamma, re-hedging means *selling into rallies and buying dips* -> it leans against moves. If the dealer is **short** gamma, re-hedging means *buying rallies and selling dips* -> it chases moves. **[ESTABLISHED THEORY]** (sign follows from the maths in §2.2)
5. Whether that hedging is *large enough to matter* depends on the size of the position relative to the liquidity of the market it hedges in. **[PLAUSIBLE INTERPRETATION]** supported in part by **[EMPIRICAL FINDING]**s in §5.
6. Nobody outside the dealers sees their true net position -> every "gamma level" is a **model estimate** built on assumptions. **[VERIFIED FACT]** — the SqueezeMetrics white paper, the Baltussen et al. (2021) paper and MenthorQ's own guide all state that trade direction/ownership must be inferred (§8).

Keep step 6 in mind for everything that follows. The maths in steps 2–4 is solid. The *inputs* (who holds what) are not.

---

## 2. The greeks: plain English, then the maths

### 2.1 Black-Scholes-Merton setup (the reference model)

All greek formulas below come from the Black-Scholes-Merton (BSM) model for a European option on an asset with continuous dividend yield *q*. These are standard textbook results (e.g. Hull, *Options, Futures and Other Derivatives*); I did not fetch a textbook this session, so treat them as **[ESTABLISHED THEORY]** whose exact algebra you can check in any derivatives text.

Notation:
- *S* = underlying price, *K* = strike, *T* = time to expiry in years, *r* = risk-free rate, *q* = dividend yield, *σ* = volatility.
- *N(·)* = standard normal CDF, *φ(·)* = standard normal density, *φ(x) = e^(−x²/2)/√(2π)*.
- *d1 = [ln(S/K) + (r − q + σ²/2)T] / (σ√T)*, *d2 = d1 − σ√T*.

BSM is a *reference*, not reality: it assumes constant volatility, continuous trading and no transaction costs. Real dealers use richer models (volatility surfaces, skew). But the *signs* and *shapes* below survive in those richer models. **[ESTABLISHED THEORY]**

### 2.2 Delta

**Plain English:** how many units of the underlying the option behaves like right now. A call with delta 0.50 moves about $0.50 for a $1 move in the stock. It is also the hedge ratio: a dealer short 1 call with delta 0.50 (on 100 shares) buys about 50 shares to be flat.

**Maths:** **[ESTABLISHED THEORY]**
- Call delta *Δc = e^(−qT)·N(d1)*, between 0 and 1.
- Put delta *Δp = e^(−qT)·(N(d1) − 1)*, between −1 and 0.

MenthorQ's glossary describes delta the same way (calls 0 to 1, puts −1 to 0) ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** (that this is their stated definition)

**How it might matter for you:** a dealer's *net* delta across all strikes is what it actually hedges. When the net delta changes, the hedge trades hit ES/NQ futures, SPY/QQQ, or the single stock. **[PLAUSIBLE INTERPRETATION]**

### 2.3 Gamma

**Plain English:** how fast delta changes when price moves. High gamma = the hedge needs constant adjustment. It is the "acceleration" of an option's exposure.

**Maths:** **[ESTABLISHED THEORY]**
- *Γ = e^(−qT)·φ(d1) / (S·σ·√T)*, the same for calls and puts at the same strike.
- Gamma is always positive for a *long* option holder and negative for a *short* option holder.

**Why gamma peaks at-the-money near expiry:** **[ESTABLISHED THEORY]**
- At the money, *d1 ≈ 0*, so *φ(d1) ≈ 0.399*. Then *Γ_ATM ≈ 0.399 / (S·σ·√T)*.
- *√T* is in the denominator -> as *T* shrinks, ATM gamma grows without bound.
- Far from the money, *φ(d1)* shrinks towards zero much faster than *√T* shrinks -> OTM/ITM gamma collapses towards zero near expiry.
- Net result: as expiry approaches, gamma concentrates into a narrow band around the strike.

**Hypothetical illustration (not market data):** take *S = K = 100*, *σ = 20%*, *q = r = 0*.
- 30 days to expiry: *σ√T = 0.20 × √(30/365) ≈ 0.0573* -> *Γ ≈ 0.399 / (100 × 0.0573) ≈ 0.070* per $1.
- 1 day to expiry: *σ√T = 0.20 × √(1/365) ≈ 0.0105* -> *Γ ≈ 0.399 / (100 × 0.0105) ≈ 0.38* per $1.
- Ratio ≈ √30 ≈ 5.5×. Same strike, same volatility, about five and a half times the gamma with one day left. **[ESTABLISHED THEORY]** (arithmetic on the formula)

**The hedge-flow equation that every GEX model builds on:** **[ESTABLISHED THEORY]**
- Change in dealer delta for a price move *dS* ≈ *Γ_dealer × dS* (per unit of underlying).
- To stay delta-neutral the dealer trades the *opposite* of that change: hedge trade ≈ *−Γ_dealer × dS*.
- If *Γ_dealer > 0* (dealer long options): price up -> dealer delta rises -> dealer **sells**. Price down -> dealer **buys**. -> dampening.
- If *Γ_dealer < 0* (dealer short options): price up -> dealer delta falls (more negative) -> dealer **buys**. Price down -> dealer **sells**. -> amplifying.

That sign logic is pure maths. Everything uncertain is in *Γ_dealer* itself (§8).

### 2.4 Charm (delta decay)

**Plain English:** how delta changes just from the passage of time, even if price and volatility do not move. An OTM option's delta drifts towards 0 as expiry approaches; an ITM option's delta drifts towards ±1.

**Maths:** **[ESTABLISHED THEORY]** Charm is *∂Δ/∂t* (or *−∂Δ/∂T*; sign conventions differ between textbooks and vendors, so always check which one a tool uses). For a call with *q = 0*:
- *∂Δc/∂t = −φ(d1) · [2rT − d2·σ√T] / (2T·σ√T)* (calendar-time convention).
- The dividend-yield version adds a term *q·e^(−qT)·N(d1)* and multiplies by *e^(−qT)*.

MenthorQ's glossary: "Charm: rate at which delta changes over time, also called delta decay. Can be positive or negative" ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** (their stated definition)

**How it might matter:** if dealers hold a large book of OTM options, charm changes their delta *every hour* with no price move -> they rebalance hedges on a schedule, not on news. Practitioners argue this produces "charm flows" into the afternoon and into expiry days. **[PLAUSIBLE INTERPRETATION]** I found no peer-reviewed paper this session isolating charm-driven index flows. **[UNVERIFIED]** that such flows are large enough to see in ES/NQ.

### 2.5 Vanna

**Plain English:** how delta changes when implied volatility changes. When IV falls, OTM options lose delta (they become "less likely" to finish in the money); when IV rises, OTM options gain delta.

**Maths:** **[ESTABLISHED THEORY]**
- *Vanna = ∂Δ/∂σ = ∂Vega/∂S = −e^(−qT)·φ(d1)·d2/σ*.
- For an OTM call (*d2 < 0*) vanna is positive; for an OTM put (*d2 > 0* in the put's moneyness sense, i.e. *K < S*) the put's delta becomes *less negative* as IV falls.

MenthorQ: "Vanna: sensitivity of delta to changes in volatility (and price). Can be positive or negative" ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** (their stated definition)

**How it might matter (the "vanna rally" story):** **[PLAUSIBLE INTERPRETATION]** — community belief, not tested here.
1. Customers hold lots of protective index puts; *assume* dealers are short those puts (a **[MODEL ASSUMPTION]**).
2. A short put has positive delta for the dealer; the dealer hedges by being short futures.
3. IV falls (e.g. after an FOMC or CPI release that removes uncertainty) -> the puts' deltas shrink towards 0 -> the dealer needs fewer short futures -> **buys back futures**.
4. Buying adds upward pressure even with no new information.
Each step is mechanically valid *if* step 1 is true. Step 1 is the unverifiable part. **[UNVERIFIED]** that this sequence measurably moves ES/NQ on a given day.

### 2.6 Vega and implied volatility (IV)

**Plain English:**
- **Implied volatility** is the volatility number that, plugged into a pricing model, reproduces the option's market price. It is the market's price for uncertainty, quoted as an annualised percentage. MenthorQ's glossary defines it as the "market's expected future volatility, derived from option prices using a model such as Black-Scholes" ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** (their definition)
- **Vega** is how much the option price changes for a 1-point change in IV.

**Maths:** **[ESTABLISHED THEORY]**
- *Vega = S·e^(−qT)·φ(d1)·√T*. Vega is largest ATM and *shrinks* as *T → 0* (opposite of gamma).
- Rule of thumb from the BSM lognormal assumption: a one-day 1-standard-deviation move ≈ *IV × √(1/252)* (trading-day convention) or *√(1/365)* (calendar convention). Vendors differ on the convention. **[ESTABLISHED THEORY]** for the formula; **[MODEL ASSUMPTION]** that returns are normal (they have fat tails).

**Two IV features that matter for you:**
- **Skew:** index puts usually carry higher IV than equidistant calls (MenthorQ's glossary defines put skew as OTM puts carrying higher IV than OTM calls). **[VERIFIED FACT]** (definition). Skew is what makes the vanna story asymmetric. **[PLAUSIBLE INTERPRETATION]**
- **Term structure:** IV by expiry. An event (CPI, FOMC, earnings) inflates the IV of the expiry that contains it; after the event, that IV usually "crushes". **[ESTABLISHED THEORY]** (the event's variance is priced into that expiry) — size of the crush on any day is empirical and not verified here.

**VIX link:** VIX is computed by Cboe from SPX option prices; daily history is free from Cboe (see D-002 §2.2). Which strikes and expiries VIX uses was not re-checked this session. **[UNVERIFIED]** detail. A BIS Quarterly Review special feature, "What could explain the recent drop in VIX?" (March 2024), appeared in my search results and appears to discuss short-dated options and VIX, but I could not read it (fetch budget ran out). **[UNVERIFIED]**

### 2.7 Greeks summary table

| Greek | Measures | Largest when | Sign for a dealer *short* the option | Hedge consequence (if dealer short) |
|---|---|---|---|---|
| Delta | Exposure to price | Deep ITM (abs. value) | Opposite of holder | Holds offsetting futures/ETF/stock |
| Gamma | Change in delta per $ move | ATM, near expiry | Negative | Buys rallies, sells dips (amplifies) |
| Charm | Change in delta per unit time | Near expiry, near-ish money | Opposite of holder | Scheduled re-hedging with no price move |
| Vanna | Change in delta per IV change | OTM, wings | Opposite of holder | IV drop -> short-put hedges unwind (buying) |
| Vega | Change in price per IV point | ATM, long-dated | Negative | Not a delta hedge; managed with other options |

All rows **[ESTABLISHED THEORY]**; the "if dealer short" column is conditional on a **[MODEL ASSUMPTION]**.

---

## 3. Open interest (OI): what it is and what it is not

**Plain English:** the number of option contracts still open (not yet closed, exercised or expired) at a given strike and expiry.

**How it changes:** **[VERIFIED FACT]** per the Options Industry Council (OIC), whose open-interest article (Oct 2025) says OCC consolidates exchange trade reports of opening and closing transactions, and:
- "Both sides 'to open' -> Open Interest increases."
- "Both sides 'to close' -> Open Interest decreases."
- "One side 'to open' & the other 'to close' -> Open Interest remains unchanged."
([OIC: Open interest, why it matters](https://www.optionseducation.org/news/open-interest-why-it-matters))

**Timing:** official OI is a *once-a-day* number.
- MenthorQ's own guide: "Official open interest, by comparison, updates once a day after the clearinghouse processes positions" ([MenthorQ on Cboe tagged data](https://menthorq.com/guide/cboe-market-maker-tagged-data-explained/)). **[VERIFIED FACT]** (their statement)
- D-002 §10 records that OI on day T reflects T−1 positions and that CME's final OI arrives about 9:30 a.m. CT the next day. **[VERIFIED FACT]** per D-002.
- I could not open OCC's own open-interest pages this session (site returned errors). **[UNVERIFIED]** OCC's exact publication time.

**What OI does NOT tell you:** **[VERIFIED FACT]** per MenthorQ: "Open interest shows how many contracts are outstanding at each strike. It doesn't show who holds them, or which side each participant is on" ([MenthorQ on Cboe tagged data](https://menthorq.com/guide/cboe-market-maker-tagged-data-explained/)). Every contract has one long and one short. OI of 10,000 at a strike tells you 10,000 longs and 10,000 shorts exist, nothing about whether the dealer is the long or the short.

**Consequence:** any estimate of dealer gamma from OI has to *assume* the side. That assumption is §8.

---

## 4. Dealer hedging and gamma regimes

### 4.1 Who hedges and why

- Options market makers quote two-sided markets and earn the spread; MenthorQ's glossary defines them as liquidity providers earning the bid/ask spread and defines delta hedging as offsetting an option's delta "to keep the portfolio's directional exposure near neutral" ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** (definitions)
- Hedging is not optional for them in the sense that unhedged delta is directional risk outside their business model. **[PLAUSIBLE INTERPRETATION]** (see D-003-03-market-participants.md for market makers' incentives)
- In practice dealers hedge within *bands*, not continuously. SqueezeMetrics' white paper acknowledges dealers use hedging bands but says "we simply use the delta of the option" because the bands cannot be observed ([SqueezeMetrics GEX white paper, third-party-hosted copy](https://slopeofhope.com/wp-content/uploads/2020/11/GEX-white_paper.pdf)). **[VERIFIED FACT]** (that the paper states this) -> the real hedge timing is unknown. **[MODEL ASSUMPTION]** in every GEX model that hedging is exactly to delta.

### 4.2 Positive vs negative gamma regimes

| | Dealer net **long** gamma ("positive gamma") | Dealer net **short** gamma ("negative gamma") |
|---|---|---|
| Hedge on a rally | Sell | Buy |
| Hedge on a dip | Buy | Sell |
| Theoretical effect on realised vol | Dampens | Amplifies |
| Theoretical effect on intraday path | Mean reversion, pinning near big strikes | Trend continuation, gaps through levels |
| Label | **[ESTABLISHED THEORY]** for the sign; **[EMPIRICAL FINDING]** partial support (§5) | same |

**What the evidence actually says (summary, details in §5):**
- Stock volatility is *negatively* related to the net gamma of likely hedgers in individual US stocks (Pearson, Poteshman & White, working paper 2006). **[EMPIRICAL FINDING]**
- S&P 500 intraday momentum into the close appears when estimated net gamma is negative and is absent on positive-gamma days (Baltussen et al., JFE 2021). **[EMPIRICAL FINDING]** — but their gamma proxy uses the "dealers long calls, short puts" assumption.
- In single stocks, negative gamma imbalance goes with intraday momentum and positive with intraday reversal, more so in illiquid names (Barbon & Buraschi, working paper 2021). **[EMPIRICAL FINDING]**
- 0DTE gamma specifically has *not* been shown to propagate volatility (Vilkov et al. seminar abstract, 2024; Cboe 2023, SPX only). **[EMPIRICAL FINDING]**

So the regime idea has real academic support *on average*, built on *assumed* dealer signs. It does not tell you what happens at a specific level on a specific day. **[PLAUSIBLE INTERPRETATION]**

### 4.3 The "flip" level

If you add up estimated dealer gamma across strikes for a range of hypothetical spot prices, the total crosses zero somewhere. Vendors call that the gamma flip / zero-gamma level. MenthorQ calls its version the High Vol Level (HVL), "the price where net dealer gamma flips from positive to negative" ([MenthorQ EOD vs intraday levels](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)). **[VERIFIED FACT]** (their description). The location of the flip is entirely a function of the sign assumption and OI snapshot used. **[MODEL ASSUMPTION]**

### 4.4 How hedging reaches what you trade

| Option traded | Where the hedge most plausibly goes | Effect you might see |
|---|---|---|
| SPX (Cboe, cash-settled index options) | ES/MES futures, SPY, baskets | ES path near large SPX strikes |
| SPY options | SPY shares, ES futures | Same, via ETF–futures arbitrage |
| ES options on futures (CME) | ES futures directly (options exercise into futures) | Same |
| NDX / QQQ options | NQ/MNQ futures, QQQ shares | NQ path near large strikes |
| NQ options on futures (CME) | NQ futures directly | Same |
| Single-stock options | The stock itself | Pinning at expiry, intraday momentum/reversal |

Hedge-venue column is **[PLAUSIBLE INTERPRETATION]**: SqueezeMetrics notes SPX has no underlying shares so hedging is modelled with futures **[VERIFIED FACT]** (that the paper says so); MenthorQ's ES guide says ES gamma "must be dynamically hedged using ES futures" **[VERIFIED FACT]** (their statement). Actual dealer hedge venues are not public. **[UNVERIFIED]**

Because ES ↔ SPY ↔ S&P 500 stocks are tied by arbitrage, a hedge in one venue spreads to the others within seconds. **[PLAUSIBLE INTERPRETATION]** (index arbitrage is covered in D-003-03).

---

## 5. Empirical research on option hedging and the underlying

Only what I read is stated. Where I read only an abstract or a secondary description, I say so.

### 5.1 Ni, Pearson & Poteshman (2005) — stock pinning at expiration

- Citation **[VERIFIED FACT]**: Ni, S.X., Pearson, N.D., Poteshman, A.M. (2005). "Stock price clustering on option expiration dates." *Journal of Financial Economics* 78(1), 49–87 ([RePEc listing](https://ideas.repec.org/a/eee/jfinec/v78y2005i1p49-87.html)). The listing has no abstract.
- Findings, as described by the same authors' later paper (Pearson, Poteshman & White 2006): Ni et al. "provide strong evidence that the prices of optioned stocks cluster at strike prices" on expiration dates, and hedge rebalancing near expiration is "a major driver of this stock price clustering"; that evidence "was limited to option expiration Fridays and the preceding trading day" ([Pearson, Poteshman & White 2006 working paper](https://ou.edu/dam/price/Finance/CFS/paper/pdf/pearsonPoteshmanWhite.pdf)). **[EMPIRICAL FINDING]** (via secondary description)
- A third paper summarises Ni et al. as showing that "hedge rebalancing and stock price manipulation contribute significantly to price clustering" ([core.ac.uk paper citing Ni et al.](https://core.ac.uk/download/189344259.pdf)). **[EMPIRICAL FINDING]** (secondary). I did not read the original's sample period or effect size. **[UNVERIFIED]** details.
- **What it might mean for you:** pinning is a *single-stock, expiration-day* phenomenon in the evidence I read. Applying it to NQ/ES on every 0DTE day is an extrapolation. **[PLAUSIBLE INTERPRETATION]**

### 5.2 Pearson, Poteshman & White (2006 working paper) — pervasive effect on volatility

- "Does Option Trading Have a Pervasive Impact on Underlying Stock Prices?", July 31, 2006, marked "Preliminary and Incomplete" ([PDF](https://ou.edu/dam/price/Finance/CFS/paper/pdf/pearsonPoteshmanWhite.pdf)). **[VERIFIED FACT]** (document details)
- Tests the prediction that hedge rebalancing *raises* stock volatility when hedgers are net short options and *lowers* it when net long. Reports a "statistically and economically significant negative relationship between stock return volatility" and the net gamma of likely hedgers (market makers; and market makers plus firm proprietary traders as a robustness check). **[EMPIRICAL FINDING]**
- Magnitude (their estimate): a one-standard-deviation shock to that gamma ≈ a 37 basis point change in absolute return; roughly 12% of the average daily absolute return of optioned stocks attributed to hedge rebalancing. **[EMPIRICAL FINDING]** (preliminary paper; the document asks not to be circulated, so check a published version before relying on the numbers).
- Important difference from retail GEX: this study used data that identify *who* held positions (market maker vs others) rather than assuming signs. **[VERIFIED FACT]** (per the paper's description of "likely hedgers").

### 5.3 Baltussen, Da, Lammers & Martens (JFE 2021) — hedging demand and market intraday momentum

- Citation **[VERIFIED FACT]**: *Journal of Financial Economics* 142(1), 377–403, DOI 10.1016/j.jfineco.2021.04.029 ([RePEc](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html); [author PDF](https://academicweb.nd.edu/~zda/intramom.pdf)).
- Sample: intraday data on 60+ futures across equities, bonds, commodities and currencies, December 1974 to May 2020. **[VERIFIED FACT]** (paper)
- Finding: the return in the last 30 minutes before the close is "positively predicted by the return during the rest of the day", economically and statistically significant, and "reverts over the next days". **[EMPIRICAL FINDING]**
- Mechanism they propose: gamma hedging by option market makers and by leveraged ETFs. For the S&P 500, "market intraday momentum is present for the index when NGE is negative and becomes stronger when NGE becomes more negative"; no significant intraday momentum on positive-NGE days. **[EMPIRICAL FINDING]** (NGE = their net gamma exposure estimate)
- Reported Sharpe ratios 0.87–1.73 at asset-class level, **without transaction costs** ("we do not consider transaction costs"). **[EMPIRICAL FINDING]** — not a tradable edge claim.
- Their caveats **[VERIFIED FACT]**: the NGE proxy assumes "all traded options are facilitated by delta-hedgers" and that option market makers are short all puts and long all calls; they lack OTC and precise end-user positions; NGE is positive on most days, which they partly attribute to these data limits.
- **Why this matters:** this is the strongest academic support for "negative gamma -> trend into the close", and it is built on exactly the sign assumption §8 warns about. Both facts are true at once. **[PLAUSIBLE INTERPRETATION]**

### 5.4 Barbon & Buraschi — "Gamma Fragility"

- Working paper, last revised 19 March 2021; also on SSRN (abstract_id 3725454) ([author page](https://abarbon.com/papers/gamma-fragility)). **[VERIFIED FACT]**
- Links large dealers' aggregate gamma imbalance to intraday momentum and reversal in stock returns, using a stock-level gamma-imbalance proxy from a large panel of equity options. **[EMPIRICAL FINDING]** (abstract)
- Intraday momentum when ex-ante gamma imbalance is negative; intraday reversal when positive; the effect is amplified by illiquidity and strongest in the least liquid names; gamma imbalance relates to the frequency and magnitude of flash-crash events. **[EMPIRICAL FINDING]** (abstract only; I did not read the method)
- **Relevance to momentum stocks:** low-float, illiquid momentum names are exactly where the paper says the channel is strongest. **[PLAUSIBLE INTERPRETATION]** — you cannot see a small cap's dealer gamma without a model, and retail option volume in such names can be one-sided. **[UNVERIFIED]** for any specific name.

### 5.5 0DTE studies: Vilkov et al. and Cboe

**"0DTEs: Trading, Gamma Risk and Volatility Propagation"** — presented by Prof. Grigory Vilkov (Frankfurt School) at the Oxford Mathematical and Computational Finance Seminar, 11 April 2024 ([Oxford seminar page](https://www.maths.ox.ac.uk/node/67396)). The page names only Vilkov; your brief lists Dim, Eraker & Vilkov as authors — co-authorship **[UNVERIFIED]** from what I read. Abstract findings **[EMPIRICAL FINDING]**:
- High open-interest gamma in 0DTEs "does not propagate into subsequent volatility".
- 0DTE and underlying markets have become more integrated over time, with a marginally stronger link between index volatility and 0DTE trading.
- Intraday 0DTE volume shocks do not amplify recent past index returns, which the speaker reads as evidence against the claim that 0DTE growth increases fragility.

**Cboe, "Much Ado About 0DTEs" (Mandy Xu, 8 Sep 2023)** ([Cboe](https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options)) — Cboe can see every SPX trade and track market-maker positions by strike. **[VERIFIED FACT]** (their statement). Findings **[EMPIRICAL FINDING]** (exchange research, not peer-reviewed; Cboe has a commercial interest in 0DTE):
- SPX 0DTE market-maker net gamma is typically small: median at 3:30 p.m. ET of +$173mm (long gamma); average net gamma $170mm–$670mm through the day.
- Potential hedging flows ≈ 0.04%–0.17% of daily S&P futures liquidity (~$400bn/day). Tails at 3:30 p.m.: interquartile range −$1.1bn to +$2.4bn; whiskers −$5bn to +$7.7bn = 1.3%–1.9% of S&P futures daily notional.
- Customer flow "remarkably balanced between buy vs. sell". Example: Aug 15 (2023) 4440 put traded >100k contracts; market makers ended short ~3k (52k buys vs 55k sells), "just 3% of the gross volume".
- Caveats Cboe itself gives: SPX 0DTE only; market makers "may have offsetting positions in other expiries" or in E-mini/SPY 0DTEs; they may hedge with other options rather than futures.

**BIS Quarterly Review, March 2023 box on 0DTE:** I could not find it. The March 2023 issue's article "Perceptions of risk and policy outlook drive markets" contains Box A (margins) and Box B (equity rally decomposition), and the issue's contents page lists no 0DTE item ([BIS QR Mar 2023 contents](https://www.bis.org/publ/qtrpdf/r_qt2303.htm); [article](https://www.bis.org/publ/qtrpdf/r_qt2303a.htm)). **[UNVERIFIED]** that a March 2023 BIS 0DTE box exists; the BIS piece on short-dated options I found is the March 2024 VIX feature (search result only, not read).

### 5.6 SqueezeMetrics GEX white paper (commercial, model)

"Gamma Exposure (GEX)™: Quantifying hedge rebalancing in SPX options", SqueezeMetrics, March 2016, revised December 2017 (read via a third-party-hosted PDF) ([copy](https://slopeofhope.com/wp-content/uploads/2020/11/GEX-white_paper.pdf)). All items below are **[MODEL ASSUMPTION]** or commercial claims, not peer-reviewed findings:
- Formula as stated: calls *GEX = Γ · OI · 100*; puts *GEX = Γ · OI · (−100)*; summed across strikes. **[VERIFIED FACT]** that this is their formula.
- Assumptions as stated: "All traded options are facilitated by delta-hedgers"; calls sold by investors / bought by market makers; puts bought by investors / sold by market makers; hedging to exact delta. **[MODEL ASSUMPTION]**
- Admits it is "difficult to determine the 'direction' of a trade" in SPX options. **[VERIFIED FACT]** (statement)
- Claims: positive GEX dampens, negative GEX amplifies volatility; one-day standard deviation 0.55% in the highest GEX quartile vs 0.85% in the second-highest. No underlying data or full method published; disclaimer of accuracy. **[UNVERIFIED]** (commercial, non-replicable as presented)

### 5.7 What the research does and does not support (for your instruments)

| Claim | Status |
|---|---|
| Option hedging can affect underlying prices | **[EMPIRICAL FINDING]** (5.1–5.4) |
| Effect direction matches the gamma sign (long -> dampen, short -> amplify) | **[EMPIRICAL FINDING]** on average, with assumed or partially identified signs |
| Effect is stronger in illiquid underlyings | **[EMPIRICAL FINDING]** (Barbon & Buraschi abstract) |
| Effect is visible in S&P 500 last-30-minute momentum | **[EMPIRICAL FINDING]** (Baltussen et al.) |
| SPX 0DTE dealer gamma is large relative to ES liquidity | Contradicted by Cboe 2023 data **[EMPIRICAL FINDING]** |
| 0DTE gamma propagates volatility | Not supported by Vilkov et al. abstract **[EMPIRICAL FINDING]** |
| A specific vendor level will hold/break today | No study read supports this **[UNVERIFIED]** |
| NQ (Nasdaq-100) gamma effects equal S&P effects | Not studied in anything I read **[UNVERIFIED]** |

---

## 6. Expirations, settlement and 0DTE

### 6.1 Monthly expiration and AM vs PM settlement (SPX)

- Standard monthly equity and index options expire on the **third Friday** of the month; MenthorQ's glossary says the same ("usually the third Friday") ([MenthorQ key terms](https://menthorq.com/guide/key-levels-and-key-terms/)). **[VERIFIED FACT]** for SPX per Cboe below.
- Cboe's SPX fact sheet ([Cboe SPX fact sheet](https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf)) **[VERIFIED FACT]**:
  - **SPX (traditional)**: AM-settled, expires third Friday, European exercise, cash-settled; "The exercise-settlement value is calculated using the opening sales price in the primary market" of each component on expiration date.
  - **SPXW (Weeklys and End-of-Month)**: PM-settled; "calculated using the last (closing) reported sales price" of each component. Expirations listed "Mon., Tue., Wed., Th., Fri., 3rd Fri. and Last Trading Day of Month".
  - Multiplier $100 ("One point equals $100"); cash delivered the business day after expiration.
- Last trading time ([Cboe SPX specs](https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/)) **[VERIFIED FACT]**: SPX (AM-settled) trading "will ordinarily cease on the business day (usually a Thursday)" before the expiration value is calculated; SPXW trading ceases at 4:00 p.m. ET (3:00 p.m. CT) on expiration day (1:00 p.m. ET on half days). Regular hours 9:30 a.m.–4:15 p.m. ET (8:30 a.m.–3:15 p.m. CT); curb 4:15–5:00 p.m. ET; Global Trading Hours 8:15 p.m.–9:25 a.m. ET (7:15 p.m.–8:25 a.m. CT).

### 6.2 The Special Opening Quotation (SOQ)

- CME: for US equity index futures, final settlement uses a "Special Opening Quotation" set by the index provider from actual opening prices of constituents; for S&P 500 futures it uses the "first traded price for each of the 500 companies' shares"; SOQ is "generally made available the third Friday of every quarterly futures contract month" ([CME daily & final settlement](https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement)). **[VERIFIED FACT]**
- Cboe Global Indices' SOQ overview (6 Oct 2025, for Cboe's own indices; the principle is the same) **[VERIFIED FACT]**: the SOQ is based on each constituent's opening trade on its primary exchange; it "is not calculated until all the constituents ... have opened"; it "(by construction) is not anchored to a specific time of day"; and it "can be higher than the index high value or lower than the index low value" in a significant market event ([Cboe SOQ overview](https://cdn.cboe.com/api/global/us_indices/governance/SOQ-Settlement-of-Standard-AM-Settled-Index-Futures-and-Options.pdf)).
- **Why it matters to you:** on quarterly expiration Fridays, ES/NQ futures and AM SPX options settle on a number made of *opening prints*, not on the 8:30 a.m. CT index tick. The SOQ can differ visibly from where ES traded at the open. **[PLAUSIBLE INTERPRETATION]** — expiring hedges are being removed into the opening auction, which links to D-003-06 §3.10.

### 6.3 0DTE (zero days to expiry)

- Definition: options expiring the same day they trade (MenthorQ glossary). **[VERIFIED FACT]** (definition)
- Because SPXW lists every weekday, there is an SPX expiry every trading day. **[VERIFIED FACT]** (Cboe fact sheet above)
- Cboe statistics **[VERIFIED FACT]** (exchange-published):
  - Full-year 2025: SPX 0DTE averaged 2.3 million contracts/day, 59% of total SPX product volume; SPX overall record ADV 3.9 million ([Cboe, State of the Options Industry 2025, 22 Jan 2026](https://www.cboe.com/insights/posts/the-state-of-the-options-industry-2025)).
  - August 2025: record 62.4% of SPX volume, ~2.4M contracts/day, retail an estimated 53% of 0DTE volume ([Cboe, 2 Sep 2025](https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-record-62-share-in-august)).
  - May 2025: over 61% share; retail 54% of SPX 0DTE volume, up from 47% in April ([Cboe, 2 Jun 2025](https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-61-share-on-retail-resurgence/)).
- **Why 0DTE is special mathematically:** with hours to go, gamma near the money is at its maximum (§2.3), vega is near zero, and charm is fast. A modest move can swing a 0DTE option from near-zero to large delta. **[ESTABLISHED THEORY]**
- **Why that does not automatically mean big hedge flows:** big *gamma per contract* times *small net dealer position* = small hedge flow. Cboe's 2023 data show net dealer 0DTE gamma is small because customer buying and selling largely offset. **[EMPIRICAL FINDING]** (Cboe)
- **What end-of-day OI can and cannot see on 0DTE:** OI is counted once a day at clearing. Prior-day OI *does* include contracts expiring today that were opened on earlier trading days. What it cannot capture is positioning that changes during today's session: contracts opened today, and contracts opened and closed (or expired) today, do not appear before the next clearing update. OI-based GEX therefore sees the carried-over book in today's expiry, not intraday 0DTE positioning changes. **[ESTABLISHED THEORY]** (follows from the OI definition in §3) — this is why vendors build "intraday" or volume-based 0DTE levels, which require their own assumptions about trade direction. **[MODEL ASSUMPTION]**

### 6.4 Monthly / quarterly expiration days in practice

- On the third Friday of Mar/Jun/Sep/Dec, ES/NQ quarterly futures, AM SPX options, quarterly CME options and single-stock monthly options all expire, and index rebalances often take effect around the same date (see D-003-06 §3.11). **[VERIFIED FACT]** for the futures/SPX schedule; multiple overlapping flows make attribution to any one of them hard. **[PLAUSIBLE INTERPRETATION]**
- "Gamma roll-off": after a large expiry, the gamma attached to it disappears, so the post-expiry regime can differ from the pre-expiry one. **[ESTABLISHED THEORY]** (expired options have no greeks) — the size of any effect on the following week's volatility is **[UNVERIFIED]**; see hypothesis H5-3.

---

## 7. Futures options on ES and NQ (CME)

### 7.1 Product structure

- CME lists weekly options on E-mini S&P 500 and E-mini Nasdaq-100 futures expiring **Monday, Tuesday, Wednesday, Thursday and Friday** ([CME weekly equity index options](https://www.cmegroup.com/trading/equity-index/weekly-equity-index-options-on-futures.html)). **[VERIFIED FACT]** In 2022, 16% of E-mini S&P 500 options volume traded during extended hours (same page). **[VERIFIED FACT]**
- E-mini S&P 500 options also include quarterly (Mar/Jun/Sep/Dec) and end-of-month (EW) contracts ([CME ES Tue/Thu options FAQ](https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html)). **[VERIFIED FACT]**
- Size: CME reports 2025 ADV (through Q4) of 1.3 million E-mini S&P 500 options and 87K E-mini Nasdaq-100 options (vs 673K and 16K in 2020) ([CME, 10 Dec 2025](https://www.cmegroup.com/articles/2025/equity-index-options-state-of-play.html)). **[VERIFIED FACT]** -> NQ futures options are much smaller than ES options; NDX/QQQ options are separate products on other exchanges whose volume I did not check. **[UNVERIFIED]**

### 7.2 Settlement into futures

- Monday and Wednesday E-mini Nasdaq-100 weeklies: European-style, expire 4 p.m. ET, settle on the NQF fixing (weighted average of E-mini trades in the final 30 seconds before the cash close), and **settle physically into futures**: "Long holders will automatically receive the E-mini Nasdaq-100 futures contract upon expiration" ([CME NQ Mon/Wed weeklies](https://www.cmegroup.com/education/courses/understanding-the-e-mini-nasdaq-100/monday-and-wednesday-weekly-options-on-e-mini-nasdaq-100-futures-european-style)). **[VERIFIED FACT]**
- E-mini S&P 500 Tuesday/Thursday weeklies: European, ITM auto-exercised, trading ends 4:00 p.m. ET, fixing over 3:59:30–4:00:00 p.m. ET (ESF), underlying is the nearest quarterly ES future; the FAQ says "Option exercise results in a position in the underlying cash-settled futures contract", while its table row says "Deliverable" ([CME ES Tue/Thu FAQ](https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html)). **[VERIFIED FACT]** (both wordings mean exercise into a futures position).
- Quarterly options: per a 2013 CME NQ brochure, quarterly options exercise into the expiring futures, which settle to the SOQ; quarterly/serial options are American-style; EOM/weekly European ([CME NQ futures & options brochure, ©2013](https://www.cmegroup.com/trading/equity-index/files/emini-nasdaq-100-futures-options.pdf)). **[VERIFIED FACT]** as of 2013; current terms may differ. **[UNVERIFIED]** for today.

**Why settlement into futures matters for you:** **[PLAUSIBLE INTERPRETATION]**
1. A dealer short an ES weekly put that expires ITM is *assigned a long ES futures position* at 3:00 p.m. CT.
2. If the dealer had been hedging with short ES futures, the assignment offsets the hedge automatically -> no market trade needed.
3. If the hedge was elsewhere (SPY, other strikes), the new futures position must be dealt with after the fixing -> possible post-3:00 p.m. CT futures flow on heavy expiry days.
4. Customers who hold ITM long calls into expiry are handed long futures they may not want -> they may sell in the 3:00–4:00 p.m. CT window or on the evening reopen.
None of this is measured in what I read. See H5-4.

### 7.3 Aggregation problem: SPX vs SPY vs ES options

The same S&P 500 exposure is spread over SPX (Cboe), SPXW, SPY (multi-listed on many exchanges, physically settled in shares), XSP, ES options (CME) and MES options. **[VERIFIED FACT]** for the existence of these products (Cboe fact sheet; CME pages). The Nasdaq-100 equivalent is NDX, QQQ and NQ/MNQ options. A dealer can be long gamma in SPX and short in SPY, net flat. **[PLAUSIBLE INTERPRETATION]** Any level built from one product family sees only part of the book (§8.7).

MenthorQ states that ES levels are "derived primarily from SPX options and ES futures options" ([MenthorQ ES guide](https://menthorq.com/guide/gamma-levels-on-es/)) **[VERIFIED FACT]** (their statement); D-002 records that their futures EOD levels come from the prior session's CME NQ options OI for NQ **[VERIFIED FACT]** per D-002. How they weight or net SPX vs ES options is not published. **[UNVERIFIED]**

---

## 8. Limitations of estimating dealer positioning from public data

This is the core of the "established maths vs model assumption" distinction your brief asks for.

### 8.1 What is established and what is assumed

| Component of a GEX number | Status |
|---|---|
| Gamma of each option given spot, strike, T, IV | **[ESTABLISHED THEORY]** (model-dependent, but well defined) |
| OI at each strike as of last night | **[VERIFIED FACT]** (official, once daily) |
| Which side of each contract the dealer holds | **[MODEL ASSUMPTION]** |
| That the holder of the other side is not also a delta-hedger | **[MODEL ASSUMPTION]** |
| That dealers hedge to exact delta, continuously | **[MODEL ASSUMPTION]** (SqueezeMetrics admits bands exist) |
| That hedging happens in the product you trade | **[MODEL ASSUMPTION]** |
| That intraday trading since last night's OI has not changed the picture | **[MODEL ASSUMPTION]** (false on 0DTE days by construction) |
| Scaling (per point, per 1%, per $ notional) | Convention; vendors differ **[MODEL ASSUMPTION]** |

### 8.2 OI has no side

OI counts contracts; each has a buyer and a seller. Public OI never says which participant is which. **[VERIFIED FACT]** (OIC definition; MenthorQ statement in §3). Every model "has to infer it, using market structure, how participants typically behave..." (MenthorQ, [Cboe tagged data guide](https://menthorq.com/guide/cboe-market-maker-tagged-data-explained/)). **[VERIFIED FACT]** (their statement)

### 8.3 "Dealers long calls / short puts" is an assumption

- SqueezeMetrics: calls sold by investors and bought by market makers; puts bought by investors and sold by market makers. **[MODEL ASSUMPTION]** (stated in the white paper)
- Baltussen et al.: option market makers short all puts and long all calls. **[MODEL ASSUMPTION]** (stated in the paper)
- Why it is plausible on average: institutions buy index puts for protection and sell calls for income (overwriting). **[PLAUSIBLE INTERPRETATION]**
- Why it fails often: retail call buying in single stocks and QQQ means dealers can be *short* calls; put *selling* strategies make dealers *long* puts; Cboe's 2023 data showed SPX 0DTE customer flow balanced between buys and sells. **[EMPIRICAL FINDING]** for the 0DTE balance (Cboe); **[PLAUSIBLE INTERPRETATION]** for the rest.
- Consequence: flip the assumption at a strike and that strike's gamma contribution flips sign. A "call wall" that is really dealer *short* call gamma would be an accelerant, not resistance. **[ESTABLISHED THEORY]** (arithmetic)

### 8.4 Intraday OI is not public

Official OI updates once per day (§3). Positions opened at 9:00 a.m. CT do not exist in the data until the next morning. **[VERIFIED FACT]** Intraday vendor levels must estimate position changes from *volume* plus a trade-direction rule (e.g. classifying trades as buyer- or seller-initiated from quotes). MenthorQ says its intraday levels update "as positioning changes" and that futures updates pause "while new open interest arrives from the exchanges" ([MenthorQ EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)) **[VERIFIED FACT]** (their statement); their intraday method is not published. **[UNVERIFIED]**

### 8.5 Customer vs firm vs market-maker breakdown exists only in paid data

- Cboe's Open-Close Volume Summary classifies volume by origin (customer, professional customer, broker-dealer, market maker), buy/sell and open/close, with customer trade-size buckets; covers Cboe's C1, C2, BZX and EDGX; C1 EOD history from 2005-01-03, 10-minute from 2011, 1-minute from 2019 ([Cboe DataShop](https://datashop.cboe.com/cboe-options-open-close-volume-summary)). **[VERIFIED FACT]** Price not shown on the page; D-002 lists it as UNKNOWN.
- Its limits per MenthorQ's guide **[VERIFIED FACT]** (their statements): only Cboe venues ("Multi-listed products such as SPY and QQQ are only partly seen"); "contains none of" CME futures-options activity (ES, NQ); does not link multi-leg trades; shows account type, not intent; "'Market maker volume on Cboe' is only part of total dealer exposure"; it is flow, not positions, so running totals "won't always match cleanly" with OI.
- MenthorQ says it is "adding Cboe Open-Close data ... coming at the end of 2026" (same page). **[UNVERIFIED]** (vendor roadmap claim).
- For NQ specifically: there is no equivalent public origin-tagged dataset for CME NQ options that I found. **[UNVERIFIED]** (absence not proven).

### 8.6 Hedging happens in many places

A dealer can hedge SPX gamma with ES, SPY, single-stock baskets, other strikes, other expiries or VIX products. Cboe itself notes market makers may hedge with other options rather than futures. **[VERIFIED FACT]** (Cboe 2023 caveat). If the hedge is another option, no delta flow hits the futures at all. **[ESTABLISHED THEORY]**

### 8.7 Cross-asset and cross-product netting

- One dealer's SPX book, SPY book, ES-options book, single-stock book and OTC (bank) book are netted at the firm level. Public data show none of the OTC part. **[VERIFIED FACT]** that OTC positions are absent (Baltussen et al. state they lack OTC positions).
- Different dealers have different signs; the "aggregate dealer" in a GEX number is a fiction that adds them up. **[MODEL ASSUMPTION]**
- Leveraged and inverse ETFs add their own *negative-gamma-like* rebalancing near the close (Baltussen et al. include LETFs; mechanics in D-003-07-inverse-etf-mechanics.md). **[EMPIRICAL FINDING]** (Baltussen et al.)

### 8.8 OI cannot see intraday 0DTE positioning

Restated because it matters most for day trading: positions opened during today's session do not enter OI before the next clearing update, although prior-day OI does include today-expiring contracts opened on earlier days (§6.3). An EOD GEX map at 8:30 a.m. CT on a day when most SPX volume is 0DTE (59% average in 2025) describes yesterday's *carry-over* book, not today's flow. **[VERIFIED FACT]** (volume share) + **[ESTABLISHED THEORY]** (OI definition) -> **[PLAUSIBLE INTERPRETATION]** that EOD levels are least informative on heavy-0DTE days.

### 8.9 Model choice and convention drift

- Gamma depends on IV; vendors may use each option's own IV, a smoothed surface, or a single IV. Different choices move the flip level. **[ESTABLISHED THEORY]**
- Scaling differs: SqueezeMetrics' *Γ·OI·100* (per point, shares) vs the common "*Γ·OI·multiplier·S²·0.01*" (dollar gamma per 1% move) that D-002 §6 proposes for your own proxy. **[MODEL ASSUMPTION]** (both are conventions). D-002 already warns that vendor levels "are not interchangeable". **[VERIFIED FACT]** per D-002.

### 8.10 Practical rule

Treat any GEX level as **a hypothesis about where hedging pressure *might* sit, given someone's assumptions**, not as an observed order. Confidence rises only if (a) the level survives a sign-assumption sensitivity check and (b) your own logged reactions at such levels beat a no-level baseline (H5-1). **[PLAUSIBLE INTERPRETATION]**

---

## 9. GEX estimates, "walls" and MenthorQ's documented concepts

### 9.1 Call resistance / put support ("walls") — the generic idea

- **Generic definition:** the strike with the largest estimated call gamma (call wall) or put gamma (put wall). **[MODEL ASSUMPTION]** (depends on §8 inputs)
- **Why they might act as resistance/support (if the sign assumption is right):**
  1. Dealers long a large call strike -> as price rises towards it, their delta rises fastest there -> they sell more futures into the rally -> resistance. **[ESTABLISHED THEORY]** conditional on dealer *long* calls.
  2. Dealers *short* a large put strike -> as price falls towards it, they are short gamma -> they sell into the decline... which is *not* support. The "put support" story instead relies on the large strike being a point of heavy hedging activity and, near expiry, pinning, or on puts being *monetised* (closed) there. **[PLAUSIBLE INTERPRETATION]** — the put-side logic is weaker and more assumption-dependent than the call side.
- **Trading-community belief:** walls "hold" in positive gamma and "break with acceleration" in negative gamma. **[UNVERIFIED]** as a rule; no study I read tested vendor-defined walls on ES/NQ.

### 9.2 MenthorQ concept map

Only concepts documented on menthorq.com public pages are listed. "Mechanism" is the generic theory each concept appears to rely on. Nothing here describes how MenthorQ computes anything unless their page says so.

| MenthorQ concept | What their public docs say (paraphrase or quote) | Underlying mechanism | What is NOT published -> **[UNVERIFIED]** |
|---|---|---|---|
| **Gamma levels (general)** | "derived from options open interest and reflect zones where market makers carry significant gamma exposure" ([ES guide](https://menthorq.com/guide/gamma-levels-on-es/)); model "calculates where there is the most gamma at each price level or strike" and runs "every evening by taking the option chain" ([liquidity levels guide](https://menthorq.com/guide/how-to-use-liquidity-levels/)) | OI × gamma by strike (§2.3, §3) | Sign convention by option type; IV source; scaling |
| **Call Resistance** | Price level with the most net call gamma, "generally the strongest upward resistance"; uses All Expirations ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)) | Call wall (§9.1) | Whether calls are assumed dealer-long |
| **Put Support** | Price level with the most net put gamma, "generally the strongest downward support"; All Expirations (same page); a different guide also calls it a "Put Wall" ([liquidity levels](https://menthorq.com/guide/how-to-use-liquidity-levels/)) | Put wall (§9.1) | Same |
| **Call Resistance 0DTE / Put Support 0DTE** | Same as above, limited to options expiring within 24 hours ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)) | Near-expiry gamma concentration (§2.3, §6.3) | How intraday 0DTE positioning is estimated given no intraday OI (§8.4) |
| **HVL (High Vol Level)** | Above it positive gamma, below it negative; "We expect realized volatility to move higher as spot price breaks below this level" ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)); "the price where net dealer gamma flips from positive to negative" ([EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)) | Zero-gamma / flip level (§4.3) | Spot grid and method used to find the flip |
| **Gamma Wall** | Two different descriptions: "Areas of concentrated open interest where dealer gamma flips from long to short or vice versa" ([0DTE guide](https://menthorq.com/guide/understanding-0dte-gamma-exposure/)) and "sticky price areas from expiring gamma" ([futures guide](https://menthorq.com/guide/gamma-levels-for-futures-trading/)); appears as "Gamma Wall 0DTE" in examples ([futures options guide](https://menthorq.com/guide/gamma-levels-on-futures-options/)) | Pinning / expiring gamma (§5.1, §6.3) | Precise definition (their pages differ) |
| **Net GEX** | "Call gamma minus put gamma"; positive associated with lower realised vol, negative with amplified moves ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)); Net GEX "aggregates all open options positions and calculates where dealers are net long or net short gamma" ([0DTE guide](https://menthorq.com/guide/understanding-0dte-gamma-exposure/)) | The SqueezeMetrics-style sign convention (§5.6) | Whether "call minus put" is literal and with what scaling |
| **Net DEX** | "Put delta minus call delta", used to judge whether market makers are net long or short delta ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)) | Dealer delta (§2.2) | The order is reversed relative to Net GEX on the same page — internal inconsistency |
| **GEX Levels 0–10** | Secondary levels with the highest Net GEX and DEX inside the 1D expected-move range ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)); "the ten largest gamma strikes, ranked by size" ([EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)) | Strike ranking of gamma | Ranking rule (the two pages word it differently: 0–10 vs 1–10) |
| **1D Exp Move / 1D Min–Max** | Forecast daily range from "historical implied volatility" ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)); "forward implied volatility" ([liquidity levels](https://menthorq.com/guide/how-to-use-liquidity-levels/)); "derived from implied volatility" ([EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)) | IV × √time (§2.6) | Which IV and which time convention |
| **Gamma Condition / Vol Regime IV/HV** | Shows positive vs negative gamma; IV/HV regime positive when IV > HV ([key terms](https://menthorq.com/guide/key-levels-and-key-terms/)) | Regime classification (§4.2) | Thresholds |
| **Blind Spots (BL 1–10)** | "specific price zones where the market is likely to react sharply", "not your standard support or resistance levels"; inputs listed as "options positioning, momentum, and asset correlation"; zones where levels "from multiple correlated assets overlap", "ranked from BL 1 to BL 10 based on the number of overlaps", ranking reflects "overlap density, not a measure of certainty or importance" ([Blind Spots guide](https://menthorq.com/guide/blind-spots-levels/)) | Confluence of options-derived levels across correlated assets, plus price momentum | Formulas, thresholds, weights (their page says none are disclosed) |
| **Q-Score** | Four factor scores: Momentum 0–5 ("price action and technical indicators"), Seasonality −5 to 5 (20 years, next five days), Volatility 0–5 ("realized volatility"), Options 0–5 ("activity in the options market") ([Q-Score guide](https://menthorq.com/guide/the-menthor-q-score/)) | Multi-factor scoring; only the Options factor relates to this file's mechanisms | Indicators, weights, combination rule |
| **EOD vs intraday levels** | EOD "calculated from the prior session's closing open interest and positioning and published once per day"; intraday "updates throughout the session as positioning changes" ([EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)) | OI timing (§3, §8.4) | Intraday estimation method |

### 9.3 MenthorQ timing and coverage facts (from their pages)

All **[VERIFIED FACT]** as *their stated* schedule ([asset coverage & update times](https://menthorq.com/guide/menthorq-asset-coverage/); [EOD vs intraday](https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/)); they say times "are not guaranteed":

| Item | ET | CT |
|---|---|---|
| Futures EOD gamma levels, models and Blind Spots | ~11:00 p.m. Mon–Fri | ~10:00 p.m. |
| Stocks/ETFs/indices EOD | ~7:00 p.m. | ~6:00 p.m. |
| Stocks/ETFs/indices first intraday snapshot with updated OI | ~8:00 a.m. | ~7:00 a.m. |
| Stocks/ETFs/indices intraday refresh | 9:35 a.m.–4:00 p.m. | 8:35 a.m.–3:00 p.m. |
| Futures intraday refresh | 10:30 p.m.–5:00 p.m. next day | 9:30 p.m.–4:00 p.m. |
| Futures pause | 6:00–10:00 p.m. on one part of the page, 6:00–11:00 p.m. on another (inconsistent) | 5:00–9:00 / 10:00 p.m. |
| Refresh rate | 1 min Tier 1 (ES, NQ, SPX, SPY, QQQ…); 5 min others; "not tick-by-tick market data" | — |

Also stated: futures models exist only "on the generic only NQ1! and ES1! not the monthly expirations"; without the real-time add-on, futures data is 20-minute delayed. **[VERIFIED FACT]** (their statements)

**Inconsistencies noticed in MenthorQ's public pages** (worth asking them about, alongside the D-002 permission request):
1. Net DEX sign order reversed vs Net GEX on the same page.
2. "High Vol Level" (key terms) vs "High Volume Levels ... where significant premium is stacked" (0DTE guide) — possibly two concepts or a naming slip.
3. Gamma Wall defined two ways.
4. 1D expected move from "historical implied volatility" vs "forward implied volatility".
5. Futures pause window 6–10 p.m. vs 6–11 p.m. ET.

**Terms reminder:** D-002 records that MenthorQ's terms (§5.1, updated Oct 29, 2026) forbid browser automation and systematic copying/storage of "Gamma Levels, GEX, DEX" without written permission. **[VERIFIED FACT]** per D-002. Any study of MenthorQ levels must respect that (see H5-1's data note).

---

## 10. Volatility–liquidity interactions

### 10.1 The loop

1. Volatility rises -> market makers widen quotes and post less size (inventory risk per contract is larger). **[ESTABLISHED THEORY]** (standard inventory-risk microstructure models; not re-read this session)
2. Thinner book -> a given order moves price more. **[ESTABLISHED THEORY]**
3. If dealers are short gamma, their hedge orders are *larger* exactly when the book is *thinner* -> moves feed on themselves. **[PLAUSIBLE INTERPRETATION]** consistent with Barbon & Buraschi's finding that the gamma channel is amplified by illiquidity. **[EMPIRICAL FINDING]** (abstract)
4. Dealers' own capacity to warehouse risk shrinks in stress (risk limits, margin) -> less hedging capacity, more of the hedge pushed onto the market. **[PLAUSIBLE INTERPRETATION]** — not measured in sources read here.

### 10.2 CME evidence on ES liquidity during volatility spikes

CME, "Examining the relationship between equity volatility and liquidity" (7 Mar 2022) ([CME](https://www.cmegroup.com/articles/2022/volatility-spikes-vs-liquidity-a-longer-term-perspective.html)) **[EMPIRICAL FINDING]** (exchange research; CME has a commercial interest in showing resilience):
- "market liquidity decreases when a bout of heightened volatility confronts markets" — inverse relationship called "evident and logical".
- January 2022: commentators reported reduced book depth and wider effective spreads in ES as volatility hit multi-year highs.
- Top-of-book quantity is misleading across time because the index level (and so contract notional) changes; CME uses round-trip cost to trade at fixed notional sizes instead.
- Small trades barely affected; a $25m round trip rose from sub-1 bp (2021) to over 2 bp in the spike. On a notional-adjusted basis January 2022 costs were comparable to or lower than past episodes; liquidity recovered quickly.
- March 2020 was the most severe episode in the five-year window and the only one that triggered equity circuit breakers.

**For MNQ/MES traders:** your order sizes are tiny relative to these thresholds, so *your* execution cost changes little; what changes is how far *other* participants' orders (including hedges) move price per unit. **[PLAUSIBLE INTERPRETATION]**

### 10.3 Vol regimes and options

- Rising IV raises option prices and, via vanna, changes dealer deltas (§2.5). **[ESTABLISHED THEORY]**
- High-vol regimes are when MenthorQ's "below HVL" condition is meant to apply ("levels break more often" below HVL, per their EOD/intraday guide). **[VERIFIED FACT]** that they say so; **[UNVERIFIED]** that it is true.

---

## 11. Futures mechanics you use every day

### 11.1 Contract specifications

| Contract | Multiplier | Tick | Tick value | Source |
|---|---|---|---|---|
| ES (E-mini S&P 500) | $50 × index | 0.25 | $12.50 | [CME ES specs](https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133) **[VERIFIED FACT]** |
| MES (Micro E-mini S&P 500) | $5 × index | 0.25 | $1.25 | [CME Micro FAQ](https://www.cmegroup.com/education/frequently-asked-questions-micro-e-mini-equity-index-futures.html) **[VERIFIED FACT]** |
| NQ (E-mini Nasdaq-100) | $20 × index | 0.25 | $5.00 | [CME NQ page](https://cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html) (multiplier, tick); tick value from [CME brochure](https://www.cmegroup.com/trading/equity-index/files/emini-nasdaq-100-futures-options.pdf) **[VERIFIED FACT]** |
| MNQ (Micro E-mini Nasdaq-100) | $2 × index | 0.25 | $0.50 | [CME Micro FAQ](https://www.cmegroup.com/education/frequently-asked-questions-micro-e-mini-equity-index-futures.html) **[VERIFIED FACT]** |

Calendar-spread ticks: ES 0.05 = $2.50; MES 0.05 = $0.25; MNQ 0.05 = $0.10 (same sources). **[VERIFIED FACT]**

Other ES terms ([CME ES specs](https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133)) **[VERIFIED FACT]**:
- Globex hours: Sunday 6:00 p.m.–Friday 5:00 p.m. ET = **Sunday 5:00 p.m.–Friday 4:00 p.m. CT**, daily maintenance 5:00–6:00 p.m. ET (**4:00–5:00 p.m. CT**).
- Quarterly Mar/Jun/Sep/Dec; financially settled; trading terminates 9:30 a.m. ET (8:30 a.m. CT) on the third Friday of the contract month. (The specs page says "listed for 21 consecutive quarters"; the CME Tue/Thu options FAQ says "nine consecutive quarters and 3 additional December contract months" — the two CME pages differ.)
- Micro contracts trade the same hours and "expire against the opening index value on the third Friday of March, June, September and December", with "the same SOQ value as the corresponding E-mini" ([Micro FAQ](https://www.cmegroup.com/education/frequently-asked-questions-micro-e-mini-equity-index-futures.html)). **[VERIFIED FACT]**
- Note: the 2013 NQ brochure still shows a 3:15–3:30 p.m. CT trading halt and different hours; that is historical, superseded by the current specs. **[VERIFIED FACT]** (dated document)

**Why the micro/E-mini link matters:** MNQ/MES have no separate price discovery for settlement; they settle to the E-mini's settlement and SOQ. **[VERIFIED FACT]** Order flow in MNQ is arbitraged against NQ continuously. **[PLAUSIBLE INTERPRETATION]**

### 11.2 Fair value and basis (cost of carry)

**Maths:** **[ESTABLISHED THEORY]**
- No-arbitrage forward price for an index paying continuous dividend yield *q*: **F = S · e^((r − q)·T)**.
- Basis = *F − S*. With *r > q* (typical when rates exceed the dividend yield) futures trade *above* the index; the premium shrinks linearly-ish to zero at expiry (convergence).
- Why: you can replicate a long future by borrowing at *r* to buy the stocks (and collect dividends *q*); any gap beyond transaction costs is arbitraged by index-arbitrage desks (see D-003-03).

**CME's own carry formula** ([CME end-of-month settlement FAQ](https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html)) **[VERIFIED FACT]**:
- Used as a fallback for settlement when no trades/quotes exist: "Index price + [(Days to expiration/ 365) x Interest rate x Index price)]".
- "Interest rate" is "derived by subtracting expected dividends from a normalized interest rate curve" — i.e. *(r − q)*.
- This is the first-order (simple-interest) version of *S·e^((r−q)T)*. **[ESTABLISHED THEORY]** (Taylor expansion)

**Practical consequences:** **[PLAUSIBLE INTERPRETATION]**
1. Pre-market "futures up X points" is not the same as "the index will open up X points": part of the gap is fair value. Compare futures to *fair value*, not to the prior cash close.
2. Fair value changes when rate expectations or expected dividends change, so a hawkish surprise moves ES slightly through the carry channel as well as through valuation (valuation dominates).
3. Across the quarterly roll the next contract trades at a higher (if *r > q*) basis, which creates the price gap in unadjusted continuous charts (D-002 §10).

### 11.3 Daily settlement, fixings and final settlement

Two different end-of-day reference prices exist; do not confuse them. **[VERIFIED FACT]** for each line:

| Reference | Window | Used for | Source |
|---|---|---|---|
| **3:00 p.m. CT fixing** | VWAP 2:59:30–3:00:00 p.m. CT | Price-limit reference for next day; month-end settlement; ITM status of EOM/weekly options (ESF/NQF) | [CME price limits FAQ](https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html); [CME EOM FAQ](https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html); [ES Tue/Thu FAQ](https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html) |
| **Daily settlement** | 30-second VWAP; for E-mini Nasdaq-100, 15:14:30–15:15:00 CT | Daily mark-to-market / margin | [CME daily & final settlement](https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement); Micro FAQ gives 4:14:30–4:15:00 p.m. ET for the E-mini counterpart |
| **Final settlement (SOQ)** | Opening prints of constituents on 3rd Friday | Quarterly futures and AM options | §6.2 |

Also from the EOM FAQ: on the last business day of the month, market-on-close orders fill at prevailing prices between 3:14:30 and 3:15:00 CT and the fill "may or may not resemble the settlement price". **[VERIFIED FACT]**

### 11.4 Quarterly roll

- CME's roll-date page: "Equity products roll date is the Monday prior to the third Friday of the expiration month" ([CME roll dates](https://www.cmegroup.com/trading/equity-index/rolldates.html)). **[VERIFIED FACT]**
- Upcoming dates from that page: Dec 2026 expiration 12/18, roll 12/14; Mar 2027 3/19 & 3/15; Jun 2027 6/18 & 6/14; Sep 2027 9/17 & 9/13; Dec 2027 12/17 & 12/13. (Jun 2026 expiration was shown as 6/18 with roll 6/15.) **[VERIFIED FACT]**
- The commonly quoted "~8 days before expiration (second Thursday)" rule is the older convention widely cited by brokers and traders; CME's current page does not say it. **[UNVERIFIED]** as current CME guidance. In practice, volume and OI migrate over several days around these dates; when it actually crosses over is empirical (CME also offers a "Pace of the Roll" tool — search result only, not read). See D-003-06 §3.13 for intraday implications.

### 11.5 Price limits and circuit breakers

**E-mini S&P 500 and MES** ([CME S&P 500 price limits FAQ](https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html)) **[VERIFIED FACT]**:
- Reference: prior day's lead-month VWAP 2:59:30–3:00 p.m. CT.
- 8:30 a.m.–2:25 p.m. CT: downside-only limits at 7%, 13%, 20%. 2:25–3:00 p.m. CT: only the 20% limit.
- 3:00–4:00 p.m. CT: hard ±7% from the 3:00 p.m. reference (downside is the higher of −7% or the day's −20%).
- Overnight 5:00 p.m.–8:30 a.m. CT: hard ±7% around the 3:00 p.m. fixing.
- Dynamic circuit breaker: if a contract moves beyond ±3.5% within an hour, trading pauses for two minutes.
- Futures halt only when NYSE Rule 7.12 halts cash equities (S&P 500 down 7%, 13% or 20% from prior close): Level 1/2 before 2:25 p.m. CT -> futures halt and "resume 10 minutes after the trading halt commenced", limits expand (the cash-equity halt is 15 minutes per [Investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility); the 10- vs 15-minute gap between the two official pages is **[UNVERIFIED]** in practice); Level 3 -> trading ends for the day, resumes 5:00 p.m. CT. If futures reach a limit without a 7.12 halt, they trade within the limit and limits do not expand.

**Other US equity index futures incl. NQ/MNQ** ([CME US equity index price limits FAQ](https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html)) **[VERIFIED FACT]**:
- Same 7/13/20% structure, same overnight ±7%, same ±3.5%/one-hour/two-minute dynamic circuit breaker, which the page says is active 3:00–4:00 p.m. CT and overnight 5:00 p.m.–8:30 a.m. CT.
- This page describes a two-minute monitoring period when a 7% or 13% limit is offered before 2:25 p.m. CT, followed by a two-minute halt if the limit persists — wording that differs from the S&P page. On a coordinated 7.12 halt, S&P 500, Nasdaq-100, Dow and Russell 2000 products resume 10 minutes after the halt begins.
- On the 7% ETH limit, options on futures go to pre-open while futures are limit bid/offered and are reviewed every 10 minutes.

**What this means for you:** **[PLAUSIBLE INTERPRETATION]**
- The overnight ±7% hard limit and the ±3.5% dynamic breaker are the only "floors" during your 5:00 p.m.–8:30 a.m. CT session; a stop below a limit price cannot fill until trading resumes.
- During a coordinated halt your futures and the cash market freeze together; LULD single-stock pauses (D-003-06 §3.14) are separate and do not halt futures.

### 11.6 Globex hours and the overnight session

- Sunday 5:00 p.m. CT to Friday 4:00 p.m. CT, with a daily 4:00–5:00 p.m. CT maintenance break (ES specs). **[VERIFIED FACT]**
- The 5:00 p.m. CT reopen after the break is the start of the next trading date for settlement purposes; overnight limits run 5:00 p.m.–8:30 a.m. CT. **[VERIFIED FACT]** (limits FAQ); intraday behaviour by session is in D-003-06.
- CME options: 16% of E-mini S&P 500 options volume traded in extended hours in 2022 (weekly options page). **[VERIFIED FACT]** -> some option-hedging flow happens overnight, but most does not. **[PLAUSIBLE INTERPRETATION]**

---

## 12. Research hypotheses (testable, not edges)

Data notes reflect D-002 only: moomoo 1-minute NQ/ES/MNQ from ~2019 and QQQ/SPY from 2015; moomoo/Schwab live option-chain snapshots (moomoo covers QQQ/SPY, not SPX/NDX); no owned historical OI; MenthorQ levels cannot be stored without written permission; Databento is the only source found with historical CME NQ options (a new account, your decision).

**H5-1 — Do options-derived levels add information beyond plain price levels?** **[RESEARCH HYPOTHESIS]**
- Claim: NQ 1-minute bars show a higher rate of reversal (e.g. ≥X points against the approach within N minutes) at self-computed QQQ call/put "walls" than at matched control levels (prior-day high/low, round numbers) at the same distance from spot.
- Data: forward-collected daily QQQ chain snapshots (moomoo/Schwab, ~3:45 p.m. ET, stamped as known at T−1 close per D-002 §6) to compute your own walls with a *stated* sign convention; NQ 1m from moomoo. MenthorQ levels only with their written OK.
- Must include: a sign-flip sensitivity test (recompute walls with dealers short calls) — if results do not change, the "dealer" story is not what drives them.

**H5-2 — Gamma regime and last-30-minute momentum on NQ.** **[RESEARCH HYPOTHESIS]**
- Claim (replication of Baltussen et al. on NQ): the sign of (10:00 a.m.–2:30 p.m. CT return) predicts the 2:30–3:00 p.m. CT return more strongly on days when a self-computed QQQ net-GEX proxy is negative.
- Data: moomoo NQ 1m (2019+) for returns; forward-collected QQQ GEX proxy (history starts when you start logging, or buy ORATS history per D-002 Tier 2). Baseline: same test without the gamma split.

**H5-3 — Post-monthly-expiration volatility change.** **[RESEARCH HYPOTHESIS]**
- Claim: NQ realised intraday range in the 3 sessions after monthly OPEX differs from the 3 sessions before, more so when the expiring share of gamma (from your snapshots) was large.
- Data: moomoo NQ 1m; expiry calendar (third Fridays); your own chain snapshots. Control for scheduled macro events in the windows (D-003-01).

**H5-4 — Weekly-option exercise into futures shows up after 3:00 p.m. CT.** **[RESEARCH HYPOTHESIS]**
- Claim: NQ volume and absolute return in 3:00–3:15 p.m. CT are higher on days with a CME weekly expiry when NQ closes near a strike with large NQ-options OI than on comparable days without.
- Data: NQ 1m (moomoo); historical CME NQ options OI only via Databento (D-002). Without it, the test cannot be run. **[UNVERIFIED]** feasibility with owned data.

**H5-5 — Single-stock pinning on momentum names (Ni et al. replication, small scale).** **[RESEARCH HYPOTHESIS]**
- Claim: on monthly expiration Fridays, closes of optioned momentum stocks fall within ±0.5% of a high-OI strike more often than on non-expiration Fridays.
- Data: moomoo stock 1m/daily (2015+, survivorship caveat); strike/OI from forward chain snapshots for names you trade.

**H5-6 — Vol–liquidity: range per unit volume rises with VIX.** **[RESEARCH HYPOTHESIS]**
- Claim: the ratio of NQ 1-minute high–low range to 1-minute volume is higher when prior-day VIX close is in its top quintile.
- Data: moomoo NQ 1m; Cboe free VIX CSV (D-002 §2.2).

---

## Key takeaways

- The greeks are solid maths: gamma peaks at the money near expiry, vega shrinks near expiry, charm and vanna move dealer deltas without any price change. **[ESTABLISHED THEORY]**
- The sign of dealer re-hedging follows from the maths: long gamma leans against moves, short gamma chases them. Whether dealers are long or short is the unknown. **[ESTABLISHED THEORY]** + **[MODEL ASSUMPTION]**
- Public OI is once-daily and has no side; "dealers long calls / short puts" is an assumption used by SqueezeMetrics, Baltussen et al. and (by implication) retail GEX vendors. **[VERIFIED FACT]** / **[MODEL ASSUMPTION]**
- Peer-reviewed and working-paper evidence does link option hedging to stock volatility, expiration pinning and intraday momentum, especially in illiquid names and on estimated negative-gamma days. **[EMPIRICAL FINDING]**
- 0DTE is now the majority of SPX volume (59% in 2025), yet Cboe's 2023 SPX study found small, balanced dealer 0DTE gamma (SPX-specific; not shown for current conditions or other instruments), and an academic study finds 0DTE gamma does not propagate volatility. **[VERIFIED FACT]** + **[EMPIRICAL FINDING]**
- EOD gamma maps cannot see 0DTE positioning opened or changed during today's session (prior-day OI does include today-expiring contracts opened on earlier days); intraday maps rely on undisclosed trade-direction estimates. **[ESTABLISHED THEORY]** / **[UNVERIFIED]**
- MenthorQ's public docs define its levels in mechanism terms (gamma concentration, flip level, expected move) but publish no formulas, and contain several internal inconsistencies worth raising with them. **[VERIFIED FACT]**
- Futures: ES $50 / MES $5 / NQ $20 / MNQ $2 per point, 0.25 ticks; Globex 5:00 p.m.–4:00 p.m. CT; 3:00 p.m. CT fixing vs ~3:15 p.m. CT daily settlement vs SOQ final settlement; CME's roll date is the Monday before the third Friday. **[VERIFIED FACT]**
- Fair value = *S·e^((r−q)T)*; compare pre-market futures to fair value, not to the prior cash close. **[ESTABLISHED THEORY]**
- Any level becomes useful to you only after your own logged test beats a no-level baseline (H5-1). **[RESEARCH HYPOTHESIS]**

---

## Incomplete / research gaps

- **BIS 0DTE box:** not found in the March 2023 Quarterly Review contents I read; the March 2024 BIS VIX feature (search result) could not be read because the session's fetch budget ran out.
- **Dim, Eraker & Vilkov:** only the Oxford seminar abstract (naming Vilkov) was read; full paper, sample and co-authorship not verified.
- **Ni, Pearson & Poteshman (2005):** citation verified; findings known only through secondary descriptions.
- **OCC open-interest publication time:** OCC pages returned errors; relied on MenthorQ's statement and D-002.
- **NDX/QQQ option volumes and Nasdaq-100 specific gamma research:** not found.
- **Current quarterly-options terms for NQ:** only a 2013 CME brochure read.
- **Charm-flow and vanna-flow magnitudes:** no empirical source read.
- **Web search budget for this session ran out** before searching for a published version of Pearson, Poteshman & White and for SqueezeMetrics' own hosting of its white paper.

---

## Sources

All accessed 2026-11-29.

- [D-002-market-data-discovery.md](/mnt/project-files/research/D-002-market-data-discovery.md) — local project file; data availability, MenthorQ terms and timing, OI timing.
- https://cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html — NQ $20 multiplier, 0.25 tick.
- https://www.cmegroup.com/education/frequently-asked-questions-micro-e-mini-equity-index-futures.html — MES/MNQ multipliers, ticks, settlement, hours.
- https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/133 — ES contract specs, hours, termination.
- https://www.cmegroup.com/education/lessons/product-e-mini-s-and-p.html — ES hours and cash settlement (education).
- https://www.cmegroup.com/trading/equity-index/files/emini-nasdaq-100-futures-options.pdf — 2013 CME NQ futures/options brochure (tick value, historical terms).
- https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html — price limits and DCB for non-S&P index futures.
- https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html — ES/MES price limits, DCB, Rule 7.12 coordination.
- https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement — daily settlement VWAP, SOQ.
- https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html — month-end settlement, carry formula, 3:00 p.m. CT fixing.
- https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html — ES options expirations, exercise, ESF fixing.
- https://www.cmegroup.com/trading/equity-index/weekly-equity-index-options-on-futures.html — Mon–Fri weeklies for ES and NQ; 16% ETH volume (2022).
- https://www.cmegroup.com/education/courses/understanding-the-e-mini-nasdaq-100/monday-and-wednesday-weekly-options-on-e-mini-nasdaq-100-futures-european-style — NQ weeklies settle into futures.
- https://www.cmegroup.com/articles/2025/equity-index-options-state-of-play.html — CME equity options ADV 2020 vs 2025.
- https://www.cmegroup.com/articles/2022/volatility-spikes-vs-liquidity-a-longer-term-perspective.html — ES liquidity vs volatility spikes.
- https://www.cmegroup.com/trading/equity-index/rolldates.html — CME roll-date rule and calendar.
- https://www.cboe.com/insights/posts/the-state-of-the-options-industry-2025 — 2025 SPX 0DTE 59% share, 2.3M ADV.
- https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-record-62-share-in-august — Aug 2025 record 62.4%, retail ~53%.
- https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-61-share-on-retail-resurgence/ — May 2025 61%, retail 54%.
- https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options — Cboe 2023 0DTE market-maker gamma study.
- https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/ — SPX/SPXW trading hours and expiration cutoffs.
- https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf — SPX AM vs SPXW PM settlement, expirations, multiplier.
- https://cdn.cboe.com/api/global/us_indices/governance/SOQ-Settlement-of-Standard-AM-Settled-Index-Futures-and-Options.pdf — Cboe SOQ overview (Oct 2025).
- https://datashop.cboe.com/cboe-options-open-close-volume-summary — Open-Close data fields, coverage, history.
- https://www.optionseducation.org/news/open-interest-why-it-matters — OIC definition of OI and how it changes.
- https://www.bis.org/publ/qtrpdf/r_qt2303.htm — BIS QR March 2023 contents (no 0DTE item found).
- https://www.bis.org/publ/qtrpdf/r_qt2303a.htm — BIS QR March 2023 market article (boxes A and B, not 0DTE).
- https://www.bis.org/publ/qtrpdf/r_qt2403x.htm — BIS "What could explain the recent drop in VIX?" (search result only; not read).
- https://abarbon.com/papers/gamma-fragility — Barbon & Buraschi abstract.
- https://www.maths.ox.ac.uk/node/67396 — Vilkov 0DTE seminar abstract.
- https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html — Baltussen et al. citation.
- https://academicweb.nd.edu/~zda/intramom.pdf — Baltussen et al. author PDF (findings, assumptions).
- https://ideas.repec.org/a/eee/jfinec/v78y2005i1p49-87.html — Ni, Pearson & Poteshman citation.
- https://ou.edu/dam/price/Finance/CFS/paper/pdf/pearsonPoteshmanWhite.pdf — Pearson, Poteshman & White 2006 working paper.
- https://core.ac.uk/download/189344259.pdf — paper describing Ni et al. findings (secondary).
- https://slopeofhope.com/wp-content/uploads/2020/11/GEX-white_paper.pdf — SqueezeMetrics GEX white paper (third-party-hosted copy).
- https://menthorq.com/guide/key-levels-and-key-terms/ — MenthorQ level and greek definitions.
- https://menthorq.com/guide/gamma-levels-on-es/ — MenthorQ ES levels, data basis statement.
- https://menthorq.com/guide/cboe-market-maker-tagged-data-explained/ — MenthorQ on OI limits and Cboe Open-Close.
- https://menthorq.com/guide/how-to-use-liquidity-levels/ — MenthorQ liquidity levels, nightly computation.
- https://menthorq.com/guide/blind-spots-levels/ — MenthorQ Blind Spots description.
- https://menthorq.com/guide/the-menthor-q-score/ — MenthorQ Q-Score components.
- https://menthorq.com/guide/gamma-levels-on-futures-options/ — MenthorQ ES/NQ example levels incl. Gamma Wall 0DTE.
- https://menthorq.com/guide/menthorq-asset-coverage/ — MenthorQ update schedule.
- https://menthorq.com/guide/understanding-0dte-gamma-exposure/ — MenthorQ 0DTE and Gamma Wall description.
- https://menthorq.com/guide/gamma-levels-for-futures-trading/ — MenthorQ futures gamma levels, Gamma Wall description.
- https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/ — MenthorQ EOD vs intraday levels, HVL, timing.
- https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility — Investor.gov bulletin: market-wide circuit breaker halt length for cash equities (cited via D-003-02; added in cross-file audit, accessed 2026-11-29).

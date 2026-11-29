# D-003-09 — Analytical Frameworks (Reusable AI Templates)

**What this file covers / how to use it**

- Ten reusable, vendor-independent templates for analysing market events, one per item in brief §12. Each has the same eight parts: trigger, inputs, source rules, steps, uncertainty handling, output block, failure modes, worked example.
- Read **§0 Shared conventions** once. Every template assumes it and doesn't repeat it.
- The templates explain *how to reason*, not *how markets work*. For mechanisms, follow the cross-references to files 01–08.
- Each template is written so it can later become an AI skill: trigger = skill description, inputs + steps = skill body, output block = response format. **No skill has been created or registered.**
- Worked examples use real, cited events with first-reported figures. Anything I couldn't confirm is labelled **[UNVERIFIED]** or left out.

**Evidence-label legend** (from the D-003 rules; used inline in bold square brackets)

| Label | Meaning |
|---|---|
| **[VERIFIED FACT]** | Checked against a primary or official source I read |
| **[EMPIRICAL FINDING]** | Result of a cited study or dataset |
| **[ESTABLISHED THEORY]** | Textbook mechanism or maths |
| **[MODEL ASSUMPTION]** | An assumption a model or vendor makes (e.g. dealer sign conventions behind GEX) |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned but untested |
| **[UNVERIFIED]** | Could not confirm |
| **[RESEARCH HYPOTHESIS]** | Testable claim for Kevin to test; never an edge |

---

## Contents

- §0 Shared conventions (all templates)
- F1 Economic release interpretation
- F2 Corporate catalyst evaluation
- F3 Market direction assessment
- F4 Sudden market movement investigation
- F5 Sector rotation analysis
- F6 Intermarket confirmation
- F7 Futures key-level reaction analysis
- F8 Inverse ETF evaluation
- F9 Market narrative validation
- F10 End-of-session educational review
- Key takeaways · Incomplete / research gaps · Sources

---

## §0 Shared conventions (apply to every template)

### 0.1 Timestamps

- **Format:** `YYYY-MM-DD HH:MM CT (HH:MM ET)`, e.g. `2024-07-11 07:30 CT (08:30 ET)`.
- **DST:** CT and ET shift together, so the one-hour gap holds year-round **[ESTABLISHED THEORY]**. Write "CST/CDT" only when the season matters (e.g. for comparing with UTC).
- **Source time zones:** convert every source time to CT and keep the original in parentheses. Agency releases are stamped in ET (e.g. BLS "8:30 a.m. (ET)") **[VERIFIED FACT]**. Fed statements are stamped in ET (e.g. "2:00 p.m. EST") **[VERIFIED FACT]**. CME documents its rules in CT **[VERIFIED FACT]**.
- **Bar convention:** state whether a bar is labelled by its start or its end. D-002 measured that moomoo `time_key` is the **bar end** and TradingView `t` is the **bar start**. Mixing them shifts every reaction by one bar.
- **Unknown time:** if a source gives no time or no time zone, write `time: UNVERIFIED` and don't place the event on an intraday chain.

### 0.2 Evidence labels in outputs

- Every material conclusion in an output carries exactly one label.
- A chain of reasoning is only as strong as its weakest link. If step 2 is **[PLAUSIBLE INTERPRETATION]**, the conclusion can't be **[VERIFIED FACT]**.
- "Trading-community belief" is a description, not evidence. Write it out ("trading-community belief: …") and never give it an evidence label stronger than **[UNVERIFIED]**.

### 0.3 Source tiers (vendor-independent)

| Tier | Source class | Examples | Use for |
|---|---|---|---|
| **T1 Primary official** | Official release, filing, exchange or fund document | BLS/BEA/Census release text, Fed statement and SEP, SEC EDGAR filing with acceptance time, company IR release, exchange rule or notice, fund prospectus | What was said, the number, the official time |
| **T2 Exchange / consolidated market data** | Exchange data | Trades, bars, volume, settlement, open interest (OI), official index values | What price did |
| **T3 Expectations and models** | Survey, market-implied or vendor estimate | Economist consensus (survey), nowcasts (GDPNow, Cleveland Fed), prediction-market prices, **vendor GEX/dealer-positioning levels**, implied-probability tools | What was expected; model views. **Vendor positioning levels are always [MODEL ASSUMPTION] outputs.** |
| **T4 Secondary reporting** | News, wires, newsletters | Reuters, AP, Bloomberg summaries, CNBC | Reaction timestamps, quotes, context. Label as secondary. |
| **T5 Unconfirmed** | Social, chat, squawk, AI summaries | X posts, chat rooms, audio squawk headlines, unattributed "sources say" | Leads only. Never a basis for a conclusion until confirmed at T1/T2. |

**Rules for every template**

1. **Higher tier wins** on what was said or released. On *what price did*, T2 wins.
2. **First print vs revised:** to explain the original reaction, use the **first-reported** value (the release text or an ALFRED vintage). Revised values explain later reinterpretation only. D-002 found that one calendar's "actual" for Feb 2015 payrolls was the revised 259K, while BLS's first print was 295K **[VERIFIED FACT, per D-002]**.
3. **Conflicts:** record both values with their sources. Prefer the higher tier. If two sources at the same tier disagree, mark the field **[UNVERIFIED]** and don't use it in the causal chain.
4. **Vendor estimates:** name the vendor and say which assumption drives the number (e.g. GEX assumes customers sell calls and buy puts, with dealers on the other side; see D-002 §3.3 and D-003-05-options-and-futures-mechanics.md).

### 0.4 Data-freshness rule

- Every input carries `as_of`. The output must show the age of any input not from the current session.
- **Known-before vs known-after:** an input counts as "known before" an event only if its `as_of` is earlier than the event time. OI on day T reflects positions at the T-1 close (D-002 §10). D-002 also reports that MenthorQ's futures EOD levels publish at 11 PM ET (10 PM CT) from the prior session's options OI **[VERIFIED FACT, per D-002]**.
- **Stale = say so:** if a required input is older than the template's stated window, or its time is unknown, the template still runs. The input is marked `STALE` or `UNVERIFIED`, and the confidence label drops one step.
- **No back-filling:** never use a value published after the event to explain why the market reacted at the time of the event (look-ahead bias) **[ESTABLISHED THEORY]**.

### 0.5 Standard uncertainty block (append to every output)

```markdown
**Uncertainty**
- Weakest link: <which step, and its label>
- Not observed (inferred only): <e.g. who traded, dealer positions, order flow>
- Stale/unverified inputs: <list, or "none">
- Correlation vs causation: <what co-moved vs what is shown to cause>
- Confidence: <High | Medium | Low> because <one line>
```

Confidence is a **qualitative** label tied to evidence, not a probability:

- **High:** the chain rests on T1/T2 facts, with no unexplained contradiction.
- **Medium:** one key link is interpretation, or one signal contradicts.
- **Low:** several links are interpretation, inputs are stale, or there are major contradictions.

### 0.6 Hypotheses are never edges

- A **[RESEARCH HYPOTHESIS]** is a question for Kevin's backtesting. It is not a signal, an edge or a recommendation.
- Write it as: *"RH: <condition> → <measurable outcome> over <window>; test with <data class>; falsified if <result>."*
- Never attach a win rate, expected value or probability unless it comes from a cited study. If it does, cite the study, its sample period and its market.

### 0.7 Global refusal list (the AI must not assert)

1. That a named participant (CTAs, dealers, "funds", retail, a specific bank) **caused** a move, without T1/T2 evidence of that participant's activity. Allowed instead: "consistent with X; not observable here" (see D-003-03-market-participants.md).
2. Invented prices, levels, timestamps, consensus figures, probabilities or "typical" move sizes.
3. That a vendor level "is" support or resistance. Allowed instead: "a vendor-estimated level ([MODEL ASSUMPTION]) near which price did X".
4. A single cause for a multi-catalyst move without the attribution step (F4, step 5).
5. A forecast stated as fact. Use conditional language: "if A holds, then B is more consistent with…".
6. Anything framed as a trade instruction. The templates are research and education only.

### 0.8 Skill-conversion notes (for later; nothing created now)

- Map each template as follows: §1 → skill `description` and trigger; §2–§4 → instructions; §5 → guardrails; §6 → required output format; §7 → self-check list run before answering.
- Keep the §0 conventions as one shared reference the skills import, rather than copying them into each skill.
- Compliance carried over from D-002: a skill must not automate or scrape sources whose terms forbid it. D-002 reports that MenthorQ's terms forbid browser automation and systematic storage of its levels, and that TradingView's policies forbid building an archive through its MCP **[VERIFIED FACT, per D-002]**.

### 0.9 Where Kevin might get each input class (D-002 findings only)

| Input class | Where Kevin might get it (per D-002) |
|---|---|
| First-print economic values | ALFRED vintages; BLS archived release text |
| Exact release times | BLS/Census/BEA yearly schedules; Fed FOMC calendar |
| Consensus | TradingView calendar `forecast` (interactive checks only; its `actual` is revised); moomoo calendar `predictive`; free proxies: Kalshi, Cleveland Fed nowcast, GDPNow |
| Futures bars (NQ/ES/MNQ) | moomoo 1-minute (from ~2019, spliced/unadjusted `main`); TradingView (shallow intraday via MCP); Schwab streaming 1-minute bars (live) |
| Stock / ETF bars, incl. inverse ETFs | moomoo 1-minute (from 2015 for QQQ/SQQQ; single-stock inverse from listing); for intraday volume, prefer moomoo or Schwab (TradingView intraday drops odd lots and the closing cross) |
| Options OI / greeks (equity ETFs) | moomoo QQQ/SPY chain snapshots; Schwab chains (third-party docs) |
| Vendor positioning levels | MenthorQ (CR, PS, HVL, 1D min/max, 0DTE, GEX 1–10, etc.), viewed inside the platform only |
| Filings, catalysts | SEC EDGAR acceptance timestamps; MOMOS.ai news tracker and halt scanner (no history or export) |
| Internals | thinkorswim `$TICK`/`$ADD`; TradingView `USI:TICK` (short intraday history) |
| Vol / positioning context | Cboe VIX family CSVs; CFTC COT (TFF); FINRA daily short volume |
| Audio squawk | Listed in the brief; D-002 did not assess it. Treat as T5 until confirmed. |

---

## F1 — Economic release interpretation

### 1. Purpose and trigger

- **Purpose:** turn a scheduled macro release into a sourced causal chain: release → expectations gap → policy and growth repricing → cross-asset → NQ/ES.
- **Trigger:** a scheduled release (CPI, NFP, PCE, retail sales, ISM and others; inventory in D-003-01-macroeconomic-catalysts.md). Run a pre-release prep about 15 minutes before the release, and the analysis after it.

### 2. Required inputs

| Field | Source class |
|---|---|
| Release name, reference period, official release time | T1 official schedule |
| First-print headline and key components (e.g. core, shelter; payrolls, unemployment rate, AHE) | T1 release text |
| Revisions to prior periods published in the same release | T1 release text |
| Consensus (median) and range, with its source and as-of time | T3 survey (secondary-reported) |
| Market-implied expectations, if any (e.g. prediction-market price, rate-path pricing) | T3 market-implied |
| Nowcast, if any | T3 **model** |
| NQ/ES, 2y and 10y yields, USD, VIX: a pre-release snapshot plus the path through +60 minutes | T2 exchange data |
| Simultaneous releases or events in the same window | T1 calendar / T4 |

### 3. Source requirements and hierarchy

- Headline and components come from the **agency release text**, never from a calendar's "actual" field (that field may be revised, per D-002).
- State consensus as "survey median per <source>, as of <time>". If only secondary press reports it, label it T4.
- If two consensus figures conflict, show both and compute no "surprise" from either until one is chosen and named.
- Reaction prices come from T2. Press figures are acceptable only for closing summaries and must be labelled secondary.

### 4. Analytical steps

1. **Pre-state:** what was expected (consensus, market-implied), and what the market was positioned for, *as far as it is observable* (recent trend, yields, VIX).
2. **Surprise:** actual minus consensus for the headline **and** the components the market weights. The components can disagree with the headline. Revisions count as part of the surprise.
3. **Policy channel:** does the surprise move expected policy (front-end yields)? Hotter inflation or stronger labor → higher expected path → higher 2y **[ESTABLISHED THEORY as a direction; size is empirical]**.
4. **Growth channel:** does it change the growth outlook (long-end yields, cyclicals versus defensives)?
5. **Discount-rate vs cash-flow:** for NQ, a lower rate path tends to support long-duration growth equities. Weaker growth hurts earnings. Say which channel dominated *in the observed prices* (see D-003-04-intermarket-and-sector-rotation.md).
6. **Observed reaction:** first move, then whether it held through +15 and +60 minutes. Note any reversal.
7. **Competing explanations:** list at least two, e.g. "positioning was already short", "a different component drove it", "another release or headline in the same window", "liquidity or thin book".
8. **What would falsify this:** e.g. "If the policy channel drove the move, 2y yields should have moved in the matching direction. If 2y yields were flat while NQ moved, the policy-channel explanation is weakened."
9. **Revisions follow-up:** flag that later revisions can change the meaning of this print, but never use them to explain today's move.

### 5. Uncertainty handling

- The direction-of-surprise logic is **[ESTABLISHED THEORY]**. The *size and sign of the equity response* are regime-dependent **[EMPIRICAL FINDING / PLAUSIBLE INTERPRETATION]**. Avoid rules like "hot CPI = stocks down" (brief §4).
- Surprises move high-frequency prices immediately, and bad news can move markets more than good news. Andersen, Bollerslev, Diebold and Vega found this for FX ([NBER w8959](https://www.nber.org/papers/w8959)) **[EMPIRICAL FINDING; FX market, their sample]**. It doesn't transfer automatically to NQ.
- Co-movement in the release window is **correlation in time**. A move counts as an announcement effect only if competing events are ruled out.
- **Refuse:** "economists expected X" without naming the source; "the market priced Y%" without a cited market-implied source.

### 6. Output structure

```markdown
### <Release> <ref period> — <date> <HH:MM CT (ET)>
**Headline:** <one line: what printed vs expected, and the dominant channel>
**Numbers (first print):** <headline> vs <consensus, source> | <key component(s)> | revisions: <…>
**Causal chain:**
1. <surprise> → <policy/growth expectation change> [label]
2. <expectation change> → <yields/USD/VIX observed> [label]
3. <rates/growth> → <NQ/ES observed, +15/+60 min> [label]
**Confirming signals:** <…>
**Contradicting signals:** <…>
**Competing explanations:** <1–3>
**Invalidation:** <what price or data would break this reading>
**Revisions to watch:** <next release date / component>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Using a revised "actual" to explain the first reaction.
- Judging the headline only, while the market traded a component (core, shelter, revisions).
- Treating the first 60 seconds as the verdict. Reversals are common enough that no template should assume persistence **[PLAUSIBLE INTERPRETATION]**.
- Ignoring a second release in the same window.
- Presenting a consensus number from an unknown or unlicensed source as fact.

### 8. Worked example — CPI for October 2022 (released 2022-11-10)

- **Release:** 2022-11-10 07:30 CT (08:30 ET) ([BLS release](https://www.bls.gov/news.release/archives/cpi_11102022.htm)) **[VERIFIED FACT]**.
- **First print:** headline +0.4% m/m SA and 7.7% y/y NSA. Core +0.3% m/m and 6.3% y/y. Shelter +0.8% m/m ([BLS](https://www.bls.gov/news.release/archives/cpi_11102022.htm)) **[VERIFIED FACT]**.
- **Consensus (secondary):** economists expected 0.6% m/m and 7.9% y/y ([NBC News](https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670), T4). Core consensus was not verified here **[UNVERIFIED]**.
- **Reaction (secondary, closing):** S&P 500 +5.54%, Nasdaq Composite +7.35%. The 10-year yield fell more than 18 bp to 3.946% (NBC snapshot; the official Treasury par 10-year closed 3.82%, down 30 bp from 4.12% — [Treasury par curve, Nov 2022](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211) **[VERIFIED FACT]**). The dollar had its worst day since 2015 ([NBC News](https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670)) **[VERIFIED FACT as reported by T4]**.
- **Chain:**
  - Softer-than-expected print → lower expected policy path → yields and USD down **[PLAUSIBLE INTERPRETATION; consistent with the observed direction]**.
  - Lower discount rate → long-duration Nasdaq outperforms the S&P **[PLAUSIBLE INTERPRETATION]**.
- **Contradicting detail:** shelter was still +0.8%. A reader focused on shelter alone would have expected a weaker equity reaction.
- **Competing explanations:** pre-release positioning (not observable here), and the midterm-election aftermath in the same week **[UNVERIFIED as a driver]**.
- **Falsifier:** if 2y and 10y yields had risen while equities rallied, the rate-channel reading would fail.
- **Takeaway:** the size of the move looked large relative to a 0.2-point headline miss. The gap between surprise size and reaction size is itself a research question, not a rule. RH: *conditional on regime (e.g. inflation-dominated Fed focus), NQ's 60-minute response per unit of CPI surprise is larger than in other regimes; test with first prints and stored consensus (D-002 §7 study 1).*

---

## F2 — Corporate catalyst evaluation

### 1. Purpose and trigger

- **Purpose:** decide what a stock-specific catalyst *is*, whether it changes fundamentals or mainly sentiment, positioning or liquidity, and what would confirm or break the move.
- **Trigger:** earnings, guidance, an offering or dilution filing, FDA or trial news, M&A, a contract, a rating change, a halt, a rumor (full catalog in D-003-02-stock-catalysts.md). Also runs on a momentum scanner hit that has a news tag.

### 2. Required inputs

| Field | Source class |
|---|---|
| Primary document: press release, 8-K (item number), 10-Q/K, S-1/S-3/424B, Form 4, 13D/G, FDA letter | T1 filing / IR |
| EDGAR acceptance timestamp, or IR release time | T1 |
| Key figures: revenue, EPS, guidance range, offering size and price, warrant terms, trial endpoints | T1 |
| Analyst consensus for the guided metric | T3 vendor estimate (secondary-reported) |
| Shares outstanding, float, recent dilution history | T1 filings |
| Price, volume, halts, pre- and post-market path, relative volume versus own history | T2 |
| Sector and peer reaction; index context (NQ direction) | T2 |
| Short interest, borrow (if used) | T3/T2 (FINRA short volume is *volume*, not short interest) |

### 3. Source requirements and hierarchy

- Read the **filing or IR release itself**. A headline is T4/T5 until matched to the document.
- The time is the EDGAR acceptance time or the IR timestamp. "First headline seen" time goes in a separate field.
- Guidance versus consensus: name the consensus source. If it is secondary-reported, label it T4.
- Rumors: run F9 before anything here.

### 4. Analytical steps

1. **Classify:** fundamental (changes expected cash flows), capital structure (dilution, buyback), sentiment or rating, liquidity or positioning (squeeze, index add), or legal/regulatory.
2. **Materiality:** the size relative to the company (e.g. guidance change versus current revenue; offering versus market cap or float).
3. **Expectations gap:** reported or guided versus consensus, and versus what the price had already done into the event.
4. **Durability:** is the information recurring (guidance raise) or one-time? Does a later filing (e.g. an offering after a spike) predictably follow? Check shelf and ATM status.
5. **Tape check:** does volume confirm (relative to the stock's own history)? Do peers or suppliers move? Is the index helping or fighting?
6. **Competing explanations:** sector beta, index move, short covering (not directly observable), a peer's news, a broad risk-on day.
7. **What would falsify this:** e.g. "If the move is fundamental, peers with the same exposure should also reprice and the gap should hold above the pre-news range. A same-day S-3/424B or ATM use would undercut a squeeze reading."
8. **Follow-ups:** dated next catalysts (lockups, conference calls, PDUFA dates, warrant exercise windows).

### 5. Uncertainty handling

- Fundamental impact estimated from a filing → **[VERIFIED FACT]** for the figures, **[PLAUSIBLE INTERPRETATION]** for the valuation effect.
- Post-earnings drift exists in the academic literature, but magnitudes are sample-specific (see D-003-02-stock-catalysts.md for citations). Don't state a size here.
- **Refuse:** "institutions are buying" from price action alone; "the offering is priced in"; any catalyst "score" without a cited study (brief §5).

### 6. Output structure

```markdown
### <TICKER> — <catalyst type> — <filing/IR time CT (ET)>
**Headline:** <what the document says, in one line>
**Primary source:** <doc + item/section> | first headline seen: <time, source tier>
**Classification:** fundamental | capital structure | sentiment | liquidity | legal
**Causal chain:**
1. <fact from filing> → <change in expected cash flow / share count / risk> [label]
2. <that change> vs <consensus/prior price action> → <expectations gap> [label]
3. <gap> → <observed price/volume, peers> [label]
**Confirming:** <volume vs own history, peers, gap holds>
**Contradicting:** <dilution filings, peers flat, index fighting>
**Invalidation:** <e.g. back inside pre-news range; offering filed>
**Next dated catalysts:** <…>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Trading the headline when the filing says something different (e.g. a "contract" with no stated value).
- Missing an effective shelf or ATM that makes a follow-on offering easy.
- Confusing FINRA short-sale *volume* with short *interest*.
- Reading a halt as bullish or bearish without its halt code and reason.
- Attributing a sector-wide or index move to the company's news.

### 8. Worked example — NVIDIA Q1 FY2024 results (2023-05-24)

- **Document:** 8-K exhibit / press release dated 2023-05-24 ([SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581023000087/q1fy24pr.htm)) **[VERIFIED FACT]**.
  - Q1 revenue $7.19B. Data Center revenue was a record $4.28B.
  - **Q2 FY24 outlook: revenue of $11.00 billion** **[VERIFIED FACT]**.
- **Expectations:** analysts polled by Refinitiv had forecast $7.15B for the quarter ([Investing.com/Reuters](https://www.investing.com/news/stock-market-news/nvidia-forecasts-secondquarter-revenue-above-estimates-3090225?ampMode=1), T4) **[VERIFIED FACT as reported by T4]**.
- **Reaction:** shares rose as much as 28% after the bell to $391.50 (same T4 source). AP reported a gain of more than 24% on 2023-05-25, and Taiwan Semiconductor +3%, SK Hynix +6% and ASML +5% ([AP via NY1](https://ny1.com/nyc/all-boroughs/ap-top-news/2023/05/25/nvidia-stuns-markets-and-signals-how-artificial-intelligence-will-reshape-technology-sector)). Whether the AP figure is the close or intraday is **[UNVERIFIED]**.
- **Classification:** fundamental. The guidance itself (T1) changed expected cash flows by a margin far beyond normal guidance noise **[PLAUSIBLE INTERPRETATION]**.
- **Confirming:** suppliers and peers moved the same direction (sector repricing, not a single-name squeeze) **[PLAUSIBLE INTERPRETATION]**.
- **Competing explanations:** short covering and options hedging are possible but **not observable** from these sources. They can't be named as causes.
- **Falsifier:** a fade back toward the pre-news range, or no peer follow-through, would have pointed to a positioning-driven spike over a fundamental repricing.
- RH: *for large-cap catalysts, the gap's hold rate over 5 sessions differs between guidance-driven and beat-only events; test with EDGAR 8-K Item 2.02 timestamps + 1-minute bars.*

---

## F3 — Market direction assessment

### 1. Purpose and trigger

- **Purpose:** produce a structured, falsifiable view of the index environment (NQ/ES) for a session or an event. The output is a list of *conditions*, not a prediction.
- **Trigger:** pre-market prep, before a high-impact scheduled event (FOMC, CPI, NFP), or after a regime-relevant event that may change the backdrop.

### 2. Required inputs

| Field | Source class |
|---|---|
| Scheduled events today, with official times | T1 calendars |
| Overnight NQ/ES range, prior session high/low/close, settlement | T2 |
| 2y/10y yields, USD, VIX, crude: current versus prior close | T2 |
| Policy communication (statement, SEP, minutes, speeches) if it's an event day | T1 |
| Breadth or internals (TICK/ADD) and sector ETF relative performance | T2 |
| Equal-weight versus cap-weight, NQ versus RTY (concentration check) | T2 |
| Vendor positioning levels (optional) | **T3 [MODEL ASSUMPTION]** |
| Prior narrative (from yesterday's F10) | Kevin's own notes |

### 3. Source requirements and hierarchy

- Event content comes from T1 (e.g. the Fed statement and SEP tables, not a headline).
- Cross-asset state comes from T2, with as-of times.
- Vendor levels are context only, with their publication time (§0.4).
- If an overnight headline drives futures, it must pass F9 before it enters the assessment.

### 4. Analytical steps

1. **Backdrop:** trend state of NQ/ES on the higher timeframe, and where price sits versus the prior day's range.
2. **Rates and dollar:** are yields and the USD a headwind or a tailwind today (direction versus prior close)? See D-003-04-intermarket-and-sector-rotation.md for why the sign of the stock–bond relationship changes by regime.
3. **Volatility state:** VIX level and change. Higher vol implies wider ranges; it doesn't imply direction **[PLAUSIBLE INTERPRETATION]**.
4. **Participation:** breadth and equal-weight versus cap-weight. Is a move broad, or carried by a few mega-caps?
5. **Event map:** list the day's scheduled events in CT with what each could change.
6. **Scenarios, not forecast:** write two or three conditional scenarios ("If 2y rises after the event and NQ loses the overnight low → risk-off continuation is more consistent").
7. **Competing explanations** for the current backdrop (e.g. a rates-driven selloff versus a growth scare versus single-sector news).
8. **What would falsify each scenario:** a price, rates or breadth condition.

### 5. Uncertainty handling

- Scenario logic is **[PLAUSIBLE INTERPRETATION]** by default.
- Calendar effects (e.g. the pre-FOMC drift) are **[EMPIRICAL FINDING]** only for their sample. Lucca and Moench documented excess equity returns in the 24 hours before scheduled FOMC announcements for 1994–2011. Later NY Fed work found it persisted only at press-conference meetings through mid-2018 ([Liberty Street, 2018](https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html)). Whether it holds now is a **[RESEARCH HYPOTHESIS]**, not a bias to trade.
- **Refuse:** "the market will go up today"; any directional probability.

### 6. Output structure

```markdown
### Market direction — <date> — as of <HH:MM CT (ET)>
**Headline:** <one line: backdrop + main swing factor today>
**State:** NQ <vs prior range> | ES <…> | 2y/10y <Δ> | USD <Δ> | VIX <level/Δ> | breadth <…>
**Causal chain (current backdrop):**
1. <driver> → <rates/USD/vol effect> [label]
2. <rates/vol> → <index/sector effect observed> [label]
3. <participation> → <how broad/fragile> [label]
**Event map (CT):** <time — event — what it could change>
**Scenarios:** A: if <…> then <…> | B: if <…> then <…>
**Confirm / contradict:** <signals per scenario>
**Invalidation:** <levels/conditions>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Writing one forecast instead of conditional scenarios.
- Ignoring concentration: index up while most stocks are down.
- Treating vendor levels as the plan instead of as context.
- Carrying yesterday's narrative forward without re-checking it (F9).
- Forgetting that scheduled-event times can change (e.g. shutdown-shifted schedules, per D-002 §10).

### 8. Worked example — FOMC, 2024-12-18

- **Event:** statement at 2024-12-18 13:00 CT (14:00 ET) ([Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20241218a.htm)) **[VERIFIED FACT]**.
  - The target range was cut by 25 bp to 4¼–4½%. Beth Hammack dissented in favor of no change **[VERIFIED FACT]**.
- **SEP:** the median end-2025 funds rate was **3.9%, versus 3.4%** in September's SEP. The 2026 median was 3.4% versus 2.9%. The 2025 core PCE median was 2.5% versus 2.2% ([Fed SEP table](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20241218.htm)) **[VERIFIED FACT]**.
  - Reading: the median path implied less easing in 2025 than three months earlier **[ESTABLISHED THEORY as arithmetic on the medians]**.
- **Pre-state:** the S&P 500 had set an all-time high a couple of weeks earlier ([AP via Boston.com](https://www.boston.com/news/business/2024/12/18/us-stocks-fall-sharply-and-dow-loses-1100-points-after-the-fed-hints-at-just-2-rate-cuts-for-2025/), T4). Market-implied pricing of the cut beforehand was **[UNVERIFIED]** here.
- **Reaction (T4, close):** S&P 500 −2.9%, Nasdaq −3.6%, Dow −2.6%, Russell 2000 −4.4%. The 10-year rose to 4.50% from 4.40% (same AP source).
- **Chain:**
  - Higher dots → higher expected path → higher yields **[PLAUSIBLE INTERPRETATION; direction consistent]**.
  - → Equities down, with rate-sensitive small caps down most **[PLAUSIBLE INTERPRETATION]**.
- **Competing explanations:** the press-conference tone, and stretched positioning near records (not observable here).
- **Falsifier:** yields falling while equities fell would have pointed to a growth or positioning story instead.
- **Lesson for direction assessment:** the *decision* matched expectations. The *projection change* carried the information. A pre-event scenario list should include "SEP shifts the path", not only "cut or no cut".

---

## F4 — Sudden market movement investigation

### 1. Purpose and trigger

- **Purpose:** explain a fast, large move in NQ/ES or a stock *without guessing*. Build a timeline, list candidate causes and test each against the timing.
- **Trigger:** an unexpected range expansion, a halt, a volatility spike, a squawk or chat alert, or "why did it just do that?"

### 2. Required inputs

| Field | Source class |
|---|---|
| Exact start time of the move (first bar of acceleration) and its path | T2 bars (state start or end labelling) |
| Volume and relative volume in the move bars | T2 |
| Cross-asset moves at the same minutes (yields, USD, VIX, crude, other indices) | T2 |
| Headlines with publish times in the window, with their origin | T4/T5 (with origin traced) |
| Official statements or documents matching any headline | T1 |
| Scheduled items in the window (auctions, data, speeches, expiries, index events) | T1 calendars |
| Exchange notices (halts, circuit breakers, limit states) | T1 exchange |

### 3. Source requirements and hierarchy

- Move time comes from T2. Headline times come from the publisher's timestamp. A screenshot or chat time is T5.
- A cause must have **an official or primary confirmation** to be labelled better than **[PLAUSIBLE INTERPRETATION]**.
- If the move **precedes** the earliest headline, say so. Then the headline cannot be the trigger (it may have been written to explain the move).

### 4. Analytical steps

1. **Timeline first:** move start, peak, the reversal if any. Then every headline, release and notice in ±15 minutes, in CT (ET).
2. **Sequence test:** for each candidate cause, did it occur *before* the move began? Drop causes that came after.
3. **Cross-asset fingerprint:** which assets moved together? A rates-led move, a USD-led move, an equity-only move and a single-sector move each point to different families of cause (see D-003-04-intermarket-and-sector-rotation.md).
4. **Mechanical candidates:** circuit breakers or limit states, expirations, auctions, index events, closing or opening crosses (see D-003-06-intraday-market-behavior.md and D-003-05-options-and-futures-mechanics.md). Check exchange notices.
5. **Attribution:** with more than one candidate, rank them by timing fit and source tier. State which are untestable with the data at hand.
6. **Competing explanations:** at least two, including "no identifiable cause (liquidity or order-flow event)".
7. **What would falsify this:** e.g. "If the headline is the cause, the move should start within the minute after publication, and the related assets should move. A move starting earlier falsifies headline-as-trigger."
8. **Persistence check:** did it hold, retrace or extend? Information shocks and liquidity shocks can look the same at first **[PLAUSIBLE INTERPRETATION]**.

### 5. Uncertainty handling

- Participant attribution ("CTAs sold", "dealers hedged", "short covering") is **always inference** unless a T1/T2 dataset shows that activity. Use "consistent with; not observed".
- "No cause identified" is a valid, honest output.
- Co-timing is correlation. A cause needs sequence, mechanism and confirmation.

### 6. Output structure

```markdown
### Sudden move — <instrument> — <start HH:MM CT (ET)> → <end>
**Headline:** <one line: what moved, how fast, leading candidate (label)>
**Timeline (CT/ET):** <t0 move start> | <t headline 1, tier> | <t official confirm> | <t peak/reversal>
**Cross-asset fingerprint:** <yields/USD/VIX/other at same minutes>
**Causal chain (leading candidate):**
1. <event, tier, time> → <expectation change> [label]
2. <expectation change> → <cross-asset move> [label]
3. <cross-asset> → <instrument move> [label]
**Alternatives ranked:** <cand 2 (why weaker)> | <cand 3> | <no identifiable cause>
**Confirm / contradict:** <…>
**Invalidation:** <…>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Accepting the first headline that "fits" without checking that it came first.
- Naming a participant as the cause.
- Missing a mechanical event (halt, auction, expiry, index rebalance).
- Using closing figures to explain an intraday spike.
- Not separating the **trigger** (what started it) from the **amplifier** (what made it big). The amplifier is usually unobservable.

### 8. Worked example — tariff pause, 2025-04-09

- **Pre-state (T4):** the 10-year yield had approached 4.50% that morning, from 4.01% at the end of the prior week. Trump said the bond market was "getting a little queasy" ([PBS/AP](https://www.pbs.org/newshour/economy/u-s-stocks-shoot-to-historic-gains-after-trump-pauses-most-of-his-tariffs)). Broad tariffs had been announced on 2025-04-02 ([PolitiFact](https://www.politifact.com/factchecks/2025/apr/08/tweets/trump-hassett-tariff-pause-stock-market-rally-x/)).
- **Trigger:** the president announced a pause of most reciprocal tariff increases on social media during the session, while raising tariffs on China to 125% ([PBS/AP](https://www.pbs.org/newshour/economy/u-s-stocks-shoot-to-historic-gains-after-trump-pauses-most-of-his-tariffs)). The **exact post time is [UNVERIFIED]** here. None of the sources I read gave it, so the intraday sequence test is incomplete.
- **Reaction (T4, close):** S&P 500 +9.5%, Nasdaq +12.2%, Dow +7.9%. The 10-year fell to 4.34% after the pause and a Treasury auction (same source).
- **Chain:**
  - Policy reversal (primary statement) → lower expected tariff drag → equities up **[PLAUSIBLE INTERPRETATION]**.
- **Attribution difficulty:** the auction and the pause both fell on the same afternoon, so the yield move can't be assigned to one of them without minute-level timestamps **[UNVERIFIED split]**.
- **Amplifiers** (short covering, re-leveraging by systematic funds): **not observable** in these sources. They must not be named as causes.
- **Falsifier:** if equities had begun rallying before the post, the post could not be the trigger.
- RH: *after policy-reversal headlines confirmed at T1, the share of the day's range made in the first 30 minutes after the headline differs from unconfirmed-headline spikes; test with 1-minute bars and headline times.*

---

## F5 — Sector rotation analysis

### 1. Purpose and trigger

- **Purpose:** find out whether index behavior is being driven by money moving *between* groups (growth↔value, large↔small, cyclical↔defensive), and what that implies for reading NQ versus ES versus single stocks.
- **Trigger:** NQ and ES diverge, or RTY diverges from NQ; the index is flat while sectors move sharply; a macro release lands on a rate-sensitive group; month-end or quarter-end.

### 2. Required inputs

| Field | Source class |
|---|---|
| Sector ETF returns (e.g. the SPDR set), same window | T2 |
| Index pairs: NQ vs ES vs RTY; cap-weight vs equal-weight | T2 |
| Style pairs: growth vs value; mega-cap vs rest | T2 |
| Breadth: advancers/decliners, up/down volume | T2 |
| Rates and USD in the same window | T2 |
| The event or catalyst in the window | T1/T4 |
| Calendar flags: month-end, quarter-end, index rebalance, expiry | T1 |

### 3. Source requirements and hierarchy

- Relative performance comes from **one consistent price source and window** for all legs, with the same session definition and adjustment.
- Use index-provider or fund documents (T1) for constituent and weighting claims.
- "Rotation" is a **description of relative returns**. Labelling it as a *flow* needs flow data (fund flows, creations and redemptions), which is T1/T3 and often delayed.

### 4. Analytical steps

1. **Measure:** a relative-return table for the window, with the leaders and laggards.
2. **Pattern:** which pairs diverged (e.g. RTY up, NQ down)?
3. **Driver hypothesis:** rates (duration), growth expectations, a sector catalyst, positioning unwind, or calendar.
4. **Rates check:** did yields move in the direction that would favor the winners? (Small caps and rate-sensitive groups versus long-duration growth; mechanism in D-003-04-intermarket-and-sector-rotation.md.)
5. **Breadth check:** an index down with breadth up suggests concentration, not broad selling **[PLAUSIBLE INTERPRETATION]**.
6. **Persistence:** one day or multi-day? One-day rotations often get described as "regime change" too early **[PLAUSIBLE INTERPRETATION]**.
7. **Competing explanations:** mechanical (month-end, rebalance), single-stock news in heavy-weight names, de-grossing of crowded trades (not directly observable).
8. **What would falsify this:** e.g. "If rates drove the rotation, reversing yields should reverse the relative performance. If the winners keep winning while yields rise, the rates explanation fails."
9. **Implication for Kevin's instruments:** how the rotation changes the meaning of the NQ move, e.g. NQ weakness under a broad rally is a different signal from broad weakness.

### 5. Uncertainty handling

- Relative returns are **[VERIFIED FACT]** (if T2). The driver is **[PLAUSIBLE INTERPRETATION]** unless flow data confirm it.
- Historical correlations between sectors and rates aren't permanent. They change by regime (see D-003-04-intermarket-and-sector-rotation.md).
- **Refuse:** "money rotated from X into Y" stated as a flow fact without flow data. Write "relative performance consistent with rotation".

### 6. Output structure

```markdown
### Rotation check — <window CT (ET)>
**Headline:** <one line: who led, who lagged, likely driver (label)>
**Relative returns:** <table or 1-line: RTY/NQ/ES/EW/sectors>
**Breadth:** <…>
**Causal chain:**
1. <catalyst> → <rates/growth expectation> [label]
2. <rates/growth> → <relative winners/losers> [label]
3. <relative move> → <what it means for NQ/ES reading> [label]
**Confirm / contradict:** <rates direction, breadth, persistence>
**Mechanical flags:** <month-end/rebalance/expiry or none>
**Invalidation:** <…>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Comparing returns from different sessions or adjustments.
- Calling a one-day move a regime shift.
- Ignoring that a few mega-caps dominate NQ (concentration), so "NQ down" can mean "five stocks down".
- Treating rotation as a confirmed *flow* without flow data.

### 8. Worked example — CPI for June 2024 (released 2024-07-11)

- **Release:** 2024-07-11 07:30 CT (08:30 ET) ([BLS](https://www.bls.gov/news.release/archives/cpi_07112024.htm)) **[VERIFIED FACT]**.
  - Headline −0.1% m/m SA, +3.0% y/y. Core +0.1% m/m, +3.3% y/y. Shelter +0.2% m/m **[VERIFIED FACT]**.
- **Reaction (T4, close):** Russell 2000 +3.6%. Nasdaq Composite −2.0%. S&P 500 −0.9%. Dow +0.1% ([AP via ABC News](https://abcnews.go.com/Business/wireStory/major-us-stock-indexes-fared-thursday-7112024-111860377)).
- **Pattern:** large divergence between small caps and cap-weighted tech on a soft inflation print.
- **Chain:**
  - Soft CPI → higher expected odds of rate cuts → rate-sensitive small caps up **[PLAUSIBLE INTERPRETATION]**.
  - Simultaneous selling in mega-cap tech → NQ down despite a "good" macro print **[VERIFIED FACT for the returns; driver PLAUSIBLE INTERPRETATION]**.
- **What this teaches:** an NQ trader reading only NQ would have seen a "bad" day on "good" news. The rotation check shows the market was not uniformly risk-off.
- **Competing explanations:** de-grossing of crowded mega-cap positions (not observable here); a pre-existing extreme in relative performance **[UNVERIFIED]**.
- **Falsifier:** if yields had risen, the rate-cut explanation for small-cap strength would fail.
- RH: *on days with a negative CPI surprise, RTY minus NQ return over the session is more positive than on other days; test with first-print CPI, stored consensus and index ETF bars (D-002 §7 study 6).*

---

## F6 — Intermarket confirmation

### 1. Purpose and trigger

- **Purpose:** test whether a move in NQ/ES is *confirmed* by the assets that should move with it under the proposed narrative, or contradicted by them.
- **Trigger:** any narrative claim ("this is a growth scare", "inflation trade", "risk-on"), a major index move, or a contradiction between yields and equities.

### 2. Required inputs

| Field | Source class |
|---|---|
| NQ/ES, RTY | T2 |
| 2y and 10y Treasury yields; curve (10y–2y); real yields if available | T2 / T1 (Treasury) |
| USD index; key FX pairs (e.g. USD/JPY for carry stress) | T2 |
| VIX (and term structure if available) | T2 (Cboe) |
| Crude, gold | T2 |
| Credit proxy (high-yield spread or credit ETFs) | T1/T2 (FRED series are daily) |
| Sector leadership (defensives vs cyclicals) | T2 |
| Narrative being tested, with its source | T4/T5 |

### 3. Source requirements and hierarchy

- Every asset uses the same window and time zone. Daily series (e.g. FRED credit spreads) can't confirm an intraday move.
- Name the session for each (Treasury cash versus futures; FX trades around the clock).
- The narrative's source tier sets the starting bar for the burden of proof.

### 4. Analytical steps

1. **State the narrative** as a testable claim.
2. **Write the expected fingerprint** *before* looking at the data (directions only), e.g. growth scare → yields ↓ (front end most), equities ↓, VIX ↑, defensives > cyclicals, USD/JPY ↓ if carry unwinds **[PLAUSIBLE INTERPRETATION; mechanisms in D-003-04-intermarket-and-sector-rotation.md]**.
3. **Observe** each asset's direction and timing.
4. **Score agreement qualitatively:** confirms / neutral / contradicts for each leg. Don't add up the legs into a number.
5. **Competing narratives:** write the fingerprint of at least one alternative (e.g. "inflation scare" → yields ↑, equities ↓) and compare.
6. **What would falsify this:** the leg whose contradiction would break the narrative most (usually rates for macro narratives).
7. **Regime note:** say whether the stock–bond relationship in the recent period is positive or negative. The same yield move means different things in different regimes.

### 5. Uncertainty handling

- Fingerprints are **[PLAUSIBLE INTERPRETATION]** built on **[ESTABLISHED THEORY]** links (e.g. bond price–yield inverse).
- Agreement across assets **raises consistency, not causation**. Several assets can respond to one common driver.
- **Refuse:** "confirmed" when a key leg contradicts; correlations quoted without a cited window and source.

### 6. Output structure

```markdown
### Intermarket check — narrative: "<…>" — <window CT (ET)>
**Headline:** <confirmed / mixed / contradicted, and the deciding leg>
**Expected vs observed:**
| Leg | Expected | Observed | Verdict |
|---|---|---|---|
| 2y / 10y | | | |
| USD / USDJPY | | | |
| VIX | | | |
| Defensives vs cyclicals | | | |
**Causal chain (if confirmed):** 1 → 2 → 3 [labels]
**Best alternative narrative:** <fingerprint fit>
**Invalidation:** <leg + condition>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Writing the fingerprint *after* seeing the data (fitting the story).
- Mixing daily and intraday series.
- Assuming the stock–bond sign is fixed.
- Ignoring FX when the story involves carry or a foreign central bank.
- Counting legs that respond to the same driver as independent confirmations.

### 8. Worked example — July 2024 employment report (released 2024-08-02)

- **Release:** 2024-08-02 07:30 CT (08:30 ET) ([BLS](https://www.bls.gov/news.release/archives/empsit_08022024.pdf)) **[VERIFIED FACT]**.
  - Payrolls +114,000. Unemployment rate 4.3%. AHE +0.2% m/m, +3.6% y/y.
  - May revised to +216,000 and June to +179,000 (−27,000).
  - BLS stated that Hurricane Beryl "had no discernible effect" **[VERIFIED FACT]**.
- **Consensus (T4):** 175,000 ([PBS](https://www.pbs.org/newshour/economy/u-s-hiring-slows-with-just-114000-jobs-added-in-july-unemployment-rate-hits-4-3-percent)).
- **Narrative tested:** "growth scare" (weak labor → recession fear), versus "bad news is good news" (weak labor → cuts → equities up).
- **Observed (T4, Bloomberg wrap reprinted; intraday at time of writing):**
  - 10-year −14 bp to 3.83%. The 2-year at its lowest since May 2023 (size not stated).
  - Yen +1.5% to 147.11 per dollar. VIX approaching 30 ([Daily Maverick/Bloomberg](https://www.dailymaverick.co.za/article/2024-08-02-sp-500-is-set-for-worst-jobs-day-in-two-years-markets-wrap/)).
  - Nasdaq −2.4%, entering correction ([FOX 13/AP-style report](https://www.fox13seattle.com/news/dow-sp-500-nasdaq-drop-august-2)).
- **Verdict:**
  - Yields ↓, equities ↓, VIX ↑, yen ↑ fit the growth-scare fingerprint. They contradict "bad news is good news" **[PLAUSIBLE INTERPRETATION]**.
  - The yen leg is consistent with carry-trade stress, but carry positions are **not observable** here.
- **Attribution difficulty:** large-cap earnings were also in the window (a search result headline cites Amazon and Intel, [Kitco](https://www.kitco.com/news/off-the-wire/2024-08-02/nasdaq-pace-confirm-correction-after-weak-jobs-report-amazon-intel), search result only). Their share of the move is **[UNVERIFIED]**. The unemployment rise was widely linked to the Sahm rule (T4). That's an indicator *trigger*, not a mechanism.
- **Falsifier:** rising 2y yields alongside falling equities would have pointed to an inflation or policy story instead.

---

## F7 — Futures key-level reaction analysis

### 1. Purpose and trigger

- **Purpose:** evaluate *how* NQ/ES behaved at a level (hold, break, break-and-reclaim, overshoot). Separate the level's **origin** (exchange-defined, price-derived or model-derived) from any claim that the level *caused* the behavior.
- **Trigger:** price approaches or interacts with a pre-defined level (prior high/low/close, overnight range, opening range, VWAP, round number, settlement, vendor positioning level, exchange price limit).

### 2. Required inputs

| Field | Source class |
|---|---|
| Level value, its type and origin | Exchange rule (T1), own calculation from T2, or **vendor estimate (T3, [MODEL ASSUMPTION])** |
| Level `as_of`: when it was known (e.g. computed from T-1 OI; published 11 PM ET per D-002 for MenthorQ futures EOD levels) | T1/T3 |
| Contract (front month, roll status), bar labelling, session (RTH/ETH) | T2 |
| Price path ±N bars around the touch; volume; the high/low beyond the level | T2 |
| Concurrent events (releases, headlines) | T1/T4 |
| Cross-asset and breadth during the touch | T2 |
| For vendor levels: vendor documentation of the concept | T1 vendor doc (methodology often undisclosed) |

### 3. Source requirements and hierarchy

- **Exchange-defined levels** (price limits, circuit-breaker thresholds) are **[VERIFIED FACT]** from the exchange rule, and they force behavior (halts, limit states).
- **Price-derived levels** (prior high/low, VWAP) are **[VERIFIED FACT]** as numbers. Any "reaction tendency" at them is **[RESEARCH HYPOTHESIS]** until tested.
- **Model-derived levels** (GEX, call resistance, put support, HVL) are **[MODEL ASSUMPTION]** outputs. Different vendors' levels aren't interchangeable (D-002 §3.3; see D-003-05-options-and-futures-mechanics.md).
- Continuous-contract levels must state the roll and adjustment method (D-002 §10).

### 4. Analytical steps

1. **Define the level:** value, type, origin, `as_of`, and whether it was known *before* the touch.
2. **Define "reaction" before looking:** e.g. hold = no close beyond the level within K bars; break = a close beyond it plus follow-through. Kevin sets K. Don't invent "standard" values.
3. **Describe what happened** in those terms, with timestamps.
4. **Context:** a concurrent event, the session (overnight thin liquidity versus RTH), trend, breadth, rates.
5. **Competing explanations:** the level coincided with another level (confluence makes attribution impossible); an event drove the move; normal noise around any price.
6. **What would falsify the level mattering:** e.g. "If the behavior at this level type is no different from behavior at randomly chosen levels in the same volatility regime, the level adds nothing." This is the base-rate test.
7. **Log it** for later study. One reaction is an anecdote.

### 5. Uncertainty handling

- A single touch never validates a level type. The output must say "anecdote, n=1".
- For model levels, the hedging mechanism is **[ESTABLISHED THEORY]** in definition (delta hedging), but the *sign and size* of dealer positioning is **[MODEL ASSUMPTION]**. Trade direction is mostly unobservable in public data (D-002 §3.3).
- **Refuse:** "price bounced because dealers defended the level"; "this level holds X% of the time" without a cited, replicable test (vendor-reported stats count as vendor claims, labelled as such).

### 6. Output structure

```markdown
### Level reaction — <NQ/ES contract> — <level type> <value> — <touch time CT (ET)>
**Headline:** <one line: hold/break/reclaim, context, n=1>
**Level origin:** exchange-defined | price-derived | model-derived [label] | known since <as_of>
**Reaction (pre-defined rule):** <rule> → <outcome, timestamps>
**Causal chain (if any):**
1. <context/event> → <order-flow condition, observed or inferred> [label]
2. <condition> → <behaviour at level> [label]
3. <behaviour> → <follow-through> [label]
**Confluence/other drivers:** <…>
**Invalidation:** <…>
**Logged for study:** <yes + fields>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Choosing the level *after* the reaction (hindsight levels).
- Mixing a back-adjusted continuous chart with unadjusted levels.
- Treating a vendor's level as if its methodology were known.
- Ignoring the base rate: price "reacts" near many arbitrary levels.
- Using a level computed from data that wasn't available yet (OI timing).

### 8. Worked example — exchange-defined level: market-wide circuit breaker, 2020-03-09

- **Level definition (T1):** Level 1 is a 7% fall in the S&P 500 from the prior close. Before 2:25 p.m. CT (3:25 p.m. ET) it halts trading for 15 minutes ([Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers)) **[VERIFIED FACT]**.
  - Under CME's current FAQ, an NYSE Rule 7.12 halt also pauses US equity index futures, which resume 10 minutes after the halt begins with limits widened to the next level ([CME](https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html)) **[VERIFIED FACT, current rules]**. Whether the 2020 futures procedure was identical is **[UNVERIFIED]**.
  - The overnight futures limit at the time was ±5%. CME raised it to ±7% effective 2020-10-11 ([CME submission 20-392](https://www.cmegroup.com/market-regulation/rule-filings/2020/9/20-392_1.pdf)) **[VERIFIED FACT]**.
- **Pre-state (T4):** OPEC–Russia talks had collapsed, Saudi Arabia announced discounts and a production increase, and oil fell about 25% that Monday ([NPR](https://www.npr.org/2020/03/09/813619387/dow-dives-1-900-points-nyse-halts-trading-as-stock-indexes-plummet)).
- **Touch:** the S&P 500 hit −7% within minutes of the open. CNBC reports the breaker tripped at 9:33 a.m. ET (8:33 CT) ([CNBC](https://www.cnbc.com/2020/03/09/circuit-breakers-triggered-for-the-first-time-in-20-years-pass-a-crucial-test.html)) **[VERIFIED FACT as reported by T4]**.
- **Reaction:** stocks "rallied modestly" after reopening (CNBC; its reopen time didn't match a 15-minute halt in my read, so it is **[UNVERIFIED]**). The S&P closed −7.6% (NPR). Level 2 (13%) was not reached.
- **Lesson:** an exchange-defined level *guarantees* a mechanical event (a halt) **[VERIFIED FACT]**. It doesn't guarantee direction afterwards. Model-derived levels lack even the mechanical guarantee.
- RH: *after a Level 1 halt, the post-reopen 30-minute return is not reliably positive; n is tiny (2020 had several halts), so this is descriptive only.*

---

## F8 — Inverse ETF evaluation

### 1. Purpose and trigger

- **Purpose:** keep two questions apart: (a) **is the bearish thesis on the underlying sound?** and (b) **is this inverse product a suitable way to express it, for this holding period?**
- **Trigger:** before using any single-stock, sector or index inverse ETF (or ETN), or when the ETF's result differs from "−1× (or −2×) the stock's move".

### 2. Required inputs

| Field | Source class |
|---|---|
| Thesis on the underlying (run F2/F3 first) | Own analysis |
| Fund objective: multiple, **daily** reset, benchmark | T1 prospectus / summary prospectus |
| Holdings and derivative types (swaps, options), counterparties | T1 fund holdings page / SAI |
| Expense ratio; termination, acceleration or early-closure provisions; ETN issuer credit risk | T1 prospectus / pricing supplement |
| Underlying and ETF bars (same session, same labelling); NAV / indicative value | T2 / T1 fund |
| Spread, volume, premium/discount to NAV | T2 |
| Planned holding period, overnight exposure, upcoming catalysts (earnings, ex-div) | Own plan / T1 calendars |
| Realised volatility of the underlying | T2-derived |

### 3. Source requirements and hierarchy

- The fund's objective and risks come **only** from the prospectus or the issuer's official pages (T1). Not from marketing or forums.
- NAV comes from the issuer. Price comes from the exchange. Note any gap between them.
- Regulator guidance is T1 context: the SEC's investor bulletin (updated 2023-08-29) says most leveraged and inverse ETFs reset daily, are "generally not suitable for buy-and-hold investors", and that single-stock versions remove diversification ([Investor.gov](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/sec)) **[VERIFIED FACT]**.

### 4. Analytical steps

1. **Thesis check (separate):** what must happen to the underlying, by when, and what invalidates it.
2. **Product match:** for a single session, a daily-reset fund targets its multiple of that day's return **[VERIFIED FACT per prospectus objective]**. Over several days, the path matters: compounding produces divergence, larger in volatile, choppy markets **[ESTABLISHED THEORY]**. Mechanics are in D-003-07-inverse-etf-mechanics.md.
3. **Holding-period fit:** intraday versus overnight versus multi-day. Overnight adds gap risk in the underlying, magnified by the multiple.
4. **Microstructure:** spread and liquidity versus the underlying. Premium or discount to NAV.
5. **Product-specific risks:** termination or acceleration triggers, swap counterparty, ETN credit risk, fund closure history.
6. **Competing expressions:** are there other instruments, or simply no position?
7. **What would falsify suitability:** e.g. "If the expected holding period spans high-volatility sessions with no clear trend, path drag can erase gains even if the thesis is directionally right."

### 5. Uncertainty handling

- The compounding maths is **[ESTABLISHED THEORY]**. The size of drag over a future period depends on unknown future volatility and can't be stated as a number.
- Never present the inverse ETF's past return as evidence for the thesis.
- **Refuse:** "inverse ETF = short the stock"; "it will return −X% if the stock rises Y% over a week" (path-dependent).

### 6. Output structure

```markdown
### Inverse ETF check — <ETF> on <underlying> — <date>
**Headline:** <thesis status | product suitability for planned hold>
**Thesis (underlying):** <1 line + invalidation>
**Product facts (prospectus):** objective <−1×/−2× daily> | instruments <swaps/…> | special terms <termination/ETN credit/none found>
**Causal chain:**
1. <underlying move expected> → <ETF daily target> [label]
2. <holding period + volatility> → <compounding divergence risk> [label]
3. <spread/overnight gap> → <execution/gap risk> [label]
**Fit:** intraday ok? | overnight? | multi-day?
**Red flags:** <…>
**Invalidation (thesis) / Unsuitability (product):** <…>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Judging the product by the thesis (or the thesis by the product's P&L).
- Holding a daily-reset product for weeks without accounting for path.
- Skipping the prospectus's termination or early-closure clauses.
- Ignoring that an ETN is an unsecured note with issuer risk, while an ETF holds assets or derivatives.
- Using survivorship-biased data: delisted inverse products are missing from some histories (D-002 §5).

### 8. Worked example — product terms ended a position: XIV, February 2018

- **Note:** XIV was an inverse-*volatility* exchange-traded **note**, not a single-stock inverse ETF. It is used because its documented terms show the "product vs thesis" split clearly.
- **Event:**
  - XIV's intraday indicative value fell to 20% or less of the prior day's value, a decline of at least 80%. That met the issuer's "acceleration event" condition, and Credit Suisse planned an irrevocable call ([ETF.com](https://www.etf.com/sections/news/vix-etns-closure-accelerated), T4 summarising the issuer).
  - Nasdaq's notice: trading halts after the close on 2018-02-15. Holders receive cash equal to the 2018-02-15 closing indicative value, paid 2018-02-21 ([Nasdaq Trader notice ETA2018-13](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13)) **[VERIFIED FACT, T1 exchange]**.
- **Source conflict:** ETF.com reported a last trading day of Feb 20. The exchange notice (T1) wins → Feb 15.
- **Split:**
  - A short-volatility *thesis* might later have been right as volatility normalised.
  - The *product* terminated at the post-spike value, so no recovery was possible **[VERIFIED FACT for the termination terms; recovery claim is PLAUSIBLE INTERPRETATION]**.
- **Transfer to single-stock inverse ETFs:**
  - Read each fund's prospectus for daily reset, termination or liquidation provisions and swap structure.
  - Expect larger single-name gaps, because there is no diversification (SEC bulletin above).

---

## F9 — Market narrative validation

### 1. Purpose and trigger

- **Purpose:** test a story circulating in media, squawk, chat or social ("market is up because X") before it shapes a trade or an analysis.
- **Trigger:** any causal claim heard or read; a headline that hits during a move; "everyone is saying…"; a narrative carried over from prior days.

### 2. Required inputs

| Field | Source class |
|---|---|
| Exact claim, its first source, publish time, and the chain of reposts | T4/T5 |
| The primary source the claim refers to (transcript, filing, statement, data) | T1 |
| Official confirmation or denial, with time | T1 |
| Price path in the window (start of move versus claim time) | T2 |
| Cross-asset fingerprint expected under the claim | Analysis (F6) |
| Prior record of the source (has it been wrong before?) | Own log |

### 3. Source requirements and hierarchy

- A narrative is **[UNVERIFIED]** until its **primary source** confirms the claimed fact.
- An outlet repeating a claim doesn't raise its tier. Trace it back to the origin.
- An official denial (T1) outranks any number of reposts.

### 4. Analytical steps

1. **Write the claim precisely:** who said what, and what it implies.
2. **Trace provenance:** the first appearance, then each hop. Note who added words.
3. **Go to the primary:** does the transcript, filing or statement actually say it?
4. **Timing test:** did prices move before the claim appeared? If so, the claim may be an explanation written after the move.
5. **Fingerprint test (F6):** do related assets move as the claim implies?
6. **Competing explanations:** another catalyst in the window; a liquidity event; positioning.
7. **What would falsify this:** an official denial, a primary source that contradicts it, or a timing mismatch.
8. **Status:** confirmed / partly confirmed / unconfirmed / false. Re-check at a set time if unconfirmed.

### 5. Uncertainty handling

- Until step 3 passes, every conclusion that depends on the claim carries **[UNVERIFIED]**.
- Price reacting to a story is evidence that *the market believed it for a while*. It isn't evidence that the story is true.
- **Refuse:** to repeat an unverified claim as fact; to "explain" a move with a narrative that fails the timing test.

### 6. Output structure

```markdown
### Narrative check — "<claim>" — <first seen HH:MM CT (ET)>
**Headline:** <status: confirmed/partly/unconfirmed/false> — <why in one line>
**Provenance:** <origin (tier, time)> → <hop 2> → <hop 3>
**Primary source says:** <quote/summary, link, time>
**Official confirm/deny:** <time, source>
**Timing:** move start <t> vs claim <t> → <before/after>
**Causal chain (only if confirmed):** 1 → 2 → 3 [labels]
**Fingerprint fit:** <F6 result>
**Invalidation / re-check at:** <time or trigger>
<Uncertainty block §0.5>
**Open questions:** <1–3>
```

### 7. Common failure modes

- Treating a well-followed account as a primary source.
- Accepting a TV chyron or squawk line as confirmation.
- Forgetting that the narrative can still drive price while false. Separate "is it true?" from "is the market trading it?".
- Not re-checking: a narrative that was right yesterday can be stale today.

### 8. Worked example — false "90-day tariff pause" report, 2025-04-07

- **Primary source:** on Fox & Friends around 8:30 a.m. ET (7:30 CT), NEC Director Kevin Hassett gave a noncommittal answer when asked about a 90-day pause ("the president is going to decide what the president's going to decide") ([PolitiFact](https://www.politifact.com/factchecks/2025/apr/08/tweets/trump-hassett-tariff-pause-stock-market-rally-x/)) **[VERIFIED FACT as reported by a fact-checker, T4]**.
- **Timeline per PolitiFact** (times given without a zone, presumably ET; zone **[UNVERIFIED]**):
  - 10:09: markets begin climbing.
  - 10:11: a small X account posts the distorted claim.
  - About 10:13: a large aggregator account reposts it.
  - CNBC repeats it on air. Reuters later withdrew a story based on it.
  - 10:33: the White House press secretary calls it "fake news".
  - 10:38: the White House rapid-response account calls it wrong.
- **Tests:**
  - Primary source didn't say it → **false**.
  - Timing: the move began *before* the first known post (10:09 vs 10:11), so the post's role as trigger is itself unclear **[PLAUSIBLE INTERPRETATION]**.
  - The official denial came about 20–30 minutes later.
- **Market effect:** reported as a multi-trillion-dollar swing in headlines that PolitiFact cites. No index figures were verified here **[UNVERIFIED magnitude]**.
- **Lesson:** "the market moved on it" ≠ "it was true". The true policy pause came two days later (F4), and it was confirmed at T1.

---

## F10 — End-of-session educational review

### 1. Purpose and trigger

- **Purpose:** a short daily debrief that turns the session into learning. What happened, why (with labels), what Kevin expected versus what occurred, and one question to test. Fits a 10–20 minute slot (see D-003-10-education-curriculum.md).
- **Trigger:** after the RTH close (15:00 CT / 16:00 ET for stocks; 15:00 CT is also the CME equity-index fixing reference time per the CME FAQ), or after Kevin's last trade.

### 2. Required inputs

| Field | Source class |
|---|---|
| Session OHLC and range for NQ/ES (and RTY), settlement | T2 |
| Sector and style leaders/laggards; breadth | T2 |
| Yields, USD, VIX, crude, closing changes | T2 |
| Catalysts that hit today (releases, filings, headlines), with times | T1/T4 |
| Morning F3 assessment and any F1/F2/F4–F9 outputs from today | Own notes |
| Kevin's trades and planned versus actual reasons (optional, his own data) | Own log |
| Vendor levels used today (optional) | T3 [MODEL ASSUMPTION] |

### 3. Source requirements and hierarchy

- Closing values come from T2 or official closes. Press figures are acceptable, labelled T4.
- Each "why" statement links to the template output that produced it (e.g. "see F1 at 07:30 CT").
- If a morning assumption was wrong, keep the original text and add the correction next to it. Don't edit history.

### 4. Analytical steps

1. **What happened (facts only):** 3–5 bullets with T2/T1 support.
2. **Plan vs outcome:** which F3 scenario played out, and which signal identified it first.
3. **Why (labelled):** the best causal chain for the session's main move, with its label.
4. **Competing explanations** that remain open.
5. **What would falsify today's explanation** tomorrow or later (e.g. revisions, follow-through, a reversal).
6. **One concept learned:** link to the mechanism file (01–08).
7. **One research hypothesis** for the log, phrased per §0.6.
8. **Carry-forward narrative** for tomorrow's F3, flagged for F9 re-validation.

### 5. Uncertainty handling

- Hindsight bias is the main risk. The review must use only what was knowable at each time for "should I have known?" questions **[ESTABLISHED THEORY on look-ahead bias]**.
- Outcome ≠ decision quality. A good trade can lose and a bad one can win. The review grades the reasoning **[PLAUSIBLE INTERPRETATION]**.
- **Refuse:** turning one day into a rule; numerical "edge" claims.

### 6. Output structure

```markdown
### Session review — <date>
**Headline:** <one line: what the day was about>
**Facts:** <NQ/ES/RTY close Δ> | <yields/USD/VIX> | <leaders/laggards> | <catalysts + times CT (ET)>
**Causal chain (main move):**
1. <catalyst> → <expectation change> [label]
2. <expectation> → <cross-asset> [label]
3. <cross-asset> → <index/sector result> [label]
**Morning plan vs outcome:** <scenario hit/missed; first signal>
**Still open:** <competing explanations>
**Would falsify today's story:** <…>
**Concept learned:** <name> → see D-003-0X
**RH for the log:** <condition → outcome; data; falsifier>
**Carry forward (re-validate with F9):** <…>
<Uncertainty block §0.5>
```

### 7. Common failure modes

- Rewriting the morning plan to look right.
- Explaining the close with information that arrived after the move.
- Turning a single day into a rule.
- Letting the review grow too long. Keep the output block to one screen.

### 8. Worked example — the DeepSeek selloff, 2025-01-27

- **Facts (T4 live-blog closing summary, about 4:04 PM ET):** Nasdaq down more than 3%, S&P 500 down roughly 1.5%, Dow up about 0.6%. Nvidia down almost 17%, a record $589B fall in market value ([Yahoo Finance live](https://finance.yahoo.com/news/live/stock-market-today-nasdaq-futures-tank-dow-tumbles-350-points-as-ai-fears-rock-tech-stocks-112807488.html)) **[VERIFIED FACT as reported by T4; not cross-checked]**. FRED closes in D-003-08 C17: Nasdaq −3.07%, S&P −1.46%, Dow +0.65%.
  - The 10-year fell as low as 4.50% and the 2-year as low as 4.10% during the session (same source).
  - Defensive names (J&J, UnitedHealth, P&G) rose. Power stocks tied to AI demand (Constellation, Vistra) fell (same source).
  - PBS/AP intraday figures differ slightly ([PBS](https://www.pbs.org/newshour/economy/tech-stocks-fall-sharply-after-chinese-ai-company-announces-inexpensive-large-language-model)). Exact closes would need T2 data.
- **Catalyst:** a Chinese AI firm, DeepSeek, said it had built a model competitive with US leaders "at a fraction of the cost" (PBS/AP). The cost claim is the company's own **[UNVERIFIED]**. The model's release date isn't verified here.
- **Chain:**
  - Claim of cheaper AI → questions about future AI capex → lower expected revenue for AI hardware and power names **[PLAUSIBLE INTERPRETATION]**.
  - → NQ (concentrated in those names) down. The Dow (less exposed) up. Yields down **[VERIFIED FACT for direction as reported; driver PLAUSIBLE INTERPRETATION]**.
- **What F5 adds:** the index split was a concentration and theme effect, not a broad risk-off.
- **Still open:** how much was positioning in crowded AI names (not observable here).
- **Concept:** index concentration → see D-003-04-intermarket-and-sector-rotation.md.
- **RH for the log:** *on days when the largest NQ weight falls more than a set threshold on single-theme news, Dow minus NQ return is positive more often than on other down-NQ days; test with daily index and constituent data; falsified if no difference.*

---

## Key takeaways

- One shared standard (§0) governs all ten templates: CT timestamps with ET, seven evidence labels, five source tiers, a freshness rule and one uncertainty block. Convert §0 once into a shared skill reference.
- Primary first. Numbers come from the release or filing itself, and the **first print** is the only valid basis for explaining the original reaction. D-002 showed a calendar "actual" can be a revision.
- Every template forces two steps that most analysis skips: **competing explanations** and **what would falsify this**.
- **Timing beats plausibility.** A cause that comes after the move can't be its trigger (F4, F9).
- Vendor positioning levels (GEX and similar) are **[MODEL ASSUMPTION]** outputs. Exchange-defined levels are rules. Price-derived levels are just numbers until tested (F7).
- Participants are almost never observable intraday. "Consistent with, not observed" is the honest phrasing.
- Thesis and instrument are separate questions for inverse products (F8). Product terms can end a position whatever the thesis.
- Hypotheses go in a log for testing. They are never presented as edges or given made-up probabilities.
- Worked examples (CPI Nov 2022, NVDA May 2023, FOMC Dec 2024, tariff pause Apr 2025, CPI Jul 2024, NFP Aug 2024, circuit breaker Mar 2020, XIV Feb 2018, false headline Apr 2025, DeepSeek Jan 2025) each show where evidence ran out, flagged **[UNVERIFIED]**.

## Incomplete / research gaps

- **Intraday timestamps of reactions** in the worked examples come from secondary closing or intraday reports, not T2 bars. The exact minute-level sequences (e.g. the 2025-04-09 post time, the 2020-03-09 reopen time) are **[UNVERIFIED]**. Kevin can fill them from his own 1-minute data (D-002: moomoo NQ/ES from ~2019).
- **Consensus figures** in the examples are secondary-reported (NBC, Reuters via Investing.com, PBS). No licensed consensus archive was available (D-002 §5).
- **Core CPI consensus (Oct 2022)**, **market-implied cut pricing before 2024-12-18**, and the **DeepSeek model release date** were not verified.
- **2020 futures halt procedure:** the 10-minute resumption rule is from CME's *current* FAQ. The procedure in force in March 2020 was not checked.
- No worked example uses a vendor-derived (GEX) level, because historical level values can't be verified or stored under the vendor's terms (D-002 §5–6).

## Sources

All accessed 2026-11-29.

- https://www.bls.gov/news.release/archives/cpi_11102022.htm — BLS CPI October 2022 release; first-print headline, core, shelter, embargo time.
- https://www.bls.gov/news.release/archives/cpi_07112024.htm — BLS CPI June 2024 release; first-print figures and embargo time.
- https://www.bls.gov/news.release/archives/empsit_08022024.pdf — BLS Employment Situation July 2024; payrolls, unemployment rate, AHE, revisions, Hurricane Beryl note.
- https://www.sec.gov/Archives/edgar/data/1045810/000104581023000087/q1fy24pr.htm — NVIDIA Q1 FY2024 press release (8-K exhibit); revenue, Data Center, Q2 outlook.
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20241218a.htm — FOMC statement 2024-12-18; decision, time, dissent.
- https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20241218.htm — December 2024 SEP table; funds-rate and core PCE medians versus September.
- https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers — SEC Investor.gov; market-wide circuit breaker levels and halt rules.
- https://www.cmegroup.com/trading/equity-index/sp-500-price-limits-faq.html — CME S&P 500 price limits FAQ; overnight 7% limit, halt coordination, resumption.
- https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html — CME US equity index futures price limits FAQ; reference price, overnight limits.
- https://www.cmegroup.com/market-regulation/rule-filings/2020/9/20-392_1.pdf — CME submission raising overnight limits from ±5% to ±7%, effective 2020-10-11.
- https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2018-13 — Nasdaq notice on XIV call, halt after 2018-02-15 close, payment 2018-02-21.
- https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/sec — SEC investor bulletin (updated 2023-08-29) on leveraged and inverse ETFs, incl. single-stock.
- https://www.nber.org/papers/w8959 — Andersen, Bollerslev, Diebold, Vega, "Micro Effects of Macro Announcements" (FX); surprise effects and asymmetry.
- https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html — NY Fed Liberty Street; pre-FOMC drift updated evidence to 2018.
- https://www.nbcnews.com/business/markets/dow-soars-nearly-1200-points-sp-500-jumps-5-biggest-rally-two-years-li-rcna56670 — secondary; 2022-11-10 index moves, 10y yield, CPI consensus.
- https://www.investing.com/news/stock-market-news/nvidia-forecasts-secondquarter-revenue-above-estimates-3090225?ampMode=1 — secondary (Reuters text); Refinitiv estimate $7.15B, after-hours move.
- https://ny1.com/nyc/all-boroughs/ap-top-news/2023/05/25/nvidia-stuns-markets-and-signals-how-artificial-intelligence-will-reshape-technology-sector — secondary (AP); NVDA and peer moves 2023-05-25.
- https://www.cnbc.com/2023/05/25/nvidia-on-track-for-record-high-driven-by-ai-chip-demand.html — secondary; NVDA open on 2023-05-25 (context only).
- https://www.boston.com/news/business/2024/12/18/us-stocks-fall-sharply-and-dow-loses-1100-points-after-the-fed-hints-at-just-2-rate-cuts-for-2025/ — secondary (AP); 2024-12-18 index moves and 10y yield.
- https://www.pbs.org/newshour/economy/u-s-stocks-shoot-to-historic-gains-after-trump-pauses-most-of-his-tariffs — secondary (AP); 2025-04-09 index moves, yields, China tariff.
- https://www.axios.com/2025/04/09/stocks-trump-tariffs-pause-dow-nasdaq — secondary; checked for post time (none given).
- https://www.cbsnews.com/news/stock-market-today-dow-jones-china-tariffs-trump-04-09-25 — secondary; checked for post time (none given).
- https://www.politifact.com/factchecks/2025/apr/08/tweets/trump-hassett-tariff-pause-stock-market-rally-x/ — fact-check; 2025-04-07 false-report timeline and primary-source content.
- https://abcnews.go.com/Business/wireStory/major-us-stock-indexes-fared-thursday-7112024-111860377 — secondary (AP); 2024-07-11 index closes incl. Russell 2000.
- https://www.pbs.org/newshour/economy/u-s-hiring-slows-with-just-114000-jobs-added-in-july-unemployment-rate-hits-4-3-percent — secondary (AP); July 2024 payroll consensus 175,000.
- https://www.dailymaverick.co.za/article/2024-08-02-sp-500-is-set-for-worst-jobs-day-in-two-years-markets-wrap/ — secondary (Bloomberg wrap reprint); 2024-08-02 yields, yen, VIX (intraday).
- https://www.fox13seattle.com/news/dow-sp-500-nasdaq-drop-august-2 — secondary; 2024-08-02 Nasdaq correction, Sahm rule mention.
- https://www.kitco.com/news/off-the-wire/2024-08-02/nasdaq-pace-confirm-correction-after-weak-jobs-report-amazon-intel — (search result only) headline linking 2024-08-02 move to jobs and Amazon/Intel earnings.
- https://www.cnbc.com/2020/03/09/circuit-breakers-triggered-for-the-first-time-in-20-years-pass-a-crucial-test.html — secondary; 2020-03-09 circuit-breaker trigger time and post-reopen behavior.
- https://www.npr.org/2020/03/09/813619387/dow-dives-1-900-points-nyse-halts-trading-as-stock-indexes-plummet — secondary; 2020-03-09 oil context and closes.
- https://www.etf.com/sections/news/vix-etns-closure-accelerated — secondary; XIV acceleration-event condition and dates (conflicts with the Nasdaq notice on last trading day).
- https://finance.yahoo.com/news/live/stock-market-today-nasdaq-futures-tank-dow-tumbles-350-points-as-ai-fears-rock-tech-stocks-112807488.html — secondary (live blog); 2025-01-27 closing summary, NVDA value loss, yields, sector moves.
- https://www.pbs.org/newshour/economy/tech-stocks-fall-sharply-after-chinese-ai-company-announces-inexpensive-large-language-model — secondary (AP); 2025-01-27 intraday figures, DeepSeek claim.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211 — Treasury daily par yield curve, Nov 2022 (official 10-year close 3.82% on 2022-11-10; added in cross-file audit, accessed 2026-11-29).
- /mnt/project-files/research/D-002-market-data-discovery.md — internal; data-source findings used for §0.9 and freshness and compliance notes (read-only).

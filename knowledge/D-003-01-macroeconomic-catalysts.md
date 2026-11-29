# D-003-01 — Macroeconomic Catalysts

**What this file covers / how to use it.** Every scheduled and unscheduled macro catalyst that can materially move US equities and NQ/ES futures (brief §3), each major one explained against the 18 questions in brief §4. It is in two parts:
- **Part A — Inflation, labor and growth releases** (CPI, PPI, PCE, NFP, JOLTS, claims, ADP, GDP, ISM, retail sales, sentiment, housing, regional Fed surveys and more). Start with §A0 (release-time map in Central Time) and §A1 (concepts used by every release: consensus vs market-implied vs nowcast vs first print vs revisions).
- **Part B — Monetary policy, liquidity, Treasury markets and unscheduled shocks** (FOMC, SEP/dots, minutes, Fed speakers, balance sheet, TGA/RRP/reserves, auctions, refunding, yield curve and term premium, tariffs, shutdowns, banking stress, geopolitics, oil, foreign central banks). Start with §B0 (regime snapshot as of 27 Nov 2026), §B1 (timing table) and §B2 (liquidity plumbing primer).

Use the per-catalyst sections as reference cards on release mornings. Each part ends with its own Key takeaways, research gaps and Sources. Related files: options/expiry effects in D-003-05, time-of-day effects in D-003-06, cross-asset reading in D-003-04, worked historical cases in D-003-08, and the release-interpretation template in D-003-09.

**Evidence labels** (used throughout): **[VERIFIED FACT]** checked against a primary/official page read on 2026-11-29 · **[EMPIRICAL FINDING]** result of a cited study or dataset · **[ESTABLISHED THEORY]** textbook mechanism or identity · **[MODEL ASSUMPTION]** assumption built into a model or vendor tool · **[PLAUSIBLE INTERPRETATION]** reasoned, not tested · **[UNVERIFIED]** could not confirm in this pass · **[RESEARCH HYPOTHESIS]** testable claim for Kevin to test. "Trading-community belief" marks conventional wisdom that is not evidence.

**Time zone.** US Eastern and Central change clocks on the same dates, so a US release at 8:30 a.m. ET is 7:30 a.m. CT all year. Foreign central banks are the exception (see Part B time-zone note).

## Contents
- Part A — Inflation, labor and growth catalysts: A0 release-time map · A1 cross-cutting concepts · A2 inflation · A3 labor · A4 growth · A5 release-morning procedure · A6 research hypotheses · Key takeaways · Gaps · Sources
- Part B — Monetary policy, liquidity, Treasury and unscheduled: B0 regime snapshot · B1 timing table · B2 liquidity primer · B3 major catalysts · B4 minor/additional catalysts · B5 cross-catalyst interaction rules · Key takeaways · Gaps · Sources

---

## PART A — Inflation, labor and growth catalysts

**What this part covers / how to use it.** The scheduled US data releases in three groups: inflation, labor market and economic growth. Section A1 explains the ideas that apply to every release once: the five "numbers" around a release, reaction channels, the evidence base and why reactions flip. That way the per-release sections stay short. Sections A2–A4 give each **major** release the same 18-item structure from brief §4. **Minor** releases get a compact table row plus a few lines. Use A0 as the daily "what prints when, in Central Time" map. Read A1 once, then use A2–A4 as reference cards on release mornings. Monetary policy, Treasury auctions, the Beige Book and unscheduled shocks belong to Part B of D-003-01 and are not repeated here.

**Evidence labels used:** **[VERIFIED FACT]** checked against a primary/official page read on 2026-11-29 · **[EMPIRICAL FINDING]** result of a cited study · **[ESTABLISHED THEORY]** textbook mechanism · **[MODEL ASSUMPTION]** assumption built into a model or vendor tool · **[PLAUSIBLE INTERPRETATION]** reasoned, not tested · **[UNVERIFIED]** could not confirm in this pass · **[RESEARCH HYPOTHESIS]** testable claim for Kevin to test. "Trading-community belief" marks conventional wisdom that is not evidence.

---

### A0. Release-time map (US Central Time)

ET and CT shift together on the same DST dates, so the CT time is fixed year-round: 8:30 a.m. ET is always 7:30 a.m. CT. Where a publisher's page did not state a time zone, the row says so.

| CT time | ET time | Release (publisher) | Usual day | Verification |
|---|---|---|---|---|
| 7:15 a.m. | 8:15 a.m. | ADP National Employment Report (monthly) | Usually the Wednesday before NFP | **[VERIFIED FACT]** per [ADP media center](https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence) |
| 7:15 a.m. | 8:15 a.m. | ADP NER weekly preliminary estimate (4-week moving average) | Tuesdays | **[VERIFIED FACT]** same source |
| 7:30 a.m. | 8:30 a.m. | CPI, Real Earnings, PPI, Import/Export Prices, Employment Situation, Productivity & Costs, ECI (BLS) | Varies by release | **[VERIFIED FACT]** [BLS Dec-2026 schedule](https://www.bls.gov/schedule/2026/12_sched.htm); ECI time per [BLS ECI page](https://www.bls.gov/eci/) |
| 7:30 a.m. | 8:30 a.m. | GDP, Personal Income & Outlays (PCE), Trade in Goods & Services (BEA; trade jointly with Census) | Varies | **[VERIFIED FACT]** [BEA schedule](https://www.bea.gov/news/schedule) lists "8:30 AM" without a zone; BEA release text says "8:30 a.m. EDT" ([Q1-2022 GDP](https://www.bea.gov/news/2022/gross-domestic-product-first-quarter-2022-advance-estimate)) |
| 7:30 a.m. | 8:30 a.m. | Retail Sales (advance), Durable Goods (advance), Housing Starts/Permits, Advance Economic Indicators (Census) | Mid/late month | **[VERIFIED FACT]** [Census calendar](https://www.census.gov/economic-indicators/calendar-listview.html); the [MARTS PDF](https://www.census.gov/retail/marts/www/marts_current.pdf) says "8:30 a.m. EST" |
| 7:30 a.m. | 8:30 a.m. | Weekly UI claims (DOL) | Thursday; moves to Wednesday in holiday weeks | **[VERIFIED FACT]** [DOL release](https://www.dol.gov/ui/data.pdf) embargoed to "8:30 A.M. (Eastern) Wednesday, November 25, 2026" (Thanksgiving week) |
| 7:30 a.m. | 8:30 a.m. | Empire State Manufacturing Survey (NY Fed) | ~15th–17th | **[VERIFIED FACT]** "at or shortly after 8:30 a.m." per [NY Fed](https://www.newyorkfed.org/survey/empire/empiresurvey_overview); the zone is not stated, and ET is inferred **[PLAUSIBLE INTERPRETATION]** |
| 7:30 a.m. | 8:30 a.m. | Philadelphia Fed Manufacturing Business Outlook | Third Thursday | **[VERIFIED FACT]** 8:30 a.m. on [Philly Fed calendar](https://www.philadelphiafed.org/surveys-and-data/regional-economic-analysis/manufacturing-business-outlook-survey) (Nov 19 and Dec 17, 2026); zone not stated |
| 8:15 a.m. | 9:15 a.m. | Industrial Production & Capacity Utilization (Fed G.17) | Mid-month | **[VERIFIED FACT]** "issued at 9:15 a.m." per [Fed G.17](https://www.federalreserve.gov/releases/g17/); ET inferred |
| 8:45 a.m. | 9:45 a.m. | S&P Global US PMI, flash (~3rd–4th week) and final (1st/3rd business day) | — | **[VERIFIED FACT]** "13:45 UTC" for June/July 2026 releases on the [S&P Global calendar](https://www.pmi.spglobal.com/Public/Release/ReleaseDates), which is 9:45 EDT. That it stays 9:45 ET in winter (14:45 UTC) is **[PLAUSIBLE INTERPRETATION]**; check the calendar |
| 8:45 a.m. | 9:45 a.m. | Chicago PMI (ISM-Chicago/MNI) | Last business day | **[UNVERIFIED]**: publisher page not read |
| 9:00 a.m. | 10:00 a.m. | ISM Manufacturing PMI (1st business day), ISM Services PMI (3rd business day) | — | **[VERIFIED FACT]** [ISM calendar](https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/); ISM writes "10:00 a.m. (EST)" |
| 9:00 a.m. | 10:00 a.m. | JOLTS (BLS) | ~5 weeks after the reference month | **[VERIFIED FACT]** [BLS schedule](https://www.bls.gov/schedule/news_release/) |
| 9:00 a.m. | 10:00 a.m. | New Home Sales, Construction Spending, Factory Orders (full M3) (Census) | — | **[VERIFIED FACT]** [Census calendar](https://www.census.gov/economic-indicators/calendar-listview.html) |
| 9:00 a.m. | 10:00 a.m. | Conference Board Consumer Confidence (last Tuesday, moved around holidays) and LEI | — | **[VERIFIED FACT]** "next release is Tuesday, December 22nd at 10 AM ET" ([CB CCI](https://www.conference-board.org/topics/consumer-confidence)); LEI "Friday, December 18, 2026, at 10 A.M. ET" ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) |
| 9:00 a.m. | 10:00 a.m. | University of Michigan sentiment, preliminary (2nd Friday-ish) and final (2 weeks later) | — | Dates **[VERIFIED FACT]** ([2026](https://data.sca.isr.umich.edu/fetchdoc.php?docid=79628), [2027](https://data.sca.isr.umich.edu/fetchdoc.php?docid=81621)). The publisher's documents give **no time**. 10:00 ET comes from secondary market calendars only ([investinglive, search result only](https://investinglive.com/news/university-of-michigan-consumer-sentiment-final-numbers-to-be-released-at-10-am-et-20240524/)) **[UNVERIFIED from primary]** |
| 9:00 a.m. | 10:00 a.m. | Existing Home Sales and Pending Home Sales (NAR) | — | **[UNVERIFIED]** |
| 8:00 a.m. | 9:00 a.m. | S&P Cotality Case-Shiller (last Tuesday), FHFA HPI | — | **[UNVERIFIED]** |
| 9:30 a.m. | 10:30 a.m. | Dallas Fed Texas Manufacturing Outlook Survey | Usually last Monday (next: Mon Nov 30, 2026) | **[VERIFIED FACT]** "The publishing process begins at 9:30 a.m. CT" ([Dallas Fed](https://www.dallasfed.org/research/surveys/tmos)) |
| — | — | Richmond Fed and Kansas City Fed manufacturing surveys | Late month | **[UNVERIFIED]**: neither page read ([Richmond](https://www.richmondfed.org/region_communities/regional_data_analysis/surveys/manufacturing), [KC](https://www.kansascityfed.org/surveys/manufacturing-survey/)) states a time |

**Stacking example (why attribution gets hard).** On **Wednesday, December 23, 2026, at 7:30 a.m. CT**, BEA lists *both* the GDP third estimate for Q3 2026 *and* Personal Income & Outlays for November 2026 ([BEA schedule](https://www.bea.gov/news/schedule)). Census also lists the November advance durable-goods report for the same date ([Census durables PDF](https://www.census.gov/manufacturing/m3/adv/pdf/durgd.pdf)) **[VERIFIED FACT]**. That puts three releases in one minute, two days before a holiday, in thin liquidity. Any "the market reacted to X" claim that morning needs component-level evidence. See A1.4.

---

### A1. Cross-cutting concepts (read once; every catalyst below relies on them)

#### A1.1 The five "numbers" around every release

The same release can be "hot" against one benchmark and "cool" against another, so be explicit about which number the market is comparing to.

| # | Number | Who produces it | What it is | Where Kevin can see it | Caveat |
|---|---|---|---|---|---|
| 1 | **Economist consensus** | Survey of sell-side/independent economists (Bloomberg, Reuters, WSJ, Econoday; CME hosts Econoday pages) | Usually the median forecast, collected days before the release | Platform calendars (thinkorswim, TradingView), squawk | Stale by release day. Surveys close before late data (e.g., used-car prices, gasoline) arrive **[PLAUSIBLE INTERPRETATION]** |
| 2 | **Market-implied expectation** | Prices of tradable instruments | Fed funds/SOFR futures imply policy paths (see Part B). Inflation swaps/"CPI fixings" and TIPS breakevens imply inflation. Event contracts imply release outcomes | CME FedWatch (Part B); [FRED T10YIE](https://fred.stlouisfed.org/series/T10YIE) for the 10-yr breakeven | Includes risk premia and liquidity effects, so it is not a pure forecast **[ESTABLISHED THEORY]** |
| 3 | **Model forecast / nowcast** | Regional Feds and others | **Cleveland Fed Inflation Nowcast**: CPI, core CPI, PCE and core PCE nowcast daily from oil, gasoline and prior prints, updated "every business day around 10:00 a.m. Eastern time" ([Cleveland Fed](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)). **Atlanta Fed GDPNow** nowcasts current-quarter real GDP and is updated "six or seven times a month" ([Atlanta Fed](https://www.atlantafed.org/cqer/research/gdpnow)). **NY Fed Staff Nowcast** is a Bayesian dynamic factor model published each Friday ([Liberty Street, 2023](https://libertystreeteconomics.newyorkfed.org/2023/09/reintroducing-the-new-york-fed-staff-nowcast)) | Publisher pages | GDPNow "is not an official forecast of the Atlanta Fed." Its final-nowcast average absolute error is 0.76 pp and RMSE 1.15 pp vs. initial BEA estimates, 2011:Q3–2026:Q3 ([Atlanta Fed](https://www.atlantafed.org/cqer/research/gdpnow)) **[VERIFIED FACT]**. Cleveland says its CPI nowcasts "tend to be more accurate than the consensus" (1999–2015 test), "but the outperformance is not absolute" **[VERIFIED FACT]** |
| 4 | **First-reported value** | Statistical agency | The number in the release at 7:30 CT | Release text | This is what the market trades on at the moment of release |
| 5 | **Revisions / vintages** | Same agency, later | Revisions to prior months (in the same release), annual/benchmark revisions, and seasonal-factor revisions | **ALFRED**, the St. Louis Fed archive, lets you "retrieve each economic data release (vintage) that was available on a specific date in history" ([ALFRED](https://alfred.stlouisfed.org/)). Ordinary FRED shows only the latest vintage ([FRED ICSA page](https://alfred.stlouisfed.org/series?seid=ICSA)) | Backtests on revised data misrepresent what traders actually saw **[ESTABLISHED THEORY]** |

**Surprise definition.** Research typically defines the surprise as actual minus consensus median, divided by the standard deviation of past surprises, so releases can be compared **[ESTABLISHED THEORY]**. Example: [Gilbert, Scotti, Strasser & Vega, Fed FEDS 2015-046r1](https://www.federalreserve.gov/econresdata/feds/2015/files/2015046r1pap.pdf). A "whisper number" (an unofficial buy-side expectation) cannot be verified from public sources and should be treated as **trading-community belief**.

**What actually moves price** **[PLAUSIBLE INTERPRETATION]**. The move is driven by *(first-reported value + revisions to prior months + composition) relative to (market-implied expectation, which may already have drifted away from economist consensus)*, filtered through *how the Fed is believed to react*. Market-implied and consensus can diverge. If Cleveland's nowcast and inflation swaps both sit above consensus, an "above-consensus" CPI may already be priced.

#### A1.2 Two channels: discount rate vs. cash flow

Equity value ≈ expected future cash flows discounted at (risk-free rate + risk premium) **[ESTABLISHED THEORY]**. Macro news hits both terms:

- **Cash-flow channel:** strong growth → higher expected earnings → stocks up.
- **Discount-rate channel:** strong growth or hot inflation → higher expected policy rate/yields → stocks down. The effect is larger for long-duration assets, i.e., growth/tech companies whose cash flows sit far in the future (the usual reason NQ is described as more rate-sensitive than ES) **[ESTABLISHED THEORY for the mechanism; magnitude varies — PLAUSIBLE INTERPRETATION]**.

Which channel dominates depends on the regime:

- **[EMPIRICAL FINDING]** [Boyd, Hu & Jagannathan (NBER w8092; *J. Finance* 2005)](https://www.nber.org/papers/w8092): rising unemployment tends to *help* stocks during expansions, because the interest-rate effect dominates, and *hurt* them during contractions, because the earnings effect dominates. Expansions are more common, so "bad news is usually good for stocks."
- **[EMPIRICAL FINDING]** [Elenev, Law, Song & Yaron, "Fearing the Fed," *JFE* 153 (2024)](https://ideas.repec.org/a/eee/jfinec/v153y2024ics0304405x24000138.html): stock reactions to major macro announcements are largest early in expansions and nearly vanish late in expansions. The authors attribute this to shifting perceptions of how responsive monetary policy will be: good news is offset when it implies higher future risk-free rates.
- **[EMPIRICAL FINDING]** [Modugno & Palazzo, Fed FEDS 2025-007](https://ideas.repec.org/p/fip/fedgfe/2025-07.html): macro news summarised into an "activity" and a "prices" index explains 34% of quarterly variation in stock returns, and favourable activity-news runs are associated with higher firm revenues and investment.

**Practical regime test** **[PLAUSIBLE INTERPRETATION]**. On the release, watch the **sign of the stock–bond co-movement** in the first minutes:
- Equities up and yields up → cash-flow channel dominating ("good news is good news").
- Equities down and yields up → discount-rate channel dominating ("good news is bad news").
- Equities down and yields down → growth scare ("bad news is bad news").
- Equities up and yields down → "bad news is good news" / disinflation relief.

This is a diagnostic, not a prediction. D-003-04 covers stock–bond correlation regimes.

#### A1.3 What the evidence says about scheduled announcements

- **[EMPIRICAL FINDING]** NFP has the biggest impact on Treasury yields among the announcements studied. The authors write that "nonfarm payroll has the biggest impact on U.S. Treasury bond yields," and **timing** (being early in the data cycle) explains more of the variation in price impact than relation to fundamentals or revision noise ([Gilbert et al., FEDS 2015-046r1](https://www.federalreserve.gov/econres/feds/is-the-intrinsic-value-of-macroeconomic-news-announcements-related-to-their-asset-price-impact.htm)). Implication: an early, broad release (NFP, ISM, flash PMI) can matter more than a later, more accurate one (GDP third estimate) **[PLAUSIBLE INTERPRETATION]**.
- **[EMPIRICAL FINDING]** [Savor & Wilson, *JFQA* 2013](https://ideas.repec.org/a/cup/jfinqa/v48y2013i02p343-375_00.html): from 1958 to 2009, the average excess return on days with scheduled inflation, unemployment or FOMC announcements was 11.4 bp vs 1.1 bp on other days, so "over 60% of the cumulative annual equity risk premium is earned on announcement days." This is an average risk-premium result, *not* a directional day-trading signal.
- **[EMPIRICAL FINDING]** [Kurov, Sancetta, Strasser & Wolfe, *JFQA* 2019](https://econpapers.repec.org/RePEc:cup:jfinqa:v:54:y:2019:i:01:p:449-479_00): of 30 announcements, 20 move stock-index/Treasury futures. For 9 of those 20, prices begin moving in the correct direction about 30 minutes before release, and this pre-release drift is roughly 40% of the total adjustment on average. Leakage and superior proprietary forecasting are both offered as explanations. **Relevance to Kevin:** the pre-release futures drift before some 9:00 CT survey releases may carry information. That is a **[RESEARCH HYPOTHESIS]** to test, not a rule.

#### A1.4 Why the reaction can be the opposite of "convention": the generic list

Each catalyst section below adds release-specific items. Here are the generic reasons **[PLAUSIBLE INTERPRETATION]**, each grounded in A1.1–A1.3:

1. **Benchmark mismatch.** The release beat economist consensus but missed the market-implied or nowcast expectation, or the reverse.
2. **Composition can outweigh the headline.** Headline hot, but driven by a volatile item the Fed discounts (energy, airfares, portfolio-management fees); or headline soft with a hot "supercore."
3. **Revisions to prior months** outweigh the new month (Aug 1, 2025 NFP: −258k revisions, see A3.1).
4. **Regime / Fed reaction function.** Same surprise, different sign depending on whether the Fed is seen as hiking, on hold or cutting (Elenev et al.).
5. **Positioning.** If participants are crowded on one side (e.g., short duration before CPI), a modestly adverse number can still squeeze the crowded side. Positioning is only partially observable (CFTC COT, options skew); see D-003-03. **[PLAUSIBLE INTERPRETATION]**
6. **Competing information.** Earnings (Aug 2, 2024: Intel/Amazon), tariffs (Aug 1, 2025), other same-minute releases (Dec 23, 2026 stack), Fed speakers, options expiration (Dec 20, 2024 was the December quarterly expiration Friday).
7. **Options/dealer mechanics** around large expiries can damp or amplify moves (D-003-05).
8. **Data-quality doubts.** After the 2025 shutdown gaps and the Aug 1, 2025 dismissal of the BLS commissioner, the market may discount a print's signal (see A1.5).
9. **Time-of-day and liquidity.** A 7:30 CT print hits overnight-thin futures; the 8:30 CT cash open can reprice it (D-003-06).

#### A1.5 The 2025–26 data-quality regime (important context for every BLS/BEA release)

- **[VERIFIED FACT]** BLS did not collect October 2025 CPI survey data because of the 2025 lapse in appropriations. The October 2026 CPI release (Nov 10, 2026) says BLS "cannot publish 12-month percent changes for October 2026 for indexes where October 2025 data are unavailable" ([BLS CPI](https://www.bls.gov/news.release/cpi.nr0.htm)). BLS states that approximated values "cannot be interpreted as official CPI series" ([BLS factsheet](https://www.bls.gov/cpi/factsheets/approximating-missing-data.htm)). **Consequence:** platform calendars may show a y/y "consensus" while BLS publishes none. Check which number a headline is quoting.
- **[VERIFIED FACT]** The Atlanta Fed Wage Growth Tracker has "no October 2026 release" because October 2025 CPS collection did not happen ([Atlanta Fed](https://www.atlantafed.org/chcs/wage-growth-tracker)).
- **[VERIFIED FACT]** The CES birth-death model changed. Starting with preliminary January 2026 estimates, BLS modified the ARIMA component by "incorporating current sample information to inform the forecasts" ([BLS CES birth-death](https://www.bls.gov/web/empsit/cesbd.htm)).
- **[VERIFIED FACT]** Preliminary benchmark revisions: **−911,000 (−0.6%)** for March 2025, released Sept 9, 2025 and incorporated in February 2026 ([BLS](https://www.bls.gov/news.release/archives/prebmk_09092025.htm)). **−79,000 (−0.1%)** for March 2026, released Aug 28, 2026, final due February 2027 ([BLS](https://www.bls.gov/news.release/prebmk.nr0.htm)).
- **[VERIFIED FACT, secondary]** On Aug 1, 2025, after the July jobs report, the President ordered the firing of the BLS commissioner ([PBS/AP](https://www.pbs.org/newshour/economy/wall-street-slumps-and-bond-yields-sink-following-weak-hiring-numbers-and-new-tariffs)). Whether this has changed how markets weight BLS data is **[UNVERIFIED]**. A possible **[RESEARCH HYPOTHESIS]**: post-Aug-2025 NFP surprises have a smaller per-standard-deviation impact on 2-yr yields than pre-2025 surprises.

#### A1.6 NQ vs ES and the default transmission chain

The default chain for an inflation/labor/growth surprise is:

> surprise → repricing of expected Fed path (2-yr yield, SOFR futures) → longer yields and real yields → USD → equity discount rate → index futures, with NQ usually showing larger % moves than ES on rate-driven days

The chain is **[ESTABLISHED THEORY]** in direction. "NQ moves more on rate-driven days" is **[PLAUSIBLE INTERPRETATION]** consistent with the duration argument and with single cases below: Sep 13, 2022, Nasdaq −5.2% vs S&P −4.3%; Nov 10, 2022, Nasdaq +7.4% vs S&P +5.5%. Single cases are correlation, not proof. When the shock is mainly a *growth* shock and yields fall, ES (with more cyclicals and financials) can underperform NQ even on a down day **[PLAUSIBLE INTERPRETATION]**. Sector and intermarket detail is in D-003-04.

---

### A2. Inflation catalysts

#### A2.1 CPI and core CPI (Consumer Price Index) — MAJOR

1. **What it measures.** The change in prices paid by urban consumers for a fixed basket of goods and services (CPI-U). Core CPI excludes food and energy. Released alongside CPI-W and Real Earnings **[VERIFIED FACT]** ([BLS CPI](https://www.bls.gov/news.release/cpi.nr0.htm)).
2. **Publisher.** Bureau of Labor Statistics (BLS), Department of Labor.
3. **Frequency and time.** Monthly, about 10–15 days after the reference month, **7:30 a.m. CT (8:30 a.m. ET)**. Next: November 2026 CPI on **Thu Dec 10, 2026** ([BLS Dec schedule](https://www.bls.gov/schedule/2026/12_sched.htm)) **[VERIFIED FACT]**.
4. **Official release.** <https://www.bls.gov/news.release/cpi.nr0.htm> (current); archives at bls.gov/news.release/archives (e.g., [cpi_09132022](https://www.bls.gov/news.release/archives/cpi_09132022.htm)); schedule at [bls.gov/schedule](https://www.bls.gov/schedule/news_release/).
5. **Why markets care.** It is the first comprehensive monthly consumer-inflation print. The Fed targets PCE, not CPI: the 2% goal is "as measured by the annual change in the price index for personal consumption expenditures" ([Fed FAQ](https://www.federalreserve.gov/faqs/economy_14400.htm)) **[VERIFIED FACT]**. But many PCE components are built from CPI data, so CPI largely pre-announces PCE **[PLAUSIBLE INTERPRETATION]**. That is why the market reprices on CPI day rather than PCE day.
6. **Components that matter most.**
   - Core m/m to two decimals (the market reads the unrounded figure, computed from the index levels).
   - **Shelter**: owners' equivalent rent (OER) and rent. In October 2026, shelter accounted for "over thirty percent of the monthly all items increase" ([BLS](https://www.bls.gov/news.release/cpi.nr0.htm)) **[VERIFIED FACT]**.
   - Core services ex-shelter ("supercore": a market construct, not a BLS headline).
   - Core goods (used cars, apparel, tariff-exposed goods).
   - Energy for headline.
   - Items that feed PCE differently (airfares, medical services) because PCE weights them differently: BEA's formula, weight and scope effects ([BEA FAQ](https://www.bea.gov/help/faq/555)) **[VERIFIED FACT]**.
7. **How consensus influences the reaction.** Consensus core m/m is the anchor. Cleveland's nowcast and inflation swaps provide competing market/model expectations (A1.1). A 0.1 pp core miss is the size that has historically produced large moves (Sep 2022: +0.6% vs +0.3% expected, per [NBC](https://www.nbcnews.com/business/markets/stock-market-open-to-close-september-13-rcna47504) — secondary). How large a move a given miss produces is regime-dependent.
8. **How revisions influence interpretation.** NSA CPI is not revised. Seasonally adjusted data are revised for the prior 5 years each February: BLS states "Seasonal factors for 2021 to 2025 were revised in January 2026," and for 2026 "36 of the 81 components of the all items index are not seasonally adjusted" ([BLS](https://www.bls.gov/news.release/cpi.nr0.htm)) **[VERIFIED FACT]**. So "the last three months' trend" can change in February, and January prints often carry start-of-year price resets (the "January effect" is a **trading-community belief**; test it).
9. **Stronger / weaker results imply.** Hotter core (especially services) → more persistent inflation → fewer or later cuts, or hikes. Softer core → room to ease. A hot headline with cool core (energy-driven) matters less for policy **[PLAUSIBLE INTERPRETATION]**.
10. **Policy and growth expectations.** Short-end yields (2-yr) and SOFR/fed funds futures reprice the expected path. Breakevens move with headline/energy. Real yields move with the policy-path repricing (Part B).
11. **Participants who respond** **[PLAUSIBLE INTERPRETATION]**. Rates traders and macro funds (fastest, in Treasury futures and SOFR). Systematic/CTA flows if trends break (D-003-03). Options dealers re-hedging after implied volatility collapses post-release ("vol crush", D-003-05). Equity managers rotating between growth and value.
12. **Cross-asset effects (typical, not guaranteed).**
    - Hot → yields up, USD up, VIX up, equities down, gold often down (real-yield channel), crude ambiguous.
    - Cool → the reverse.

    Nov 10, 2022 (cool): 10-yr 4.15%→3.82%, 2-yr 4.62%→4.32%, S&P +5.5% ([Fortune/AP](https://fortune.com/2022/11/10/stock-market-best-day-in-two-years-sp-dow-jones-nasdaq/)) **[VERIFIED FACT, secondary]**.
13. **NQ / ES.** CPI is predominantly a discount-rate shock, so NQ typically moves more than ES in % terms (A1.6). Both cases above show it: Nasdaq −5.2% vs S&P −4.3% on Sep 13, 2022; +7.4% vs +5.5% on Nov 10, 2022 **[VERIFIED FACT, secondary]**.
14. **Sensitive sectors** **[PLAUSIBLE INTERPRETATION]**. Long-duration tech/growth; homebuilders and REITs (mortgage rates); small caps (floating-rate debt); regional banks (rate path/NIM); consumer discretionary (real income).
15. **Confirming / contradicting evidence (first 30–60 min).**
    - Confirms "hot inflation" reading: 2-yr yields and the USD rising *with* equity weakness, NQ underperforming, rate-cut odds falling (FedWatch), breakevens rising.
    - Contradicts: equities falling while yields fall (growth/credit fear, not inflation); or a 7:30 CT move fully reversed by the 8:30 CT cash open.
16. **Why the reaction can be opposite.** On top of A1.4:
    - Headline hot only because of energy (the core matters).
    - Core hot only from items with low PCE weight (the "translation" to core PCE may be soft). Economists' same-day PCE translations circulate after CPI and PPI; whether those translations drive the second leg of a move is **[RESEARCH HYPOTHESIS]**.
    - The rally was already priced by the nowcast.
    - Positioning: shorts covering into a "less bad" print.
17. **Common retail misconceptions.**
    - "CPI is the Fed's target." It is not; PCE is.
    - "Y/y is what moves price." The market trades m/m core, and y/y is mechanical base effects. Y/y may not even exist for some 2026 months (A1.5).
    - "Hot CPI = sell." Regime matters (Elenev et al.).
18. **Historical examples (first-reported data).**
    - **Sep 13, 2022 (Aug 2022 CPI).** BLS first-reported headline +0.1% m/m, 8.3% y/y; core +0.6% m/m, 6.3% y/y; shelter +0.7%; energy −5.0% ([BLS archive](https://www.bls.gov/news.release/archives/cpi_09132022.htm)) **[VERIFIED FACT]**. Consensus, per NBC (secondary): headline −0.1%, core +0.3% ([NBC](https://www.nbcnews.com/business/markets/stock-market-open-to-close-september-13-rcna47504)). Reaction per CBS (page "Updated on: September 13, 2022 / 6:50 PM EDT"): S&P −4.3% to ~3,935 (CNBC gives the close as 3,932.69, see D-003-08 C09), Dow −3.9%, Nasdaq −5.2% ([CBS](https://www.cbsnews.com/news/stocks-down-us-inflation-report-2022-09-13)) **[VERIFIED FACT, secondary; the article does not label the figures as official closes]**. Minute-level futures timestamps: **[UNVERIFIED]**. *Lesson:* the energy-driven soft headline was irrelevant; core services drove the reaction.
    - **Nov 10, 2022 (Oct 2022 CPI).** First-reported headline +0.4% m/m, 7.7% y/y; core +0.3% m/m, 6.3% y/y; shelter +0.8%; used cars −2.4%; medical care services −0.6% ([BLS archive](https://www.bls.gov/news.release/archives/cpi_11102022.htm)) **[VERIFIED FACT]**. Consensus y/y 8.0% per AP/Fortune (NBC gives 7.9%, see D-003-08 C10; exact consensus **[UNVERIFIED]**). S&P +5.5% to 3,956.37, Nasdaq +7.4% to 11,114.15, Dow +3.7%; 10-yr 4.15→3.82% per Fortune (official Treasury par 10-year 4.12%→3.82%, [Treasury par curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211) **[VERIFIED FACT]**); article timestamp 7:26 PM ET ([Fortune](https://fortune.com/2022/11/10/stock-market-best-day-in-two-years-sp-dow-jones-nasdaq/)) **[VERIFIED FACT, secondary]**. *Lesson:* a headline that was still very high (7.7% y/y) produced a huge rally because it was below expectations. The **surprise** matters, not the **level**. Also note the composition: a medical-care-services decline was a methodological quirk (BLS health-insurance method), which is **[UNVERIFIED in this pass]**.
    - **Nov 10, 2026 (Oct 2026 CPI).** Data-regime example: headline +0.4%, core +0.3%, no official y/y ([BLS](https://www.bls.gov/news.release/cpi.nr0.htm)) **[VERIFIED FACT]**. Market reaction **[UNVERIFIED]**.

#### A2.2 PPI (Producer Price Index) — MAJOR

1. **What it measures.** The change in selling prices received by domestic producers. The headline is **final demand** (goods + services + construction). Services PPI includes **trade margins** (retailers' and wholesalers' markups) and items such as portfolio-management fees **[VERIFIED FACT]** ([BLS PPI July 2025](https://www.bls.gov/news.release/archives/ppi_08142025.htm)).
2. **Publisher.** BLS.
3. **Frequency and time.** Monthly, usually within days of CPI, **7:30 a.m. CT (8:30 a.m. ET)**. Next: November 2026 PPI on **Tue Dec 15, 2026** ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) **[VERIFIED FACT]**.
4. **Official release.** bls.gov/news.release/ppi.nr0.htm; archives as cited.
5. **Why markets care.**
   - Pipeline pressure into consumer prices.
   - More importantly since the Fed targets PCE: several PPI components feed **core PCE** directly (e.g., airline passenger services, medical care, portfolio management). After CPI, PPI tells forecasters how CPI "translates" into core PCE **[PLAUSIBLE INTERPRETATION; the specific PPI→PCE mappings are BEA methodology not verified in this pass — UNVERIFIED]**.
6. **Components that matter most.**
   - Final demand less foods, energy and trade services: BLS's "core-core", which rose 0.6% in July 2025 ([BLS](https://www.bls.gov/news.release/archives/ppi_08142025.htm)).
   - Trade services margins (volatile; margins can rise when input costs fall).
   - Portfolio management (tracks stock prices with a lag **[PLAUSIBLE INTERPRETATION]**).
   - Airline passenger services and health care: the PCE-relevant pieces.
7. **Consensus.** Consensus headline/core m/m exists, but the *market-relevant* expectation is often the economists' core-PCE translation after CPI. PPI's surprise relative to that translation, not to PPI consensus, can drive the reaction **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** PPI revises recent months as late reports arrive. BLS typically revises the data four months after first publication **[UNVERIFIED in this pass]**. Large revisions to trade margins are common **[PLAUSIBLE INTERPRETATION]**.
9. **Stronger / weaker.** Hot PPI driven by margins: ambiguous. It could mean firms are passing costs through (bad for inflation) or temporary margin swings. Hot PPI in PCE-mapped components lifts core PCE estimates and is hawkish.
10. **Policy and growth expectations.** Usually a second-order revision to the inflation path set by CPI; larger when CPI was ambiguous or when PCE-mapping components surprise.
11. **Participants.** Rates desks and economists updating PCE trackers; macro funds **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Same sign as CPI but usually smaller **[PLAUSIBLE INTERPRETATION]**. Whether Gilbert et al. include PPI, and its relative impact, was not checked **[UNVERIFIED]**.
13. **NQ / ES.** A discount-rate channel again. On a day when CPI already set direction, PPI can extend or reverse the CPI move **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Retailers and wholesalers (margins); asset managers (portfolio-management fees reflect markets); airlines; industrials (input costs) **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.** Check whether the hot piece is trade margins or portfolio management (low persistence) or the core-core measure (more persistent). Check whether 2-yr yields hold the move into the cash open.
16. **Why the reaction can be opposite.** A large headline beat dominated by trade margins or portfolio fees may be discounted. If the PCE translation comes out *soft* despite a hot PPI headline (or the reverse), the market follows the translation **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - "PPI leads CPI one-for-one." The pass-through is partial and lagged.
    - "PPI is about manufacturing." Services dominate final demand.
18. **Historical example.**
    - **Aug 14, 2025 (July 2025 PPI).** First-reported final demand **+0.9% m/m**, 3.3% y/y; services +1.1%, with trade-services margins +2.0% accounting for over half of the services increase; goods +0.7%; less foods, energy and trade services +0.6% ([BLS archive](https://www.bls.gov/news.release/archives/ppi_08142025.htm)) **[VERIFIED FACT]**. Consensus and market reaction: **[UNVERIFIED]** (search budget exhausted before a timestamped news source could be read). *Lesson:* composition-dominated prints, in this case trade margins, are where "huge beat, muted reaction" is most likely. Whether that happened here is **[UNVERIFIED]**.

#### A2.3 PCE and core PCE (Personal Income and Outlays) — MAJOR

1. **What it measures.** The PCE price index covers prices of goods and services purchased by or on behalf of households. Monthly figures appear in the **Personal Income and Outlays** release, which also reports personal income, consumer spending (nominal and real) and the saving rate ([BEA PCE](https://www.bea.gov/data/personal-consumption-expenditures-price-index)) **[VERIFIED FACT]**.
2. **Publisher.** Bureau of Economic Analysis (BEA), Department of Commerce.
3. **Frequency and time.** Monthly, roughly the last week of the following month, **7:30 a.m. CT (8:30 a.m. ET)**. Next: November 2026 PIO on **Dec 23, 2026**, the same minute as the Q3 GDP third estimate ([BEA schedule](https://www.bea.gov/news/schedule)) **[VERIFIED FACT]**.
4. **Official release.** bea.gov/news (e.g., [Nov 2024 PIO](https://www.bea.gov/news/2024/personal-income-and-outlays-november-2024)); schedule at [bea.gov/news/schedule](https://www.bea.gov/news/schedule).
5. **Why markets care.** It is the Fed's official target measure ([Fed FAQ](https://www.federalreserve.gov/faqs/economy_14400.htm)). The spending data are the largest GDP component.
6. **Components that matter most.**
   - Core PCE m/m (unrounded).
   - Core services ex-housing.
   - Real consumer spending (growth).
   - Personal income and saving rate (spending sustainability).

   PCE differs from CPI by formula (Fisher-Ideal vs modified Laspeyres), weights and scope: PCE includes spending "on behalf of" households, such as employer-paid health care ([BEA FAQ](https://www.bea.gov/help/faq/555)) **[VERIFIED FACT]**.
7. **Consensus.** Because CPI and PPI are already out, consensus for core PCE is usually very tight and close to the nowcasts. The surprise is generally small, so PCE often moves markets less than CPI **[PLAUSIBLE INTERPRETATION]**. A surprise *against* the post-PPI translation still matters.
8. **Revisions.** BEA revises prior months in each release and has larger annual updates of the national accounts. Revisions to the prior 1–2 months of core PCE can change the 3- and 6-month annualised trends the Fed watches **[PLAUSIBLE INTERPRETATION]**. Use ALFRED vintages for backtests ([ALFRED](https://alfred.stlouisfed.org/)).
9. **Stronger / weaker.**
   - Hot core PCE → hawkish.
   - Strong real spending with soft core → "soft landing": cash-flow positive, discount-rate neutral.
   - Weak spending plus falling income → growth worry.
10. **Policy and growth expectations.** Directly maps to the SEP inflation projections and to statements on "progress toward 2 percent" (Part B).
11. **Participants.** Rates desks; macro funds; equity investors focused on consumer stocks **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually smaller than CPI because pre-telegraphed. On stacked days (Dec 23, 2026), GDP and durables compete.
13. **NQ / ES.** The rate channel dominates if core surprises. The spending component matters more for ES consumer-discretionary weight **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Consumer discretionary and staples (spending); rate-sensitives (core); health care (PCE's large health weight) **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - Compare the actual core PCE with the Cleveland nowcast published that morning ([Cleveland Fed](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)) and the post-CPI/PPI economist translation.
    - A move without a surprise vs both suggests the move is about something else (spending, revisions, competing news).
16. **Why the reaction can be opposite.**
    - In-line core but large upward revisions to prior months → hawkish despite the "in-line" headline.
    - A soft print the day after a hawkish FOMC can trigger a relief rally that is really positioning unwind **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - "PCE is old news, ignore it." The revisions and spending data are not old news.
    - "PCE and CPI should match." Formula, weight and scope differ systematically ([BEA](https://www.bea.gov/help/faq/555)).
18. **Historical example.**
    - **Fri Dec 20, 2024, 8:30 a.m. ET (Nov 2024 PIO).** First-reported PCE +0.1% m/m, 2.4% y/y; core +0.1% m/m, 2.8% y/y; income +0.3%; spending +0.4% ([BEA](https://www.bea.gov/news/2024/personal-income-and-outlays-november-2024)) **[VERIFIED FACT]**.
    - Context: it came two days after the Dec 18, 2024 FOMC (Part B), and Dec 20, 2024 was the third Friday of December, i.e., the quarterly options expiration (calendar fact).
    - Equity reaction and consensus: **[UNVERIFIED]**.
    - *Lesson:* a multi-catalyst day. Attribution of any rally to PCE alone would be weak without component-level and timing evidence.

#### A2.4 Inflation expectations, import/export prices, wage inflation (minor)

| Release | What it measures | Publisher | Frequency / CT time | Official URL | Why it matters | Key component |
|---|---|---|---|---|---|---|
| UMich inflation expectations | Consumers' expected price change, 1-yr and 5–10-yr | Univ. of Michigan Surveys of Consumers | Prelim and final monthly; dates verified, time not stated by publisher (A0) | [sca.isr.umich.edu](https://data.sca.isr.umich.edu/survey-info.php) | The Fed has cited it. Powell, June 15, 2022: "one of the factors in our deciding to move ahead with 75 basis points today was what we saw in inflation expectations," referring to "the preliminary Michigan [survey] reading—it's a preliminary reading; it might be revised" ([FOMC presser transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf)) **[VERIFIED FACT]** | 5–10-yr median; prelim vs final. Prelim targets "approximately 420 cases," final "approximately 1,000 interviews" ([UMich FAQ](https://data.sca.isr.umich.edu/faq.php)) **[VERIFIED FACT]** |
| NY Fed Survey of Consumer Expectations (SCE) | Median expected inflation, 1-, 3-, 5-yr; also labor/household finance expectations | FRBNY Center for Microeconomic Data | Monthly; ~1,300-household rotating panel; no fixed time stated on page | [newyorkfed.org/microeconomics/sce](https://www.newyorkfed.org/microeconomics/sce) | Panel design tracks the same people; less noisy than prelim UMich **[PLAUSIBLE INTERPRETATION]** | 3-yr and 5-yr medians |
| TIPS breakevens (5-yr, 10-yr, 5y5y) | Nominal minus real Treasury yield | Treasury data, compiled on FRED | Daily | [FRED T10YIE](https://fred.stlouisfed.org/series/T10YIE) | Real-time market-implied inflation compensation | Contains inflation risk and liquidity premia **[ESTABLISHED THEORY]** |
| Import/Export Price Indexes | Prices of goods/services traded with the rest of the world | BLS | Monthly, **7:30 a.m. CT**; next Dec 17, 2026 ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) | bls.gov/mxp | Tariff pass-through (whether foreign exporters absorb tariffs is visible in ex-tariff import prices) **[PLAUSIBLE INTERPRETATION]**; USD pass-through | Nonfuel import prices; prices from China, EU and others |
| Employment Cost Index (ECI) | Hourly labor cost with **fixed weights**, so it excludes composition shifts. Wages and salaries plus benefits | BLS | Quarterly, **7:30 a.m. CT**; Q4 2026 on Jan 29, 2027 ([BLS ECI](https://www.bls.gov/eci/)) **[VERIFIED FACT]** | [bls.gov/eci](https://www.bls.gov/eci/) | The cleanest broad wage-cost gauge; less distorted than AHE by mix | Private wages and salaries ex-incentive pay. New 2025 fixed weights and removal of workers' compensation costs from the January 2027 release **[VERIFIED FACT]** |
| Atlanta Fed Wage Growth Tracker | Median 12-month wage growth of the *same individuals* (CPS matched, ~2,000 obs/month, 3-month MA) | FRB Atlanta | Monthly, usually by the 2nd Friday; no Oct 2026 release | [atlantafed.org](https://www.atlantafed.org/chcs/wage-growth-tracker) | Controls for composition, and job-switcher vs stayer splits show labor-market tightness | Switchers minus stayers gap **[PLAUSIBLE INTERPRETATION]** |
| Productivity & Costs (unit labor costs) | Output per hour; labor cost per unit of output | BLS | Quarterly prelim and revised, **7:30 a.m. CT**; revised Q3 on Dec 8, 2026 ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) | bls.gov/lpc | ULC = compensation growth minus productivity growth. High productivity lets wages rise without inflation **[ESTABLISHED THEORY]** | ULC y/y; nonfarm business productivity |
| Real Earnings | AHE deflated by CPI | BLS | With CPI, **7:30 a.m. CT** | bls.gov/news.release/realer.nr0.htm | Consumer purchasing power | Real AHE y/y |

**Interpretation notes.**
- Consumer expectation surveys are noisy and partisan-sensitive. Market breakevens move with oil and liquidity. The Fed watches all three and has also referenced the Board's "index of common inflation expectations" (Powell, June 15, 2022, transcript above) **[VERIFIED FACT]**.
- For trading, the *preliminary* UMich long-run expectations number is the one most likely to be a same-day surprise. Its small prelim sample (~420) makes revisions to the final reading plausible **[PLAUSIBLE INTERPRETATION]**.
- ECI is released on Thursday/Friday mornings near month-end, sometimes in the same minute as PCE or GDP. Check the stack.

---

### A3. Labor-market catalysts

#### A3.1 Employment Situation (NFP, unemployment rate, AHE, participation) — MAJOR

1. **What it measures.** Two surveys in one release:
   - **Establishment survey (CES).** Nonfarm payroll employment (NFP), average hourly earnings (AHE) and average weekly hours, from employer payroll records.
   - **Household survey (CPS).** Unemployment rate, labor-force participation, employment-population ratio, part-time for economic reasons, long-term unemployed ([BLS Employment Situation](https://www.bls.gov/news.release/empsit.nr0.htm)) **[VERIFIED FACT]**.
2. **Publisher.** BLS.
3. **Frequency and time.** Monthly, usually the first Friday, **7:30 a.m. CT (8:30 a.m. ET)**. Next: November 2026 data on **Fri Dec 4, 2026** ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) **[VERIFIED FACT]**.
4. **Official release.** <https://www.bls.gov/news.release/empsit.nr0.htm>; archives (e.g., [empsit_08022024](https://www.bls.gov/news.release/archives/empsit_08022024.htm)).
5. **Why markets care.** The Fed's maximum-employment mandate, plus timing: it is the earliest broad read of the prior month. NFP has the largest measured impact on Treasury yields among the announcements studied ([Gilbert et al.](https://www.federalreserve.gov/econresdata/feds/2015/files/2015046r1pap.pdf)) **[EMPIRICAL FINDING]**.
6. **Components that matter most.**
   - Headline NFP *and* the two-month net revision.
   - Private payrolls (excludes government swings).
   - Unemployment rate, unrounded: its 0.1 pp moves around thresholds such as the Sahm rule get headlines.
   - AHE m/m (wage inflation).
   - Participation and the employment-population ratio (supply side).
   - Average weekly hours (aggregate hours = employment × hours is an income/GDP proxy) **[ESTABLISHED THEORY]**.
   - Household vs establishment divergence.
7. **Consensus.** The median NFP forecast is widely published. ADP, claims, ISM employment indexes and the Conference Board labor differential shape a market-implied "whisper," which is unobservable (A1.1). Given revision noise, a miss of a few tens of thousands is within the series' own uncertainty. That is why the unemployment rate and revisions often dominate **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.**
   - Each release revises the prior two months: October 2026 revised Aug and Sep up a combined **+84,000** ([BLS](https://www.bls.gov/news.release/empsit.nr0.htm)); the Aug 1, 2025 release revised May and June down **−258,000** ([BLS archive](https://www.bls.gov/news.release/archives/empsit_08012025.htm)) **[VERIFIED FACT]**.
   - The annual benchmark realigns to QCEW tax records: preliminary −911k for March 2025; −79k for March 2026 (A1.5).
   - The **birth-death model** imputes net jobs from business openings/closings the sample misses. It is applied NSA and "can result in negative adjustments in some months." Since January 2026 it uses current sample information ([BLS](https://www.bls.gov/web/empsit/cesbd.htm)) **[VERIFIED FACT]**.
   - Household data get new population controls each January (BLS practice, **[UNVERIFIED in this pass]**).
9. **Stronger / weaker.** Strong payrolls with hot AHE → fewer cuts / higher yields. Weak payrolls with a rising unemployment rate → cuts priced. If weakness looks recessionary, the earnings channel dominates and stocks fall (Boyd et al.).
10. **Policy and growth expectations.** Big moves in front-end pricing. A threshold-crossing unemployment rate can reprice the *pace* of easing, not just the timing (Aug 2, 2024: 50 bp September cut odds ~80% per CME FedWatch as cited by [Kiplinger](https://www.kiplinger.com/investing/stocks/stock-market-today-dow-sinks-611-points-on-rising-recession-fears)) **[VERIFIED FACT, secondary]**.
11. **Participants** **[PLAUSIBLE INTERPRETATION]**. Rates/macro funds; CTAs if trend signals flip (e.g., early Aug 2024; see D-003-08 for the Aug 5, 2024 case); volatility-targeting funds if realised volatility jumps (D-003-03); FX carry traders (USD/JPY).
12. **Cross-asset.**
    - Weak report → 2-yr yields down sharply, curve bull-steepens, USD down (vs JPY especially), gold up.
    - Equities: down if a growth scare, up if "Goldilocks."

    Aug 1, 2025: 10-yr 4.39%→4.21%, 2-yr 3.94%→3.68%, S&P −1.6% ([PBS/AP](https://www.pbs.org/newshour/economy/wall-street-slumps-and-bond-yields-sink-following-weak-hiring-numbers-and-new-tariffs)) **[VERIFIED FACT, secondary]**.
13. **NQ / ES.** In growth-scare reports, the cash-flow channel dominates and both fall. NQ can still fall more if crowded mega-cap positioning unwinds: Aug 2, 2024, Nasdaq −2.4% vs S&P −1.8% ([Kiplinger](https://www.kiplinger.com/investing/stocks/stock-market-today-dow-sinks-611-points-on-rising-recession-fears)) **[VERIFIED FACT, secondary]**. Positioning as the cause is **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Small caps and regional banks (growth plus rates); homebuilders (rates); staffing; consumer discretionary; defensives (utilities, staples) as relative winners in growth scares **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - The unemployment rate and revisions agree with the headline.
    - Claims and JOLTS trends agree.
    - 2-yr yields hold the move through the 8:30 CT cash open.
    - Breadth confirms (D-003-04).
    - A strong headline built on government hiring or a birth-death boost, with weak private/household data, is a contradiction.
16. **Why the reaction can be opposite.**
    - Headline beat but revisions are negative.
    - "Good news is bad news" when the market fears fewer cuts.
    - "Bad news is good news" early in an easing cycle (Boyd et al.; Elenev et al.).
    - Household-survey noise: a 0.1 pp unemployment move is within its sampling error. BLS's precise confidence interval is **[UNVERIFIED in this pass]**.
    - Weather/strike effects. BLS notes when they matter, e.g., "Hurricane Beryl had no discernible effect" in July 2024 ([BLS](https://www.bls.gov/news.release/archives/empsit_08022024.htm)).
17. **Misconceptions.**
    - "NFP counts people." It counts jobs, and multiple-job holders count more than once (CES vs CPS concepts, **[ESTABLISHED THEORY]**).
    - "The headline is final." It is revised twice, then benchmarked.
    - "The birth-death model is a fudge that always adds jobs." It can be negative and was changed in 2026 ([BLS](https://www.bls.gov/web/empsit/cesbd.htm)).
18. **Historical examples.**
    - **Fri Aug 2, 2024 (July 2024).** First-reported NFP **+114,000**, unemployment **4.3%** (up 0.2 pp), AHE +0.2% m/m / 3.6% y/y; June revised down 27k to +179k ([BLS archive](https://www.bls.gov/news.release/archives/empsit_08022024.htm)) **[VERIFIED FACT]**. Forecast 175k per Kiplinger. The rise "triggered" the Sahm rule. S&P −1.8%, Dow −1.5%, Nasdaq −2.4%; Intel −26% and Amazon −8.8% on earnings that same day (article timestamp 20:07 UTC) ([Kiplinger](https://www.kiplinger.com/investing/stocks/stock-market-today-dow-sinks-611-points-on-rising-recession-fears)) **[VERIFIED FACT, secondary]**. *Lesson:* growth-scare regime plus large competing corporate catalysts. Attribution of the index move to NFP alone is not possible from closing data.
    - **Fri Aug 1, 2025 (July 2025).** First-reported **+73,000**, unemployment 4.2%, AHE +0.3% / 3.9% y/y; **May and June revised down a combined 258,000** ([BLS archive](https://www.bls.gov/news.release/archives/empsit_08012025.htm)) **[VERIFIED FACT]**. Same day: new tariff rates announced; Amazon −8.3%, Apple −2.5% on earnings; firing of the BLS commissioner ordered. S&P −1.6%, Nasdaq −2.2%, 2-yr 3.94→3.68% ([PBS/AP](https://www.pbs.org/newshour/economy/wall-street-slumps-and-bond-yields-sink-following-weak-hiring-numbers-and-new-tariffs)) **[VERIFIED FACT, secondary]**. *Lesson:* revisions were larger than the headline miss, with three simultaneous catalysts.
    - **Fri Jan 10, 2025 (Dec 2024).** First-reported **+256,000**, unemployment 4.1%, AHE +0.3% / 3.9% y/y ([BLS archive](https://www.bls.gov/news.release/archives/empsit_01102025.htm)) **[VERIFIED FACT]**. Widely described as a "good-news-is-bad-news" selloff with higher yields. Index and yield moves: **[UNVERIFIED]** (no news source read in this pass).

#### A3.2 JOLTS (Job Openings and Labor Turnover Survey) — MAJOR

1. **What it measures.** Job openings, hires, quits, layoffs and discharges, and total separations: levels and rates **[VERIFIED FACT]** ([BLS JOLTS July 2024](https://www.bls.gov/news.release/archives/jolts_09042024.htm)).
2. **Publisher.** BLS.
3. **Frequency and time.** Monthly, about five weeks after the reference month, **9:00 a.m. CT (10:00 a.m. ET)**. Next: October 2026 data on **Tue Dec 1, 2026** ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) **[VERIFIED FACT]**.
4. **Official release.** bls.gov/news.release/jolts.nr0.htm.
5. **Why markets care.**
   - Openings measure labor *demand* (the openings-to-unemployed ratio was a Fed talking point in 2022–23; specific citation **[UNVERIFIED in this pass]**).
   - **Quits** signal workers' confidence and lead wage growth **[PLAUSIBLE INTERPRETATION]**.
   - Layoffs are an early stress signal.
6. **Components that matter most.** Openings level and rate; quits rate; hires rate (low hires + low layoffs = a "frozen" market); layoffs rate.
7. **Consensus.** A consensus exists for openings only. Openings are noisy, and the 10:00 ET slot often coincides with ISM or other releases (A0), which complicates reactions.
8. **Revisions.** Prior-month revisions can be large. June 2024 openings were revised **down 274,000** in the July 2024 release ([BLS](https://www.bls.gov/news.release/archives/jolts_09042024.htm)) **[VERIFIED FACT]**. Annual benchmarking to CES employment also occurs **[UNVERIFIED detail]**.
9. **Stronger / weaker.** Falling openings with stable layoffs → "soft landing" (vacancies absorb the cooling). Rising layoffs → recession risk. Rising quits → wage pressure.
10. **Policy and growth expectations.** A lagged, slower-moving input to the Fed's labor-tightness judgement. It matters more when NFP is ambiguous **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Rates desks; economists. Lower algorithmic impact than NFP because of the lag **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually modest. Larger in labor-focused regimes (e.g., the 2024 growth scare). Same direction as NFP.
13. **NQ / ES.** Mostly through yields. Watch whether a JOLTS-driven yield move survives the 10:00 ET ISM/other prints.
14. **Sensitive sectors.** Staffing firms; small caps; regional banks **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - Openings vs online job-posting indexes (Indeed; not verified here).
    - Quits vs the Atlanta Fed job-switcher wage premium.
    - Layoffs vs weekly claims.
16. **Why the reaction can be opposite.** It is the prior-prior month's data, so the market may already know the newer NFP for the same reference month (JOLTS for October is published *after* October NFP). A big revision to the prior month can dominate the headline.
17. **Misconceptions.**
    - "Openings = hires." Openings are postings and can be "ghost" or unfilled.
    - "JOLTS leads NFP." Its reference month usually trails the latest NFP.
18. **Historical example.**
    - **Wed Sep 4, 2024, 10:00 ET (July 2024).** First-reported openings **7.7 million** (rate 4.6%), hires 5.5M, quits 3.3M (2.1%), layoffs 1.8M; June openings revised **−274,000** ([BLS archive](https://www.bls.gov/news.release/archives/jolts_09042024.htm)) **[VERIFIED FACT]**.
    - Context: one day after the Sep 3, 2024 ISM-day selloff and two days before August NFP, during the growth scare.
    - Market reaction: **[UNVERIFIED]**.

#### A3.3 Weekly initial and continuing jobless claims — MAJOR

1. **What it measures.**
   - **Initial claims:** new UI filings after a separation, requesting an eligibility determination ([FRED ICSA](https://alfred.stlouisfed.org/series?seid=ICSA)).
   - **Continuing claims (insured unemployment):** people still claiming, an "approximation of currently insured unemployed workers" ([DOL](https://www.dol.gov/ui/data.pdf)) **[VERIFIED FACT]**.
2. **Publisher.** US Department of Labor, Employment and Training Administration (ETA).
3. **Frequency and time.** Weekly, Thursday **7:30 a.m. CT (8:30 a.m. ET)**; Wednesday in some holiday weeks (Nov 25, 2026) **[VERIFIED FACT]**.
4. **Official release.** <https://www.dol.gov/ui/data.pdf>; data at oui.doleta.gov (**[UNVERIFIED]** path).
5. **Why markets care.** It is the most timely labor indicator (one-week lag) and a component of the Conference Board LEI ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) **[VERIFIED FACT]**. In growth scares it becomes a weekly referendum on recession risk **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter most.**
   - SA initial claims and the **4-week average**.
   - Continuing claims: a rising trend means re-employment is slow.
   - NSA claims and state comments for distortions (e.g., auto retooling, storms, government-worker claims under separate programs).
7. **Consensus.** It exists but has small information content. The market reacts to *trend breaks* more than single-week misses **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** The prior week is revised in each release. Continuing claims for the week ending Nov 7, 2026 were "revised up 29,000 from 1,763,000 to 1,792,000" ([DOL](https://www.dol.gov/ui/data.pdf)) **[VERIFIED FACT]**. New seasonal factors arrive each January with historical revisions. DOL warns these "weekly administrative data … are difficult to seasonally adjust" **[VERIFIED FACT]**.
9. **Stronger / weaker.** Low, stable claims mean layoffs are not rising. A sustained rise, especially in continuing claims, signals labor deterioration.
10. **Policy and growth expectations.** Small single-week effect. Cumulative trends feed Fed labor assessments and recession odds.
11. **Participants.** Rates desks; macro funds in scare regimes **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Normally minor. In scare regimes, a benign print can spark relief (equities up, yields up). Claims coincide with other 7:30 CT releases, which complicates attribution.
13. **NQ / ES.** Mostly through yields. In scare regimes the cash-flow channel dominates, so ES/RTY may respond more than NQ **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Small caps, cyclicals, consumer discretionary **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - Compare NSA vs SA: the Nov 25, 2026 release notes "The seasonal factors had expected an increase of 30,549 (or 15.5 percent) from the previous week" ([DOL](https://www.dol.gov/ui/data.pdf)) **[VERIFIED FACT]**. Holiday weeks are where SA distortions are largest **[PLAUSIBLE INTERPRETATION]**.
    - Check state comments for one-off causes.
16. **Why the reaction can be opposite.** Holiday-week seasonal noise. Federal-employee claims (separate UCFE program, not in state totals; **[UNVERIFIED detail]**). The same minute often carries durables, GDP or other prints that dominate.
17. **Misconceptions.**
    - "Claims = layoffs." Not all laid-off workers file, and eligibility varies by state.
    - "One week is a trend." Use the 4-week average.
18. **Historical example.**
    - **Data-mechanics example, Wed Nov 25, 2026.** Initial claims 189,000 SA (−13,000); 4-week average 196,000; continuing 1,697,000 for the week ending Nov 14; released Wednesday because of Thanksgiving ([DOL](https://www.dol.gov/ui/data.pdf)) **[VERIFIED FACT]**. Reaction: **[UNVERIFIED]**.
    - **Thu Aug 8, 2024** is often cited as a "claims relief rally" after the Aug 2–5 growth scare. First-reported figures and timestamps were **[UNVERIFIED]** in this pass. Get the Aug 8, 2024 vintage from ALFRED (series ICSA) before using this case.

#### A3.4 ADP National Employment Report — MAJOR (by market attention; lower information value)

1. **What it measures.** Private-sector employment change estimated from ADP payroll-processing data. Produced by ADP Research "in collaboration with the Stanford Digital Economy Lab." Since Oct 28, 2025 there is also a weekly **preliminary estimate**: a four-week moving average of private employment change ([ADP](https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence)) **[VERIFIED FACT]**.
2. **Publisher.** ADP Research (private company).
3. **Frequency and time.**
   - Monthly report: the Wednesday before NFP (ADP says "first Wednesday of each month"), **7:15 a.m. CT (8:15 a.m. ET)**.
   - Weekly preliminary: Tuesdays, **7:15 a.m. CT** **[VERIFIED FACT]**.
4. **Official release.** adpemploymentreport.com and [mediacenter.adp.com](https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence). The adpemploymentreport.com page was not read in this pass.
5. **Why markets care.** It is the first hard-data payroll read before NFP. The weekly cadence makes it a higher-frequency labor signal, especially when BLS data are delayed (2025 shutdown) **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter most.** Headline private change; firm-size and sector splits; ADP pay-growth measures for job-stayers and job-changers (named in ADP materials; **[UNVERIFIED in this pass]**).
7. **Consensus.** It exists but is weakly anchored, because ADP's month-to-month correlation with BLS private payrolls is imperfect. A study quantifying this was not read in this pass: **[UNVERIFIED]**.
8. **Revisions.** ADP revises prior months, and its methodology was overhauled in 2022 (**[UNVERIFIED in this pass]**). The weekly series is "preliminary, directional" ([ADP](https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence)).
9. **Stronger / weaker.** Shifts NFP expectations at the margin.
10. **Policy and growth expectations.** Small direct effect; mostly through expectations for Friday.
11. **Participants.** Short-horizon traders and algorithms on the headline. Economists adjusting NFP forecasts **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually brief and small. It often sits at 8:15 ET before a 10:00 ET ISM services print, and the later release frequently overrides it **[PLAUSIBLE INTERPRETATION]**.
13. **NQ / ES.** Initial futures pop or drop, then reassessment at the cash open.
14. **Sensitive sectors.** Same as NFP, smaller.
15. **Confirming / contradicting evidence.** Agreement with claims, ISM employment indexes and the CB labor differential raises confidence. Divergence from those lowers it.
16. **Why the reaction can be opposite.** Markets know ADP–BLS divergences are frequent, so a large ADP surprise may be faded. The same-day ISM services release can dominate.
17. **Misconceptions.**
    - "ADP predicts NFP." It is an independent estimate with a different universe and method, not a forecast of BLS.
    - The weekly figure is a moving average, not that week's change.
18. **Historical example.**
    - **July 6, 2023:** ADP reported a very large June 2023 gain while BLS NFP the next day was far smaller. Exact first-reported figures and reaction: **[UNVERIFIED]**. Not read from ADP or BLS archives in this pass; verify before use.
    - The structural fact that is verified: the weekly preliminary series started Oct 28, 2025 ([ADP](https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence)).

#### A3.5 Other labor releases (minor)

| Release | What it measures | Publisher | Freq. / CT time | Official URL | Why it matters | Key component |
|---|---|---|---|---|---|---|
| Challenger Job-Cut Report | Announced layoffs and hiring plans | Challenger, Gray & Christmas (private) | Monthly, early month; time **[UNVERIFIED]** | challengergray.com (not read) | Announcements lead claims **[PLAUSIBLE INTERPRETATION]**; useful when BLS data are delayed | Cuts by sector; "DOGE"/government-related cuts in 2025 (**[UNVERIFIED]**) |
| Conference Board labor differential | "Jobs plentiful" minus "jobs hard to get" | Conference Board | With CCI, **9:00 a.m. CT** | [CB CCI](https://www.conference-board.org/topics/consumer-confidence) | Tracks the unemployment rate closely, a timely household read (the correlation claim is **[UNVERIFIED]**) | Nov 2026: +12.4%, up 7.6 pts ([CB](https://www.conference-board.org/topics/consumer-confidence)) **[VERIFIED FACT]** |
| NFIB Small Business Optimism | Small-firm sentiment, hiring plans, compensation plans, price plans | NFIB (private) | Monthly, 2nd Tuesday; time **[UNVERIFIED]** | nfib.com (not read) | Small-business labor demand and price-raising plans | Hiring plans; "price increase plans" |
| State/Metro employment | Regional detail | BLS | Monthly, **9:00 a.m. CT** ([BLS](https://www.bls.gov/schedule/2026/12_sched.htm)) | bls.gov/lau | Low market impact | — |
| QCEW (County Employment and Wages) | Near-census employment from UI tax records | BLS | Quarterly, **9:00 a.m. CT** (Dec 2, 2026 for Q2 2026) | bls.gov/cew | Basis for the NFP benchmark. Early QCEW reads hint at benchmark direction **[PLAUSIBLE INTERPRETATION]** | Over-the-year employment vs CES |

**Interpretation.** These rarely move NQ/ES alone. Their value is triangulation. When claims, the CB differential, ISM employment, JOLTS and ADP all point the same way, an NFP surprise in the opposite direction is more likely to be treated as noise or later revised **[RESEARCH HYPOTHESIS]**.

---

### A4. Growth catalysts

#### A4.1 GDP (advance, second, third estimates) — MAJOR

1. **What it measures.** Inflation-adjusted value of US final output, reported as a seasonally adjusted **annualised** quarterly rate. Components: consumption (C), investment including inventories (I), government (G), net exports (X−M). The release also carries the GDP price index and quarterly PCE/core PCE **[ESTABLISHED THEORY; VERIFIED FACT for components]** ([BEA Q1-2022](https://www.bea.gov/news/2022/gross-domestic-product-first-quarter-2022-advance-estimate)).
2. **Publisher.** BEA.
3. **Frequency and time.**
   - Advance estimate about a month after quarter-end; second and third estimates at one-month intervals.
   - **7:30 a.m. CT (8:30 a.m. ET)**.
   - Next: Q3 2026 third estimate on **Dec 23, 2026** ([BEA](https://www.bea.gov/news/schedule)) **[VERIFIED FACT]**.
4. **Official release.** bea.gov/news; schedule at [bea.gov/news/schedule](https://www.bea.gov/news/schedule).
5. **Why markets care.** It is the broadest growth measure. In practice it is well nowcast: GDPNow's final-nowcast average absolute error is 0.76 pp ([Atlanta Fed](https://www.atlantafed.org/cqer/research/gdpnow)). Surprises therefore tend to come from volatile components rather than the overall picture **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter most.**
   - **Final sales to private domestic purchasers** (C + fixed private investment; strips out inventories, trade and government). This is a widely used "core GDP" concept; BEA's own label is **[UNVERIFIED in this pass]**.
   - Consumption.
   - Business fixed investment, including AI-related equipment and IP.
   - Inventories and net exports (big, noisy swings).
   - The quarterly core PCE price index in the same release.
7. **Consensus vs model.** Compare actual to economist consensus *and* to the latest GDPNow and NY Fed Staff Nowcast. If both nowcasts sat below consensus, a "miss" vs consensus may be no surprise to the market (A1.1).
8. **Revisions.** Advance → second → third estimates, then annual updates and comprehensive revisions. An advance number can change materially. ALFRED holds every vintage ([ALFRED](https://alfred.stlouisfed.org/)). The second and third estimates are later and therefore less market-moving, consistent with the timing finding of Gilbert et al. **[EMPIRICAL FINDING]**.
9. **Stronger / weaker.**
   - Strong core demand → fewer cuts, cash-flow positive.
   - Weak headline from inventories/imports with solid core demand → largely ignored.
   - Weak core demand → growth scare.
10. **Policy and growth expectations.** Feeds the SEP growth outlook (Part B). Its quarterly core PCE can shift monthly-PCE expectations when the monthly release comes later.
11. **Participants.** Rates desks; macro funds; equity strategists. Algorithms trade the headline, then humans read the components **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Moderate. The direction depends on whether the surprise is in core demand or in noise components.
13. **NQ / ES.** Mostly a cash-flow shock. ES (more cyclical) is arguably more exposed than NQ **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Cyclicals and industrials (investment); retailers (consumption); semiconductors (equipment investment) **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - Does final sales to private domestic purchasers agree with the headline?
    - Do 2-yr yields and cyclicals vs defensives confirm the read?
    - Did GDPNow already show the number?
16. **Why the reaction can be opposite.**
    - A negative headline caused by an import surge or inventory drawdown while domestic demand is healthy.
    - Same-minute PCE or durables prints (Dec 23, 2026).
    - Overnight earnings.
17. **Misconceptions.**
    - "Two negative quarters = official recession." The NBER uses a broader definition (**[ESTABLISHED THEORY]**; the NBER page was not read).
    - "Imports reduce GDP because imports are bad." Imports are subtracted only because they are already counted inside C, I and G. This is accounting, not causation **[ESTABLISHED THEORY]**.
18. **Historical example.**
    - **Thu Apr 28, 2022, 8:30 a.m. EDT (Q1 2022 advance).** Real GDP first reported at **−1.4%** annualised. Declines were led by private inventories, exports and federal (defense) spending, plus a rise in imports. **Consumer spending and nonresidential fixed investment *increased*** ([BEA](https://www.bea.gov/news/2022/gross-domestic-product-first-quarter-2022-advance-estimate)) **[VERIFIED FACT]**.
    - Equity indexes are widely reported to have rallied that day, with Meta's earnings out the prior evening as a competing catalyst. Index moves and timestamps: **[UNVERIFIED]** in this pass.
    - *Lesson:* a "weak economic release producing an equity rally" is a category the brief asks for. Composition (healthy domestic demand) plus competing earnings news are both candidate explanations, and closing data alone cannot separate them.

#### A4.2 ISM Manufacturing PMI — MAJOR

1. **What it measures.** A diffusion index from a survey of purchasing and supply executives. The PMI is a composite of New Orders, Production, Employment, Supplier Deliveries and Inventories (composition: **[UNVERIFIED in this pass]**; ISM's report pages redirected to a login on 2026-11-29). Readings above 50 indicate expansion versus the prior month **[ESTABLISHED THEORY of diffusion indexes]**. ISM's survey panel is weighted by "each industry's contribution to Gross Domestic Product" ([ISM](https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/)) **[VERIFIED FACT]**.
2. **Publisher.** Institute for Supply Management (ISM), a private association.
3. **Frequency and time.** First business day of the month, **9:00 a.m. CT (10:00 a.m. ET)**. Next: **Tue Dec 1, 2026** ([ISM calendar](https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/)) **[VERIFIED FACT]**.
4. **Official release.** ismworld.org ISM PMI Reports. **Access note:** on 2026-11-29 the ISM PMI reports page redirected to an ISM login page **[VERIFIED FACT]**, so the full report may need a (possibly free) ISM account. Whether a free account is enough is **[UNVERIFIED]**.
5. **Why markets care.**
   - Earliest broad read of the month's business activity.
   - In the studied sample, ISM manufacturing was among the higher-impact announcements on Treasury yields per Gilbert et al. Table 2 (relative ranking as read by the fetch tool; treat as **[UNVERIFIED]** until checked in the PDF).
   - The **Prices** index is an early inflation signal.
   - **New Orders** feeds the Conference Board LEI ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) **[VERIFIED FACT]**.
6. **Components that matter most.** Headline vs 50; New Orders (and New Orders minus Inventories, a market heuristic, **trading-community belief**); Prices; Employment; respondents' comments (tariffs, AI demand).
7. **Consensus.** It exists. The regional Fed surveys (Empire, Philly, Richmond, KC, Dallas) and the S&P Global flash PMI earlier in the prior month form a model-like expectation **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** Monthly values are not revised as new data arrive. Seasonal factors are re-estimated annually (**[UNVERIFIED in this pass]**).
9. **Stronger / weaker.**
   - Higher PMI → growth positive.
   - Higher Prices → inflation worry. A hot Prices index with a weak headline is a "stagflation" print.
10. **Policy and growth expectations.** Manufacturing is a small share of the economy, but its cyclicality makes it a turning-point signal **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Rates desks; cyclical sector rotators; commodity traders **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.**
    - Strong → yields up, cyclicals and copper up, USD up.
    - Weak → the reverse.
    - The Prices index can push yields up even on a weak headline.
13. **NQ / ES.** Primarily cash-flow. In growth-scare regimes, a weak ISM can hit both indexes. Semiconductors (heavy in NQ) are economically tied to the manufacturing cycle **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Industrials, materials, chemicals, transports, semiconductors, energy **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.** Agreement across New Orders, Employment and the regional surveys; copper and the 2-yr confirming; ES cyclicals vs defensives.
16. **Why the reaction can be opposite.**
    - A sub-50 headline that is *better than expected*.
    - A weak headline whose Prices index falls (disinflation relief).
    - Competing big-cap news (e.g., a major semiconductor-specific story) on the same day.
17. **Misconceptions.**
    - "Below 50 = recession." ISM has published GDP-consistent thresholds below 50, but the specific threshold values were not verified in this pass **[UNVERIFIED]**.
    - "ISM measures levels." It measures breadth of change.
18. **Historical example.**
    - **Tue Sep 3, 2024 (Aug 2024 ISM).** A widely cited growth-scare day in which a below-50 ISM coincided with a sharp semiconductor selloff. First-reported ISM values, consensus and index moves: **[UNVERIFIED]** (ISM archive behind login; news not read in this pass).
    - Use this as a research case only after verifying it (D-003-08).

#### A4.3 ISM Services PMI — MAJOR

1. **What it measures.** A diffusion index of non-manufacturing activity: Business Activity, New Orders, Employment, Supplier Deliveries. Prices is reported separately (composition **[UNVERIFIED in this pass]**).
2. **Publisher.** ISM.
3. **Frequency and time.** Third business day, **9:00 a.m. CT (10:00 a.m. ET)**. Next: **Thu Dec 3, 2026** ([ISM calendar](https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/)) **[VERIFIED FACT]**.
4. **Official release.** ismworld.org (login-gated as above).
5. **Why markets care.** Services are the bulk of the economy and of core inflation. The **Prices** index is a timely read on services inflation **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter most.** Headline; Prices (inflation); Employment (pre-NFP labor read); New Orders.
7. **Consensus.** It exists. S&P Global's flash services PMI arrives weeks earlier and acts as a competing estimate.
8. **Revisions.** As for ISM manufacturing.
9. **Stronger / weaker.**
   - Strong activity plus hot Prices → hawkish.
   - Strong activity plus cool Prices → Goldilocks.
   - Weak activity → growth worry.
10. **Policy and growth expectations.** Feeds services-inflation persistence concerns.
11. **Participants.** Rates desks; equity macro **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** It can generate larger yield moves than ISM manufacturing when services inflation is the Fed's focus **[PLAUSIBLE INTERPRETATION]**.
13. **NQ / ES.** Through yields when Prices surprises; through growth when activity surprises.
14. **Sensitive sectors.** Consumer services, financials, real estate, transport **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.** The Prices surprise should line up with 2-yr yields and breakevens. Activity surprises should line up with cyclicals.
16. **Why the reaction can be opposite.** It is often released at 10:00 ET on days when JOLTS (also 10:00) or ADP (8:15) printed, so the combined information matters more than any single headline.
17. **Misconception.** "Services PMI and services CPI are the same thing." PMI Prices is a diffusion of firms paying *more*, not a measured price change.
18. **Historical example.**
    - **Tue Jan 7, 2025** is often cited as a day when a jump in ISM services Prices plus JOLTS lifted yields and hit Nasdaq. Figures and reaction: **[UNVERIFIED]**. Verify before use.

#### A4.4 Retail Sales (Advance Monthly Retail Trade) — MAJOR

1. **What it measures.** *Nominal* sales of retail and food-services firms, "not adjusted for price changes." It comes from a subsample of **about 4,800 firms** ([Census MARTS](https://www.census.gov/retail/marts/www/marts_current.pdf)) **[VERIFIED FACT]**.
2. **Publisher.** US Census Bureau.
3. **Frequency and time.** Monthly, mid-month, **7:30 a.m. CT (8:30 a.m. ET)**. 2027 dates e.g. Jan 15, Feb 17, Mar 16 ([Census calendar](https://www.census.gov/economic-indicators/calendar-listview.html)) **[VERIFIED FACT]**.
4. **Official release.** <https://www.census.gov/retail/marts/www/marts_current.pdf>.
5. **Why markets care.** It is the earliest monthly read on goods consumption. The "control group" feeds BEA's PCE goods estimate.
6. **Components that matter most.**
   - Headline.
   - Ex-autos.
   - Ex-autos-and-gas.
   - **Control group:** excludes autos, gasoline, building materials and food services. This definition is market/BEA convention, **[UNVERIFIED in this pass]**.
   - Nonstore (e-commerce).
   - Food services (the only services category).
   - Revisions to the prior month.
7. **Consensus.** Headline and control-group consensus exist. Because the series is nominal, strong sales can reflect inflation rather than volume. Compare with CPI goods prices **[ESTABLISHED THEORY]**.
8. **Revisions and statistical noise.**
   - The prior month(s) are revised.
   - Census publishes 90% confidence intervals. October 2026's +0.2% (±0.4%) was **not statistically significant** ("The 90 percent confidence interval includes zero") ([Census](https://www.census.gov/retail/marts/www/marts_current.pdf)) **[VERIFIED FACT]**.
   - Traders reacting to a 0.1–0.2 pp "miss" are often reacting to sampling noise **[PLAUSIBLE INTERPRETATION]**.
9. **Stronger / weaker.**
   - Strong real spending → growth positive, possibly fewer cuts.
   - Weak spending → consumer slowdown.
10. **Policy and growth expectations.** Shifts GDPNow consumption tracking within hours (GDPNow updates after major releases, per [Atlanta Fed](https://www.atlantafed.org/cqer/research/gdpnow)).
11. **Participants.** Rates desks; consumer-sector equity investors; retailers' shareholders **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Gilbert et al. place retail sales among higher-impact announcements on yields (Table 2, as read by the fetch tool; **[UNVERIFIED]** ranking). Strong prints → yields up, USD up.
13. **NQ / ES.** Mostly ES through consumer discretionary and cyclicals. NQ via Amazon and other mega-cap consumer exposure **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** XRT-type retailers, restaurants, autos, homebuilders (building materials) **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.**
    - Control group vs headline.
    - Price-adjusted reading vs CPI goods.
    - Card-spending trackers (private; not verified here).
    - Revisions.
16. **Why the reaction can be opposite.**
    - A headline beat driven by gas prices or autos.
    - A beat with a negative prior-month revision.
    - "Good news is bad news" in a hiking regime.
    - "Good news is good news" in a growth-scare regime.
17. **Misconceptions.**
    - "Retail sales = consumer spending." It is goods-heavy, and services are most of PCE.
    - "It's inflation-adjusted." It is not ([Census](https://www.census.gov/retail/marts/www/marts_current.pdf)).
18. **Historical examples.**
    - **Data-mechanics example, Tue Nov 17, 2026, 8:30 a.m. EST (Oct 2026).** Total +0.2% (±0.4%, not significant), ex-autos +0.6%, nonstore +1.2%, food services +0.2%; September unrevised at +0.8% ([Census](https://www.census.gov/retail/marts/www/marts_current.pdf)) **[VERIFIED FACT]**. Reaction: **[UNVERIFIED]**.
    - **Thu Aug 15, 2024 (July 2024)** is widely cited as a growth-scare relief day ("good news is good news"). First-reported figures and reaction: **[UNVERIFIED]**. Use the ALFRED vintage of RSAFS before relying on it.

#### A4.5 University of Michigan Consumer Sentiment (incl. expectations) — MAJOR

1. **What it measures.** Household attitudes about personal finances, business conditions and buying conditions, summarised in the Index of Consumer Sentiment and the Index of Consumer Expectations. Also includes 1-yr and 5–10-yr inflation expectations. "Each monthly survey contains approximately 50 core questions" ([UMich](https://data.sca.isr.umich.edu/survey-description.php)) **[VERIFIED FACT]**.
2. **Publisher.** University of Michigan Surveys of Consumers.
3. **Frequency and time.**
   - Preliminary mid-month (e.g., **Fri Dec 4, 2026**); final two weeks later (**Fri Dec 18, 2026**) ([2026 dates](https://data.sca.isr.umich.edu/fetchdoc.php?docid=79628)) **[VERIFIED FACT]**.
   - Time: **9:00 a.m. CT (10:00 a.m. ET)** per secondary calendars. **[UNVERIFIED from primary]**: UMich's documents give no time.
4. **Official release.** [data.sca.isr.umich.edu](https://data.sca.isr.umich.edu/survey-info.php).
5. **Why markets care.**
   - Expectations data, especially long-run inflation expectations, have influenced Fed decisions (June 2022 quote, A2.4).
   - Sentiment can lead discretionary spending, although the link is debated (**[UNVERIFIED]** strength).
6. **Components that matter most.** 5–10-yr inflation expectations; 1-yr inflation expectations; expectations index; the prelim-to-final revision.
7. **Consensus.** Consensus exists for the headline and the inflation expectations.
8. **Revisions.**
   - Prelim (~420 interviews) vs final (~1,000) ([UMich FAQ](https://data.sca.isr.umich.edu/faq.php)) **[VERIFIED FACT]**.
   - "Interviews included in preliminary releases are conducted through the Monday before the prelim data release" ([2027 dates doc](https://data.sca.isr.umich.edu/fetchdoc.php?docid=81621)) **[VERIFIED FACT]**.
   - A survey-mode change (phone to web) has been discussed publicly as affecting levels. **[UNVERIFIED in this pass]**: the pages read did not mention it.
9. **Stronger / weaker.**
   - Rising long-run inflation expectations → hawkish risk.
   - Falling sentiment with falling expectations → growth worry with less inflation risk.
10. **Policy and growth expectations.** Mostly through the inflation-expectations channel (Fed credibility).
11. **Participants.** Rates desks; Fed watchers **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually modest. Larger when the inflation-expectations components surprise in an inflation-focused regime **[PLAUSIBLE INTERPRETATION]**.
13. **NQ / ES.** Through yields if expectations surprise.
14. **Sensitive sectors.** Consumer discretionary **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.** NY Fed SCE ([NY Fed](https://www.newyorkfed.org/microeconomics/sce)) and market breakevens ([FRED](https://fred.stlouisfed.org/series/T10YIE)) moving the same way.
16. **Why the reaction can be opposite.**
    - A small prelim sample.
    - Partisan swings in responses (**[UNVERIFIED]** magnitude).
    - It often prints at 10:00 ET on Fridays after a 7:30 CT release that dominates.
17. **Misconceptions.**
    - "Sentiment = spending." Households often spend despite gloomy sentiment (the "vibecession" debate; **[UNVERIFIED]** formal citation).
    - The prelim is not the final.
18. **Historical example.**
    - **Fri June 10, 2022.** The preliminary June 2022 UMich release came out the same day as May 2022 CPI, which BLS first reported at **+1.0% m/m, 8.6% y/y; core +0.6%, 6.0%** ([BLS archive](https://www.bls.gov/news.release/archives/cpi_06102022.htm)) **[VERIFIED FACT]**.
    - At the June 15, 2022 press conference, Powell called the preliminary Michigan reading "quite eye-catching" and named inflation expectations and "the CPI reading" as the reasons for 75 bp ([transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf)) **[VERIFIED FACT]**.
    - UMich's first-reported June 2022 prelim values and that day's market reaction: **[UNVERIFIED]**.
    - *Lesson:* a "minor" survey became a policy catalyst because of the regime, and its effect is entangled with CPI released the same morning.

#### A4.6 Conference Board Consumer Confidence Index — MAJOR

1. **What it measures.** Consumer attitudes in three parts:
   - **Present Situation Index**: current business and labor conditions.
   - **Expectations Index**: six-month outlook.
   - **Labor differential**: "jobs plentiful" minus "jobs hard to get."

   It is based on a survey with a stated cutoff date ([CB](https://www.conference-board.org/topics/consumer-confidence)) **[VERIFIED FACT]**.
2. **Publisher.** The Conference Board (private, nonprofit).
3. **Frequency and time.** Monthly, normally the last Tuesday, **9:00 a.m. CT (10:00 a.m. ET)**. Next: **Tue Dec 22, 2026, 10 a.m. ET** (moved ahead of the holiday) ([CB](https://www.conference-board.org/topics/consumer-confidence)) **[VERIFIED FACT]**.
4. **Official release.** <https://www.conference-board.org/topics/consumer-confidence>.
5. **Why markets care.** It is more labor-oriented than UMich. The labor differential is a timely household view of the job market **[PLAUSIBLE INTERPRETATION]**. Average consumer expectations for business conditions are an LEI component ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) **[VERIFIED FACT]**.
6. **Components that matter most.** Labor differential; Expectations Index; inflation expectations (CB publishes one; **[UNVERIFIED in this pass]**).
7. **Consensus.** It exists. Large monthly swings make the surprise noisy.
8. **Revisions.** The prior month is commonly revised in the next release (**[UNVERIFIED in this pass]**). The headline is "preliminary," with the survey cutoff stated (e.g., "The cutoff date for the preliminary results was November 17").
9. **Stronger / weaker.**
   - A rising labor differential → tighter labor market.
   - A falling Expectations Index → possible spending slowdown.
10. **Policy and growth expectations.** Second-order. Mainly a labor-signal cross-check.
11. **Participants.** Economists; rates desks for the labor read **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually small.
13. **NQ / ES.** Small. More relevant to ES consumer names.
14. **Sensitive sectors.** Consumer discretionary, retailers **[PLAUSIBLE INTERPRETATION]**.
15. **Confirming / contradicting evidence.** Labor differential vs claims and the unemployment rate; expectations vs UMich.
16. **Why the reaction can be opposite.** The 10:00 ET slot is often shared with JOLTS, Case-Shiller (9:00), Richmond Fed or other releases, so mixed signals are common.
17. **Misconception.** "Confidence = spending."
18. **Historical examples.**
    - **Tue Nov 24, 2026.** CCI rose 11.4 points to **103.3** (1985=100); Present Situation 132.8 (+13.7); Expectations 83.6 (+9.9); labor differential +12.4% (+7.6 pts); cutoff Nov 17 ([CB](https://www.conference-board.org/topics/consumer-confidence)) **[VERIFIED FACT]**.
    - **Tue Sep 29, 2026.** CCI −6.7 to 81.9; Expectations 63.6; labor differential +1.7% ([reproduction of the CB release on fedprimerate.com](https://fedprimerate.com/docs/Conference-Board/Fed-Prime-Rate---Conference-Board---CONSUMER---CONFIDENCE---INDEX---SEPTEMBER---2026.pdf)) **[VERIFIED FACT, secondary copy]**.
    - Market reactions on both days: **[UNVERIFIED]**.
    - *Lesson:* very large month-to-month swings (−6.7 then +11.4 within two months) show why a single survey print deserves less weight than its trend and its agreement with hard data **[PLAUSIBLE INTERPRETATION]**.

#### A4.7 Other growth releases (minor)

| Release | What it measures | Publisher | Freq. / CT time | Official URL | Why it matters | Key component / note |
|---|---|---|---|---|---|---|
| S&P Global US PMI (flash, final) | Manufacturing and services PMIs; diffusion | S&P Global | Flash ~3rd–4th week; finals 1st/3rd business day; **8:45 a.m. CT** (A0) | [pmi.spglobal.com](https://www.pmi.spglobal.com/Public/Release/ReleaseDates) | Flash is the earliest monthly read, which matters under the timing finding **[EMPIRICAL FINDING basis: Gilbert et al.]** | Flash services; output prices |
| Industrial Production & Capacity Utilization | Real output of manufacturing, mining, utilities | Federal Reserve Board (G.17) | Monthly, **8:15 a.m. CT** (9:15 ET inferred); annual revision at noon ([Fed G.17](https://www.federalreserve.gov/releases/g17/)) | federalreserve.gov/releases/g17 | Hard-data check on ISM | Manufacturing output; capacity utilization. 2026 annual revision Nov 24 |
| Durable Goods (advance) | New orders/shipments of durables | Census | Monthly, **7:30 a.m. CT**; Oct 2026 released Nov 25 ([Census](https://www.census.gov/manufacturing/m3/adv/pdf/durgd.pdf)) | census.gov/manufacturing/m3 | Business-investment signal | **Nondefense capital goods ex-aircraft** orders (capex proxy) and shipments (GDP input). Oct 2026: core orders +1.2%, shipments +0.6% **[VERIFIED FACT]**. Note: "not a probability sample"; new orders exclude semiconductors **[VERIFIED FACT]** |
| Factory Orders (full M3) | Full manufacturers' report incl. nondurables | Census | **9:00 a.m. CT** (e.g., Jan 7, 2027) ([Census](https://www.census.gov/economic-indicators/calendar-listview.html)) | census.gov | Revises durables | Revised core capex |
| Regional Fed manufacturing: **Empire** (NY Fed) | NY manufacturers, ~100 responses; headline general business conditions is "a distinct question" | FRBNY | ~15th–17th, **7:30 a.m. CT** ([NY Fed](https://www.newyorkfed.org/survey/empire/empiresurvey_overview)) | newyorkfed.org | First survey of the month | Headline, prices paid, new orders |
| **Philly Fed** | Third District manufacturers; diffusion indexes since 1968 | FRB Philadelphia | Third Thursday, **7:30 a.m. CT** ([Philly Fed](https://www.philadelphiafed.org/surveys-and-data/regional-economic-analysis/manufacturing-business-outlook-survey)) | philadelphiafed.org | Second survey; co-moves with ISM **[PLAUSIBLE INTERPRETATION]** | Current activity, new orders, prices paid, 6-month outlook |
| **Richmond Fed** | Fifth District composite | FRB Richmond | Monthly; time **[UNVERIFIED]** | [richmondfed.org](https://www.richmondfed.org/region_communities/regional_data_analysis/surveys/manufacturing) | Late-month ISM input | Composite index |
| **Kansas City Fed** | Tenth District | FRB KC | Monthly; time **[UNVERIFIED]** | [kansascityfed.org](https://www.kansascityfed.org/surveys/manufacturing-survey/) | Energy/agriculture exposure | Composite; prices |
| **Dallas Fed TMOS** | Texas manufacturing balance indexes | FRB Dallas | Usually last Monday, **9:30 a.m. CT** ([Dallas Fed](https://www.dallasfed.org/research/surveys/tmos)) | dallasfed.org | Energy-heavy region | Production, general business activity |
| **Chicago PMI** | Chicago-area business barometer | ISM-Chicago/MNI | Last business day; **[UNVERIFIED]** time | not read | Final pre-ISM read | Headline |
| Housing starts and permits | New residential construction | Census/HUD | **7:30 a.m. CT** (e.g., Jan 20, 2027) | [Census calendar](https://www.census.gov/economic-indicators/calendar-listview.html) | Rate-sensitive leading activity; **permits are an LEI component** ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) | Single-family permits |
| New home sales | Sales of new single-family homes | Census/HUD | **9:00 a.m. CT** (e.g., Jan 27, 2027) | Census calendar | Builder demand; volatile with large revisions **[PLAUSIBLE INTERPRETATION]** | Months' supply |
| Existing / pending home sales | Resales; contract signings | NAR (private) | **[UNVERIFIED]** times | not read | Housing turnover; mortgage-rate sensitivity | Median price; inventory |
| Case-Shiller / FHFA HPI | Repeat-sales house prices (lagged ~2 months) | S&P DJI (Cotality) / FHFA | **[UNVERIFIED]** times | not read | Shelter-inflation pipeline (house prices lead OER with a lag, **[PLAUSIBLE INTERPRETATION]**) | 20-city y/y |
| Construction spending | Value of construction put in place | Census | **9:00 a.m. CT** (e.g., Jan 4, 2027) | Census calendar | GDP structures input | Nonresidential (data centers) |
| Advance Economic Indicators | Advance goods trade, wholesale and retail inventories | Census | **7:30 a.m. CT** (e.g., Jan 27, 2027) | Census calendar | Moves GDP nowcasts (GDPNow updates after it) **[PLAUSIBLE INTERPRETATION]** | Goods trade balance |
| International trade (goods & services) | Exports and imports | BEA/Census | **7:30 a.m. CT**; Oct 2026 data on Dec 8, 2026 ([BEA](https://www.bea.gov/news/schedule)) | bea.gov | Tariff effects; GDP net exports | Imports by country |
| Conference Board LEI | 10-component composite | Conference Board | Monthly, **9:00 a.m. CT**; next Dec 18, 2026 ([CB LEI](https://www.conference-board.org/topics/us-leading-indicators)) | conference-board.org | Turning-point gauge; "typically leads turning points by about seven months" | Recession signal = 6-month diffusion ≤50 **and** 6-month annualised growth below −4.3% **[VERIFIED FACT]**. Oct 2026: −0.3% to 99.3 |
| NFIB Small Business Optimism | Small-firm conditions | NFIB | 2nd Tuesday; **[UNVERIFIED]** time | not read | Small-cap-relevant sentiment, price plans | Uncertainty index |
| Personal income & spending | — | BEA | Covered in A2.3 | — | — | Real spending, saving rate |
| Productivity & ULC | — | BLS | Covered in A2.4 | — | — | — |

**Interpretation notes for the minor group.**
- **Survey sequencing.** Empire → Philly → S&P flash → Richmond/KC/Dallas → Chicago → ISM. Each survey updates the implicit expectation for ISM, so an ISM "surprise" vs consensus may not be a surprise vs what the regionals showed. **[RESEARCH HYPOTHESIS]**: a regional-survey average explains part of the ISM surprise.
- **Capex proxy.** Core capex orders drive investment nowcasts more than headline durables. Headline durables swing on aircraft orders **[PLAUSIBLE INTERPRETATION]**.
- **LEI limits.** The LEI contains the S&P 500 and the yield spread ([CB](https://www.conference-board.org/topics/us-leading-indicators)), so using the LEI to "predict" stocks is partly circular **[ESTABLISHED THEORY]**.
- **Housing.** A single month's housing print rarely moves NQ/ES. Housing sectors (homebuilders, mortgage REITs) react more to mortgage rates, i.e., to the CPI/NFP-driven yield move, than to housing data themselves **[PLAUSIBLE INTERPRETATION]**.

---

### A5. Putting it together on a release morning (procedural, not predictive)

1. **Night before.** List every release in the 7:15 / 7:30 / 8:45 / 9:00 CT slots (A0). Note the consensus, the nowcast (Cleveland, GDPNow, NY Fed), and the market-implied path (FedWatch, Part B). Write down which component would change your read, e.g., "core services ex-shelter" or "the two-month NFP revision".
2. **At the print.** Read component and revision lines before reacting to the headline. In the first minutes, note the sign of the move in 2-yr yields, the USD and NQ/ES (A1.2 diagnostic).
3. **7:30–8:30 CT.** Thin overnight liquidity. Note whether the move holds into the cash open (D-003-06).
4. **Post-open.** Look for confirmation across sectors and breadth (D-003-04). Then check the second wave of releases (8:45 / 9:00 CT).
5. **Journal.** Log the first-reported values (archive the release PDF), consensus, nowcast, the first 5-minute and 60-minute NQ/ES moves, and the competing catalysts. These feed the hypotheses in A6.

### A6. Research hypotheses for Kevin (testable; none is a verified edge)

- **H1 [RESEARCH HYPOTHESIS]:** The NQ/ES ratio of 30-minute absolute returns is higher on CPI days than on retail-sales days, because CPI is a discount-rate shock and retail sales a cash-flow shock. Data: intraday futures on release days; surprise = actual − consensus.
- **H2 [RESEARCH HYPOTHESIS]:** On NFP days, the *revision-adjusted* surprise (headline surprise + net two-month revision) explains 2-yr yield moves better than the headline surprise alone.
- **H3 [RESEARCH HYPOTHESIS]:** The sign of the equity response to a positive growth surprise flips with the regime, proxied by whether the fed funds futures path implies hikes vs cuts. This replicates Elenev et al. at intraday frequency on ES.
- **H4 [RESEARCH HYPOTHESIS]:** CPI surprises measured against the Cleveland Fed nowcast predict 30-minute ES returns better than surprises measured against economist consensus.
- **H5 [RESEARCH HYPOTHESIS]:** Pre-release drift (−30 to 0 min) in ES before 9:00 CT survey releases (ISM, UMich, CB) has the same sign as the post-release move more often than chance (cf. Kurov et al.).
- **H6 [RESEARCH HYPOTHESIS]:** Since August 2025, the 2-yr yield response per standard-deviation NFP surprise is smaller than in 2015–2019, consistent with a data-quality discount (A1.5).

---

### Key takeaways

- The market trades the **surprise vs the expectation that was actually priced**. Compare first-reported data with consensus, nowcasts (Cleveland, GDPNow, NY Fed) *and* market-implied pricing. A "hot" print can be a relief if the nowcast was hotter **[PLAUSIBLE INTERPRETATION]**.
- **Composition and revisions can matter more than headlines** **[PLAUSIBLE INTERPRETATION]**; this comes from examples, not a measured frequency. NFP Aug 1, 2025: +73k headline but −258k revisions. PPI July 2025: half of the services jump was trade margins. Retail sales Oct 2026: +0.2% was statistically insignificant **[VERIFIED FACT]** (the examples).
- The equity sign of the same surprise is **regime-dependent**: bad unemployment news helps stocks in expansions and hurts in contractions; reaction sizes shrink late in expansions as the Fed reaction function dominates **[EMPIRICAL FINDING]** (Boyd et al.; Elenev et al.).
- **Timing drives impact.** NFP has the largest measured yield impact, and early releases matter more than later, more accurate ones **[EMPIRICAL FINDING]** (Gilbert et al.).
- **CPI is the market's inflation day; PCE is the Fed's target.** Formula, weight and scope differences make CPI → PCE translation (via PPI components) a real part of the reaction **[VERIFIED FACT]** (BEA; Fed).
- **2025–26 data-quality regime.** Missing October 2025 data mean no official y/y CPI for October 2026, no October 2026 Atlanta Fed wage-tracker release, a modified birth-death model, and a −911k benchmark for March 2025. Check what a headline number actually is **[VERIFIED FACT]**.
- **Same-minute stacks** (e.g., Dec 23, 2026: GDP, PCE and durables at 7:30 CT) and competing corporate news make single-cause attribution unreliable without component-level timing evidence.
- Several commonly cited "classic" reaction days (ISM Sep 3, 2024; claims Aug 8, 2024; retail Aug 15, 2024; ADP Jul 6, 2023; GDP Apr 28, 2022 market moves) remain **[UNVERIFIED]** in this pass. Verify via ALFRED vintages and timestamped sources before using them as case studies.

### Incomplete / research gaps

- **Search and fetch budgets ran out** partway through research: web search hit its per-turn cap, then WebFetch hit its per-hour cap. Items left **[UNVERIFIED]** as a result:
  - Release times for UMich (publisher), Chicago PMI, Richmond and KC Fed surveys, NAR existing/pending home sales, Case-Shiller, FHFA, NFIB and Challenger.
  - ISM PMI composition and published GDP-threshold values (ISM pages behind login).
  - The retail-sales control-group definition from Census.
  - ADP–BLS correlation evidence.
  - PPI→PCE component mapping (BEA methodology).
- **Historical reactions without verified timestamps:** PPI Aug 14, 2025; PCE Dec 20, 2024; NFP Jan 10, 2025; JOLTS Sep 4, 2024; claims Aug 8, 2024; ADP Jul 6, 2023; GDP Apr 28, 2022 (equity moves); GDP Q1 2025 advance (fetch failed); ISM mfg Sep 3, 2024; ISM services Jan 7, 2025; retail Aug 15, 2024; UMich June 10, 2022 (UMich values); CB Nov 24 and Sep 29, 2026.
- **Not done:** minute-level futures timestamps for any example. Closing moves come from secondary news sources (CBS, Fortune/AP, PBS/AP, Kiplinger, NBC) and are labelled as such.
- The 2026 Conference Board inflation-expectations series, UMich survey-mode change effects, and CPS population-control timing were not checked.

### Sources

All accessed 2026-11-29.

**Schedules and release times**
- https://www.bls.gov/schedule/news_release/ — BLS release calendar (Nov 2026 view; times ET).
- https://www.bls.gov/schedule/2026/12_sched.htm — BLS December 2026 schedule (CPI Dec 10, PPI Dec 15, NFP Dec 4, JOLTS Dec 1, etc.).
- https://www.bea.gov/news/schedule — BEA schedule (GDP third estimate and PIO on Dec 23, 2026; trade Dec 8).
- https://www.census.gov/economic-indicators/calendar-listview.html — Census economic indicator calendar (2027 dates/times).
- https://ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/ — ISM 2026 release dates; 10:00 a.m. statement.
- https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/ — ISM PMI overview; panel weighting.
- https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/ — redirected to ISM login (access observation).
- https://www.pmi.spglobal.com/Public/Release/ReleaseDates — S&P Global PMI calendar (13:45 UTC).
- https://mediacenter.adp.com/2025-10-28-ADP-Announces-National-Employment-Report-Preliminary-Estimate-Publicly-Available-on-a-Weekly-Cadence — ADP weekly preliminary estimate; monthly NER timing.
- https://data.sca.isr.umich.edu/faq.php — UMich sample sizes.
- https://data.sca.isr.umich.edu/survey-info.php — UMich survey information index.
- https://data.sca.isr.umich.edu/fetchdoc.php?docid=79628 — UMich 2026 release dates.
- https://data.sca.isr.umich.edu/fetchdoc.php?docid=81621 — UMich 2027 release dates; prelim interview cutoff.
- https://data.sca.isr.umich.edu/survey-description.php — UMich survey description.
- https://investinglive.com/news/university-of-michigan-consumer-sentiment-final-numbers-to-be-released-at-10-am-et-20240524/ — secondary note of 10 a.m. ET UMich time (search result only).
- https://www.conference-board.org/topics/consumer-confidence — CB CCI Nov 2026 release; next release time.
- https://fedprimerate.com/docs/Conference-Board/Fed-Prime-Rate---Conference-Board---CONSUMER---CONFIDENCE---INDEX---SEPTEMBER---2026.pdf — secondary reproduction of CB Sep 2026 release.
- https://www.conference-board.org/topics/us-leading-indicators — CB LEI components, signal rule, next release.
- https://www.federalreserve.gov/releases/g17/ — Industrial production release times/dates.
- https://www.newyorkfed.org/survey/empire/empiresurvey_overview — Empire State survey overview.
- https://www.philadelphiafed.org/surveys-and-data/regional-economic-analysis/manufacturing-business-outlook-survey — Philly Fed MBOS calendar.
- https://www.dallasfed.org/research/surveys/tmos — Dallas Fed TMOS publishing time.
- https://www.kansascityfed.org/surveys/manufacturing-survey/ — KC Fed survey page (no time found).
- https://www.richmondfed.org/region_communities/regional_data_analysis/surveys/manufacturing — Richmond Fed survey page (no time found).

**Release texts (first-reported data)**
- https://www.bls.gov/news.release/cpi.nr0.htm — Oct 2026 CPI; missing y/y; seasonal-factor notes.
- https://www.bls.gov/cpi/factsheets/approximating-missing-data.htm — BLS on approximating missing CPI data.
- https://www.bls.gov/news.release/archives/cpi_09132022.htm — Aug 2022 CPI, first reported.
- https://www.bls.gov/news.release/archives/cpi_11102022.htm — Oct 2022 CPI, first reported.
- https://www.bls.gov/news.release/archives/cpi_06102022.htm — May 2022 CPI, first reported.
- https://www.bls.gov/news.release/archives/ppi_08142025.htm — July 2025 PPI, first reported.
- https://www.bls.gov/news.release/empsit.nr0.htm — Oct 2026 Employment Situation.
- https://www.bls.gov/news.release/archives/empsit_08022024.htm — July 2024 jobs, first reported.
- https://www.bls.gov/news.release/archives/empsit_08012025.htm — July 2025 jobs, first reported, with −258k revisions.
- https://www.bls.gov/news.release/archives/empsit_01102025.htm — Dec 2024 jobs, first reported.
- https://www.bls.gov/news.release/archives/jolts_09042024.htm — July 2024 JOLTS, first reported.
- https://www.bls.gov/web/empsit/cesbd.htm — CES birth-death model and 2026 modification.
- https://www.bls.gov/news.release/archives/prebmk_09092025.htm — preliminary benchmark −911k (Mar 2025).
- https://www.bls.gov/news.release/prebmk.nr0.htm — preliminary benchmark −79k (Mar 2026).
- https://www.bls.gov/eci/ — ECI overview, latest and next release.
- https://www.dol.gov/ui/data.pdf — DOL weekly claims release (Nov 25, 2026), definitions, seasonal notes.
- https://alfred.stlouisfed.org/ — ALFRED vintage archive description.
- https://alfred.stlouisfed.org/series?seid=ICSA — initial claims series page (latest values, definition).
- https://fred.stlouisfed.org/series/T10YIE — 10-yr breakeven definition.
- https://www.bea.gov/data/personal-consumption-expenditures-price-index — PCE price index overview.
- https://www.bea.gov/help/faq/555 — PCE vs CPI differences (formula, weight, scope).
- https://www.bea.gov/news/2024/personal-income-and-outlays-november-2024 — Nov 2024 PIO, first reported.
- https://www.bea.gov/news/2022/gross-domestic-product-first-quarter-2022-advance-estimate — Q1 2022 advance GDP, first reported.
- https://www.census.gov/retail/marts/www/marts_current.pdf — Oct 2026 advance retail sales; sample; CIs.
- https://www.census.gov/retail/index.html — Census retail overview (little detail).
- https://www.census.gov/manufacturing/m3/adv/pdf/durgd.pdf — Oct 2026 advance durable goods.

**Fed communications and models**
- https://www.federalreserve.gov/faqs/economy_14400.htm — 2% goal measured by PCE.
- https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf — Powell on the prelim Michigan reading and 75 bp.
- https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting — Cleveland Fed nowcast inputs, timing, accuracy claims.
- https://www.atlantafed.org/cqer/research/gdpnow — GDPNow description and accuracy.
- https://www.newyorkfed.org/research/policy/nowcast — NY Fed Staff Nowcast page (interactive; little text).
- https://libertystreeteconomics.newyorkfed.org/2023/09/reintroducing-the-new-york-fed-staff-nowcast — NY Fed nowcast method, weekly Friday cadence.
- https://www.atlantafed.org/chcs/wage-growth-tracker — Atlanta Fed Wage Growth Tracker method; no Oct 2026 release.
- https://www.newyorkfed.org/microeconomics/sce — NY Fed SCE description.

**Research**
- https://www.federalreserve.gov/econres/feds/is-the-intrinsic-value-of-macroeconomic-news-announcements-related-to-their-asset-price-impact.htm — Gilbert et al. abstract (timing).
- https://www.federalreserve.gov/econresdata/feds/2015/files/2015046r1pap.pdf — Gilbert et al. paper (NFP largest yield impact).
- https://www.nber.org/papers/w8092 — Boyd, Hu & Jagannathan (state-dependent unemployment news).
- https://ideas.repec.org/a/eee/jfinec/v153y2024ics0304405x24000138.html — Elenev, Law, Song & Yaron, "Fearing the Fed" (JFE 2024).
- https://ideas.repec.org/p/fip/fedgfe/2025-07.html — Modugno & Palazzo, FEDS 2025-007.
- https://econpapers.repec.org/RePEc:cup:jfinqa:v:54:y:2019:i:01:p:449-479_00 — Kurov et al., pre-announcement drift (JFQA 2019).
- https://ideas.repec.org/a/cup/jfinqa/v48y2013i02p343-375_00.html — Savor & Wilson, announcement-day premium (JFQA 2013).

**News (secondary; used only for reactions and timestamps)**
- https://www.nbcnews.com/business/markets/stock-market-open-to-close-september-13-rcna47504 — Sep 13, 2022 CPI expectations; intraday moves.
- https://www.cbsnews.com/news/stocks-down-us-inflation-report-2022-09-13 — Sep 13, 2022 index moves (updated 6:50 PM EDT).
- https://www.npr.org/2022/11/10/1135755585/inflation-prices-october-stocks-economy — Nov 10, 2022 CPI reaction.
- https://fortune.com/2022/11/10/stock-market-best-day-in-two-years-sp-dow-jones-nasdaq/ — Nov 10, 2022 closes and yields (AP; 7:26 PM ET).
- https://www.kiplinger.com/investing/stocks/stock-market-today-dow-sinks-611-points-on-rising-recession-fears — Aug 2, 2024 closes, consensus, Sahm rule, earnings.
- https://www.pbs.org/newshour/economy/wall-street-slumps-and-bond-yields-sink-following-weak-hiring-numbers-and-new-tariffs — Aug 1, 2025 closes, yields, tariffs, BLS commissioner.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202211 — Treasury daily par yield curve, Nov 2022 (official 2y/10y closes for Nov 9–10, 2022; added in cross-file audit, accessed 2026-11-29).


---

## PART B — Monetary policy, liquidity, Treasury and unscheduled catalysts

**Scope of Part B.** Brief §3 groups "Monetary policy and liquidity", "Treasury markets" and "Unscheduled", plus extra catalysts the brief did not list (foreign central banks, CFTC Commitments of Traders, Treasury FX report, sovereign rating actions, Jackson Hole, Humphrey-Hawkins, elections). The economic data releases (CPI, NFP, GDP, ISM and so on) are in Part A of this file. Options and dealer-hedging mechanics around these events are in D-003-05-options-and-futures-mechanics.md. Time-of-day behaviour is in D-003-06-intraday-market-behavior.md. Cross-asset transmission is in D-003-04-intermarket-and-sector-rotation.md. Full case-study write-ups are in D-003-08-historical-case-studies.md.

**How to use it.**
1. Start with §B1, the timing table: when each event hits, in Central Time.
2. Read §B2, the liquidity plumbing primer. It sits underneath half of the catalysts here.
3. Use §B3 as a reference card per catalyst. Each one has the same 18 numbered items as brief §4, so you can compare catalysts item by item.
4. §B4 covers the minor catalysts in table form.

**Evidence labels** (common-rules §4):
- **[VERIFIED FACT]**: checked this session against a primary or official page. News sources are marked "secondary".
- **[EMPIRICAL FINDING]**: from a cited study or dataset.
- **[ESTABLISHED THEORY]**: textbook mechanism or accounting identity.
- **[MODEL ASSUMPTION]**: an assumption built into a tool or model.
- **[PLAUSIBLE INTERPRETATION]**: reasoned but untested.
- **[UNVERIFIED]**: not confirmed this session.
- **[RESEARCH HYPOTHESIS]**: a testable claim for Kevin to check.

**Time-zone note.** US Eastern and US Central both switch to daylight time on the same dates. So every US-published time is CT = ET − 1 hour, all year. The exceptions are foreign central banks: Europe and the UK change clocks on different dates from the US, and Japan has no DST. For about 2–3 weeks each March and about 1 week each late October/early November, the gap between US Central and Frankfurt or London is one hour shorter than usual **[ESTABLISHED THEORY]** (calendar rule; the exact dates change each year).

---

### B0. Regime snapshot (as of the week ending 27 Nov 2026)

This snapshot matters because the same catalyst reads differently in a tightening regime with an energy shock than in an easing regime. Every item below was read this session.

| Item | Latest reading | Source / label |
|---|---|---|
| Fed funds target range | 3.75–4.00%. Raised 25 bp on 16 Sep 2026 (vote 12–0), then held on 28 Oct 2026 (vote 10–2; Cook and Hammack dissented in favour of a hike) | [Sep 16 statement](https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm), [Oct 28 statement](https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm) **[VERIFIED FACT]** |
| Path before that | Cut to 3.75–4.00 on 29 Oct 2025, then to 3.50–3.75 on 10 Dec 2025 (three dissents) | [Oct 29 2025](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm), [Dec 10 2025](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251210a.htm) **[VERIFIED FACT]** |
| Chair | Kevin Warsh. He chaired the 17 Jun, 16 Sep and 28 Oct 2026 press conferences. Powell was chair at the Dec 2025 meeting | [Oct 2026 transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf) **[VERIFIED FACT]** (date he took office not checked: **[UNVERIFIED]**) |
| Communication stance | Warsh: "I don't believe in forward guidance, absent exigent circumstances, absent a crisis." Jackson Hole, 28 Aug 2026: "a quieter Fed … is better able to meet its objectives" | [Oct transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf), [Warsh JH speech](https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf) **[VERIFIED FACT]** |
| Sep 2026 dot medians | 2026: 4.1. 2027: 4.1. 2028: 3.9. Longer run: 3.2. June 2026 medians were 3.8 / 3.6 / 3.4 / 3.1 | [SEP table](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm) **[VERIFIED FACT]** |
| Inflation (staff estimate in the Oct minutes) | Sep 2026 PCE 3.6% y/y, core PCE ~3.1%. Energy is the driver; minutes cite "refined fuel supply constraints" | [Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm) **[VERIFIED FACT]** |
| Geopolitics | A Middle East conflict, described as "the Iran war" in a reporter's question at the 17 Jun 2026 press conference, is cited as a source of uncertainty | [Jun 2026 transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20260617.pdf) **[VERIFIED FACT]**; oil price levels **[UNVERIFIED]** |
| Administered rates | IORB 3.90%. Primary credit 4.0%. Standing repo minimum bid 4.0%. ON RRP 3.75% with a $160 bn per-counterparty cap | [Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm) **[VERIFIED FACT]** |
| Fed balance sheet, Wed 25 Nov 2026 | Total assets $6.732 tn. Reserves $2.929 tn. TGA $923.6 bn. Reverse repos (all, including the foreign official pool) $327.1 bn. Primary credit $8.9 bn. Standing repo ~$0 | [H.4.1, 27 Nov 2026](https://www.federalreserve.gov/releases/h41/current/) **[VERIFIED FACT]** |
| Reserve management purchases (RMPs) | $40 bn/month from 12 Dec 2025. Set to **zero** for the purchase period discussed in the Oct 2026 minutes; the pace is "not on a preset course" | [NY Fed op. policy](https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a), [Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm) **[VERIFIED FACT]** |
| Treasury curve, 27 Nov 2026 (par) | 3-month 4.35%. 2-year 4.69%. 10-year 4.94%. 30-year 5.33%. So 2s10s ≈ +25 bp and 3m10y ≈ +59 bp | [Treasury par curve, Nov 2026](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611) **[VERIFIED FACT]** (spreads computed by me) |
| Real yields, 27 Nov 2026 (TIPS par) | 5-year 2.58%. 10-year 2.79%. 30-year 3.19%. Nominal 10y minus real 10y ≈ 2.15 pp, a rough breakeven | [Treasury real curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202611) **[VERIFIED FACT]**. The breakeven is a rough difference of par yields, not the official breakeven series **[PLAUSIBLE INTERPRETATION]** |
| Treasury cash plan | End-Dec TGA assumption $850 bn. TGA could peak near $1.025 tn (±$50 bn) in late Nov and late Jan | [Refunding statement, 4 Nov 2026](https://home.treasury.gov/news/press-releases/sb0678) **[VERIFIED FACT]** |
| Next FOMC | 8–9 Dec 2026, with an SEP. Statement Wed 9 Dec | [FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) **[VERIFIED FACT]** |
| 2027 calendar oddity | The 2027 FOMC dates on the calendar page carry **no SEP asterisks**, and 26–27 Oct 2027 is labelled a "Monetary Policy Strategy Meeting." It is unclear whether this means the SEP is changing or is simply not marked yet | [FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) **[VERIFIED FACT]** that no asterisks appear. Meaning **[UNVERIFIED]** |

**Regime read [PLAUSIBLE INTERPRETATION].** These conditions interact:
- the Fed hiking again after cutting in late 2025;
- inflation driven by energy;
- a 10-year near 5%;
- a chair who rejects forward guidance.

Together they make scheduled Fed events *less pre-signalled* than in the 2010s–2024 regime. The usual "the Fed never surprises" heuristic is weaker now. That raises the information content of statements, press conferences and data (see §B3.1 item 16).

---

### B1. Master timing table (US Central Time)

ET and CT shift together, so CT = ET − 1h all year.

| Catalyst | Day / frequency | Time CT (ET) | Official source | Label |
|---|---|---|---|---|
| FOMC statement + implementation note | 8 scheduled meetings a year; day 2 of the meeting | **1:00 p.m. CT** (2:00 p.m. ET) | [FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm); the time is stamped on the [Oct 2026 release](https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm) | **[VERIFIED FACT]** |
| SEP / dot plot | Mar, Jun, Sep, Dec in 2025–26 | Released with the statement | [Calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) | Months **[VERIFIED FACT]**. Exact release time **[UNVERIFIED]** this session (convention: with the statement) |
| Chair press conference | Every scheduled meeting | **1:30 p.m. CT** (2:30 p.m. ET), by convention | Transcripts on federalreserve.gov | **[UNVERIFIED]** this session. The Oct 2026 transcript says only "this afternoon" |
| FOMC minutes | 3 weeks after each decision | **1:00 p.m. CT** (2:00 p.m. ET) | [Calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm); time on the [Apr 9 2025 release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20250409a.htm) | **[VERIFIED FACT]**. Next: Dec 8–9 minutes, date not yet listed |
| Fed blackout period | Starts 00:00 ET on the second Saturday before a meeting. Ends 11:59 p.m. ET the day after the meeting | — | [FOMC external communications policy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_ExtCommunicationParticipants.pdf) | **[VERIFIED FACT]** |
| H.4.1 (Fed balance sheet, reserves, TGA, reverse repos, discount window) | Weekly, Thursday | **3:30 p.m. CT** (4:30 p.m. ET), "generally". Moves to the next business day on federal holidays | [H.4.1](https://www.federalreserve.gov/releases/h41/) | **[VERIFIED FACT]** |
| Daily Treasury Statement (TGA, receipts, issuance) | Daily, one business-day lag | By **3:00 p.m. CT** (4:00 p.m. ET), covering the prior business day | [Treasury cash & debt forecasting page](https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/cash-and-debt-forecasting/) | **[VERIFIED FACT]** |
| ON RRP operation | Daily | 11:45 a.m.–12:15 p.m. CT (12:45–1:15 p.m. ET). Results published after the operation closes | [NY Fed RRP FAQ](https://www.newyorkfed.org/markets/rrp_faq) | **[VERIFIED FACT]**. Exact results time not stated |
| Standing repo (SRP) operations | Daily, twice | 7:15–7:30 a.m. CT and 12:30–12:45 p.m. CT (8:15–8:30 a.m. and 1:30–1:45 p.m. ET) | [NY Fed SRP FAQ (16 Sep 2026)](https://www.newyorkfed.org/markets/repo-agreement-ops-faq) | **[VERIFIED FACT]** |
| Treasury coupon auction (bid deadline = result moment) | See tentative schedule | Competitive close usually **12:00 p.m. CT** (1:00 p.m. ET). On days with two auctions, one closes at **10:30 a.m. CT** (11:30 a.m. ET). Non-competitive bids close at 10:00 a.m. CT (11:00 a.m. ET) or 11:00 a.m. CT (12:00 p.m. ET) | [Closing-times notice, 23 Apr 2026](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/SPL_20260423_1.pdf); [3-yr announcement, Jan 2026](https://treasurydirect.gov/instit/annceresult/press/preanre/2026/A_20260108_1.pdf); [Nov 2026 refunding (1:00 p.m. ET)](https://home.treasury.gov/news/press-releases/sb0678) | **[VERIFIED FACT]**. **Note:** the early competitive close is 10:30 a.m. CT, not 10:00 (10:00 a.m. CT is a non-competitive deadline). Always read that day's announcement |
| Treasury bill auctions | Weekly | 10:30 a.m. CT or 12:00 p.m. CT, depending on the day's line-up | [Closing-times notice](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/SPL_20260423_1.pdf) | **[VERIFIED FACT]** (example day) |
| Quarterly refunding | Feb/May/Aug/Nov. Monday: borrowing estimates. Wednesday: refunding statement, TBAC minutes and report | Wednesday **7:30 a.m. CT** (8:30 a.m. ET). Monday release time not stated on the page | [Borrowing estimates, 2 Nov 2026](https://home.treasury.gov/news/press-releases/sb0675/), [refunding statement](https://home.treasury.gov/news/press-releases/sb0678) | Wednesday time **[VERIFIED FACT]**. Monday time (convention 2:00 p.m. CT / 3:00 p.m. ET) **[UNVERIFIED]**. Next refunding: **Wed 3 Feb 2027** **[VERIFIED FACT]** |
| Beige Book | 8 times a year; 2026 dates Jan 14, Mar 4, Apr 15, Jun 3, Jul 15, Sep 2, Oct 14, Nov 25 | 1:00 p.m. CT (2:00 p.m. ET), by convention | [Beige Book page](https://www.federalreserve.gov/monetarypolicy/beige-book-default.htm) | Dates **[VERIFIED FACT]**. Time **[UNVERIFIED]** |
| Senior Loan Officer Survey | Quarterly (2026: Jan, Apr, Jul, Oct), timed for the following FOMC | Usually a Monday afternoon | [SLOOS page](https://www.federalreserve.gov/data/sloos.htm) | Months **[VERIFIED FACT]**. Day and time **[UNVERIFIED]** |
| EIA Weekly Petroleum Status Report | Wednesday | **9:30 a.m. CT** (10:30 a.m. ET). Holiday weeks: Thursday 11:00 a.m. CT (12:00 p.m. ET), e.g. 12 Nov 2026 | [EIA WPSR schedule](https://www.eia.gov/petroleum/supply/weekly/schedule.php) | **[VERIFIED FACT]** |
| EIA Natural Gas Storage | Thursday | **9:30 a.m. CT** (10:30 a.m. ET). Thanksgiving 2026: Wed 25 Nov at 11:00 a.m. CT | [EIA NGS schedule](https://ir.eia.gov/ngs/schedule.html) | **[VERIFIED FACT]** |
| CFTC Commitments of Traders | Weekly, Friday; data as of the prior Tuesday | **2:30 p.m. CT** (3:30 p.m. ET). Holiday-delayed 2026 releases include Nov 16, Nov 30, Dec 28 | [CFTC schedule](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm) | **[VERIFIED FACT]** |
| ECB decision | Dec 16–17 2026; decision on day 2 | Announcement 7:15 a.m. CT (14:15 CET) and press conference 7:45 a.m. CT (14:45 CET), by convention, when the US–EU offset is the normal 7h | [ECB calendar](https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html) | Dates **[VERIFIED FACT]**. Times **[UNVERIFIED]** |
| BoJ, BoE, PBoC decisions | Per each bank's calendar | BoJ usually lands in the US overnight session (no fixed time). BoE at 12:00 UK | — | **[UNVERIFIED]**. Fetch budget ran out |

---

### B2. Liquidity plumbing primer (read once, reuse everywhere)

#### B2.1 The accounting identity

On the Fed's balance sheet, assets are mostly securities (SOMA) plus loans and repo. They are matched by liabilities: currency, bank **reserves**, the Treasury General Account (**TGA**) and reverse repos (**ON RRP** plus the foreign official pool) **[ESTABLISHED THEORY]** (balance-sheet accounting). The NY Fed notes that currency, the TGA and reserves make up over 90% of current Fed liabilities ([Teller Window, 31 Mar 2026](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**.

Reserves are the residual. Hold assets fixed:
- **Reserves ≈ Fed assets − currency − TGA − reverse repos − other liabilities** **[ESTABLISHED THEORY]**.

So any rise in the TGA or in reverse repos *mechanically* drains reserves one-for-one, unless Fed assets grow to offset it.

#### B2.2 Causal chains, with each link labelled

**Chain A — TGA rebuild (e.g. after a debt-limit resolution, or at a tax date)**
1. Treasury raises its cash target and issues net bills or collects taxes. → TGA rises **[ESTABLISHED THEORY]**.
2. TGA up → reserves and/or ON RRP down by the same amount **[ESTABLISHED THEORY]** (identity).
3. Which one falls depends on who buys the bills:
   - Money funds shifting out of ON RRP into bills (if bill yields sit above the RRP rate) drain RRP first.
   - Banks and their customers paying drain reserves.
   - **[ESTABLISHED THEORY]** for the routing logic. **[PLAUSIBLE INTERPRETATION]** for the split in any given episode.
4. Once ON RRP is near zero (the case from late 2025: "usage fall to de minimis levels" per the [Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)), further TGA growth comes almost entirely out of reserves **[ESTABLISHED THEORY]**.
5. Falling reserves near the "ample" boundary → repo rates rise relative to IORB, fed funds drifts up within the range, standing repo usage grows **[EMPIRICAL FINDING]**. The NY Fed documented exactly this sequence in late 2025 ([Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/); [Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)).
6. Tighter funding → more expensive leverage for relative-value funds and dealers → in theory less risk-taking and wider swap spreads → possible pressure on risk assets **[PLAUSIBLE INTERPRETATION / debated]**. The step from reserves to equity prices is a common trading-community belief ("liquidity drives stocks"). It has **not** been shown to be a stable causal relationship at daily horizons. See the counter-evidence note below.

**Chain B — QT (balance-sheet runoff)**
1. Securities mature and are not reinvested. Treasury must refinance them with the public. → Treasury raises cash from private buyers. Paying for that drains reserves or RRP when the Fed's maturing holdings are redeemed **[ESTABLISHED THEORY]**.
2. More privately held duration and bills → upward pressure on term premium via the portfolio-balance channel **[ESTABLISHED THEORY]** (portfolio-balance theory). The size of the effect is **[debated]**. Estimates vary by study and episode, and none were fetched this session.
3. When runoff pushes reserves too low, money markets tighten (Sept 2019; late 2025). The Fed's response was to end runoff on 1 Dec 2025 and start RMPs on 12 Dec 2025 **[VERIFIED FACT]** ([Oct 2025 statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm); [NY Fed](https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a)).

**Chain C — RMPs / bill purchases (the opposite of Chain A)**
1. The Desk buys bills → SOMA up → reserves up **[ESTABLISHED THEORY]**.
2. Buying bills adds reserves but removes little duration from the market. So the effect on term premium is far smaller than QE's (QE bought long coupons) **[ESTABLISHED THEORY]**. The Fed frames RMPs as maintaining ample reserves, not as stimulus. Its FAQ describes RMPs only in reserve-management terms ([RMP FAQ](https://www.newyorkfed.org/markets/reserve-management-reinvestment-purchases-faq)) **[VERIFIED FACT]**.
3. The retail misconception that "bill buying = QE = bullish stocks" conflates reserve supply with duration removal **[PLAUSIBLE INTERPRETATION]**.

**Chain D — Tax dates and quarter-ends (seasonal drains)**
1. Corporate and individual tax dates move cash into the TGA. Quarter-end balance-sheet window-dressing by foreign banks shrinks repo intermediation **[ESTABLISHED THEORY]**.
2. Tax dates and quarter-ends produce temporary repo spikes when reserves are near the floor. September 2019 is the canonical case: a corporate tax date plus a $54 bn coupon settlement drained ~$120 bn of reserves over two days ([FEDS Note](https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html)) **[VERIFIED FACT]**.
3. April tax season has lifted the TGA by roughly $175–400 bn in recent years ([Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**.

**Counter-evidence note on "liquidity → stocks" [PLAUSIBLE INTERPRETATION].** Day-to-day equity moves are dominated by rates expectations, earnings and risk appetite. Weekly changes in "net liquidity" proxies (Fed assets − TGA − RRP) are widely charted by commentators. Their co-movement with the S&P 500 over 2020–2022 is a correlation over a period when QE, zero rates and fiscal transfers all moved together. That is not evidence of a stable causal link, and no peer-reviewed study testing it was fetched this session. **[RESEARCH HYPOTHESIS H-B1]**: weekly changes in (Fed total assets − TGA − reverse repos), using H.4.1 Wednesday levels, have no significant predictive power for next-week ES returns once 2s10s, the 10-year real yield and VIX changes are controlled for, over 2022–2026.

#### B2.3 Market-implied rate expectations: the measurement layer

There are four distinct things. Keep them separate (brief §4):
- **economist consensus**: surveys of forecasters;
- **market-implied path**: futures and OIS;
- **Fed projections**: the SEP dots;
- **model forecasts**: e.g. term-structure models.

**Fed funds futures (CME ZQ).**
- Price = 100 − the month's *average* effective fed funds rate (EFFR) **[ESTABLISHED THEORY]** (contract design).
- CME FedWatch backs out meeting-by-meeting probabilities with these assumptions ([CME methodology](https://www.cmegroup.com/articles/2023/understanding-the-cme-group-fedwatch-tool-methodology.html)) **[MODEL ASSUMPTION]**, verified:
  - rate moves come only in 25 bp steps;
  - EFFR moves one-for-one with the target;
  - EFFR cannot go below zero;
  - each month's end rate equals the next month's start rate;
  - meeting months are split by days before and after the meeting;
  - a non-meeting month "anchors" the chain.
- The fractional part of (expected change ÷ 25 bp) is read as the probability of the next 25 bp step.

**FedWatch caveats [PLAUSIBLE INTERPRETATION]** (derived from the assumptions above):
1. The output is a *risk-neutral* price. It includes any risk premium, so a "70% probability" is not a forecaster's probability.
2. Any drift of EFFR within the range distorts the output. In late 2025, EFFR moved up relative to IORB as reserves tightened ([Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)). In Oct 2026 it sat 2 bp below IORB ([Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**.
3. Probabilities further out are conditional chains, so small price errors compound.
4. Intermeeting moves and 50 bp moves break the 25 bp-step assumption.

**SOFR futures (1-month and 3-month).** These price the expected *secured* overnight rate. SOFR carries repo-market conditions (e.g. quarter-end spikes) on top of policy expectations **[ESTABLISHED THEORY]**. So a SOFR-implied path can move on funding stress even with no change in Fed expectations. The Sept 2019 SOFR print above 5% is the extreme example ([FEDS Note](https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html)) **[VERIFIED FACT]**. Contract specs were not fetched this session **[UNVERIFIED]**.

**OIS.** An overnight indexed swap exchanges a fixed rate for compounded overnight rates (SOFR, or EFFR for fed funds OIS) over the term. The fixed rate is the market's term average of the expected overnight rate plus a small risk premium **[ESTABLISHED THEORY]**. Dealers and institutional rates desks usually quote meeting-dated OIS **[PLAUSIBLE INTERPRETATION]**.

**What this means for Kevin.** He does not need to trade these. He needs to read the *change* in the priced path around an event, because that change is the surprise **[ESTABLISHED THEORY]** (efficient-markets surprise framing). A practical proxy for "what changed": the 2-year yield and the front SOFR strip move in the first 5–15 minutes after a release **[PLAUSIBLE INTERPRETATION]**.

**Where Fed expectations diverge.** At the Oct 2026 meeting, the Desk survey's expected rate path sat *below* the market's. The manager said term premiums might reconcile the gap ([Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**. That is a live example of survey ≠ market-implied.

---

### B3. Major catalysts (all 18 items of brief §4)

Every catalyst below uses the same item numbers:
1. Measures
2. Publisher
3. Frequency/time CT
4. Official source
5. Why markets care
6. Components that matter
7. Consensus role
8. Revisions
9. Stronger/weaker implications
10. Policy/growth expectations
11. Participants
12. Cross-asset effects
13. NQ vs ES
14. Sensitive sectors
15. Confirming/contradicting evidence
16. Opposite-to-convention reactions
17. Retail misconceptions
18. Historical example(s)

#### B3.1 FOMC rate decision + statement (+ implementation note)

1. **Measures.** The Committee's policy setting:
   - the target range;
   - administered rates (IORB, ON RRP, standing repo minimum bid, primary credit), set in the implementation note;
   - balance-sheet directives;
   - a short assessment of the economy and the risks;
   - the vote, with named dissents.

   **[VERIFIED FACT]** ([Oct 2026 statement](https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm)).
2. **Publisher.** The Federal Open Market Committee, posted by the Board of Governors.
3. **Frequency/time.**
   - 8 scheduled meetings a year: [2026: Jan 27–28, Mar 17–18, Apr 28–29, Jun 16–17, Jul 28–29, Sep 15–16, Oct 27–28, Dec 8–9](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm).
   - 1:00 p.m. CT (2:00 p.m. ET) on day 2 **[VERIFIED FACT]**.
   - Unscheduled (intermeeting) actions can come at any time. Example: 3 Mar 2020 at 10:00 a.m. EST = 9:00 a.m. CT ([release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm)) **[VERIFIED FACT]**.
4. **Official source.** federalreserve.gov press releases (statement + implementation note). NY Fed for operating policy.
5. **Why markets care.** The policy rate anchors front-end yields, discount rates for equities, the dollar and funding costs. The statement's *changes in wording* move the expected path **[ESTABLISHED THEORY]**.
6. **Components that matter most** **[PLAUSIBLE INTERPRETATION]** (ranking):
   1. the decision versus pricing;
   2. dissents, including their direction (the Oct 2026 hike-dissents signal the next move's direction);
   3. risk-balance and guidance wording;
   4. balance-sheet lines and administered-rate tweaks (e.g. the IORB technical adjustment to 3.90% effective 30 Oct 2025, per the [Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)).

   Under Warsh, the statement is shorter and avoids forward guidance (e.g. "The Committee will deliver price stability"). That shifts weight to the decision itself and to dissents **[VERIFIED FACT]** for the wording; **[PLAUSIBLE INTERPRETATION]** for the effect.
7. **Consensus role.** The relevant "consensus" is market pricing (FedWatch/OIS), not economist polls. A fully priced hike usually moves markets little on the decision itself; the reaction comes from the path signal **[ESTABLISHED THEORY]** (surprise component). Kuttner (2001) separated expected from unexpected rate changes using fed funds futures and found yields respond mainly to the unexpected part. **[UNVERIFIED — EMPIRICAL FINDING from domain knowledge; paper not fetched this session]**.
8. **Revisions.** Statements are not revised. "Revisions" here means *the market revising its path* over the following days, and the minutes three weeks later re-colouring the decision (§B3.4).
9. **Stronger/weaker (hawkish/dovish) implications.**
   - Hawkish surprise (a hike when a hold was priced, hawkish dissents, removal of easing language) → front-end yields up → dollar up → long-duration equities pressured **[ESTABLISHED THEORY]**.
   - Dovish surprise → the reverse.
   - A dovish move read as *panic about growth* can push equities down (see 16).
10. **Policy/growth expectations.** A hike in an energy-supply-shock regime (Sep 2026) signals the Fed prioritising inflation expectations over growth. Markets may then price a lower growth path, *flattening* the curve **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.**
    - Rates desks and macro hedge funds reprice the path within seconds.
    - CTAs react to the resulting trend over days.
    - Options dealers re-hedge as implied volatility collapses after the event. This is the "vol crush" (D-003-05 §IV mechanics).
    - Systematic vol-targeting funds react to realised volatility (D-003-03).

    **[PLAUSIBLE INTERPRETATION]**: participant-level flows are not observable in real time.
12. **Cross-asset effects** **[ESTABLISHED THEORY]** for direction under a pure rates shock:

    | Shock | 2y | 10y | USD | VIX | Equities | Gold | Oil |
    |---|---|---|---|---|---|---|---|
    | Hawkish | ↑ | ↑ (less) | ↑ | ↑ then ↓ | ↓ | ↓ | ~ |
    | Dovish | ↓ | ↓ (less) | ↓ | ↓ | ↑ | ↑ | ~ |

    Real outcomes vary with regime (16).
13. **NQ vs ES.** NQ's heavier weight in long-duration growth names makes it more rate-sensitive than ES in most regimes **[PLAUSIBLE INTERPRETATION]** (duration logic). Test it: **[RESEARCH HYPOTHESIS H-B2]** — on FOMC days 2022–2026, the NQ/ES return ratio from 1:00 to 3:00 p.m. CT is higher in absolute value than on matched non-FOMC days, and has the opposite sign to the 2-year yield change.
14. **Sensitive sectors.**
    - Banks: net interest margin, curve shape.
    - Homebuilders and REITs: mortgage rates.
    - Utilities: bond proxies.
    - Unprofitable growth and small caps: floating-rate debt and duration.
    - Regional banks: deposit competition.

    **[PLAUSIBLE INTERPRETATION]**
15. **Confirming/contradicting evidence (first 15–60 min)** **[PLAUSIBLE INTERPRETATION]**:
    - 2-year direction and size versus 10-year: is the move rate-path driven or term-premium driven?
    - DXY.
    - Whether NQ breaks its pre-statement range *in the same direction* after the press conference starts.
    - Breadth (RSP vs SPY).
    - Whether VIX falls (event uncertainty resolved) or rises (a new shock).

    A statement move that reverses during the press conference means the market is reading the *chair*, not the text.
16. **Why the reaction can be opposite to convention.**
    - (a) "Hawkish but expected": the hike was priced, so the uncertainty premium releases and equities rally.
    - (b) A dovish cut read as a growth scare.
    - (c) Positioning: crowded shorts into the event squeeze.
    - (d) The options-expiry/vol-crush mechanism (D-003-05).
    - (e) Hikes against an energy supply shock can *lower* long yields if markets see lower future growth and inflation.

    **[PLAUSIBLE INTERPRETATION]**
17. **Retail misconceptions.**
    - "Rate cut = bullish." It depends on why and on what was priced.
    - "The first move at 1:00 p.m. CT is the real move." The 2:00 p.m. ET statement spike is often partly reversed during the press conference; this is a trading-community belief, see D-003-06 for evidence status.
    - Treating FedWatch percentages as true probabilities (§B2.3).
18. **Historical examples.**
    - **16 Sep 2026.** First hike since 2023: +25 bp to 3.75–4.00, unanimous, citing "geopolitical developments" ([statement](https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm)) **[VERIFIED FACT]**. The day's yield and equity reaction was not retrieved: fetch budget ran out **[UNVERIFIED]**.
    - **28 Oct 2026.** Hold with two hawkish dissents ([statement](https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm)). Reuters (secondary, via [Virginia Business](https://virginiabusiness.com/fed-holds-rates-steady-ahead-of-us-midterm-elections/)) reported investors expected hikes "to begin in December and continue into 2027". Intraday reaction **[UNVERIFIED]**.
    - **3 Mar 2020.** Intermeeting 50 bp cut at 9:00 a.m. CT ([release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm)) **[VERIFIED FACT]**. Equities fell on the day despite the cut. That is a known "dovish = scary" example. Price data were not retrieved for this file **[UNVERIFIED]** here; D-003-08 C05 cites AP (secondary): S&P 500 briefly +1.5%, then −2.8% at the close; 10-year briefly below 1%.

#### B3.2 Chair's press conference

1. **Measures.** The chair's explanation of the decision, plus unscripted Q&A. It is the main channel for reaction function, balance-sheet nuance and tone.
2. **Publisher.** The Fed Chair. The transcript is posted on federalreserve.gov ([example](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf)).
3. **Frequency/time.** After every scheduled meeting, 1:30 p.m. CT (2:30 p.m. ET) by convention **[UNVERIFIED this session]**. Typically ~45–60 minutes **[UNVERIFIED]**.
4. **Official source.** Fed live video and the PDF transcript (posted later the same day or soon after) **[PLAUSIBLE INTERPRETATION]** for timing.
5. **Why markets care.** Q&A shows how the chair weighs the data, and can contradict the statement's tone. Live, unscripted answers make it the most *time-concentrated* source of policy surprise after the decision itself **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter.**
   - Answers on the *next* meeting.
   - The reaction function: what data would change the path.
   - Balance-sheet comments. "Automatic pilot" (Dec 2018); "solely within the four walls of the Balance Sheet Task Force" (Oct 2026) **[VERIFIED FACT]** for both quotes.
   - Views on financial conditions and on the dissents.
7. **Consensus role.** There is no numerical consensus. The benchmark is the "expected tone", which is pricing plus the sell-side preview narrative **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** None formally. Other officials sometimes walk back remarks in speeches after the blackout ends (11:59 p.m. ET the day after the meeting) ([policy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_ExtCommunicationParticipants.pdf)) **[VERIFIED FACT]** for blackout timing.
9. **Stronger/weaker.** Hawkish Q&A (conditionality toward more hikes, dismissal of market concerns) → yields and USD up, equities down. Dovish (concern about growth or markets) → the reverse **[ESTABLISHED THEORY]** for direction.
10. **Policy/growth.** The press conference changes the *distribution* of outcomes, i.e. the tails. Warsh's stated dislike of forward guidance means fewer explicit signals. Each data release then carries more weight, and Fed-day volatility may shift to CPI and NFP days. That shift is a **[RESEARCH HYPOTHESIS H-B3]**: compare ES absolute 30-minute returns after 1:30 p.m. CT on FOMC days in 2024–2025 (Powell) with 2026 (Warsh), and CPI-day 7:30 a.m. CT windows across the same periods.
11. **Participants.** Headline-reading algorithms react to keywords within seconds **[PLAUSIBLE INTERPRETATION]**. Macro funds, and retail through squawk, follow.
12. **Cross-asset.** The same directions as B3.1. FX and front-end rates usually move first **[PLAUSIBLE INTERPRETATION]**.
13. **NQ vs ES.** Same duration logic as B3.1. Balance-sheet or "liquidity" remarks have historically hit high-beta growth hardest (Dec 2018) **[PLAUSIBLE INTERPRETATION]**.
14. **Sensitive sectors.** Same as B3.1, plus banks on regulatory or reserve comments.
15. **Confirming evidence.** Does the 2-year move in the press-conference window confirm or reverse its statement-window move? Does the equity move hold after the press conference ends (persistent repricing) or fade by the 3:00 p.m. CT close (noise)? **[PLAUSIBLE INTERPRETATION]**.
16. **Opposite to convention.**
    - A "hawkish" answer when the market already feared worse leads to relief.
    - Comments on stability tools (e.g. readiness to use the discount window) can calm markets even with a hawkish rate stance.
17. **Misconceptions.**
    - "The chair's tone predicts the next decision." Committee votes matter. Oct 2026 had two dissents **[VERIFIED FACT]**.
    - Reading single words without context.
18. **Historical example — 19 Dec 2018.**
    - Asked about runoff, Powell said the Fed would "effectively have the balance sheet runoff on automatic pilot" ([transcript](https://www.federalreserve.gov/mediacenter/files/fomcpresconf20181219.pdf)) **[VERIFIED FACT]**.
    - Wolf Street (secondary) reported that the S&P 500 "plunged 3% in two hours from its intraday peak at 2 p.m." and closed −1.5% ([source](https://wolfstreet.com/2018/12/19/stocks-tank-3-after-fed-refuses-to-flip-flop/)) **[VERIFIED FACT — secondary]**.
    - Attribution: the hike, the dots and the "autopilot" remark all came in the same 90 minutes, so isolating the remark's effect is **[PLAUSIBLE INTERPRETATION]**, not proven. Full write-up: D-003-08.

#### B3.3 Summary of Economic Projections (SEP) and dot plot

1. **Measures.** Each participant's projection of GDP growth, unemployment, PCE and core PCE inflation, and the "appropriate" year-end fed funds midpoint (the dots), for 3 years plus the longer run. Medians are published; dots are anonymous **[VERIFIED FACT]** for content ([Sep 2026 SEP](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm)).
2. **Publisher.** FOMC / Board of Governors.
3. **Frequency/time.** Quarterly (Mar, Jun, Sep, Dec in 2025–26), with the statement at 1:00 p.m. CT **[VERIFIED FACT]** for months. Exact time **[UNVERIFIED]**. **2027:** no asterisks on the calendar yet; status **[UNVERIFIED]** (§B0).
4. **Official source.** federalreserve.gov "Projection materials" page for each SEP meeting.
5. **Why markets care.** It is the only quantified committee-wide rate path. Markets compare the median dots with the OIS/futures path **[ESTABLISHED THEORY]** (expectations framing).
6. **Components that matter.**
   - Median dots for the current and next year.
   - Dispersion: how many dots sit above or below.
   - The longer-run dot, a neutral-rate proxy.
   - Core PCE projections, as the justification for the dots.
   - Risk-weighting charts.

   Sep 2026: every year's median moved up, by 0.3–0.5 pp, versus June ([table](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm)) **[VERIFIED FACT]**.
7. **Consensus role.** The reference point is the *previous* SEP plus the market path. A median dot shift that only matches the market path is "no news" **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** Dots are revised every quarter by construction. The quarter-to-quarter change *is* the signal. Fed staff and participants have repeatedly said dots are not commitments **[PLAUSIBLE INTERPRETATION]** (no fetched quote this session). Warsh cited research that expectations adjust slowly to SEP forecasts ([JH speech](https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf)) **[VERIFIED FACT]** that he cited it.
9. **Stronger/weaker.** Higher dots / fewer cuts → 2-year up, curve flatter → equities down, especially duration. Lower dots → the reverse **[ESTABLISHED THEORY]** for direction.
10. **Policy/growth.** Higher dots paired with *lower* growth projections signal stagflationary tolerance. Equities may fall harder than when higher dots come with higher growth projections **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Rates funds trade dots versus futures. Equity vol sellers lean on the post-SEP vol crush (D-003-05) **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Front-end yields are the most sensitive, then USD and gold. Oil is usually unaffected unless there is a growth repricing **[PLAUSIBLE INTERPRETATION]**.
13. **NQ vs ES.** NQ is usually more sensitive to dots via duration **[PLAUSIBLE INTERPRETATION]**.
14. **Sectors.** Homebuilders, small caps (IWM), utilities, regional banks.
15. **Evidence.** Front SOFR strip change by 1:15 p.m. CT; 2-year change; whether the press conference "talks down" the dots.
16. **Opposite to convention.** Hawkish dots dismissed as stale or "not a commitment" → the equity rally resumes. Or dovish dots read as a growth warning **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - "The dots are the Fed's forecast of what it will do." They are individual views of *appropriate* policy conditional on each participant's outlook.
    - The median can be driven by one or two participants near the middle.
    - Dots from non-voters count equally.
18. **Historical example — 18 Dec 2024.**
    - The median 2025 dot rose from 3.4% (Sep) to 3.9%. The 2026 dot rose from 2.9% to 3.4%. The 2025 core PCE projection went from 2.2% to 2.5% ([Dec 2024 SEP](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20241218.htm)) **[VERIFIED FACT]**.
    - Treasury par yields: 2-year 4.25% (17 Dec) → 4.35% (18 Dec). 10-year 4.40% → 4.50% ([Treasury, Dec 2024](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202412)) **[VERIFIED FACT]**.
    - The equity reaction that day was **not** retrieved for this file **[UNVERIFIED]**. D-003-09 F3 §8 cites AP (secondary): S&P 500 −2.9%, Nasdaq −3.6%, Dow −2.6%, Russell 2000 −4.4% at the close.
    - Second example, 16 Sep 2026: all medians up 0.3–0.5 pp ([table](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm)). Reaction **[UNVERIFIED]**.

#### B3.4 FOMC minutes

1. **Measures.** A detailed summary of the meeting:
   - the staff outlook;
   - the Desk manager's market review (money markets, balance sheet);
   - participants' views, with quantifiers ("a few", "some", "many", "most", "almost all");
   - the reasoning behind dissents.
2. **Publisher.** FOMC Secretariat / Board.
3. **Frequency/time.** Three weeks after each decision, 1:00 p.m. CT (2:00 p.m. ET) **[VERIFIED FACT]** ([calendar note](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm); [Apr 2025 release time](https://www.federalreserve.gov/newsevents/pressreleases/monetary20250409a.htm)). 2026 dates: Feb 18, Apr 8, May 20, Jul 8, Aug 19, Oct 7, Nov 18; the Dec 8–9 minutes date is not yet listed **[VERIFIED FACT]**.
4. **Official source.** federalreserve.gov ([example: Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)).
5. **Why markets care.** They show the *breadth* of views behind a decision and balance-sheet plans that were not in the statement. Example: the Oct 2025 minutes laid out why runoff would end and the plan to reinvest agency principal into bills ([Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)) **[VERIFIED FACT]**.
6. **Components that matter.**
   - Quantifier shifts on the next move. Oct 2026: "Almost all participants" saw further tightening as likely appropriate **[VERIFIED FACT]**.
   - The Desk section: RMP pace, repo conditions, SRF usage.
   - Staff risk assessment. Oct 2026: risk of longer-run expectations becoming unanchored **[VERIFIED FACT]**.
7. **Consensus role.** None numerical. The benchmark is the chair's press-conference characterisation. Minutes matter when they are *more hawkish or dovish than the press conference* **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** None, but the minutes themselves *revise the interpretation* of the earlier meeting **[PLAUSIBLE INTERPRETATION]**.
9. **Stronger/weaker.** More hawkish quantifiers than expected → front-end yields up. Discussion of slowing or stopping QT, or of purchases → bills and funding spreads tighten **[ESTABLISHED THEORY]** for direction.
10. **Policy/growth.** Usually a marginal update, because three weeks of data have already arrived.
11. **Participants.** Rates desks. Headline algorithms key on phrases like "many participants" **[PLAUSIBLE INTERPRETATION]**.
12. **Cross-asset.** Usually small. Largest when the balance-sheet plan is new.
13. **NQ vs ES.** Same as B3.1, but smaller.
14. **Sectors.** Banks (balance sheet and reserves), rate-sensitive sectors.
15. **Evidence.** The 2-year move in the 1:00–1:30 p.m. CT window versus the same window on the prior day.
16. **Opposite.** "Hawkish minutes" that are stale against hot or cold data since the meeting get ignored or faded **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - Treating minutes as *new* policy. They are a record.
    - Ignoring the Desk section, which is where liquidity plans show up first.
18. **Historical example — Oct 2026 minutes (released 18 Nov 2026).**
    - Content: "almost all" favoured further tightening; staff PCE estimate 3.6% ([minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**.
    - Treasury closes ([Nov 2026 curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611)) **[VERIFIED FACT]**:
      - 2-year: 4.80% on 17 Nov and 4.80% on 18 Nov.
      - 10-year: 5.10% → 5.07%.
    - Close-to-close data cannot isolate the 1:00 p.m. CT window. This is a teaching case: hawkish-sounding minutes that the press conference had already priced produced no visible end-of-day front-end move **[PLAUSIBLE INTERPRETATION]**.
    - Historic contrast: the 2018 policy-reversal sequence in D-003-08. The Jan 2022 minutes balance-sheet discussion is frequently cited **[UNVERIFIED: not fetched]**.

#### B3.5 Fed speeches, testimony, Jackson Hole and the blackout period

1. **Measures.** Individual officials' views between meetings: the chair, governors, Reserve Bank presidents. Includes the semiannual Monetary Policy Report testimony ("Humphrey-Hawkins") and the Kansas City Fed's Jackson Hole symposium (late August).
2. **Publisher.** The Board and Reserve Banks (speech texts on federalreserve.gov and Reserve Bank sites).
3. **Frequency/time.**
   - Speeches: irregular, often several a day outside blackout. Blackout starts at 00:00 ET on the second Saturday before a meeting and ends at 11:59 p.m. ET the day after ([policy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_ExtCommunicationParticipants.pdf)) **[VERIFIED FACT]**.
   - Testimony: usually February/March and June/July, by convention **[UNVERIFIED]**. The Fed's MPR page could not be fetched (budget).
   - Jackson Hole 2026: Warsh spoke 28 Aug 2026 ([speech](https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf)) **[VERIFIED FACT]**.
4. **Official source.** federalreserve.gov/newsevents/speeches; Reserve Bank sites; Congress hearing pages.
5. **Why markets care.** Between meetings, speeches are the main source of policy-path updates. The chair's and vice chair's words carry the most weight **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter.**
   - Whether the speaker votes (voting rotation).
   - Whether the remarks are about the *outlook* or about *policy*.
   - Whether the text is prepared or Q&A.
   - Novel framework statements. Example: "In normal times, the role of forward guidance should be limited and circumscribed" ([Warsh JH](https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf)) **[VERIFIED FACT]**.
7. **Consensus role.** None. The surprise is measured against the speaker's known stance.
8. **Revisions.** Officials clarify in later speeches. Media headlines are often revised in the first minutes **[PLAUSIBLE INTERPRETATION]**.
9. **Stronger/weaker.** A hawkish surprise from a centrist or the chair matters most. A known hawk sounding hawkish is low information **[PLAUSIBLE INTERPRETATION]**.
10. **Policy/growth.** Jackson Hole has been used for regime signals; the Aug 2022 speech is the canonical example (18).
11. **Participants.** Headline algorithms, rates desks, squawk-driven discretionary traders.
12. **Cross-asset.** Same as B3.1, smaller unless it comes from the chair.
13. **NQ vs ES.** Same duration logic.
14. **Sectors.** Rate-sensitives.
15. **Evidence.** Confirmation across speakers over the following days (convergence = signal); the 2-year reaction.
16. **Opposite.** Long-anticipated "hawkish" speeches can trigger buy-the-news if they are less hawkish than feared **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - Treating every regional president as speaking for the Committee.
    - Not knowing the blackout calendar: no Fed speakers in the ~10 days before a meeting, so "Fed-speak" headlines then are usually old or from non-FOMC officials **[VERIFIED FACT]** for the blackout rule.
18. **Historical examples.**
    - **Jackson Hole, 26 Aug 2022.** Powell: "they will also bring some pain to households and businesses"; "Restoring price stability will likely require maintaining a restrictive policy stance for some time"; "We will keep at it until we are confident the job is done" ([speech](https://www.federalreserve.gov/newsevents/speech/powell20220826a.htm)) **[VERIFIED FACT]**. The same-day equity drop was **not** retrieved for this file **[UNVERIFIED]**. D-003-08 C08 cites CNBC (secondary): S&P 500 −3.37%, Nasdaq −3.94%, Dow −3.03% at the close.
    - **Jackson Hole, 28 Aug 2026.** Warsh's "quieter Fed" and limited forward guidance ([speech](https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf)). Reaction **[UNVERIFIED]**.

#### B3.6 Fed balance sheet: QE, QT, reinvestment and RMPs (H.4.1)

1. **Measures.** The size and composition of SOMA (Treasuries and MBS), lending (primary credit, repo) and liabilities (reserves, TGA, reverse repos). H.4.1 gives weekly averages and Wednesday levels **[VERIFIED FACT]** ([H.4.1](https://www.federalreserve.gov/releases/h41/current/)).
2. **Publisher.** The Board (H.4.1); the NY Fed Desk (operations, schedules).
3. **Frequency/time.** H.4.1 every Thursday at 3:30 p.m. CT (4:30 p.m. ET) **[VERIFIED FACT]**. The RMP/reinvestment monthly total is published "on or around the ninth business day of that month" ([RMP FAQ](https://www.newyorkfed.org/markets/reserve-management-reinvestment-purchases-faq)) **[VERIFIED FACT]**.
4. **Official source.** [H.4.1](https://www.federalreserve.gov/releases/h41/); [NY Fed operating policy](https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a).
5. **Why markets care.**
   - QE removes duration → lowers term premium.
   - QT adds supply → raises term premium.
   - The reserve level determines money-market calm.

   **[ESTABLISHED THEORY]** for direction. Magnitudes are **[debated]**.
6. **Components that matter.**
   - Reserve balances.
   - TGA.
   - Reverse repos.
   - Lending lines: primary credit $8.9 bn and standing repo ~$0 on 25 Nov 2026 **[VERIFIED FACT]**. Spikes in these are stress signals.
   - SOMA composition: bills share rising through RMPs.
7. **Consensus role.** Little survey consensus. The NY Fed's dealer surveys give expectations. A dealer survey reported by Bloomberg Government (secondary, search result only) suggested about $220 bn of bill buying over 12 months **[UNVERIFIED — search snippet only]**.
8. **Revisions.** H.4.1 numbers are rarely revised. Operation *plans* change month to month ("not on a preset course" — [Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**.
9. **Stronger/weaker.**
   - Faster purchases / slower runoff → easier funding, lower term premium. Bullish for duration and arguably for risk.
   - Faster runoff → the reverse.

   **[ESTABLISHED THEORY]** for direction.
10. **Policy/growth.** Balance-sheet policy is formally separated from rate policy. RMPs are framed as technical, not stimulus ([RMP FAQ](https://www.newyorkfed.org/markets/reserve-management-reinvestment-purchases-faq)). A few participants in Oct 2026 discussed separating market-functioning purchases from accommodative ones ([minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**.
11. **Participants.**
    - Money market funds: bill demand.
    - Banks: reserve demand.
    - Primary dealers: balance-sheet capacity.
    - Basis-trade hedge funds: repo dependence.
12. **Cross-asset.**
    - Runoff/QT → bills cheaper (higher yield vs OIS), term premium higher.
    - QE → long yields down, USD down, gold up, equities up.

    **[PLAUSIBLE INTERPRETATION]** beyond direction.
13. **NQ vs ES.** Term-premium shocks hit long duration (NQ) more **[PLAUSIBLE INTERPRETATION]**.
14. **Sectors.** Banks (reserves, deposit betas), brokers, REITs and homebuilders (MBS spreads).
15. **Evidence.**
    - SOFR–IORB spread.
    - EFFR position in the range.
    - SRF take-up (H.4.1, and NY Fed results).
    - ON RRP balances.
    - Tail size at bill auctions.
16. **Opposite.** Ending QT was announced alongside a rate cut on 29 Oct 2025 ([statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm)). If the end is fully expected, the reaction can be nil or even negative (sell the news) **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - "RMPs = QE." Bills versus coupons, purpose and scale differ (§B2.2 Chain C).
    - "Fed balance sheet up = stocks up" is a correlation, not a law (H-B1).
18. **Historical examples.**
    - **Dec 2018 "automatic pilot"** (B3.2.18).
    - **Late 2025.** Runoff ended 1 Dec 2025; bill purchases of ~$40 bn/month began 12 Dec 2025, with RMPs expected to stay elevated "for a few months" to offset April's drain ([NY Fed](https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a); [Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**.

#### B3.7 The liquidity complex: TGA, ON RRP, reserves, repo, SRF and debt-ceiling X-date dynamics

1. **Measures.**
   - TGA: Treasury's cash at the Fed.
   - ON RRP: money-fund cash parked at the Fed.
   - Reserves: banks' cash at the Fed.
   - Repo rates: SOFR, TGCR.
   - Standing repo (SRP/SRF) take-up.
2. **Publishers.**
   - Treasury (Daily Treasury Statement).
   - NY Fed (ON RRP and SRP results; reference rates).
   - Board (H.4.1).
3. **Frequency/time.**
   - DTS daily by 3:00 p.m. CT for the prior day.
   - ON RRP 11:45 a.m.–12:15 p.m. CT.
   - SRP 7:15–7:30 a.m. and 12:30–12:45 p.m. CT.
   - H.4.1 Thursday 3:30 p.m. CT.

   **[VERIFIED FACT]** (see §B1).
4. **Official sources.**
   - [fiscaldata DTS](https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/): use "TGA Closing Balance"; the closing-balance field is null since Apr 2022, so read the opening-balance columns.
   - [NY Fed RRP FAQ](https://www.newyorkfed.org/markets/rrp_faq).
   - [SRP FAQ](https://www.newyorkfed.org/markets/repo-agreement-ops-faq).
   - [H.4.1](https://www.federalreserve.gov/releases/h41/current/).
5. **Why markets care.** These quantities determine whether reserves are "ample". When they are not, policy-rate control and Treasury-market functioning are at risk. The Oct 2025 minutes warned that excessive volatility "could threaten control of the policy rate and repo market stability" ([minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)) **[VERIFIED FACT]**.
6. **Components that matter.**
   - Reserves relative to the Fed's "ample" judgement.
   - The SOFR – IORB spread.
   - SRF take-up and the frequency of SOFR printing above the SRF rate. The Oct 2025 minutes recorded this happening occasionally **[VERIFIED FACT]**.
   - ON RRP near zero: no buffer left.
   - TGA path versus Treasury's stated targets: $850 bn end-Dec 2026; possible ~$1.025 tn peaks ([refunding statement](https://home.treasury.gov/news/press-releases/sb0678)) **[VERIFIED FACT]**.
7. **Consensus role.** Treasury's own cash-balance assumptions act as the "consensus". Deviations matter **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** Treasury revised the Q4 2026 opening cash balance from $950 bn to $984 bn and kept the closing assumption ([borrowing estimate](https://home.treasury.gov/news/press-releases/sb0675/)) **[VERIFIED FACT]**.
9. **Stronger/weaker (drain vs add).**
   - TGA up / reserves down near the floor → repo up, funding stress risk.
   - TGA drawdown (e.g. during a debt-limit period) → reserves up, easier funding.

   **[ESTABLISHED THEORY]**.
10. **Policy/growth.** Persistent pressure leads to Fed technical responses: an IORB tweak (Oct 2025), ending runoff, RMPs. These are not policy-rate changes **[VERIFIED FACT]** (sequence in Oct–Dec 2025 documents).
11. **Participants.**
    - Money funds: RRP vs bills.
    - Banks: reserve demand, SRF stigma.
    - Dealers: repo intermediation constrained at quarter-ends.
    - Hedge funds in the cash-futures basis: repo-financed.
    - Treasury: cash management.
12. **Cross-asset.** Funding stress → wider swap spreads, possible forced deleveraging of basis trades → off-the-run Treasury cheapening → in extremes, risk-asset selling **[PLAUSIBLE INTERPRETATION]**. Usually invisible to equities unless extreme.
13. **NQ vs ES.** No established differential. Extreme funding stress would hit high-beta and high-leverage names more **[PLAUSIBLE INTERPRETATION]**.
14. **Sectors.** Banks, brokers, money-market-sensitive financials.
15. **Evidence.** SOFR vs IORB; repo rates at month and quarter-end; SRF usage; NY Fed statements; Desk commentary in the minutes.
16. **Opposite.** A TGA rebuild in a period of high RRP balances (e.g. mid-2023) barely touched reserves because RRP absorbed it **[ESTABLISHED THEORY]** routing. So the "TGA rebuild = liquidity drain = stocks down" narrative failed when RRP was large **[PLAUSIBLE INTERPRETATION]**. Testable: **[RESEARCH HYPOTHESIS H-B4]** — weekly reserve changes during TGA rebuilds have a larger (negative) association with SOFR–IORB when ON RRP < $100 bn than when it is > $500 bn.
17. **Misconceptions.**
    - "The TGA is a liquidity meter for stocks."
    - Not knowing that the H.4.1 "reverse repurchase agreements" line includes the foreign official pool, not just ON RRP. The 25 Nov 2026 total of $327 bn is therefore not money-fund usage. The split was not retrieved **[UNVERIFIED]**.
18. **Historical examples.**
    - **Sept 2019.** On 17 Sep, SOFR climbed above 5% and EFFR printed 2.30%, above the 2.00–2.25% range. Reserves were $1.34 tn (lowest since 2012). The NY Fed offered $75 bn of repo and added ~$53 bn ([FEDS Note](https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html)) **[VERIFIED FACT]**.
    - **Late 2025.** A post-debt-limit TGA rebuild plus runoff pushed liquidity to its lowest since runoff began. Repo rose relative to administered rates and SRF use grew ([Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**.

**Debt-ceiling X-date dynamics (sub-module) [ESTABLISHED THEORY unless noted].**
1. While the debt limit binds, Treasury uses "extraordinary measures" and runs down the TGA.
2. TGA down → reserves/RRP up. This *adds* liquidity.
3. Bill supply shrinks → bill yields fall relative to OIS.
4. As the X-date (when cash and measures run out) approaches, bills maturing just after it cheapen sharply (default-risk premium on specific CUSIPs), and short-dated CDS on the US widens **[PLAUSIBLE INTERPRETATION]** for 2023/2025 magnitudes, which were not fetched.
5. Resolution → a bill issuance surge to rebuild the TGA → Chain A drain.
   - In Aug 2023 Treasury noted bill issuance "has increased since the debt limit suspension" and expected cash "to approach policy levels by the end of September" ([refunding statement](https://home.treasury.gov/news/press-releases/jy1671)) **[VERIFIED FACT]**.
   - In 2025, the post-debt-limit rebuild was part of the late-2025 tightening ([Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**. The precise 2025 debt-limit legislation and dates were **not** fetched **[UNVERIFIED]**.
6. Treasury X-date letters and CBO estimates are the official X-date sources (URLs not fetched).

#### B3.8 Treasury auctions (results at the bid deadline)

1. **Measures.** How the market absorbs new Treasury supply at a single clearing yield. Treasury runs single-price auctions: all winning bidders get the **high yield** ("All tenders at lower yields were accepted in full") ([10-year results, 12 May 2026](https://treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20260512_3.pdf)) **[VERIFIED FACT]**.
2. **Publisher.** US Treasury, Bureau of the Fiscal Service (TreasuryDirect).
3. **Frequency/time.**
   - Bills weekly. Coupons monthly: 2, 3, 5, 7, 10, 20, 30-year; TIPS; FRNs.
   - Results are posted moments after the competitive close: usually 12:00 p.m. CT (1:00 p.m. ET), or 10:30 a.m. CT (11:30 a.m. ET) when two auctions share a day **[VERIFIED FACT]** ([closing-times notice](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/SPL_20260423_1.pdf)).
   - Each refunding month starts with 3s, 10s and 30s; 2s, 5s and 7s come late in the month ([Q4 2026 tentative schedule](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf)).
   - Upcoming: 3-yr Mon 7 Dec, 10-yr Tue 8 Dec (during the FOMC meeting), 30-yr Thu 10 Dec, 20-yr Tue 22 Dec, 2/5-yr Mon 28 Dec, 7-yr Tue 29 Dec 2026 **[VERIFIED FACT]**.
   - From March 2027 the 7-year becomes a quarterly new issue with two reopenings ([refunding statement](https://home.treasury.gov/news/press-releases/sb0678)) **[VERIFIED FACT]**.
4. **Official source.**
   - TreasuryDirect announcement and results PDFs (e.g. [R_20260512_3](https://treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20260512_3.pdf)).
   - The [tentative schedule](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf).
   - TreasuryDirect web pages block automated fetch, but PDFs load.
5. **Why markets care.** Auctions are the moment supply meets demand at a fixed time. A weak result shows the market needed a concession (higher yield) to absorb supply. That can lift yields across the curve and pressure equities when yields are the binding constraint **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter** **[VERIFIED FACT]** for definitions from the results PDF; interpretation **[ESTABLISHED THEORY / PLAUSIBLE INTERPRETATION]**:
   - **Tail / stop-through.** Tail = high yield minus the when-issued (WI) yield at the 12:00 p.m. CT bid deadline. Positive (tail) = weak; negative (stop-through) = strong. The WI yield is not in the Treasury PDF; it comes from market data.
   - **Bid-to-cover** = public tendered ÷ public accepted, excluding SOMA. Example: 10-yr 12 May 2026: $100.89 bn / $42.00 bn = 2.40.
   - **Indirect bidders** (bids through dealers for others, including foreign official accounts and asset managers) share of competitive awards. May 2026 10-yr: $26.78 bn of $41.87 bn ≈ 64%.
   - **Direct bidders** (bidding on their own account, e.g. domestic funds and banks). ≈ 24%.
   - **Primary dealer takedown** (what dealers must absorb because they are expected to bid). ≈ 12%. A **high dealer takedown = weak end-demand**, since dealers must then distribute or hedge the bonds.
   - **Allotted at high**, and median/low yields: dispersion of bids.
   - **SOMA add-on**: Fed rollover, not public demand. In May 2026 it was $9.97 bn on top of the $42 bn sold to the public **[VERIFIED FACT]**.
7. **Consensus role.** The "consensus" is the WI yield just before the deadline plus recent-auction averages. Markets judge results against both **[PLAUSIBLE INTERPRETATION]**. Six-auction averages quoted in the press are vendor-computed **[MODEL ASSUMPTION]**.
8. **Revisions.** Results are final. The market's *read* can change when allocation data come out. Treasury publishes investor-class allotment data later; not fetched **[UNVERIFIED]**.
9. **Stronger/weaker.**
   - Tail + low indirects + high dealer takedown → yields up after the auction, curve steeper at the long end (term premium).
   - Stop-through → yields down.

   **[PLAUSIBLE INTERPRETATION]**. Direction is consistent with supply-concession logic, but the effect size is episode-dependent.
10. **Policy/growth.** Poor long-end auctions feed the "fiscal dominance / term premium" narrative and can tighten financial conditions independent of the Fed **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Foreign official and private accounts, asset managers, pensions/LDI, banks, primary dealers (obligated), relative-value hedge funds (basis trade, which hedge auction purchases with futures) **[PLAUSIBLE INTERPRETATION]** for behaviour. TBAC dealers cite money funds, stablecoins and SOMA as growing *bill* demand ([TBAC minutes, 3 Nov 2026](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
12. **Cross-asset.** Weak long-end auction → 10s/30s up → USD mixed → equities pressured (duration) → gold mixed. Bills are mostly irrelevant to equities **[PLAUSIBLE INTERPRETATION]**.
13. **NQ vs ES.** Long-end yield spikes after 12:00 p.m. CT auctions are a recurring intraday driver for NQ in high-term-premium regimes. This is trading-community belief, not verified. **[RESEARCH HYPOTHESIS H-B5]**: in 2023–2026, 10y/30y auctions with tails ≥1 bp are followed by negative NQ returns from 12:00 to 3:00 p.m. CT, more often than stop-through auctions are; control for same-day data releases.
14. **Sectors.** Homebuilders, utilities, REITs, long-duration tech.
15. **Evidence.**
    - Does the 10-yr/30-yr futures move persist past 12:30 p.m. CT?
    - Does the 5s30s curve steepen?
    - Do swap spreads move (supply vs rates)?
    - Are other auctions that week also weak?
16. **Opposite.**
    - A "bad" auction already discounted by a pre-auction cheapening ("concession") can be followed by a rally **[PLAUSIBLE INTERPRETATION]**.
    - A strong auction can coincide with higher yields if data dominate that day.
17. **Misconceptions.**
    - Reading bid-to-cover alone. Tail and dealer takedown matter more.
    - Treating "indirects = foreign central banks". The category includes domestic funds bidding through dealers.
    - Ignoring the SOMA add-on.
18. **Historical example — 10-year auction, Tue 10 Nov 2026.**
    - $42 bn at a high yield of 5.020%, vs WI 5.01% → ~1 bp tail.
    - Bid-to-cover 2.46 (avg 2.60).
    - Indirects 61.2% (avg 76.65%), directs 29.0%, dealers 9.8%.

    Sources: secondary: [investingLive](https://investinglive.com/news/u-s-treasury-sells-42-billion-of-10-year-notes-at-a-high-yield-of-5-02/), [PrimeRates](https://primerates.com/?p=14087) **[VERIFIED FACT — secondary]**.

    The same morning, October CPI was released (PrimeRates). Treasury 10-year par: 4.88% (9 Nov) → 4.98% (10 Nov) → 5.10% (12 Nov) → 5.15% (13 Nov); 30-year 5.26% → 5.47% ([Treasury curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611)) **[VERIFIED FACT]**.

    **Attribution warning:** CPI at 7:30 a.m. CT and the auction at 12:00 p.m. CT fall on the same day, so a close-to-close yield change cannot be credited to the auction. Intraday futures data would be needed **[PLAUSIBLE INTERPRETATION]**. Reference structure: 10-yr 12 May 2026 PDF above.

#### B3.9 Quarterly refunding (borrowing estimates, refunding statement, TBAC)

1. **Measures.**
   - Treasury's quarterly financing plan: net marketable borrowing; end-of-quarter cash assumptions; coupon/FRN/TIPS auction sizes; forward guidance on sizes; bills policy; buybacks.
   - The Treasury Borrowing Advisory Committee (TBAC: dealers and investors) gives recommendations and charge presentations.
   - The primary-dealer survey covers expectations.
2. **Publisher.** US Treasury, Office of Debt Management.
3. **Frequency/time.**
   - Feb, May, Aug, Nov.
   - Monday: marketable borrowing estimates. Time not stated on the release; convention 2:00 p.m. CT **[UNVERIFIED]**.
   - Wednesday 7:30 a.m. CT (8:30 a.m. ET): refunding statement plus TBAC minutes/report **[VERIFIED FACT]** ([2 Nov 2026 release](https://home.treasury.gov/news/press-releases/sb0675/)).
   - Next: Wed 3 Feb 2027 **[VERIFIED FACT]**.
4. **Official source.** home.treasury.gov press releases; TBAC materials (e.g. [TBAC recommended financing table, 4 Nov 2026](https://home.treasury.gov/system/files/221/TBACRecommendedFinancingTableByRefundingQuarter-11042026.pdf), search result only).
5. **Why markets care.** Coupon supply sets duration supply, which moves term premium. Guidance like "maintain … for the next several quarters" anchors expectations. Changes in that wording can move the long end by themselves **[PLAUSIBLE INTERPRETATION]**.
6. **Components that matter.**
   - Net borrowing vs the prior estimate.
   - Coupon size changes by tenor.
   - Wording of forward guidance.
   - Bills share and buybacks.
   - TBAC charge topics (e.g. Nov 2026: SOFR-indexed FRNs; possible changes to 20- and 30-year issuance) ([TBAC minutes](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
7. **Consensus role.** The primary-dealer survey and sell-side previews form the consensus. A financing estimate "vs guided" is how markets frame it (e.g. $618 bn vs $628 bn guided for Q4 2026) ([borrowing estimate](https://home.treasury.gov/news/press-releases/sb0675/)) **[VERIFIED FACT]**.
8. **Revisions.** Each quarter revises the prior quarter's estimate. Revisions reflect receipts and outlays and the cash balance. The upward revision in Jul 2023 to $1.007 tn (+$274 bn vs May) is the canonical shock ([Jul 31 2023](https://home.treasury.gov/news/press-releases/jy1662)) **[VERIFIED FACT]**.
9. **Stronger/weaker.**
   - Larger coupon increases, or long-end tilts → bear steepening, higher term premium.
   - Tilting to bills → lower long-end supply → flatter curve.

   **[ESTABLISHED THEORY]** for direction; magnitude **[debated]**.
10. **Policy/growth.** Heavy coupon supply tightens financial conditions without Fed action. Markets watch whether the Fed views this as substituting for hikes **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Duration investors (pensions/LDI, insurers), foreign reserve managers, dealers, money funds (bills), basis funds.
12. **Cross-asset.** A long-end supply surprise moves 10s/30s up and equities down. USD is ambiguous **[PLAUSIBLE INTERPRETATION]**.
13. **NQ vs ES.** NQ is more exposed to term-premium shocks **[PLAUSIBLE INTERPRETATION]**.
14. **Sectors.** Housing, utilities, REITs, long-duration growth.
15. **Evidence.**
    - The 10s30s and 5s30s curve on Wednesday from 7:30 a.m. CT.
    - The following week's 3-yr/10-yr/30-yr auction tails.
    - Term-premium model estimates (B3.10).
16. **Opposite.** "Smaller than feared" long-end increases rally bonds and stocks (Nov 2023 is the frequently cited case: Treasury increased the 10- and 30-year "at a more moderate rate" — [statement](https://home.treasury.gov/news/press-releases/jy1864) **[VERIFIED FACT]** for the wording). The market reaction that day was **not retrieved** **[UNVERIFIED]**.
17. **Misconceptions.**
    - "Bigger deficit = immediate bond selloff." Timing works through *announced supply* and *guidance*.
    - Ignoring buybacks. Nov 2026: up to $70 bn of off-the-run liquidity-support buybacks and up to $25 bn for cash management ([statement](https://home.treasury.gov/news/press-releases/sb0678)) **[VERIFIED FACT]**.
18. **Historical example — Aug 2023: refunding plus Fitch downgrade.**
    - **31 Jul 2023:** Treasury raised the Q3 borrowing estimate to $1.007 tn, +$274 bn vs May ([release](https://home.treasury.gov/news/press-releases/jy1662)) **[VERIFIED FACT]**.
    - **1 Aug 2023:** Fitch cut the US from AAA to AA+, citing "a steady deterioration in standards of governance" ([NPR, secondary](https://www.npr.org/2023/08/01/1191481666/fitch-credit-rating-aaa-debt-default-debt-ceiling)) **[VERIFIED FACT — secondary]**. Time of day **[UNVERIFIED]**.
    - **2 Aug 2023, 7:30 a.m. CT:** coupon sizes increased across tenors, and "further gradual increases will likely be necessary in future quarters" ([statement](https://home.treasury.gov/news/press-releases/jy1671)) **[VERIFIED FACT]**.
    - Treasury par yields ([Jul](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202307), [Aug 2023](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202308)) **[VERIFIED FACT]**:

      | Date | 10-year | 30-year | 2-year |
      |---|---|---|---|
      | 31 Jul 2023 | 3.97% | 4.02% | 4.88% |
      | 1 Aug | 4.05% | — | — |
      | 2 Aug | 4.08% | — | — |
      | 3 Aug | 4.20% | 4.32% | 4.90% |
      | 21 Aug | 4.34% | 4.45% | — |

    - A **bear steepening** with front-end yields barely moved is the signature of a term-premium/supply shock rather than a Fed-path shock **[PLAUSIBLE INTERPRETATION]**.
    - Attribution: the downgrade, the refunding and strong US data overlapped. Treat any split between them as **[UNVERIFIED]**.
    - Current baseline (Nov 2026 refunding): sizes unchanged, with guidance to maintain them "for the next several quarters". TBAC sees increases "likely … in the second half of FY2027", concentrated in 2- to 10-year tenors ([statement](https://home.treasury.gov/news/press-releases/sb0678), [TBAC](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
    - 10-year 4.95% (3 Nov) → 4.90% (4 Nov) → 4.84% (5 Nov) **[VERIFIED FACT]**. The midterm elections fell on 3 Nov 2026, which confounds attribution.

**Issuance mix and bills share [ESTABLISHED THEORY / PLAUSIBLE INTERPRETATION].**
- More bills means less duration supply, which lowers term premium in the short run. It also means more rollover exposure to the policy rate and more reliance on money-fund and RRP-sourced demand.
- TBAC has historically referenced a guideline range for the bills share of marketable debt. The specific range figure was not verified this session **[UNVERIFIED]**.
- Treasury expects to adjust bills around the TGA path: reduce in December, increase in January ([statement](https://home.treasury.gov/news/press-releases/sb0678)) **[VERIFIED FACT]**.

#### B3.10 Yield curve shape, real yields (TIPS) and term premium

1. **Measures.**
   - **Curve slope.** 2s10s = 10y − 2y. 3m10y = 10y − 3m.
   - **Real yields.** TIPS yields, the inflation-protected real return.
   - **Breakeven inflation.** Nominal − real, approximately.
   - **Term premium.** The extra yield for holding long bonds versus rolling short ones. It is **not observable**; it is estimated by models **[ESTABLISHED THEORY]**.
2. **Publishers.**
   - Treasury: daily par nominal and real curves.
   - NY Fed: ACM term premia (Adrian, Crump, Moench). A five-factor no-arbitrage model, maturities 1–10 years, data from 1961, daily and monthly ([NY Fed](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs)) **[VERIFIED FACT]**.
   - Fed Board: Kim-Wright. A three-latent-factor affine model that uses survey forecasts of the 3-month bill as a "noisy proxy" to discipline expectations. Generally posted weekly on Tuesdays, with data to the prior Friday ([Fed Board](https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm)) **[VERIFIED FACT]**.
3. **Frequency/time.** Continuous in markets. Treasury par curves are published end of day; release time not verified **[UNVERIFIED]**. Kim-Wright weekly; ACM page gives no stated schedule **[VERIFIED FACT]**.
4. **Official source.** [Treasury nominal curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611); [real curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202611); NY Fed ACM; Fed Board Kim-Wright.
5. **Why markets care.**
   - Real yields are the opportunity cost for long-duration equities and gold.
   - Curve slope reflects the expected policy path and growth.
   - Term premium captures supply, fiscal and inflation-uncertainty risk.

   **[ESTABLISHED THEORY]** (discounting / expectations hypothesis + risk premium).
6. **Components that matter.**
   - *Why* the curve moves. The four "-ening" types:
     - bull steepening: front falls more (easing expected);
     - bear steepening: long rises more (term premium/supply/inflation risk);
     - bull flattening: long falls more (growth fear, flight to quality);
     - bear flattening: front rises more (hawkish Fed).
   - Real vs breakeven split of a 10-year move.
   - Term premium vs expected-path split from ACM/Kim-Wright. Model-dependent **[MODEL ASSUMPTION]**.
7. **Consensus role.** Not applicable directly. The comparison is with expectations embedded in OIS and with the SEP longer-run dot.
8. **Revisions.**
   - Model estimates are revised whenever models are re-estimated. Kim-Wright parameters are re-estimated "infrequently". It "may be revised or changed without notice" **[VERIFIED FACT]**.
   - Term-premium "history" can change after the fact. Do not treat a model print as a hard data point **[PLAUSIBLE INTERPRETATION]**.
9. **Stronger/weaker.**
   - Rising real yields with stable breakevens: tightening financial conditions, negative for long-duration equities.
   - Rising breakevens with stable reals: inflation fear. Commodities and value tend to outperform.

   **[ESTABLISHED THEORY]** for valuation direction; sector effects **[PLAUSIBLE INTERPRETATION]**.
10. **Policy/growth.**
    - Curve inversion (3m10y < 0) has preceded US recessions historically. That is a correlation; the lead time varies and false signals occur **[UNVERIFIED — widely reported empirical finding; NY Fed yield-curve model not fetched this session]**.
    - Re-steepening after inversion can come from cuts (bull) or term premium (bear). They have different meanings.
11. **Participants.** Real-money duration investors, LDI, foreign reserve managers, curve RV funds, CTAs (trend in bond futures), risk-parity funds (bond-equity correlation; D-003-03).
12. **Cross-asset.**
    - Higher real yields → stronger USD, weaker gold, lower equity multiples.
    - Bear steepening driven by term premium has historically coincided with equity pressure **[PLAUSIBLE INTERPRETATION]**.
    - The sign of the stock-bond correlation changes with the inflation regime **[UNVERIFIED here — see D-003-04]**.
13. **NQ vs ES.** NQ is more sensitive to real-yield moves via duration **[PLAUSIBLE INTERPRETATION]**. **[RESEARCH HYPOTHESIS H-B6]**: daily NQ minus ES returns have a significantly more negative beta to changes in the 10-year TIPS real yield than to changes in the 10-year breakeven, 2022–2026.
14. **Sectors.**
    - Steepening helps banks (NIM).
    - Rising reals hurt unprofitable growth, homebuilders and gold miners.
    - Rising breakevens help energy and materials.

    **[PLAUSIBLE INTERPRETATION]**.
15. **Evidence.**
    - Decompose any 10y move with TIPS (real) vs breakeven.
    - Check the 2y for path.
    - Check the weekly Kim-Wright and ACM updates for the term premium.
    - Check auction tails for supply.
16. **Opposite.**
    - Bull steepening from a growth scare (e.g. SVB) can coincide with equities *falling*, even though "lower yields = good for stocks".
    - Bear steepening from strong growth can coincide with equities *rising*.

    **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - "Inversion = imminent crash."
    - "Steepening = all-clear." The bear-steepening type is not.
    - "Term premium is a published fact." It is a model estimate.
18. **Historical examples.**
    - **SVB, Mar 2023.** 2-year 5.05% (8 Mar) → 4.03% (13 Mar). 10-year 3.98% → 3.55%. 2s10s ≈ −107 bp → −48 bp ([Treasury Mar 2023](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202303)) **[VERIFIED FACT]** for yields; spreads computed by me. Nasdaq.com (secondary) called it the largest 3-day 2-year decline since Oct 1987 ([article](https://www.nasdaq.com/articles/2-year-treasury-yield-posts-largest-3-day-decline-since-1987-stock-crash)) **[VERIFIED FACT — secondary]**. This is a *bull steepening* from a growth/stability scare.
    - **Aug 2023 bear steepening** (B3.9).
    - **Current regime (27 Nov 2026).** 2s10s +25 bp, 3m10y +59 bp, 10y real 2.79% (§B0) **[VERIFIED FACT]**.

#### B3.11 Tariffs and trade policy

1. **Measures.** Changes in import taxes, retaliation by partners, exemptions, legal challenges, trade deals. These are executive actions or legislation.
2. **Publishers.**
   - White House (executive orders, proclamations).
   - USTR.
   - Commerce (Section 232).
   - Federal Register.
   - CBP implementation notices.
   - Courts (legal challenges).

   Specific URLs not fetched **[UNVERIFIED]**.
3. **Frequency/time.** Unscheduled. Announcements have come after the close and on social media during the session (Apr 2025). Effective dates are often at 12:01 a.m. ET **[PLAUSIBLE INTERPRETATION]** from 2025 practice. The CBS live blog noted the reciprocal tariffs "had kicked in after midnight Eastern time" on 9 Apr 2025 ([CBS](https://www.cbsnews.com/news/stock-market-today-dow-jones-china-tariffs-trump-04-09-25)) **[VERIFIED FACT — secondary]**.
4. **Official source.** Federal Register, whitehouse.gov, ustr.gov. Treat social-media posts as primary *announcements* but verify the legal text.
5. **Why markets care.** Tariffs work three ways **[ESTABLISHED THEORY]** for channels:
   - a supply shock: higher prices, lower real income;
   - earnings margins: importers and exporters facing retaliation;
   - an uncertainty shock: capex delayed.

   They push the Fed in opposite directions: inflation up versus growth down.
6. **Components that matter.**
   - Rate levels and breadth (countries, products).
   - Effective dates and delays.
   - Exemptions (semiconductors, energy, etc.).
   - Retaliation.
   - Legal durability.
   - Negotiation signals.
7. **Consensus role.** No formal consensus. The reference is the *expected* tariff rate implied by prior reporting. Apr 2025 was a shock because rates far exceeded expectations **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** Frequent: pauses, exemptions, deals. The *reversal risk* is itself a catalyst (18).
9. **Stronger/weaker.** Escalation leads to equity selloff, higher vol and initially lower yields (growth fear). If foreign or levered holders sell Treasuries, yields can *rise* (18). De-escalation reverses this.
10. **Policy/growth.** The Fed faces a stagflation trade-off. Markets may price *cuts* (growth) while inflation expectations rise. That splits short-dated breakevens from the policy path **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.**
    - Discretionary macro funds.
    - Systematic deleveraging: vol-targeting funds and CTAs reduce exposure as realised vol spikes (D-003-03) **[PLAUSIBLE INTERPRETATION]**.
    - Foreign reserve managers.
    - Corporate hedgers.
    - Retail dip buyers.
12. **Cross-asset.**
    - Escalation: USD direction ambiguous. In Apr 2025, analysts cited foreign selling of US assets **[VERIFIED FACT]** that analysts said it (via ABC, secondary).
    - Gold up.
    - Oil down (growth).
    - Credit spreads wider.
    - VIX up.
13. **NQ vs ES.** NQ fell more on 3 Apr 2025 (Nasdaq −6% vs S&P −4.8%) and rose more on 9 Apr (Nasdaq +12.2% vs S&P +9.5%) **[VERIFIED FACT — secondary]**. Higher beta in both directions **[PLAUSIBLE INTERPRETATION]**: supply-chain exposure plus positioning.
14. **Sectors.**
    - Semis and hardware (China and Taiwan supply chains).
    - Autos.
    - Retailers and importers.
    - Industrials.
    - Ag exporters (retaliation).
    - Domestically focused small caps can be relatively insulated, or hurt by input costs.

    **[PLAUSIBLE INTERPRETATION]**.
15. **Evidence.**
    - Is the move broad (all sectors) or targeted?
    - Does USD fall alongside stocks (capital-flight signal)?
    - Do long yields rise during an equity selloff (a funding/foreign-selling red flag)?
    - Do official texts confirm the headlines?
16. **Opposite.**
    - "Worse than feared but less than worst-case" leads to relief rallies.
    - Bonds selling off *with* stocks, the opposite of the flight-to-quality convention (Apr 7–11 2025).
17. **Misconceptions.**
    - "Tariffs are paid by foreigners." The incidence is shared and an empirical question.
    - "Announced = implemented."
    - Chasing the first post-headline move without checking the official text.
18. **Historical example — April 2025.**
    - **2 Apr:** sweeping tariffs announced (time of day not retrieved **[UNVERIFIED]**).
    - **3 Apr:** S&P 500 −4.8%, "biggest one-day drop since June 2020"; Nasdaq −6% ([Axios, secondary](https://www.axios.com/2025/04/03/stock-market-tariffs-trump-trade-war)) **[VERIFIED FACT — secondary]**. 4 Apr index moves not retrieved **[UNVERIFIED]**.
    - **9 Apr:** a 90-day pause for most countries. S&P 500 +9.5% to 5,456.90; Nasdaq +12.2%; Dow +7.9% ([ABC/AP, secondary](https://abcnews.go.com/Business/wireStory/latest-sp-500-soars-95-biggest-gains-wwii-120624593)) **[VERIFIED FACT — secondary]**. Exact post time **[UNVERIFIED]**.
    - Treasury par yields ([Apr 2025](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202504)) **[VERIFIED FACT]**:
      - 10-year: 4.20% (2 Apr) → 4.01% (4 Apr), a flight to quality.
      - Then 4.26% (8 Apr) → 4.34% (9 Apr) → 4.48% (11 Apr).
      - 30-year: 4.41% (4 Apr) → 4.86% (10 Apr).
    - Long yields **rose while equities were still falling** (7–8 Apr). AP-quoted analysts pointed to hedge funds selling Treasuries for cash and possible foreign selling **[VERIFIED FACT]** that they said this; the mechanism is **[PLAUSIBLE INTERPRETATION / debated]**.
    - Lesson: the stock-bond hedge can fail in a policy-credibility shock. Case write-up: D-003-08.

#### B3.12 Government shutdowns (and fiscal deadlines)

1. **Measures.** A lapse in appropriations. Non-excepted federal operations stop, including statistical agencies such as BLS, BEA and Census. Economic data stop or are delayed.
2. **Publisher.** Congress / OMB (appropriations). Agencies post lapse notices. BLS and BEA revised schedules were **not fetched** this session **[UNVERIFIED]**.
3. **Frequency/time.** Unscheduled. Lapses begin at 12:01 a.m. ET on the first day without funding (usually 1 Oct, the fiscal-year start, or at a continuing resolution's expiry) **[ESTABLISHED THEORY]** for the institutional mechanism.
4. **Official source.** OMB and agency lapse plans; BLS/BEA release-schedule pages after reopening.
5. **Why markets care.**
   - Direct GDP drag, usually recovered after reopening **[PLAUSIBLE INTERPRETATION]**.
   - More important for traders: **missing data**. The Fed and markets lose the scheduled catalysts that normally reset expectations.
   - The Oct 2025 minutes: "Information on the labor market was limited by the federal government shutdown"; the September employment report was missing; the lack of spending data made activity hard to gauge ([Oct 2025 minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)) **[VERIFIED FACT]**.
6. **Components that matter.**
   - Which agencies are closed (BLS/BEA vs Treasury and the Fed, which are not appropriations-dependent for their market operations).
   - Duration.
   - Whether data are cancelled or only delayed.
   - Back-pay and missed-paycheck effects on spending.
7. **Consensus role.** Economist forecasts for delayed releases go stale. When the backlog releases come out, several months of data can arrive at once, so surprise measurement is harder **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** Releases after a shutdown can carry larger revisions and methodology notes (e.g. imputation for uncollected survey months) **[PLAUSIBLE INTERPRETATION]**. Specific BLS notes not fetched **[UNVERIFIED]**.
9. **Stronger/weaker.** A long shutdown raises growth-risk perception. During the blackout, private data (ADP, regional Fed surveys, the Beige Book) get more weight **[PLAUSIBLE INTERPRETATION]**.
10. **Policy/growth.** The Fed may keep policy steady or lean on private data. The Oct 2025 decision cut while data were missing ([statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm)) **[VERIFIED FACT]**.
11. **Participants.** Macro funds rely on alternative data; options markets reprice event-vol calendars (no CPI/NFP straddles to sell).
12. **Cross-asset.** Usually modest unless combined with a debt-ceiling standoff. A shutdown is **not** a default; Treasury continues paying debt **[ESTABLISHED THEORY]**.
13. **NQ vs ES.** No established differential.
14. **Sectors.** Government contractors and defense services. Regionally exposed consumer names (DC area). Airlines if air-traffic staffing is affected. **[PLAUSIBLE INTERPRETATION]**.
15. **Evidence.** Whether front-end pricing changes during the data blackout; behaviour of private data proxies; how markets react to the first post-reopening data dump.
16. **Opposite.** Equities can rally during shutdowns. No new bad data, a dovish Fed and lower event vol can coincide **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.** "Shutdown = default risk" (that is the debt ceiling, §B3.7). "Data will come out on the normal day after reopening": schedules are reset.
18. **Historical example — autumn 2025.**
    - The shutdown in effect in late Oct 2025 removed the September employment report and spending data before the 28–29 Oct FOMC ([minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm)) **[VERIFIED FACT]**.
    - Start and end dates and the full list of delayed or cancelled releases were **not fetched** **[UNVERIFIED]**.
    - Kevin's own history: the D-002 file may hold his personal notes. Not read for this part.

**Fiscal policy (non-shutdown) [compact].** Budget reconciliation, tax changes and deficit trajectories work through Treasury supply (B3.9) and growth.
- TBAC noted corporate tax receipts fell, which staff linked to "One Big Beautiful Bill" provisions. Interest costs and Medicare/Medicaid drove outlays ([TBAC minutes](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
- The dealer median sees a $2.14 tn shortfall in FY2028–29 at current coupon sizes **[VERIFIED FACT]**.
- Equity channel: the term premium plus sector-specific tax effects **[PLAUSIBLE INTERPRETATION]**.

#### B3.13 Banking and credit stress events (incl. discount window, emergency facilities)

1. **Measures.**
   - Solvency or liquidity failures of banks or non-banks.
   - Deposit flight.
   - Credit-spread blowouts.
   - Emergency official responses: discount window, special facilities, FDIC systemic-risk exceptions.
2. **Publishers.** FDIC, Fed, Treasury (joint statements); bank regulators; company filings.
3. **Frequency/time.** Unscheduled. Official responses have come on **Sunday evenings** before Asian markets and Globex activity. Example: the Fed's BTFP announcement on Sun 12 Mar 2023 at 6:15 p.m. EDT = 5:15 p.m. CT ([Fed release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm)) **[VERIFIED FACT]**.
4. **Official source.** federalreserve.gov press releases; FDIC press releases; the H.4.1 lending lines (primary credit, other credit facilities) for take-up.
5. **Why markets care.** Credit contraction leads to a growth hit and Fed easing expectations. Contagion risk.
6. **Components that matter.**
   - Uninsured-deposit concentration.
   - Unrealised securities losses.
   - The official backstop's breadth. BTFP: loans up to one year, collateral valued at par ([Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm)) **[VERIFIED FACT]**.
   - Discount window and H.4.1 lending.
   - SLOOS tightening (§B4).
7. **Consensus role.** None. Market-implied measures (bank CDS, KRE, front-end pricing) serve as real-time "consensus".
8. **Revisions.** Loss estimates, uninsured-deposit data and rescue terms evolve over days.
9. **Stronger/weaker.** A credible backstop stabilises markets. A partial backstop leads to rolling stress through weaker institutions **[PLAUSIBLE INTERPRETATION]**.
10. **Policy/growth.** Easing expectations jump. 2-year yields collapse (18). The Fed may separate financial-stability tools from rate policy **[PLAUSIBLE INTERPRETATION]**.
11. **Participants.** Depositors, bank equity and credit investors, short sellers, the FDIC and the Fed, money funds receiving deposit outflows.
12. **Cross-asset.**
    - Front-end yields down sharply.
    - Curve steepens (bull).
    - USD mixed.
    - Gold up.
    - Credit spreads wider.
    - VIX up.
    - Bank and regional-bank equities down hard.
13. **NQ vs ES.** In Mar 2023, falling yields supported megacap tech while banks fell. Relative NQ outperformance in a banking scare is plausible via the rates channel **[PLAUSIBLE INTERPRETATION]**. Index-level data were not retrieved **[UNVERIFIED]**.
14. **Sectors.** Regional banks, small caps (bank-funded), commercial real estate, crypto-linked (in 2023).
15. **Evidence.**
    - H.4.1 discount-window and facility usage (Thursday 3:30 p.m. CT).
    - Deposit data (Fed H.8; not fetched).
    - Bank-index relative strength.
    - The 2-year yield.
16. **Opposite.** A rescue that ends tail risk can spark a rally in growth equities, even as banks lag (lower rates).
17. **Misconceptions.**
    - "Discount-window borrowing = failure." The Fed encourages its use.
    - "Fed backstop = everything safe." Equity holders of failed banks are not protected.
18. **Historical example — SVB/Signature, Mar 2023.**
    - **Sun 12 Mar:** joint Treasury/Fed/FDIC actions plus BTFP ([Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm); [Treasury joint statement](https://home.treasury.gov/news/press-releases/jy1337), search result) **[VERIFIED FACT]**.
    - 2-year par yield 5.05% (8 Mar) → 4.03% (13 Mar) → 3.81% (17 Mar) ([Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202303)) **[VERIFIED FACT]**.
    - Market expectations swung from more hikes to pauses ([Nasdaq.com, secondary](https://www.nasdaq.com/articles/2-year-treasury-yield-posts-largest-3-day-decline-since-1987-stock-crash)).
    - Full case study: D-003-08.

**Regulatory developments [compact].** Bank capital and liquidity rules (e.g. eSLR, Basel endgame), Treasury clearing mandates and stablecoin rules change *balance-sheet capacity* and *demand for Treasuries and reserves*.
- The NY Fed notes that future liquidity-regulation changes could lower reserve demand ([Teller Window](https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/)) **[VERIFIED FACT]**.
- TBAC lists stablecoins as a source of growing bill demand ([TBAC](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
- Equity effect: mainly banks and brokers, through capital return capacity **[PLAUSIBLE INTERPRETATION]**.

#### B3.14 Geopolitical and commodity-supply shocks (oil, OPEC+, EIA weekly data, natural gas)

1. **Measures.**
   - War or conflict escalation, sanctions, shipping-lane disruptions.
   - OPEC+ quota decisions.
   - Refinery outages.
   - Weekly US petroleum balances: EIA WPSR covers crude and product inventories, refinery utilisation, production, implied demand.
   - Natural gas storage changes: EIA weekly.
2. **Publishers.**
   - EIA (US government).
   - OPEC Secretariat: decisions; URLs not fetched **[UNVERIFIED]**.
   - Governments and militaries (news; treat as secondary).
3. **Frequency/time.**
   - WPSR: Wednesday 9:30 a.m. CT (10:30 a.m. ET). Holiday weeks: Thursday 11:00 a.m. CT ([EIA](https://www.eia.gov/petroleum/supply/weekly/schedule.php)) **[VERIFIED FACT]**.
   - Natural gas storage: Thursday 9:30 a.m. CT; Thanksgiving week Wednesday 11:00 a.m. CT ([EIA](https://ir.eia.gov/ngs/schedule.html)) **[VERIFIED FACT]**.
   - The API private inventory estimate comes Tuesday afternoon; time **[UNVERIFIED]**.
   - OPEC+ meetings: irregular, often on weekends **[UNVERIFIED]**.
4. **Official source.** eia.gov; opec.org; Federal Register/OFAC for sanctions.
5. **Why markets care.** Energy feeds headline inflation and inflation expectations. That constrains the Fed (2026 regime: PCE 3.6% with energy cited; [Oct 2026 minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**. It is also a tax on consumers and a profit driver for energy equities.
6. **Components that matter.**
   - WPSR: crude stock change vs expectations, **gasoline and distillate** stocks (the Oct 2026 minutes cite "refined fuel supply constraints"), refinery utilisation, Cushing stocks, implied product demand.
   - Geopolitics: whether *physical* supply is lost versus only risk-premium priced.
   - OPEC+: actual barrels versus quotas.
7. **Consensus role.** Analyst surveys for weekly inventory changes (vendor-compiled; **[MODEL ASSUMPTION]** quality). Weekly data are noisy, so single-week surprises are low information unless confirmed **[PLAUSIBLE INTERPRETATION]**.
8. **Revisions.** WPSR weekly estimates are later reconciled with the monthly Petroleum Supply Monthly; detail not fetched **[UNVERIFIED]**.
9. **Stronger/weaker.**
   - Supply shock (oil up) → breakevens up → front-end yields up (hawkish) → equities down ex-energy.
   - Demand-driven oil rise (strong growth) can coincide with equities up.

   **[ESTABLISHED THEORY]** for supply vs demand decomposition logic.
10. **Policy/growth.** The Fed generally "looks through" energy shocks *unless* expectations de-anchor. In 2026 it hiked amid elevated inflation and flagged unanchoring risk ([Sep 2026 statement](https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm); [Oct minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**. Staff expected inflation to "step down sharply next year" as energy decelerates **[VERIFIED FACT]**.
11. **Participants.** Commodity trading advisors (trend), producers and airlines hedging, macro funds, sovereign actors.
12. **Cross-asset.**
    - Supply shock: oil up, breakevens up, nominal yields up, USD up (US as net energy exporter: **[PLAUSIBLE INTERPRETATION]**).
    - Gold up on geopolitics.
    - Equities down ex-energy.
    - VIX up.
13. **NQ vs ES.** ES contains more energy weight, which offsets part of the hit. NQ has little energy exposure and more rate sensitivity. NQ tends to be more hurt by inflationary supply shocks **[PLAUSIBLE INTERPRETATION]**. **[RESEARCH HYPOTHESIS H-B7]**: on WPSR Wednesdays in 2026, the NQ−ES 9:30–10:30 a.m. CT return spread is negatively related to the front-month crude return in the same window.
14. **Sectors.**
    - Energy (up).
    - Airlines, transports, chemicals, consumer discretionary (down).
    - Defense (geopolitics).
    - Utilities and gas-intensive industry (natural gas).
15. **Evidence.** Is the oil move confirmed by product cracks (refining stress) and by time spreads (backwardation = physical tightness)? Do breakevens rise? Does the 2-year rise (Fed reaction)?
16. **Opposite.**
    - "Sell the rumour, buy the fact": risk premium built pre-event collapses on a limited actual strike or disruption.
    - Oil falling on a war headline if it signals demand destruction.

    **[PLAUSIBLE INTERPRETATION]**.
17. **Misconceptions.**
    - Treating every geopolitical headline as an oil-supply event.
    - Reading the WPSR crude headline while ignoring products.
    - Assuming "war = buy gold/sell stocks" persistently. Many geopolitical selloffs fade; quantified evidence is in D-003-04/D-003-08 where available.
18. **Historical example — 2026 energy and Middle East episode.**
    - Fed communications referred to "the conflict in the Middle East". A reporter's question at the 17 Jun 2026 press conference referred to "the Iran war". Warsh described inflation as "in part reflecting supply shocks that have driven price increases in certain sectors, including energy" ([transcript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20260617.pdf)) **[VERIFIED FACT]**.
    - By September the Fed hiked. By October, staff estimated PCE at 3.6% ([minutes](https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) **[VERIFIED FACT]**.
    - TBAC's Nov 2026 presenter attributed the 10-year yield rise mainly to "capex-driven growth and energy price shocks" ([TBAC](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
    - Crude price levels, dates of escalation and equity reactions **[UNVERIFIED]**: not retrieved this session.

---

### B4. Minor and additional catalysts (compact)

| Catalyst | Publisher | Timing (CT) | Why it can matter | Label |
|---|---|---|---|---|
| Beige Book | Fed (rotating Reserve Bank summary) | 8×/yr; 2026: Jan 14 … Nov 25. ~1:00 p.m. CT | Anecdotal regional conditions. Weight rises when official data are missing (shutdowns) | Dates **[VERIFIED FACT]** ([page](https://www.federalreserve.gov/monetarypolicy/beige-book-default.htm)); time **[UNVERIFIED]** |
| Senior Loan Officer Survey (SLOOS) | Fed Board | Quarterly (Jan/Apr/Jul/Oct 2026), timed before FOMC | Bank lending standards and demand, a credit-channel leading indicator | **[VERIFIED FACT]** ([page](https://www.federalreserve.gov/data/sloos.htm)) |
| Discount window / SRF usage | Fed (H.4.1); NY Fed (SRP results) | Thu 3:30 p.m. CT; SRP results after each operation | Stress signals. SOFR above the SRF rate in Oct 2025 was a warning | **[VERIFIED FACT]** |
| Intermeeting / emergency Fed action | FOMC | Any time, incl. Sunday evenings | Largest single-event volatility; signals crisis severity | 3 Mar 2020 at 9:00 a.m. CT **[VERIFIED FACT]** |
| Foreign central banks (BoJ, ECB, BoE, PBoC, SNB) | Each bank | ECB Dec 16–17 2026. Others **[UNVERIFIED]** | Carry-trade unwinds (BoJ), global yields (ECB/BoE), CNY and liquidity (PBoC) | Partly **[UNVERIFIED]** |
| CFTC Commitments of Traders | CFTC | Fri 2:30 p.m. CT, data as of Tue | Positioning context (e.g. leveraged funds in ES/NQ/Treasury futures). Stale by 3 days | **[VERIFIED FACT]** |
| Treasury FX report | Treasury | Semiannual (by convention) | "Manipulator" labels can move USD/Asia FX | **[UNVERIFIED]** |
| TIC data (foreign holdings of US securities) | Treasury | Monthly, mid-month afternoon (convention) | Evidence for or against "foreigners selling Treasuries" narratives (Apr 2025) | **[UNVERIFIED]** |
| Sovereign rating actions | Fitch, Moody's, S&P | Unscheduled; often after the US close | Term-premium narrative. Fitch AA+ on 1 Aug 2023 | Fitch **[VERIFIED FACT — secondary]**; Moody's May 2025 **[UNVERIFIED]** |
| Monetary Policy Report testimony ("Humphrey-Hawkins") | Fed chair to Congress | Semiannual (Feb/Mar, Jun/Jul, by convention) | Two days of Q&A; can move the path like a press conference | **[UNVERIFIED]** (page not fetched) |
| Jackson Hole | KC Fed | Late August | Framework or regime signals (2022, 2026) | **[VERIFIED FACT]** |
| Elections | — | Scheduled; results overnight | Fiscal, tariff and regulatory path. Fed-oversight dimension noted for the 3 Nov 2026 midterms (Reuters via [Virginia Business](https://virginiabusiness.com/fed-holds-rates-steady-ahead-of-us-midterm-elections/)) | **[VERIFIED FACT — secondary]** for date |
| OPEC+ meetings | OPEC | Irregular | Supply quotas → oil → breakevens | **[UNVERIFIED]** |
| Natural gas storage | EIA | Thu 9:30 a.m. CT | Utilities, industrials, European spillover | **[VERIFIED FACT]** |
| Monthly Treasury Statement / MSPD | Treasury | MTS: 8th workday. MSPD: 4th business day | Deficit tracking, debt-limit headroom | **[VERIFIED FACT]** ([page](https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/cash-and-debt-forecasting/)) |
| Euro-area sovereign stress | ECB / markets | Unscheduled | The French–German 10-year spread surged to levels "not seen since the highs reached in 2011" (Oct 2026 minutes) | **[VERIFIED FACT]** |

**Notes, 2–4 lines each.**

- **Beige Book.** Directional colour, rarely a market mover alone. It matters most when official data are missing (B3.12) or when its tone diverges from hard data **[PLAUSIBLE INTERPRETATION]**. The 25 Nov 2026 edition's content was not read **[UNVERIFIED]**.
- **SLOOS.** Tightening standards precede slower credit growth. Markets mostly react through bank stocks and credit spreads, not index futures **[PLAUSIBLE INTERPRETATION]**. It is released with lag to the FOMC that already saw it.
- **Discount window / SRF.** Read the H.4.1 "primary credit" and "repurchase agreements" lines every Thursday. On 25 Nov 2026 they were $8.9 bn and ~$0 ([H.4.1](https://www.federalreserve.gov/releases/h41/current/)) **[VERIFIED FACT]**. A sudden jump with weak bank stocks = stress. A jump at quarter-end with calm banks = plumbing **[PLAUSIBLE INTERPRETATION]**.
- **Intermeeting moves.** Rare and crisis-linked. They usually *add* to fear on the day: a "what do they know?" reaction **[PLAUSIBLE INTERPRETATION]**. 3 Mar 2020 equity data: see D-003-08 C05 (AP, secondary).
- **Foreign central banks.**
  - BoJ hikes can trigger yen-carry unwinds that hit NQ overnight. The Aug 2024 episode is often cited; details **[UNVERIFIED]**, not fetched.
  - Euro-area spread stress (Oct 2026 minutes) is a live risk channel: higher global term premia lift US long yields **[PLAUSIBLE INTERPRETATION]**.
  - DST mismatch: ECB 14:15 CET is normally 7:15 a.m. CT, but 8:15 a.m. CT during the March US-first DST weeks **[ESTABLISHED THEORY]** for the arithmetic; the ECB time itself is **[UNVERIFIED]**.
- **CFTC COT.** Useful for regime context (extreme speculator positioning). Useless for timing because of the Tuesday-to-Friday lag **[PLAUSIBLE INTERPRETATION]**. Detail in D-003-03.
- **Rating actions.** Mechanical selling is limited because most mandates reference "government" rather than AAA for Treasuries. The 2011 and 2023 market effects remain **[debated]** **[PLAUSIBLE INTERPRETATION]**.
- **Elections.** Overnight Globex reactions to results. The equity effect depends on which fiscal, tariff and regulatory path becomes likely. Treat polls and prediction markets as expectations; their accuracy is out of scope **[PLAUSIBLE INTERPRETATION]**.

---

### B5. Cross-catalyst interaction rules

1. **Same-day stacking kills attribution.** CPI (7:30 a.m. CT) plus a 10-year auction (12:00 p.m. CT) on 10 Nov 2026 is the template. With daily data you cannot split them. You need intraday bars in each window **[PLAUSIBLE INTERPRETATION]**.
2. **Watch the 8 Dec 2026 auction.** The 10-year auction on Tue 8 Dec 2026 falls on day 1 of the FOMC meeting ([tentative schedule](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf), [FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)) **[VERIFIED FACT]**. TBAC dealers opposed moving auctions off FOMC days ([TBAC](https://home.treasury.gov/news/press-releases/sb0680)) **[VERIFIED FACT]**.
3. **The regime decides the sign.**
   - In an inflation-led regime, "good news is bad news" for rates-sensitive equities.
   - In a growth-scare regime, weak data and dovish Fed moves can still be equity-negative.
   - Always ask: *which risk is the market currently most afraid of?* **[PLAUSIBLE INTERPRETATION]**.
4. **Liquidity is a slow variable; events are fast.** Use the H.4.1, the DTS and repo rates to set *context* (is the system near the reserve floor?), not to time entries **[PLAUSIBLE INTERPRETATION]**.
5. **Fed communication regime shift (2026).** Less forward guidance means larger data-day moves and potentially larger decision-day surprises. Test with H-B3 before relying on it.

---

### Key takeaways

- **Times (CT).** Rule of thumb: CT = ET − 1 for all US releases, year-round.
  - FOMC statement 1:00 p.m. Press conference ~1:30 p.m. (convention, unverified this session). Minutes 1:00 p.m., three weeks later.
  - H.4.1 Thursday 3:30 p.m. DTS by 3:00 p.m. (prior day).
  - Coupon auctions usually close 12:00 p.m., or 10:30 a.m. on double-auction days. A "10:00 a.m. CT" figure for the competitive close is wrong; it is 10:30 (10:00 is a non-competitive deadline).
  - Refunding Wednesday 7:30 a.m.
  - EIA crude Wednesday 9:30 a.m. EIA gas Thursday 9:30 a.m.
  - COT Friday 2:30 p.m.
- **The regime has changed.** The Fed hiked on 16 Sep 2026 to 3.75–4.00%. The Oct hold had two hike-dissents. Chair Warsh rejects routine forward guidance. Energy-driven inflation sits at ~3.6% PCE. The 10-year is near 5% with a positively sloped curve. Old "Fed never surprises" heuristics are weaker.
- **Liquidity mechanics are accounting first, market effect second.** TGA up → reserves/RRP down is an identity. Reserves down → repo pressure is documented (2019, 2025). Reserves → equity prices is a debated correlation, not an established cause.
- **ON RRP is effectively exhausted** (de minimis since late 2025). Any TGA rebuild now drains reserves directly. The Fed's RMP tool ($40 bn/month from Dec 2025, zero by Oct 2026) is the buffer. Watch Treasury's ~$1.025 tn TGA peak guidance for late Nov and late Jan.
- **Auctions.** Judge results by tail versus WI, dealer takedown and indirects, not bid-to-cover alone. Long-end auctions in a high-term-premium regime are real intraday catalysts. This is a testable hypothesis, not a verified edge.
- **Refunding and term premium.** Supply guidance can move long yields without any Fed news. Aug 2023 was a bear steepening, 10-year 3.97% → 4.20% in three sessions, front end flat. Term premium is a *model estimate* (ACM, Kim-Wright) and gets revised.
- **Unscheduled shocks can break the stock-bond hedge.** In Apr 2025, long yields rose while equities fell (10-year 4.01% → 4.48% between 4 and 11 Apr). In Mar 2023, the 2-year fell ~100 bp in three sessions in a banking scare.
- **Shutdowns matter mostly through missing data.** The Oct 2025 FOMC decided without the September jobs report. A shutdown is not a default; the debt ceiling is the default channel.
- **Use evidence windows.** Check the 2-year and the 10-year (real vs breakeven), DXY and breadth in the first 15–60 minutes to classify an event's surprise. Do not rely on headline direction or on "convention".

### Incomplete / research gaps

- The web-fetch and search budgets ran out before these could be checked: press-conference start time; Beige Book and SLOOS release times; Monday refunding release time; ECB/BoJ/BoE/PBoC times; Treasury FX report and TIC schedules; Monetary Policy Report testimony dates.
- Equity reactions not retrieved:
  - 16 Sep 2026 hike; 28 Oct 2026 hold; 18 Dec 2024 SEP; 26 Aug 2022 Jackson Hole; 3 Mar 2020 intermeeting cut; 4 Apr 2025.
  - Exact time of the 9 Apr 2025 pause post; time of the Fitch announcement on 1 Aug 2023.
- No ACM or Kim-Wright term-premium values were retrieved (only methodology). The bills-share TBAC range was not verified.
- Not fetched:
  - 2025 shutdown start/end dates and the BLS/BEA revised schedules.
  - 2023 and 2025 debt-limit X-date estimates and legislation dates.
  - Moody's May 2025 downgrade.
  - Aug 2024 BoJ/yen-carry episode.
  - 2026 crude oil price levels and Middle East escalation dates.
- Kuttner (2001) and yield-curve recession evidence are cited from domain knowledge and should be fetched and checked.
- SOFR futures contract specs (CME) not fetched.
- H.4.1 reverse-repo split (ON RRP vs foreign official) not retrieved.
- All research hypotheses (H-B1 … H-B7) are untested.

### Sources

All accessed 2026-11-29.

**Federal Reserve Board**
- https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm — FOMC meeting dates 2025–2027, SEP asterisks, minutes release dates, three-week rule.
- https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm — Oct 2026 statement: 2:00 p.m. EDT, hold at 3.75–4.00, Cook and Hammack dissents.
- https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm — Sep 2026 statement: 25 bp hike, 12–0, "geopolitical developments".
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20251029a.htm — Oct 2025 statement: cut, QT to end 1 Dec 2025.
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20251210a.htm — Dec 2025 statement: cut to 3.50–3.75, reserves at ample, initiate purchases.
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20250409a.htm — minutes release time stamp (2:00 p.m. EDT).
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm — intermeeting cut, 10:00 a.m. EST.
- https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm — BTFP announcement, 6:15 p.m. EDT Sunday.
- https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261028.pdf — Warsh Oct 2026 press conference transcript.
- https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20260617.pdf — Jun 2026 transcript: Middle East conflict, energy supply shocks.
- https://www.federalreserve.gov/mediacenter/files/fomcpresconf20181219.pdf — Powell "automatic pilot" quote.
- https://www.federalreserve.gov/newsevents/speech/files/warsh20260828a.pdf — Warsh Jackson Hole 2026 speech.
- https://www.federalreserve.gov/newsevents/speech/powell20220826a.htm — Powell Jackson Hole 2022 speech.
- https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm — Oct 2026 minutes: RMPs zero, administered rates, PCE 3.6%, energy, euro spreads.
- https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm — Oct 2025 minutes: shutdown data gaps, repo pressure, ON RRP de minimis, end of runoff.
- https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260916.htm — Sep 2026 SEP medians.
- https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20241218.htm — Dec 2024 SEP medians.
- https://www.federalreserve.gov/releases/h41/ — H.4.1 schedule (Thursday, generally 4:30 p.m.).
- https://www.federalreserve.gov/releases/h41/current/ — H.4.1 of 27 Nov 2026 figures.
- https://www.federalreserve.gov/monetarypolicy/files/FOMC_ExtCommunicationParticipants.pdf — blackout period rules.
- https://www.federalreserve.gov/monetarypolicy/beige-book-default.htm — Beige Book 2026 dates.
- https://www.federalreserve.gov/data/sloos.htm — SLOOS description and 2026 months.
- https://www.federalreserve.gov/econres/notes/feds-notes/what-happened-in-money-markets-in-september-2019-20200227.html — Sept 2019 repo spike facts.
- https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm — Kim-Wright model description.

**Federal Reserve Bank of New York**
- https://www.newyorkfed.org/markets/opolicy/operating_policy_251210a — RMP launch, ~$40 bn first month, 12 Dec 2025 start.
- https://tellerwindow.newyorkfed.org/2026/03/31/the-implementation-of-reserve-management-purchases-to-maintain-ample-reserves/ — RMP rationale, TGA April seasonality, late-2025 tightening.
- https://www.newyorkfed.org/markets/reserve-management-reinvestment-purchases-faq — RMP/reinvestment FAQ, schedule timing.
- https://www.newyorkfed.org/markets/rrp_faq — ON RRP times, $160 bn cap.
- https://www.newyorkfed.org/markets/repo-agreement-ops-faq — SRP times and terms (FAQ dated 16 Sep 2026).
- https://www.newyorkfed.org/markets/desk-operations/reverse-repo — RRP operations page (no figures returned).
- https://www.newyorkfed.org/research/data_indicators/term-premia-tabs — ACM term premium description.

**US Treasury and TreasuryDirect**
- https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/cash-and-debt-forecasting/ — DTS by 4:00 p.m. next business day; MTS and MSPD timing.
- https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/ — DTS operating cash / TGA fields.
- https://fiscal.treasury.gov/reports-statements/dts/index.html — DTS description.
- https://home.treasury.gov/news/press-releases/sb0678 — Nov 2026 refunding statement.
- https://home.treasury.gov/news/press-releases/sb0680 — TBAC minutes, 3 Nov 2026.
- https://home.treasury.gov/news/press-releases/sb0675/ — Nov 2026 borrowing estimates; 8:30 a.m. Wednesday timing.
- https://home.treasury.gov/news/press-releases/jy1662 — Jul 2023 borrowing estimate ($1.007 tn).
- https://home.treasury.gov/news/press-releases/jy1671 — Aug 2023 refunding statement.
- https://home.treasury.gov/news/press-releases/jy1864 — Nov 2023 refunding statement.
- https://home.treasury.gov/news/press-releases/jy1337 — joint statement on SVB (search result only).
- https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf — Nov 2026–Jan 2027 coupon schedule.
- https://home.treasury.gov/system/files/221/TBACRecommendedFinancingTableByRefundingQuarter-11042026.pdf — TBAC financing table (search result only).
- https://www.treasurydirect.gov/instit/annceresult/press/preanre/2026/SPL_20260423_1.pdf — closing times notice (11:30 a.m. / 1:00 p.m. ET).
- https://treasurydirect.gov/instit/annceresult/press/preanre/2026/A_20260108_1.pdf — 3-yr note announcement (11:30 a.m. ET close, 35% max award).
- https://treasurydirect.gov/instit/annceresult/press/preanre/2026/R_20260512_3.pdf — 10-yr results, 12 May 2026 (bidder breakdown, definitions).
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611 — Nov 2026 par yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve&field_tdr_date_value_month=202611 — Nov 2026 real yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202307 — Jul 2023 yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202308 — Aug 2023 yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202303 — Mar 2023 yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202504 — Apr 2025 yields.
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202412 — Dec 2024 yields.

**Other official sources**
- https://www.eia.gov/petroleum/supply/weekly/schedule.php — WPSR schedule (Wed 10:30 a.m. ET; holiday Thu 12:00 p.m.).
- https://ir.eia.gov/ngs/schedule.html — natural gas storage schedule.
- https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm — COT schedule (Fri 3:30 p.m. ET).
- https://www.cmegroup.com/articles/2023/understanding-the-cme-group-fedwatch-tool-methodology.html — FedWatch methodology and assumptions.
- https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html — ECB meeting dates (no times given).

**Secondary sources (news)**
- https://investinglive.com/news/u-s-treasury-sells-42-billion-of-10-year-notes-at-a-high-yield-of-5-02/ — 10-yr auction 10 Nov 2026 vs averages.
- https://primerates.com/?p=14087 — 10-yr auction 10 Nov 2026 details, CPI same day.
- https://wolfstreet.com/2018/12/19/stocks-tank-3-after-fed-refuses-to-flip-flop/ — S&P 500 intraday drop, 19 Dec 2018.
- https://www.nasdaq.com/articles/2-year-treasury-yield-posts-largest-3-day-decline-since-1987-stock-crash — 2-yr 3-day decline, Mar 2023.
- https://www.npr.org/2023/08/01/1191481666/fitch-credit-rating-aaa-debt-default-debt-ceiling — Fitch downgrade, reasons.
- https://www.axios.com/2025/04/03/stock-market-tariffs-trump-trade-war — 3 Apr 2025 index drops.
- https://abcnews.go.com/Business/wireStory/latest-sp-500-soars-95-biggest-gains-wwii-120624593 — 9 Apr 2025 index gains, 10-yr yield context.
- https://www.cbsnews.com/news/stock-market-today-dow-jones-china-tariffs-trump-04-09-25 — 9 Apr 2025 index moves; tariffs effective after midnight ET.
- https://virginiabusiness.com/fed-holds-rates-steady-ahead-of-us-midterm-elections/ — Reuters on Oct 2026 decision, midterms 3 Nov 2026.
- https://news.bgov.com/capital-markets/fed-survey-sees-about-220-billion-in-bill-buying-over-12-months — dealer survey of bill buying (search result only).

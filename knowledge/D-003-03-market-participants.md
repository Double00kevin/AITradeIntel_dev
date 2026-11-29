# D-003-03 — Market Participants and Institutional Behavior

## What this file covers / how to use it

- Who trades US stocks and index futures, **why** each group transacts, and whether its decisions are discretionary, systematic (rules-based but chosen) or mechanical (forced by a mandate, a formula or a hedge).
- For each of the 15 participant types in the brief: what drives decisions, how the activity could move prices (as explicit causal chains), **what you can actually observe and where**, and **what can only be inferred**.
- A data-source toolkit (13F, N-PORT, ICI flows, CFTC COT/TFF, FINRA short data, TRACE, ETF disclosures, buyback disclosures, Rule 10b-18, Rules 605/606, Cboe/OCC volume, Fed Z.1, Form PF) with lags and blind spots.
- How to read bank and vendor "flow" commentary ("CTAs will sell $X bn", "vol-control supply") without mistaking a model output for an observation.
- Use it as a reference before you accept any sentence of the form "X were selling", and as a source of testable hypotheses. Options/dealer-hedging mechanics are only summarised here; the mechanics live in D-003-05-options-and-futures-mechanics.md. Calendar effects (month-end, rebalancing days, closing auction) live in D-003-06-intraday-market-behavior.md.

## Evidence-label legend

| Label | Meaning in this file |
|---|---|
| **[VERIFIED FACT]** | Checked against a primary/official source read for this file (SEC, FINRA, CFTC, Fed, ICI, exchange, fund documents) |
| **[EMPIRICAL FINDING]** | Result reported by a cited study or official staff analysis |
| **[ESTABLISHED THEORY]** | Textbook mechanism or definition |
| **[MODEL ASSUMPTION]** | Something a model, vendor or bank desk assumes in order to produce an estimate |
| **[PLAUSIBLE INTERPRETATION]** | Reasoned, consistent with evidence, not directly tested |
| **[UNVERIFIED]** | Could not be confirmed from a source read this session |
| **[RESEARCH HYPOTHESIS]** | A testable claim for Kevin to test |

"Trading-community belief" is used for conventional wisdom that is repeated often but is not evidence.

---

## 0. The core problem: you almost never see who traded

Before any participant profile, hold one fact in mind.

**The public tape shows trades, not traders.** A print on the consolidated tape tells you price, size, time and venue. It does not say whether the buyer was a pension fund, a retail account, a market maker or a CTA. **[ESTABLISHED THEORY]** (anonymous continuous markets). Regulators can see identities through their own audit trails, which is why the best participant-level evidence comes from regulator reports such as the CFTC/SEC Flash Crash report and the SEC GameStop staff report (§5). **[VERIFIED FACT]**

That gives an evidence ladder you should apply to every claim about "who is doing what":

| Rung | What it is | Example | How much weight |
|---|---|---|---|
| 1. Regulator analysis with account-level data | Staff report built on audit-trail or large-trader data | [SEC GameStop staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf); [CFTC/SEC May 6, 2010 report](https://SEC.GOV/files/marketevents-report.pdf) | Highest available to the public, still after the fact |
| 2. Mandatory disclosure, aggregated or lagged | 13F, N-PORT, COT/TFF, short interest, Form PF stats, Z.1 | COT is Tuesday positions released Friday | Real data, but late, partial, and categorised by someone else |
| 3. Peer-reviewed or central-bank empirical work | Studies of a mechanism over many episodes | Coval & Stafford on flow-driven fund trading | Tells you a mechanism exists on average, not that it drove today |
| 4. Model estimates | "CTA trigger levels", "vol-control selling", "dealer gamma" | Bank desk notes, vendor dashboards | **[MODEL ASSUMPTION]** outputs. Useful as scenarios, not observations |
| 5. Narrative | "Funds were dumping tech" in a headline | Financial TV, social media | Not evidence until rung 1–3 supports it |

**Rule for this knowledge base:** a statement that a participant *caused* a move needs rung 1, or rung 2–3 evidence plus timing that fits. Otherwise it is a **[PLAUSIBLE INTERPRETATION]** at best.

---

## 1. Data-source toolkit: what is observable, where, and how late

### 1.1 Summary table

| Dataset | Publisher | What it shows | Timing / lag | Big blind spots |
|---|---|---|---|---|
| Form 13F | SEC (EDGAR) | Long holdings of 13(f) securities by managers with ≥$100m discretion | Quarterly, due within 45 days of quarter end | No shorts; written options excluded; small positions can be omitted; snapshot only |
| Form N-PORT | SEC (EDGAR) | Registered fund portfolio holdings | Under amendments effective Nov 17, 2025: filed monthly within 30 days, each month public 60 days after month end | Still 2+ months stale |
| ICI weekly flows | Investment Company Institute | Estimated net flows to long-term mutual funds and ETF net issuance by category | Weekly, estimates, revised | Industry totals, no fund names, not intraday |
| CFTC COT / TFF | CFTC | Futures (and futures+options) open interest by trader category | Tuesday positions; generally Friday 3:30 p.m. ET = **2:30 p.m. CT** | Categories are broad; weekly snapshot; no intraday |
| Short interest | FINRA (and exchanges) | Short positions held, twice a month | Firms report by 6 p.m. ET on the 2nd business day after settlement date; publication about a week later | Snapshot; 2–3 week lag at publication |
| Daily short-sale volume | FINRA | Volume of trades marked short, per security, off-exchange (TRF/ADF/ORF) | Same day, by 6:00 p.m. ET | Not positions; dominated by liquidity provision (see §1.6) |
| TRACE | FINRA | Corporate bond trades | Reported within 15 minutes; disseminated on receipt, size-capped | Size caps hide block sizes; no identities |
| ETF holdings / premium-discount | Each ETF's website (Rule 6c-11) | Daily holdings, prior-day NAV, price, premium/discount, median spread | Daily before the open | Creation/redemption by named AP is not public |
| Buyback disclosure | Company 10-Q/10-K (Reg S-K Item 703) | Repurchases during the quarter | Quarterly, with the filing | Daily execution not disclosed |
| Rule 605 / 606 reports | Market centers / brokers | Execution quality; order routing and payment for order flow | Periodic | Aggregate, not trade-by-trade |
| Cboe / OCC volume | Cboe, OCC | Options volume and open interest; put/call ratios | Daily (Cboe), monthly (OCC) | No buyer/seller identity; no open/close at Cboe daily summary level |
| Fed Z.1 Financial Accounts | Federal Reserve Board | Sector balance sheets incl. household and pension equity holdings | Quarterly, ~10 weeks after quarter end | Household sector is largely a residual |
| SEC Private Funds Statistics (Form PF) | SEC staff | Hedge fund gross/net assets, leverage buckets, borrowing | Many months of lag | Aggregate only |

Each row is detailed below with sources.

### 1.2 Form 13F (institutional long holdings)

- **Who files:** institutional investment managers that "exercise investment discretion over $100 million or more in Section 13(f) securities." **[VERIFIED FACT]** ([SEC 13F FAQ](https://www.sec.gov/divisions/investment/13ffaq))
- **When:** "Each filing is due within 45 days after the end of the calendar quarter"; the SEC does "not grant any extensions." The FAQ gives May 15, 2026 for Q1 2026 and August 14, 2026 for Q2 2026. **[VERIFIED FACT]**
- **What is excluded:** "You should not include short positions on Form 13F"; shorts may not be netted against longs. Written options are not reported; listed puts/calls *held* may be. Open-end mutual fund shares are not 13(f) securities. Positions under both 10,000 shares and $200,000 may be omitted. **[VERIFIED FACT]**

**What this means for you:**
- 13F → shows a manager's long book as of one day, up to ~45 days later → by the time you see "Fund X added NVDA", the position may already be gone. **[PLAUSIBLE INTERPRETATION]**
- A hedge fund can be net short a stock while its 13F shows only a long position (the short leg is invisible). So "13F shows hedge funds own more of X" is not "hedge funds are bullish X". **[VERIFIED FACT]** for the exclusion; **[PLAUSIBLE INTERPRETATION]** for the consequence.
- Long put holdings may appear on a 13F as a line item; a reader who treats a put line as a bullish holding is misreading it. **[PLAUSIBLE INTERPRETATION]**

### 1.3 Form N-PORT (registered fund holdings)

- The SEC's 2024 amendments require funds to file N-PORT "on a monthly basis and within 30 days after the end of each month", and "each monthly report will be public 60 days after the end of the month." Previously only the third month of each quarter was public. Effective November 17, 2025; fund groups under $1 billion had until May 18, 2026. **[VERIFIED FACT]** ([SEC fact sheet IC-35308](https://sec.gov/files/ic-35308-fact-sheet.pdf))
- Use: see what mutual funds and ETFs held two months ago. Not a timing tool. **[PLAUSIBLE INTERPRETATION]**

### 1.4 ICI weekly fund flows

- ICI publishes weekly estimates of net new cash flow to long-term mutual funds and ETF net issuance, split into equity, hybrid, bond and commodity categories. The release viewed for this file was dated November 25, 2026 for the week ended November 18, 2026. **[VERIFIED FACT]** ([ICI combined flows](https://www.ici.org/research/stats/combined_flows))
- ICI's own caveats: weekly flows "are estimates that represent industry totals", based on reporting from funds holding more than 98% of assets; prior weeks are revised; monthly data are collected separately. **[VERIFIED FACT]**
- Use: slow-moving context about whether money is moving into or out of equity funds. A one-week number cannot explain a one-hour move. **[PLAUSIBLE INTERPRETATION]**

### 1.5 CFTC Commitments of Traders (COT) and Traders in Financial Futures (TFF)

- Positions are "calculated as of the close of business of Tuesday"; the CFTC receives firm data Wednesday morning; reports are "generally published each Friday at 3:30 pm Eastern Time." **[VERIFIED FACT]** ([CFTC COT descriptions](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm))
- **Central Time:** 3:30 p.m. ET = **2:30 p.m. CT**, year-round (ET and CT shift together for DST). Holidays can move the release. **[VERIFIED FACT]**
- The TFF report (financial futures such as E-mini S&P 500, Nasdaq-100, Treasuries) splits reportable open interest into **Dealer/Intermediary, Asset Manager/Institutional, Leveraged Funds, Other Reportables**. **[VERIFIED FACT]**

**How to use it carefully:**
- TFF "Leveraged Funds" ≈ hedge funds and CTAs/CPOs, but the category is assigned by the CFTC from trader classification, not by strategy. Treat "Leveraged Funds net short ES" as "this bucket was net short on Tuesday", not "hedge funds are bearish". **[PLAUSIBLE INTERPRETATION]**
- Many futures positions are one leg of a hedge or a basis/relative-value trade (e.g., long cash bonds, short Treasury futures). A large net short in a category can be the hedge leg of a position that is neutral overall. **[PLAUSIBLE INTERPRETATION]**
- By Friday afternoon the data are three trading days old; for a day trader it is weekly context, not a signal. **[PLAUSIBLE INTERPRETATION]**

### 1.6 Short interest vs daily short-sale volume (the most common retail misread)

**Short interest (positions):**
- FINRA member firms report short positions in all customer and proprietary accounts twice a month, due "by 6 p.m. Eastern Time on the second business day" after the settlement date. FINRA's 2026 schedule shows, for example, settlement Nov 13 → due Nov 17 → published Nov 24; settlement Nov 30 → due Dec 2 → published Dec 9. **[VERIFIED FACT]** ([FINRA short interest](https://www.finra.org/filing-reporting/short-interest))

**Daily short-sale volume (trades):**
- FINRA's daily files give "aggregated volume by security for all short sale trades" reported to its Trade Reporting Facilities, the ADF and the ORF during normal market hours, posted "no later than 6:00:00pm ET" the same day. **[VERIFIED FACT]** ([FINRA daily short sale volume files](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files)). Note: these are **off-exchange** reports; exchange-executed short sales are not in FINRA's TRF files. **[VERIFIED FACT]** (from the facilities listed)
- FINRA: "short sale volume data does not—and is not intended to—equate to reported bi-monthly short interest information", and the two "are not necessarily correlated." **[VERIFIED FACT]** ([FINRA Information Notice 5/10/19](https://www.finra.org/rules-guidance/notices/information-notice-051019))
- FINRA gives an example where a firm fills a customer order by first selling from its own account to another firm, and that inter-firm trade "is reported as short" even though the offsetting purchase from the customer does not appear, which "can make short volume look more concentrated than it is." **[VERIFIED FACT]**

**Why "short volume" is mostly liquidity provision, not bearish bets:**
1. A market maker that sells to an incoming buyer often has no inventory → that sale is marked short. **[ESTABLISHED THEORY]** (inventory accounting).
2. Regulation SHO excepts broker-dealers "engaged in bona fide market making activities" from the locate requirement, so they can meet customer demand in fast markets; the exception "does not include activity that is related to speculative selling strategies." **[VERIFIED FACT]** ([SEC Reg SHO investor page](https://sec.gov/investor/pubs/regsho.htm))
3. More than 90% of retail marketable orders are routed to wholesalers (SEC, 2022), and wholesalers fill many retail buys from their own account. **[VERIFIED FACT]** ([SEC press release 2022-225](https://www.sec.gov/news/press-release/2022-225))
4. Therefore: heavy retail *buying* in a stock → wholesaler sells to those buyers → much of that selling is marked short → "short volume ratio" rises on a day the stock is being bought. **[PLAUSIBLE INTERPRETATION]** (each link is sourced; no source read this session quantifies the share of short volume that is market-making, so "mostly" is an interpretation, not a measured figure).

**Practical rule:** "50% of today's volume was short!" is not a bearish signal by itself. Short *interest* (positions held) and borrow cost are the relevant squeeze inputs, and both are lagged or vendor-sourced. Squeeze mechanics: see D-003-02-stock-catalysts.md.

### 1.7 TRACE (corporate bonds)

- Corporate bond trades must be reported "within 15 minutes of time of execution" (FINRA Rule 6730(a)(1)); individual trades are disseminated on receipt with size caps: investment grade shown as "5MM+" above $5 million, high yield as "1MM+" above $1 million. **[VERIFIED FACT]** ([FINRA TRACE timeframes](https://www.finra.org/filing-reporting/trade-reporting-and-compliance-engine-trace/trace-reporting-timeframes))
- Use: credit-market stress shows up in bond prints and spreads (see D-003-04-intermarket-and-sector-rotation.md §8). The caps mean you cannot see the true size of the largest trades. **[VERIFIED FACT]**

### 1.8 ETF creation/redemption and shares outstanding

- Rule 6c-11 ETFs issue and redeem "creation units" with authorized participants (APs) in exchange for a basket plus cash; ETFs may use "custom baskets" under written policies. **[VERIFIED FACT]** ([SEC ETF small-entity compliance guide](https://www.sec.gov/investment/exchange-traded-funds-small-entity-compliance-guide))
- Each business day before the open, the ETF's website must show the holdings used for NAV (ticker, identifier, quantity, weight), the prior day's NAV, market price and premium/discount, and the median bid-ask spread over 30 days; a premium/discount above 2% for more than seven consecutive trading days must be disclosed with an explanation. **[VERIFIED FACT]**
- **Shares outstanding** changes are the footprint of net creations/redemptions. Many issuers post daily shares outstanding, and ICI aggregates "ETF net issuance" weekly. **[PLAUSIBLE INTERPRETATION]** for the per-issuer posting practice (not required in the guide text read); **[VERIFIED FACT]** for ICI's net issuance series.
- What is *not* public: which AP created/redeemed, and whether a creation reflects end-investor demand or an AP/market maker covering a short ETF position it built while selling to buyers. **[PLAUSIBLE INTERPRETATION]**

### 1.9 Company buyback disclosures and Rule 10b-18

- After the Fifth Circuit vacated the 2023 Share Repurchase Disclosure Modernization rule on December 19, 2023, the SEC says "the disclosure requirements revert to those in effect prior to the Final Rule's effective date" (Item 703 of Regulation S-K, Forms 10-Q/10-K). **[VERIFIED FACT]** ([SEC announcement](https://sec.gov/newsroom/whats-new/further-announcement-regarding-share-repurchase-disclosure-modernization-rule))
- Under pre-2023 Item 703, issuers give a table of repurchases for each month of the quarter (shares bought, average price, shares bought under announced programs, remaining authorization) in the 10-Q/10-K. **[UNVERIFIED]** — the SEC page read links to but does not reproduce Item 703's text; check Item 703 directly before relying on field names.
- **Rule 10b-18** is a voluntary safe harbor with four daily conditions (one broker-dealer; not the opening trade or the last 10/30 minutes; a price cap; ≤ 25% of four-week ADTV, or one block a week) **[VERIFIED FACT]** ([17 CFR 240.10b-18, Cornell LII](https://www.law.cornell.edu/cfr/text/17/240.10b-18)). Full condition table: D-003-02-stock-catalysts.md §4.6.
- **Aggregate size:** S&P Dow Jones Indices reported S&P 500 Q3 2025 buybacks of $249.0 billion and a 12-month total of $1.020 trillion; the top 20 companies were 49.5% of Q3 buybacks; the 1% excise tax reduced Q3 2025 operating earnings by 0.36%. **[VERIFIED FACT]** (index provider's tally) ([S&P DJI press release, Dec 18, 2025](https://press.spglobal.com/2025-12-18-S-P-500-Q3-2025-Buybacks-Post-Modest-6-2-Gain-to-249-0-Billion-After-Declining-20-1-Amidst-Uncertainty-in-Q2-Q4-2025-Expenditures-Expected-to-Post-Similar-Growth,-As-2025-Anticipates-a-Record-1-Trillion))

### 1.10 Rules 605/606 and payment for order flow (PFOF)

- Rules 605 and 606 of Regulation NMS cover "Disclosure of Order Execution and Order Routing Information." **[VERIFIED FACT]** ([SEC Rules 605/606 page](https://www.sec.gov/divisions/marketreg/disclosure.htm))
- Rule 605: market centers publish monthly execution-quality statistics; Rule 606: brokers publish periodic routing reports including payment-for-order-flow arrangements. **[UNVERIFIED]** — the SEC page read lists the rule texts but does not summarise them; the descriptions here are from prior knowledge and should be checked against 17 CFR 242.605–606.
- The SEC GameStop staff report states that payments for order flow "can create a conflict of interest for the retail broker-dealer" and that the value can be split between price improvement and broker revenue. **[VERIFIED FACT]** ([SEC staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf))
- Use for you: 606 reports show *where your broker routes*, not what other traders are doing. They are a market-structure fact, not a flow signal. **[PLAUSIBLE INTERPRETATION]**

### 1.11 Cboe and OCC options volume

- Cboe's daily market statistics page gives call, put and total volume and open interest, and put/call ratios for total, index, exchange-traded products, equity, VIX and SPX/SPXW. **[VERIFIED FACT]** ([Cboe daily market statistics](https://www.cboe.com/us/options/market_statistics/daily/))
- OCC publishes monthly cleared contract volume by equity, index and futures, plus year-to-date ADV; e.g., August 2026 total contracts 1,444,031,363. **[VERIFIED FACT]** ([OCC August 2026 report](https://www.theocc.com/newsroom/views/2026/09-02-august-2026-monthly-volume-report))
- What volume cannot tell you: who bought vs sold, whether a trade opened or closed a position, and therefore the sign of dealer inventory. That gap is why "dealer gamma" is a model output (D-003-05-options-and-futures-mechanics.md). **[ESTABLISHED THEORY]** for the identity gap; **[MODEL ASSUMPTION]** for any dealer-sign inference.

### 1.12 Fed Z.1 Financial Accounts

- The Financial Accounts "are published four times per year, about 10 weeks following the end of each calendar quarter." **[VERIFIED FACT]** ([Z.1 introductory text](https://www.federalreserve.gov/releases/z1/20250911/html/introductory_text.htm))
- For the households and nonprofits sector: "Estimates are largely residual, derived from other sectors' data" (consumer credit is an exception). **[VERIFIED FACT]**
- Consequence: Z.1 household equity holdings are useful for long-run allocation context ("how much of household wealth is in stocks") but they are partly what is left over after other sectors are measured, and they arrive ~10 weeks late. **[PLAUSIBLE INTERPRETATION]**

### 1.13 SEC Private Funds Statistics (Form PF)

- The Q1 2025 report, built from filings received through November 13, 2025, shows hedge fund gross asset value rising from $9,491bn (2023Q1) to $12,590bn (2025Q1) and net asset value from $4,859bn to $5,419bn; qualifying hedge fund borrowings rose from 46.8% to 56.0% of GAV. **[VERIFIED FACT]** ([SEC Private Funds Statistics 2025 Q1](https://www.sec.gov/files/investment/private-funds-statistics-2025-q1.pdf))
- Lag: the 2025Q1 period was published using filings through mid-November 2025, i.e., many months later. This is structural context about leverage, not a trading input. **[VERIFIED FACT]** for dates; **[PLAUSIBLE INTERPRETATION]** for use.

---

## 2. Participant summary table

D/S/M = Discretionary / Systematic / Mechanical. Most real participants are a mix; the dominant mode is listed first.

| # | Participant | Why they trade | D/S/M | What's observable & where | What needs inference |
|---|---|---|---|---|---|
| 1 | Retail traders | Speculation, saving, attention, news | D (some S via apps/bots) | Aggregate: retail-flow proxies from public TAQ (BJZZ method); account counts in SEC reports; broker 606 routing | Which retail cohort, motive, size; whether retail moved price or followed it |
| 2 | Institutional asset managers | Client mandates, benchmarks, alpha | D and S | 13F (45-day lag), N-PORT (60-day lag), ICI flows, TFF "Asset Manager" | Current positioning, intent, timing of trades |
| 3 | Mutual funds | Investor subscriptions/redemptions, manager views | D, with mechanical flow-driven trades | ICI weekly flows; N-PORT; fund reports | Which stocks are being bought/sold today because of flows |
| 4 | Pension funds | Liability matching, policy allocation, benefit payments | Rules-based/mechanical rebalancing + D | Z.1 pension sector (quarterly); public plan reports; 13F for in-house managed books | Rebalancing size, timing and instruments (futures vs cash) |
| 5 | Hedge funds | Absolute return, relative value, macro, event | D and S | 13F longs only; TFF "Leveraged Funds"; Form PF aggregates (long lag) | Shorts, gross/net, crowding, de-grossing events |
| 6 | Market makers | Earn spread/rebates, manage inventory | S/mechanical | Quotes, spreads, depth; Rule 605 stats; FINRA short volume (indirect) | Inventory, risk limits, when they widen or step back |
| 7 | Options dealers | Make markets in options, hedge delta | Mechanical hedging of a discretionary book | Options volume/OI (Cboe/OCC); prices/IV | Sign and size of dealer inventory → gamma (model) |
| 8 | CTAs | Managed futures mandates (often trend) | S | TFF "Leveraged Funds" (mixed); index returns of CTA indices (vendor) | Current position, signal thresholds, AUM in each market |
| 9 | Trend-following funds | Time-series momentum | S | Same as CTAs; academic return series | Same |
| 10 | Vol-targeting funds | Keep portfolio vol near a target | Mechanical | Product docs; realized vol (computable) | AUM, target, lookback, rebalancing speed |
| 11 | Risk-parity funds | Equalise risk contributions across assets | Mechanical/S | Fund docs; academic/central-bank estimates | AUM, leverage, vol/correlation inputs, timing |
| 12 | HFT firms | Market making, short-horizon arbitrage, directional micro-signals | S | Message traffic, quote changes, hidden behind anonymous tape | Which firm, inventory, when they demand vs supply liquidity |
| 13 | Arbitrageurs | Close price gaps (futures-cash, ETF-NAV, merger spreads) | S/D | Basis, ETF premium/discount, merger spreads | Capital, funding, when limits bind |
| 14 | ETF authorized participants | Create/redeem when profitable | Mechanical given price gap | Shares outstanding/net issuance; holdings; premium/discount | Who created, why, and whether it reflects end demand |
| 15 | Corporate buyback programs | Return capital, offset dilution, signal | D (board) + rules (10b-18, plans) | Authorizations (8-K/press), quarterly Item 703 tables, S&P DJI aggregates | Daily execution, blackout timing, price sensitivity |

---
## 3. Participant profiles

Every profile uses the same template:

- **Why they transact**
- **What influences decisions**
- **Decision mode** (discretionary / systematic / mechanical)
- **How activity could affect market behavior** (causal chains)
- **Observable** (what and where)
- **Inference only** (what you cannot see)
- **Evidence** (studies, official reports)
- **For Kevin** (relevance to momentum stocks, NQ/ES, single-stock inverse ETFs)

### 3.1 Retail traders

**Why they transact:** saving for retirement, speculation, reacting to news and attention, social-media themes, hedging (rare). **[PLAUSIBLE INTERPRETATION]**

**What influences decisions:** attention (top-gainer lists, news, social media), app design, price level and option affordability, recent returns, availability of zero-commission trading. **[EMPIRICAL FINDING]** for attention (Barber et al., below).

**Decision mode:** mostly discretionary; a growing share uses rules (scanners, alerts, automated orders), but there is no public measure of that share. **[UNVERIFIED]**

**How activity could affect market behavior:**
- Attention shock (headline, top-gainers list) → concentrated retail buying in a few names → market makers fill and hedge → price pressure in small/illiquid names → partial reversal later. **[EMPIRICAL FINDING]** for the reversal pattern in Robinhood herding (Barber et al.), **[PLAUSIBLE INTERPRETATION]** for the hedging link.
- Retail options buying in short-dated calls → dealers sell calls and buy stock to hedge → upward pressure **only if** dealers end up net short calls. In GME, the SEC found the opposite of the popular story (below). **[EMPIRICAL FINDING]**

**Observable:**
- Retail marketable order flow can be approximated from public trade data: retail orders internalized by wholesalers typically receive sub-penny price improvement, and Boehmer, Jones, Zhang & Zhang use that signature to identify retail buys and sells. **[EMPIRICAL FINDING]** ([Boehmer, Jones, Zhang & Zhang, *Journal of Finance* 76(5), 2021](https://econpapers.repec.org/RePEc:bla:jfinan:v:76:y:2021:i:5:p:2249-2305))
- Broker routing (Rule 606), account-level counts only in regulator reports. **[VERIFIED FACT]**

**Inference only:** which retail cohort is buying, their holding period, whether retail *led* a move or *chased* it. Vendors' "retail flow" indicators are proxies built on assumptions like the sub-penny rule. **[MODEL ASSUMPTION]**

**Evidence:**
- BJZZ: stocks with net retail buying outperform those with net retail selling by about 10 basis points over the following week; order-flow persistence explains less than half of that; only "suggestive evidence" that retail orders carry firm-level information. **[EMPIRICAL FINDING]**
- Barber, Huang, Odean & Schwarz: Robinhood users trade more on attention; outages reduce trading most in high-attention stocks; the top daily Robinhood purchases averaged −4.7% abnormal returns over the following 20 days. **[EMPIRICAL FINDING]** ([*Journal of Finance* 77(6), 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:6:p:3141-3190))
- SEC GameStop staff report: unique accounts trading GME rose from under 10,000 at the start of January 2021 to nearly 900,000 by January 27; individual-customer GME options volume rose from $58.5 million (Jan 21) to $2.4 billion (Jan 27). Staff concluded that "it was the positive sentiment, not the buying-to-cover, that sustained the weeks-long price appreciation." **[EMPIRICAL FINDING]** ([SEC staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf))

**For Kevin:** momentum names on scanners are by construction attention-heavy. The Barber et al. finding (heavy herding → negative subsequent abnormal returns) is a reason to treat "everyone is buying it" as a fade risk on multi-day horizons, not a confirmation. **[RESEARCH HYPOTHESIS]** — see H3-1 in §6.

### 3.2 Institutional asset managers (umbrella category)

**Why they transact:** to deploy client money against a mandate and benchmark (index funds, active equity, multi-asset, insurance general accounts, sovereign funds, endowments). Two very different motives sit inside this label:
1. **Flow-driven trades** (money in/out, index changes, mandated rebalancing) — largely mechanical.
2. **View-driven trades** (active stock picking, sector tilts) — discretionary. **[ESTABLISHED THEORY]**

**What influences decisions:** benchmark weights, tracking-error limits, client flows, risk committees, earnings and valuation research, liquidity (they need size). **[PLAUSIBLE INTERPRETATION]**

**Decision mode:** discretionary for active managers; systematic for quant managers; mechanical for index funds.

**How activity could affect market behavior:**
- Large order → split by execution algorithms over hours/days (VWAP, participation rate) → persistent one-sided pressure that can look like a "trend" intraday. **[PLAUSIBLE INTERPRETATION]** (execution practice; the Flash Crash report documents one such algorithm, §5.1)
- Index inclusion / deletion → index-tracking funds must trade at the effective date (closing auction) → closing-auction imbalance. Details in D-003-06-intraday-market-behavior.md. **[ESTABLISHED THEORY]**

**Observable:** 13F (quarterly, 45-day lag, longs only), N-PORT for registered funds (60-day lag), TFF "Asset Manager/Institutional" positions in index and Treasury futures (weekly), ICI flows (weekly). **[VERIFIED FACT]**

**Inference only:** current positioning, intent, and whether a given day's selling is theirs. Headlines like "institutions were selling" are almost never sourced to data available that day. **[PLAUSIBLE INTERPRETATION]**

**Evidence:** see mutual funds (Coval & Stafford) and pensions (Harvey, Mazzoleni & Melone) below.

**For Kevin:** the two observable things with same-day relevance are (a) scheduled index events (known in advance), and (b) TFF trend in asset-manager net long ES/NQ as weekly background. Neither tells you who is selling at 10:15 a.m.

### 3.3 Mutual funds

**Why they transact:** (1) investor subscriptions and redemptions force buying/selling; (2) manager decisions. **[ESTABLISHED THEORY]**

**What influences decisions:** flows (which follow past performance), benchmark, cash buffers, liquidity rules, manager views. **[PLAUSIBLE INTERPRETATION]**

**Decision mode:** discretionary portfolio choice, but **mechanical** when flows are extreme.

**How activity could affect market behavior:**
- Large outflows → fund must sell existing holdings → selling concentrated in the stocks these funds commonly own → temporary price pressure → later recovery (liquidity providers earn the reversal). **[EMPIRICAL FINDING]** (Coval & Stafford)
- Predictable forced trades → other traders front-run them. **[EMPIRICAL FINDING]**

**Observable:** ICI weekly estimated flows by category; N-PORT holdings (60-day lag); fund annual/semiannual reports. **[VERIFIED FACT]**

**Inference only:** today's forced trades in specific names. You can infer *exposure* to flow-driven selling (stocks heavily held by funds with outflows) only with lagged holdings. **[PLAUSIBLE INTERPRETATION]**

**Evidence:** Coval & Stafford, using mutual fund trades driven by flows, 1980–2003: funds with large outflows sell existing holdings and funds with large inflows buy, creating price pressure in commonly held securities; investors trading against constrained funds earn large returns for providing liquidity; flow-driven trades are predictable, which gives an incentive to front-run. **[EMPIRICAL FINDING]** ([Coval & Stafford, *JFE* 86(2), 2007](https://ideas.repec.org/a/eee/jfinec/v86y2007i2p479-512.html))

**For Kevin:** mostly multi-day/weekly. Relevant if a momentum stock is a crowded fund holding during an outflow period — a **[RESEARCH HYPOTHESIS]**, not something you can see intraday.

### 3.4 Pension funds

**Why they transact:** to pay benefits decades ahead; to keep a policy mix (e.g., a target stock/bond split); to manage liability risk (interest-rate hedging for defined-benefit plans). **[ESTABLISHED THEORY]**

**What influences decisions:** policy allocation and rebalancing bands, funded status, liability discount rates, benefit payment schedules, board decisions. **[PLAUSIBLE INTERPRETATION]**

**Decision mode:** strategic allocation is discretionary (set by boards infrequently); **rebalancing is rules-based** (calendar or threshold), so close to mechanical.

**How activity could affect market behavior:**
- Stocks outperform bonds over a month/quarter → equity weight drifts above target → rebalancing sells equities, buys bonds → short-lived pressure on equities around rebalancing dates. **[EMPIRICAL FINDING]** (Harvey et al.)
- Predictable timing → front-running by faster traders. **[EMPIRICAL FINDING]**

**Observable:** Z.1 pension sector balance sheets (quarterly, ~10-week lag); public plans' annual reports and investment policy statements; 13F where a pension manages assets in-house and meets the threshold. **[VERIFIED FACT]** for Z.1; **[PLAUSIBLE INTERPRETATION]** for 13F coverage of pensions (not confirmed plan-by-plan).

**Inference only:** aggregate rebalancing size on a given month-end; bank "pension rebalancing estimates" depend on assumed AUM, target weights, bands and timing. **[MODEL ASSUMPTION]**

**Evidence:** Harvey, Mazzoleni & Melone: when stocks become overweight, funds sell equities and buy bonds, which lowers equity returns by about 17 basis points over the next day, after controlling for momentum, reversals and macro information; they estimate the cost at about $16 billion a year; the predictability lets others front-run. **[EMPIRICAL FINDING]** ([NBER WP 33554](https://www.nber.org/papers/w33554); [Duke Fuqua summary](https://www.fuqua.duke.edu/duke-fuqua-insights/what-do-pensions-lose-from-rebalancing), sample 1997–2023). This is a working paper, not yet confirmed as peer-reviewed in sources read here. **[UNVERIFIED]** (publication status)

**For Kevin:** month-end and quarter-end can carry predictable allocation flows. Whether they are visible in NQ/ES on the specific days you trade is a testable question (H3-2). Calendar details: D-003-06-intraday-market-behavior.md.

### 3.5 Hedge funds

**Why they transact:** absolute return with many styles — long/short equity, event-driven, macro, relative value (incl. Treasury basis), quant/stat-arb, multi-manager "pod" platforms. **[ESTABLISHED THEORY]**

**What influences decisions:** information and views, risk limits (stop-outs at pod level), leverage and margin from prime brokers, crowding, funding costs. **[PLAUSIBLE INTERPRETATION]**

**Decision mode:** both discretionary and systematic; risk reduction ("de-grossing") can become **mechanical** when limits are hit.

**How activity could affect market behavior:**
- Crowded long/short book → a shock hits a common position → risk limits force simultaneous de-grossing → popular longs fall and popular shorts rise at the same time (a "factor" or "momentum" unwind) even without news. **[PLAUSIBLE INTERPRETATION]** (the AQR note in §3.10 cites the August 2007 quant unwind as a case where market-neutral selling moved stock-level prices while the broad market was flat)
- Leverage and margin increases → procyclical deleveraging → amplified moves. **[EMPIRICAL FINDING]** in BIS analysis of August 2024 (indirect evidence; see §5.4).

**Observable:**
- 13F longs only (no shorts) — so 13F "hedge fund ownership" overstates bullishness. **[VERIFIED FACT]**
- TFF "Leveraged Funds" positions (weekly). **[VERIFIED FACT]**
- Form PF aggregates: GAV $12,590bn vs NAV $5,419bn in 2025Q1; borrowings 52.3% of GAV for all hedge funds. **[VERIFIED FACT]** ([SEC Private Funds Statistics](https://www.sec.gov/files/investment/private-funds-statistics-2025-q1.pdf))

**Inference only:** shorts, net/gross exposure, crowding. Prime-broker "positioning" data cited in media are proprietary to those banks and cannot be checked. **[UNVERIFIED]**

**For Kevin:** sudden simultaneous drops in high-momentum names with no news, while the index is relatively stable, are *consistent with* de-grossing, but you cannot confirm it from public data on the day. Write it down as a hypothesis and check later sources (e.g., regulator or central-bank reviews). **[PLAUSIBLE INTERPRETATION]**

### 3.6 Market makers (equities, ETFs, wholesalers)

**Why they transact:** earn the bid-ask spread and exchange rebates, and payment-for-order-flow-linked retail volume; they are paid for immediacy, not for direction. **[ESTABLISHED THEORY]**

**What influences decisions:** inventory risk, volatility, adverse selection (getting run over by informed flow), capital and risk limits, exchange obligations for registered market makers. **[ESTABLISHED THEORY]**

**Decision mode:** systematic, close to mechanical in quote management.

**How activity could affect market behavior:**
- Rising volatility → higher inventory risk → wider spreads and thinner depth → each order moves price more → volatility rises further (liquidity feedback). **[ESTABLISHED THEORY]**; the Flash Crash shows an extreme case where buy-side E-mini depth fell to about $58 million, "less than 1% of its depth from that morning's level." **[EMPIRICAL FINDING]** ([CFTC/SEC report](https://SEC.GOV/files/marketevents-report.pdf))
- Retail buying internalized by wholesalers → wholesaler sells short to fill → hedges in the lit market → the public tape shows the hedge, not the retail order. **[PLAUSIBLE INTERPRETATION]**

**Observable:** quotes, spreads, displayed depth (Level 2 / book), Rule 605 execution statistics, FINRA daily short volume (indirect). Internalization share is visible only in regulator studies: in GME about 80% of off-exchange trades were internalized, three wholesalers handled 88% of internalized dollar volume, and off-exchange share of GME dollar volume fell from 62.60% (Jan 21) to 32.83% (Jan 28), which staff suggested may reflect wholesalers avoiding internalization when hedging became harder. **[EMPIRICAL FINDING]** ([SEC staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf))

**Inference only:** inventory, risk limits, when they will step back. **[PLAUSIBLE INTERPRETATION]**

**For Kevin:** in fast markets the "level" you are watching may have no real size behind it. A level that breaks on low size during wide spreads is weaker evidence than one that breaks on heavy two-sided volume. **[PLAUSIBLE INTERPRETATION]** (test: H3-4).

### 3.7 Options dealers

**Why they transact:** make markets in options; they are usually not trying to bet on direction and hedge the delta of their book in the underlying or futures. **[ESTABLISHED THEORY]**

**What influences decisions:** net option inventory (the sign of which is not public), delta/gamma/vega limits, volatility, time to expiry. Mechanics (delta, gamma, charm, vanna, 0DTE): D-003-05-options-and-futures-mechanics.md. **[ESTABLISHED THEORY]**

**Decision mode:** the book is taken on discretionarily; **hedging is mechanical**.

**How activity could affect market behavior (summary only):**
- If dealers are net long gamma → they sell rallies and buy dips to stay delta-neutral → dampened moves. If net short gamma → they buy rallies and sell dips → amplified moves. **[ESTABLISHED THEORY]** for the hedge arithmetic; **[MODEL ASSUMPTION]** for which sign holds today.

**Observable:** volume, open interest, implied volatility (Cboe, OCC). **[VERIFIED FACT]**

**Inference only:** who is long/short each contract. Public OI does not reveal dealer sign. **[ESTABLISHED THEORY]**

**Evidence that the popular story can be wrong:** SEC staff "did not find evidence of a gamma squeeze in GME during January 2021": options volume was driven mostly by put buying and market makers were buying calls rather than writing them; "these observations by themselves are not consistent with a gamma squeeze." **[EMPIRICAL FINDING]** ([SEC staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf))

**For Kevin:** treat MenthorQ-style gamma levels as **[MODEL ASSUMPTION]** outputs and record whether they "worked" in your own log. D-003-05 explains the assumptions.

### 3.8 CTAs (Commodity Trading Advisors)

**What the term means:** "CTA" is a **regulatory registration** category in US futures law (advisers on futures trading), not a strategy. Many CTAs run trend-following, but some run carry, macro, short-term or discretionary programs. **[ESTABLISHED THEORY]** (common usage; registration framework not re-read this session — **[UNVERIFIED]** for the legal definition wording)

**Why they transact:** managed-futures mandates from investors seeking diversifying returns. **[PLAUSIBLE INTERPRETATION]**

**What influences decisions:** for trend CTAs, past price trends over multiple lookbacks, volatility-scaled position sizing, risk budgets. **[EMPIRICAL FINDING]** for the trend construction used in academic replications (§3.9).

**Decision mode:** systematic.

**How activity could affect market behavior:**
- Trend turns down + volatility rises → signal shrinks AND vol-scaled size shrinks → futures selling across equity indices → adds to pressure in an existing decline. **[PLAUSIBLE INTERPRETATION]** (follows from the construction; magnitude unknown)
- Sharp reversal after a long trend → trend followers are "wrong-footed" and cut → can accelerate the reversal. **[PLAUSIBLE INTERPRETATION]**

**Observable:** TFF "Leveraged Funds" bucket (includes CTAs but also hedge funds); published CTA/trend index returns from vendors (you can regress them on market returns to infer exposure, with lag). **[VERIFIED FACT]** for TFF categories.

**Inference only:** current positions and "trigger levels". Bank estimates of "CTA selling if ES closes below X" are outputs of a replication model with assumed lookbacks, assumed AUM, assumed volatility scaling and assumed execution horizon. **[MODEL ASSUMPTION]** — see §4.

**Size sanity check:** AQR's 2018 note argued trend-following trading would likely be "a single-digit percentage of any day's market volume." **[EMPIRICAL FINDING]** (manager's estimate, with a conflict of interest — AQR runs these strategies). ([AQR, "Not Risk Parity Funds"](https://www.aqr.com/library/aqr-publications/not-risk-parity-funds))

### 3.9 Systematic trend-following funds

**Why they transact:** to harvest time-series momentum: assets that have gone up (down) over the past months tend to keep going for a while. **[EMPIRICAL FINDING]**

**What influences decisions:** past returns over several horizons, volatility-scaled sizing, diversification across dozens of futures markets. **[EMPIRICAL FINDING]**

**Decision mode:** systematic.

**How activity could affect market behavior:** as CTAs (§3.8). Note the direction of causality in the academic findings: trend returns *exist*; that does not prove trend funds *cause* trends. Moskowitz et al. link the pattern to under-reaction and delayed over-reaction, and find speculators profit at hedgers' expense. **[EMPIRICAL FINDING]**

**Observable / inference:** as CTAs.

**Evidence:**
- Moskowitz, Ooi & Pedersen: time-series momentum across 58 liquid equity index, currency, commodity and bond futures; returns persist for 1–12 months then partially reverse; a diversified portfolio earns substantial abnormal returns with little exposure to standard factors and "performs best in extreme markets." **[EMPIRICAL FINDING]** ([*JFE* 104(2), 2012](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250))
- Hurst, Ooi & Pedersen: 67 markets (29 commodities, 11 equity indices, 15 bond markets, 12 currency pairs), 1880–2016; positive returns in each decade for 1-, 3- and 12-month signals; positive in 8 of the 10 largest 60/40 drawdowns; low correlation to stocks and bonds; average Sharpe ratio about 0.4 per market. **[EMPIRICAL FINDING]** ([AQR page](https://www.aqr.com/library/journal-articles/a-century-of-evidence-on-trend-following-investing); [paper PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf))

**For Kevin:** trend followers trade the same index futures you trade, but on daily-to-monthly signals. Their influence, if any, would show up around large multi-week trend breaks, not around intraday levels. **[PLAUSIBLE INTERPRETATION]**

### 3.10 Volatility-targeting funds (incl. "vol-control" indices and variable annuity overlays)

**Why they transact:** to keep portfolio volatility near a target (e.g., 10%). Exposure = target vol ÷ forecast vol. **[ESTABLISHED THEORY]**

**What influences decisions:** realized volatility over a lookback window (formula-driven), sometimes with caps and smoothing. **[ESTABLISHED THEORY]**

**Decision mode:** mechanical.

**How activity could affect market behavior:**
- Realized vol jumps → formula cuts exposure → selling equities (often futures) → if many funds do this, selling arrives *after* the vol spike, often over several days as the lookback updates. **[ESTABLISHED THEORY]** for the formula; **[PLAUSIBLE INTERPRETATION]** for market impact.
- Calm markets → exposure creeps up → steady buying in low-vol uptrends. **[ESTABLISHED THEORY]**

**Observable:** product documents and index rules (for vol-control indices); realized volatility, which you can compute yourself. **[PLAUSIBLE INTERPRETATION]**

**Inference only:** total AUM, targets, lookbacks, smoothing, rebalance timing. Hence any "vol-control supply" number is a **[MODEL ASSUMPTION]** output.

**Evidence:**
- Moreira & Muir: portfolios that take less risk when volatility is high earn large alphas and raise Sharpe ratios across equity factors and the currency carry trade, because volatility changes are not matched by proportional changes in expected returns. **[EMPIRICAL FINDING]** ([NBER w22208; *Journal of Finance* 2017](https://www.nber.org/papers/w22208)) — this explains *why* vol-targeting is popular, not how big it is.
- ECB Financial Stability Review (May 2020): "there may be funds with assets under management worth up to USD 2 trillion" in some form of volatility strategy; a stylised 8%-vol-target risk-parity model implies "assets worth nearly 225% of the portfolio's capital had to be sold" in March 2020; the ECB concludes these strategies "may have reinforced the downturn, but their contribution remains hard to quantify" and that precise information on size, leverage and allocations is lacking. **[MODEL ASSUMPTION]** (the 225% is a model figure, not observed trades) ([ECB FSR box](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.en.html))
- Counter-view: AQR (Feb 2018) argued vol-targeting selling is likely "not meaningful in the context of the overall market" and occurs mainly after a spike. **[PLAUSIBLE INTERPRETATION]** (manager estimate and argument, not an independent study; conflict of interest noted).

**For Kevin:** two credible institutions disagree on magnitude. That is exactly the situation where you should not trade on a headline number. Treat vol-control selling as a *possible* multi-day headwind after a realized-vol spike. **[PLAUSIBLE INTERPRETATION]**

### 3.11 Risk-parity funds

**Why they transact:** allocate so each asset class contributes equal risk; low-volatility assets (bonds) are levered up. **[ESTABLISHED THEORY]**

**What influences decisions:** volatilities and correlations across asset classes, leverage limits, vol target. **[ESTABLISHED THEORY]**

**Decision mode:** mechanical/systematic.

**How activity could affect market behavior:**
- Stocks and bonds fall together (correlation rises) → diversification fails → portfolio vol jumps → deleveraging across *all* assets, including bonds. **[MODEL ASSUMPTION]** (ECB stylised model) → links to the stock-bond correlation regime in D-003-04-intermarket-and-sector-rotation.md §9.

**Observable:** fund documents; academic and central-bank estimates. **[VERIFIED FACT]** that such estimates exist.

**Inference only:** AUM and leverage. Estimates differ: ECB ~USD 300 billion in about 100 risk-parity funds (2020); AQR's 2018 estimate of about $70 billion of global equities held by risk-parity strategies, mostly via futures. These are not the same quantity (AUM vs equity exposure) and come from different years. **[MODEL ASSUMPTION]**

**For Kevin:** risk parity matters most in regimes where stocks and bonds sell off together. Watch the stock-bond correlation (D-003-04 §9), not a headline about "risk parity selling".

### 3.12 HFT firms

**Why they transact:** short-horizon market making, cross-venue and cross-product arbitrage, and short-horizon directional trading on order-book and news signals. **[ESTABLISHED THEORY]**

**What influences decisions:** order-book imbalance, cross-market price differences, latency, macro news headlines, inventory. **[EMPIRICAL FINDING]** (Brogaard et al.)

**Decision mode:** systematic (automated).

**How activity could affect market behavior:**
- On average: HFT trades in the direction of permanent price changes and against transitory pricing errors → prices more efficient. **[EMPIRICAL FINDING]**
- In stress: HFT demands liquidity aggressively in the direction of the move and trades among itself ("hot potato") → volume spikes without net absorption → prices gap. **[EMPIRICAL FINDING]** (Flash Crash)

**Observable:** nothing by name on the public tape. Message traffic and quote flicker are indirect footprints. **[PLAUSIBLE INTERPRETATION]**

**Inference only:** which prints are HFT; inventory.

**Evidence:**
- Brogaard, Hendershott & Riordan: HFTs facilitate price efficiency on average, including on the most volatile days, by trading in the direction of permanent price changes and against transitory pricing errors, mostly with marketable orders; their passive limit orders are adversely selected; HFT trade direction predicts price changes over seconds and correlates with macro news and order-book imbalances. **[EMPIRICAL FINDING]** ([*RFS* 27(8), 2014](https://econpapers.repec.org/RePEc:oup:rfinst:v:27:y:2014:i:8:p:2267-2306.))
- Kirilenko, Kyle, Samadi & Tuzun: HFTs "did not cause the Flash Crash, but contributed to it by demanding immediacy"; they "exacerbated the Flash Crash by aggressively removing the last few contracts at best bids." **[EMPIRICAL FINDING]** ([*Journal of Finance* 72(3), 2017](https://econpapers.repec.org/RePEc:bla:jfinan:v:72:y:2017:i:3:p:967-998); [CFTC working-paper version](https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_flashcrash0314.pdf))
- CFTC/SEC report: HFTs traded over 27,000 contracts, about 49% of volume, in a 14-second window while their net buying was small. **[EMPIRICAL FINDING]**

**For Kevin:** HFT is why the first touch of a level after a macro headline is decided in milliseconds. Your edge, if any, is not in being first; it is in judging whether the follow-through has two-sided participation. **[PLAUSIBLE INTERPRETATION]**

### 3.13 Arbitrageurs

**Why they transact:** to profit from price gaps between linked instruments: index futures vs cash basket, ETF vs NAV, ADR vs local share, merger spreads, convertible vs stock, Treasury cash vs futures. **[ESTABLISHED THEORY]**

**What influences decisions:** size of the gap vs transaction and funding costs, capital, margin, borrow availability. **[ESTABLISHED THEORY]**

**Decision mode:** systematic for index/ETF arbitrage; discretionary for merger arbitrage.

**How activity could affect market behavior:**
- Selling in ES futures → futures trade below fair value vs the cash basket → arbitrageurs buy futures and sell stocks/SPY → the shock transmits from futures to cash equities within seconds. **[EMPIRICAL FINDING]**: on May 6, 2010 the E-mini fell about 3% in four minutes and arbitrage trades drove "the price of SPY also down approximately 3%." ([CFTC/SEC report](https://SEC.GOV/files/marketevents-report.pdf))
- When capital is scarce or volatility spikes, arbitrage capacity shrinks → gaps persist longer (ETF discounts, basis dislocations). **[ESTABLISHED THEORY]** ([Shleifer & Vishny, "The Limits of Arbitrage", *JF* 52(1), 1997](https://econpapers.repec.org/RePEc:bla:jfinan:v:52:y:1997:i:1:p:35-55): arbitrage requires capital, is risky and is done by specialists using other people's money, so it can fail when prices move far from fundamentals.)

**Observable:** the gaps themselves (futures fair-value premium, ETF premium/discount on issuer sites, merger spreads). **[VERIFIED FACT]** for ETF premium/discount disclosure.

**Inference only:** who is arbitraging and how much capacity is left.

**For Kevin:** NQ/ES lead and cash equities follow via arbitrage. A single-stock inverse ETF is also tied to its underlying by swaps and creation/redemption, so in a fast move its price can deviate from the stated daily objective. See D-003-07-inverse-etf-mechanics.md. **[PLAUSIBLE INTERPRETATION]**

### 3.14 ETF authorized participants (APs)

**Why they transact:** to profit when an ETF's price moves away from the value of its basket: buy the basket and create shares when the ETF is rich; buy ETF shares and redeem when it is cheap. **[ESTABLISHED THEORY]**

**What influences decisions:** premium/discount vs costs, hedging ability, balance-sheet capacity. ICI: when the ETF price is within a narrow band around basket prices, "engaging in arbitrage is a money-losing proposition." **[VERIFIED FACT]**

**Decision mode:** mechanical given the price gap (but APs choose whether to participate).

**Key facts:**
- APs "receive no compensation from the ETF" and have "no legal obligation to create or redeem the ETF's shares." **[VERIFIED FACT]** ([ICI, *The Role and Activities of Authorized Participants of ETFs*, March 2015](https://www.ici.org/doc-server/pdf%3Appr_15_aps_etfs.pdf))
- About 90% of daily ETF trading happens in the secondary market without creations or redemptions (ICI, 2015 data). **[EMPIRICAL FINDING]**

**How activity could affect market behavior:**
- Heavy buying of an ETF → market makers sell ETF shares short to buyers → later they or an AP create shares by delivering the basket → buying pressure in the underlying stocks **after** the ETF trade. **[PLAUSIBLE INTERPRETATION]**
- For leveraged/inverse ETFs the creation is usually against cash and swaps, and the fund's daily rebalance happens near the close. See D-003-07. **[PLAUSIBLE INTERPRETATION]**

**Observable:** shares outstanding and ICI weekly ETF net issuance; daily holdings and premium/discount under Rule 6c-11. **[VERIFIED FACT]**

**Inference only:** whether creations reflect end-investor demand, and the timing of the underlying trades.

**For Kevin:** rising shares outstanding in an inverse ETF does not mean "smart money is bearish". It means net creations occurred; buyers can be hedgers, short-term traders, or market makers covering. **[PLAUSIBLE INTERPRETATION]**

### 3.15 Corporate buyback programs

**Why they transact:** return capital, offset dilution from stock compensation, signal undervaluation, adjust capital structure. **[ESTABLISHED THEORY]**

**What influences decisions:** board authorization, cash flow, leverage targets, share price, stock-comp dilution, the 1% excise tax (small per S&P DJI figures above), and legal constraints (Rule 10b-18 safe harbor; insider-trading law; trading plans). **[VERIFIED FACT]** for 10b-18 and the excise tax effect.

**Decision mode:** discretionary at board level; execution often rules-based (broker-run programs, 10b5-1 plans).

**How activity could affect market behavior:**
- Steady buyback demand → a persistent bid, especially in large caps that dominate the total (top 20 companies ≈ half of S&P 500 Q3 2025 buybacks). **[PLAUSIBLE INTERPRETATION]** built on **[VERIFIED FACT]** concentration.
- 10b-18 volume limit (25% of ADTV) and the ban on the opening print and the final 10/30 minutes → buyback buying, if it uses the safe harbor, is spread through the session and away from the open and close. **[VERIFIED FACT]** for the rule; **[PLAUSIBLE INTERPRETATION]** for actual execution (the safe harbor is voluntary).
- "Buyback blackout windows" before earnings reduce corporate demand → trading-community belief that markets are weaker in blackout periods. Blackouts are company policy, not a single SEC rule, and no source read here measures their market effect. **[UNVERIFIED]**

**Observable:** authorizations (8-K/press releases), quarterly repurchase tables in 10-Q/10-K (Item 703; see §1.9 caveat), share count changes, S&P DJI aggregates. **[VERIFIED FACT]**

**Inference only:** daily execution and price sensitivity. An authorization is permission, not a commitment to buy. **[PLAUSIBLE INTERPRETATION]**

**For Kevin:** a buyback announcement is a stock catalyst (D-003-02-stock-catalysts.md). Its size relative to market cap and ADTV matters more than the headline dollar figure. **[PLAUSIBLE INTERPRETATION]**

---
## 4. How to read "flow" estimates from banks and vendors

Sell-side desks and vendors publish numbers such as "CTAs have $X bn to sell below level Y", "vol-control funds will supply $Z bn this week", "dealers are long $W bn gamma", "pension rebalancing = $V bn of equity selling at month-end". These can be useful scenarios. They are **not observations**.

### 4.1 What every such estimate assumes

| Estimate | Typical inputs the model must assume | Label |
|---|---|---|
| CTA / trend positioning and "triggers" | Universe AUM; signal lookbacks and weights; vol-scaling window; current position; execution horizon | **[MODEL ASSUMPTION]** |
| Vol-control / vol-target supply | Total AUM; vol target; realized-vol lookback; caps; rebalancing frequency and lag | **[MODEL ASSUMPTION]** |
| Risk-parity deleveraging | AUM; leverage; asset weights; vol and correlation estimates | **[MODEL ASSUMPTION]** (ECB model shows how large the output is relative to its inputs) |
| Dealer gamma / "GEX" | Who is long/short each option (sign); hedge ratios; that dealers hedge fully and promptly | **[MODEL ASSUMPTION]** (D-003-05) |
| Pension / balanced-fund rebalancing | AUM subject to rebalancing; target weights; bands; calendar vs threshold; instrument (futures vs cash) | **[MODEL ASSUMPTION]** |
| Buyback "blackout" demand | Which companies are in blackout; how much they would buy otherwise | **[MODEL ASSUMPTION]**, partly **[UNVERIFIED]** |

### 4.2 A five-question check before you use one

1. **What is observed vs assumed?** If no input is observed data, the output is a scenario. **[PLAUSIBLE INTERPRETATION]**
2. **How big vs market volume?** A $10bn flow over a week in ES is different from $10bn in one closing auction. Ask for the time horizon. AQR's view that trend/vol-target trades are single-digit percentages of daily volume is one benchmark; the ECB's March 2020 model is another, much larger one. They disagree. **[EMPIRICAL FINDING]** (both are published estimates)
3. **Is the trigger already public?** If every desk publishes the same "CTA trigger", faster traders may pre-position, and the level may not behave as forecast. **[PLAUSIBLE INTERPRETATION]**
4. **Has this estimate been checked after the fact?** Ask whether the desk published hit rates. Most don't publicly. **[UNVERIFIED]**
5. **What would prove it wrong?** E.g., "if CTAs were heavy sellers, TFF Leveraged Funds net long in ES should fall on next Tuesday's data". If no check is possible, it's a story. **[RESEARCH HYPOTHESIS]** template.

### 4.3 How to write it in your notes

Bad: "CTAs sold today."
Better: "Desk X's model (assumptions unknown) estimated trend-follower selling below ES level Y; ES broke Y at 13:10 CT; next TFF (Tuesday positions, Friday 2:30 p.m. CT) will show whether Leveraged Funds' net ES position fell." **[PLAUSIBLE INTERPRETATION]** — this format keeps model, observation and test separate.

---

## 5. Attribution case studies: what good and bad participant evidence looks like

These are short; full case studies live in D-003-08-historical-case-studies.md.

### 5.1 May 6, 2010 Flash Crash — strong attribution (regulator account-level data)

- A "large fundamental trader (a mutual fund complex)" started a program to sell 75,000 E-mini contracts using an algorithm keyed to recent volume without regard to price or time. **[EMPIRICAL FINDING]** ([CFTC/SEC report](https://SEC.GOV/files/marketevents-report.pdf))
- E-mini fell about 3% in four minutes; arbitrage carried SPY down about 3%; buy-side E-mini depth fell to about $58 million (<1% of morning level); stub quotes executed "as low as one penny or as high as $100,000." **[EMPIRICAL FINDING]**
- HFTs: "hot potato" trading, ~49% of volume in a 14-second window; academic follow-up: HFTs did not cause but contributed by demanding immediacy. **[EMPIRICAL FINDING]**
- **Lesson:** attribution here rests on the regulators' trader-level data, published months later. That standard is rarely available in real time. **[PLAUSIBLE INTERPRETATION]**

### 5.2 GameStop, January 2021 — popular narrative vs staff findings

- Popular narratives: "short squeeze" and "gamma squeeze". **[UNVERIFIED]** as causes (they are narratives).
- Staff findings: short covering contributed in discrete periods but "such buying was a small fraction of overall buy volume"; "a short squeeze did not appear to be the main driver"; no evidence of a gamma squeeze; market makers were buying calls; positive sentiment sustained the rise; reported short interest reached 122.97% of float (possible when shares are re-lent). NSCC made $6.9 billion of intraday margin calls on January 27, including a $4.8 billion special charge. **[EMPIRICAL FINDING]** ([SEC staff report](https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf))
- **Lesson:** even with the most-discussed participant story of the decade, the regulator's data contradicted parts of it. Treat squeeze stories as hypotheses until positions data support them. **[PLAUSIBLE INTERPRETATION]**

### 5.3 February 5, 2018 ("Volmageddon") — product mechanics with good evidence, fund-type blame without it

- BIS: leveraged long VIX ETPs needed to buy VIX futures at the end of the day, and inverse VIX ETPs also needed to buy to cover; both rebalanced before their 16:15 NAV, on the same side. VIX rose 20 points, "the largest daily increase in the VIX since the 1987 stock market crash"; S&P 500 −4.2%; XIV fell 84% and was terminated; VIX futures volume spiked to 115,862 contracts, about a quarter of the market; other traders started bidding VIX futures around 15:30 in anticipation; VIX futures dealers hedged by shorting E-minis. **[EMPIRICAL FINDING]** ([BIS Quarterly Review, March 2018 box](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm))
- The BIS box does **not** attribute the equity sell-off to risk-parity or vol-target funds. AQR, writing two days later, argued risk-parity funds "just don't hold enough stock" (est. ~$70bn global equities) to have caused it, and that the cause of the sell-off was unknown. **[PLAUSIBLE INTERPRETATION]** (AQR's own estimate and argument; interested party, not an independent study) ([AQR](https://www.aqr.com/library/aqr-publications/not-risk-parity-funds))
- **Lesson:** a mechanically forced flow with a known clock (ETP rebalance before 16:15 ET = 15:15 CT) is much better evidence than a size-unknown "systematic selling" story. **[PLAUSIBLE INTERPRETATION]**. ETP mechanics: D-003-07; VIX futures: D-003-05.

### 5.4 August 2024 turmoil — central-bank interpretation with indirect evidence

- BIS Bulletin 90: a weak US macro release triggered the move; "the unwinding of leveraged trades in equity and currency markets" amplified it; volatility was "exacerbated by procyclical deleveraging and margin increases"; FX carry positions estimated very roughly at about ¥40 trillion (~$250 billion), likely a lower bound due to data gaps; "an outright market dysfunction was averted." **[EMPIRICAL FINDING]** (BIS staff interpretation; views of the authors) ([BIS Bulletin 90](https://www.bis.org/publ/bisbull90.htm))
- The summary page read does not attribute selling to CTAs or vol-target funds by name. **[VERIFIED FACT]** (absence in text read; the full PDF was not read — **[UNVERIFIED]** whether it does)
- **Lesson:** "leveraged positions unwound" is a mechanism; it does not tell you which fund sold which contract at what time. **[PLAUSIBLE INTERPRETATION]**

### 5.5 March 2020 — model-based estimate of vol-strategy deleveraging

- ECB: stylised risk-parity model implies selling of ~225% of capital; real-world contribution "hard to quantify". **[MODEL ASSUMPTION]** ([ECB FSR box](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.en.html))
- **Lesson:** even a central bank labels this kind of figure a model output. You should too.

---

## 6. Research hypotheses for Kevin (testable, not trading rules)

| ID | Hypothesis | Data you'd need | Falsified if |
|---|---|---|---|
| H3-1 | Momentum stocks with extreme single-day attention (top-gainer list + volume >> average) show negative average returns over the next 5–20 days | Daily OHLCV for your scanner names; a fixed "attention" rule written in advance | Average forward return is ≥ 0 across a large sample after costs |
| H3-2 | On month-ends after strong equity outperformance vs bonds, ES/MES has weaker last-day / next-day returns than on other month-ends (Harvey et al. direction) | ES daily data; monthly stock-vs-bond return ranking (e.g., SPY vs a Treasury ETF) | No difference across ≥ 10 years of month-ends |
| H3-3 | Weekly changes in TFF "Leveraged Funds" net ES position are better explained by the prior weeks' ES return (trend-following) than they predict next week's ES return | CFTC TFF history; ES weekly returns | Position changes predict returns better than returns predict position changes |
| H3-4 | Breakouts in your momentum names that occur while the quoted spread is wide (vs its own median) fail more often than breakouts at normal spreads | Intraday quotes/trades from your data feed; a written breakout definition | Failure rates are similar |
| H3-5 | FINRA daily short-volume ratio has no predictive value for next-day returns in your watchlist once you control for the day's return and volume | FINRA daily files; daily returns | Ratio adds significant predictive power out-of-sample |
| H3-6 | The day after realized 20-day ES volatility jumps by a large amount (threshold set in advance), ES drift over the next 5 days is lower than unconditional (vol-target lag) | ES daily data; realized vol calc | No difference, or opposite sign |

Build these one at a time. The analytical framework templates are in D-003-09-analytical-frameworks.md.

---

## Key takeaways

- The tape shows trades, not traders. Nearly every "who was selling" claim is an inference; the only public participant-level evidence comes from regulator reports published long after the event. **[VERIFIED FACT]** / **[PLAUSIBLE INTERPRETATION]**
- Disclosures are lagged and partial: 13F (45 days, longs only), N-PORT (public 60 days after month end), COT/TFF (Tuesday positions, Friday 2:30 p.m. CT), short interest (twice monthly, about a week after due date), Z.1 (~10 weeks, household sector largely residual). **[VERIFIED FACT]**
- Daily "short volume" is not short interest. Much of it is liquidity provision by market makers and wholesalers, who have a Reg SHO locate exception for bona fide market making. **[VERIFIED FACT]** for the rules; **[PLAUSIBLE INTERPRETATION]** for "mostly".
- Mechanical participants (index funds, vol-targeting, risk parity, ETP rebalancing, dealer hedging) matter because their flows have known rules; but their *size and timing* are model assumptions unless you can see the rule's clock (e.g., ETP rebalance before 16:15 ET in Feb 2018). **[EMPIRICAL FINDING]** / **[MODEL ASSUMPTION]**
- Well-documented mechanisms: flow-driven mutual fund trades create temporary price pressure (Coval & Stafford); pension rebalancing lowers next-day equity returns by about 17 bp when stocks are overweight (Harvey et al., working paper); time-series momentum exists across asset classes (Moskowitz et al.; Hurst et al.). **[EMPIRICAL FINDING]**
- HFT improves price efficiency on average but can amplify stress by demanding liquidity (Brogaard et al.; Kirilenko et al.). **[EMPIRICAL FINDING]**
- Popular participant narratives can be wrong: the SEC found no evidence of a gamma squeeze in GME and that short covering was a small fraction of buy volume. **[EMPIRICAL FINDING]**
- Bank and vendor estimates of "CTA selling", "vol-control supply", "dealer gamma" are **[MODEL ASSUMPTION]** outputs. Record the estimate, the observation, and the later check separately.

## Incomplete / research gaps

- Rule 605/606 content (monthly execution statistics; quarterly routing/PFOF reports) is described from prior knowledge; rule text (17 CFR 242.605–606) not read this session. **[UNVERIFIED]**
- Item 703 field-level content of the 10-Q/10-K repurchase table not read in the rule text. **[UNVERIFIED]**
- CTA legal definition (Commodity Exchange Act / NFA registration) not re-read. **[UNVERIFIED]**
- No source read quantifies the share of FINRA short-sale volume attributable to market-making; "mostly" remains an interpretation.
- BIS Bulletin 90 full PDF not read; only the summary page.
- Harvey, Mazzoleni & Melone publication status (peer-reviewed or not) not confirmed.
- Measured effect of buyback blackout periods on index returns: no primary or peer-reviewed source found in this session.
- Web search budget for this session was exhausted before additional searches (e.g., Robinhood/retail options studies, 0DTE participant data, pension sector Z.1 tables) could be run.

## Sources

All accessed 2026-11-29.

- https://www.sec.gov/divisions/investment/13ffaq — SEC Form 13F FAQ: $100m threshold, 45-day deadline, shorts excluded, written options excluded.
- https://sec.gov/files/ic-35308-fact-sheet.pdf — SEC fact sheet on Form N-PORT amendments: monthly filing, public 60 days after month end, effective dates.
- https://www.ici.org/research/stats/combined_flows — ICI weekly combined long-term fund flows and ETF net issuance; estimate caveats.
- https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm — CFTC COT descriptions: Tuesday positions, Friday 3:30 p.m. ET release, TFF categories.
- https://www.finra.org/filing-reporting/short-interest — FINRA short interest reporting: twice monthly, 6 p.m. ET deadline, 2026 schedule.
- https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files — FINRA daily short sale volume files: coverage (TRF/ADF/ORF), 6 p.m. ET posting.
- https://www.finra.org/rules-guidance/notices/information-notice-051019 — FINRA notice: short sale volume vs short interest; inter-firm short example.
- https://sec.gov/investor/pubs/regsho.htm — SEC Regulation SHO investor page: locate requirement, bona fide market-making exception.
- https://www.sec.gov/news/press-release/2022-225 — SEC Order Competition Rule proposal: >90% of retail marketable orders routed to wholesalers.
- https://www.finra.org/filing-reporting/trade-reporting-and-compliance-engine-trace/trace-reporting-timeframes — FINRA TRACE: 15-minute reporting, dissemination caps.
- https://www.sec.gov/investment/exchange-traded-funds-small-entity-compliance-guide — SEC Rule 6c-11 compliance guide: creation units, custom baskets, daily website disclosures.
- https://www.ici.org/doc-server/pdf%3Appr_15_aps_etfs.pdf — ICI (2015), role of authorized participants; ~90% secondary-market trading.
- https://sec.gov/newsroom/whats-new/further-announcement-regarding-share-repurchase-disclosure-modernization-rule — SEC: buyback disclosure rule vacated, revert to prior Item 703.
- https://www.law.cornell.edu/cfr/text/17/240.10b-18 — Rule 10b-18 text (Cornell LII): manner, timing, price, volume conditions.
- https://press.spglobal.com/2025-12-18-S-P-500-Q3-2025-Buybacks-Post-Modest-6-2-Gain-to-249-0-Billion-After-Declining-20-1-Amidst-Uncertainty-in-Q2-Q4-2025-Expenditures-Expected-to-Post-Similar-Growth,-As-2025-Anticipates-a-Record-1-Trillion — S&P DJI Q3 2025 buyback statistics.
- https://www.sec.gov/divisions/marketreg/disclosure.htm — SEC page for Rules 605/606 (titles and links only).
- https://www.cboe.com/us/options/market_statistics/daily/ — Cboe daily options statistics: volume, OI, put/call ratios by category.
- https://www.theocc.com/newsroom/views/2026/09-02-august-2026-monthly-volume-report — OCC August 2026 monthly volume report.
- https://www.federalreserve.gov/releases/z1/20250911/html/introductory_text.htm — Fed Z.1 introductory text: quarterly, ~10-week lag, household sector largely residual.
- https://www.sec.gov/files/investment/private-funds-statistics-2025-q1.pdf — SEC Private Funds Statistics 2025 Q1 (Form PF): hedge fund GAV, NAV, borrowing.
- https://SEC.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf — SEC staff report on early-2021 market structure (GameStop): short squeeze, gamma squeeze, internalization, PFOF findings.
- https://econpapers.repec.org/RePEc:bla:jfinan:v:76:y:2021:i:5:p:2249-2305 — Boehmer, Jones, Zhang & Zhang (2021), Tracking Retail Investor Activity, abstract.
- https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:6:p:3141-3190 — Barber, Huang, Odean & Schwarz (2022), Robinhood attention-induced trading, abstract.
- https://ideas.repec.org/a/eee/jfinec/v86y2007i2p479-512.html — Coval & Stafford (2007), asset fire sales, abstract.
- https://www.nber.org/papers/w33554 — Harvey, Mazzoleni & Melone, The Unintended Consequences of Rebalancing, NBER WP abstract.
- https://www.fuqua.duke.edu/duke-fuqua-insights/what-do-pensions-lose-from-rebalancing — Duke Fuqua summary of the rebalancing paper (cost estimate, 1997–2023 data).
- https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250 — Moskowitz, Ooi & Pedersen (2012), Time series momentum, abstract.
- https://www.aqr.com/library/journal-articles/a-century-of-evidence-on-trend-following-investing — AQR page for Hurst, Ooi & Pedersen.
- https://fairmodel.econ.yale.edu/ec439/hurst.pdf — Hurst, Ooi & Pedersen paper PDF: 67 markets, 1880–2016, decade and drawdown results.
- https://www.nber.org/papers/w22208 — Moreira & Muir, Volatility Managed Portfolios, abstract.
- https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.en.html — ECB FSR May 2020 box: volatility-targeting and risk parity in the March 2020 sell-off (model estimates).
- https://www.aqr.com/library/aqr-publications/not-risk-parity-funds — AQR (Mendelson, Feb 2018), Not Risk Parity Funds: size estimates, counter-view.
- https://www.bis.org/publ/qtrpdf/r_qt1803t.htm — BIS Quarterly Review March 2018 box: 5 February 2018 and VIX ETPs.
- https://www.bis.org/publ/bisbull90.htm — BIS Bulletin 90: August 2024 turbulence and carry-trade unwind (summary page).
- https://econpapers.repec.org/RePEc:oup:rfinst:v:27:y:2014:i:8:p:2267-2306. — Brogaard, Hendershott & Riordan (2014), HFT and price discovery, abstract.
- https://econpapers.repec.org/RePEc:bla:jfinan:v:72:y:2017:i:3:p:967-998 — Kirilenko, Kyle, Samadi & Tuzun (2017) bibliographic record.
- https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_flashcrash0314.pdf — Kirilenko et al. CFTC working-paper version: HFT role in the Flash Crash.
- https://SEC.GOV/files/marketevents-report.pdf — CFTC/SEC joint staff report on May 6, 2010.
- https://econpapers.repec.org/RePEc:bla:jfinan:v:52:y:1997:i:1:p:35-55 — Shleifer & Vishny (1997), The Limits of Arbitrage, abstract.

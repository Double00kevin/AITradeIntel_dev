# Research Assignment D-002: Financial Market Data Discovery

**STATUS: PARTIAL**

Prepared 2026-11-29 in a Claude Duet thread. Research only: nothing was purchased, installed, configured or signed up for, and your computer was not touched. A small number of **read-only** data calls were made through the connected TradingView MCP and moomoo MCP (history bars, economic calendar, news, one option chain and one option snapshot) to measure real history depth. No order, alert, watchlist, Pine or account tool was called.

**Why PARTIAL:** history depth for your two MCP connectors was measured directly, and vendor docs, prices and terms were read on first-party pages. Several things stay open: some vendor prices render only in a browser, Schwab's API docs sit behind its developer login, moomoo's data-use terms for the API were not found, and nothing was tested on your own PC (SchwabGateway, OpenD, thinkorswim).

### Tag legend

- **MEASURED**: I pulled it through your connected MCP tools on 2026-11-29.
- **VERIFIED**: stated on a first-party vendor or agency page (URL in section 11).
- **THIRD-PARTY**: from library docs or a non-vendor source only.
- **INFERENCE**: my reasoning from measured or verified facts.
- **ASSUMPTION**: plausible, untested.
- **UNKNOWN**: not found, or sources conflict.

Prices were seen on 2026-11-29. Several vendors are running Black Friday pricing, so treat promo prices as temporary.

---

## 1. Executive summary

**Bottom line (INFERENCE):** you can start most of this research at **$0 extra**. The backbone is **moomoo** (deep 1-minute futures and stock history, measured), **free US-government data** (first-print economic values and exact release times), and **one free-credit backfill from Databento** for long, contract-level NQ/ES history. TradingView is good for looking at data but is a poor foundation for a stored research dataset.

**Key findings**

1. **moomoo is your deepest existing source (MEASURED).**
   - NQ, ES and MNQ continuous 1-minute bars go back to early 2019 (NQ: present on 2019-03-08, absent on 2018-06-05). NQ daily goes back to about 2010.
   - QQQ and SQQQ 1-minute bars go back to 2015 (present 2015-07-02, absent 2015-01-06). Single-stock inverse ETFs such as TSLQ are covered from listing.
   - Fields: OHLC, volume, turnover; unadjusted mode is available (`autype=0`).
   - Gaps: the continuous "main" contract is spliced and unadjusted, delisted symbols return "invalid symbol" (survivorship risk), and **moomoo's terms for storing API data were not found (UNKNOWN)**.
2. **TradingView is shallow through the MCP and its terms forbid building an archive with it.**
   - MEASURED: the MCP serves about 20,000 bars per interval. NQ 1-minute starts 2026-11-08 (3 weeks), 5-minute 2026-08-16, 15-minute 2026-01-01, 1-hour 2023-01-02. Daily NQ goes back to 2000.
   - VERIFIED: TradingView's policies §27.3 forbid using the MCP to "systematically retrieve… store data… to build… any database, dataset, archive". §12(c) bars using its data to train or test ML models.
   - Use it for interactive checks, charts and Pine, not as the source of record.
3. **Your QQQ/SPY volume gap is explained (MEASURED + VERIFIED).**
   - On Nov 24, TradingView's QQQ 1-minute volume was about **84–86%** of moomoo's on normal minutes and **39%** on the 15:59 bar. That one bar was missing about 1.55M shares, almost certainly the closing cross.
   - TradingView documents that its intraday history drops odd-lot trades and that some prints reach only its end-of-day feed. That is why the daily totals still match.
   - Prices match exactly. Use moomoo (or Schwab) for any intraday volume study.
4. **TradingView's economic calendar has consensus back to 2003, but its "actual" is revised data, not the number traders saw (MEASURED + VERIFIED).**
   - February 2015 payrolls: TradingView shows forecast 240K and actual **259K**. BLS's archived release from 2015-03-06 shows the first print was **295K**.
   - A surprise computed from TradingView would be +19K instead of the real +55–60K. Use ALFRED/BLS first-release values for "actual".
5. **Historical consensus with a licence to keep it is the hardest gap.**
   - Free proxies: Kalshi market prices (CPI from 2021, payrolls from 2023), Cleveland Fed nowcast, Atlanta Fed GDPNow (from 2011), Philadelphia Fed SPF (quarterly).
   - Paid: Trading Economics or Econoday (prices not published).
   - Investing.com explicitly prohibits storing its data. Scraped GitHub/Kaggle calendars inherit that problem.
6. **MenthorQ: there is no export or API, and its terms block building your own archive.**
   - What it does provide (VERIFIED): EOD levels for futures publish at 11 PM ET from the prior session's CME NQ options open interest. History tools show 30 days on TradingView and 5–6 months of dashboard snapshots. A built-in "Levels Backtesting" covers up to 3 years.
   - Terms §5.1 (updated Oct 29, 2026) forbid "browser automation" and systematically copying or storing "Gamma Levels, GEX, DEX" without written permission.
   - Compliant path: ask MenthorQ in writing for permission or an export.
7. **Long NQ/ES history at contract level costs little or nothing (VERIFIED pricing; size estimate is INFERENCE).**
   - Databento's CME dataset starts 2010-06-06, costs from $0.50/GB, and new accounts get a **$125 credit**.
   - A 16-year NQ 1-minute series is under about 0.5 GB, so it likely fits inside the credit. Databento's free cost check gives the exact quote first.
   - Databento says historical (T+1) data needs no exchange licence for personal use.

**Spending decisions only you can make (none needed to start):**

- Whether to open a Databento account to use the $125 credit. It is a new account, so it is your call.
- Whether TradingView Premium still earns its place, given it is weak as a research data source. The refund window runs to about Dec 9.
- Later, optionally: Massive (formerly Polygon) Stocks for survivorship-free 1-minute stock history ($29–$199/mo), or ORATS ($599 one-time) for options/IV history.

---

## 2. Data source inventory

### 2.1 Your existing subscriptions

| Source | What it gives for research | Best use | Status |
|---|---|---|---|
| **moomoo MCP / OpenAPI** | Futures and stock 1-minute history (futures 2019+, stocks 2015+), option chains with OI and greeks (live snapshot), economic calendar (upcoming events with consensus), news | Primary history and forward collection | MEASURED |
| **TradingView Premium + CME data + AI/MCP add-on** | Charts, Pine (20k bars), Deep Backtesting (up to 2M bars), Bar Replay (all history; continuous futures 1-minute only 1 year), calendar with forecast/actual from 2003, CSV chart export | Interactive analysis, Pine prototyping, eyeballing calendar consensus | MEASURED + VERIFIED |
| **thinkorswim** | Intraday charts up to 360 days at any minute interval; tick charts 5 days; thinkOnDemand replay (tick data back to 2009 per a legacy page); $TICK/$ADD symbols | Visual checks and internals viewing; no bulk export | VERIFIED (depth), UNKNOWN (export) |
| **Schwab Trader API** | Equity/ETF price history (1-minute about 48 days, 5–30 minute about 9 months, daily decades); streaming CHART_FUTURES 1-minute bars for /NQ etc.; option chains with OI and greeks | Forward recorder for futures bars and option-chain snapshots | THIRD-PARTY (docs behind login) |
| **MenthorQ + futures add-on** | Daily levels (CR, PS, HVL, 1D min/max, 0DTE, GEX 1–10, blind spots, swing levels); intraday level refresh; 30-day history indicators; Levels Backtesting | The levels themselves; history only inside the platform | VERIFIED |
| **Stocks Rocks** | Day-trading chat room, scanners streamed, video archive since 2020; yearly plan includes MOMOS.ai | Not a data source | VERIFIED |
| **MOMOS.ai** | Real-time momentum and halt scanners, news tracker; no history, export or API | Possible manual forward catalyst log | VERIFIED |

### 2.2 Free and public sources

| Source | Data | Depth | Licence |
|---|---|---|---|
| **FRED / ALFRED** | Economic series with every vintage (first print vs revised) | Decades; release dates are day-only | Public domain for most series; copyrighted series need owner permission beyond personal use. API key required. |
| **BLS** | CPI, payrolls, PPI and more, plus yearly release schedules with times (08:30 / 10:00 ET) | Schedules back to 2000; PDF for 1957–2000 | Public domain. API v2: 500 queries/day. |
| **Census, BEA** | Retail sales, housing, GDP, PCE schedules with times | Yearly schedule archives | Public domain. Note 2025–26 shutdown schedule shifts. |
| **Federal Reserve** | FOMC calendar, statements (2:00 PM ET since 2013-03) | 2021–2027 on calendar; older via historical materials | Public domain |
| **Atlanta Fed GDPNow, Cleveland Fed nowcast, Philly Fed SPF, NY Fed SME** | Model or survey expectations | GDPNow from 2011 Q3; SME from 2011 | Free |
| **Kalshi historical API** | Prediction-market prices (1-minute candles) on CPI, payrolls, Fed decisions | CPI from 2021-06, payrolls from 2023-03 | Free API; data terms UNKNOWN |
| **SEC EDGAR** | Filings with acceptance timestamps; 8-K Item 2.02 earnings | Indexes from 1994; full-text search from 2001 | Public; 10 req/s and a User-Agent are required |
| **Cboe free CSVs** | VIX (from 1990), VVIX, VIX9D; put/call ratios | Put/call CSVs stop 2019-10-04 | Free, no accuracy guarantee |
| **FINRA** | Daily short-sale volume by venue | Consolidated from 2018-08 | Free |
| **CFTC Commitments of Traders** | Weekly positioning, including TFF for NQ/ES | Legacy from 1986; TFF from 2009–10 | Public domain |
| **SqueezeMetrics public files** | SPX aggregate GEX and DIX daily | GEX from 2004 | Whether the free CSV is still free is UNKNOWN |
| **GDELT** | Global news events every 15 minutes | 2.0 from about 2015 | "100% free and open" |

### 2.3 Commercial providers worth knowing

See section 3 for detail. Shortlist: **Databento** (futures, futures options, equities), **Massive** (stocks, options, futures), **FirstRate Data** (one-time bundles), **Portara/CQG** (NQ from 1999), **ORATS** and **ThetaData** (options), **Norgate** (survivorship-free daily stocks and breadth), **Trading Economics** or **Econoday** (consensus history).

---

## 3. Detailed capability and cost comparison

### 3.1 Futures intraday (NQ, MNQ, ES, MES)

| Provider | Depth | Granularity | Roll / adjustment | Access | Cost | Licence for personal research | Tag |
|---|---|---|---|---|---|---|---|
| moomoo MCP (owned) | NQ/ES 1m from ~2019; MNQ 1m at least from 2021-03 (micro launched 2019-05); NQ daily ~2010 | 1/3/5/10/15/30/60m, daily | `NQmain` spliced, unadjusted; dated contracts not tested | MCP; OpenAPI 60 req/30 s, 370 bars/page | $0 | **UNKNOWN** (no API data terms found) | MEASURED |
| TradingView (owned) | MCP ~20k bars: NQ 1m 3 weeks, 1h to 2023; Bar Replay continuous 1m 1 year | 1m–1M | Volume-based roll; back-adjust off by default (B-ADJ) | MCP 5,000 bars/call; 500 calls/day with AI add-on; chart CSV export | $0 extra | Viewing fine; archive via MCP forbidden (§27.3); no ML training (§12c) | MEASURED + VERIFIED |
| thinkorswim (owned) | 1m up to 360 days on charts; tick 5 days | tick, 1m+ | "Adjust for contract changes" option | No bulk export found | $0 extra | Personal, non-business use | VERIFIED |
| Schwab API (owned) | No futures price history (pricehistory is equities/ETFs only) | Streaming 1m futures bars live | n/a | API, 120 req/min | $0 | Personal non-business; API terms behind login | THIRD-PARTY |
| **Databento** | GLBX.MDP3 from 2010-06-06; ns timestamps from 2017 | MBO, MBP-1/10, trades, OHLCV 1s/1m/1h/1d, definitions, statistics (OI) | Continuous `NQ.c.0` / `NQ.v.0` unadjusted; all contracts via `NQ.FUT` | API, batch | From $0.50/GB; $125 credit (6-month expiry); Standard $199/mo for live | Historical T+1: no exchange licence needed (except redistribution) | VERIFIED |
| Massive futures | From 2017-04-03, contract-level only (continuous "coming soon") | trades, quotes, 1s/1m aggs | Build your own | REST, flat files | $0 (2 yr, 5 calls/min) / $29 / $79 / $199 per month | Individual non-pro | VERIFIED |
| FirstRate Data | NQ from 2008-01-02; MNQ from 2019-05-05 | 1m/5m/30m/1h/1d; no tick | Contracts + unadjusted, absolute- and ratio-adjusted continuous | Download | One-time price UNKNOWN; updates $99.95/yr per ticker | Perpetual private licence; derived research publishable | VERIFIED |
| Portara (CQG) | NQ 1m and tick from 1999-06-21 | 1m, tick, L1 | Back-adjusted or zero-adjusted, roll log | Download | 1m $330/symbol ($220 on special); tick $695–$1,095 | 1 user, 1 machine | VERIFIED |
| Kibot | Futures since 2009 | 1m, tick | UNKNOWN | Download | Bundles $1,800 / $4,800 / $7,900 | UNKNOWN | VERIFIED (bundles) |
| DTN IQFeed | Tick 180 days, 1m 10+ years | tick, 1m | n/a | Live feed | $108.15/mo + $50 setup + exchange fees | Feed licence | VERIFIED |
| CME DataMine | BBO from 2004 | tick, MBO | n/a | API, SFTP | Not published | Licence agreement | VERIFIED |

**CME exchange fees (VERIFIED):** non-pro top of book is $1.55 per exchange or $4.65 for the 4-exchange bundle (from 2026-06-01; $1.60/$4.80 from 2027-01-01). TradingView charges $7.00/mo for its CME bundle. **Open question:** whether CME's non-display ("Research and Analysis") category could apply to automated personal research (UNKNOWN; Databento's statement covers historical T+1 data).

### 3.2 US stock and ETF intraday (including inverse and leveraged ETFs)

| Provider | Depth | Volume quality | Survivorship | Cost | Tag |
|---|---|---|---|---|---|
| moomoo (owned) | 1m from 2015 (QQQ, SQQQ); TSLQ from listing | Full consolidated, including closing cross (matches TradingView daily) | Delisted symbols missing (TVIX "invalid symbol") | $0; history quota 100–2,000 symbols per 7–30-day window (docs conflict) | MEASURED + VERIFIED |
| TradingView (owned) | MCP 1m ~54 sessions; 5m ~1 year | Odd lots dropped; closing cross missing from intraday | Partial | $0 extra | MEASURED + VERIFIED |
| Schwab API (owned) | 1m ~48 days; 5–30m ~9 months; daily decades | UNKNOWN | n/a | $0 | THIRD-PARTY |
| Massive Stocks | Minute flat files from 2003-09-10; trades with ns SIP timestamps | SIP consolidated | Includes delisted tickers | $29 (5 yr) / $79 (10 yr) / $199 (20+ yr) per month; 20% off annual | VERIFIED |
| FirstRate Data | 1m from 2000; 16,341 stock tickers (7,000+ delisted); 5,000+ ETFs | UNKNOWN | Partial ("not the complete universe") | One-time price UNKNOWN | VERIFIED |
| Databento equities | Venue feeds and consolidated from 2018 | Full depth | UNKNOWN | From $0.40/GB | VERIFIED |
| Alpha Vantage | 1m any month since 2000 | UNKNOWN | UNKNOWN | $49.99–$249.99/mo | VERIFIED |
| EODHD | US 1m from 2004 (unadjusted) | UNKNOWN | UNKNOWN | $29.99/mo | VERIFIED |
| Norgate | Daily only, to 1990 (Platinum) | n/a | Survivorship-free | $630/yr Platinum | VERIFIED |
| Tiingo | IEX-only, recent bars only | IEX venue only | n/a | $30/mo | VERIFIED |
| Yahoo / yfinance | 1m ~30 days | n/a | n/a | Free, but Yahoo terms bar automated collection | VERIFIED (terms) |

### 3.3 Options positioning, GEX and dealer hedging

| Provider | Covers NQ futures options? | Depth | Fields | Cost | Licence | Tag |
|---|---|---|---|---|---|---|
| MenthorQ (owned) | Yes (levels computed from CME options) | 30 days on TradingView; 5–6 months of snapshots; Levels Backtesting up to 3 years | Levels only; method and sign convention not published | Owned | No storing or automation without written OK | VERIFIED |
| moomoo (owned) | No (QQQ/SPY options; SPX/NDX "no backend data") | Live snapshot only | OI, delta, gamma, vega, theta, rho, IV, volume per contract | $0 | UNKNOWN | MEASURED |
| Schwab API (owned) | UNKNOWN for /NQ options | Live chains | OI, gamma, delta, volatility (per third-party SDK) | $0 | Personal | THIRD-PARTY |
| **Databento GLBX.MDP3** | **Yes** (only source found with historical CME NQ options) | 2010+ | Trades, quotes, definitions, OI via statistics; greeks computed yourself | $/GB | As above | VERIFIED |
| ORATS | No (OPRA: QQQ, NDX) | Near-EOD from 2007; 1m from Aug 2020 | OI, IV, full greeks | **$599 one-time** history + $99/mo; API $199–$899/mo | Individual licence | VERIFIED |
| ThetaData | No | Value 1m from 2020; Pro tick from 2012 | OI; IV and greeks at Standard+ | $40 / $80 / $160 per month | Personal only | VERIFIED |
| Massive options | No | 2–5+ years; **no historical OI** (their own advice: save it daily) | Greeks, IV, current OI | $0 / $29 / $79 / $199 per month | Individual | VERIFIED |
| Unusual Whales API | No | 1–2 years | Daily per-ticker gamma, delta, vanna, charm exposure; MCP server | $99–$375/mo list (sale prices lower) | Personal, no redistribution | VERIFIED |
| SpotGamma | No futures | 10-day level history; index history depth UNKNOWN | Levels | $99–$299/mo; no API | UNKNOWN | VERIFIED |
| SqueezeMetrics | No | GEX from 2004 (SPX aggregate) | GEX, DIX | $720/mo plan; public CSV status UNKNOWN | UNKNOWN | VERIFIED |
| Cboe DataShop | No futures options | From 2012; Open-Close (who opened/closed) from 2005 | OI, 15:45 snapshot | Price UNKNOWN | Internal use | VERIFIED |

**Methodology caveat (VERIFIED, SqueezeMetrics white paper):** retail GEX assumes investors sell calls and buy puts, with dealers on the other side, hedging exactly to delta. Trade direction is mostly unobservable. Vendors use different, often undisclosed conventions, so levels from different vendors are not interchangeable.

### 3.4 Economic releases and consensus

| Source | Actual (first print?) | Consensus | Release time | Depth | Cost | Tag |
|---|---|---|---|---|---|---|
| TradingView calendar (owned) | **Revised**, not first print | Yes (`forecast`) | Yes, UTC timestamp | Since 2003-09-01 | $0 extra, but MCP archive ban | MEASURED |
| moomoo calendar (owned) | Upcoming events only seen | Yes (`predictive`) | Yes | History UNKNOWN | $0 | MEASURED |
| ALFRED | **Yes, every vintage** | No | Date only | Decades | Free | VERIFIED |
| BLS/Census/BEA/Fed schedules | n/a | No | **Yes, exact** | 2000+ (BLS) | Free | VERIFIED |
| Kalshi | n/a | Market-implied (1-minute candles) | n/a | CPI 2021+, payrolls 2023+ | Free API | VERIFIED |
| Trading Economics API | `Actual`, `Revised`, point-in-time endpoint | `Forecast` = consensus | UTC | Consensus depth UNKNOWN | Price UNKNOWN (quote-based); trial 100 requests | VERIFIED (fields) |
| Econoday | As-released since 2001 | Survey median (~20 economists) | Yes | 2001+ | Enterprise, price UNKNOWN | VERIFIED |
| Investing.com / ForexFactory | — | Yes | Yes | — | **Do not scrape** (Investing.com prohibits storage) | VERIFIED |

### 3.5 News and catalysts

| Source | Timestamp quality | Depth | Cost | Tag |
|---|---|---|---|---|
| TradingView news (owned) | Unix publish time | **Latest 200 headlines per symbol only** (NVDA: about 4 days) | $0 | MEASURED |
| moomoo news_search (owned) | publish_time in ms | UNKNOWN | $0 | MEASURED; `lang=en` still returns Chinese articles (your Nov 24 bug report) |
| SEC EDGAR | Acceptance time | 1994+ | Free | VERIFIED |
| Massive + Benzinga News | Benzinga publish time (UTC) | 2009-04-27+ | $99/mo | VERIFIED |
| Massive + Benzinga Earnings | Date, time, EPS estimate and actual | 2010–2011+ | $99/mo | VERIFIED |
| Massive ticker news | Publish time | 2016+ (thin before 2021) | Included from Stocks Starter $29 | VERIFIED |
| Tiingo News | Published and crawl time | Only 3 months below Enterprise | $30/mo | VERIFIED |
| GDELT | 15-minute updates | ~2015+ | Free | VERIFIED |

### 3.6 Sector performance and market internals

| Need | Source | Status |
|---|---|---|
| Sector performance | SPDR sector ETFs (XLK, XLF and others) from any owned equity feed; moomoo 1m from 2015 | INFERENCE |
| Intraday TICK | TradingView `USI:TICK` 1m from 2026-09-14 via MCP (~20k bars); thinkorswim `$TICK` on charts | MEASURED (TradingView) |
| Daily breadth (A/D, TRIN, up/down volume) | Norgate Gold+ ($360/yr+); no TICK | VERIFIED |
| Index components | moomoo is not an index source (indices marked ✗ in its API overview) | VERIFIED |
| Volatility | Cboe free VIX/VVIX/VIX9D CSVs | VERIFIED |
| Structural break | NYSE up/down volume moved from floor to composite volume on 2012-03-08 | VERIFIED (McClellan) |

---

## 4. Existing subscription coverage

How well your current subscriptions cover the eight requirements:

| # | Requirement | Coverage today | Best owned source | Gap |
|---|---|---|---|---|
| 1 | NQ/MNQ/ES/MES intraday | **Good from 2019** | moomoo 1m (MEASURED) | Pre-2019, contract-level rolls, storage terms |
| 2 | Historical MenthorQ levels | **Poor** | MenthorQ's own 30-day history and Levels Backtesting | No export; terms block archiving |
| 3 | US stock intraday | **Good from 2015** | moomoo 1m (MEASURED) | Delisted names; storage terms |
| 4 | Economic releases + consensus | **Partial** | TradingView calendar for consensus (viewing); free ALFRED/BLS for actuals and times | Licensed consensus history |
| 5 | Timestamped news | **Poor** | EDGAR (free) | Owned feeds keep only recent headlines |
| 6 | Sector performance and internals | **Partial** | moomoo sector ETFs; TradingView USI:TICK ~2.5 months | Long intraday TICK/ADD history |
| 7 | Options positioning / GEX | **Forward only** | moomoo option snapshots (OI + greeks), Schwab chains | Historical OI and greeks; NQ options history |
| 8 | Inverse ETFs | **Good** | moomoo 1m (SQQQ from 2015, TSLQ from listing) | Delisted inverse ETFs (survivorship) |

### 4.1 Measurement log (all MEASURED, 2026-11-29)

**TradingView MCP `get-ohlcv`**

- First available bar by interval:
  - `CME_MINI:NQ1!`, `MNQ1!` and `NQZ2026` 1m: 2026-11-08
  - NQ1! 5m: 2026-08-16
  - NQ1! 15m: 2026-01-01
  - NQ1! 1h: 2023-01-02
  - ES1! 30m: 2025-01-01
  - NQ1! daily: back to 2000-01-03
  - MES1! daily: back to 2019
  - QQQ and USI:TICK 1m: 2026-09-14
  - SQQQ 5m: 2025-11-17
- These all equal roughly 20,000 bars, matching the documented Premium chart limit.
- Tool notice on every call: "regular session only; prices are split-adjusted only."

**moomoo MCP `quote_history_kline`**

- Futures 1m:
  - NQmain: present 2019-03-08, absent 2018-06-05
  - ESmain: present 2019-03-08
  - MNQmain: present 2021-03-08 (absent 2019-06-05)
- NQmain daily: present 2010-06-04, absent 2008-06-05
- Stocks 1m:
  - QQQ and SQQQ: present 2015-07-02, absent 2015-01-06
  - TSLQ: present 2023-03-07
- Not tested: MES on moomoo, and dated futures contracts.
- Timestamp convention: moomoo `time_key` is the bar **end** time; TradingView `t` is the bar **start**. Align by shifting one minute.

**Volume check, QQQ, Nov 24 15:50–16:00 (1m bars)**

- Prices were identical in both sources.
- TradingView/moomoo volume ratio: 0.84, 0.86, 0.86, 0.77, 0.63, 0.85, 0.86, 0.84, 0.66, then **0.39** on the 15:59 bar.
- The last bar was missing 1,545,412 shares. Over the whole 10 minutes the ratio was 0.585, which matches your earlier "58%" finding.

**Economic calendar**

- TradingView, NFP Feb 2015: forecast 240K, actual 259K.
- BLS 2015-03-06 release: first print 295K (StreetInsider reported a 235K expectation).
- TradingView, NFP Oct 2026: forecast 65K, actual 165K.
- moomoo calendar: next NFP 2026-12-04 08:30 ET, consensus 92K, previous 165K.

**Options**

- moomoo QQQ chain for 2026-12-01: 512 contracts.
- Snapshot of the 640C returned OI 901, gamma 0.0168, delta 0.698, IV 41.9%, with `data_date` 2026-11-27.

---

## 5. Historical data gaps

1. **MenthorQ level history.** No export or API exists, and the terms forbid systematic storage or browser automation without written permission. This is the single biggest blocker for "NQ reactions to MenthorQ levels" (VERIFIED).
2. **Consensus with a licence to store it.** TradingView has the numbers but forbids building an archive through the MCP. Paid sources don't publish prices (VERIFIED / UNKNOWN).
3. **First-print actuals in owned tools.** TradingView overwrites them with revisions (MEASURED). The free fix is ALFRED.
4. **Historical options OI and greeks, especially NQ futures options.** Owned sources are snapshot-only. Only Databento has historical CME options (VERIFIED).
5. **Survivorship.** moomoo can't return delisted symbols, which matters for inverse and leveraged ETF studies because many have closed (MEASURED for TVIX).
6. **Long intraday internals** (TICK, ADD, VOLD). There is no cheap verified multi-year intraday source (UNKNOWN).
7. **Historical news with timestamps.** Owned feeds hold only recent items (MEASURED).
8. **Licence clarity for moomoo API data.** No terms found. This affects whether the moomoo-based archive is compliant (UNKNOWN).
9. **NQ pre-2019 at 1-minute.** moomoo stops around 2018–2019 (MEASURED); backfill needs Databento, FirstRate or Portara.

---

## 6. Recommended minimum-cost data strategy

The tiers are cumulative. Each one stays useful if you stop there.

### Tier 0: $0, start now

1. **Futures and stocks:**
   - Use moomoo 1m for NQ, ES and MNQ (2019+) and for QQQ, sector ETFs and inverse ETFs (2015+).
   - Always request `autype=0` (unadjusted) and `extended_time` explicitly, and log those settings with each pull.
   - First, confirm moomoo's API data terms allow a private stored copy. A question to moomoo support is the cheapest way.
2. **Economic actuals and times:**
   - Take the first-print value from ALFRED (the vintage at the release date).
   - Take the exact time from BLS, Census and BEA yearly schedules, and FOMC at 2:00 PM ET since March 2013.
   - Store `release_ts_et`, `first_print`, `revised_latest` and the source for each event.
3. **Consensus, for now:**
   - Use the TradingView calendar `forecast` field for interactive, one-off checks only. Do not store it in bulk through the MCP (§27.3).
   - For a stored, free proxy, use **Kalshi** pre-release prices (CPI from mid-2021, payrolls from 2023), Cleveland Fed nowcast for CPI/PCE, and GDPNow for GDP.
4. **Catalysts:** EDGAR acceptance timestamps (8-K Item 2.02 for earnings) at 10 req/s with a proper User-Agent.
5. **Positioning context:** CFTC TFF weekly, Cboe VIX family CSVs, FINRA daily short volume.
6. **MenthorQ:**
   - Email MenthorQ asking (a) whether they offer a historical export or API, and (b) for written permission to keep a personal, non-redistributed daily log of NQ levels.
   - Until then, use their built-in Levels Backtesting and 30-day History indicators inside the platform.

### Tier 1: about $0, using a free credit (needs your yes for a new account)

7. **Databento** with the $125 credit:
   - Pull NQ, ES, MNQ and MES `ohlcv-1m` plus `definition` (contract specs and roll dates) from 2010 or each contract's launch.
   - Run the free `metadata.get_cost` quote before downloading.
   - The result gives contract-level data to build your own documented rolls. The credit expires 6 months after signup.

### Tier 2: optional, only if a study needs it

8. **Massive Stocks Starter ($29/mo for 5 years) or Advanced ($199/mo for 20+ years)** for one or two months, to pull minute flat files that include delisted inverse and leveraged ETFs. Cancel afterwards. Individual non-pro licence.
9. **ORATS historical ($599 one-time)** if you want QQQ/NDX IV, greeks and OI history from 2007 to build your own GEX proxy history.
10. **A licensed consensus source** (Trading Economics or Econoday): ask for a quote only once the Tier 0 studies justify it.

### Forward collection (compliant ways to build history you can't buy)

These all run on your own machine. Setting them up is a later decision; nothing was configured here.

- **Futures bars:** a daily recorder of Schwab `CHART_FUTURES` 1-minute bars for /NQ, /MNQ, /ES and /MES, or moomoo pulls after the close, saved with a `retrieved_at` stamp.
- **Your own GEX proxy:**
  - Each day at about 15:45 ET, snapshot QQQ and SPY chains from moomoo (OI, gamma, IV per contract, up to 400 codes per call) or Schwab.
  - Compute strike-level gamma × OI × 100 × spot² × 0.01 with a stated sign convention.
  - OI is the prior night's figure, so stamp it as known at T-1 close.
  - This is your own derived data, not MenthorQ's.
- **Consensus snapshots:** if a licensed calendar is added later, snapshot consensus the evening before each release to build a true point-in-time archive.
- **MenthorQ levels:** only with their written OK. Futures EOD levels publish at 11 PM ET, which makes them a clean "known before the open" input.

---

## 7. Quantitative studies that are immediately feasible

Feasible at $0 with owned or free data. Each rests on Tier 0 sources.

1. **NQ reaction to economic release surprises (2019 onward).**
   - Data: NQ 1m from moomoo, ALFRED first prints, BLS/Census times, TradingView consensus for interactive checks.
   - Measure: returns over 1, 5, 15 and 60 minutes after 08:30 and 10:00 ET releases, conditioned on surprise sign and size.
   - Caveat: consensus can't be archived from TradingView, so for a stored study use Kalshi (CPI from 2021, NFP from 2023).
2. **FOMC 14:00 ET event study on NQ (2019+).** Release times are documented, and no consensus is needed for a volatility or drift study.
3. **Inverse ETF intraday tracking and decay** (SQQQ vs QQQ, SOXS vs SOXX, TSLQ vs TSLA). Data: moomoo 1m from 2015 / listing. Measure intraday −3x tracking error and overnight gaps. Note the survivorship caveat.
4. **Closing-auction volume share** on QQQ, SPY and leveraged ETFs using moomoo, now that the 15:59 cross is identified.
5. **Opening range / time-of-day patterns on NQ and ES** (2019+). This extends your ORB backtesting work with deeper data.
6. **Sector rotation on release days** using sector ETF 1m bars from moomoo.
7. **MenthorQ level behaviour (limited).** Use MenthorQ's own Levels Backtesting (hold and comeback rates over up to 3 years) inside the platform. This gives their statistics, not your own replicable study.

---

## 8. Studies requiring additional data

| Study | Missing piece | Cheapest fix |
|---|---|---|
| NQ vs historical MenthorQ levels (your own replicable test) | Level history | Written permission plus forward logging; or MenthorQ export if offered |
| NQ vs self-computed NQ-options GEX, backdated | Historical CME NQ options and OI | Databento GLBX options (cost via `get_cost`) |
| QQQ/NDX GEX proxy history | Historical OI and greeks | ORATS $599 one-time, or forward-collect for free |
| Surprise study back to 2010 with stored consensus | Licensed consensus history | Trading Economics or Econoday quote |
| NQ studies before 2019, or contract-level roll analysis | 1m back to 2010 with contracts | Databento credit (Tier 1) |
| Survivorship-free inverse/leveraged ETF universe | Delisted 1m history | Massive Stocks (1–2 months) or FirstRate bundle |
| News-shock reactions | Timestamped historical news | Massive + Benzinga News $99/mo (2009+) |
| Intraday breadth regimes (TICK/ADD) over years | Long intraday internals | No verified cheap source; forward-record from thinkorswim or TradingView by hand |

---

## 9. Unresolved questions

1. **moomoo API data terms:** may you keep a private stored copy of history pulled through the MCP or OpenAPI? Not found anywhere (UNKNOWN). This is the one answer the $0 plan depends on.
2. **moomoo US futures entitlement:** the OpenD authority doc says CME quotes are "not available" on moomoo US, yet your MCP returned NQ/ES/MNQ history. Is that history entitlement stable, and does it cover dated contracts (UNKNOWN)?
3. **moomoo history quota window:** 7 days or 30 days? The docs conflict.
4. **moomoo's 8-year intraday limit vs measured stock 1m from 2015:** the docs say intraday history covers only the last 8 years, but the MCP backend returned 11 years for QQQ. Which applies to OpenD (UNKNOWN)?
5. **Schwab:** confirm on your SchwabGateway that pricehistory has no futures, whether `$TICK`/`$SPX` work, and whether chains cover /NQ options (UNTESTED; docs behind login).
6. **TradingView:** does Bar Replay on dated NQ contracts go deeper than 1 year? Can the deeper data be exported? Is the AI add-on's price and MCP quota as documented (500 calls/day)? Do you have the $9.95 US stocks bundle (it doesn't fix odd-lot filtering)?
7. **TradingView calendar `forecast`:** is it the final pre-release consensus, and is it ever revised? Not documented.
8. **MenthorQ:** will they grant written permission for a personal level log, or offer an export? Is NQ supported in Levels Backtesting? What sign convention does their GEX use?
9. **Databento:** exact $/GB for GLBX `ohlcv-1m` (pricing page is browser-only), and whether Standard now includes long L0 history (a third-party listing says 16+ years).
10. **CME non-display licensing:** does automated personal research by a non-pro trigger it? Databento says historical T+1 needs no licence, which likely settles it for historical data.
11. **Trading Economics and Econoday:** prices and depth of consensus history.
12. **Cboe put/call after 2019:** is the free daily page a compliant source for a daily archive?

---

## 10. Notes on point-in-time accuracy and reproducibility

- **Timestamps:** moomoo labels bars by end time, TradingView by start time. Databento and Massive use nanosecond UTC. FirstRate uses US Eastern bar-start. Normalise everything to UTC bar-start.
- **Futures rolls:** TradingView rolls on volume crossover, with back-adjustment off by default. moomoo's `main` is spliced and unadjusted. Databento offers calendar, OI and volume ranks, all unadjusted. For event studies, use the front contract by date with a documented roll rule.
- **Adjustment:** pin `autype=0` (moomoo) or `adjusted=false` (Massive). TradingView MCP is split-adjusted only.
- **Open interest** on day T reflects T-1 positions and can be revised. CME's final figure arrives about 9:30 AM CT the next day.
- **Economic data:** always separate first print, revised value and release timestamp. 2025–26 releases were shifted by the shutdown, so never infer dates from rules like "first Friday".
- **Session filters:** the TradingView MCP is regular-session only. moomoo needs `extended_time` set explicitly. Closing-cross prints fall at 16:00 and can land outside a regular-session bar.
- **Record with every pull:** source, symbol, interval, adjustment, session flag, roll setting, `retrieved_at`.

---

## 11. Official source URLs

**Your subscriptions**

- TradingView:
  - https://www.tradingview.com/pine-script-docs/writing/limitations/
  - https://www.tradingview.com/support/solutions/43000480679
  - https://www.tradingview.com/support/solutions/43000692816-how-much-data-is-available-for-bar-replay/
  - https://www.tradingview.com/support/solutions/43000666265-how-deep-backtesting-works/
  - https://www.tradingview.com/support/solutions/43000537255-how-to-export-chart-data/
  - https://www.tradingview.com/support/solutions/43000691027-how-is-the-switching-date-of-contracts-determined-in-continuous-futures/
  - https://www.tradingview.com/support/solutions/43000685266-how-can-i-enable-backadjustment-for-continuous-futures/
  - https://www.tradingview.com/support/solutions/43000710585-why-do-the-values-on-the-tradingview-intraday-charts-differ-from-other-sources/
  - https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/
  - https://www.tradingview.com/support/solutions/43000473924-why-might-my-us-stock-data-look-incorrect/
  - https://www.tradingview.com/data-coverage/
  - https://www.tradingview.com/cme/
  - https://www.tradingview.com/pricing/
  - https://www.tradingview.com/mcp/docs
  - https://www.tradingview.com/blog/en/tradingview-mcp-pine-script-and-daily-limits-62532/
  - https://www.tradingview.com/policies/
- thinkorswim and Schwab:
  - https://toslc.thinkorswim.com/center/howToTos/thinkManual/charts/Chart-Aggregation/Time-Charts
  - https://toslc.thinkorswim.com/center/howToTos/thinkManual/charts/Chart-Aggregation/Tick-Charts
  - https://toslc.thinkorswim.com/center/howToTos/thinkManual/charts/Chart-Style-Settings/futures
  - https://www.schwab.com/legal/electronic-services-agreement-online
  - https://schwab-py.readthedocs.io/en/latest/client.html (third-party)
- moomoo:
  - https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html
  - https://openapi.futunn.com/futu-api-doc/en/quote/request-history-kline.html
  - https://open.moomoo.com/api/overview
  - https://open.moomoo.com/api/overview/rate-limit
  - https://www.moomoo.com/us/support/topic3_439
- MenthorQ:
  - https://menthorq.com/pricing/
  - https://menthorq.com/legal/terms-of-use/
  - https://menthorq.com/guide/gamma-levels-end-of-day-intraday-indicators/
  - https://menthorq.com/guide/gamma-levels-history-eod-intraday/
  - https://menthorq.com/guide/request-levels-via-quin/
  - https://menthorq.com/guide/levels-backtesting-add-historical-probability-to-every-key-trading-level/
  - https://menthorq.com/quantitative-model/gamma-levels-on-futures/
  - https://menthorq.com/academy/trading-integrations/lessons/tradingview-custom-levels/
- Stocks Rocks and MOMOS.ai:
  - https://stocksrocks.com/
  - https://momos.ai/

**Free and public**

- FRED and ALFRED:
  - https://fred.stlouisfed.org/docs/api/terms_of_use.html
  - https://fred.stlouisfed.org/docs/api/fred/realtime_period.html
  - https://alfred.stlouisfed.org/help
- BLS:
  - https://www.bls.gov/developers/api_faqs.htm
  - https://www.bls.gov/bls/archived_sched.htm
  - https://www.bls.gov/news.release/archives/empsit_03062015.htm
- Census and BEA:
  - https://www.census.gov/economic-indicators/calendar-listview-2021.html
  - https://www.bea.gov/news/schedule
- Federal Reserve:
  - https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
  - https://www.federalreserve.gov/newsevents/press/monetary/20130313a.htm
- Kalshi:
  - https://docs.kalshi.com/getting_started/historical_data
  - https://www.federalreserve.gov/econres/feds/files/2026010pap.pdf
- Regional Fed nowcasts and surveys:
  - https://www.atlantafed.org/cqer/research/gdpnow
  - https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting
  - https://www.newyorkfed.org/markets/market-intelligence/survey-of-market-expectations
- SEC EDGAR:
  - https://www.sec.gov/os/accessing-edgar-data
  - https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- Cboe:
  - https://www.cboe.com/tradable-products/vix/vix-historical-data/
  - https://cboe.com/us/options/market_statistics/historical_data/
- FINRA, CFTC and GDELT:
  - https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files
  - https://cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm
  - https://gdeltproject.org/data.html

**Commercial**

- Databento:
  - https://databento.com/catalog/cme/GLBX.MDP3
  - https://databento.com/futures
  - https://databento.com/stocks
  - https://databento.com/docs/faqs/usage-pricing-and-data-credits
  - https://databento.com/docs/api-historical/basics/metered-pricing
  - https://databento.com/docs/conventions/symbology
  - https://databento.com/blog/introduction-market-data-licensing
- Massive:
  - https://massive.com/stocks
  - https://massive.com/futures
  - https://massive.com/options
  - https://massive.com/docs/flat-files/stocks/minute-aggregates
  - https://massive.com/partners/benzinga
  - https://massive.com/knowledge-base/article/does-massive-have-historical-open-interest-for-options
- FirstRate Data:
  - https://firstratedata.com/i/futures/NQ
  - https://firstratedata.com/about/FAQ
  - https://firstratedata.com/about/license
- Portara (CQG):
  - https://portaracqg.com/futures/int/enq
  - https://portaracqg.com/pricing-tick-level-1-data/
- Other data vendors:
  - http://www.kibot.com/buy.aspx
  - https://iqhelp.dtn.com/how-much-historical-data-is-available/
  - https://norgatedata.com/stockmarketpackages.php
  - https://www.alphavantage.co/premium/
  - https://eodhd.com/financial-apis/intraday-historical-data-api
- Options data:
  - https://orats.com/near-eod-data
  - https://orats.com/data-api
  - https://www.thetadata.net/pricing
  - https://unusualwhales.com/public-api
  - https://spotgamma.com/subscribe/
  - https://squeezemetrics.com/monitor/plans
  - https://squeezemetrics.com/monitor/download/pdf/white_paper.pdf
  - https://datashop.cboe.com/option-eod-summary
- Economic calendars and consensus:
  - https://docs.tradingeconomics.com/economic_calendar/schema/
  - https://tradingeconomics.com/api/pricing.aspx
  - https://econoday.com/enterprise/historical-data
  - https://uk.investing.com/about-us/terms-and-conditions
- CME:
  - https://www.cmegroup.com/market-data/files/june-2026-market-data-fee-list.pdf
  - https://www.cmegroup.com/market-data/volume-open-interest.html
  - https://cmegroup.com/market-data/datamine-faq.html
- Yahoo:
  - https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html

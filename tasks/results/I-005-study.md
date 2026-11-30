# I-005 — NQ intraday momentum pilot

**STATUS: VERIFIED for execution and the reported calculations on the retrieved sample.** This small empirical result does not establish a trading edge, market-wide generality or a full replication of the paper. I-005's bounded historical experiment is complete; reference-publication receipts are tracked separately.

## Finding

**EMPIRICAL FINDING — /NQZ26, 26 usable sessions, 2026-10-21 through 2026-11-25:** the fitted relationship was negative. This pilot does **not support positive first-to-last-half-hour momentum**. It does not establish that momentum is absent in other samples, or that reversal can be traded profitably.

| Measure | Result |
|---|---:|
| Usable daily observations | 26 |
| Intercept (log-return units) | 0.00000766264 |
| Slope beta | -0.0601466 |
| Newey–West HAC, five-lag slope SE | 0.0201832 |
| Approximate normal 95% interval for beta | [-0.0997049, -0.0205882] |
| In-sample R-squared | 0.157932 |
| Training / fixed holdout dates | 18 / 8 |
| Holdout regression MSE (squared log-return units) | 0.0000109362764 |
| Training-mean baseline holdout MSE | 0.0000135042584 |
| Relative holdout MSE reduction | 19.0161% |

**PLAUSIBLE INTERPRETATION:** a +1% predictor move corresponds to approximately -6 basis points in the fitted final-half-hour return, before the intercept. This describes the fitted association; it is not a forecast rule or causal explanation. The eight-date holdout is far too small to establish durable predictability. The approximate interval is asymptotic and can be misleading in a sample this small, even though it excludes zero.

## Registered method and deviations

- [I-005 specification](../I-005.md) and analyzer first committed as `176a3e9` before requesting the multi-day history. The original H6-11 question includes previous cash close → 09:00 CT, not merely the first 30 cash minutes. The dependent return is 14:30–15:00 CT. All returns are logarithmic.
- Fixed target window: 2026-10-19 through 2026-11-27; preceding reference date 2026-10-16. One dated contract, `/NQZ26`, throughout. No continuous-series roll, ETF proxy, model search, subgroup selection or alternate-window run.
- Each boundary uses the close of the preceding start-labelled minute: 08:59, 14:29, 14:59 CT and the minute before the immediately previous scheduled cash close. Require every one of the current session's 390 cash-aligned minutes. Missing observations are excluded without interpolation or substitution of an older prior session. UTC timestamps are converted using America/Chicago, including DST on November 1.
- The first attempt failed on Schwab's October 16 hours request (HTTP 400). It produced no regression/result file and retained no raw history file. The fixed dates and model were unchanged. Calendar-source amendment `ccce132` uses the directly checked [NYSE 2026 holiday/core-hours schedule](https://www.nyse.com/trade/hours-calendars) and a Schwab November 27 cross-check. November 26 is closed; November 27 closes at noon CT. This amendment occurred after a history request but before any model result was calculated.
- OLS with intercept, HAC five-lag Bartlett weights and n/(n−2) scaling; normal 1.959964 critical value. The local SciPy import failed because of its installed NumPy compatibility, so the normal quantile uses the Python standard library. No package installation or upgrade occurred; this choice preceded the multi-day request.
- Holdout dates fixed at November 16 onward. Train through November 13, freeze those coefficients and compare test MSE against the training-mean prediction. The full-sample model table and frozen training/holdout comparison are distinct. No holdout tuning occurred.

## Coverage and exclusions

The gateway returned **38,620** one-minute candles with contract `/NQZ26`, from **2026-10-20T13:35:00Z** through **2026-11-27T18:14:00Z**. The requested October 16 reference and October 19 start were not fully covered. No attempt was made to hide this truncation, backfill from a different provider or alter the registered dates to improve a result.

| Target date | Exclusion |
|---|---|
| 2026-10-19 | Missing cash-aligned minute coverage; day unavailable |
| 2026-10-20 | Missing early cash-aligned minutes; history begins at 08:35 CT |
| 2026-11-26 | Cash market closed for Thanksgiving |
| 2026-11-27 | Scheduled early cash close; the fixed 14:30–15:00 window does not exist |

Thirty weekday targets yield 26 usable sessions and four exclusions. The first included session, October 21, uses October 20's available 14:59 CT close. It does not skip to another day or require the previous day's entire opening window.

The JSON result records all included dates and exclusions, aggregate metrics and source receipts. It contains no raw bars, prices, account data or credentials. History response received **2026-11-30T22:46:59.354Z** (4:46:59 PM CST); SHA-256 of the in-memory gateway response text is `0167715c9644f193a06f61a94bb98d90039c79100241a62b5c455fb79cb75955`. That digest includes receipt metadata and is not an independently verified exchange-file hash.

## Validation and provenance

- `python scripts/Test-I005.py`: **12 synthetic checks passed**, covering overnight inclusion, final-half-hour arithmetic, DST, missing bars, immediately previous-session handling, early closes/holidays, dated-contract/duplicate/OHLC rejection, calendar dates/timezones, known regression coefficients, frozen holdout behavior, minimum sample/constant predictors and prohibited tool requests.
- Actual input validation passed: exact dated-contract response, nonempty minute data, unique aligned timestamps, finite positive internally consistent OHLC, required cash-minute coverage and preceding-close checks. The source is one provider; prices and timestamps were not independently compared against an exchange dataset or ticks.
- Gateway uses its existing market-only adapter, with only health, history and hours tools. No account profile, account data, order, paper trade, subscription purchase, new integration, authentication change or raw-data archive was used.
- Before the run, gateway health reported ownership-conflict. Two inline Codex JavaScript workers matched its existing fail-closed process rule. Resetting this chat's JavaScript session cleared the block; health then reported streaming, auth OK and stale false. The gateway guard and configuration were not changed. Browser-driven publication must be followed by another JavaScript-session reset and gateway-health check so the same conflict is not left behind.
- The owner corrected the moomoo premise; the current [regional authority table](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html) lists futures as unavailable for Moomoo US. D-002's earlier cloud-MCP futures claim is not an entitlement for this US setup. Its untested Schwab no-futures-history claim is also superseded operationally by this directly observed successful dated-contract history. Original research remains preserved.

## Limits and next decision

This completes **one bounded historical pilot**, as P-001 requests. It is not the full 2019+ NQ/2015+ QQQ research program. Only one recent expiry and 26 dates were usable; market regime dependence, outliers, multiple samples, transaction costs, execution, survivorship and longer out-of-sample stability were not evaluated. Provider retention depth is measured only for this request, not guaranteed for future sessions.

The appropriate next research proposal is a separately approved longer sample with verified coverage and the same fixed hypothesis. Do not automatically start it, buy a feed, create a recorder or treat the pilot as an edge. Operational briefings, explanations and education remain available through I-004's existing routes; this experiment does not introduce an automatic coordinator or recurring schedule.

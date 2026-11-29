# D-003-02 — Stock-Specific Catalyst Intelligence

**What this file covers / how to use it**
- Every company-level catalyst that can move a single stock: earnings, analysts, dilution and capital structure, SEC filings and ownership, biotech/FDA, M&A and corporate news, short-side positioning, investigations, distress, halts, rumors, plus index changes, spin-offs, dividends, lock-ups, IPOs and listing notices.
- Each category answers the same eight questions (Q1–Q8, defined in §0.3), so you can jump to any section and find the same layout.
- §1 is the primary-source toolkit (EDGAR form map, deadlines, a 60-second 8-K read and a 90-second 424B5 read). §4.9 is the small-cap dilution playbook. §15 is the "how an initial reaction fails" table. §16 is the evaluation checklist.
- Macro catalysts are in D-003-01, participants in D-003-03, options/dealer mechanics in D-003-05, time-of-day, MWCB and index rebalance flows in D-003-06, inverse ETFs in D-003-07, worked examples in D-003-08, reusable templates in D-003-09.

**Evidence-label legend**
- **[VERIFIED FACT]**: checked against a primary or official source read for this file.
- **[EMPIRICAL FINDING]**: result of a cited study.
- **[ESTABLISHED THEORY]**: textbook mechanism or arithmetic.
- **[MODEL ASSUMPTION]**: an assumption a model or vendor makes.
- **[PLAUSIBLE INTERPRETATION]**: reasoned but untested.
- **[UNVERIFIED]**: not confirmed from a source read this session.
- **[RESEARCH HYPOTHESIS]**: a testable claim for Kevin to test.
- "Trading-community belief" marks conventional wisdom. It is never evidence.

**All times:** US Central Time (CT), with Eastern (ET) in brackets. ET and CT shift together for DST, so the one-hour gap holds all year.

---

## 0. The core model: why a company event moves a price

### 0.1 Three channels

A stock catalyst moves price through one or more of three channels. Name the channel first, because each one decays differently.

| Channel | Causal chain | Typical persistence |
|---|---|---|
| **Information (fundamentals)** | New fact → changes expected cash flows or risk → fair value changes → price re-rates | Can persist if the fact is durable **[ESTABLISHED THEORY]** |
| **Flow (supply/demand of shares)** | Event forces or invites buying or selling (offering, index add, lock-up, short covering, arb hedging) → order imbalance → price moves while the flow lasts | Often reverses when the flow ends **[PLAUSIBLE INTERPRETATION]** |
| **Liquidity/positioning** | Event changes who is trapped, who must cover, or how thin the book is → small orders move price a lot | Fragile: ends when trapped positions are cleared **[PLAUSIBLE INTERPRETATION]** |

Small-cap momentum spikes are usually a mix: a headline (information, often thin) plus a low float and trapped shorts (liquidity) plus, later, company share sales (flow, against you). **[PLAUSIBLE INTERPRETATION]**

### 0.2 Surprise, not news

- Price reacts to the gap between the news and what was already priced in, not to the news itself. **[ESTABLISHED THEORY]**
- "Good" news that was expected → small or negative reaction. "Bad" news that was less bad than feared → rally.
- For small caps there is rarely a consensus number. The "expectation" is the pre-news price run, social chatter and the float. Treat the pre-news run-up as a measure of what is already priced. **[PLAUSIBLE INTERPRETATION]**

### 0.3 The eight questions used in every section

| Code | Question |
|---|---|
| Q1 | How it works |
| Q2 | Why it can move price |
| Q3 | Which details decide significance |
| Q4 | Where the primary source is and how to read it |
| Q5 | Bullish vs bearish readings |
| Q6 | Fundamentals, or mainly sentiment/positioning/liquidity? |
| Q7 | Common reasons the initial reaction fails |
| Q8 | Considerations for momentum, breakout and pullback traders |

---

## 1. Primary-source toolkit

### 1.1 Where the primary record lives

| Need | Primary source | Notes |
|---|---|---|
| Company filings | SEC EDGAR (company search, "latest filings" feed, full-text search) | The filing is the legal record. A press release can omit terms that the filing exhibits contain. **[PLAUSIBLE INTERPRETATION]** |
| What an 8-K item means | [investor.gov: How to read an 8-K](https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k) | Item list in §5.1 **[VERIFIED FACT]** |
| Halts | [Nasdaq Trader halt codes](https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes) | Code meanings in §11 **[VERIFIED FACT]** |
| Short interest | [FINRA short interest](https://www.finra.org/filing-reporting/short-interest/short-interest-reporting-due-dates) | Twice monthly, with a lag (§8.1) **[VERIFIED FACT]** |
| FDA rejections | [openFDA Complete Response Letters](https://open.fda.gov/apis/transparency/completeresponseletters) | FDA has published CRLs since July 2025 (§6.4) **[VERIFIED FACT]** |
| FDA advisory committees | [FDA Advisory Committee Calendar](https://www.Fda.gov/advisory-committees/advisory-committee-calendar) | Meeting dates and briefing documents |
| Trial registrations/results | ClinicalTrials.gov | Results deadline rules in §6.1 |

### 1.2 Disclosure deadlines: when the record can arrive

These deadlines matter because they tell you how stale or fresh a "new" filing really is.

| Filing | Deadline / lag | Status |
|---|---|---|
| Form 8-K (most items) | Within 4 business days of the triggering event ([investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k)) | **[VERIFIED FACT]** |
| 8-K Item 1.05 (material cyber incident) | 4 business days after the company decides the incident is material; a national-security delay is possible ([SEC fact sheet](https://www.sec.gov:443/files/33-11216-fact-sheet.pdf)) | **[VERIFIED FACT]** |
| Form 4 (insider trade) | Within 2 business days of the transaction ([investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-insider-transactions-forms-3-4-5)) | **[VERIFIED FACT]** |
| Schedule 13D (initial) | 5 business days; amendments 2 business days ([SEC fact sheet 33-11253](https://www.sec.gov:443/files/33-11253-fact-sheet.pdf)) | **[VERIFIED FACT]** |
| Schedule 13G (QII/exempt, initial) | 45 days after the quarter in which 5% is crossed; passive investors 5 business days | **[VERIFIED FACT]** |
| 13D/13G filing cut-off | 10:00 p.m. ET (9:00 p.m. CT). Big ownership news can appear late in the evening. | **[VERIFIED FACT]** |
| Form 13F | Within 45 days after quarter-end ([SEC 13F FAQ](https://www.sec.gov/divisions/investment/13ffaq)) | **[VERIFIED FACT]** |
| Form 144 | Notice of a *proposed* affiliate sale, filed when Rule 144 sales over 3 months exceed 5,000 shares or $50,000; electronic on EDGAR since April 13, 2023 ([investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/form-144)) | **[VERIFIED FACT]** |
| 424(b)(2)/(b)(5) prospectus supplement | No later than the 2nd business day after the earlier of pricing or first use ([17 CFR 230.424](https://www.law.cornell.edu/cfr/text/17/230.424)) | **[VERIFIED FACT]** |
| 424(b)(3) | 5th business day after first use | **[VERIFIED FACT]** |
| 10-Q / 10-K | Large accelerated filers 40/60 days; accelerated 40/75; others 45/90; Form 12b-25 (NT 10-K/NT 10-Q) gives a short extension | **[UNVERIFIED]** (standard deadlines, not re-checked this session) |

**Implication:** a 424B5 can be filed up to two business days after pricing. Often the press release and the 424B5 arrive the same morning. But "no 424B5 yet" does not prove "no deal priced". **[PLAUSIBLE INTERPRETATION]**

### 1.3 Reading an 8-K in 60 seconds

1. **Look at the item numbers first.** They are on the first page and tell you what kind of event this is (table in §5.1).
2. **Dilution flags:**
   - 1.01 with an exhibit named "Securities Purchase Agreement", "Placement Agency Agreement", "Sales Agreement" or "Equity Distribution Agreement"
   - 3.02 (unregistered sale → PIPE)
   - 3.03 (changes to holders' rights, e.g. warrant amendments)
   - 5.03 (charter change, e.g. reverse split)
   - 5.07 (vote results, e.g. authorising a reverse split or more authorised shares)
3. **Distress flags:**
   - 3.01 (listing deficiency)
   - 4.02 (non-reliance on past financials)
   - 2.04 (debt acceleration)
   - 1.03 (bankruptcy)
   - 4.01 (auditor change; context-dependent)
4. **Information flags:**
   - 2.02 (results)
   - 7.01 (Reg FD; often a presentation or a "furnished" press release)
   - 8.01 (other events; catch-all, e.g. trial data or contract news)
5. **Open Item 9.01 exhibits.**
   - EX-99.1 is usually the press release.
   - EX-10.x are the contracts.
   - EX-4.x are often warrant forms.
   - The economic terms live in the exhibits, not in the headline.
6. **Ask one question:** does this change cash flows (information), share count (flow) or who is trapped (positioning)?

### 1.4 Reading a 424B5 prospectus supplement in 90 seconds

A 424B5 is the pricing document for a takedown off an effective shelf (Rule 424(b)(5) combines (b)(2) shelf-takedown information and (b)(3) changes). **[VERIFIED FACT]** ([17 CFR 230.424](https://www.law.cornell.edu/cfr/text/17/230.424))

| Section | What to extract | Why it matters |
|---|---|---|
| Cover page | Security type (common, pre-funded warrants, common warrants), price per share, gross proceeds, agent/underwriter name, "best efforts" vs firm commitment | Price vs last trade = discount, which sets a magnet level. Best-efforts placement = no underwriter holding inventory. **[PLAUSIBLE INTERPRETATION]** |
| Baby-shelf disclosure on the cover (if under $75M float) | Public float calculation and amount already sold in the prior 12 months under General Instruction I.B.6 | Shows remaining capacity to sell more. **[UNVERIFIED]** that the cover disclosure is required by the instruction text (commonly seen; not confirmed from the instruction this session) |
| "The Offering" summary | Shares outstanding before and after; shares issuable on warrant exercise | Real dilution = new shares + warrant shares ÷ old shares **[ESTABLISHED THEORY]** |
| Warrant terms | Exercise price, term, exercisability date, reset/anti-dilution clauses, alternative cashless exercise | Sets the future overhang (§4.4) |
| Use of proceeds | "General corporate purposes and working capital" vs a specific program | Survival financing reads worse than growth financing **[PLAUSIBLE INTERPRETATION]** |
| Dilution section | Net tangible book value per share before/after vs offering price | Size of the value transfer to new holders |
| Plan of distribution | Placement agent fees, investor lock-ups, company standstill (days it promises not to issue more) | A standstill limits near-term repeat raises. No standstill (or an ATM carve-out) = more supply can follow. **[PLAUSIBLE INTERPRETATION]** |
| For ATM supplements | "Up to $X" aggregate amount and agent name | Maximum supply the company can sell into the market (§4.3) |

---

## 2. Earnings, surprises and guidance

### 2.1 Earnings and revenue surprises

**Q1 — How it works**
- The company releases quarterly results: a press release, usually furnished under 8-K Item 2.02, then the 10-Q or 10-K. **[VERIFIED FACT]** (Item 2.02 title: [investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k))
- The "surprise" is actual minus expectation. Expectation can be analyst consensus (a vendor aggregate), "whisper" numbers, or the market-implied move. **[ESTABLISHED THEORY]**

**Q2 — Why it moves price**
- Earnings update the cash-flow forecast.
- Guidance updates the next 1–4 quarters, which often matter more than the quarter just reported. **[PLAUSIBLE INTERPRETATION]**

**Q3 — Details that decide significance**
- Revenue vs EPS quality (beat from lower taxes or buybacks vs beat from sales)
- Gross margin direction
- Segment that drives the thesis (e.g. data-centre revenue)
- Guidance midpoint vs consensus
- Cash burn and runway for small caps
- One-off items. Non-GAAP adjustments must reconcile to GAAP (Regulation G). **[UNVERIFIED]** (rule name not re-fetched)

**Q4 — Primary source**
- Item 2.02 exhibit EX-99.1, then the 10-Q/10-K.
- Read the guidance table and the cash-flow statement, not the headline adjectives.
- The call transcript is the company's own words, but it is not a filing.

**Q5 — Bull vs bear reads**
- Bullish: beat-and-raise with margin expansion; or "less bad than feared" after a big drawdown.
- Bearish: beat with weak guidance; revenue miss masked by cost cuts; small caps reporting going-concern doubt or a shrinking cash runway, which signals a likely raise.

**Q6 — What it changes**
- Fundamentals, plus positioning (how crowded the trade was into the print). **[PLAUSIBLE INTERPRETATION]**

**Q7 — Why the initial reaction fails**
- After-hours price is set on thin liquidity, and the call can reverse the release read.
- Guidance details emerge in Q&A.
- The pre-print run-up already priced the beat.
- Options-implied move expectations (see D-003-05).

**Q8 — Trader considerations**
- The after-hours and pre-market range is a reference zone, not a level the cash session must respect.
- For small caps, a strong print with low cash is often followed by an offering. Check shelf status (§4.1) before treating a beat as clean. **[PLAUSIBLE INTERPRETATION]**

**Research: post-earnings-announcement drift (PEAD)**
- Bernard & Thomas (1989), *Journal of Accounting Research* 27: 1–36. They tested whether drift after earnings surprises reflects a delayed price response or a risk premium, and concluded it is consistent with delayed response (underreaction). ([RePEc](https://ideas.repec.org:443/a/bla/joares/v27y1989ip1-36.html); characterisation per [Katz, McCubbins & McMullin 2018](https://jkatz.caltech.edu/documents/28622/peads.pdf)) **[EMPIRICAL FINDING]**. I did not read the paper's magnitudes, so none are stated here.
- Martineau, *Critical Finance Review* 11 ("Rest in Peace Post-Earnings Announcement Drift"): PEAD in large stocks has been non-existent since 2006; in microcaps it disappeared only more recently. Prices now largely reflect surprises on the announcement date. ([RePEc](https://ideas.repec.org/a/now/jnlcfr/104.00000122.html)) **[EMPIRICAL FINDING]**
- Subrahmanyam (2025 working paper, as summarised by [UCLA Anderson Review, Jan 2026](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)): recent papers that find drift lose significance once microcaps are excluded; microcaps drive the effect. **[EMPIRICAL FINDING]** (secondary summary of a working paper)
- **Transfer to Kevin:** these are multi-week, cross-sectional portfolio results. Whether an intraday second-day continuation exists after small-cap earnings gaps is a **[RESEARCH HYPOTHESIS]**, not an implication of PEAD.

### 2.2 Forward guidance (including withdrawals and pre-announcements)

**Q1 — How it works**
- Management states a range for future revenue/EPS. It can raise, lower, reaffirm, withdraw or pre-announce (outside the normal cycle, often via Item 7.01 or 8.01).

**Q2 — Why it moves price**
- Valuation rests on future periods, and guidance is management's own forecast. **[ESTABLISHED THEORY]**

**Q3 — Details that decide significance**
- Size of the change vs consensus
- Whether the low end moved
- Stated reason (demand vs supply vs FX)
- Whether the change is one-off or a trend
- Credibility record: did this company sandbag before?

**Q4 — Primary source**
- The guidance table in EX-99.1 and the call.
- Pre-announcements: check the item number (7.01 is furnished Reg FD disclosure; 8.01 is other events).

**Q5 — Bull vs bear reads**
- Bullish: a raised low end; a guide-up attributed to demand.
- Bearish: a withdrawn guide (signals uncertainty); a cut blamed on "macro" that peers are not echoing.

**Q6 — What it changes**
- Fundamentals.

**Q7 — Why the initial reaction fails**
- Habitual conservative guidance ("beat-and-raise theatre").
- The guide is fine but the quality mix is poor.
- A sector-wide read-through dominates.

**Q8 — Trader considerations**
- Pre-announcements outside earnings season are lower-frequency, higher-information events. **[PLAUSIBLE INTERPRETATION]**
- Peer read-through (one company's guide moving its peers) is a sector-rotation question; see D-003-04.

---

## 3. Analyst actions: upgrades, downgrades and price targets

**Q1 — How it works**
- Sell-side analysts change ratings (buy/hold/sell), price targets (PT) or estimates. Notes reach clients first; headlines reach retail later. **[PLAUSIBLE INTERPRETATION]**

**Q2 — Why it moves price**
- New analysis or information, institutional client flow following the note, and the headline itself.

**Q3 — Details that decide significance**
- Rating change vs PT tweak (a rating change is the bigger signal; PT changes after a big move often just follow price) **[PLAUSIBLE INTERPRETATION]**
- Analyst/firm influence
- Whether new information is cited (channel checks, a model change)
- Initiation vs change
- Direction against consensus (a lone downgrade of a crowded long)

**Q4 — Primary source**
- None public in full. Notes are proprietary.
- Use the vendor headline and timestamp, and check whether the stock moved before the headline (was the note leaked to clients earlier?).
- Label all analyst-action data as secondary.

**Q5 — Bull vs bear reads**
- Bullish: an upgrade with a new thesis at a price below the old PT.
- Bearish: a downgrade on valuation after a big run (often mild); a downgrade citing fundamentals (often stronger).

**Q6 — What it changes**
- Mostly sentiment and flow, sometimes information.

**Q7 — Why the initial reaction fails**
- A PT raise simply chases price.
- Multiple analysts already moved.
- Market or sector tape overrides it.

**Q8 — Trader considerations**
- Pre-market analyst-driven gaps in large caps can fade in the first hour if no new facts were cited. This is trading-community belief, not tested here. **[RESEARCH HYPOTHESIS]**

**Research**
- Womack (1996), *Journal of Finance* 51(1): 137–167 ([RePEc](https://ideas.repec.org/a/bla/jfinan/v51y1996i1p137-67.html)). New buy and sell recommendations from major US brokers produce large initial price reactions, though few coincide with new public news. Post-event drift is modest and short-lived for buys (about +2.4%) and larger and longer for sells (about −9.1%, extending about six months). **[EMPIRICAL FINDING]**
- Asymmetry: sell recommendations carried more drift. This is consistent with sells being rarer and costlier for analysts to issue. **[PLAUSIBLE INTERPRETATION]**
- **Transfer:** the sample is 1990s US brokers and multi-month horizons. Intraday applicability is a **[RESEARCH HYPOTHESIS]**.

---

## 4. Capital structure and dilution

This is the most important section for small-cap momentum. A company with cash needs and a registered shelf is a potential seller into every spike. **[PLAUSIBLE INTERPRETATION]**

### 4.1 Shelf registrations (S-3/F-3) and the baby-shelf rule

**Q1 — How it works**
- Rule 415 lets eligible issuers register securities now and sell them later, "immediately, continuously, or on a delayed basis". For primary offerings by the registrant this runs under Rule 415(a)(1)(x) on Form S-3/F-3. **[VERIFIED FACT]** ([17 CFR 230.415](https://www.law.cornell.edu/cfr/text/17/230.415))
- Shelf securities may be sold for up to three years from initial effectiveness. A replacement shelf can roll unsold amounts forward. **[VERIFIED FACT]** (same source)
- **Baby shelf (General Instruction I.B.6 of Form S-3)**, per the [SEC small entity compliance guide](https://www.sec.gov/files/s3f3-secg.htm). It applies to issuers with public float under $75M that:
  - have common equity listed on a national exchange
  - have been reporting for at least 12 months and filed timely
  - are not, and for 12 months have not been, a shell company
- Such issuers may sell in primary shelf offerings, over any 12 months, no more than one-third of public float. Capacity = (1/3 × public float) − amounts sold in the prior 12 months. **[VERIFIED FACT]**
- Public float = non-affiliate shares × last sale price (or bid/ask average) on a date within 60 days before the sale. **[VERIFIED FACT]**

**Q2 — Why it moves price**
- An effective shelf converts "the company might raise" into "the company can raise within hours". **[PLAUSIBLE INTERPRETATION]**
- **Mechanical spike effect:** because float is measured at a price within the prior 60 days, a price spike raises calculated public float and therefore raises baby-shelf capacity. If the spike pushes float above $75M, the one-third cap stops binding. **[ESTABLISHED THEORY]** (arithmetic implication of the rule)
- So a spike can expand the supply the company is allowed to sell. **[PLAUSIBLE INTERPRETATION]**

**Q3 — Details that decide significance**
- **Effective vs filed-but-pending.** Look for an "EFFECT" notice in the EDGAR filing index. Only an effective shelf can be used for takedowns.
- Dollar size of the shelf
- Remaining baby-shelf capacity
- Cash runway (quarters of burn left)
- Recent ATM prospectus supplements

**Q4 — Primary source**
- EDGAR filing list for S-3, S-3/A, EFFECT, 424B3/424B5.
- The latest 10-Q for cash and burn.
- The S-3 cover page for the amount registered.

**Q5 — Bull vs bear reads**
- Bullish: shelf filed by a cash-rich company as "housekeeping".
- Bearish: a shelf goes effective while cash runway is under a year and the stock is spiking.

**Q6 — What it changes**
- Supply/flow capacity. Not fundamentals until used.

**Q7 — Why the initial reaction fails**
- An S-3 filing itself is often ignored until the stock spikes, then becomes the reason the spike fails.

**Q8 — Trader considerations**
- Pre-trade check: effective shelf + low cash + spike = elevated same-day or next-morning offering risk. **[RESEARCH HYPOTHESIS]** (testable from EDGAR timestamps)

### 4.2 Public offerings: underwritten, overnight/confidentially marketed, registered direct, PIPEs

**Q1 — How it works** (per [Cleary Gottlieb, Alternative Capital Raising 2022](https://www.clearygottlieb.com/-/media/files/alert-memos-2022/20220606-alternative-capital-raising-for-public-companies-2022-ed.pdf))
- **Overnight/block deals.** Underwriters bid after the 4:00 p.m. ET (3:00 p.m. CT) close. The winner commits at a price, and resales ideally finish before 9:30 a.m. ET (8:30 a.m. CT) the next day. Issuers accept a larger discount for execution certainty and often time deals after earnings or periodic filings. **[VERIFIED FACT]** (as described by Cleary)
- **Registered direct offerings.** Shares sold from an effective shelf to selected investors, usually best-efforts. The shares are registered and unrestricted, so there is little liquidity discount, which attracts "investors with shorter horizons". **[VERIFIED FACT]** (Cleary)
- **PIPEs.** Private sale of restricted shares, followed by a resale registration statement. The existence of a PIPE is itself likely MNPI. Investors are wall-crossed. Short sales before the resale registration becomes effective have drawn SEC enforcement. **[VERIFIED FACT]** (Cleary). On EDGAR this appears as 8-K Item 3.02 plus a later S-1/S-3 resale registration.
- **Nasdaq 20% rule (5635(d)).** Shareholder approval is generally needed to issue 20%+ of pre-issuance shares below the "Minimum Price": the lower of the official closing price immediately before signing and the 5-day average official close. Public cash offerings are generally exempt. **[VERIFIED FACT]** (Cleary)

**Q2 — Why it moves price**
- New supply plus a signal. Management sells when it thinks shares are dear, and the deal price is a known level at which a large holder base just bought. **[ESTABLISHED THEORY]** (signalling) / **[PLAUSIBLE INTERPRETATION]** (magnet level)

**Q3 — Details that decide significance**
- Size as a % of float and of market cap
- Discount to last close
- Warrant coverage
- Use of proceeds
- Firm commitment vs best efforts
- Investor quality (long-only vs short-horizon)
- Standstill length

**Q4 — Primary source**
- Pricing press release (EX-99.1), the 8-K Item 1.01 agreement, the 424B5 (§1.4).

**Q5 — Bull vs bear reads**
- Bullish: an upsized deal at a small discount from a funded growth story. It removes the "need to raise" overhang and can mark a bottom. **[PLAUSIBLE INTERPRETATION]**
- Bearish: a deep-discount raise with full warrant coverage by a cash-starved company.

**Q6 — What it changes**
- Flow (new shares), plus a fundamental change in runway: more cash, more shares.

**Q7 — Why the initial reaction fails**
- A squeeze through the deal price when short-horizon buyers refuse to sell.
- Or the deal price acts as a ceiling as new holders flip shares.

**Q8 — Trader considerations**
- The offering price is the first reference level after a deal. A reclaim of the deal price with volume vs a rejection there is observable. Whether either predicts the rest of the day is a **[RESEARCH HYPOTHESIS]**.

**Research**
- Asquith & Mullins (1986), *JFE* 15(1): 61–89. Announcing a seasoned equity offering significantly lowers the stock price, and for industrial issuers the decline is larger for larger offerings. They interpret this as a negative signal plus a downward-sloping demand curve for shares. ([abstract record](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_231733398/Details)) **[EMPIRICAL FINDING]**
- Heron & Lie (2004), *Journal of Business* 77(3), summarising that literature: announcement returns were negative by roughly 2–3% across studies of that era, and shelf-registration announcements showed smaller reactions than primary offerings. ([PDF](https://www.biz.uiowa.edu/faculty/elie/SEO%20JB.pdf)) **[EMPIRICAL FINDING]**. The sign comes from the cited studies; magnitudes are as summarised in the paper.
- Lucas & McDonald (NBER WP 3169, 1989; *Journal of Finance* 1990): stocks usually rise abnormally before equity issues, the market also tends to have risen, and the price falls on announcement. ([NBER](https://www.nber.org/papers/w3169.bib)) **[EMPIRICAL FINDING]** (as stated in the abstract)
- **Transfer:** this is the academic version of "offerings into strength". Whether it holds at intraday frequency for sub-$300M Nasdaq names is a **[RESEARCH HYPOTHESIS]**.

### 4.3 At-the-market (ATM) offerings

**Q1 — How it works**
- An ATM offering is "an offering of equity securities into an existing trading market for outstanding shares of the same class" under Rule 415(a)(4), off an S-3/F-3 shelf. **[VERIFIED FACT]** ([17 CFR 230.415](https://www.law.cornell.edu/cfr/text/17/230.415))
- Per [Cleary](https://www.clearygottlieb.com/-/media/files/alert-memos-2022/20220606-alternative-capital-raising-for-public-companies-2022-ed.pdf) **[VERIFIED FACT]** (as described):
  - A sales agent executes ordinary exchange/ATS trades at prevailing prices within parameters the issuer sets.
  - Sales are reported to the issuer daily.
  - The program is announced by press release and 8-K/prospectus supplement.
  - Cumulative sales appear in the 10-Q/10-K.
  - The company suspends the program while it holds MNPI.
  - Cleary notes most ATM issuers have public float of at least $150M, largely for Regulation M reasons, and that program "overhang" can pressure price.

**Q2 — Why it moves price**
- Continuous, hidden selling into demand. The agent can sell more when volume is high, which is exactly what happens during a spike. **[PLAUSIBLE INTERPRETATION]**

**Q3 — Details that decide significance**
- Program size vs market cap
- Remaining capacity (new program size minus reported sales)
- Baby-shelf limits for sub-$75M float names (an ATM counts toward the one-third cap)
- Whether the 10-Q shows the ATM was used heavily last quarter

**Q4 — Primary source**
- 424B5 "up to $X" sales-agreement supplement plus the 8-K 1.01 sales agreement.
- Subsequent 10-Q "subsequent events" or liquidity notes for shares sold.

**Q5 — Bull vs bear reads**
- Bearish for momentum: an active ATM means a seller sits on every bounce.
- Neutral/bullish: a large-cap with a modest ATM used to fund growth.

**Q6 — What it changes**
- Flow and liquidity.

**Q7 — Why the initial reaction fails**
- Spike stalls on "invisible" supply. You only learn the size weeks later from the 10-Q.

**Q8 — Trader considerations**
- You cannot see ATM prints in real time. You can only infer a large passive seller from tape behaviour, which is **[PLAUSIBLE INTERPRETATION]**, not proof.
- Repeated failure at the same price on high volume is consistent with ATM selling, but also with any large seller.
- Confirm later from the 10-Q and log it as a research data point.

### 4.4 Warrants, including resets and inducements

**Q1 — How it works**
- Warrants give the holder the right to buy new shares from the company at an exercise price until expiry. Exercise creates new shares, so warrants are latent dilution.
- Small-cap deals often attach common warrants and use pre-funded warrants (near-zero exercise price, used to keep a buyer under ownership thresholds).
- Some warrants have **reset or anti-dilution clauses**: the exercise price drops if the company later issues stock cheaper, or on a reverse split or a set date.
- **Warrant inducement deals:** the company offers a lower exercise price plus new warrants to get holders to exercise now for cash.
- Mechanisms per filing terms **[ESTABLISHED THEORY]**; prevalence of specific clause types **[UNVERIFIED]** (no systematic source read).

**Q2 — Why it moves price**
- Warrants "in the money" are supply: holders can exercise and sell, or hedge by shorting. **[ESTABLISHED THEORY]**
- An exercise price near the current price acts as an overhang zone. **[PLAUSIBLE INTERPRETATION]**

**Q3 — Details that decide significance**
- Number of warrant shares vs float
- Exercise price vs current price
- Cash vs cashless exercise
- Reset triggers
- Expiry
- Whether the warrant shares are registered for resale

**Q4 — Primary source**
- 424B5 "Description of warrants", EX-4.x warrant form, 10-Q equity footnote (warrant table).
- Warrant amendments often surface as 8-K Items 1.01/3.03.

**Q5 — Bull vs bear reads**
- Bullish: warrants far out of the money with short remaining life.
- Bearish: large in-the-money warrant blocks with registered resale; reset clauses (each new raise lowers the strike).

**Q6 — What it changes**
- Flow and positioning. Cash comes in only on exercise.

**Q7 — Why the initial reaction fails**
- A spike through the warrant strike invites exercise-and-sell.
- An inducement 8-K often hits right after a spike.

**Q8 — Trader considerations**
- Mark warrant strikes on the chart as supply zones. This is trading-community practice; whether these zones act as resistance more than random levels is a **[RESEARCH HYPOTHESIS]**.
- LULD Tier 2 covers NMS securities "excluding rights and warrants" ([investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility)), so listed warrants themselves trade under different pause rules from the common stock. **[VERIFIED FACT]**

### 4.5 Convertible debt, including toxic converts and convert-arb hedging

**Q1 — How it works**
- A convertible note is debt that can convert into shares at a conversion price. **[ESTABLISHED THEORY]**
- Investment-grade/large-cap converts: a fixed conversion price, often paired with capped calls.
- Small-cap "variable-price" converts: conversion at a discount to a trailing market price. A falling price means more shares on conversion, then more selling, then a lower price (the "death spiral"). **[ESTABLISHED THEORY]** (the arithmetic of variable conversion)
- **Convert arbitrage hedging:** an arb buys the convert and shorts stock in proportion to the convert's delta (sensitivity to the stock). As price rises, delta rises and the arb shorts more; as price falls, the arb buys back. **[ESTABLISHED THEORY]**
- At issuance, the initial hedge short can pressure the stock on pricing day. **[PLAUSIBLE INTERPRETATION]** I did not verify an empirical study this session (see gaps).

**Q2 — Why it moves price**
- New issue day: arb short hedging (flow).
- Ongoing: conversion supply.
- Fundamental: new leverage vs extra cash runway.

**Q3 — Details that decide significance**
- Fixed vs variable conversion
- Discount and look-back window
- Floor price
- Size vs market cap
- Capped call (which offsets some dilution)
- Use of proceeds
- Whether proceeds repurchase stock at the same time

**Q4 — Primary source**
- 8-K Items 1.01/2.03 (creation of a direct financial obligation) **[VERIFIED FACT]** (item title: [investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k)), the indenture or note exhibit, and the 10-Q debt footnote.

**Q5 — Bull vs bear reads**
- Bullish: low-coupon fixed-price convert with a capped call from a growing company.
- Bearish: a variable-price convert from a micro-cap (worst case).

**Q6 — What it changes**
- Capital structure, flow and positioning.

**Q7 — Why the initial reaction fails**
- Initial dip from hedging can reverse once hedging is done. Or a variable-price note keeps selling for weeks.

**Q8 — Trader considerations**
- Treat variable-price converts as structural sellers.
- How convert hedging interacts with options dealer gamma is covered in D-003-05.

### 4.6 Buybacks: Rule 10b-18 safe harbor and blackout

**Q1 — How it works**
- The board authorises an amount, and the company repurchases via open market, an accelerated share repurchase (ASR) or a tender.
- **Rule 10b-18** is a *voluntary* safe harbor from manipulation liability (§9(a)(2) and Rule 10b-5), covering only the manner, timing, price and volume of open-market repurchases. ([17 CFR 240.10b-18](https://www.law.cornell.edu/cfr/text/17/240.10b-18)) **[VERIFIED FACT]**

| Condition | Requirement |
|---|---|
| Manner | One broker-dealer per day |
| Timing | Not the opening regular-way trade. Not in the last 10 minutes before the scheduled close (2:50–3:00 p.m. CT / 3:50–4:00 p.m. ET) for stocks with ADTV ≥ $1M and public float ≥ $150M. Otherwise not in the last 30 minutes (2:30–3:00 p.m. CT / 3:30–4:00 p.m. ET). |
| Price | No higher than the highest independent bid or the last independent trade price, whichever is higher |
| Volume | ≤ 25% of ADTV per day. One block per week is allowed instead. |

- Missing any condition on a day removes that day's purchases from the safe harbor, but is no presumption of violation. **[VERIFIED FACT]**
- **Blackout:** companies typically pause discretionary buybacks around earnings under their own insider-trading policies. That is company policy, not a rule; purchases can continue under a pre-set Rule 10b5-1 plan. **[UNVERIFIED]** (practice, not a rule text read)
- The 2022 Rule 10b5-1 amendments imposed cooling-off periods on directors/officers (later of 90 days or 2 business days after the quarterly results, capped at 120 days) and others (30 days). The SEC fact sheet lists no issuer cooling-off. ([SEC fact sheet](https://www.sec.gov:443/files/33-11138-fact-sheet.pdf)) **[VERIFIED FACT]**

**Q2 — Why it moves price**
- Signal (management thinks shares are cheap) plus a steady demand flow. **[ESTABLISHED THEORY]**

**Q3 — Details that decide significance**
- Size vs market cap
- Funding source (cash vs debt)
- ASR (front-loaded) vs open-ended authorisation
- Execution history: authorisations are not purchases. Item 703 repurchase disclosure in periodic reports shows what was actually bought. **[VERIFIED FACT]** (Item 703 reporting referenced in the 10b-18 text)

**Q4 — Primary source**
- Press release / 8-K, then the 10-Q/10-K Item 703 table (monthly shares and average price).

**Q5 — Bull vs bear reads**
- Bullish: a large ASR from a value stock.
- Bearish/neutral: a token authorisation from a company that is simultaneously issuing stock comp or running an ATM.

**Q6 — What it changes**
- Signal, flow and share count.

**Q7 — Why the initial reaction fails**
- The authorisation is never executed.
- Market regime dominates.

**Q8 — Trader considerations**
- The 10b-18 timing condition keeps safe-harbor buybacks out of the final 10 or 30 minutes. Buybacks are not a driver of the closing auction if companies follow the safe harbor. **[PLAUSIBLE INTERPRETATION]** (see D-003-06 for closing flows)

**Research**
- Ikenberry, Lakonishok & Vermaelen (1995), *JFE* 39: 181–208 (open-market repurchases 1980–1990). Average abnormal 4-year buy-and-hold return after announcement was 12.1%; 45.3% for "value" stocks; no positive drift for "glamour" stocks. They interpret this as initial underreaction. ([NBER WP 4965](https://www.nber.org/papers/w4965)) **[EMPIRICAL FINDING]**
- **Transfer:** a 4-year horizon from the 1980s. Irrelevant to intraday trading except as background on why buyback news can produce follow-through over months. **[RESEARCH HYPOTHESIS]** for any shorter horizon.

### 4.7 Stock splits and reverse splits

**Q1 — How it works**
- A forward split multiplies shares and divides price. A reverse split (e.g. 1-for-20) consolidates them. Neither changes company value directly. **[ESTABLISHED THEORY]**
- Reverse splits in small caps are usually done to cure an exchange minimum-bid deficiency (§10.3).
- **Nasdaq notice rules** (per [Nasdaq Issuer Alert 2025-001](https://listingcenter.nasdaq.com/assets/RuleBook/Nasdaq/rules/Issuer_Alert_2025-001.pdf)) **[VERIFIED FACT]**:
  - The company must notify Nasdaq at least 10 calendar days before the market effective date.
  - It must publicly disclose the split by 12:00 p.m. ET (11:00 a.m. CT) at least 2 business days before.
  - Nasdaq halts trading if a split is effected without meeting these requirements.

**Q2 — Why it moves price**
- No direct value change, but it signals distress (reverse) or confidence (forward).
- It changes float in share terms, and often precedes or enables a new raise: the authorised-share headroom grows relative to shares outstanding. **[PLAUSIBLE INTERPRETATION]**

**Q3 — Details that decide significance**
- Ratio
- Whether authorised shares are reduced proportionally (if not, issuance capacity rises)
- History of prior reverse splits
- Cash position
- Warrants with reset-on-split clauses

**Q4 — Primary source**
- DEF 14A proxy (ratio range, authorised-share change), 8-K Item 5.07 (vote), 8-K Item 5.03 (charter amendment), and the press release with the effective date.

**Q5 — Bull vs bear reads**
- Bearish in most small-cap cases (survival mechanics).
- Neutral if paired with a real funding or business event.

**Q6 — What it changes**
- Liquidity and float optics. The new, smaller share float can produce violent moves post-split. **[PLAUSIBLE INTERPRETATION]**

**Q7 — Why the initial reaction fails**
- Post-split "low float" squeezes often reverse when the company raises capital.

**Q8 — Trader considerations**
- Post-reverse-split low-float spikes are a recognisable small-cap pattern. Test whether a follow-on 424B5 appears within N days. **[RESEARCH HYPOTHESIS]**

**Research**
- Desai & Jain (1997), *Journal of Business* 70(3): 409–433 (1976–1991) ([RePEc](https://ideas.repec.org/a/ucp/jnlbus/v70y1997i3p409-33.html)) **[EMPIRICAL FINDING]**:
  - 5,596 forward splits: about +7.05% (1-year) and +11.87% (3-year) buy-and-hold abnormal returns.
  - 76 reverse splits: about −10.76% (1-year) and −33.90% (3-year).
  - Consistent with underreaction.
- **Caveat:** the reverse-split sample is small and decades old. Rules on reverse splits have changed (§10.3).

### 4.8 Lock-up expiries (also see §13.4)

Covered under IPOs/lock-ups in §13.4. They belong to dilution logically because unlocked insider shares are supply.

### 4.9 Small-cap dilution playbook (Kevin's core use case)

**Causal chain of a typical low-float spike that fails** **[PLAUSIBLE INTERPRETATION]**:

```
Thin headline (8.01 PR, contract, "AI partnership")
  → low float + high short interest → price spikes, halts on LULD
  → company sees calculated public float rise → baby-shelf capacity rises (I.B.6 arithmetic)
  → evening/overnight: placement agent marketing → 8-K 1.01 + pricing PR + 424B5
  → next morning gaps toward offer price, or ATM sells into each bounce
  → warrants from the deal sit at a nearby strike → overhang
```

**Pre-trade dilution check** (from primary sources only):

| Check | Where | Red flag |
|---|---|---|
| Shelf status | EDGAR filing index: S-3 plus EFFECT | Effective shelf with capacity |
| Pending S-1 / S-3 | EDGAR: S-1 or S-3 without EFFECT | A raise is coming once effective. A pending S-1 for a small cap is often a planned underwritten deal. **[PLAUSIBLE INTERPRETATION]** |
| ATM program | 424B5 "Sales Agreement" / 8-K 1.01 | Active ATM with remaining capacity |
| Cash runway | Latest 10-Q balance sheet and cash-flow statement | Under ~4 quarters of burn (threshold is your choice, not a cited figure) |
| Warrants | 10-Q equity footnote; prior 424B5s | Large in-the-money blocks, reset clauses |
| Converts | 10-Q debt footnote; 8-K 2.03 | Variable-price conversion |
| Recent reverse split | 8-K 5.03, DEF 14A | Authorised shares not reduced |
| Listing deficiency | 8-K 3.01 | Bid-price or equity deficiency → a raise or reverse split is likely next |
| Resale registration | S-1/S-3 naming "selling stockholders"; 424B3 | PIPE holders can now sell |
| 20% rule | 8-K terms vs Nasdaq 5635(d) Minimum Price | A big discounted private issuance may need a vote. Watch for a proxy. |

**S-3 effective vs pending: what changes** **[ESTABLISHED THEORY]** (from Rule 415/424 mechanics):
- **Pending:** the company cannot sell off it. Expect an amendment cycle; the timing of effectiveness is uncertain.
- **Effective:** takedowns via a 424B5 can happen within hours. Overnight deals as Cleary describes them are the efficient route.

**Halts on the way up** are covered in §11. They are not a dilution signal by themselves.

---

## 5. SEC filings and ownership

### 5.1 Form 8-K: the item map

Item titles are from [investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k) plus the SEC cyber rule fact sheet for 1.05. **[VERIFIED FACT]** The "trader read" column is **[PLAUSIBLE INTERPRETATION]**.

| Item | Title (short) | Trader read |
|---|---|---|
| 1.01 / 1.02 | Entry into / termination of a material definitive agreement | Offerings, ATMs, M&A, licences, big contracts: read the exhibit |
| 1.03 | Bankruptcy or receivership | Equity usually last in line (§10.2) |
| 1.05 | Material cybersecurity incidents | Costs, downtime, litigation; materiality was decided internally |
| 2.01 | Completion of acquisition/disposition | Deal closes; arb spread collapses |
| 2.02 | Results of operations | Earnings release |
| 2.03 / 2.04 | Direct financial obligation / triggering events accelerating it | New debt or converts / debt default: distress |
| 2.05 / 2.06 | Exit costs / material impairments | Restructuring, write-downs |
| 3.01 | Delisting notice / failure to meet a listing standard / transfer | Compliance clock started |
| 3.02 | Unregistered sales of equity | PIPE or other private issuance |
| 3.03 | Material modification of holders' rights | Warrant repricing, reverse-split effects |
| 4.01 | Change of auditor | Context matters: resignation vs dismissal |
| 4.02 | Non-reliance on prior financials | Restatement: high-severity |
| 5.01 | Change in control | M&A / activist |
| 5.02 | Director/officer departures and appointments | Sudden CFO exit is a classic red flag (community belief) |
| 5.03 | Charter/bylaw amendments; fiscal year change | Reverse splits, authorised shares |
| 5.07 | Shareholder vote results | Reverse-split authority, share increases |
| 7.01 | Regulation FD | Furnished presentations, guidance |
| 8.01 | Other events | Catch-all: trial data, contracts, PR-driven news |
| 9.01 | Financial statements and exhibits | Where the actual terms live |

### 5.2 10-Q / 10-K

- **Q1:** Periodic reports with audited (10-K) or reviewed (10-Q) financials, MD&A and risk factors.
- **Q2:** They often contain the information that kills a spike: cash, burn, going-concern language, ATM usage, warrant tables.
- **Q3:** Liquidity section, subsequent-events note, equity footnote, going-concern paragraph.
- **Q4:** EDGAR. Search within the filing for "going concern", "at-the-market", "warrant", "subsequent event".
- **Q5:** Bearish when a late filing (NT 10-K/10-Q) or a going concern appears. Bullish when a raise ends going-concern doubt.
- **Q6:** Fundamentals, plus supply visibility.
- **Q7:** Market ignores the 10-Q until a later event forces attention.
- **Q8:** Late filers can be halted (Nasdaq code H9: not current in required filings). **[VERIFIED FACT]** ([Nasdaq halt codes](https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes))

### 5.3 S-1 and 424B prospectuses

- **S-1** is the full registration form used for IPOs and by issuers not eligible for S-3. It is also used for resale registrations. A pending S-1 for a small listed company typically signals an underwritten deal once effective. **[PLAUSIBLE INTERPRETATION]**
- **424B4** usually carries final IPO/S-1 pricing. **424B5/424B2** are shelf takedowns. **424B3** carries other substantive prospectus changes, including resale prospectuses. **[UNVERIFIED]** for 424B4/B3 usage conventions (the rule text read covers (b)(1)–(b)(8); B4 = (b)(1)+(b)(3) combined)
- Reading method: §1.4.

### 5.4 Insider transactions (Forms 3/4/5)

**Q1 — How it works**
- Officers, directors and >10% holders report trades on Form 4 within 2 business days. **[VERIFIED FACT]** ([investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-insider-transactions-forms-3-4-5))
- Codes **[VERIFIED FACT]**:
  - P = open-market or private purchase
  - S = sale
  - A = grant/award
  - M = exercise/conversion of a derivative
  - F = shares withheld for exercise price or tax
  - G = gift
  - J = other
- Since April 1, 2023, Forms 4/5 carry a checkbox showing whether the trade was meant to satisfy Rule 10b5-1(c). **[VERIFIED FACT]** ([SEC fact sheet](https://www.sec.gov:443/files/33-11138-fact-sheet.pdf))

**Q2 — Why it moves price**
- Insiders know more. A purchase with personal cash is a costly signal. **[ESTABLISHED THEORY]**

**Q3 — Details that decide significance**
- Code P (not A/M/F)
- Size relative to the insider's salary/holdings
- Cluster buying by several insiders
- Not under a 10b5-1 plan
- Buying after a drawdown
- CEO/CFO vs a director

**Q4 — Primary source**
- EDGAR Form 4. Read Table I (non-derivative) and the footnotes. Price is a weighted average if there were multiple fills.

**Q5 — Bull vs bear reads**
- Bullish: opportunistic open-market buying.
- Bearish: weakly informative. Sales are frequent for liquidity or tax reasons; F-code withholding is not a signal.

**Q6 — What it changes**
- Information/sentiment.

**Q7 — Why the initial reaction fails**
- Small purchase, PR-driven ("CEO buys $20k").
- Or the market ignores it, as research suggests reactions are small (below).

**Q8 — Trader considerations**
- Insider buying is a slow signal. It is mainly a filter against shorting, not an intraday trigger. **[PLAUSIBLE INTERPRETATION]**

**Research**
- Lakonishok & Lee (2001), *RFS* 14(1): 79–111 ([RePEc](https://ideas.repec.org/a/oup/rfinst/v14y2001i1p79-111.html)) **[EMPIRICAL FINDING]**:
  - Little price movement occurs when insiders trade or report.
  - Purchases are informative and sales are not.
  - Predictive ability comes mainly from smaller firms.
  - Insiders act as contrarians.
- Cohen, Malloy & Pomorski (2012), *JF* 67: 1009–1044 (NBER WP 16454) ([NBER](https://www.nber.org/papers/w16454)) **[EMPIRICAL FINDING]**:
  - They separate "routine" (predictable, recurring) from "opportunistic" insiders.
  - Opportunistic-trade portfolios earned about 82 bp per month in value-weighted abnormal returns; routine trades about zero.
  - Opportunistic trades predict future firm news.
- **Transfer:** monthly-horizon portfolio results. The 10b5-1 checkbox may help identify routine trades. **[RESEARCH HYPOTHESIS]**

### 5.5 Institutional ownership: 13D, 13G, 13F

| Form | Who/when | Signal value | Label |
|---|---|---|---|
| 13D | >5% holder with intent to influence; initial in 5 business days, amendments in 2 | Activism, takeover intent; Item 4 "purpose of transaction" is the key text | Deadlines **[VERIFIED FACT]**; signal **[PLAUSIBLE INTERPRETATION]** |
| 13G | Passive/QII >5%; QIIs within 45 days after quarter-end, passive in 5 business days | Low information; small-cap deal investors often file 13G after a placement | Deadlines **[VERIFIED FACT]**; rest **[PLAUSIBLE INTERPRETATION]** |
| 13F | Managers ≥ $100M in 13(f) securities; quarterly, due 45 days after quarter-end; long positions only, no shorts; confidential treatment possible | Stale by up to 45+ days; no shorts, so a "hedge fund bought" headline can be one leg of a hedge | **[VERIFIED FACT]** ([SEC 13F FAQ](https://www.sec.gov/divisions/investment/13ffaq)) |

- **Q6:** Mainly sentiment for 13F. 13D can be fundamental (a change-of-control path).
- **Q7:** 13F headlines are old news. A 13D filer may sell later.
- **Q8:** Late-evening 13D filings (cut-off 10:00 p.m. ET / 9:00 p.m. CT) can create pre-market gaps. **[PLAUSIBLE INTERPRETATION]**

### 5.6 Form 144

- **Q1:** An affiliate's notice of *proposed* sale above 5,000 shares or $50,000 in 3 months. The filer must have a bona fide intent to sell within a reasonable time. **[VERIFIED FACT]** ([investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/form-144))
- **Q2:** Forewarns supply.
- **Q3:** Size vs ADTV; who files; the paired Form 4 later shows what was actually sold.
- **Q5/Q6:** Mildly bearish supply signal; flow only.
- **Q7:** The sale may be small or spread out.
- **Q8:** Useful for checking whether an insider is likely selling into a spike.

---

## 6. Biotech: clinical trials and FDA

### 6.1 Clinical trial phases and readouts

**Q1 — How it works**
- Phase 1 tests safety and dosing. Phase 2 tests preliminary efficacy and dose. Phase 3 is confirmatory efficacy and safety to support approval. **[ESTABLISHED THEORY]** (standard drug-development framework; FDA page not fetched this session)
- Companies announce "topline" results by press release (often 8-K 8.01 or 7.01), then present full data at medical meetings.
- ClinicalTrials.gov results are generally due no later than 1 year after the trial's primary completion date, with delayed-submission certifications available for unapproved products. **[VERIFIED FACT]** ([42 CFR 11.44](https://www.law.cornell.edu/cfr/text/42/11.44))

**Q2 — Why it moves price**
- For single-asset biotechs, trial outcomes are binary to the company's value. **[ESTABLISHED THEORY]**

**Q3 — Details that decide significance**
- Primary endpoint met or missed; pre-specified vs post-hoc analysis
- Effect size vs placebo and vs standard of care; clinical meaningfulness
- p-values
- Safety signals (deaths, serious adverse events)
- Dropout rates
- Phase (Phase 1 "positive" data are weak evidence)
- Sample size
- Whether the company had to raise right after

**Q4 — Primary source**
- 8-K exhibit / press release, then the ClinicalTrials.gov record. Compare the registered primary endpoint with what the press release emphasises.

**Q5 — Bull vs bear reads**
- Bullish: a clean pre-specified primary endpoint hit with a clinically meaningful effect.
- Bearish: "positive trend", "numerical improvement", a subgroup win after a primary miss.

**Q6 — What it changes**
- Fundamentals (asset value), and usually immediately financing (flow).

**Q7 — Why the initial reaction fails**
- Headline says "met primary endpoint", but the effect is small or there is a safety issue in the tables.
- An offering follows within hours.

**Q8 — Trader considerations**
- The "data → offering" sequence is common enough that the absence of an effective shelf is a relevant detail. **[PLAUSIBLE INTERPRETATION]**
- Read the endpoint table before trusting the first candle.

### 6.2 PDUFA dates

**Q1 — How it works**
- Under PDUFA VII, FDA's goals are to act on 90% of submissions within these windows ([PDUFA VII commitment letter](https://fda.gov/media/151712/download)) **[VERIFIED FACT]**:

| Submission | Goal |
|---|---|
| Standard NME NDAs/original BLAs | 10 months of the 60-day filing date |
| Priority NME NDAs/original BLAs | 6 months of the 60-day filing date |
| Non-NME standard / priority | 10 / 6 months of receipt |
| Class 1 resubmissions | 2 months |
| Class 2 resubmissions | 6 months |

- A major amendment can extend the goal date by 3 months, once per review cycle.
- The "PDUFA date" is the goal date the company discloses. FDA does not publish a calendar of company-specific goal dates. **[UNVERIFIED]** (no FDA calendar found; dates come from company disclosures)

**Q2 — Why it moves price**
- Approval vs complete response letter (CRL) is binary for revenue timing.

**Q3 — Details that decide significance**
- AdCom outcome (if any)
- Label breadth
- Boxed warning
- Review extension (a 3-month extension signals a major amendment)
- Manufacturing/inspection issues
- Commercial readiness and cash

**Q4 — Primary source**
- Company 8-K/PR for the date. FDA approval letters and labels are on FDA databases (Drugs@FDA; not fetched this session).
- CRLs: openFDA (§6.4).

**Q5 — Bull vs bear reads**
- Bullish: approval with a broad label.
- Bearish: CRL; approval with a narrow label or a REMS (risk-management programme).

**Q6 — What it changes**
- Fundamentals.

**Q7 — Why the initial reaction fails**
- "Sell the news" after a pre-date run-up.
- Label narrower than hoped.
- An offering follows.

**Q8 — Trader considerations**
- FDA can act before the goal date. A decision can drop outside market hours, so the gap risk is overnight. **[PLAUSIBLE INTERPRETATION]**

### 6.3 Advisory committees (AdComs)

- **Q1:** Outside experts review an application in a public meeting. Recommendations are **nonbinding**; FDA "generally follows" them. **[VERIFIED FACT]** ([FDA consumer update](https://www.fda.gov/consumers/consumer-updates/advisory-committees-give-fda-critical-advice-and-public-voice))
- **Q2:** The vote is a preview of the decision.
- **Q3:**
  - FDA briefing documents, usually posted before the meeting. Their tone is often read as a tell (community belief).
  - The voting question wording.
  - Vote split.
- **Q4:** [FDA Advisory Committee Calendar](https://www.Fda.gov/advisory-committees/advisory-committee-calendar).
- **Q5:** A positive vote on the efficacy question is bullish. Negative or split votes are bearish.
- **Q6:** Information.
- **Q7:** FDA can decide against the vote.
- **Q8:** The stock is usually halted during the meeting. Reopen dynamics are a halt-resumption problem (§11). **[UNVERIFIED]** (no exchange source read on routine AdCom halts)

### 6.4 Complete Response Letters (CRLs)

**Q1 — How it works**
- FDA sends a CRL when it cannot approve an application in its current form. **[VERIFIED FACT]**
- On July 10, 2025, FDA published more than 200 CRLs (2020–2024 applications later approved) on openFDA ([FDA](https://www.fda.gov/news-events/press-announcements/fda-embraces-radical-transparency-publishing-complete-response-letters)). **[VERIFIED FACT]**
- On September 4, 2025, FDA said it would publish newly issued CRLs promptly after sending them, including for pending applications ([Holland & Knight summary](https://www.hklaw.com/en/insights/publications/2025/09/fda-announces-prompt-disclosure-of-complete-response-letters)). **[VERIFIED FACT]** (secondary legal summary of the FDA announcement)
- FDA cited a 2015 internal analysis: sponsor statements left out 85% of FDA's safety and efficacy concerns, and omitted FDA requests for new trials about 40% of the time. **[VERIFIED FACT]** (FDA's own statement)

**Q2 — Why it moves price**
- Delay of revenue; possible need for a new trial (years plus financing).

**Q3 — Details that decide significance**
- Is a new clinical trial requested? Or only manufacturing/CMC or labelling fixes?
- Class 1 vs Class 2 resubmission path (2 vs 6 months).

**Q4 — Primary source**
- **Compare the company's CRL press release with the FDA-published CRL text.** This is now possible and is the most important new primary-source check in biotech. **[PLAUSIBLE INTERPRETATION]**

**Q5 — Bull vs bear reads**
- Bullish(ish): a CMC-only CRL with a quick resubmission.
- Bearish: FDA requests a new adequate and well-controlled trial.

**Q6 — What it changes**
- Fundamentals.

**Q7 — Why the initial reaction fails**
- A bounce on management's "minor issues" framing can fail when FDA's letter text shows more.

**Q8 — Trader considerations**
- A second-leg move when the FDA text is released is a **[RESEARCH HYPOTHESIS]** worth tracking: company PR timestamp vs openFDA posting date.

---

## 7. Corporate events

### 7.1 Mergers and acquisitions: target, acquirer, deal spread and arbitrage

**Q1 — How it works**
- Acquirer offers cash, stock or a mix for the target. Item 1.01 definitive agreement; 2.01 at completion; 5.01 change in control. **[VERIFIED FACT]** (item titles)
- **Deal spread** = offer value − target price. It prices the risk of break and the time value until close. **[ESTABLISHED THEORY]**
- In stock deals, merger arbitrageurs buy the target and short the acquirer at the exchange ratio. **[ESTABLISHED THEORY]**

**Q2 — Why it moves price**
- Target re-prices toward offer value minus a risk discount.
- Acquirer moves on perceived overpayment, synergies, financing and arb short pressure.

**Q3 — Details that decide significance**
- Premium
- Consideration type
- Regulatory/antitrust risk
- Financing conditions
- Break fee
- Go-shop
- Shareholder vote
- Expected close date
- Possibility of a competing bid

**Q4 — Primary source**
- 8-K 1.01 with the merger agreement exhibit; later DEFM14A proxy or tender-offer documents (SC TO); 2.01 at close.

**Q5 — Bull vs bear reads**
- Target: a spread widening sharply = market sees break risk.
- Acquirer: a cash deal at a modest premium is often tolerated; a large stock deal is often punished (below).

**Q6 — What it changes**
- Fundamentals for the target (fixed price anchor). Fundamentals plus arb flow for the acquirer.

**Q7 — Why the initial reaction fails**
- Regulatory challenge, financing failure, or a topping bid (target jumps above offer).

**Q8 — Trader considerations**
- Once a cash deal is announced, the target is a low-volatility, spread-anchored instrument. Momentum logic stops applying. **[PLAUSIBLE INTERPRETATION]**
- "Rumoured target" spikes are covered in §12.

**Research**
- Andrade, Mitchell & Stafford (2001), *JEP* 15(2): 103–120 ([RePEc](https://ideas.repec.org/a/aea/jecper/v15y2001i2p103-120.html)) **[EMPIRICAL FINDING]**:
  - For 1973–1998, the combined announcement reaction was positive.
  - As tabulated in a course reading summarising the study ([PDF](https://maloney.people.clemson.edu/855/18.pdf)), 3-day (−1,+1) abnormal returns were about +16% for targets, −0.7% for acquirers and +1.8% combined.
  - Stock-financed acquirers did worse than cash (about −1.5% vs +0.4%, 3-day).
  - **[EMPIRICAL FINDING]** via a secondary tabulation; that compilation also mislabels the period in one table.
- Mitchell & Pulvino (2001), *JF* 56(6): 2135–2175 (4,750 mergers 1963–1998) ([RePEc](https://ideas.repec.org/a/bla/jfinan/v56y2001i6p2135-2175.html)) **[EMPIRICAL FINDING]**:
  - Risk-arbitrage returns are uncorrelated with the market in flat or rising markets but correlated in sharp declines, like selling index puts.
  - About 4% per year excess returns after costs.
- **Transfer:** deal spreads widen in market selloffs. This is a known short-put-like risk, relevant if Kevin ever trades a target. **[PLAUSIBLE INTERPRETATION]**

### 7.2 Contracts and partnerships

**Q1 — How it works**
- The company announces a customer contract, distribution deal, licence or partnership. Material ones are 8-K 1.01; many small-cap announcements are 8.01 or press-release only.

**Q2 — Why it moves price**
- Revenue expectations, validation by a known partner.

**Q3 — Details that decide significance**
- Is it a **definitive** agreement, or an MOU/LOI/"collaboration"?
- Dollar value and duration, and whether revenue is guaranteed or "up to".
- Counterparty identity: does the partner confirm it on its own site?
- Size vs company revenue.
- Whether an exhibit is filed.

**Q4 — Primary source**
- 8-K exhibit, the partner's own release. Absence of any confirmation from a big-name partner is information. **[PLAUSIBLE INTERPRETATION]**

**Q5 — Bull vs bear reads**
- Bullish: a definitive, valued, confirmed contract that is large relative to revenue.
- Bearish: a non-binding MOU with buzzwords and no dollar value.

**Q6 — What it changes**
- Sometimes fundamentals; often only sentiment in micro-caps.

**Q7 — Why the initial reaction fails**
- "Up to $X" never materialises; a dilution filing follows the spike.

**Q8 — Trader considerations**
- Buzzword PRs (AI, crypto treasury, defense) on low-float names are classic momentum fuel and classic offering setups. **[PLAUSIBLE INTERPRETATION]**
- Test: PR with no 1.01 exhibit vs with exhibit, and next-day performance. **[RESEARCH HYPOTHESIS]**

### 7.3 Product announcements

- **Q1:** Launches, demos, regulatory clearances for devices, keynote events.
- **Q2:** Future revenue expectations.
- **Q3:** Availability date, pricing, measurable specs vs rivals, whether this is first disclosure or a re-announcement.
- **Q4:** Company IR. For devices, FDA clearance databases (not fetched this session).
- **Q5:** Bullish if new, priced and shipping. Bearish if delayed or vapourware.
- **Q6:** Mostly sentiment until revenue shows up.
- **Q7:** Scheduled events are "sell the news" candidates (community belief, untested here).
- **Q8:** Scheduled product events are known in advance, so positioning builds into them. See D-003-05 on implied volatility into events.

---

## 8. Positioning events

### 8.1 Short interest data: cadence and limits

- **Cadence** (per FINRA Rule 4560) **[VERIFIED FACT]** ([FINRA data catalog](https://www.finra.org/finra-data/browse-catalog/equity-short-interest), [due dates](https://www.finra.org/filing-reporting/short-interest/short-interest-reporting-due-dates)):
  - Firms report positions twice a month: the mid-month and end-of-month settlement dates.
  - Due by 6:00 p.m. ET (5:00 p.m. CT) on the 2nd business day after the settlement date.
  - FINRA publishes on about the 7th business day after the settlement date. Example: the Nov 13, 2026 settlement is due Nov 17 and published Nov 24.
  - Coverage is all exchange-listed and OTC equities.
- **Implications:**
  - Published short interest is a snapshot as of a settlement date, at least about a week old when you see it.
  - In a fast squeeze the number you see may describe a position that no longer exists. **[ESTABLISHED THEORY]** (follows from the lag)
- **Days to cover** = short interest ÷ average daily volume. It is a common vendor metric; FINRA's catalog page does not define it. **[MODEL ASSUMPTION]** (vendor definitions vary in volume window)
- **Short interest % of float** depends on the vendor's float estimate. Vendors differ on what counts as restricted or affiliate stock. **[MODEL ASSUMPTION]**

### 8.2 Borrow fees and availability

- **Q1:** Shorts must borrow shares. Reg SHO requires a "locate" (reasonable grounds that shares can be borrowed) before a short sale, except for bona fide market makers. **[VERIFIED FACT]** ([SEC Key Points on Reg SHO](https://sec.gov/investor/pubs/regsho.htm))
- **Q2:** High fees and "hard to borrow" status mean shorts are costly to keep and hard to add, so selling pressure from new shorts is limited. **[ESTABLISHED THEORY]**
- **Q3:** Fee level and change, and shares available. These come from broker or vendor feeds; there is no official public source. **[UNVERIFIED]** (no primary source; vendor data)
- **Q6:** Positioning/liquidity.
- **Q7:** Fees can collapse after a raise (new shares are lendable) or after a reverse split. **[PLAUSIBLE INTERPRETATION]**
- **Q8:** Borrow tightness is a fuel gauge, not a direction signal.

### 8.3 Short squeezes

**Q1 — How it works**
- Rising price → short losses and margin calls → forced buy-to-cover → more rise. Options dealers can add a gamma feedback loop (D-003-05). **[ESTABLISHED THEORY]**

**Q2 — Why it moves price**
- Forced, price-insensitive buying.

**Q3 — Details that decide significance**
- Short interest vs float (stale, §8.1)
- Borrow cost
- Catalyst credibility
- Float size
- Options open interest
- Dilution capacity (the company is the natural seller into a squeeze)

**Q4 — Primary source**
- FINRA short interest, exchange threshold lists (§8.5), daily short-sale volume files (these count short-*marked* sales, not positions; often misread).
- Daily short volume file semantics are not verified in this file. **[UNVERIFIED]** here; D-003-03 §1.6 verifies them from FINRA (short-marked sales, mostly market-making; not positions).

**Q5 — Bull vs bear reads**
- Bullish while covering lasts.
- The end is often abrupt when covering is done or the company sells stock.

**Q6 — What it changes**
- Positioning/liquidity, not fundamentals.

**Q7 — Why the initial reaction fails**
- The shorts had already covered (stale data).
- The company raises capital into the squeeze.
- Retail longs take profits.

**Q8 — Trader considerations**
- A squeeze thesis needs a mechanism you can observe: rising price on heavy volume, borrow tightening, an SSR trigger irrelevant on the way up.
- "High short interest" alone is not a catalyst. **[PLAUSIBLE INTERPRETATION]**
- How much of the January 2021 meme-stock moves was short covering was not verified in this file. D-003-03 §5.2 and D-003-08 C06 cite the SEC staff report: short covering was "a small fraction of overall buy volume" (quoted in D-003-03) and no gamma squeeze was found (both files) **[EMPIRICAL FINDING]** (via those files).

### 8.4 SSR: Rule 201 (short-sale price test)

- **Trigger** ([SEC staff FAQ](https://www.sec.gov/divisions/marketreg/rule201faq.htm)) **[VERIFIED FACT]**:
  - A ≥10% decline from the prior day's close, determined by the listing market on regular-hours trades.
  - Short sales at or below the current national best bid cannot be executed or displayed.
  - Lasts for the rest of that day and the following trading day.
  - Can re-trigger if the stock falls another 10% while restricted.
- **Purpose** (per SEC): keep short selling from pushing down an already sharply falling price and let long sellers sell first ([SEC Reg SHO key points](https://sec.gov/investor/pubs/regsho.htm)). **[VERIFIED FACT]**
- **Trader relevance:**
  - On SSR days, shorts must offer above the bid, which can reduce hitting pressure. **[ESTABLISHED THEORY]**
  - Whether SSR days produce more intraday bounces in gappers-down is trading-community belief. **[RESEARCH HYPOTHESIS]**
  - SSR does not restrict selling by longs, offering buyers, or the company's ATM. **[ESTABLISHED THEORY]** (ATM sales are not short sales)

### 8.5 Reg SHO threshold list

- **Definition** ([investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/threshold-securities); [SEC Reg SHO](https://sec.gov/investor/pubs/regsho.htm)) **[VERIFIED FACT]**:
  - A reporting issuer's equity with aggregate fails-to-deliver of ≥10,000 shares and ≥0.5% of shares outstanding for 5 consecutive settlement days.
  - Lists are disseminated by SROs (Nasdaq, NYSE-group, FINRA for OTC, etc.).
  - Fails in threshold securities persisting 13 consecutive settlement days must be closed out by immediate purchase (Rule 203(b)(3)).
  - Rule 204 generally requires short-sale fails to be closed by market open on the settlement day after the settlement date.
- **SEC caution:** inclusion on the list does not by itself indicate abusive naked short selling or issuer wrongdoing. **[VERIFIED FACT]**
- **Trader relevance:**
  - The 13-day forced-buy rule creates a theoretical mechanical buyer. Social media often overstates it.
  - Whether threshold-list inclusion predicts returns is a **[RESEARCH HYPOTHESIS]**.

---

## 9. Regulatory investigations, Wells notices and accounting red flags

**Q1 — How it works**
- SEC, DOJ, FTC, FDA or state actions.
- A **Wells notice** is the SEC staff telling a party it intends to recommend enforcement, inviting a response. Companies may disclose one in a 10-Q/10-K or 8-K (often 8.01). There is no dedicated 8-K item. **[UNVERIFIED]** (process description not re-fetched from the SEC Enforcement Manual this session)
- Related high-severity filings: 8-K 4.02 non-reliance (restatement), 4.01 auditor change, 1.05 cyber incident. **[VERIFIED FACT]** (item titles)

**Q2 — Why it moves price**
- Fines, business restrictions, management credibility, restatements and litigation.

**Q3 — Details that decide significance**
- Agency
- Stage: inquiry → subpoena → Wells → action → settlement
- Whether revenue recognition or fraud is alleged
- Management departures (5.02) at the same time
- Auditor resignation

**Q4 — Primary source**
- Company filings (legal proceedings sections), SEC litigation releases and administrative proceedings, court dockets.
- Short-seller reports are allegations, not sources (§12).

**Q5 — Bull vs bear reads**
- Bullish: a settlement that removes uncertainty (sometimes rallies).
- Bearish: 4.02 plus auditor resignation.

**Q6 — What it changes**
- Fundamentals (risk/cash) and credibility.

**Q7 — Why the initial reaction fails**
- Early-stage inquiries often close quietly. Settlements are often smaller than feared.

**Q8 — Trader considerations**
- 4.02 is among the few filings that warrant avoiding the long side outright until the numbers are restated. **[PLAUSIBLE INTERPRETATION]**

---

## 10. Distress: going concern, bankruptcy, delisting

### 10.1 Going-concern warnings

- **Q1:** Management and/or auditors disclose "substantial doubt" about the company's ability to continue as a going concern (assessment horizon about one year). **[UNVERIFIED]** (accounting-standard wording not re-checked)
- **Q2:** It signals imminent financing (dilution) or restructuring.
- **Q3:** Cash vs burn; covenant breaches; whether a raise has already happened.
- **Q4:** 10-K/10-Q liquidity note; auditor's report in the 10-K.
- **Q5:** Bearish. Removal of the language after a raise is mildly positive.
- **Q6:** Fundamentals plus flow (raise coming).
- **Q7:** A squeeze can occur on going-concern names because shorts crowd them.
- **Q8:** Going concern + effective shelf + spike = the textbook offering setup. **[PLAUSIBLE INTERPRETATION]**

### 10.2 Bankruptcy and restructuring (Chapter 11 / Chapter 7)

**Q1 — How it works**
- Chapter 11 is reorganisation (the company keeps operating; a plan restructures claims).
- Chapter 7 is liquidation.
- Claims are paid by priority (secured → unsecured → preferred → common). Common equity is last and is often cancelled in Chapter 11 plans. **[ESTABLISHED THEORY]** (absolute priority ordering)
- How often equity recovers anything was not verified this session. **[UNVERIFIED]**
- 8-K Item 1.03. **[VERIFIED FACT]**

**Q2 — Why it moves price**
- Equity value is the residual after debts. In bankruptcy that residual is usually small.

**Q3 — Details that decide significance**
- Plan treatment of existing equity (read the disclosure statement)
- DIP financing
- Asset sale (Section 363) vs reorganisation
- Whether a stalking-horse bid covers the debt

**Q4 — Primary source**
- 8-K 1.03, bankruptcy court docket (claims agent website), plan and disclosure statement.

**Q5 — Bull vs bear reads**
- Bearish by default.
- Rare bullish cases: solvent debtors or bids above debt.

**Q6 — What it changes**
- Fundamentals (claim on value).

**Q7 — Why the initial reaction fails**
- Bankrupt-stock "meme" rallies happen. They are positioning events detached from plan recovery. **[PLAUSIBLE INTERPRETATION]**

**Q8 — Trader considerations**
- Don't trade a bankrupt stock's momentum without reading the plan's equity treatment. Exchanges typically delist; trading moves OTC. **[UNVERIFIED]** (exchange delisting procedure for bankrupt issuers not re-checked)

### 10.3 Listing notices, delisting and uplisting

**Q1 — How it works** (Nasdaq, per the SEC approval order [published Jan 23, 2025](https://www.govinfo.gov/content/pkg/FR-2025-01-23/html/2025-01621.htm)) **[VERIFIED FACT]**:
- A stock fails the $1.00 bid-price rule after 30 consecutive business days below $1.
- An automatic 180-day compliance period follows, and a second 180 days may be available if conditions are met.
- Compliance = ≥ $1.00 closing bid for 10 consecutive business days.
- No compliance period, and an immediate delisting determination, if reverse splits total ≥ 250:1 over 2 years.
- Since the January 17, 2025 approval:
  - A company that did any reverse split in the prior year gets no compliance period on a new bid-price failure.
  - A company still deficient after 360 days is suspended (trades OTC) during a Hearings Panel appeal.
- If a reverse split done to cure bid price breaks another listing rule, there is no separate compliance period for that rule.
- **$0.10 rule:** a closing bid ≤ $0.10 for 10 consecutive business days → Staff Delisting Determination, no compliance periods, and suspension during appeal. SEC approval order 34-104318 is dated December 5, 2025 ([approval](https://listingcenter.nasdaq.com/assets/rulebook/nasdaq/filings/SR-NASDAQ-2025-065_Approval.pdf); [proposal notice](https://www.govinfo.gov/content/pkg/FR-2025-09-08/html/2025-17106.htm)). **[VERIFIED FACT]**
- Disclosure: 8-K Item 3.01 within 4 business days. Nasdaq halt code H4 = non-compliance with listing requirements. **[VERIFIED FACT]**
- NYSE/NYSE American rules differ and were not reviewed. **[UNVERIFIED]**

**Q2 — Why it moves price**
- Delisting reduces liquidity and the institutional holder base. The compliance clock forces reverse splits or raises.

**Q3 — Details that decide significance**
- Which deficiency (bid price vs equity vs market value vs filing delinquency)
- Days left on the clock
- Prior reverse splits (now punitive)

**Q4 — Primary source**
- 8-K 3.01, Nasdaq/NYSE notices, DEF 14A for split proposals.

**Q5 — Bull vs bear reads**
- Bearish mostly.
- **Uplisting** (OTC → Nasdaq/NYSE American) is usually paired with an underwritten offering. The new listing widens the buyer base, but the deal adds supply. **[PLAUSIBLE INTERPRETATION]**

**Q6 — What it changes**
- Liquidity and flow.

**Q7 — Why the initial reaction fails**
- A "regained compliance" PR is often followed by more dilution.

**Q8 — Trader considerations**
- Names near the 360-day or $0.10 cliffs carry suspension risk. A suspended stock moving OTC can gap massively. **[PLAUSIBLE INTERPRETATION]**

---

## 11. Trading halts and resumptions

### 11.1 LULD pauses (volatility halts)

Per [investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility) and the [Cboe LULD FAQ](https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-limit-updown-faq/general-questions). **[VERIFIED FACT]**

**Bands**

| Prior close | Tier 1 (S&P 500, Russell 1000, select ETPs) | Tier 2 (other NMS stocks, excluding rights and warrants) |
|---|---|---|
| > $3.00 | 5% | 10% |
| $0.75–$3.00 | 20% | 20% |
| < $0.75 | Lesser of $0.15 or 75% | Lesser of $0.15 or 75% |

**Rules**
- Bands sit around a reference price = the arithmetic mean of eligible trades over the prior 5 minutes. The reference updates only on ≥1% change.
- **Limit state:** the quote reaches a band. If not resolved within 15 seconds → 5-minute trading pause. Reopening is by auction on the primary listing exchange.
- **Last 25 minutes** (3:35–4:00 p.m. ET = 2:35–3:00 p.m. CT): bands double for Tier 1 and for Tier 2 stocks priced at or below $3.00.
- Treatment of the open was not confirmed from a current source. **[UNVERIFIED]**
- Nasdaq code **LUDP** = volatility trading pause; **LUDS** = straddle-condition pause; **M** = volatility pause for an exchange-listed issue. **[VERIFIED FACT]** ([Nasdaq halt codes](https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes))

**Causal chain on a small-cap spike** **[ESTABLISHED THEORY]** (band arithmetic) + **[PLAUSIBLE INTERPRETATION]** (behaviour):
```
Fast up-move → ask pinned at upper band 15s → pause (5 min)
→ orders queue on one side → reopening auction prints → new reference price → new bands
→ if imbalance persists, the next band is hit → serial halts ("halt-up ladder")
```
- During a pause, nobody can trade, but quotes and orders accumulate. The reopening print reveals the true imbalance.
- Whether reopen-above-halt-price continues or fades is a **[RESEARCH HYPOTHESIS]**. Nasdaq's halt-cross imbalance data, if available on Kevin's platforms, is the observable.

### 11.2 News and regulatory halts

| Code (Nasdaq) | Meaning | Trader read |
|---|---|---|
| T1 | Halt — news pending | The company asked for or the exchange imposed a halt ahead of material news. Direction unknown. |
| T2 | Halt — news released | News is disseminating |
| T12 | Halt — additional information requested by Nasdaq | Exchange wants answers, e.g. on unusual activity. Often bearish for promoted names. **[PLAUSIBLE INTERPRETATION]** |
| H4 | Non-compliance with listing requirements | Listing problem |
| H9 | Not current in filings | Delinquent filer |
| H10 | SEC trading suspension | Serious. SEC suspensions can last up to 10 trading days **[UNVERIFIED]** (statutory limit not re-checked) |
| H11 | Regulatory concern, with another market | Regulatory |
| T3 | News out / resolved — shows quote-entry time then trade-resumption time | Resumption timing |
| IPO1 / IPOQ / IPOE | IPO not yet trading / released for quotation / positioning window extension | IPO open process |
| MWC0–3 | Market-wide circuit breaker | Index level (below) |

Codes **[VERIFIED FACT]** from [Nasdaq Trader](https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes). NYSE uses its own halt-reason conventions, not reviewed here. **[UNVERIFIED]**

**Resumption mechanics**
- A T3 notice publishes a quote-entry time before the trade-resumption time. That quote-only window is where the reopening price is discovered. **[VERIFIED FACT]**
- How long it lasts by rule was not checked. **[UNVERIFIED]**

**Q1–Q8 condensed for halts**
- **Q2/Q6:** A halt is a liquidity event. It concentrates orders and creates a discontinuous print.
- **Q3:** Halt type (volatility vs news vs regulatory), how many consecutive halts, size of the imbalance at reopen.
- **Q7:** Reopen spikes fail when the news is weaker than the halt anticipation, or an offering prices during or after the news.
- **Q8:** Position sizing must assume you cannot exit during a pause and the reopen can gap through your stop. **[ESTABLISHED THEORY]** (no trading during a pause)

### 11.3 Market-wide circuit breakers (index level; cross-reference)

- S&P 500 declines of 7% / 13% from the prior close halt all trading for 15 minutes if triggered before 3:25 p.m. ET (2:25 p.m. CT). A 20% decline halts trading for the day. ([investor.gov](https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility)) **[VERIFIED FACT]**
- This is an index-level mechanism. See D-003-06 for intraday treatment.

---

## 12. Rumors and unconfirmed reports

**Q1 — How it works**
- Media reports citing "people familiar", social-media claims, short-seller reports, "takeover interest" stories.
- Companies often decline to comment on rumours.
- Exchanges can halt for information (T12) when trading is unusual. **[VERIFIED FACT]** (T12 definition)
- Reg FD governs selective disclosure: material information shared selectively must be made public (Item 7.01/8.01). **[VERIFIED FACT]** (investor.gov 8-K bulletin)

**Q2 — Why it moves price**
- Probability-weighted value of the rumoured event, plus attention flow.

**Q3 — Details that decide significance**
- Source quality (named outlet with a track record vs anonymous post)
- Specificity (price, advisers, timeline)
- Company response (denial vs "no comment")
- Whether the price moved *before* the report (leak) vs after

**Q4 — Primary source**
- None until the company files. The confirmation test is an 8-K or company PR.
- Treat all rumour data as **[UNVERIFIED]** by definition.

**Q5 — Bull vs bear reads**
- Bullish: a specific, reputable report with no denial.
- Bearish: a denial, or a short report with verifiable document citations (check them).

**Q6 — What it changes**
- Sentiment/positioning until confirmed.

**Q7 — Why the initial reaction fails**
- Denial; no follow-up; the rumoured buyer comments negatively.

**Q8 — Trader considerations**
- Size rumour trades as if the rumour is false and the move reverses. The asymmetry is built into the evidence quality, not proven by a study here. **[PLAUSIBLE INTERPRETATION]**
- Research on merger-rumour accuracy and reversal (e.g. Ahern & Sosyura's work on rumours) was not verified this session. See gaps.

---

## 13. Additional catalysts not in the brief's list

### 13.1 Index inclusion and deletion

- **Q1:** Index providers add or remove stocks. Index funds must trade at the effective date's close.
- **Q2:** Mechanical demand/supply concentrated at one closing auction (flow). **[ESTABLISHED THEORY]**
- **Q3:** Index (S&P 500 vs Russell reconstitution), passive ownership share, float adjustment, announcement-to-effective gap.
- **Q4:** Index provider press releases.
- **Q6:** Flow, not fundamentals.
- **Q7:** Front-running by arbitrageurs means the price effect can happen before the effective date and partially reverse after. **[PLAUSIBLE INTERPRETATION]** (no study verified here)
- **Q8:** The flow is executed in the closing auction. Mechanics are in **D-003-06**.

### 13.2 Spin-offs

- **Q1:** Parent distributes subsidiary shares to holders. There is usually a registration statement for the new entity (typically Form 10) and "when-issued" trading before the distribution. **[UNVERIFIED]** (form type and when-issued mechanics not re-checked)
- **Q2:** Value unlocking (information), plus forced selling by holders whose mandates exclude the spun-off entity (flow). **[PLAUSIBLE INTERPRETATION]**
- **Q3:** Leverage loaded onto the spun-off company, index eligibility, management incentives.
- **Q7:** Early weakness from forced selling can reverse.
- **Q8:** Mostly a multi-week dynamic. Academic studies on spin-off long-run returns (e.g. Cusatis, Miles & Woolridge 1993) were not verified this session.

### 13.3 Dividend changes

- **Q1:** Initiations, increases, cuts and suspensions; special dividends.
- **Q2:** Signal about management's confidence in cash flow. **[ESTABLISHED THEORY]** (signalling)
- **Q3:** Change size; payout ratio; cut vs suspension; funding source.
- **Q4:** Company PR / 8-K; ex-date and record-date mechanics (since the T+1 settlement change, ex-date generally equals record date). **[UNVERIFIED]** (not re-checked)
- **Q6:** Information.
- **Q7:** A dividend cut can rally if it was expected and preserves cash.
- **Q8:** Ex-dividend price drops are mechanical. Don't read them as selling.
- The Desai & Jain finding that split returns relate to dividend increases is noted in §4.7. Dividend-initiation studies (e.g. Michaely, Thaler & Womack 1995) were not verified this session.

### 13.4 IPOs and lock-up expiries

**Q1 — How it works**
- The IPO prices off an S-1 (final prospectus typically a 424B4) and opens via an exchange IPO cross. Nasdaq codes: IPO1 → IPOQ → open. **[VERIFIED FACT]** (codes)
- Insiders are typically locked up for 180 days. ([Field & Hanka 2001](https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html)) **[EMPIRICAL FINDING]**

**Q2 — Why it moves price**
- IPO: price discovery with a small float.
- Lock-up: new supply eligible to sell.

**Q3 — Details that decide significance**
- Float size
- Lock-up date and any early-release provisions
- VC/PE ownership share
- Recent price vs IPO price (insiders in profit sell more readily; community belief)

**Q4 — Primary source**
- S-1/424B4 "Shares eligible for future sale" and "Underwriting/lock-up" sections.

**Q5 — Bull vs bear reads**
- Bearish into lock-up.
- A smaller-than-expected reaction can mark relief.

**Q6 — What it changes**
- Flow/liquidity.

**Q7 — Why the initial reaction fails**
- IPO day-1 pops on tiny floats fade as allocation holders sell. Lock-up effects are often anticipated.

**Q8 — Trader considerations**
- The lock-up date is a known calendar event for low-float recent IPOs.

**Research: Field & Hanka (2001), *JF* 56(2): 471–500** (1,948 IPO lock-ups) **[EMPIRICAL FINDING]**:
- Trading volume rises permanently by about 40% at expiry.
- There is a statistically significant 3-day abnormal return of about −1.5%.
- Effects are much larger for venture-backed firms, whose VCs sell more aggressively.

---

## 14. Fundamentals vs flow vs liquidity: summary map

| Catalyst | Fundamentals | Flow (share supply/demand) | Sentiment/positioning/liquidity |
|---|---|---|---|
| Earnings/guidance | High | Low | Medium (crowding) |
| Analyst actions | Low–medium | Medium | High |
| Shelf filing | None until used | Potential | Low |
| Offering / ATM / warrants / converts | Runway ↑, per-share value ↓ | High | Medium |
| Buyback | Low–medium | Medium | Medium (signal) |
| Reverse split | None directly | Enables raises | High (float optics) |
| Form 4 purchase | Information | Low | Medium |
| 13D | Possible (control) | Medium | Medium |
| 13F | None (stale) | None | Low |
| Trial data / PDUFA / CRL | High | High (raise often follows) | High |
| M&A (target) | High (anchor) | Arb flow | Low after announcement |
| Contracts/PR | Varies (often low in micro-caps) | Often followed by raise | High |
| Short squeeze / SSR / threshold list | None | Forced covering | Very high |
| Investigations / 4.02 | High | Medium | High |
| Going concern / bankruptcy / delisting | High | High | High |
| Halts | None | Concentrated orders | Very high |
| Rumours | Unknown | Low | Very high |
| Index add/delete, lock-up, spin-off | None–low | High | Medium |

All cells **[PLAUSIBLE INTERPRETATION]**: an organising map, not measured.

---

## 15. How an initial reaction fails

| Catalyst | Typical initial read | Failure mechanism | What to check (observable) | Label |
|---|---|---|---|---|
| Earnings beat | Gap up | Guide weak in call; beat from tax/buyback; pre-print run-up priced it | Guidance table, call Q&A, gross margin | **[PLAUSIBLE INTERPRETATION]** |
| Earnings miss | Gap down | "Less bad than feared"; guide steady; shorts cover | Pre-print drawdown, guide vs consensus | **[PLAUSIBLE INTERPRETATION]** |
| Upgrade / PT raise | Gap up | No new information; PT chases price; sector weak | Note rationale; sector ETF | **[PLAUSIBLE INTERPRETATION]** (buy-rec drift modest per Womack) |
| Downgrade | Gap down | Valuation-only call on a strong-momentum name | Rationale type | **[PLAUSIBLE INTERPRETATION]** |
| Small-cap contract/AI PR | Spike, LULD halts | No definitive agreement; offering or ATM sells into spike | 8-K exhibit? Shelf effective? 424B5 next day? | **[PLAUSIBLE INTERPRETATION]** |
| Offering priced | Drop to deal price | Squeeze through deal price if short-horizon buyers hold | Reclaim of deal price on volume | **[RESEARCH HYPOTHESIS]** |
| Buyback announced | Up | Authorisation never executed; ATM or stock comp offsets | Item 703 table in next 10-Q | **[PLAUSIBLE INTERPRETATION]** |
| Reverse split | Low-float spike | Raise follows; warrant resets | 424B5/S-1 filings after split | **[RESEARCH HYPOTHESIS]** |
| Insider buy PR | Pop | Small purchase; market reaction historically small (Lakonishok & Lee) | Form 4 size vs holdings | **[EMPIRICAL FINDING]** (small reaction) |
| 13F "fund bought" | Pop | Data 45+ days old; may be a hedge leg (no shorts on 13F) | Filing period date | **[VERIFIED FACT]** (lag, no shorts) |
| Trial "met primary endpoint" | Spike | Small effect size; safety signal; offering | Endpoint table, ClinicalTrials.gov | **[PLAUSIBLE INTERPRETATION]** |
| CRL with "minor" PR spin | Bounce | FDA's published CRL shows bigger issues | openFDA CRL text vs PR | **[PLAUSIBLE INTERPRETATION]** (FDA's own 2015 analysis found omissions) |
| PDUFA approval | Up | Pre-date run-up; narrow label; raise | Label, financing filings | **[PLAUSIBLE INTERPRETATION]** |
| M&A (target) | Jump to near offer | Regulatory/financing break; spread widens in selloff | Merger agreement conditions; market tape | **[EMPIRICAL FINDING]** (arb risk in downturns, Mitchell & Pulvino) |
| Squeeze on high SI | Vertical | Shorts already covered (stale FINRA data); company sells | SI settlement date; shelf/ATM | **[ESTABLISHED THEORY]** (data lag) |
| SSR-day gap down | Expect bounce | Long liquidation and company/offering buyers selling are unaffected by SSR | Tape, filings | **[ESTABLISHED THEORY]** (SSR scope) |
| Halt-up reopen | Gap higher | Imbalance smaller than feared; news weak; offering | Reopen print vs halt price; news text | **[RESEARCH HYPOTHESIS]** |
| Rumour | Spike | Denial; no follow-up | Company statement, 8-K | **[PLAUSIBLE INTERPRETATION]** |
| Lock-up expiry | Drop into date | Already anticipated; insiders don't sell | Volume at expiry | **[EMPIRICAL FINDING]** (avg −1.5% 3-day, Field & Hanka) |
| "Regained compliance" | Pop | More dilution follows | Shelf/ATM status | **[PLAUSIBLE INTERPRETATION]** |

---

## 16. Practical catalyst evaluation checklist (no scores)

Work top to bottom. Each line is a yes/no or a fact to write down. No numbers are assigned. Weighting is your judgment, logged for later review. A structured template version for AI use is in D-003-09.

**A. Identify**
- [ ] What exactly happened, in one sentence, from the **primary source** (8-K item, 424B5, Form 4, FDA letter), not the headline?
- [ ] Timestamp of first public dissemination vs first price move. Did price move before the news (leak/rumour)?
- [ ] Is this new information, or a re-announcement or clarification?

**B. Source quality**
- [ ] Filing vs press release vs third-party report vs social post.
- [ ] Counterparty confirmation (partner release, FDA database, court docket)?
- [ ] For biotech: does the registered primary endpoint (ClinicalTrials.gov) match what the PR emphasises?

**C. Channel and surprise**
- [ ] Channel: information, flow or liquidity (§0.1)?
- [ ] What was priced in? (Pre-news run-up, consensus if any, scheduled event?)
- [ ] Does it change cash flows, share count, or only who is trapped?

**D. Supply side (dilution capacity)**
- [ ] Effective shelf? Amount? Baby-shelf capacity now (after the spike raises public float)?
- [ ] Active ATM and remaining capacity?
- [ ] Pending S-1/S-3 (raise coming once effective)?
- [ ] Warrants: count, strikes, resets, resale registered?
- [ ] Converts: fixed or variable price?
- [ ] Cash runway from the latest 10-Q; going-concern language?
- [ ] Recent Form 144s or insider sales; lock-up dates?

**E. Positioning**
- [ ] Short interest and its settlement date (how stale)?
- [ ] Borrow availability/fee (vendor)?
- [ ] SSR active today or tomorrow?
- [ ] Threshold list status?
- [ ] Options open interest near price (see D-003-05)?

**F. Liquidity and microstructure**
- [ ] Float (vendor estimate; note uncertainty)?
- [ ] Spread and depth now vs normal?
- [ ] Current LULD band and tier; distance to next band?
- [ ] Any halt history today; halt type?

**G. Context**
- [ ] Sector and index tape (D-003-04, D-003-06)?
- [ ] Scheduled macro events today (D-003-01)?
- [ ] Competing catalysts: same-day earnings of peers, index events?

**H. Plan and invalidation**
- [ ] What observable would prove the read wrong? (424B5 filed; deal price lost; denial; reopen below halt price.)
- [ ] Can I exit during a halt? (No: size for gap risk.)
- [ ] If expressing a bearish view via a single-stock inverse ETF, evaluate the ETF separately (D-003-07).

**I. Post-event review (for the research log)**
- [ ] Record: catalyst type, channel, shelf/ATM status, float, SI date, halt count, first-hour outcome, end-of-day outcome, next-day filings.
- [ ] Note which checklist item would have changed the decision.

---

## 17. Research hypotheses for Kevin to test

All **[RESEARCH HYPOTHESIS]**. Each is testable with EDGAR timestamps plus intraday bars from his own platforms. No result is claimed.

1. **Shelf-effective spikes:** among small-cap gappers ≥ X% on a PR, those with an effective S-3 and available capacity have a higher rate of a 424B5 or ATM supplement within 2 business days than those without.
2. **Deal-price magnet:** after an overnight offering, the first-hour interaction with the offering price (reclaim vs reject) is associated with the day's close relative to the open.
3. **Definitive vs non-binding:** PRs with an 8-K 1.01 exhibit hold their gains into day 2 more often than 8.01/PR-only announcements.
4. **Halt reopen continuation:** for LULD up-pauses, reopen prints above the pause price continue more often than they fade, conditional on float and time of day.
5. **SSR bounce:** gap-down names under SSR show different first-hour reversal frequency than matched non-SSR names.
6. **Warrant strikes:** prices near registered in-the-money warrant strikes show elevated rejection frequency vs random levels.
7. **CRL second leg:** biotech moves on the openFDA CRL publication date differ from moves on the company's PR date, when the FDA text reveals a requested new trial.
8. **Insider 10b5-1 filter:** Form 4 purchases without the 10b5-1 checkbox show different 5-day returns from those with it, as a modern test of the routine vs opportunistic split.
9. **Post-reverse-split dilution:** the time from reverse-split effectiveness to the next 424B5/S-1 is short relative to a matched sample.
10. **PEAD intraday analogue:** day-2 continuation after small-cap earnings gaps exists or not. Note that Martineau finds multi-week PEAD gone in large caps.

---

## Key takeaways

- Name the channel first: **information** (durable), **flow** (reverses when it ends) or **liquidity/positioning** (fragile). Most small-cap spikes are thin information plus liquidity, followed by flow against you.
- **The company is often the seller.** An effective shelf, ATM, warrants or variable-price converts turn every spike into a financing window. Under the baby-shelf rule a spike even raises the company's allowed raise size, because public float is priced within the prior 60 days. **[ESTABLISHED THEORY]**
- **Read the primary record in this order:** 8-K item numbers → exhibits → 424B5 cover and offering table → 10-Q liquidity and equity footnotes. Headlines omit the terms that matter.
- **Data lags are real:** short interest is published about 7 business days after the settlement date; 13F up to 45 days after quarter-end and never shows shorts; Form 4 within 2 business days; 424B5 up to 2 business days after pricing. **[VERIFIED FACT]**
- **Biotech changed in 2025:** FDA now publishes CRLs. Compare company spin with FDA's text. FDA's own analysis found sponsors omitted most of its concerns. **[VERIFIED FACT]**
- **Rule mechanics you can rely on:** SSR (≥10% drop → restrictions rest of day plus next day), LULD bands and 5-minute pauses, Nasdaq halt codes, the Nasdaq $1 bid rules tightened in 2025 plus the $0.10 rule approved Dec 2025. **[VERIFIED FACT]**
- **Research is old, cross-sectional and multi-week**: PEAD (now largely gone outside microcaps), analyst recommendation drift, SEO announcement declines, buyback drift, reverse-split underperformance, M&A target premiums, lock-up effects. Transfer to intraday momentum is a **[RESEARCH HYPOTHESIS]** in every case.
- Halts remove your exit. Size every catalyst trade for a reopen gap.

---

## Incomplete / research gaps

The session's web-search budget ran out partway through. The items below could not be verified and are not relied on above.

- **Short squeeze evidence:** the SEC staff report on early-2021 equity and options market conditions was not fetched for this file (it is read and cited in D-003-03 §5.2 and D-003-08 C06).
- **Convertible-arbitrage price pressure:** no empirical study (e.g. on issuance-day short hedging) was verified.
- **Merger-arb short pressure on acquirers in stock deals:** e.g. Mitchell, Pulvino & Stafford (2004); not verified.
- **ATM offering empirics:** e.g. studies of ATM announcement effects; not verified.
- **Rumour research:** e.g. Ahern & Sosyura on merger rumours; not verified.
- **Price target research:** e.g. Brav & Lehavy (2003); not verified.
- **Index inclusion, spin-offs, dividends:** e.g. Shleifer (1986), Cusatis, Miles & Woolridge (1993), Michaely, Thaler & Womack (1995); not verified, so no findings stated.
- **Biotech event-study literature** (AdCom/PDUFA returns): not searched.
- **Unconfirmed rule details:**
  - 10-Q/10-K deadlines and Form 12b-25 extensions
  - Going-concern standard wording
  - Wells process description
  - SEC trading-suspension length
  - Spin-off Form 10 / when-issued mechanics
  - Ex-date equals record date under T+1
  - LULD band treatment at the open
  - NYSE halt codes and NYSE listing rules
  - Halt quotation-period length
  - Whether I.B.6 cover-page disclosure is required by instruction text
  - Bankruptcy delisting procedure and equity recovery frequency
- **Bernard & Thomas (1989) magnitudes:** only the conclusion was verified; numerical results were not read.
- **Andrade, Mitchell & Stafford (2001) target/acquirer figures:** taken from a secondary course compilation's tabulation, not the original paper.
- **EDGAR full-text search features and filing-acceptance hours:** not re-verified.
- **Borrow fee data:** no official public source identified; vendor-only.

---

## Sources

All accessed 2026-11-29.

- https://www.law.cornell.edu/cfr/text/17/240.10b-18 — Rule 10b-18 text: manner, timing, price, volume conditions.
- https://www.sec.gov/divisions/marketreg/rule201faq.htm — SEC staff FAQ on Rule 201 trigger, duration, re-trigger.
- https://sec.gov/investor/pubs/regsho.htm — SEC Key Points About Reg SHO: locate, Rule 204, Rule 203(b)(3), threshold lists, naked shorting.
- https://www.investor.gov/introduction-investing/investing-basics/glossary/threshold-securities — Threshold security definition.
- https://www.sec.gov/files/s3f3-secg.htm — SEC small entity guide to S-3/F-3 eligibility (baby-shelf one-third rule).
- https://www.law.cornell.edu/cfr/text/17/230.415 — Rule 415 text (ATM definition, three-year limit).
- https://www.law.cornell.edu/cfr/text/17/230.424 — Rule 424(b) prospectus filing paragraphs and deadlines.
- https://www.finra.org/filing-reporting/short-interest/short-interest-reporting-due-dates — FINRA short interest schedule (2026–2027).
- https://www.finra.org/finra-data/browse-catalog/equity-short-interest — FINRA short interest data description, reporting/publication lag.
- https://m.nasdaqtrader.com/content/MarketRegulation/LULD_FAQ.pdf — Nasdaq LULD FAQ (older phase-in document; used only for reference-price/limit-state basics).
- https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-limit-updown-faq/general-questions — Cboe LULD FAQ: band percentages, pause, reference price.
- https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility — investor.gov on MWCB levels and LULD incl. last-25-minute doubling, warrant exclusion.
- https://nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes — Nasdaq halt and resumption codes.
- https://www.investor.gov/news-alerts/investor-bulletins/how-read-8-k — 8-K item list, 4-business-day deadline, Reg FD items.
- https://www.sec.gov:443/files/33-11216-fact-sheet.pdf — SEC cybersecurity disclosure rule fact sheet (Item 1.05).
- https://www.sec.gov:443/files/33-11253-fact-sheet.pdf — SEC beneficial ownership (13D/13G) amendments fact sheet.
- https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-insider-transactions-forms-3-4-5 — Forms 3/4/5, 2-business-day deadline, transaction codes.
- https://www.sec.gov:443/files/33-11138-fact-sheet.pdf — Rule 10b5-1 amendments fact sheet (cooling-off, Form 4 checkbox).
- https://www.investor.gov/introduction-investing/investing-basics/glossary/form-144 — Form 144 thresholds and EDGAR requirement.
- https://www.sec.gov/divisions/investment/13ffaq — SEC Form 13F FAQ (threshold, 45-day deadline, no shorts, confidential treatment).
- https://www.clearygottlieb.com/-/media/files/alert-memos-2022/20220606-alternative-capital-raising-for-public-companies-2022-ed.pdf — Cleary Gottlieb guide: ATMs, registered directs, PIPEs, overnight deals, Nasdaq 20% rule (first 100k characters read).
- https://www.fda.gov/news-events/press-announcements/fda-embraces-radical-transparency-publishing-complete-response-letters — FDA July 10, 2025 CRL publication announcement.
- https://www.hklaw.com/en/insights/publications/2025/09/fda-announces-prompt-disclosure-of-complete-response-letters — Holland & Knight summary of FDA Sept 4, 2025 prompt-CRL-publication announcement (secondary).
- https://open.fda.gov/apis/transparency/completeresponseletters — openFDA CRL dataset location (search result only).
- https://fda.gov/media/151712/download — PDUFA VII commitment letter: review goals (first 100k characters read).
- https://www.fda.gov/consumers/consumer-updates/advisory-committees-give-fda-critical-advice-and-public-voice — FDA: AdCom recommendations are nonbinding.
- https://www.Fda.gov/advisory-committees/advisory-committee-calendar — FDA advisory committee calendar (search result only).
- https://www.law.cornell.edu/cfr/text/42/11.44 — ClinicalTrials.gov results submission deadlines.
- https://www.govinfo.gov/content/pkg/FR-2025-01-23/html/2025-01621.htm — SEC approval of Nasdaq bid-price rule changes (Jan 2025).
- https://listingcenter.nasdaq.com/assets/RuleBook/Nasdaq/rules/Issuer_Alert_2025-001.pdf — Nasdaq reverse-split notification requirements.
- https://www.govinfo.gov/content/pkg/FR-2025-09-08/html/2025-17106.htm — Nasdaq $0.10 bid-price proposal notice.
- https://listingcenter.nasdaq.com/assets/rulebook/nasdaq/filings/SR-NASDAQ-2025-065_Approval.pdf — SEC approval order 34-104318 (Dec 5, 2025) for the $0.10 rule.
- https://ideas.repec.org:443/a/bla/joares/v27y1989ip1-36.html — Bernard & Thomas (1989) citation record.
- https://jkatz.caltech.edu/documents/28622/peads.pdf — Katz, McCubbins & McMullin (2018), characterises Bernard & Thomas conclusions.
- https://ideas.repec.org/a/now/jnlcfr/104.00000122.html — Martineau, "Rest in Peace PEAD", abstract.
- https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again — UCLA Anderson Review (Jan 2026) on Subrahmanyam's 2025 PEAD working paper (secondary).
- https://ideas.repec.org/a/bla/jfinan/v51y1996i1p137-67.html — Womack (1996) abstract.
- https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_231733398/Details — Asquith & Mullins (1986) abstract record.
- https://www.biz.uiowa.edu/faculty/elie/SEO%20JB.pdf — Heron & Lie (2004), SEO announcement-return literature summary.
- https://www.nber.org/papers/w3169.bib — Lucas & McDonald (1989/1990) abstract.
- https://ideas.repec.org/a/oup/rfinst/v14y2001i1p79-111.html — Lakonishok & Lee (2001) abstract.
- https://www.nber.org/papers/w16454 — Cohen, Malloy & Pomorski, "Decoding Inside Information".
- https://www.nber.org/papers/w4965 — Ikenberry, Lakonishok & Vermaelen buyback study.
- https://ideas.repec.org/a/ucp/jnlbus/v70y1997i3p409-33.html — Desai & Jain (1997) splits/reverse splits.
- https://ideas.repec.org/a/aea/jecper/v15y2001i2p103-120.html — Andrade, Mitchell & Stafford (2001) abstract.
- https://maloney.people.clemson.edu/855/18.pdf — course reading tabulating AMS (2001) target/acquirer announcement returns (secondary).
- https://ideas.repec.org/a/bla/jfinan/v56y2001i6p2135-2175.html — Mitchell & Pulvino (2001) risk arbitrage.
- https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html — Field & Hanka (2001) lock-up expirations.

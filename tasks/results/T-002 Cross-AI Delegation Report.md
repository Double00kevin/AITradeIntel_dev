# T-002 Cross-AI Delegation Report

Nov 29, 2026 · @Kevin Hillis

Claude Code delegated the CPI/NQ/ES question to both OpenAI Codex and xAI Grok Build through their official plugins, using existing subscription sign-ins and no API keys. Codex answered in 21 s; Grok answered in 1 m 56 s after a required CLI update.

## Results at a glance

Both official integrations worked end to end; neither used API billing.

| Item | OpenAI Codex | xAI Grok Build |
| --- | --- | --- |
| Official plugin | codex@openai-codex 1.0.6 | grok-build@xai-grok-build 0.2.1 |
| Delegation command | /codex:rescue (subagent codex:codex-rescue) | /grok-build:delegate (subagent grok-build:grok-delegate) |
| Integration worked | Yes | Yes, after CLI update |
| Agent actually executed | Yes, read-only, fresh thread | Yes, read-only (write=false), fresh thread |
| Model | gpt-5.6-sol (explicit override) | Not recorded in run log; CLI default is grok-4.7 |
| Authentication | ChatGPT login, confirmed by plugin check (authMethod chatgpt, verified) | grok.com account login ("You are logged in with grok.com") |
| Billing | ChatGPT subscription usage limits | grok.com subscription; exact plan not visible from CLI |
| API-key fallback | None: plugin reports provider null; OPENAI\_API\_KEY was not used | None: no XAI\_API\_KEY exists |
| Execution duration (job record) | 21 s | 1 m 56 s |
| Manual intervention | Model override only | User sign-in, then approved CLI update |

Claude Code itself ran on the claude.ai Max subscription (first-party, no Anthropic API key).

## Test 1 — Local readiness

At the start, all three CLIs were installed but neither official plugin was, and Grok was not signed in.

| Component | Version found | Installed at start | Authenticated at start | Auth method |
| --- | --- | --- | --- | --- |
| Claude Code | 2.1.296 | Yes | Yes | claude.ai account, Max plan, first-party |
| Codex CLI | 0.146.0 | Yes (npm global) | Yes | ChatGPT login ("Logged in using ChatGPT") |
| Grok Build CLI | 1.0.5 | Yes (\~/.grok/bin/grok.exe) | No ("You are not authenticated.") | grok.com login, completed by user mid-test |
| Codex plugin for Claude Code | — | No | — | Reuses Codex CLI login |
| Grok Build plugin for Claude Code | — | No | — | Reuses Grok CLI login |

Credential checks used status commands only: codex login status, grok models, claude auth status and the plugins' own setup checks. No token or auth file contents were read. Environment variables were checked for presence only: OPENAI\_API\_KEY is set at user level; CODEX\_API\_KEY, XAI\_API\_KEY, GROK\_API\_KEY and ANTHROPIC\_API\_KEY are not set.

The .codex-plugin and .grok-plugin folders found under synced plugins belong to other plugins (twilio-developer-kit, sp-global, postiz), not to these integrations.

## Test 2 — Delegation attempts

Five attempts ran on Nov 29, 2026 (times US Central); three succeeded. The same prompt went to every attempt: the CPI/NQ/ES question, prefixed with an instruction to answer from reasoning only, without editing files or running commands.

| # | Start | Route | Agent | Outcome | Duration |
| --- | --- | --- | --- | --- | --- |
| 1 | 15:09:57 | Direct CLI: codex exec, read-only sandbox, ephemeral, OPENAI\_API\_KEY removed from the child process | Codex, config default gpt-6.1-sol | Failed: HTTP 400 "The 'gpt-6.1-sol' model is not supported when using Codex with a ChatGPT account." | 7.7 s |
| 2 | 15:10:24 | Same as #1 plus -m gpt-5.6-sol | Codex gpt-5.6-sol | Succeeded. 17,678 input tokens (10,624 cached), 1,015 output (427 reasoning) | 26.2 s |
| 3 | 15:16:14 | Official plugin: /codex:rescue --fresh --model gpt-5.6-sol | Codex gpt-5.6-sol | Succeeded | 21 s |
| 4 | 15:16:16 | Official plugin: /grok-build:delegate --fresh | Grok CLI 1.0.5 | Failed: HTTP 426 "Your Grok CLI version (1.0.5) is outdated. Please update to version 1.0.13 or later" | 6 s |
| 5 | 15:18:02 | Same as #4, after grok update to 1.0.92 | Grok CLI 1.0.92 | Succeeded | 1 m 56 s |

Attempts 1–2 predate the plugin install and test raw CLI delegation, not the official integration. Attempts 3 and 4 ran in parallel. Durations for 3–5 come from each plugin's job record, not from the relaying subagent.

Resume handles: Codex plugin thread `codex resume 01a2292a-6e1e-7b51-abfa-0213a485c95f`; Grok thread `grok -r f5cbad63-681b-46c5-b631-05761056d21d`.

## How delegation flows

&#91;embedded content: delegation chain · Claude Code to each vendor, 5 layers\]

Each plugin is a thin wrapper: the subagent makes one call to a Node bridge, which drives the local CLI. The CLI's own sign-in decides billing, and xAI's server enforces a minimum CLI version, which is where attempt 4 failed.

## Codex original responses

Both Codex runs proposed the same three mechanisms: duration repricing, ES sector offsets, and NQ positioning. Text below is verbatim from each run's own output record. The "STATUS: UNVERIFIED" line likely comes from the rules in your \~/.codex/AGENTS.md.

### Attempt 3 — official plugin (/codex:rescue)

STATUS: UNVERIFIED

These are non-exclusive hypotheses; no market data beyond the stated moves is assumed.

1. **Hypothesis: Duration-sensitive growth repricing**
   - **Mechanism:** Hot core CPI raises expected policy rates and discount rates. NQ’s longer-duration growth stocks are more valuation-sensitive than the broader ES.
   - **Distinguishing evidence:** Rising real yields; high-multiple technology and semiconductor stocks underperforming lower-duration/value stocks; losses proportional to valuation or cash-flow duration.
   - **Invalidating conditions:** NQ weakness is broad but unrelated to valuation sensitivity; real yields fall; or high-duration stocks remain resilient while unrelated names drive the decline.
2. **Hypothesis: ES sector offsets**
   - **Mechanism:** Weakness in technology is offset within ES by financials, energy, industrials, or defensives. Some may benefit from higher rates, inflation, or stronger nominal-growth expectations.
   - **Distinguishing evidence:** Positive or stable contribution from non-technology sectors, stronger ES breadth, and clear sector rotation rather than broad risk-off selling.
   - **Invalidating conditions:** Most ES sectors and constituents are falling, with apparent index stability caused only by a few heavyweight stocks or a temporary futures dislocation.
3. **Hypothesis: Positioning and market microstructure amplify NQ**
   - **Mechanism:** Crowded NQ longs, leveraged unwinds, negative dealer gamma, option-related hedging, or breached systematic-selling thresholds amplify the initial fundamental move. ES may have less vulnerable positioning or stronger hedging demand.
   - **Distinguishing evidence:** Disproportionate NQ volume, sharp moves around option strikes or technical levels, futures-basis stress, volatility/skew changes, liquidation indicators, and partial reversal after forced flows subside.
   - **Invalidating conditions:** The divergence persists through multiple sessions with orderly trading, no positioning or options asymmetry, and continued earnings or valuation revisions supporting a fundamental repricing.

### Attempt 2 — direct CLI (codex exec)

STATUS: UNVERIFIED

These mechanisms can coexist; the key is identifying which explains the relative NQ–ES move.

| Plausible mechanism | Distinguishing evidence | What would invalidate it |
| --- | --- | --- |
| **1. Duration-driven valuation shock concentrated in technology.** Hot CPI raises the expected Fed path and the two-year yield. NQ has greater exposure to high-multiple companies whose valuations depend heavily on distant cash flows, so discount-rate sensitivity is higher than in ES. | Real yields rise—not merely inflation breakevens; expensive growth and long-duration factor baskets underperform; valuation multiples compress without corresponding earnings revisions; NQ tracks rate moves intraday. | NQ keeps falling after yields reverse; low-duration or cheap technology falls equally; earnings/news rather than rates explains the affected names; real yields are unchanged and the nominal-yield increase is entirely inflation compensation. |
| **2. Rotation or index-composition offsets inside ES.** The CPI report hurts technology but supports—or hurts less—banks, insurers, energy, industrials, healthcare, staples, or other value/defensive sectors. Their gains or stability offset technology weakness in the broader S&P 500 future. | Value outperforms growth; non-tech S&P sectors show positive breadth; equal-weighted S&P 500 is stronger than cap-weighted NQ; financials or inflation-sensitive sectors rise; ES stability is broad rather than caused by one or two stocks. | Most S&P sectors and constituents are also sharply lower; ES is being held up only by a few mega-cap names; financials fall as deeper inversion or recession risk outweighs higher short rates; inflation-sensitive assets do not outperform. |
| **3. NQ-specific positioning and market-microstructure pressure.** Crowded growth exposure, leveraged futures positions, option-dealer hedging, CTA signals, or relative-value trades can amplify an initially modest fundamental shock in NQ while ES remains orderly. | Abnormally high NQ volume; falling open interest consistent with liquidation; rapid changes around option strikes; weak NQ futures basis; sharp moves without company-specific news; late-session or next-day reversal after forced selling ends. | The decline is orderly, persistent, and accompanied by lasting valuation or earnings revisions; positioning was light; open interest rises in a way indicating deliberate new shorts rather than liquidation; the relative move persists after options and flow effects should have expired. |

The cleanest diagnostic sequence is:

1. Decompose the yield move into real yields and inflation expectations.
2. Examine sector and factor breadth inside ES.
3. Check whether NQ price action shows liquidation or dealer-hedging characteristics.

A common mistake is treating the two-year yield increase as sufficient proof of mechanism 1. It establishes a hawkish rates reaction, but not why ES resisted or whether NQ’s magnitude was fundamentally justified.

## Grok original response

Grok framed the problem as residuals against each index's usual sensitivity to the two-year, and added timing as a test that cuts across all three. Text below is verbatim from the bridge job record (attempt 5, grok-bridge show).

The tape is a hot core CPI print, a higher two-year yield, a sharp NQ drop, and an ES market that does not follow. The useful split is whether ES is inside its usual sensitivity to the two-year, or whether NQ has an extra negative residual and ES has an extra positive one.

**1. Real-rate duration, expressed through index composition**

The two-year is the clean price of near-term policy. A hotter core print lifts expected real short rates, and the present value of distant cash flows falls by more than the present value of near-term cash flows. NQ is a long-duration portfolio: high multiples, earnings weighted further out, almost no financials. ES is shorter duration and contains the banks and insurers that earn more when the front end reprices higher. ES can look stable because those groups offset multiple compression elsewhere in the index.

This reading is the default if, over the print window, two-year real yields rise with the nominal two-year and breakevens barely move; software, other long-duration growth, and utilities fall with NQ; financials are flat to higher; and the NQ and ES moves line up with their historical betas to CPI-day changes in the two-year. The gap between the indexes is then ordinary composition, and “ES stable” means “ES did what its lower duration beta says.”

It fails if real yields do not rise and the two-year move is almost all breakeven inflation. It also fails if short-duration stocks inside NQ fall as hard as long-duration software, if sector-neutral growth versus value does not widen, or if a large residual remains after accounting for the real-rate move and sector weights. A move that was already underway before 8:30 fails the CPI-duration link entirely.

**2. Nominal-activity bid inside ES**

The same print can be read as confirmation that nominal demand is still too strong, especially in sticky services. Near-term earnings of cyclicals, pricing-power industrials, energy, and financials then get a bid that offsets a higher discount rate. NQ does not get that offset: its earnings are back-loaded, so multiple compression dominates. ES stability is an earnings and net-interest story sitting on top of the rate move.

Evidence that isolates this from pure duration: breakevens up, not only real yields; credit spreads calm; copper and oil stable to higher; small-cap and cyclical baskets firm; financials higher because the curve and reinvestment rate improved while credit did not crack. The ES residual versus its usual two-year beta should be positive, and the names holding the index up should be cyclicals and financials.

It fails if what holds ES up is defensives — staples, health care, utilities — which would be a quality/risk-off bid. It fails if high-yield spreads widen, copper sells off, and the Russell falls hard: that is a growth scare from tighter financial conditions, and there is no nominal-earnings offset to explain a steady ES. A pure real-yield spike with flat or lower breakevens leaves this channel with nothing to stand on.

**3. NQ-specific positioning or microstructure on top of a common macro shock**

The macro impulse can be the same for both indexes, with NQ’s drop amplified by crowded longs, systematic deleveraging, or dealer hedging. NQ is where the speculative length, the extended NQ/ES ratio, and the short-dated options complex tend to sit. If dealers are short gamma in NQ, futures selling accelerates once the market goes through nearby strikes. ES can stay pinned near a large strike even when the two-year is repricing.

Evidence: the NQ move leaves a large negative residual after the real-rate beta and the sector mix; NQ futures volume spikes and open interest falls (longs coming out) while ES volume and open interest stay ordinary; the NQ/ES ratio was already stretched into the print; the decline accelerates through NQ option strikes rather than tracking the two-year tick for tick; short-dated NQ skew jumps. A futures-versus-cash basis that blows out in NQ, while the underlying basket moves less, points at the futures and options complex.

It fails if open interest rises, which looks like new shorts and price discovery rather than liquidation. It fails if NQ was underowned into the print, if cash mega-caps fall in line with NQ futures, and if both indexes break comparable gamma strikes. A path that is linear with the two-year from the release second, and proportional to known CPI betas, leaves no residual for positioning or dealer hedging to explain.

**How to weight them**

Over the first minutes after the print, decompose the two returns into a real two-year beta, an ES cyclical/financial residual, and an NQ residual. Mechanism 1 stands alone when both residuals are near zero. Mechanism 2 is the positive ES residual, paid for by breakevens, credit, and cyclicals. Mechanism 3 is the negative NQ residual, paid for by open interest, skew, and strike behavior. More than one can be true on the same morning. The interpretation that does not survive is any story that ignores the clock: if NQ was already diverging before the print, or the two-year jumped on a concurrent auction or Fed headline, the CPI composition story is the wrong cause.

## Consolidated analysis

The most likely reading is a layered one: a real-rate shock starts the move, NQ positioning amplifies it, and something inside ES must rise to keep ES flat. The split of the two-year move into real yield versus breakeven inflation discriminates most between the explanations.

| Mechanism | Codex | Grok | Claude's read |
| --- | --- | --- | --- |
| Duration / real-rate repricing of long-duration growth | Mechanism 1 | Mechanism 1, framed as ordinary composition and beta | Agree; explains NQ's fall, not ES's stability |
| What holds ES up | Sector rotation and offsets (financials, energy, defensives) | Nominal-growth earnings bid in cyclicals and financials; defensives holding ES would contradict it | Grok's version is sharper because it has its own test: breakevens, credit, copper |
| NQ positioning and microstructure | Mechanism 3 | Mechanism 3, as a negative NQ residual | Agree; open interest direction is the key tell |
| Timing and confounders | Not raised | Drift before 8:30, a coinciding auction or Fed headline invalidates the CPI story | Important addition; check first |

Claude's addition, the overlap arithmetic: NQ's heavyweights are roughly a third of the S&P 500 by weight, so a sharp NQ drop should pull ES down by about a third to half as much. If ES is relatively stable, the rest of the S&P must have risen. "ES's lower beta" alone cannot explain a truly sharp NQ drop, so an ES-side mechanism (rotation or a nominal-growth bid) is close to required.

CPI-morning checklist, in order:

1. Rule out confounders: was NQ already diverging before 8:30, or did a Treasury auction or Fed headline hit the two-year at the same time?
2. Split the two-year move into real yields and breakevens. Real up with flat breakevens points to duration; breakevens up points to the nominal-growth bid.
3. Measure each index's move against its usual sensitivity to the two-year and look at what is left over.
4. Inside ES, compare equal-weight with cap-weight, and financials and cyclicals with defensives.
5. In NQ, check whether open interest fell while volume spiked, selling sped up through option strikes, and short-dated skew jumped.
6. Watch next-day follow-through: a reversal points to flows, persistence to repricing.

These are hypotheses from reasoning only; no market data was pulled for this test.

## Limitations, failures and manual interventions

Delegation needed three manual steps: a model override for Codex, plus a sign-in and a CLI update for Grok. After those, both ran without intervention.

| Issue | Agent | Effect | Resolution or workaround |
| --- | --- | --- | --- |
| Config default model gpt-6.1-sol is not available to ChatGPT accounts | Codex | First CLI attempt failed (HTTP 400) | Pass --model gpt-5.6-sol on every delegation, or change the default in \~/.codex/config.toml |
| Grok CLI not signed in at start | Grok | Grok portion blocked | User signed in with grok.com |
| Grok CLI 1.0.5 below xAI's minimum (1.0.13) | Grok | Plugin run failed (HTTP 426 Upgrade Required) | Updated to 1.0.92 with user approval |
| Grok plugin check reports ready and loggedIn true even when the CLI says "You are not authenticated." | Grok plugin | False readiness signal; the check also misses version gating | Verify with grok models directly |
| Relaying subagents reworded output slightly despite the plugins' verbatim rule | Both plugins | Relay text is not audit-grade | Take text from job records: codex-companion result, grok-bridge show |
| Grok's model and plan are not recorded in the run log | Grok | Model and billing tier not fully ascertainable | Pass --model explicitly in future runs |
| OPENAI\_API\_KEY is set at user level | Codex | Plugin README says existing API-key config "still applies" | Not used in this test (plugin reports ChatGPT auth, provider null); keep watching under the no-API-billing rule |
| Codex warnings: stale models cache; skill descriptions shortened to fit context budget | Codex | None observed | None needed |

Scope kept: no brokerage access, no credential contents read, no API billing, no changes to AITradIntel\_dev, no orchestration code written.

## Environment changes made during the test

Three changes were made, all approved in chat; nothing in the project folder or in either CLI's config file changed.

| Change | Command | Approved by | How to undo |
| --- | --- | --- | --- |
| Added marketplace openai-codex and installed codex@openai-codex 1.0.6 (user scope) | claude plugin marketplace add openai/codex-plugin-cc; claude plugin install codex@openai-codex --scope user | User: "Yes, prep re-run" | claude plugin uninstall codex@openai-codex |
| Added marketplace xai-grok-build and installed grok-build@xai-grok-build 0.2.1 (user scope) | claude plugin marketplace add xai-org/grok-build-plugin-cc; claude plugin install grok-build@xai-grok-build --scope user | User: "Yes, prep re-run" | claude plugin uninstall grok-build@xai-grok-build |
| Updated Grok CLI 1.0.5 to 1.0.92 (stable channel) | grok update | User: "Yes, update Grok" | grok update --version 1.0.5 (blocked by xAI's minimum version) |

The user completed the Grok sign-in themself. Both plugins keep job logs and state under %TEMP% (codex-companion, grok-cc-runs), outside the project.

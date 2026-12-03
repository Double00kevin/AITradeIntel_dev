# Decision log

Decisions that shape this project. Each entry records the decision, who made it and where it came from. New entries go at the bottom.

## DEC-001: Authoritative repository location
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** `C:\Users\doubl\Projects\AITradeIntel_dev` is the authoritative repository. Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev is a future cloud reference copy and is not synchronized yet.
- **Consequence:** When copies disagree, this repository wins. Synchronizing to Drive needs owner approval.
- **Update (2026-11-29):** DEC-006 adds a private GitHub backup and DEC-007 defines how Drive publication works. The local repository stays authoritative.
- **Clarification (2026-12-03, Dec 2 audit):** "not synchronized yet" described the state on 2026-11-29. Drive copies have since been published manually and verified (Publications 1–12; see `tasks/PUBLICATION.md`). There is still no automatic sync.

## DEC-002: The D-004 corrected versions supersede the D-003 originals
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief, following V-001 and D-004)
- **Decision:** For documents 00, 01, 05, 07, 08 and 10, the D-004 corrected versions are authoritative. Documents 02, 03, 04, 06, 09 and 11 stay as originally delivered.
- **Consequence:** `knowledge/` holds exactly twelve authoritative files under their original filenames. The superseded originals are kept unaltered in `research/archive/D-003-superseded-originals/` and are not authoritative.

## DEC-003: Initial architecture approved (P-001)
- **Decided by:** owner
- **Decision:** P-001, the initial architecture, is approved.
- **Note (superseded 2026-11-29 by the recovery below):** The P-001 document is not in this repository, so its contents are not recorded here and were not reconstructed.
- **Recovery (2026-11-29):** the original architecture message was recovered from `AITradeIntel_dev Part01` and preserved in `tasks/P-001-source.txt`, with provenance and current implementation limits in `tasks/P-001.md`. It assigns ChatGPT planning, coordination and interactive education; Claude Code native desktop delegation; Alfred scheduled intelligence; and the other agents their initial research/engineering roles. These responsibilities are not permanent assignments. The preceding discussion explicitly stated that no permanent lead AI had been selected. The earlier missing-document note describes the state before this recovery.
- **Retired in part (2026-12-03, DEC-013 as amended):** the ChatGPT, Codex and Alfred roles in P-001 are retired. Claude (Claude Code and Claude Duet), Grok Build and Grok Bot remain active. P-001's four activities and its record stay unchanged.

## DEC-004: Shared, vendor-neutral agent instructions
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** `AGENTS.md` is the single source of agent instructions. Vendor-specific files such as `CLAUDE.md` only point to it.

## DEC-005: Local-only version control
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** Git is used locally only. There is no remote and nothing is pushed. Credentials, environment files, authentication caches, temporary files, local agent settings and restricted market data are excluded.
- **Implementation detail (I-001):** `.gitattributes` marks the research and knowledge folders `-text` so Git never rewrites their line endings and the stored files stay byte-identical to the delivered originals.
- **Superseded in part by DEC-006 (2026-11-29):** the "no remote, nothing pushed" part no longer applies. The exclusion rules still apply.

## DEC-006: Private GitHub repository as version-controlled backup
- **Date:** 2026-11-29 · **Decided by:** owner (I-002E brief)
- **Decision:** `https://github.com/Double00kevin/AITradeIntel_dev` (private) is connected as Git remote `origin`, and `main` tracks `origin/main`. It is a backup of the local history, not a second place to edit.
- **Rules:** No force-pushes, no history rewrites and no visibility changes. The `.gitignore` exclusions (credentials, environment files, auth caches, local agent settings, market data) still apply to everything pushed.
- **First push:** baseline `481d7e7dd463d11f59563dfbe4e6310b70dc69e7`. The repository was verified as private and empty before the push.

## DEC-007: Google Drive copies are published manually
- **Date:** 2026-11-29 · **Decided by:** owner (I-002E brief)
- **Decision:** The Google Drive folder holds published reference copies for agents that only have Drive access. The owner publishes them by hand. No automatic sync is set up, and none may be set up without owner approval.
- **Consequence:** Drive copies can lag behind the local repository. `tasks/PUBLICATION.md` records what was published, from which baseline, and what needs republishing.

## DEC-008: Include the two status references in assignment closeout
- **Date:** 2026-11-30 · **Decided by:** owner, directing the existing README.md and STATUS.md refresh and asking that the gap be prevented before moving on.
- **Decision:** when an owner-approved assignment changes README.md or tasks/STATUS.md, its manual closeout includes replacing the changed file in the same existing Drive ID, with raw-byte/hash and metadata verification. This narrow standing authorization covers those two references only; the owner can override it in an assignment. It does not authorize other Drive writes, new files, sharing changes, background sync, scheduled publication or charges.
- **Implementation:** both published references carry the closeout rule. `scripts/Test-ReferencePublication.ps1` is a read-only local check against `tasks/reference-publication.json`; mismatches or invalid records fail with exit 1. It checks the last verified readback, not the live cloud. Store receipts in the local ledger/manifest after uploading finalized committed sources; do not create a repeated-edit loop in the references themselves.
- **Failure handling:** report **Drive publication pending** and keep publication closeout open when a changed reference has not been verified. A local commit/GitHub push is insufficient to claim that Drive is current. Existing AGENTS.md and knowledge files remain unchanged in this two-file assignment.
- **Publishing route (2026-12-03, owner-approved):** publish by overwriting the existing file in place in the owner's Google Drive for desktop folder (`G:\My Drive\Master Trading\08 - Projects\AITradeIntel_dev`), which keeps the Drive ID. Verify with the Drive connector read-only (ID, metadata, permissions, downloaded bytes and SHA-256). The connector cannot edit these files. Use this route only for this project's published references; never delete and recreate them. First used in Publication 13.

## DEC-009: Grok Build project-folder trust for I-004
- **Date:** 2026-11-30 · **Decided by:** owner, replying "Approve folder trust and one read-only validation" after the broader effects were explained.
- **Decision:** trust `C:\Users\doubl\Projects\AITradeIntel_dev` in Grok Build and run one read-only native-discovery/workflow validation through its existing subscription. This is specific project trust, not a global disabling of folder-trust checks.
- **Reviewed scope:** the vendor's unified folder trust covers project instructions/skills, hooks and project MCP/LSP configuration. Before approval, `grok inspect --json` reported projectTrusted false, zero analytical skills, no project instructions, two existing bridge-plugin hook sources waiting for trust, and zero MCP/LSP server entries. The two sources were the existing Codex and Grok Build plugins. Their lifecycle/optional stop-review definitions were inspected without opening credentials or local settings.
- **Implementation evidence:** after the approved trust operation, the same diagnostic reports projectTrusted true and all ten ait- skills as project-scoped, user-invocable entries under .agents/skills. Runtime behavior is recorded separately in the I-004 result. Authentication, sharing, trade permissions and paid API use were not granted. Child validation processes remove API-key fallbacks without reading their values.
- **Boundary:** future project hook/server changes are security-relevant within this trusted workspace and still require their own authorized scope. Do not create additional trust entries, disable folder trust or rewrite the vendor trust store directly. Use the vendor's supported trust controls if the owner later requests revocation.
- **Retired (2026-12-03, DEC-013):** Grok Build was briefly marked retired here.
- **Reinstated (2026-12-03, DEC-013 amendment):** the owner kept Grok, so Grok Build is active again and this trust decision stays in force. The vendor-side trust was never changed.

## DEC-010: I-005 uses the existing SchwabGateway market-data route
- **Date:** 2026-11-30 · **Decided by:** owner, authorizing I-005 with approved data and directing use of the existing SchwabGateway after correcting the moomoo futures premise.
- **Decision:** use the gateway's existing market-only history/hours functions for the bounded H6-11 NQ pilot. No account profile, account reads, credentials inspection, new connection, trade, charge or raw-data archive is approved by this assignment. Store aggregate study results and provenance only.
- **Evidence:** the local gateway returned `/NQZ26` historical minute candles and the study completed with 26 usable sessions. The original D-002 no-futures-history claim was third-party/unverified; it no longer governs this observed route. Current moomoo regional documentation lists futures unavailable for Moomoo US; cloud measurements do not establish this owner's US entitlement.
- **Safety/continuity:** inline Codex JavaScript workers triggered the existing ownership guard. Resetting this chat's JavaScript session restored streaming/auth without changing gateway configuration or guard behavior. After browser publication, reset the session and verify gateway health. Do not weaken that guard or stop other applications. Resume authorized work from STATUS and its exact assignment/result record instead of asking the owner to repeat settled decisions.

## DEC-011: Activate the daily operating routine under I-006
- **Date:** 2026-12-01 · **Decided by:** owner, approving the proposed I-006 daily-operation acceptance/activation assignment with “ok lets go”.
- **Decision:** use Alfred's existing private project conversation and update the matching one-time briefing task in place to weekdays at 07:00 America/Chicago; public-source partial delivery is acceptable, with same-date duplicate checks, actual timestamps and primary-sourced full-holiday closure notices. Preserve the owner's profile and seven briefing components. Do not create a second briefing/Codex reminder, follow-up monitor or new connection/charge.
- **Evidence:** task ID 6b0c92d76ac081919e47c8186d182c36 retained per Alfred's readback, next run December 2 at 07:00 CST. The saved native UI independently showed enabled Weekdays/07:00 CT/Central Time/no end/same chat and the required instructions. Today's actual brief and one citation/source clarification were directly observed. Future scheduled execution and full quote accuracy remain unverified.
- **Education:** save actual lesson answers and concise assessment in tasks/LEARNING.md; summarize progress in published STATUS. Kevin passed the adapted L0.1 attribution check on December 1; observation/source-tier exercises remain open and L0.2 is next. Do not infer full mastery or add a lesson schedule.
- **Data/coordination:** local on-demand work uses the existing market-only gateway client with readiness checks, never accounts/credentials/trades. Sequence JavaScript browser work and gateway reads with the supported session reset; the guard itself is unchanged and simultaneous operation is not promised. One assistant handles routine work; the original roles remain and no automatic all-assistant dispatcher is introduced. DEC-008 still governs the two-reference closeout.
- **Retired in part (2026-12-03, DEC-013):** the Alfred weekday 07:00 CT briefing is retired. Alfred was a ChatGPT scheduled task; no Windows task on the owner's PC ran it, so there was nothing local to disable. No replacement briefing was set up. The on-demand explanation, learning-progress and market-data parts of DEC-011 remain in force.

## DEC-012: Independent second model for ranked movers and forecasts

On December 2, 2026 Kevin approved one independent reviewer by default for ranked mover lists and forecasts, using existing subscription access only. The reviewer sees a neutral evidence packet with the same instruments, horizon and cutoff before seeing the first analyst's conclusion. Ordinary factual requests and quick quotes remain single-assistant work. The operating guide defines the evidence checks and how to disclose a failed handoff. The December 2 mover review demonstrated the in-chat route with a different ChatGPT model. It did not test a forecast or establish predictive accuracy. See [acceptance record](../tasks/results/DEC-012-independent-review.md).

- **Amended (2026-12-03, DEC-013):** the ChatGPT reviewer route and the local Codex CLI route are retired. The independent reviewer is now a fresh Claude session or subagent, preferably a different Claude model, given only the neutral evidence packet. Because both reviewers come from one provider, the answer must say so; this is not cross-provider review. If no fresh Claude reviewer is available, lead with **single-model review**. The December 2 ChatGPT review stays on record as history.

## DEC-013: ChatGPT, Codex and Alfred retired (Grok kept, as amended)
- **Date:** 2026-12-03 · **Decided by:** owner ("Make AITradeIntel_dev Claude-only: remove ChatGPT, Codex and Alfred from the project"), following the Dec 2 project audit, after ChatGPT was removed from the owner's PC.
- **Decision:** Claude is the only assistant used in this project: Claude Code locally and Claude Duet (Anthropic's agent) through the published Drive references. Retired as of 2026-12-03:
  - **ChatGPT:** its planning, coordination and education role from P-001, and its DEC-012 reviewer route.
  - **Codex:** OpenAI's coding agent, used for earlier repository work, Drive uploads and validation.
  - **Alfred:** the ChatGPT Dots agent, including the weekday 07:00 CT briefing (T-001, I-006).
  - ~~**Grok Build and Grok Bot:** retired because the project is now Claude-only.~~ Reversed the same day; see the amendment below.
- **Retired, not erased:** every historical record (D-001, T-001, T-002, P-001, I-002 to I-006, results and the publication log) stays as written. Retired items are marked "Retired (2026-12-03)" where the live documents mention them. Their completed work stays valid within its recorded scope. No files or branches were deleted.
- **Morning briefing:** retired with no replacement. Briefings are on request in the Claude project chat. A new scheduled briefing needs its own owner approval.
- **Files kept:** `.agents/skills/` (the discovery adapters Codex and Grok Build read) is kept; Grok Build still uses it. `.claude/skills/` is Claude's set. The `.gitignore` rules for `.codex/` and `.grok/` stay as protection.
- **Old Codex folder:** on 2026-12-03 no repository file, Git configuration, hook or worktree pointed at `C:\Users\doubl\Documents\Codex`; neither did the SchwabGateway project.
- **Outside this repository (owner action):** the ChatGPT-side Alfred task and the user-level `OPENAI_API_KEY` variable that T-002 flagged are not changed by this decision.
- **Amended (2026-12-03, owner: keep Grok):** the Grok part of this decision is reversed. Grok Build and Grok Bot are **active** again in their P-001 roles, and DEC-009's Grok Build folder trust stays in force. ChatGPT, Codex and Alfred remain retired. Live documents that marked Grok retired were updated to match; DEC-012's reviewer route is unchanged by this amendment.
- **DEC-008 closeout:** this change edits README.md and STATUS.md. Until both are republished to their existing Drive IDs and verified, **Drive publication is pending** and Claude Duet will see the older Drive copies.

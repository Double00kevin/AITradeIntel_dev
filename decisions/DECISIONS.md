# Decision log

Decisions that shape this project. Each entry records the decision, who made it and where it came from. New entries go at the bottom.

## DEC-001: Authoritative repository location
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** `C:\Users\doubl\Projects\AITradeIntel_dev` is the authoritative repository. Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev is a future cloud reference copy and is not synchronized yet.
- **Consequence:** When copies disagree, this repository wins. Synchronizing to Drive needs owner approval.

## DEC-002: The D-004 corrected versions supersede the D-003 originals
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief, following V-001 and D-004)
- **Decision:** For documents 00, 01, 05, 07, 08 and 10, the D-004 corrected versions are authoritative. Documents 02, 03, 04, 06, 09 and 11 stay as originally delivered.
- **Consequence:** `knowledge/` holds exactly twelve authoritative files under their original filenames. The superseded originals are kept unaltered in `research/archive/D-003-superseded-originals/` and are not authoritative.

## DEC-003: Initial architecture approved (P-001)
- **Decided by:** owner
- **Decision:** P-001, the initial architecture, is approved.
- **Note:** The P-001 document is not in this repository, so its contents are not recorded here and were not reconstructed.

## DEC-004: Shared, vendor-neutral agent instructions
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** `AGENTS.md` is the single source of agent instructions. Vendor-specific files such as `CLAUDE.md` only point to it.

## DEC-005: Local-only version control
- **Date:** 2026-11-29 · **Decided by:** owner (I-001 brief)
- **Decision:** Git is used locally only. There is no remote and nothing is pushed. Credentials, environment files, authentication caches, temporary files, local agent settings and restricted market data are excluded.
- **Implementation detail (I-001):** `.gitattributes` marks the research and knowledge folders `-text` so Git never rewrites their line endings and the stored files stay byte-identical to the delivered originals.

# Google Drive publication log

- **Drive folder:** Google Drive / Master Trading / 08 - Projects / AITradeIntel_dev (https://drive.google.com/drive/folders/1C4t7iP3A7ARvbZav1re2F15qY-vJqZVH)
- **Method:** manual upload by the owner. No automatic sync exists (DEC-007).
- **The local repository is authoritative.** If a Drive copy differs from the local file, the local file is correct.

## Publication 1: I-001 baseline

- **Published by:** owner, on 2026-11-29, before I-002C and I-002D.
- **Source baseline:** I-001 commit `481d7e7dd463d11f59563dfbe4e6310b70dc69e7`. This was the only committed state before I-002E. The owner did not record which local revision was uploaded, so the baseline is inferred.
- **What was verified:** Duet (I-002C), Grok Bot (I-002D) and ChatGPT read the knowledge through Drive, as the owner confirmed. That shows the files were **accessible**.
- **What was not verified:** the **byte integrity** of the cloud copies. No hash of a Drive copy has been compared with the local hashes below. Drive may also have converted the files to Google Docs format, in which case the bytes cannot match.

| Published file | Local path | SHA-256 at `481d7e7` |
|---|---|---|
| AGENTS.md | `AGENTS.md` | BC23294E7E21442D750E01915E6C488F46C4EBCB371210CACBB8C6B2EC7BB4FC |
| README.md | `README.md` | 14061DA9BA7D3BBEC8CA1BECDD0C12A86982C61B8250EA656F360625764FB8A9 |
| STATUS.md | `tasks/STATUS.md` | 659F282E9AE9EE18D4F634C26F5FCC82F06F8ACAA9A4BAC6BC4618034DC2E49D |
| D-003-00-executive-summary.md | `knowledge/` | 656E26D6D9025E3CD2263B051A387CA1056569DAC2CEF806BE8FE643AA860A7A |
| D-003-01-macroeconomic-catalysts.md | `knowledge/` | 70E09B585E4D9B5A6919E53C31B6D009F0FCE70C44EA82E73AD83E79E2263AF2 |
| D-003-02-stock-catalysts.md | `knowledge/` | 76DEE65EA415D0A7289D3E063D7A0BE8CB518477047A6D30F6A0261108569A67 |
| D-003-03-market-participants.md | `knowledge/` | 8152D46A4AE64045BC9358E724A59DA84853ED0A64CFD4A7198E5F7213FE482C |
| D-003-04-intermarket-and-sector-rotation.md | `knowledge/` | 9C40FDDE736E2C60DCA01F930357633D1792AA07052FA703894E6DDCAC2125F7 |
| D-003-05-options-and-futures-mechanics.md | `knowledge/` | 3DE608A226133EBDA62B5627FBD4A379C7E72F4D85E722F42A8C882A25C5C36F |
| D-003-06-intraday-market-behavior.md | `knowledge/` | 5B8A5971091286BF43922C2414A9BF7E06FFAD46B3552B25181C8508D84F6AED |
| D-003-07-inverse-etf-mechanics.md | `knowledge/` | F71B7A6C57536A67C8FBE1E87D56C45D71F64A7EB0D6682347D238785A836597 |
| D-003-08-historical-case-studies.md | `knowledge/` | 25867BBCD2CA769979423532C6ED68431AF01E53D72B93C0EDBB0BC25C04922B |
| D-003-09-analytical-frameworks.md | `knowledge/` | A51686562B42BC7380E57A2B335773CD86B799C6DC697A680A9B7C3E619254B3 |
| D-003-10-education-curriculum.md | `knowledge/` | 34997AC07BDAB8FFE1FC84280FAB6C04E8BAA478D961A34715F39008F36D42F5 |
| D-003-11-source-index-and-research-gaps.md | `knowledge/` | 69EAF9A7E537CC836544690EC3E8A5FC44227DA011527897FC06CAF1A812249F |

## Republication needed (after I-002E)

The twelve knowledge documents are unchanged since `481d7e7`, so the Drive copies are still current. These published files changed in I-002E and need republishing:

| File | Why it changed |
|---|---|
| AGENTS.md | §2 now describes three locations (local, GitHub backup, Drive copies) and the rules for each; §6 points to this log. |
| README.md | New "Where the project lives" table, updated status, and this log added to the directory tree. |
| tasks/STATUS.md | I-001 PASS, I-002 in progress, the I-002 breakdown, and a Drive-integrity limitation. |

These were never published. Publishing them is optional and up to the owner:
- `tasks/PUBLICATION.md` (this file)
- `decisions/DECISIONS.md`

After republishing, add a "Publication 2" section with its source commit and the new hashes.

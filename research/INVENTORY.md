# File inventory and version mapping

Created by I-001 on 2026-11-29. Every file was **copied** from its source, so the originals stay in `C:\Users\doubl\Downloads`. SHA-256 hashes were checked after copying, and each destination is byte-identical to its source. No content was altered.

## Authoritative knowledge (`knowledge/`)

| Doc | Authoritative version | Source (Downloads) | SHA-256 |
|---|---|---|---|
| D-003-00-executive-summary.md | **D-004 corrected** | `D-003-00-executive-summary.md` | 656E26D6D9025E3CD2263B051A387CA1056569DAC2CEF806BE8FE643AA860A7A |
| D-003-01-macroeconomic-catalysts.md | **D-004 corrected** | `D-003-01-macroeconomic-catalysts.md` | 70E09B585E4D9B5A6919E53C31B6D009F0FCE70C44EA82E73AD83E79E2263AF2 |
| D-003-02-stock-catalysts.md | D-003 original (unchanged) | `D-003-02-stock-catalysts.md` | 76DEE65EA415D0A7289D3E063D7A0BE8CB518477047A6D30F6A0261108569A67 |
| D-003-03-market-participants.md | D-003 original (unchanged) | `D-003-03-market-participants.md` | 8152D46A4AE64045BC9358E724A59DA84853ED0A64CFD4A7198E5F7213FE482C |
| D-003-04-intermarket-and-sector-rotation.md | D-003 original (unchanged) | `D-003-04-intermarket-and-sector-rotation.md` | 9C40FDDE736E2C60DCA01F930357633D1792AA07052FA703894E6DDCAC2125F7 |
| D-003-05-options-and-futures-mechanics.md | **D-004 corrected** | `D-003-05-options-and-futures-mechanics.md` | 3DE608A226133EBDA62B5627FBD4A379C7E72F4D85E722F42A8C882A25C5C36F |
| D-003-06-intraday-market-behavior.md | D-003 original (unchanged) | `D-003-06-intraday-market-behavior.md` | 5B8A5971091286BF43922C2414A9BF7E06FFAD46B3552B25181C8508D84F6AED |
| D-003-07-inverse-etf-mechanics.md | **D-004 corrected** | `D-003-07-inverse-etf-mechanics.md` | F71B7A6C57536A67C8FBE1E87D56C45D71F64A7EB0D6682347D238785A836597 |
| D-003-08-historical-case-studies.md | **D-004 corrected** | `D-003-08-historical-case-studies.md` | 25867BBCD2CA769979423532C6ED68431AF01E53D72B93C0EDBB0BC25C04922B |
| D-003-09-analytical-frameworks.md | D-003 original (unchanged) | `D-003-09-analytical-frameworks.md` | A51686562B42BC7380E57A2B335773CD86B799C6DC697A680A9B7C3E619254B3 |
| D-003-10-education-curriculum.md | **D-004 corrected** | `D-003-10-education-curriculum.md` | 34997AC07BDAB8FFE1FC84280FAB6C04E8BAA478D961A34715F39008F36D42F5 |
| D-003-11-source-index-and-research-gaps.md | D-003 original (unchanged) | `D-003-11-source-index-and-research-gaps.md` | 69EAF9A7E537CC836544690EC3E8A5FC44227DA011527897FC06CAF1A812249F |

**How the version was determined.** The six corrected files were checked against the "New" text in `D-004-changelog.md`. Each contains the corrected wording, for example `L·(1 + r)/(1 + L·r)` in 07 and 10, "Composition can outweigh" in 00 and 01, and "Cboe's 2023 SPX study" in 00 and 05. None contains the superseded wording.

## Archived, not authoritative (`research/archive/D-003-superseded-originals/`)

| Doc | Version | Source | SHA-256 |
|---|---|---|---|
| D-003-00-executive-summary.md | D-003 original, superseded | `Downloads\D-003-originals\` | E44D152EFB9AF3035EDA9DB01BB5E53AC6C62720E623D229D5E52E4968E0C72C |
| D-003-01-macroeconomic-catalysts.md | D-003 original, superseded | `Downloads\D-003-originals\` | 6D855034357FEF5B35533176718CFAF60101645CAA8418998DC01FE1DC73CC26 |
| D-003-05-options-and-futures-mechanics.md | D-003 original, superseded | `Downloads\D-003-originals\` | 417539A2D1B179DA8B69DC70001C030F0837AF8D0745B3DA4AF24914F4DA35F0 |
| D-003-07-inverse-etf-mechanics.md | D-003 original, superseded | `Downloads\D-003-originals\` | B8E315BCE93A8D5C9CEBC8F57C9DB497B216F6606606CE0DDCC273DEF135865F |
| D-003-08-historical-case-studies.md | D-003 original, superseded | `Downloads\D-003-originals\` | 2A169219AE038CDA227921DCFD228799EA7E5952FDA459C71292E01B6F248ECC |
| D-003-10-education-curriculum.md | D-003 original, superseded | `Downloads\D-003-originals\` | 2F6794903F8D434665742C296DFFCAEFF7FC4A66F0D0F28023A8A14EF153C0D5 |

**How the version was determined.** Each file contains the superseded wording that the D-004 changelog lists under "Old", for example `L/(1 + L·r)`, "0DTE is invisible to OI", "Composition beats" and "core beats headline".

Downloads also contains `D-003-00-executive-summary (1)–(4).md` and `D-003-01-macroeconomic-catalysts (1)–(3).md`. They are byte-identical to the 00 and 01 files in `D-003-originals\`, so they were not copied again.

## Other research and results

| File | Destination | SHA-256 |
|---|---|---|
| D-001-multi-ai-orchestration.md | `research/` | 6658B1F1851FF5F9004BB8981EAC526E049384D2F56D3438DC751F4CC10C7436 |
| D-002-market-data-discovery.md | `research/` | 795DF64491AF47D48F19EB853DBFA6005C462E7BBD42C128D6AFAD363B5ABE01 |
| D-004-changelog.md | `research/` | 3F81E0CD46C0FAEC47D075008AB01B39B5DD02AB749E2ABF347C70BB7D880D56 |
| T-002 Cross-AI Delegation Report.md | `tasks/results/` | 80C36AD5A52C23F94BD69BD75804424A803EFD3090828A14C10AD12340FEB766 |

## Not present (no file exists)

- **V-001** validation report. Its four findings, F01–F04, are known only through `D-004-changelog.md`.
- **T-001** results. The pilot has not run yet.
- **P-001** architecture document.

None of these was reconstructed.

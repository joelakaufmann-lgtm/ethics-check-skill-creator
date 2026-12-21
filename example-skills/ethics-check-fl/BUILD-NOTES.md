# ethics-check-fl — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator`. **Status: Complete by category.** The December 16 supplement adds court admission rules and court-approved unlicensed practice advisory opinions. The Professional Ethics Committee series remains external.

## Court supplements · December 16, 2026

- [Three Florida Supreme Court opinions](references/court-advisories.md) approve and append Standing Committee advisory opinions under Rule 10-9.1. Read SC20-1220 with the February 2022 comment amendment, SC14-211 for Medicaid planning and SC13-889 for community managers. Court documents came from the Florida courts’ own media server. Only the decisions and the appendices as approved are included. Separately filed exhibits and unapproved drafts are excluded. Verify finality and subsequent history.
- [Admission rules](references/court-admission.md) from the Florida Board of Bar Examiners cover Rules 1 through 5. The text says October 1, 2026. The October 22 order effective December 21, 2026 is linked separately. Verify all amendments, including in the interval.
- Run `tools/build_advisories.py fl SOURCE STAGE` using Poppler, the three docket PDFs named in lowercase and `flboard.txt` (Chrome body.innerText, UTF-8). Original URLs and hashes appear in the supplements. This collection follows the distinction between published judicial text and separate content by the Bar.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | The Florida Bar, Rules Regulating The Florida Bar, Chapter 4, edition dated October 22, 2026 (per-chapter PDF linked from https://www.floridabar.org/rules/rrtfb/) | Embedded PDF text via `pdftotext -layout`; no OCR; page headers and footers removed | Rules of Professional Conduct with comments; 77 rule headings marked (11 of them "open/vacant") |
| `references/disciplinary-procedure.md` | Same, Chapter 3 | Same | Rules of Discipline; 41 rule headings |
| `references/admission-discipline.md` | Same, Chapters 1, 5, 10, 14, 15, 17 | Same | General, trust accounts and IOTA, unlicensed practice, grievance mediation and fee arbitration, advertising review, authorized house counsel |
| `references/opinions-index.md` | The Florida Bar, "Ethics Opinions by Number", https://www.floridabar.org/ethics/etopinions/ | Link list only | 558 opinion numbers with official addresses; no titles, topics or text |
| `references/opinions-full.md` | — | — | Status note only |

## Why the Professional Ethics Committee series remains external

The Florida Bar's site states that no copying, redistribution or publication of its content is permitted without the Bar's permission, except as copyright law allows (https://www.floridabar.org/home/the-florida-bar-marks/). The Rules Regulating The Florida Bar are court-adopted rules and are reproduced; the ethics opinions are not. This is a cautious reading, not a legal conclusion. With the Bar's permission, or under your own analysis for a private copy, the opinions can be added.

## Not on file

RRTFB Chapters 2, 6-9, 11-13, 16, 18-21; Florida's Standards for Imposing Lawyer Sanctions; the complete history of later admission orders and exam forms; pro hac vice rules.

## Verification

1. Rules 4-1.6, 4-1.7, 4-1.15, 5-1.1 and 5-1.2 present with operative text.
2. `opinions-index.md` has 558 rows, matching the 558 opinion links on the Bar's list.
3. Original frontmatter parsed. Revalidate after changes.
4. Authority hierarchy puts Florida authority first; ABA material is interpretive only.
5. No unresolved placeholders.
6. Every Florida-specific statement in `SKILL.md` was checked against the bundled rule text.

## Next steps

1. Ask The Florida Bar for permission to bundle opinion text, then add topic and rule columns to the index.
2. Verify any later admission changes after the [two decisions](references/admission-orders.md). The Standards for Imposing Lawyer Sanctions were read on 2026-12-09 (PDF dated May 15, 2025) and left as a locator only: they are a Board of Governors document derived from the ABA Standards, on a site that restricts copying. They are included in the permission request.

## December 16, 2026 source check

[Florida Bar Ethics Opinion 25-1](https://www.floridabar.org/etopinions/opinion-25-1/) — For a listserv or group discussion, test whether the facts, audience and prior posts together identify a representation. Check consent or a specific Rule 4-1.6 exception before posting. Bar redistribution limits keep the opinion online.

## Opinion reuse review

[Florida Supreme Court SC20-1220](https://flcourts-media.flcourts.gov/content/download/743446/opinion/sc20-1220.pdf) — SC20-1220 approved guidance on remote practice by an out-of-state lawyer. The package includes the court’s decisions and the approved UPL opinions published with them as judicial texts. Separate Bar professional ethics committee and board opinions remain links only under publisher restrictions.

## December 20, 2026 source review

**Publication.** [Proposed opinions page](https://www.floridabar.org/ethics/etprop-advisory/) — The proposal page listed no pending opinions when reviewed. That does not establish the absence of adopted advice. Rule 4-1.15 refers to the separate trust rules. Keep the unlicensed practice opinions separate from general ethics advice.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 4-1.6](references/rpc.md) · line 1995 |
| Current clients | [Rule 4-1.7](references/rpc.md) · line 2389 |
| Safekeeping | [Rule 4-1.15](references/rpc.md) · line 4314 |

See separate trust accounting rules for substantive requirements.

## U.S. rebuild

[SC2026-0249](https://flcourts-media.flcourts.gov/content/download/2497137/opinion/Opinion_SC2026-0249.pdf) — The December 21, 2026 change moves the Rule 4-46 early notice threshold from 7 to 14 days. Read the new comparison for all twelve changed rules. The eight Bar chapters were rebuilt from archive. Verify later amendments and individual advisory status.

### Publication checks · December 20, 2026

- Rebuilt the eight October 22 chapter PDFs, 558 opinion links, October 1 admissions text and three court-approved unlicensed practice opinions from the saved December inputs. These seven earlier references reproduced byte for byte. The Florida Bar media host refused direct automated access. The [updates list](https://www.floridabar.org/rules/rrtfb/updates/) was checked separately. It reports October 22 changes in SC2025-1178. Verify SC2026-1075 directly for bylaws because its displayed adoption and effective dates appear out of sequence. Chapter 2 is outside the bundle.
- The [admission supplement](references/admission-orders.md) uses two archived court PDFs. Checked the court decisions online and the redline images at pp. 4–7 of SC2026-0249. Plain extraction of deleted and added amounts is unsafe. For example, the joined figures in 4-43.1 mean $325 before and $450 after the change, subject to the filing window. Check reapplication separately. [SC2025-2064](https://flcourts-media.flcourts.gov/content/download/2483731/opinion/Opinion_SC2025-2064.pdf) p. 8 sets October 1, 2026 at 12:01 a.m. Compare 4-13.2(a) and (b) in the admission compilation and verify later orders.
- All 77 conduct headings reproduced, including the eleven vacant slots. Rule 4-1.6(b) states mandatory disclosure triggers separately from (c). Rule 4-1.7(a) addresses direct adversity and material limitation. Rule 4-1.15 incorporates the trust rules. Read [Chapter 5](https://www-media.floridabar.org/uploads/2026/10/2027_04-OCT-Chapter-5-RRTFB-1.pdf), including 5-1.1 and 5-1.2. The 558 links are distinct locator URLs. They establish neither present status nor permission to include general Bar opinions.

### Reproduction

Run `python3 -I tools/build_southern_refresh.py fl SOURCE STAGE`. Place ch1.pdf, ch3.pdf, ch4.pdf, ch5.pdf, ch10.pdf, ch14.pdf, ch15.pdf, ch17.pdf and fl_ops.out beside flboard.txt, sc13-889.pdf, sc14-211.pdf, sc20-1220.pdf, fl-sc2025-2064.pdf and fl-sc2026-0249.pdf. Use the references path with `--check` for comparison. The builder pins each input. Only the court’s judicial texts and original notes were added. No new general Bar opinions or separate marked appendices are reproduced.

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

RRTFB Chapters 2, 6-9, 11-13, 16, 18-21; Florida's Standards for Imposing Lawyer Sanctions; later admission orders and exam forms; pro hac vice rules.

## Verification

1. Rules 4-1.6, 4-1.7, 4-1.15, 5-1.1 and 5-1.2 present with operative text.
2. `opinions-index.md` has 558 rows, matching the 558 opinion links on the Bar's list.
3. Original frontmatter parsed. Revalidate after changes.
4. Authority hierarchy puts Florida authority first; ABA material is interpretive only.
5. No unresolved placeholders.
6. Every Florida-specific statement in `SKILL.md` was checked against the bundled rule text.

## Next steps

1. Ask The Florida Bar for permission to bundle opinion text, then add topic and rule columns to the index.
2. Verify admission changes. The Standards for Imposing Lawyer Sanctions were read on 2026-12-09 (PDF dated May 15, 2025) and left as a locator only: they are a Board of Governors document derived from the ABA Standards, on a site that restricts copying. They are included in the permission request.

## December 16, 2026 source check

[Florida Bar Ethics Opinion 25-1](https://www.floridabar.org/etopinions/opinion-25-1/) — For a listserv or group discussion, test whether the facts, audience and prior posts together identify a representation. Check consent or a specific Rule 4-1.6 exception before posting. Bar redistribution limits keep the opinion online.

## Opinion reuse review

[Florida Supreme Court SC20-1220](https://flcourts-media.flcourts.gov/content/download/743446/opinion/sc20-1220.pdf) — SC20-1220 approved guidance on remote practice by an out-of-state lawyer. The package includes the court’s decisions and the approved UPL opinions published with them as judicial texts. Separate Bar professional ethics committee and board opinions remain links only under publisher restrictions.

# ethics-check-mt — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_mt.py`, `tools/jurisdictions/mt.py`). **Status: Complete by category, historical Attorney General opinions only.** Conduct rules, disciplinary rules and admission rules are on file in full. Three historical public-lawyer opinions, no Bar texts.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | State Law Library of Montana, Montana Rules of Court, https://courts.mt.gov/external/rules/mtr_prof_cond.pdf (linked from https://courts.mt.gov/courts/rules) | 59 rule headings, Rule 1.0 to Rule 8.5 (Rule 7.4 marked "(eliminated)"), Preamble. Cover page: "Date of Last Amendment to these Rules: 29OCT2020", file AF 09-0688. No comments printed. |
| `references/disciplinary-procedure.md` Part 1 | Rules for Lawyer Disciplinary Enforcement, typeset copy linked from https://courts.mt.gov/Library/mr and hosted for the Office of Disciplinary Counsel: https://img1.wsimg.com/blobby/go/0dfa798d-443a-4159-b66e-3a404e41e7a3/downloads/Rules%20for%20Lawyer%20Disciplinary%20Enforcement%20(202.pdf | 35 rules; Rule 35: effective January 1, 2021. |
| `references/disciplinary-procedure.md` Part 2 | Commission on Practice Operating Rules, https://courts.mt.gov/external/supreme/boards/cop/240604-COP-Operating-Rules.pdf | Effective June 5, 2024. |
| `references/admission-discipline.md` | State Law Library of Montana: `admis_st_bar.pdf` (last amendment 21NOV2024), `bar_exam_rules.pdf` (06OCT2017), `comm_char&fitness.pdf` (01JAN2016), `reg_of_prac_of_law.pdf` (01MAR2011), all under https://courts.mt.gov/external/rules/ | Four rule sets, each with the Library's cover page. |

Method: PDFs downloaded directly with a generic client; embedded text via `pdftotext -layout`; page numbers removed; markers added. Retrieved 2026-12-09.

## Rights check (2026-12-09)

- courts.mt.gov: no robots file (the address returns the site's "404" page); no terms restricting reuse found. The rules are rules of the Montana Supreme Court.
- montanaodc.org: robots file names no restriction. Footer: "Copyright © 2018 Office of Disciplinary Counsel - All Rights Reserved." The Office is part of the court's discipline system; only court rules were taken.
- montanabar.org: robots file restricts administrative paths only. Terms of Use (https://www.montanabar.org/Terms): "All contents of the State Bar of Montana Web Site are: Copyright 2021 by State Bar of Montana Association and/or its suppliers. All rights reserved." and "Any rights not expressly granted herein are reserved." Bar-written opinions and annotations were therefore not bundled and the opinions page was not downloaded. The bar's page of the rules was read once, only to cross-check rule numbers.

## Known gaps and cautions

1. **No State Bar ethics opinions**, for the rights reason above. Pointer in `references/opinions-index.md`.
2. **Currency of the conduct rules not confirmed.** The State Law Library cover page gives 29OCT2020 as the date of last amendment. That was not checked against the Supreme Court's later orders. The Office of Disciplinary Counsel's site labels its copy "2020 Montana Rules of Professional Conduct".
3. **Disciplinary rules come from a reprint.** The only machine-readable copy found is a two-column reprint with the footer "©2021 Lawyers' Deskbook & Directory"; the court's own order (AF 06-0628, October 2020) is posted only as a scanned image. The reprint was read column by column and checked two ways (below). Its opening paragraph still says the rules "shall be referred to as the Rules For Lawyer Disciplinary Enforcement (2002)". The line "(The Office of Disciplinary Counsel can be reached at ...)" under the title belongs to the reprint.
4. Not on file: Rules for Continuing Legal Education, Rules on Arbitration of Fee Disputes, Student Practice Rules, Montana Code Annotated provisions, case law.

## Verification

- The 59 rule numbers in `rpc.md` equal the 59 rule headings on the State Bar's page of the rules (the PDF has no table of contents).
- Disciplinary rules: headings 1 through 35 all found in order; every word found on the PDF pages is present in the extracted text; word-level similarity to a machine reading of the scanned court order is 0.964 (the differences seen are recognition errors in the scan and heading capitalization).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Supreme Court's rule orders after the printed dates.

## County attorney advisories · December 16, 2026

The [index](references/opinions-index.md) and [texts](references/opinions-full.md) identify three Montana Attorney General opinions addressing adverse representation, billing and private clients of a county attorney. The [State Law Library](https://courts.mt.gov/library/mr/AGOpinions/) lists volume 8 under 1918–1920, volume 10 under 1922–1924 and volume 11 under 1924–1926. The opinion beginning on page 175 has no visible date. Cite the volume period separately. These are historical U.S. printings preceding the [Copyright Office’s public-domain cutoff](https://www.copyright.gov/what-is-copyright/). No permission for the separate Bar series is inferred.

- [mt08-266.pdf](https://courts.mt.gov/external/ag-opinions/08/266.pdf) · SHA-256 `db9fdfa429b2cabe42293a6c8ff842f140e9fc6601f859cae511c9aa8c3417e3`
- [mt10-175.pdf](https://courts.mt.gov/external/ag-opinions/10/175.pdf) · SHA-256 `59cd2e1573aadbad076daa0ae42f4c5318cbcec3643171147657da4517ca4dc8`
- [mt11-247.pdf](https://courts.mt.gov/external/ag-opinions/11/247.pdf) · SHA-256 `9b9b422de3400d36bfaa8d5c2a5ba22f2ff2ccd90e299ecd2dee8ed797c0492f`

The reference pair is curated separately from the rules builder. The scans were read locally with Poppler and Tesseract at 2330 pixels on the long side, compared with all eight page images and corrected manually. Check the original before quoting, particularly the damaged statutory date on page 268. The blank regions in the images of pages 175 and 177 fall outside the selected opinion. No later treatment search or professional review has been completed.

## December 16, 2026 source check

[Montana advisory opinion 001029](https://www.montanabar.org/Portals/MONTANA/001029%20elected%20disposition%20of%20practice.pdf) — The State Bar Ethics Committee addresses a lawyer’s election to public office and disposition of the practice. Verify the office’s restrictions, pending matters and any ongoing interest in the firm against current rules. The Bar’s terms reserve rights, so consult the opinion at the source.

## Opinion reuse review

[State v. Landis, 2002 MT 45, paragraph 45](https://law.justia.com/cases/montana/supreme-court/2002/54370af8-89bc-467b-a3ad-07aac4bd8dd1.html) — The court discusses the advisory weight of Opinions 950721 and 881130. Check the lawyer’s role and distinguish recusal authority from a Bar committee opinion. The decision does not reproduce both opinions and Bar terms reserve rights.

## Authority and scope review

[Montana Attorney General, volume 10, pages 175–177](https://courts.mt.gov/external/ag-opinions/10/175.pdf) — Three historical opinions discuss adverse government clients, dual representation and mileage billing by county attorneys. The pre-1931 printed texts are included for historical research only. Check the scan and modern law separately. State Bar opinions remain external.

## December 20, 2026 source review

**Publication.** [Supreme Court rule history](https://courts.mt.gov/courts/rules/Supreme) — The court identifies AF 06-0628 and orders on July 28 and 31, 2026. Check both images and their operative dates before relying on the saved discipline reprint. No conclusion about their effect follows from docket dates.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 369 |
| Current clients | [Rule 1.7](references/rpc.md) · line 401 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 732 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Civil Rule 26](https://courts.mt.gov/external/rules/civ_proc.pdf) — Check discovery protections for drafts and communications with experts separately from a conduct-rule confidentiality analysis.

Rebuilt from six court publications and the typeset enforcement rules. The 59 conduct and 35 enforcement headings do not resolve differences between the typeset source and scanned orders.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the expert’s role, what the lawyer supplied, whether testimony is expected and which exceptions govern. For discipline check the dated orders in AF 06-0628 before relying on the typeset text.

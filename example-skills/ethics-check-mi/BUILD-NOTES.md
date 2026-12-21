# ethics-check-mi — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_mi.py`, `tools/build_mi_opinions.py`, `tools/jurisdictions/mi.py`). **Status: Complete.** Full texts cover conduct, discipline, admission and ethics opinions. This measures category coverage. Check the limits below for omitted series and updates.

## December 16, 2026 review

The MRPC cross-reference identifiers match 396 full texts. Reviewed the official RI-391 through RI-396 pages. Only RI-395 appears in this archived set. The other five receive original research prompts and links only, given the publisher notice below. No additional State Bar opinion text was copied.

Rebuild `references/temporary-admission.md` with `python3 -I tools/build_series.py mi <mi/src> <references-dir>`. The builder checks the SHA-256 of the saved Michigan Supreme Court Chapter 8 HTML and extracts MCR 8.126 through the boundary preceding 8.127.

The five base references were reproduced byte-for-byte from the December archive before updating their coverage notes. The builders now include the updated notes. The analysis and source links in `references/series-review.md` are separately maintained.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Michigan Supreme Court, "Michigan Rules of Professional Conduct" (pages stamped "Updated with MSC order(s) effective on 1/1/2026"), https://www.courts.michigan.gov/siteassets/rules-instructions-administrative-orders/rules-of-professional-conduct/michigan-rules-of-professional-conduct.pdf | Embedded PDF text via `pdftotext -layout`; page numbers and the running page stamp removed; rule markers added | 60 rules with comments |
| `references/disciplinary-procedure.md` | Michigan Court Rules, Chapter 9 (marked as updated with orders effective September 1, 2026), from the court's online rules book | Web page converted to plain text | 74 rules |
| `references/admission-discipline.md` | "Rules Concerning the State Bar of Michigan" (orders effective 10/1/2026) and "Rules for the Board of Law Examiners" (orders effective 9/2/2026), both PDFs on courts.michigan.gov | Same as the conduct rules | State Bar Rules 1-21 (there is no Rule 18 in the source's table of contents); Board of Law Examiners rules |
| `references/opinions-full.md`, `references/opinions-index.md` | State Bar of Michigan ethics opinions, https://www.michbar.org/opinions/ethicsopinions; list of identifiers taken from https://www.michbar.org/opinions/ethics/mrpc | One page per opinion, converted to plain text; syllabus and date taken from each opinion | 396 opinions: 21 R-, 345 RI-, 2 J-, 28 JI-; 79 carry a State Bar note |

## Rights check (2026-12-09)

- Rules: adopted and published by the Michigan Supreme Court.
- Opinions: the State Bar of Michigan's site carries "© Copyright 2026 SBM. All rights reserved." No terms-of-use page was found (the footer links only a privacy policy, which says nothing about reuse of site content), and the robots file does not restrict the opinion pages. The opinions were bundled on that basis, the same basis used for Texas. This is a judgment call: if the State Bar objects, replace the text with links, or ask first.

## Known gaps and cautions

1. **The opinion set is not every State Bar opinion.** It is the set listed on the State Bar's "Opinions Interpreting MRPC" page. Opinions decided only under the former Code, or only under the Code of Judicial Conduct, are not included.
2. **Status is only what each page says.** No separate withdrawn or superseded list was found. Where the State Bar prints a note above an opinion (modified, refined, later amendments), the note is kept in the text and copied into the index. The State Bar's general notice says other opinions may be outmoded though not expressly superseded.
3. For recent opinion gaps and seven refinement notices referring to RI-392, see `references/series-review.md`.
4. **MCR Chapter 9 formatting.** The web page's indentation of subdivisions is not preserved; rely on the subdivision letters.
5. Not on file: Michigan statutes on attorneys, the Attorney Discipline Board's standards, and case law.

## Verification

- All 60 conduct-rule headings and all 20 State Bar rule headings in the tables of contents were matched in the text.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: a line-by-line comparison of extracted text against the official PDFs and pages.

## December 16, 2026 source check

[State Bar opinion directory](https://www.michbar.org/opinions/ethicsopinions) — Search by subject as well as MRPC number. Check RI-391 through RI-394 and RI-396 against the wider directory. Confirm the effective version of MCR 8.126 before addressing temporary practice.

## December 20, 2026 source review

**Comparison.** [Court Rule 8.126(B)(1)](https://www.courts.michigan.gov/siteassets/rules-instructions-administrative-orders/michigan-court-rules/michigan-court-rules-responsive-html5.zip/Michigan_Court_Rules/Court_Rules_Chapter_8/Court_Rules_Chapter_8.htm) — The court and local extract agree on sponsorship and tribunal discretion. The dynamic list did not expose amendment text. Check the source date on temporary-admission.md, MCR 8.126 and later orders for appearances. The local opinion selection cannot establish the status of omitted RI numbers.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 647 |
| Current clients | [Rule 1.7](references/rpc.md) · line 843 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 1656 |

Check the applicable edition and later amendments.

## U.S. rebuild

[ADM 2022-19](https://www.courts.michigan.gov/4af649/siteassets/rules-instructions-administrative-orders/proposed-and-recently-adopted-orders-on-admin-matters/proposed-orders/2022-19_2026-12-16_formor_propamdiolta.pdf) — The December 16, 2026 trust-account changes are proposals. Check the docket after the April 1, 2027 comment deadline before relying on a final text.

The four primary sources yielded 60 conduct rules, 74 chapter 9 rules, State Bar rules and examiner rules. The 396 opinion records use the earlier saved publications. The additional discovery text comes from chapter 2 updated December 16.

[December 20 comparison and supplementary sources](references/source-review.md) · For a fee deposit compare the governing 1.5, 1.15 and 1.15A with the proposal, including proposed additions 1.15B and 1.15C. For client records sought in litigation use the separate disclosure and protection provisions of MCR 2.302.

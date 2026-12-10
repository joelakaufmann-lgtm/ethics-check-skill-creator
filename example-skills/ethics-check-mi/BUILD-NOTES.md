# ethics-check-mi — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_mi.py`, `tools/build_mi_opinions.py`, `tools/jurisdictions/mi.py`). **Status: Partial.** Rules, discipline rules and admission rules are on file in full. Ethics opinions are limited to those the State Bar lists as interpreting the MRPC.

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
3. **Recent opinions may be missing.** The State Bar's MRPC list did not include RI-391 through RI-394 on 2026-12-09, so they are not bundled, although notes on several older opinions point to RI-392 (published December 12, 2025). Check the State Bar's site for these.
4. **MCR Chapter 9 formatting.** The web page's indentation of subdivisions is not preserved; rely on the subdivision letters.
5. Not on file: MCR 8.126 (temporary admission), Michigan statutes on attorneys, the Attorney Discipline Board's standards, and case law.

## Verification

- All 60 conduct-rule headings and all 20 State Bar rule headings in the tables of contents were matched in the text.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: a line-by-line comparison of extracted text against the official PDFs and pages.

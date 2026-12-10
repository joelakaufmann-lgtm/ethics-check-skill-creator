# ethics-check-ia — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ia.py`, `tools/jurisdictions/ia.py`). **Status: Partial.** Conduct rules, discipline rules and admission rules are on file in full. No ethics opinions are bundled (pointer file).

## Sources

All from the Iowa Court Rules as published by the Iowa Legislature, listing page https://www.legis.iowa.gov/law/courtRules/courtRulesListings ; each chapter is a PDF at `https://www.legis.iowa.gov/docs/ACO/CourtRulesChapter/<chapter>.pdf`. The date is the one printed in each chapter's running header.

| Reference file | Chapter | Header date | Rule headings |
|---|---|---|---|
| `references/rpc.md` | 32, Iowa Rules of Professional Conduct, with comments | December 2020 | 59 (32:1.0 to 32:8.5; 32:2.2, 32:7.4 and 32:7.5 are printed as reserved) |
| `references/disciplinary-procedure.md` | 34, Administrative and General Provisions of the Grievance Commission and Attorney Disciplinary Board | October 2025 | 27 |
| | 35, Attorney Disciplinary Board Rules of Procedure | October 2025 | 15 |
| | 36, Grievance Commission Rules of Procedure | October 2025 | 25 |
| `references/admission-discipline.md` | 31, Admission to the Bar | February 2026 | 21 |
| | 33, Standards for Professional Conduct | July 2009 | 5 |
| | 37, Commission on the Unauthorized Practice of Law | September 2024 | 6 |
| | 39, Client Security Commission | October 2025 | 18 |
| | 41, Continuing Legal Education for Lawyers | December 2023 | 13 |
| | 45, Client Trust Account Rules | October 2025 | 11 |
| `references/opinions-index.md`, `opinions-full.md` | Pointer and status note only | | |

Method: direct download with `curl` (generic client name, one request at a time); embedded PDF text via `pdftotext -layout`; running headers and page numbers removed; `## Rule` markers added. No research connector was used.

## Rights check (2026-12-09)

- **Court rules.** Rules of the Iowa Supreme Court, published by the Iowa Legislature. The site's robots file disallows only `/chambers/`. The site's disclaimer page (https://www.legis.iowa.gov/law/disclaimer) says the information is provided "as is" and tells users whose legal rights may be affected to refer to the official version; it states no reuse restriction. The chapter PDFs carry no copyright notice.
- **Ethics opinions.** Issued by the Iowa State Bar Association's Ethics and Practice Guidelines Committee, published at https://www.iowabar.org/?pg=EthicsOpinions . The Association is a bar association, not a court body or state agency. Its Terms and Conditions page (https://www.iowabar.org/?pg=TermsandConditions) includes "You agree not to reproduce, duplicate, copy, sell, trade, resell, or exploit for any purpose, any portion or information from your use of the Services". Whether that reaches the opinions is unclear, so they were not bundled and not indexed.

## Known gaps and cautions

1. **No ethics opinions.** See above. The Association's page links opinions as individual PDFs, some hosted on a bare numeric address (`http://205.209.45.153/iabar/IowaEthicsOpinions.nsf/...`); those links were not fetched or tested.
2. Not on file: chapters 38, 40, 42, 43, 44 and 49 of the Iowa Court Rules, the Iowa Code, case law.
3. The header date is each chapter's last republication date, not an effective date. Effective dates are in the bracketed "[Court Order ...]" notes after each rule.
4. Chapter 32's header date (December 2020) is six years old. It is the copy the Legislature's site served on the retrieval date, and each chapter showed a single header date on every dated page.
5. Forms at the end of chapters 31, 35 and 36 are partly page images in the PDFs; only their captions and any embedded text appear.
6. The listing page showed a pending court-order file beside chapter 2 only ("09_01_2026_Order_Ch_2.pdf"); none was shown beside chapters 31 to 45. Iowa Supreme Court orders on the court's own site (https://www.iowacourts.gov/) were not checked.

## Verification

- For every chapter, the rule numbers in the chapter's contents list were matched to headings in the body: all matched, none missing, none extra (counts in the table above).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Iowa Supreme Court's own orders; reading any ethics opinion.

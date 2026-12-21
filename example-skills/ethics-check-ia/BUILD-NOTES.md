# ethics-check-ia — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ia.py`, `tools/jurisdictions/ia.py`). **Status: Complete by category, historical Attorney General advice only.** Conduct rules, discipline rules and admission rules are on file in full. One historical public-lawyer advisory is included. The Iowa State Bar Association series remains external.

## December 16, 2026 supplement

The Iowa Legislature’s [court rules](https://www.legis.iowa.gov/law/courtrules/courtruleslistings) supplied six additional chapter PDFs from the November 30 edition. The court-rule rights check below covers these same official sources. The extractions retain the running page headers and printed histories. The image-based grant application forms in rule 44.21 remain in the original PDF linked in the text.

| Chapter | Header date | Numbered rules checked against contents |
|---|---|---|
| 38 | September 2024 | 9 |
| 40 | September 2021 | 6 |
| 42 | September 2024 | 11 |
| 43 | September 2021 | 8 |
| 44 | July 2026 | 15 plus 44.16–44.20 reserved. Rule 44.21 links to forms. |
| 49 | September 2021 | 5 |

Rebuild `references/commission-regulations.md` with `python3 -I tools/build_court_supplements.py ia <pdf-dir> <references-dir>`. The builder verifies the six SHA-256 values and the 54 extracted rule numbers against the contents pages.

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
| `references/opinions-index.md`, `opinions-full.md` | Historical Attorney General advisory and ISBA publication leads | | |

Method: direct download with `curl` (generic client name, one request at a time); embedded PDF text via `pdftotext -layout`; running headers and page numbers removed; `## Rule` markers added. No research connector was used.

## Rights check (2026-12-09)

- **Court rules.** Rules of the Iowa Supreme Court, published by the Iowa Legislature. The site's robots file disallows only `/chambers/`. The site's disclaimer page (https://www.legis.iowa.gov/law/disclaimer) says the information is provided "as is" and tells users whose legal rights may be affected to refer to the official version; it states no reuse restriction. The chapter PDFs carry no copyright notice.
- **Ethics opinions.** Issued by the Iowa State Bar Association's Ethics and Practice Guidelines Committee, published at https://www.iowabar.org/?pg=EthicsOpinions . The Association is a bar association, not a court body or state agency. Its Terms and Conditions page (https://www.iowabar.org/?pg=TermsandConditions) includes "You agree not to reproduce, duplicate, copy, sell, trade, resell, or exploit for any purpose, any portion or information from your use of the Services". Whether that reaches the opinions is unclear, so they were not bundled and not indexed.

## Known gaps and cautions

1. **No ISBA opinion text.** See above. The Association's page links opinions as individual PDFs, some hosted on a bare numeric address (`http://205.209.45.153/iabar/IowaEthicsOpinions.nsf/...`); those links were not fetched or tested.
2. Grant application forms in rule 44.21, the Iowa Code and case law remain external.
3. The header date is each chapter's last republication date, not an effective date. Effective dates are in the bracketed "[Court Order ...]" notes after each rule.
4. Chapter 32's header date (December 2020) is six years old. It is the copy the Legislature's site served on the retrieval date, and each chapter showed a single header date on every dated page.
5. Forms at the end of chapters 31, 35 and 36 are partly page images in the PDFs; only their captions and any embedded text appear.
6. The listing page showed a pending court-order file beside chapter 2 only ("09_01_2026_Order_Ch_2.pdf"); none was shown beside chapters 31 to 45. Iowa Supreme Court orders on the court's own site (https://www.iowacourts.gov/) were not checked.

## Verification

- For every chapter, the rule numbers in the chapter's contents list were matched to headings in the body: all matched, none missing, none extra (counts in the table above).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Iowa Supreme Court's own orders; reviewing the full ISBA advisory series.

## Advisory sources checked December 16, 2026

The Iowa State Library’s [1926 report record](https://publications.iowa.gov/36929/) and scan identify the State of Iowa’s publication of Attorney General Ben J. Gibson’s Sixteenth Biennial Report. The [June 18, 1925 reply](https://publications.iowa.gov/36929/1/Sixteenth_Biennial_Attorney_General_1926_.pdf#page=52) to the County Attorney in Corning addresses representation of property owners before a board that retained other counsel. The office expressed doubts about propriety despite its conclusion under the drainage statute then in force. Do not infer permission for any present representation.

The report was printed in the United States before the [Copyright Office’s public-domain cutoff](https://www.copyright.gov/what-is-copyright/). The publisher’s catalog and the rendered scan were checked. Source PDF SHA-256 `b6d790c594b76771c7829b7f1ab8b7b8126a661cd2cf9f6387f3d891b4c6319b`. The [transcript](references/opinions-full.md) follows printed p. 103, right side of PDF page 52, beginning at DRAINAGE DISTRICT and ending before TRADE NAME STATUTE. Compare the scan before quoting. `tools/build_midwest33.py` retains the checked transcription and research index. No authority is inferred for modern association text.

## December 16, 2026 source check

[Iowa Court Rules Chapter 38](https://www.legis.iowa.gov/docs/ACO/CR/LINC/11-30-2026.chapter.38.pdf) — For an unauthorized-practice complaint, check Commission jurisdiction under rule 38.1 before using the complaint, investigation and confidentiality provisions in rules 38.5–38.8. Compare chapter 37 and the separate lawyer discipline process. Bar advisory opinions remain external under the association’s terms.

## Opinion reuse review

[Iowa Supreme Court Attorney Disciplinary Board v. Willey, No. 21-0214, pp. 9–10](https://www.iowacourts.gov/courtcases/13956/embed/SupremeCourtOpinion#page=9) — Willey addresses Iowa State Bar Ethics Opinion 15-03 on privilege and distinguishes the former court board’s pre-July 2005 authority from the voluntary association’s guidance. Check current Rule 34.7 before identifying the issuer. The court’s discussion does not supply the full advisory text, and Bar reuse remains restricted.

## Authority and scope review

[Iowa Attorney General, June 18, 1925, p. 103](https://publications.iowa.gov/36929/1/Sixteenth_Biennial_Attorney_General_1926_.pdf#page=52) — An advisory to the county attorney in Corning separates the statute then in force from the propriety of appearing for private landowners. The full answer comes from a 1926 public-domain report. Use it for historical research only. Check present law and public-client conflicts separately. Modern Iowa Bar texts remain external.

## December 20, 2026 source review

**Comparison.** [Court rules chapter 32](https://www.legis.iowa.gov/docs/ACO/CourtRulesChapter/32.pdf) — The published PDF matched the archived source byte for byte. For a former or current government lawyer check 32:1.11 and its interaction with 32:1.10, alongside 32:1.7. Verify any later order before applying the historical county attorney advice to a current conflict.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 32:1.6](references/rpc.md) · line 884 |
| Current clients | [Rule 32:1.7](references/rpc.md) · line 1137 |
| Safekeeping | [Rule 32:1.15](references/rpc.md) · line 2566 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Evidence rules, chapter 5](https://www.legis.iowa.gov/docs/ACO/CourtRulesChapter/5.pdf) — For an unintended disclosure, start with 5.501 and the source of the privilege. Read 5.502 with Civil Rule 1.503(5)(b) for waiver and notice.

Ten official chapters rebuilt the core rules. The separate commission regulations and opinion sources retain their own editions. Selections add Civil Rule 1.503 and the privilege article of chapter 5.

[December 20 comparison and supplementary sources](references/source-review.md) · Establish the basis of privilege independently. For a production error, separate the steps taken to prevent it, the notice timeline and the recipient’s response. Evaluate professional obligations under chapter 32 independently.

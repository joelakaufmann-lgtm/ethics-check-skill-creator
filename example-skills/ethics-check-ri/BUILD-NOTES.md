# ethics-check-ri — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ri.py`, `tools/jurisdictions/ri.py`). **Status: Partial.** Conduct rules, discipline rules, admission and registration rules, the Ethics Advisory Panel's rules and its eight General Informational Opinions are on file. The Panel's numbered opinions are not: the skill carries only the court's subject index of opinion numbers.

## Sources

All from the Rhode Island Judiciary, `https://www.courts.ri.gov`, retrieved 2026-12-09 with `curl`, one request at a time, client name `Mozilla/5.0 (compatible; research-client)`.

| Reference file | Source | Edition stamp | Contents |
|---|---|---|---|
| `references/rpc.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article5.pdf` | "Revised October 2023" on every page | Article V: preamble, scope, 61 rule headings (1.0 to 9.2), commentary |
| `references/disciplinary-procedure.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article3.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-DisciplinaryBoard.pdf` | "Revised November 2023"; "Revised October 2023" | Article III, 24 rules; Disciplinary Board Rules of Procedure, 3 sections |
| `references/admission-discipline.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article2.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-Article4-2.pdf` | "Revised January 6, 2026"; "Revised March 11, 2026" and "Revised March 16, 2026" | Article II, 13 rules; Article IV, 3 rules |
| `references/opinions-index.md` | `/attorney-resources/Documents/EthicsIndex.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-EthicsAdvisoryPanel.pdf`; list page `/attorney-resources/Pages/EthicsAdvisoryGeneralOpinions.aspx` | "Revised November 12, 2026"; "Revised June 2024" | Table of 8 General Informational Opinions; Subject Index of Opinions (numbers by topic); Panel Rules 1 to 8 |
| `references/opinions-full.md` | `/attorney-resources/Documents/Ethics_General_Opinion<N>.pdf`, N = 1, 2, 3, 4, 6, 7, 8, 9 | dates printed on each opinion (1990 to 2023) | 8 General Informational Opinions, full text |

Method: embedded PDF text via `pdftotext -layout`; page numbers and per-page revision stamps removed; markers added. The Ethics Advisory Panel page links a second copy of Article V (`/attorney-resources/Documents/Supreme-Rules-Article5_oct 2023.pdf`); it is byte-identical to the one used.

## Rights check (2026-12-09)

- `https://www.courts.ri.gov/robots.txt` disallows `/*AllItems.aspx` and `/Lists/` only. Nothing fetched falls under those paths.
- No terms-of-use or copyright page was found in the site's navigation.
- The rules are Supreme Court Rules, published by the court.
- The opinions are issued by the Rhode Island Supreme Court Ethics Advisory Panel, which Article V, Rule 9.1 says "shall be appointed by the Supreme Court". The issuer is a court body. The `ribar.com` site (the bar association) was not used; only its robots file was read.

## Known gaps and cautions

1. **Numbered Panel opinions are not on file.** The court serves them through a search page, `https://www.courts.ri.gov/Pages/ood.aspx?k=(RIJCourt:"Ethics Advisory Panel")`, which is built by script; a plain download returns a page with no results. The set could not be listed. The subject index cites roughly 700 distinct opinion numbers, from 87-01 through 2026-12, which is also more than the build procedure's limit of about 600 documents for bundling.
2. The Subject Index gives opinion numbers under topics, with no dates, titles or holdings. It is a finding aid, not authority.
3. There is no General Informational Opinion No. 5 on the court's list.
4. Older General Informational Opinions quote rules as numbered when issued (for example No. 6 quotes a withdrawal rule as Rule 1.17).
5. Article V has no table of contents; completeness was checked by unbroken numbering only.
6. The source text of Rule 9.1 reads "abided by the Rhode of Professional Conduct"; it is reproduced as printed.
7. Not checked: Supreme Court orders amending Article V after October 2023. Not on file: Rhode Island General Laws, the other Articles of the Supreme Court Rules, case law.

## Verification

- Article V: 61 rule headings found; the numbers run 1.0 to 1.19, 2.1 to 2.4, 3.1 to 3.9, 4.1 to 4.4, 5.1 to 5.7, 6.1 to 6.5, 7.1 to 7.5, 8.1 to 8.5, 9.1, 9.2 with no gap.
- Article III rules 1 to 24, Article II rules 1 to 13, Article IV rules 1 to 3, Panel Rules 1 to 8, Board sections 1 to 3: each found in order.
- General Informational Opinions: the number and issue date in each file's heading matched the list page's number (8 of 8); 8 index rows, 8 full-text sections.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.

## Needed to complete

A saved copy (browser) of the Ethics Advisory Panel opinion list and opinion PDFs from the court's search page above.

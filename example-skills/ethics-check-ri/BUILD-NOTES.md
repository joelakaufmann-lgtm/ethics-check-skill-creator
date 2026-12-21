# ethics-check-ri — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ri.py`, `tools/jurisdictions/ri.py`). **Status: Complete.** Full texts cover conduct, discipline, admission and ethics opinions. This measures category coverage. Check the limits below for omitted series and updates.

## December 16, 2026 review

Added `references/competence-order.md` and `references/numbered-2025-26.md`. Reviewed the court search results in a browser through the first 2024 item. Downloaded 29 court-hosted opinions and the June 17 order with both attachments serially from public PDF paths. The prior rights review below applies to the same court and Panel. The court’s site did not show an express redistribution license.

Rebuild with `python3 -I tools/build_series.py ri <pdf-dir> <references-dir>` using the linked filenames and saving the amendment as `Order-2026-06.pdf`. SHA-256 values in the builder pin all 30 PDFs. The builder compares printed opinion identifiers with the listed files, preserves the printed issue dates and records the court listing dates separately. The 2025-15 listing differs by three days. The December 9 subject index omits 2026-13 and 2026-14.

The five base references were reproduced byte-for-byte from the December archive before updating their coverage notes. The builders now include the updated notes. The analysis and source links in `references/series-review.md` are separately maintained.

## Sources

All from the Rhode Island Judiciary, `https://www.courts.ri.gov`, retrieved 2026-12-09 with `curl`, one request at a time, client name `Mozilla/5.0 (compatible; research-client)`.

| Reference file | Source | Edition stamp | Contents |
|---|---|---|---|
| `references/rpc.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article5.pdf` | "Revised October 2023" on every page | Article V: preamble, scope, 61 rule headings (1.0 to 9.2), commentary |
| `references/disciplinary-procedure.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article3.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-DisciplinaryBoard.pdf` | "Revised November 2023"; "Revised October 2023" | Article III, 24 rules; Disciplinary Board Rules of Procedure, 3 sections |
| `references/admission-discipline.md` | `/Courts/SupremeCourt/Documents/Supreme-Rules-Article2.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-Article4-2.pdf` | "Revised January 6, 2026"; "Revised March 11, 2026" and "Revised March 16, 2026" | Article II, 13 rules; Article IV, 3 rules |
| `references/opinions-index.md` | `/attorney-resources/Documents/EthicsIndex.pdf`; `/Courts/SupremeCourt/Documents/Supreme-Rules-EthicsAdvisoryPanel.pdf`; list page `/attorney-resources/Pages/EthicsAdvisoryGeneralOpinions.aspx` | "Revised December 10, 2026"; "Revised June 2024" | Table of 8 General Informational Opinions; Subject Index of Opinions (numbers by topic); Panel Rules 1 to 8 |
| `references/opinions-full.md` | `/attorney-resources/Documents/Ethics_General_Opinion<N>.pdf`, N = 1, 2, 3, 4, 6, 7, 8, 9 | dates printed on each opinion (1990 to 2023) | 8 General Informational Opinions, full text |

Method: embedded PDF text via `pdftotext -layout`; page numbers and per-page revision stamps removed; markers added. The Ethics Advisory Panel page links a second copy of Article V (`/attorney-resources/Documents/Supreme-Rules-Article5_oct 2023.pdf`); it is byte-identical to the one used.

## Rights check (2026-12-09)

- `https://www.courts.ri.gov/robots.txt` disallows `/*AllItems.aspx` and `/Lists/` only. Nothing fetched falls under those paths.
- No terms-of-use or copyright page was found in the site's navigation.
- The rules are Supreme Court Rules, published by the court.
- The opinions are issued by the Rhode Island Supreme Court Ethics Advisory Panel, which Article V, Rule 9.1 says "shall be appointed by the Supreme Court". The issuer is a court body. The `ribar.com` site (the bar association) was not used; only its robots file was read.

## Known gaps and cautions

1. Numbered opinions before 2025 remain external. The subject index provides older leads. The supplemental texts supersede the original coverage headers.
2. The Subject Index gives opinion numbers under topics, with no dates, titles or holdings. It is a finding aid, not authority.
3. The court marks General Informational Opinion No. 5 withdrawn.
4. Older General Informational Opinions quote rules as numbered when issued (for example No. 6 quotes a withdrawal rule as Rule 1.17).
5. Article V has no table of contents; completeness was checked by unbroken numbering only.
6. The source text of Rule 9.1 reads "abided by the Rhode of Professional Conduct"; it is reproduced as printed.
7. The June 2026 order supplements the October 2023 text. Other amending orders require separate review. Not on file: Rhode Island General Laws, the other Articles of the Supreme Court Rules, case law.

## Verification

- Article V: 61 rule headings found; the numbers run 1.0 to 1.19, 2.1 to 2.4, 3.1 to 3.9, 4.1 to 4.4, 5.1 to 5.7, 6.1 to 6.5, 7.1 to 7.5, 8.1 to 8.5, 9.1, 9.2 with no gap.
- Article III rules 1 to 24, Article II rules 1 to 13, Article IV rules 1 to 3, Panel Rules 1 to 8, Board sections 1 to 3: each found in order.
- General Informational Opinions: the number and issue date in each file's heading matched the list page's number (8 of 8); 8 index rows, 8 full-text sections.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.

## December 16, 2026 source check

[Panel general opinions](https://www.courts.ri.gov/attorney-resources/Pages/EthicsAdvisoryGeneralOpinions.aspx) — General Opinion 5 is withdrawn. Keep general and numbered opinions separate. Reconcile the listing and signed date for 2025-15 and obtain earlier numbered texts from the Panel.

## December 20, 2026 source review

**Publication.** [Panel directory](https://www.courts.ri.gov/attorney-resources/Pages/Ethics-Advisory-Panel-default.aspx) — The court provides separate numbered, general and subject indexes. Search the 29 entries in numbered-2025-26.md as well as the eight general entries. Verify the series and issuer before treating two matching numbers as the same opinion.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 997 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1191 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2671 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Panel subject index](https://www.courts.ri.gov/attorney-resources/Documents/EthicsIndex.pdf) — The December 10 index adds 2026-13 and 2026-14 under CLIENT FILE/PROPERTY. Read the two numbered texts before drawing a Rule 1.16 conclusion.

Rebuilt from six judiciary rule publications and the revised index. The 29 numbered opinions and eight general informational opinions remain separate series. Subject labels identify leads only.

[December 20 comparison and supplementary sources](references/source-review.md) · Compare a former client’s file request with the actual facts and limits in numbered-2025-26.md. For a production dispute read Superior Court Civil Rule 26 with Evidence Rules 501 and 502. Establish underlying privilege separately.

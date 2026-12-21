# ethics-check-id — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_id.py`, `tools/build_id_twocol.py`, `tools/jurisdictions/id.py`). **Status: Complete** (conduct rules, discipline rules, admission rules and ethics opinions all on file), with the caution that the opinion text is uncorrected character recognition from scanned pages.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Idaho State Bar, "Idaho Rules of Professional Conduct", https://isb.idaho.gov/wp-content/uploads/IRPC-acc.pdf (page https://isb.idaho.gov/bar-counsel/irpc/ says "These rules are current as of March 9, 2026.") | Preamble, Scope, 59 rules (1.0 through 8.5, including 1.16A) with Commentary |
| `references/admission-discipline.md` | Idaho State Bar, "Idaho Bar Commission Rules (Full Text)", https://isb.idaho.gov/wp-content/uploads/IBCR-acc-1.pdf (no edition date printed; PDF created November 4, 2026) | Sections I-IV and VI-XIII, 129 rules |
| `references/disciplinary-procedure.md` | Same PDF | Section V, Rules for Review of Professional Conduct, 26 rules (500-525) |
| `references/opinions-index.md` | Idaho State Bar, "Formal Ethics Opinions of the Idaho State Bar", https://isb.idaho.gov/bar-counsel/formal-opinions/ | 136 rows: number, year, publisher's description, publisher's note, PDF address |
| `references/opinions-full.md` | One PDF per opinion, https://isb.idaho.gov/wp-content/uploads/bc_fo_NNN.pdf | Text of all 136 opinions |

All retrieved 2026-12-09 with `curl`, one request at a time.

Method. The two rule PDFs are set in two columns. `pdftotext -layout` interleaves the columns and plain `pdftotext` follows a scrambled order (for example it put Rule 6.5 before Rule 6.4), so `tools/build_id_twocol.py` finds the gutter on each page and extracts the left column, then the right column, with `pdftotext -layout` cropped to each column; lines that span the page are read in place. Page numbers and the tables of contents were removed and markers added. The opinion PDFs are single-column scans; their embedded text layer was extracted with `pdftotext -layout` and not corrected.

## Rights check (2026-12-09)

- `https://isb.idaho.gov/robots.txt` allows all paths. The site carries no terms of use of its own; its footer links to the State of Idaho's privacy policy and "Legal Notices" (https://www.idaho.gov/about-us/legal-notices/), which covers trademarks and a copyright-complaint procedure and does not restrict reuse of the site's content.
- The bar's "About Us" page states: "The Idaho State Bar (ISB) is a self-governing state agency of Idaho." The rules are adopted by order of the Idaho Supreme Court. The formal opinions were issued by a committee of that agency and by its Board of Commissioners. On that basis rules and opinions are bundled.

## Known gaps and cautions

1. **Opinion text is uncorrected character recognition.** The publisher's PDFs are scans of typewritten pages (the page calls them "archived pdfs ... uploaded to our website before 2017"). Errors such as "Mayan attorney" for "May an attorney" are in the publisher's text layer and were left alone. Check wording against the PDF before quoting. The list notes Opinion 81 as "Page missing".
2. **Opinions are old.** They run from 1944 to 1999; the publisher says most do not address the current rules. The publisher's notes (obsolete, disavowed, superseded, overrules) are carried into the index and under each heading.
3. **Bar Commission Rules edition.** No date is printed on the document. Section V states its own effective date (July 1, 2008) and Rule 102 refers to November 1, 1986 "and as subsequently amended".
4. **Duplicate passages in the source.** The Bar Commission Rules PDF prints the same text in both columns at the end of Sections VI, VII and VIII (Rule 614(a) through Rule 616, Rule 708, Rules 808-809). Kept as printed.
5. The rules PDF's table of contents page and the Bar Commission Rules' three contents pages and title block were not carried over.
6. Not on file: Idaho Code provisions on attorneys, Idaho Supreme Court orders and decisions, the per-section PDFs of the Bar Commission Rules (the full-text PDF was used), Idaho Code of Judicial Conduct.

## Verification

- Rule headings in `rpc.md`: 59 found, equal in number and order to the source's table of contents.
- Bar Commission Rules: 155 rule headings found, equal to the 155 in the source's table of contents; 13 sections.
- Word-for-word check: every word of `pdftotext` output for the rule PDFs (from the first body page) was compared as a multiset against the reference files. The only differences were page numbers, words hyphenated across line ends, and the Bar Commission Rules title block.
- Opinions: 136 list rows, numbers 1-136 with no gaps; 136 PDFs downloaded, each with a text layer; 136 sections in `opinions-full.md`.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against Idaho Supreme Court rule orders; proofreading of the opinion text against the page images.

## December 20, 2026 source review

**Comparison.** [Formal Opinion 81](https://isb.idaho.gov/wp-content/uploads/bc_fo_081.pdf#page=1) — The opinion and [conduct rules](https://isb.idaho.gov/wp-content/uploads/IRPC-acc.pdf) PDFs matched the archived files byte for byte. The opinion PDF jumps from printed page 2 to page 4. The local OCR cannot establish the missing reasoning. Obtain page 3 before relying on the conclusion and check the remaining scans individually.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1129 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1469 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 3439 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Supreme Court amendments](https://isb.idaho.gov/wp-content/uploads/Amendments-IBCR-202218219226-and-IRPCs.pdf) — The December 17 amendments to IRPC 1.2, 1.4, 1.14, 1.16 and 7.2 take effect February 1, 2027. Check the separate 2028 CLE transition.

Rebuilt both bar compilations and checked the effective clauses on the last page of each of the three signed orders. The 136 archived opinions retain their publication dates.

[December 20 comparison and supplementary sources](references/source-review.md) · For a client with decision-making concerns, select the conduct date before reading Rule 1.14. The same order covers IBCR 202, 218, 219 and 226. A second order changes 217(j) on February 1, 2027. The 402 and 404 order applies from January 1, 2028 to each full three-year reporting period thereafter. Read the signed markup before quoting.

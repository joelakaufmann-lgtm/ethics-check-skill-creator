# ethics-check-wv — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_wv.py`, `tools/jurisdictions/wv.py`). **Status: Partial.** Conduct rules with comments, disciplinary procedure and admission rules are on file in full. Legal Ethics Opinions are indexed but no opinion text is bundled.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Supreme Court of Appeals of West Virginia, West Virginia Judiciary site, https://www.courtswv.gov/legal-community/court-rules/west-virginia-rules-professional-conduct | 59 rule headings (Rule 2.2 marked deleted), Preamble, Scope, comments. No edition date printed; the page states comprehensive amendments effective January 1, 2015. |
| `references/disciplinary-procedure.md` | Office of Lawyer Disciplinary Counsel, https://wvodc.org/lawyer-disciplinary-procedure (the court's rules page links here) | 92 rule headings, Rules 1 to 6.8. No edition date; latest amendment note seen: order entered December 16, 2024. |
| `references/admission-discipline.md` | West Virginia Judiciary site, https://www.courtswv.gov/legal-community/rules-for-admission | 33 rules, Rule 1.0 to Rule 10.5. No edition date. |
| `references/opinions-index.md` | Office of Lawyer Disciplinary Counsel, https://wvodc.org/Legal-Ethics-Opinion | 112 list entries: identifier and title as printed, and address. |

Method: web pages downloaded directly with a generic client, one request at a time; HTML converted to text with `tools/common.py`; markers added. Retrieved 2026-12-09.

## Rights check (2026-12-09)

- courtswv.gov: robots file restricts only administrative and search paths. Terms of use (https://www.courtswv.gov/terms-use) contain a security notice and a disclaimer, including "Copies of Court opinions and rules are not the official versions of Court opinions and rules"; no restriction on reuse was found.
- wvodc.org: robots file is empty. No terms of use page was found; the footer says the information "is provided for your use and convenience" and disclaims liability for errors. The rules are rules of the Supreme Court of Appeals. The Lawyer Disciplinary Board is established by the Supreme Court of Appeals (Rule 1 of the Rules of Lawyer Disciplinary Procedure), so its opinions could be bundled under the library's rule; they were not, for the reason below.

## Known gaps and cautions

1. **No opinion text.** All 111 PDF files on the official list were downloaded and every one is an image scan with no text layer. Machine reading of scans is not verbatim text, so none was bundled. One entry (L.E.O. 2009-02) links to a file-sharing page and was not fetched.
2. **Opinion status.** The list gives no status column. Some entry titles state a status (a 2012 Board order vacating prior opinions; entries marked eliminated, withdrawn or no opinion issued). Which opinions the 2012 order vacated is not on file.
3. The court's page prints no edition date for the conduct rules. The court's Recent Rules Orders page (read 2026-12-09) listed no order amending them; the archived orders page was not read.
4. Not on file: State Bar Bylaws and Administrative Rules (amended by orders in 2026 according to the Recent Rules Orders page), Standards of Professional Conduct, Rules of the West Virginia Judicial and Lawyer Assistance Program, West Virginia Code provisions, case law.
5. The home page of wvodc.org also links two items labelled "Formal Opinion" (dated 3.5.25 and 7.22.26) that are not on the Legal Ethics Opinions list; they were not classified or fetched.

## Verification

- All 59 rule numbers in the page's table of contents were matched to a heading; the admission rules' 33 table-of-contents entries equal the 33 body headings.
- Opinion index rows (112) equal the links on the official list.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison of the web copies against the official printed rules or the court's individual rule orders.

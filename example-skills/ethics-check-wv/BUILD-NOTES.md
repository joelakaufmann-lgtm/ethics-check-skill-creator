# ethics-check-wv — Build Notes

Built 2026-12-09, expanded 2026-12-16 with `ethics-check-skill-creator` (`tools/build_wv.py`, `tools/jurisdictions/wv.py`). **Status: Complete.** Conduct rules with comments, disciplinary procedure and admission rules are on file in full. All 112 files on the captured Legal Ethics Opinions list are searchable. Complete describes coverage of the four core categories only. The OCR is uncorrected.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Supreme Court of Appeals of West Virginia, West Virginia Judiciary site, https://www.courtswv.gov/legal-community/court-rules/west-virginia-rules-professional-conduct | 59 rule headings (Rule 2.2 marked deleted), Preamble, Scope, comments. No edition date printed; the page states comprehensive amendments effective January 1, 2015. |
| `references/disciplinary-procedure.md` | Office of Lawyer Disciplinary Counsel, https://wvodc.org/lawyer-disciplinary-procedure (the court's rules page links here) | 92 rule headings, Rules 1 to 6.8. No edition date; latest amendment note seen: order entered December 16, 2024. |
| `references/admission-discipline.md` | West Virginia Judiciary site, https://www.courtswv.gov/legal-community/rules-for-admission | 33 rules, Rule 1.0 to Rule 10.5. No edition date. |
| `references/opinions-index.md` | Office of Lawyer Disciplinary Counsel, https://wvodc.org/Legal-Ethics-Opinion | 112 publisher labels, PDF links, page counts and selected status checks. |
| `references/opinions-full.md` | Same list, linked PDFs | 488 pages of OCR with page markers and a SHA-256 for each PDF. |

Method: web pages downloaded directly with a generic client, one request at a time; HTML converted to text with `tools/common.py`; markers added. Retrieved 2026-12-09 except for the public file linked for 2009-02 (2026-12-16).

## Rights check (2026-12-09)

- courtswv.gov: robots file restricts only administrative and search paths. Terms of use (https://www.courtswv.gov/terms-use) contain a security notice and a disclaimer, including "Copies of Court opinions and rules are not the official versions of Court opinions and rules"; no restriction on reuse was found.
- wvodc.org: robots file is empty. No terms of use page was found; the footer says the information "is provided for your use and convenience" and disclaims liability for errors. The rules are rules of the Supreme Court of Appeals. The Lawyer Disciplinary Board is established by the Supreme Court of Appeals (Rule 1 of the Rules of Lawyer Disciplinary Procedure), and Rule 2.16(c) requires publication of formal opinions. This build follows the library’s policy for materials of a court-established body. No express reuse license was found. Prior committee items in this official series are historical materials.

## Known gaps and cautions

1. **Search text.** The 112 scans include an order and non-opinion notices. OCR may corrupt dates, wording and names. Some scans include adjacent material. Verify each relevant page in the linked original. The scan for 2015-03 lacks the appendix it references. Consult the separate 98-02 file.
2. **Status.** The 2012 order vacates eight items listed in the new index notes. The list labels September 14, 2012 as entry, but p. 2 identifies that as approval and September 24 as entry. The list does not supply a comprehensive subsequent history.
3. The court's page prints no edition date for the conduct rules. The court's Recent Rules Orders page (read 2026-12-09) listed no order amending them; the archived orders page was not read.
4. Not on file: State Bar Bylaws and Administrative Rules (amended by orders in 2026 according to the Recent Rules Orders page), Standards of Professional Conduct, Rules of the West Virginia Judicial and Lawyer Assistance Program, West Virginia Code provisions, case law.
5. The home page of wvodc.org also links two items labelled "Formal Opinion" (dated 3.5.25 and 7.22.26) that are not on the Legal Ethics Opinions list; these are ABA opinions 515 and 524 and are outside the West Virginia list.

## Verification

- All 59 rule numbers in the page's table of contents were matched to a heading; the admission rules' 33 table-of-contents entries equal the 33 body headings.
- All 112 publisher labels and addresses are checked against the frozen download list. The 112 distinct PDFs are checked against their inventory. All 488 pages have nonempty OCR. Visually checked the September 2012 order, 2015-03 and the 2009-02 cover. Remaining OCR has not been proofread.
- Rebuild from the original four HTML inputs with `src/leo/list.json` (URL and label pairs) and `src/leo/leo_0.pdf` through `leo_111.pdf` in chronological list order, newest first. Run `python3 -I tools/build_wv_opinions.py PATH/TO/src/leo` to generate the private OCR cache (Poppler grayscale, 230 dpi, Tesseract 5.5.2 English), then `python3 -I tools/build_wv.py PATH/TO/src PATH/TO/references`. Keep the frozen OCR cache for exact replay across engine versions. No PDFs or raw HTML are redistributed.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison of the web copies against the official printed rules or the court's individual rule orders.

## December 16, 2026 source check

[Disciplinary Counsel opinion scans](https://wvodc.org/Legal-Ethics-Opinion) — Read the scan before quoting any OCR. Check the eight vacated items and reconcile the dates on the 2012 order. Confirm the requesting lawyer and forum before assigning weight under Rule 2.16.

## December 20, 2026 source review

**Publication.** [Board directory](https://wvodc.org/Legal-Ethics-Opinion) — Under the Board’s explanation of Rule 2.16, distinguish the effect on the hearing panel in a subsequent proceeding involving the requesting lawyer from the advisory role before the Supreme Court of Appeals. Use the chronological and subject indexes to locate the same record. Confirm the text from the scan and check later vacatur before quoting. Historical citations may point to a different rule edition.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 369 |
| Current clients | [Rule 1.7](references/rpc.md) · line 424 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 821 |

Check the applicable edition and later amendments.

## U.S. rebuild

[No. 25-810](https://www.courtswv.gov/sites/default/pubfilesmnt/2026-07/25-810%20Approval%20Order.pdf) — The June 26 order and clean admission rules both show 36 months. Rule 3.2(d) measures from the general exam and Rule 4.4 from the motion application.

Rebuilt the three court collections for conduct, admission and lawyer discipline. The clean text resolves the deleted 25-month wording in the order. State Bar bylaws and administrative rules remain separate.

[December 20 comparison and supplementary sources](references/source-review.md) · For admission on motion check whether use of an out-of-state score was requested and timely notice given. Keep Board discretion separate from the examination route. Verify the effective date for transition cases.

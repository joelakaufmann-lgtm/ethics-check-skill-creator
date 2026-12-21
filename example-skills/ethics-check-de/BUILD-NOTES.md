# ethics-check-de — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_de.py`, `tools/jurisdictions/de.py`). **Status: Complete by category.** Conduct rules with comments, disciplinary procedure, and admission and related rules are on file. JEAC 2004-2 and 2026-1 address entering judicial office. The Delaware State Bar Association's opinions are listed by number with links.

## Sources

Rules: Delaware Judiciary, `https://courts.delaware.gov/rules/` and `https://courts.delaware.gov/bbe/rules.aspx`; each file is `https://courts.delaware.gov/forms/download.aspx?id=<id>`. Retrieved 2026-12-09 with `curl`, one request at a time, client name `Mozilla/5.0 (compatible; research-client)`.

| Reference file | Document (id) | Edition information | Contents |
|---|---|---|---|
| `references/rpc.md` | Delaware Lawyers' Rules of Professional Conduct with comments (160568) | No date printed. Embedded file title "Microsoft Word - Lawyersˇ Rules of Professional Conduct_as amended through 11-18-25". Latest history note in the text: "effective Nov. 20, 2025" (Rule 1.15) | Preamble, 62 rule headings (2.2 and 3.10 deleted), 59 comment sections |
| `references/disciplinary-procedure.md` | Delaware Lawyers' Rules of Disciplinary Procedure (160798) | Printed "Effective March 9, 2000, as amended through October 8, 2025" | Rules 1 to 28 and 22.1 |
| `references/admission-discipline.md` | Rules of the Supreme Court (174928), Part V only | No date printed. Embedded file title "Microsoft Word - SC Rules_as amended through 2-2-26.docx" | Rules 51 to 74 (26 headings) with forms |
| same | Board of Bar Examiners Rules (182618) | Printed "(As amended through September 12, 2023)" | 45 rule headings |
| same | Delaware Rules for Continuing Legal Education (160618) | File title "...as amended through 10-8-25" | Rules 1 to 11 |
| same | Lawyers' Fund for Client Protection Rules (32698) | File title "...as adopted 11-18-25" | Rules 1 to 8 |
| same | Rules of the Unauthorized Practice of Law Subcommittee (160788) | Printed "Revised, effective Sept. 12, 2017." | Rules 1 to 28 |
| same | Principles of Professionalism for Delaware Lawyers (39428) | Text says adopted "effective November 1, 2003" | Full text |
| `references/opinions-index.md` | Delaware State Bar Association, "Ethics Index", https://www.dsba.org/publications/ethics-opinions-index/ | Page as of 2026-12-09 | 80 opinion numbers (78 with links); no text |

Method: embedded PDF text via `pdftotext -layout`; page numbers, running page headers and the conduct rules' previous/next navigation lines removed; markers added.

## Rights check (2026-12-09)

- `https://courts.delaware.gov/robots.txt` disallows a short list of individual files under `/opinions/` and one Superior Court PDF; nothing fetched is on it.
- `https://courts.delaware.gov/terms.aspx` (Terms of Use) is a disclaimer and privacy statement. It contains no restriction on reuse or on automated access. It notes that rules are updated and the site may lag.
- The rules are rules of the Delaware Supreme Court and its arms, published by the court.
- **Case annotations omitted.** The court's copy of the conduct rules prints "NOTES TO DECISIONS" (case annotations) after 39 rules and a subject index at the end. The document does not say who wrote them. Because they look like publisher-written editorial matter rather than court-adopted text, they were left out (4,876 lines). Rule text, history notes, comments, and the short "Cross references" and "Revisor's note" lines are kept.
- **Opinions.** The Committee on Professional Ethics is a standing committee of the Delaware State Bar Association, a bar association; its page states "The DSBA Ethics Committee is NOT an arm of the Supreme Court of Delaware". `https://www.dsba.org/robots.txt` allows general access. The site's footer reads "Copyright © 2025 Delaware State Bar Association, All Rights Reserved"; its policies page (https://www.dsba.org/about-the-dsba/privacy-policy/) has a privacy policy and no reuse terms. The opinion PDFs sit on `media.dsba.org` and `media1.dsba.org`, whose robots files answered 403, so their rules for automated access could not be read. Result: no opinion file was downloaded; the index bundles opinion numbers, the rule references the publisher prints beside them, and the publisher's links. The publisher's summaries are not copied.

## Known gaps and cautions

1. **No State Bar Association opinion text.** 80 opinion numbers are listed (1979-3 to 2021-1); two of them (1983-2, 1998-2) have no link on the publisher's page. For eight rows (those two and six others) the rule references could not be separated from the summary, and the row says "see the index page". The links were not tested.
2. The index page says the Committee issued no opinions for 2002, 2005 and 2012 to 2020.
3. **No case annotations**, as explained above. Delaware disciplinary decisions are not on file.
4. The conduct rules print no edition date; the "as amended through 11-18-25" label comes from the file's embedded title.
5. In the CLE Rules, the PDF text runs the heading "Rule 5. Compliance." onto the end of the preceding paragraph; the marker sits above that line and the line is left as extracted.
6. The Board of Bar Examiners Rules print "Rule 20-22. Deleted." and "Rule 23-27. Deleted."; those numbers have no markers.
7. Not on file: Supreme Court Rules outside Part V, the Delaware Code, the Supreme Court's amendment orders, the Code of Judicial Conduct, the Office of Disciplinary Counsel's digest of lawyer discipline.

## Verification

- Conduct rules: the 62 rule numbers in the list at the front of the document matched the 62 rule headings in the text, in the same order.
- The court's rules page lists two orders under the conduct rules (ids 311788 and 297268). Both were downloaded and read for their dates: the first is dated November 18, 2025 with amendments "effective November 20, 2025"; the second is dated July 14, 2025. The bundled text carries history notes with both effective dates (Rules 1.15 and 5.5).
- Disciplinary Procedure: Rules 1 to 28 found in order, plus 22.1. The October 8, 2025 order (id 308138) was checked again on December 16, 2026.
- Other rule sets: headings found in rising order as listed in the table above.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Targeted review on December 16, 2026. The [July 14 order, ¶ 2, pp. 4–5](https://courts.delaware.gov/forms/download.aspx?id=297268) and the consolidated Rule 5.5(d)(1) require attention to Rule 55.1 as a whole. The PDF strikes the narrower subsection reference. Use the clean text for quotations.
- The [October 8 order, ¶¶ 3–5](https://courts.delaware.gov/forms/download.aspx?id=308138) and the consolidated disciplinary Rule 22.1(a) distinguish administrative suspension, including the July 1 trigger and service on ODC. Compared Rule 1.15 comment [7] and the November 20 effective date with the [November 18 order, ¶¶ 4 and 6 and attachment](https://courts.delaware.gov/forms/download.aspx?id=311788). These checks do not establish currency of every provision.

## Needed to complete

A browser-saved copy of the DSBA opinion PDFs would not by itself allow bundling: the Association's permission or a stated reuse licence is also needed.

## December 16, 2026 source check

[Supreme Court amendment, paragraph 2](https://courts.delaware.gov/forms/download.aspx?id=297268) — Compare the redline in Rule 5.5(d)(1) with the clean reference to Rule 55.1 as a whole. Obtain the applicable Bar opinion from its publisher and confirm reuse rights.

## Opinion reuse review

[Delaware State Bar Association Committee on Professional Ethics](https://www.dsba.org/sections-committees/standing-committees/professional-ethics/) — The association distinguishes its committee from the Supreme Court. Keep the 80 opinion numbers as locators pending reuse permission. The restriction on advisory opinions by the court’s unauthorized practice board concerns a different body.

## Authority and scope review

[Delaware Public Integrity Commission 00-09](https://depic.delaware.gov/wp-content/uploads/sites/48/2024/12/1991-2023-Personal-or-Private-Interest.pdf) — For a government board adviser whose own lawyer appears before the board, compare the discussion at 00-09 with current conflict rules. Under 29 Del. C. § 5807(d)(4) the Commission publishes summaries. These do not establish the complete advice or rights to reprint the separate DSBA series.

## December 16, 2026 · Additional sources and reuse

[JEAC 2026-1 and 2004-2](references/public-advisories.md) are [court-published advisory opinions](https://courts.delaware.gov/jeac/). [Court on the Judiciary Rule 18](https://courts.delaware.gov/jeac/rules.aspx) specifies the voting and publication process, and gives the relying requester a limited evidentiary use. These are judicial ethics texts for lawyers entering judicial office. The remaining firm’s responsibilities and the DSBA opinion series require separate checks. The [court access notice](https://courts.delaware.gov/robots.txt) does not list these forms as excluded. Use the 2026 source image to verify the redactions and Rule 2.11 language. The 2004 publication predates renumbering.

The project treats the identified rulings as official texts under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This limited assessment does not grant a licence to the issuing site, other opinions, editorial material or private bar guidance. Consult the original before quoting and verify current law and subsequent treatment.

The [offline builder](https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator/blob/a3d259b5b40f9f3e5bcd39c4bce84bd29e5247a0/tools/build_east26.py) checks the PDF editions. Verify all OCR, especially numbers, punctuation and omissions at redactions. The stage omits signature graphics. No attempt was made to identify requesters.

## Advisory opinion review

[Delaware JEAC 2026-1](https://courts.delaware.gov/forms/download.aspx?id=347998) — Compare JEAC 2004-2 before using this 2026 opinion about payment of fees after leaving a law firm for the bench. Check financial ties, case-specific disqualification and who may invoke Rule 18(c). The DSBA series remains external.

## December 20, 2026 source review

**Publication.** [November 18 order, ¶ 6](https://www.courts.delaware.gov/forms/download.aspx?id=311788) — The order addressing Rule 1.15 and the Lawyers’ Fund became effective November 20, 2025. For November 18–19 check the predecessor version. Compare subsequent fund and court rules separately.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1007 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1314 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2952 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Superior Court Rule 26(b) order](https://courts.delaware.gov/forms/download.aspx?id=345478) — For litigation funding from September 30, 2026, check repayment and control together. The order also renumbers the discovery protections.

Eight primary sources cover conduct, discipline, court rules and related bar authorities. The September 30 amendment concerns Superior Court civil discovery. Two named DSBA records still lack links in the recovered index.

[December 20 comparison and supplementary sources](references/source-review.md) · Read (b)(3)(A)–(B) in the signed order. Check contingent repayment, contractual control and the limited categories sought. Then address work product, privilege, client consent and professional independence separately. Use the markup in the original for old and new numbering.

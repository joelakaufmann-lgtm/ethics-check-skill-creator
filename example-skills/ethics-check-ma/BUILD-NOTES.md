# ethics-check-ma — Build Notes

Built 2026-12-10 with `ethics-check-skill-creator` (`tools/build_ma.py`, `tools/jurisdictions/ma.py`). **Status: Complete by category, public-service opinions only.** Conduct rules with comments, the bar discipline rule and the admission, registration and client-protection rules are on file in full. The December 20 update adds Chapters 1–5 of the Board of Bar Overseers rules. Three historical Massachusetts State Ethics Commission opinions on private practice and government service.

## Sources

One file supplies all rule text: the Massachusetts Trial Court Law Libraries' compilation "Massachusetts Rules and Orders of the Supreme Judicial Court", cover line "Including rule amendments effective August 1, 2026" (PDF title "Massachusetts Supreme Judicial Court Rules and Orders (Effective August 1, 2026)", author "Massachusetts Trial Court Law Libraries", 470 pages, file modified July 8, 2026). It is offered under "Downloads" on the court's Rule 3:07 page and on the rules list page, and is served at https://www.mass.gov/doc/massachusetts-supreme-judicial-court-rules-and-orders/download . Saved through the Chrome browser on 2026-12-10: 4,693,959 bytes, SHA-256 `9fbdc423414039eae62c95bde5ad40fe38e4bf05eea62ff224d42c3ae4193d45`. The hash computed in the page before saving and the hash of the saved file (`shasum -a 256`) are the same, and the build script refuses to run on a different file.

| Reference file | Contents | Characters of rule text |
|---|---|---|
| `references/rpc.md` | S.J.C. Rule 3:07: Preamble, Scope, 59 rule headings (Rules 1.0 to 8.5, with 1.15A; 2.2 reserved; 7.4 and 7.5 repealed), comments, each rule's "Rule History"; then the one-line repealed Rule 3:08 | 497,833 |
| `references/disciplinary-procedure.md` | S.J.C. Rule 4:01 (Sections 1 to 24 and 12A) and Rule 2:23 | 76,449 |
| `references/admission-discipline.md` | S.J.C. Rules 3:01, 3:02, 3:03, 3:04, 3:05, 3:06, 3:15, 3:16 (repealed), 4:02, 4:03, 4:04, 4:05, 4:06, 4:07, 4:08, 4:09 | 109,669 |
| `references/opinions-index.md`, `opinions-full.md` | Three historical State Ethics Commission opinions | Separate from court rules |

Method: `pdftotext -layout`; the form feed at each page end removed (the PDF has no running headers, footers or page numbers in its text); the PDF's single-character "fi" and "fl" ligature glyphs (2,811 in the whole file) written out as the two letters so the text can be searched; `##` markers added at each S.J.C. rule, each Rule 3:07 rule and each "Section N." heading. Line breaks are the PDF's. Nothing reworded.

Dates shown on the court's web pages on 2026-12-10: Rule 3:07 page, "Effective date: 06/01/2025"; Rule 4:01 page, "Effective date: 12/01/2024", updates "Amended October 3, 2024, effective December 1, 2024"; Rule 8.4 page, "Effective date: 07/01/2015"; the rules list page (https://www.mass.gov/law-library/massachusetts-supreme-judicial-court-rules), "Last updated: September 3, 2026". The latest dates in the bundled Rule Histories agree with the first two (Rule 3:07: effective June 1, 2025; Rule 4:01: effective December 1, 2024).

## Rights check (2026-12-10, read in the browser)

- `https://www.mass.gov/robots.txt` was read in full. For all agents it disallows `/core/`, `/profiles/`, `/admin/`, `/search/`, `/user/...`, `/media/*`, `/taxonomy/term/*`, `/node/*`, `/doc/courts-dwnld-*` and any address containing `?auHash=`; it disallows SemrushBot entirely. It names no AI agent. The rule pages and the address `/doc/massachusetts-supreme-judicial-court-rules-and-orders/download` are not disallowed; that address answered directly with the PDF, without redirecting. No disallowed address was opened.
- Mass.gov Terms of Use (https://www.mass.gov/massgov-terms-of-use) were read in full. They say that all material posted without a password "is public record", that "Most of the public record posted on Commonwealth websites can be copied and used for any purpose. For example, all judicial opinions and all laws and regulations are public record", and also that for material in which the Commonwealth holds copyright, "including the design, layout, and other features of Mass.gov, and most of the content on Mass.gov, the Commonwealth forbids any copying or use other than 'fair use'". They say nothing about automated access. This build treats rules adopted by the Supreme Judicial Court, with the comments printed with them, as law within the first statement. **That is a judgment, not something the terms say in so many words about court rules; a reviewer who reads the terms differently should replace the rule files with pointers.**
- The same page says "the Massachusetts Judicial Branch has its own Terms of Use and Site Policies that apply to its pages on Mass.gov". **That document was not found and so was not read.** No link to it appears on the terms page, the site policies page, the Rule 3:07 page, the Massachusetts Court System page, the court policies page or the Trial Court Law Libraries policies page; the site's search is disallowed by robots and was not used; two guessed addresses returned "Not found". The Trial Court Law Libraries' "Legal reference overview and disclaimers" page was read: it disclaims accuracy and completeness and says nothing on reuse.
- The compilation's own first page: the Law Libraries "make every effort to provide a current, accurate copy of the rules of court. However, this is not an official source for the rules".
- `https://www.massbbo.org/robots.txt` was read in full: "Allow: /" with one disallowed password path. The Board of Bar Overseers site carries "© 2026 Board of Bar Overseers & Office of Bar Counsel. All rights reserved." and shows no terms-of-use link on its Rules page. Its Rules page links the Rules of the Board of Bar Overseers as a PDF; the browser tool refused to return the result of fetching that address (three tries), nothing was saved, and the attempt was dropped. No material was taken from the site in that December 10 review. See the December 20 Board rules update below.
- No bar-association opinion is reproduced. The Commission series below has a separate statutory basis.

## Known gaps and cautions

1. **December 10 Board rules gap, addressed below for Chapters 1–5.** Published by the Board; linked from https://www.massbbo.org/s/rules (the link reads "Rules of the Board of Bar Overseers"). Board policies, also linked there, are not on file.
2. **No bar-association opinions**. Obtain the issuing bar’s terms and original document.
3. **IOLTA Guidelines: not on file.** The compilation prints only the line "IOLTA Guidelines (updated July 1, 2009)" at the end of Rule 3:07.
4. Not on file: Rules of the Board of Bar Examiners; S.J.C. Rules 3:09 to 3:14 (Code of Judicial Conduct, assignment of counsel, clerks' code and committees); Chapters One and Two of the S.J.C. rules except Rule 2:23; the Orders of the Supreme Judicial Court printed at the end of the compilation; the General Laws; case law.
5. The edition is "amendments effective August 1, 2026". The rules list page was last updated September 3, 2026, after the PDF was made. **Amendment orders after the edition date were not checked.**
6. The source is a law-library compilation that calls itself unofficial. The court's per-rule web pages (about 60 for Rule 3:07) were not read one by one; one page (Rule 8.4) was read and compared by eye with the bundled text, and its black-letter rule and seven comments matched.
7. Rule titles that the PDF sets on two lines (for example Rule 7.2) stay on two lines.

## Verification

- Rule 3:07: the 59 rule headings found were checked in the build against the table of contents on the court's Rule 3:07 page (57 rules) plus the repealed Rules 7.4 and 7.5; 57 "Comment" headings. Rule 4:01: Sections 1 to 24 and 12A all found, in order (the build asserts both).
- Every bundled rule block, with markers removed and white space ignored, was found as one unbroken run in the raw `pdftotext` output of the saved PDF (20 blocks, 0 failures).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison with Supreme Judicial Court rule orders; page-by-page comparison with the court's web pages; a bar-association opinion review.

## Public-service advisory rulings · December 16, 2026

[Three indexed rulings](references/opinions-index.md) and [their texts](references/opinions-full.md) cover EC-COI-80-45, 87-34 and 88-21. Consult the original links, issue dates and jurisdictional limits in the index. The Commission is bound on the terms in § 3(g) in subsequent proceedings concerning a good-faith requester who did not omit or misstate material facts, absent amendment or revocation. The [Mass.gov terms](https://www.mass.gov/massgov-terms-of-use) reserve rights in site content. The text here is limited to the actual administrative determinations. Exclude web summaries, graphics and unrelated material. These historical decisions require a current statutory and case-law check.

The project treats the State Ethics Commission rulings as official administrative rulings interpreting the ethics statute under [G.L. c. 268B, § 3(g)](https://malegislature.gov/Laws/GeneralLaws/PartIV/TitleI/Chapter268B/Section3). The basis is the [Copyright Office Compendium § 313.6(C)(2), pp. 37–38](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf), which addresses government edicts including administrative rulings. This assessment is limited to the ruling text. It grants no rights to privately authored material or other website content. Check the statutory scope before using a ruling and consult the relevant bar and lawyer conduct rules separately.

Use the named originals and filenames in `tools/build_east33.py`. Rebuild into a new directory with `python3 -I tools/build_east33.py ma CAPTURES STAGE` and compare both files with the published references. Content checks cover the ruling text or source PDFs. They do not establish current status.

## December 16, 2026 source check

[Massachusetts Board of Bar Overseers rules](https://bbopublic.massbbo.org/web/f/BBORules.pdf) — The Board publishes separate procedural rules, including §§ 2.11–2.12 on admonition and a respondent’s demand for a hearing. Compare the PDF’s amendment date and later orders with the bundled SJC Rule 4:01 before calculating a deadline. Check republication terms before copying the Board’s compilation.

## Opinion reuse review

[Boston Bar Ethics Committee Opinion 2012-01](https://bostonbar.org/wp-content/uploads/2022/06/opinion-2012-1.pdf) — The committee discusses a prospective client’s consent to a referral-service callback. Identify who initiated the contact, how the referral was made and exactly what the client authorized, then compare the historical citation with the current Rule 7.3. The Boston Bar’s PDF is available to read, with no verified republication licence.

## Authority and scope review

[Massachusetts State Ethics Commission EC-COI-87-34](https://www.mass.gov/opinion/ec-coi-87-34) — Read this historical ruling about private work on a regulatory matter after government service with the current statute and Rule 1.11. Three Commission rulings are included as administrative determinations under G.L. c. 268B, § 3(g). No modern bar opinion series is included.

## December 20, 2026 source review

**Publication.** [SJC Rule 1.15](https://www.mass.gov/supreme-judicial-court-rules/rules-of-professional-conduct-rule-115-safekeeping-property) — The individual safekeeping page dates the January 11, 2024 amendment to September 1, 2024. A later update to the collection does not date every rule. Verify later court orders and the rule in force on the transaction date.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1197 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1574 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 3283 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Board rules](https://bbopublic.massbbo.org/web/f/BBORules.pdf) — Check §§ 2.11–2.12 and 3.15 separately. The index states December 1, 2024. Page 1 retains a 2022 heading. Confirm later orders before calculating time.

### December 20, 2026

- Fetched the [Trial Court compilation](https://www.mass.gov/doc/massachusetts-supreme-judicial-court-rules-and-orders/download) again. Its SHA-256 matched the December archive. Rebuilt all 59 conduct headings, 25 sections of 4:01, Rule 2:23 and sixteen other rules. The unofficial compilation retains its August 1, 2026 cover date. The [Rule 1.14 proposal](https://www.mass.gov/info-details/notice-inviting-comments-on-proposed-amendments-to-the-massachusetts-rules-of-professional-conduct-sjc-rule-307) and related comments to 1.2, 1.4 and 1.16 carry a February 12, 2027 comment deadline. Verify any adoption separately. Check 1.6 and 1.7 on confidentiality and conflicts and distinguish 1.15 property from 1.15A files.
- [Board Chapters 1–5](references/board-rules.md) contain 121 entries including eight reservations. Treated the court-approved rules as government edicts under S.J.C. Rule 4:01 § 5(3)(h) and Board § 1.1. Omitted the index, website, appendix, policies and decisions. Matched all headings to the index and transcribed printed p. 15 from the scan. Check the image, especially § 3.15. Compare § 2.12’s written demand within 14 days of service to 4:01 § 8. A petition answer has a different trigger and period.
- Newly retrieved three State Ethics Commission rulings. The extracted texts matched the previous content checks. These remain public-service authorities. Bar opinions remain external.
- Run `python3 -I tools/build_northeast_refresh.py ma INPUTS example-skills/ethics-check-ma/references --check` with Poppler and Python 3.10+. Use the compilation as `pdf/ma-sjc-rules-and-orders-20261210.pdf`, the Board PDF as `bbo.pdf`, and the three HTML files named in `tools/build_east33.py`. Replace the destination and flag with a new directory to generate six files.

# ethics-check-wy — Build Notes

Built 2026-12-09, expanded 2026-12-16 with `ethics-check-skill-creator` (`tools/build_wy.py`, `tools/jurisdictions/wy.py`). **Status: Complete by category, December 17, 2026.** Conduct rules, disciplinary procedure, admission rules, State Bar rules and contingent fee rules are on file. Includes LSC advice on Legal Aid of Wyoming and a limited judicial opinion extract.

## Sources

All from the Wyoming Judicial Branch court-rules pages (https://www.wyocourts.gov/court-rules/), each PDF linked from the page for its rule set.

| Reference file | Source PDF (under https://www.wyocourts.gov/app/uploads/) | Contents |
|---|---|---|
| `references/rpc.md` | `2026/06/WY-Rules-Prof-Conduct-Eff.-9-21-26.pdf` (140 pages). Latest order listed on the court's page: Rule 1.15, signed 7/21/2026, effective 9/21/2026 | Preamble, Scope, 61 rule headings (59 rule numbers; two versions of Rules 1.15 and 6.1), comments, 60 history notes, Appendix I |
| `references/disciplinary-procedure.md` | `2025/01/WYOMING-RULES-OF-DISCIPLINARY-PROCEDURE-1.pdf` (45 pages). Latest orders listed: effective 09/01/2019 | 37 rule headings (27 rule numbers; two versions of ten rules) |
| `references/admission-discipline.md` Part 1 | `2025/01/Rules-and-Procedures-Governing-Admission-to-the-Practice-of-Law-eff-8.12.26.pdf` (49 pages). Latest order listed: effective 8/12/2026 | 62 rule headings (43 rule numbers; two versions of 19 rules) |
| Part 2 | `2025/01/RULES-GOVERNING-THE-WYOMING-STATE-BAR-AND-THE-AUTHORIZED-PRACTICE-OF-LAW-Nov-2021-1.pdf` (13 pages) | 11 rule headings (two versions of Rule 8) |
| Part 3 | `2025/01/RULES_GOVERNING_CONTINGENT_FEES_FR_MEMBERS_OF_THE_WYOMING_STATE_BAR-1.pdf` (11 pages; a printer's proof stamped 03/02/16) | 7 rules and Attachments I to IV |
| Part 4 | [Supreme Court order on State Bar Rule 10](https://www.wyocourts.gov/app/uploads/2025/11/Order-Amending-Rule-10-for-the-Authorized-Practice-of-Law-Effective-Jan-2026.pdf) | Five PDF pages including the order, amendment and (a)–(j). Retrieved December 16, 2026. |
| `references/opinions-index.md`, `opinions-full.md` | See December 17 reconciliation below | LSC advice, a short judicial extract and external leads |

Method: the PDFs are typeset extracts of the Wyoming Court Rules volume. Printed lines were read with `pdftotext -bbox-layout`, which gives each line's position and height. Running headers and page numbers were dropped by position. Typographic ligatures were written as plain letters. `##` markers were added at each rule heading.

## Annotations left out

After many rules the PDFs print, in small two-column type, a "History:" note and then case annotations, editor's notes, cross references and law-review references. Those are a publisher's editorial notes, not court-adopted text, and nothing on the court's site addresses their reuse, so they were left out. The build recognizes them by type size and keeps the "History:" paragraph. Lines left out: 1,704 in the conduct rules, 8 in the disciplinary rules, 124 in the admission rules, none in the other two.

## Rights check (2026-12-09)

- `https://www.wyocourts.gov/robots.txt` read in full, including comments: it disallows `/app/uploads/protected/`, `/protected-files/` and search addresses; it allows the rest. The rule PDFs are under `/app/uploads/2025/` and `/app/uploads/2026/`, not the protected folder. The site footer reads "© 2026 Wyoming Judicial Branch"; no terms of use restricting the rules were found (the only policy linked is a social media policy). The rules are court-adopted.
- `https://www.wyomingbar.org/robots.txt` read in full (crawl delay 10 seconds; shop and admin paths disallowed). Two pages were fetched (home and "Ethics Help"). No list of formal ethics opinions was found.

## Known gaps and cautions

1. **State Bar series still external.** Whether the Wyoming State Bar publishes formal opinions was not confirmed.
2. **State Bar Rule 10.** Part 2 predates the order of November 25, 2025, effective January 26, 2026. Use Part 4 and check later amendments. The amendment adds nonprofit corporations and changes paragraph lettering from (c)–(i) to (d)–(j). The historical rule is retained for earlier conduct.
3. **Two versions of many rules** are printed by the source (see the table). Both are kept under the same marker.
4. **Contingent fee rules** come from a printer's proof; the forms in Attachments I to IV are flattened into lines. The court's separate scanned copy of the attachments (`2025/01/ContingentFees-1.pdf`) is not on file.
5. Not on file: Rules of the Board of Continuing Legal Education, Rules of Procedure Governing Unauthorized Practice of Law, Wyoming Rules for Fee Arbitration, client protection fund rules, Bylaws of the Wyoming State Bar, statutes, case law.
6. Tables inside rules (for example in Rule 1.15) are read line by line; check the source PDF for any table.

## Verification

- For each rule set the headings found in the text were compared with the PDF's table of contents, in order: 61 of 61, 37 of 37, 62 of 62, 11 of 11, 7 of 7 (the build asserts or prints this).
- The first line of every left-out block was reviewed; all are case-note catchlines, editor's notes or law-review references.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- For Part 4, save the order as `rule10-2026.pdf` in the source directory. The builder checks the digest, the five pages, the seven superseded paragraph letters and all ten current paragraph headings. Reviewed the marked pages against the rendered PDF. Underlining is removed and the struck letters omitted.
- Not done: comparison against all other individual amending orders; no check of the left-out annotations.

## Historical publication route · December 16, 2026

The [Wyoming Supreme Court order of July 10, 2003](https://www.wyocourts.gov/app/uploads/2025/01/bardis_2003071000-1.pdf) adopted a revised Disciplinary Code effective November 1 of that year. Page images 1 and 33 were checked against the publication. The text on printed page 32 refers to possible publication at the Board’s request in Wyoming Lawyer or another State Bar periodical. It does not establish that any particular opinion was published. The 2003 order, section 25 (printed page 32), addressed written Bar Counsel advice and distinguished the requester from another lawyer. Consult the cited historical source in BUILD-NOTES.md. The later disciplinary Rule 25 concerns expenses and costs. Establish which law governed at the time, who requested the advice, and whether a written opinion was approved before discussing reliance. Keep hotline advice separate. No Bar content is reproduced.

## December 16, 2026 source check

[Wyoming Rule 10 amendment effective January 26, 2026](https://www.wyocourts.gov/app/uploads/2025/11/Order-Amending-Rule-10-for-the-Authorized-Practice-of-Law-Effective-Jan-2026.pdf) — The older compilation omits nonprofit corporations from Rule 10(a). Check the order’s new subsection (c) for board composition, ownership, compensation and professional independence before applying Rule 5.4. The order supplies court text only and leaves advisory opinion coverage unresolved.

## Opinion reuse review

[Wyoming State Bar client-file retention guidance](https://www.wyomingbar.org/for-lawyers/lawyer-resources/client-file-retention/) — Check Rule 1.15A against the file type, client instructions and preservation duties. The Bar describes its Ethics Hotline as informational and nonbinding. No public series of formal lawyer opinions cleared for redistribution was verified.

## Authority and scope review

[Wyoming Supreme Court 2003 order, printed page 32](https://www.wyocourts.gov/app/uploads/2025/01/bardis_2003071000-1.pdf) — Historical section 25 describes written advice, Board approval and possible publication in Wyoming Lawyer. Distinguish the requester’s reliance from another lawyer’s. The later disciplinary Rule 25 addresses costs. Verify the operative authority before claiming a defense. No redistributable opinion series confirmed.

## Additional verification · December 16, 2026

[May 10, 1983, AGO 1983-008](https://wyoleg.gov/InterimCommittee/2019/05-20191024AGOpiniononCountyBoardRep.pdf) appears in Wyoming legislative committee materials. Read the opening question, then locate the particular board by name. The discussion of a weed and pest control district at the end is a useful comparison for statutory independence. Confirm who has authority to instruct counsel, how the entity was formed, whether litigation could put the two clients in opposition and who can consent. Compare the current enabling statute, public-lawyer restrictions and Wyoming Rules 1.7, 1.11 and 1.13 before advising.

Only a research pointer is provided. A formal opinion in a public meeting record alone did not establish permission or sufficient legal effect for republication. Confirm the scan before citing. This is separate from Bar Counsel advice.

See [the index](references/opinions-index.md) for the second locator, the rule version and the separate Attorney General lead. Searchable court materials confirmed the subject and limited reliance rule. The court’s access file returned HTTP 403, so no court copy was taken.

## Advisory opinion review

[Wyoming Judicial Ethics Advisory Committee 2016-03](https://www.wyocourts.gov/app/uploads/2025/02/201603.pdf) — Identify the municipal judge’s own court and the scope of the criminal defense practice. Compare the December 2025 version of Rule 6(d) before asserting good-faith reliance. The separate county-client question is addressed in AGO 1983-008. Both remain external.

## December 17 · practice supplement

[County-client guide](references/county-client.md) · checked the Legislature’s [eight-page scan of AGO 1983-008](https://wyoleg.gov/InterimCommittee/2019/05-20191024AGOpiniononCountyBoardRep.pdf), SHA-256 `3ca53cc245ba987e30f2ac5b16f7ef5af5fbcb6c1d99ed4144a759460d804596`. Its last page is blank. The file supplies research leads on the ten bodies on page 1. Only original questions and pinpoint references are included. No affirmative reuse basis was established for the letter. The Judicial Ethics Committee PDF for 2016-03 remained unavailable.

## Opinion source review

[Wyoming Attorney General, AGO 1983-008](https://wyoleg.gov/InterimCommittee/2019/05-20191024AGOpiniononCountyBoardRep.pdf) — Identify the public body, its enabling statute and who may direct or retain counsel. The 1983 scan distinguishes county agencies from a weed and pest district. Verify current law, reuse rights and the separate municipal-judge opinion 2016-03.

## Wyoming review · December 17, 2026

- [LSC Office of Legal Affairs AO-2017-003](https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions/advisory-opinion-2017-003) addresses representation by Legal Aid of Wyoming under a public contract. The [entire displayed opinion](references/opinions-full.md) includes the in-line note and all three signatories. Chrome supplied the rendered text. The [issuer’s terms](https://www.lsc.gov/terms-use) license LSC content under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The separately attributed file carries the same license and change notice. Its commercial reuse rights are unaffected by the software license. No logos or website interface material are included.
- [Source index](references/opinions-index.md) flags the two dates for AO-2017-003 and links the later treatment. The [Part 1610 guide](references/public-defense.md) includes the official [2025 federal text](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/pdf/CFR-2025-title45-vol5-sec1610-6.pdf) of § 1610.6. Check the subsection numbering and current restrictions. Rebuild both supplemental files with `tools/build_me_wy4.py`.
- The [published judicial advisory 2016-03](https://www.wyocourts.gov/app/uploads/2025/02/201603.pdf) was checked against the three-page court publication. The index quotes the first sentence of the conclusion for analysis, with a link and the scope of the following caveat. The full document remains external. The court’s [committee rules](https://www.wyocourts.gov/app/uploads/2025/01/Rules-of-the-WSC-Judicial-Ethics-Advisory-Committee-eff-Dec-2025.pdf) include a new Rule 6 effective December 1, 2025. No State Bar opinion or private publisher annotation was added.
- [Rule 1.15 order of July 21, 2026](https://www.wyocourts.gov/app/uploads/2026/07/Order-amending-Rule-1.15-of-the-Rules-of-Prof-Conduct-July-2026.pdf) sets September 21, 2026 as the effective date. In the two bundled versions, the earlier text names Equal Justice Wyoming Foundation and the later text names Wyoming Foundation for Civil Justice in nine locations. Normalizing line breaks, a split word, headings and history, this name change accounts for the textual differences. Retain both versions for dated conduct. Check any subsequent amendments and the original account tables.

## Coverage reconciliation

[Legal Services Corporation, Office of Legal Affairs, AO-2017-003](https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions/advisory-opinion-2017-003) — Check the public contract and the source of funding for Legal Aid of Wyoming. Compare the 2017 opinion’s citation with the 2025 text of 45 CFR § 1610.6. For a part-time municipal judge’s criminal defense practice, check the judge’s court and possible conflicts separately.

## December 20, 2026 source review

**Comparison.** [Court compilation, p. 1](https://www.wyocourts.gov/app/uploads/2026/06/WY-Rules-Prof-Conduct-Eff.-9-21-26.pdf?v=1786719132) — Both the court contents and the local rule file distinguish two versions of 1.15 at September 21, 2026. For September 20 start with the earlier text. For September 21 start with the replacement. Check 1.15A and later orders separately.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1033 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1322 |
| Safekeeping | [Rule 1.15](references/rpc.md) · lines 2968, 3288 |

Select the correct version at September 21, 2026.

## U.S. rebuild

[Wyoming Supreme Court Rule 1.15 order](https://www.wyocourts.gov/app/uploads/2026/07/Order-amending-Rule-1.15-of-the-Rules-of-Prof-Conduct-July-2026.pdf?v=1784914108) — The September 21, 2026 version names the Wyoming Foundation for Civil Justice. Rule 6.1(b) changed separately on August 17. The opinion collection remains limited to specific sources.

On December 20, 2026 the three primary references matched fresh extractions from all six court PDFs byte for byte. The [order review](references/order-review.md) records those PDFs and four additional orders. It maps 61 conduct headings to 59 numbers, preserving both texts for Rules 1.15 and 6.1. The 2024 nunc pro tunc order and Rule 5.5(c)(2) share the authorization clause. Verify the order for exact connective wording and punctuation. The 2026 bar admission order confirms the August 12 transition. Read the original scans for amendment marks. The December 17 LSC opinion and Part 1610 guide were reproduced from the archive. New retrievals matched all 5,420 non-whitespace characters of the LSC opinion, the quoted sentence in judicial advisory 2016-03 and the entire GovInfo PDF for the 2025 edition of 45 CFR § 1610.6. Other opinion leads remain unverified. This review does not certify a complete amendment history.

Run `python3 tools/replay.py ARCHIVE wy` with the saved publications under `ARCHIVE/wy/src`, then `python3 tools/build_western_refresh.py wy ARCHIVE/wy/src example-skills/ethics-check-wy/references --check`. The source table gives the input names and hashes, including the scanned Rule 6.1 order.

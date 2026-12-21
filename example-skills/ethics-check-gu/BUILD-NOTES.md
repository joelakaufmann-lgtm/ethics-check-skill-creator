# ethics-check-gu — Build Notes

Built 2026-12-09, expanded 2026-12-16 with `ethics-check-skill-creator` (`tools/build_gu.py`, `tools/jurisdictions/gu.py`). **Status: Complete by category, December 17, 2026.** Conduct rules, disciplinary rules and admission rules are on file. The 2011 CLE rule attachment is included as a historical search copy. One federal opinion on representation of Guam. No local advisory texts.

## Sources

All linked from the Supreme Court of Guam's rules page, https://guamcourts.gov/courts-council/supreme-court/rules-procedure .

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Judiciary of Guam, "Guam Rules of Professional Conduct", stamped "COL 12/21/2023", https://guamcourts.gov/sites/default/files/Guam_Rules_of_Professional_Conduct.pdf | Preamble, Scope, 58 rules (1.0 to 8.5). No comments. |
| `references/disciplinary-procedure.md` | "Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings", stamped "COL 05222024", https://guamcourts.gov/sites/default/files/GRLDEDP.pdf | Rules 1 to 34 (35 headings, including Rule 27.1). Appendix 1 omitted. |
| `references/admission-discipline.md` | "Guam Rules Governing Admission to the Practice of Law", updated through Promulgation Order No. 06-007-19 (October 15, 2026), https://guamcourts.gov/sites/default/files/GRGAPL_2026-10-16.pdf | Rules 1 to 9 (43 numbered sub-rules) and Appendix A. Appendices B and C omitted. |
| `references/admission-discipline.md` supplement | [Promulgation Order 11-004-01](https://guamcourts.gov/sites/default/files/Rule_re_Mandatory_Continuing_Legal_Education.pdf), Supreme Court of Guam | September 26, 2011 attachment, Sections 1–9 on PDF pp. 2–7. |

Method: embedded PDF text via `pdftotext -layout`; page numbers, per-page running titles and the "COL" date stamps removed; markers added. Lines holding only a number are removed by the shared cleanup, which also drops the footnote reference "1" printed on its own line on the title pages.

## Model text

The court's source note says the rules were "Adopted from the 2002 ABA Model Rules of Professional Conduct." Guam publishes its own full rule text, and that court publication is what is bundled. No text was taken from the American Bar Association. Appendix 1 to the disciplinary rules (the ABA Standards for Imposing Lawyer Sanctions, adopted by disciplinary Rule 34) is an ABA text and was left out.

## Rights check (2026-12-09)

Read: the robots file of guamcourts.gov (disallows administrative and system paths only; `/sites/default/files/` is not restricted) and the "Website Terms of Use" page. The terms state "All text, images, and content on this website are protected by U.S. and International copyright laws" and contain no term on automated access or reuse. The bundled files are rules promulgated by the Supreme Court of Guam. No bar-authored material is bundled. The Guam Bar Association site was not read.

## Known gaps and cautions

1. **No territorial lawyer advisory opinions verified.** None found on the court's site; disciplinary Rule 5(c) is headed "Advisory Opinions Prohibited". Whether the Guam Bar Association publishes opinions is not confirmed.
2. **Continuing education.** The September 26, 2011 order applies to the 2011 reporting year. Section 9 describes the original rule. Later amendments and current forms remain unverified. The cover page and the form mentioned in Section 4(b) are outside the transcription.
3. The four promulgation orders listed on the court's current promulgation-orders page (25-001-01, 26-001-01, 06-007-18, 26-002-01) do not concern the Rules of Professional Conduct. Orders from 2024 and the court's older list were not reviewed.
4. The rules document's contents list omits Rule 1.0 and Rule 1.18; both are in the text. Small typographical slips in the source are kept.
5. Not on file: most statutes and judicial decisions beyond the selected extracts, the ABA comments (not part of the court's publication).

## Verification

- The builder pins `gu_cle.pdf` in the source directory and checks the seven-page scan and nine section headings. Reviewed the page images, including the order cover, against the text layer. Corrected selected OCR discrepancies in the attachment including headings, the one-half symbol and January 31 dates. Remaining errors are possible. Use the image for any quotation.

- All 56 rule numbers in the rules' contents list were matched to a heading in the text, plus Rules 1.0 and 1.18; headings are in order. All 35 disciplinary-rule headings and all 43 admission sub-rule headings matched their contents lists.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the promulgation orders themselves.

## Additional sources checked December 16, 2026

[imputation](references/imputation.md) — Selected Supreme Court analysis of an actual conflict, imputation and withdrawal. Compare individual representation with office-wide imputation, screening and timing of withdrawal. Retrieve the entire decision for the facts and result.

Only judicial writings or court rules from the linked publications are included. Third-party summaries and annotations are excluded. Check the original text, extraction and later amendments before relying on this copy.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[Guam Promulgation Order 11-004-01 on continuing education](https://guamcourts.gov/sites/default/files/Rule_re_Mandatory_Continuing_Legal_Education.pdf) — Section 3(a) of this historical scan sets an annual ten-hour requirement for active members including two hours of ethics or professionalism. Check partial-year calculations against the image and verify amendments and exemptions before counting credits. The education order supplies no advisory opinions.

## Opinion reuse review

[Guam Bar Association’s 2019 regulatory report](https://guambar.org/sites/default/files/3242_20190607-FINAL-REPORT-GUAM-TO-COURT-1.pdf) — The report suggests forming a Bar committee to issue nonbinding advice. Verify whether the committee was formed and published any opinions. Distinguish the restriction on Regulation Counsel in disciplinary Rule 5(c). No public series with reprint terms was located.

## Authority and scope review

[People v. Crisostomo, 2026 Guam 4, ¶¶ 30–54](https://guamcourts.gov/sites/default/files/SupremeCourtOpinions/Opinion%20%282026%20Guam%204%29.pdf) — Trace the imputation analysis from appointed counsel to the alternate defender’s office. Compare the different role of the Attorney General in 2024 Guam 18. A judicial ruling cannot establish that a separate committee issued advice. No reusable Bar series was verified.

## Public source supplement · December 17, 2026

[Guam Compiler of Laws, 4 GCA chapter 15](references/public-service.md) · Chrome retrieved the compiler PDF marked May 5, 2026. Retained statutory text only for §§ 15203–15205, 15210 and 15401(a)(2), omitting annotations and running headings. No Commission text was copied. Compare with the separate GRPC coverage and check later law.

## Advisory opinion review

[Guam Compiler of Laws, 4 GCA chapter 15](https://col.guamcourts.gov/sites/default/files/04gc015_Q.pdf) — Before taking paid representation, check the employee’s authority, agency, duties and separation date. Section 15401(a)(2) addresses requester reliance. The Commission’s 2026-001 concerns a school fundraiser and supplies no lawyer opinion.

## December 17 · practice supplement

[Federal advice](references/opinions-full.md) · [Justice Department scan](https://www.justice.gov/sites/default/files/olc/opinions/1996/09/31/op-olc-v020-p0326_0.pdf) · federal government work, 17 U.S.C. § 105. The question is specific to Guam’s status as a client under federal post-employment law. Only that federal advisory fills the opinion category. No territorial committee advice was established. Verify OCR and current law. The [court extract](references/executive.md) covers [2024 Guam 18, ¶¶ 84–85](https://guamcourts.gov/legacydata/files/Supreme-Court-Opinions/images/2024Guam18.pdf) only. It is a declaratory judgment opinion. Court text only, excluding site material. Chrome captures and extraction boundaries are recorded in `tools/build_practice12.py`.

## Opinion source review

[U.S. Office of Legal Counsel, 20 Op. O.L.C. 326 (1996)](https://www.justice.gov/sites/default/files/olc/opinions/1996/09/31/op-olc-v020-p0326_0.pdf) — A former Navy lawyer proposed representing Guam in the same maritime litigation. Check participation and Guam’s status under 18 U.S.C. § 207. This federal opinion does not interpret Guam’s conduct rules. Read 2024 Guam 18 separately for conflicts within the territorial government.

## December 20, 2026 source review

**Publication.** [Order 11-004-01](https://guamcourts.gov/sites/default/files/Rule_re_Mandatory_Continuing_Legal_Education.pdf) — The CLE publication includes the 2011 promulgation order. Verify the image, later amendments and member class before calculating compliance. Check Rule 5(c) of the disciplinary rules separately for advisory authority.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 394 |
| Current clients | [Rule 1.7](references/rpc.md) · line 412 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 666 |

Check the applicable edition and later amendments.

# ethics-check-ar — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ar.py`, `tools/jurisdictions/ar.py`). **Status: Complete by category.** Conduct rules, disciplinary procedures and admission rules are on file in full. The association sources remain external.

Historical Attorney General advice on a lawyer-legislator’s financial interest, adopted by the Ethics Commission.

## December 16, 2026 supplement

The Arkansas Bar Association’s public ARKBAR document links identify advisory opinions 92-01, 94-01 and 95-01. Numbers and dates were checked against PDF headings. `references/advisory-leads.md` supplies these links and original research questions only. The association’s rights notice remains in place. No republication permission, current status or comprehensive archive has been established.

## Sources

All from the Arkansas Judiciary's Court Rules collection, https://opinions.arcourts.gov/ark/cr/en/nav_date.do . Each rule set has an item page `https://opinions.arcourts.gov/ark/cr/en/item/<id>/index.do` and a PDF at `https://opinions.arcourts.gov/ark/cr/en/<id>/1/document.do`. "Site date" is the "Rule Current To" date on the item page.

| Reference file | Rule set (item id) | Site date | Count |
|---|---|---|---|
| `references/rpc.md` | [Current] Arkansas Rules of Professional Conduct (1868), with Preamble, Scope and comments | 06/12/2025 (but see caution 1) | 58 rule headings, 1.0 to 8.5 |
| `references/disciplinary-procedure.md` | Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law (1883) | 06/12/2025 | 28 sections |
| `references/admission-discipline.md` | Rules Governing Admission to the Bar (1887) | 06/11/2026 | 18 rules, I to XVIII |
| | Rules for Minimum Continuing Legal Education (1888) | 06/12/2025 | 7 rules |
| | Rules of Court Creating Committee on the Unauthorized Practice of Law (1881) | 06/12/2025 | 15 numbered paragraphs |
| | Rules of the Client Security Fund Committee (1873) | 06/12/2025 | 10 rules |
| `references/opinions-index.md`, `opinions-full.md` | Association leads and public authority supplement | | |

Method: direct download with `curl` (generic client name, one request at a time); embedded PDF text via `pdftotext -layout`; page numbers removed; `##` markers added. No research connector was used.

## Rights check (2026-12-09)

- **Court rules.** Rules of the Arkansas Supreme Court on the Arkansas Judiciary's own site. The rules site's robots file disallows only four unrelated document paths. The Judiciary's policies page (https://arcourts.gov/policies) disclaims accuracy and says users may not "present Arkansas Judiciary content as your own"; it states no other reuse restriction. Every reference file names the Arkansas Judiciary as the source.
- **Ethics opinions.** The Arkansas Bar Association's site (https://www.arkbar.com/) was checked: home page and member-benefits page. Neither links a public collection of ethics opinions. The site shows "© 2025 Arkansas Bar Association. All rights reserved." and a privacy policy; no terms of use were found. The December 16 supplement confirms three historical association opinions. Public redistribution remains unconfirmed.
- The Office of Professional Conduct page (https://arcourts.gov/professional-conduct) links attorney-disciplinary decisions. They are not advisory opinions and were not bundled.

## Known gaps and cautions

1. **Date label on the conduct rules.** The item page says "Rule Current To 06/12/2025", but the court's "Amendments-Adoptions-Updates" list (item 18217) shows a per curiam of December 11, 2025, 2025 Ark. 221, amending the Rules of Professional Conduct effective that day. That per curiam was downloaded and compared: the bundled text contains its Preamble paragraph [22] and its amended Rule 5.3. So the text is later than its label. No later conduct-rule amendment appears on that list, but the list is itself headed "current through June 12, 2025" while containing December 2025 entries, so it may not be complete.
2. **MCLE rules.** The same list shows a proposal of October 16, 2025 (2025 Ark. 160) to amend MCLE Rules 3 and 5 with comments due December 31, 2025. Whether it was adopted was not checked.
3. **No table of contents** in the conduct-rules PDF. Completeness was checked by the run of rule numbers: the only break is from Rule 2.1 to Rule 2.3; no Rule 2.2 heading appears in the source.
4. The three Arkansas Bar Association research links supply no opinion text. Verify later treatment separately.
5. Not on file: Regulations of the Arkansas Continuing Legal Education Board, JLAP rules, other administrative orders (see the December 20 supplement for Administrative Order 25), attorney-disciplinary decisions, the Arkansas Code, case law.
6. The site also lists "[Superseded] Arkansas Model Rules of Professional Conduct" (item 1872); it was not used.

## Verification

- Rule and section headings were marked only when they came in sequence; counts are in the table above.
- The December 11, 2025 per curiam was compared against the bundled Preamble paragraph [22] and Rule 5.3.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against other per curiam orders; any check of administrative orders.

## December 16, 2026 source check

[Arkansas Bar Association Advisory Opinion 92-01](https://higherlogicdownload.s3.amazonaws.com/ARKBAR/b431bcc7-935d-4530-8c1b-4e305fa123c6/UploadedImages/Ethics%20Advisory%20Opinions/92-01_Referral_Fees.pdf) — For referral fees, start with the 1992 advisory opinion and compare current Rule 1.5(e) before relying on its analysis. Identify the recipients, work allocation, responsibility and client agreement. The association’s opinion remains external pending reuse clearance.

## Opinion reuse review

[In re Office of Ethics Counsel, 2023 Ark. 118](https://law.justia.com/cases/arkansas/supreme-court/2023/2023-ark-118.html) — The Supreme Court ordered the office closed effective August 1, 2023 and placed archived files with the clerk under the confidentiality provisions of OEC Rule 11.B. Do not treat that advice as a public opinion archive. Seek permission for the separate Arkansas Bar Association series, including 94-01 and 95-01.

## Authority and scope review

[Arkansas Supreme Court, 2021 Ark. 123](https://law.justia.com/cases/arkansas/supreme-court/2021/2021-ark-123.html) — Compare paragraphs 11 and 12 of the unauthorized practice committee rule. Identify whether the document is an advisory opinion, a cease-and-desist letter or an order on review. The rule does not establish permission to copy separate Bar advisories.

## December 16 supplemental sources and reuse

The [Commission packet](https://www.arkansasethics.com/wp-content/uploads/2020/01/91-EC-006.pdf) at page 1 expressly adopts the conclusions of 89-E-19 and 89-E-31. Only the first attached opinion about the lawyer’s client, 89-E-19 at PDF pages 7–8, is transcribed. This is the historical interpretation of a public disclosure enactment formally adopted by the state agency, not a private association publication. Check the [Commission’s procedure, § 1-401](https://www.arkansasethics.com/wp-content/uploads/2025/03/CAR-RPP.pdf) and the statutes currently in force. The scan was checked visually, including the unclosed quotation and the word “company”. No finding of current effect.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Advisory opinion review

[Arkansas Ethics Commission 91-EC-006, attachment 89-E-19](https://www.arkansasethics.com/wp-content/uploads/2020/01/91-EC-006.pdf#page=7) — The Commission adopted the 1989 opinion’s conclusions in 1991. For a lawyer voting on legislation that affects a firm client, separate disclosure from abstention and test loyalty and confidentiality under the current rules. Bar association opinions remain external.

## December 20, 2026 source review

**Publication.** [Office of Professional Conduct](https://arcourts.gov/professional-conduct) — The Judiciary’s disciplinary decisions are enforcement materials. Compare the three historical sources in advisory-leads.md separately with current conduct rules before applying advice to a public lawyer.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 797 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1053 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2387 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Administrative Order 25](https://opinions.arcourts.gov/ark/ao/en/item/16691/index.do#!fragment/zoupio-_Toc220582557) — For generative AI, apply the awareness provisions in section 1 and then identify who has internal CourtConnect access before applying section 2.

Six saved judicial rule PDFs and their index pages were rebuilt after the publisher declined direct downloads. The new order is a connector transcription with an adoption history dated December 11, 2025. Check subsequent court orders.

[December 20 comparison and supplementary sources](references/source-review.md) · Distinguish client data and sealed information from internal court data. Assess retention and reuse, the type of system and who has access. Read the exception for approved research before relying on it.

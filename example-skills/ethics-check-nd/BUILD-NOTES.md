# ethics-check-nd — Build Notes

Built 2026-12-09, expanded 2026-12-16 with `ethics-check-skill-creator` (`tools/build_nd.py`, `tools/jurisdictions/nd.py`). **Status: Complete by category.** Three North Dakota Attorney General opinions on a former prosecutor, outside counsel and insurance defense appointments. No SBAND texts. Conduct rules, discipline rules, sanctions standards and admission rules are on file in full. SBAND opinions are indexed by rule. No SBAND texts are bundled.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | North Dakota Court System, "North Dakota Rules of Professional Conduct", https://www.ndcourts.gov/legal-resources/rules/ndrprofconduct | Preamble, Scope, 60 rules (Rule 1.0 to Rule 9.1), comments and reference notes; 62 pages. Latest "Effective Date" printed: 9/1/2026 |
| `references/disciplinary-procedure.md` | "North Dakota Rules for Lawyer Discipline", https://www.ndcourts.gov/legal-resources/rules/ndrlawyerdiscipl ; "North Dakota Standards for Imposing Lawyer Sanctions", https://www.ndcourts.gov/legal-resources/rules/ndstdsimposinglawyersanctions | 29 discipline rules (latest date 9/1/2026); 12 standards pages (latest date 8/1/2004) |
| `references/admission-discipline.md` | "Admission to Practice Rules", https://www.ndcourts.gov/legal-resources/rules/admissiontopracticer | 22 rules (latest date 11/1/2026) |
| `references/opinions-index.md` | [SBAND Ethics and Opinions](https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions) | 359 rule references across eight linked pages, 226 distinct PDF URLs. Index only. |

Method: each set's index page was fetched, then every rule page it links, one at a time, with a generic client name. The rule body (`<article class="rule content-item">`) was converted to plain text, one paragraph per block; a `##` marker was added at each page heading. The "Effective Date" line of each page is kept.

## Rights check (2026-12-09)

- `https://www.ndcourts.gov/robots.txt` does not exist (the site answers with its error page), so nothing is disallowed. The site's Disclaimer page says the information "is provided as a convenience to the public" and disclaims warranties; it does not restrict reuse. The rules are court-adopted.
- `https://www.sband.org/robots.txt` was read in full: it disallows `/HigherLogic/` and some community paths, not the public pages. The State Bar Association of North Dakota site carries "Copyright 2026 SBAND. All rights reserved."; its Terms and Conditions page is a set of community rules that grants no reuse right for the association's own material. Ethics opinions were therefore not bundled.

## Known gaps and cautions

1. **No SBAND texts.** The eight topic pages are public links from the SBAND directory. The build now extracts only factual identifiers, rule numbers and addresses. One URL can carry multiple labels and one label can point to several URLs. Check the PDF, effective rule and later treatment before citing.
2. Not on file: Rules on Limited Practice of Law by Law Students, continuing legal education rules, Code of Judicial Conduct, North Dakota Century Code, case law.
3. The index page of the conduct rules gives some rule titles in a different wording from the rule pages (for example the index reads "Rule 1.18 Duties to Potential Client" and the rule page reads "RULE 1.18 DUTIES TO PROSPECTIVE CLIENT"). The reference file carries the rule pages' own headings.
4. The discipline rules include "RULE 6.7. [Deleted]." as a page; it is counted among the 29.
5. No single edition date exists; each rule has its own effective date. Only a targeted order check was performed.

## Verification

- Every rule link on each index page was fetched and the page order checked against the list (the build asserts this): 62, 29, 12 and 22 pages.
- 58 of the 62 conduct-rule pages contain a line beginning "Comment"; Rule 9.1 is one sentence.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- On December 16 checked [Supreme Court No. 20250446, ¶ 2](https://portal-api.ctrack.ndcourts.gov/courts/68f021c4-6a44-4735-9a76-5360b2e8af13/cms/case/E078C43C-41EB-467A-8FD7-EA7F2B54BD45/docketentrydocuments/56D84E3E-A5F2-4978-8EA9-CC4B77362534) against the April 1, 2026 effective dates on Rules 1.4 and 1.15. The order adopts amendments as further amended by the court. Use the final court text.
- For replay, use the original `sband_ethics.html` and save each linked public topic page under `nd/<last URL segment>.html` in the source directory. The builder checks every PDF link count by page and the distinct URL count. The directory was captured December 9, 2026 and individual subject pages December 16.
- No exhaustive comparison against rule orders or independent verification of every linked PDF.

## Finding opinions · December 16, 2026

[Additional locators](references/opinion-locators.md) · [SBAND ethics opinion directory](https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions). A separate check of ambiguous labels and links across 359 SBAND entries. Checked the existing eight SBAND topic-page extracts in opinions-index.md. The earlier index is retained as a record of the base collection. Only factual identifiers, links or navigation clues are provided. Repeated links, topic headings, dates and withdrawal labels are search leads. Check each underlying PDF and current treatment separately. No opinion texts added.

Rebuild the supplement with `tools/build_west33.py SOURCE NEW_STAGE`. Input `opinions-index.md` SHA-256 `7f1c544c41f382506ca22438e08a32cb10ac4e59799860d30667b2f263d08982`.

## December 16, 2026 source check

[State Bar opinion directory](https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions) — Cross-check 359 topic listings against 226 distinct PDF links. For Rule 1.18 try both prospective and potential client. Read the dated opinion at the publisher and confirm permission before republication.

## Opinion reuse review

[North Dakota 2002-01 under Rule 1.15](https://www.sband.org/for-lawyers/legal-resources/client-lawyer-relationship) — For an appeal bond returned after a client’s death, start with 2002-01. Check the owner, search for heirs, current unclaimed-property provisions and the reliance conditions in disciplinary Rule 1.2. No public distribution grant for the SBAND opinion was located.

## Authority and scope review

[SBAND ethics opinion directory](https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions) — Five exact labels lead to multiple PDF addresses. One address carries both 15-02 and 2015-02. Compare PDF captions, dates and revisions before combining records. Reprint rights remain unconfirmed.

## Additional official texts · December 16, 2026

[Source index and texts](references/opinions-full.md) · Three North Dakota Attorney General opinions on a former prosecutor, outside counsel and insurance defense appointments. No SBAND texts.

The [Attorney General’s legal opinions page](https://attorneygeneral.nd.gov/attorney-generals-office/legal-opinions/) explains that an opinion governs public officials until the courts decide the question. The three numbered statutory letters are preserved as issued, including historical statutory quotations. Confirm the effect in the relevant proceeding and check subsequent legislation, court decisions, supersession and the independent lawyer rules. The limited reuse assessment covers the formally issued government legal texts and their specific legal effect under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a project assessment. Separate bar publications, editorial material and private guidance remain excluded.

Rebuild this supplement separately with `python3 -I tools/build_west26.py SOURCE NEW_STAGE`. Use the pinned PDF editions and Chrome body text captures in the builder. The earlier opinion status notes describe the base collection. Verify against the published source and check subsequent action before quotation or reliance.

The research copy of 95-L-154 marks each omission of a private individual’s name. Consult the unmodified public source for exact quotation.

## Advisory opinion review

[North Dakota Attorney General 95-L-154](https://attorneygeneral.nd.gov/wp-content/uploads/2023/03/95burk03.pdf) — Check the former prosecutor’s role and the distinction between a parole letter and defense work. Separate criminal exposure from duties to former clients. Compare 2001-L-37 and 2002-L-10 on county authority and who controls representation.

## December 20, 2026 source review

**Comparison.** [Court Rule 1.15](https://www.ndcourts.gov/legal-resources/rules/ndrprofconduct/1-15) — The April 1, 2026 date and paragraph (a) match the local text. Follow (f) for accounts and (h) for records. The 359 topical references resolve to 226 distinct PDF addresses. Group repeated links before counting advice and check the original heading and date before translating a rule number. File identity alone cannot establish opinion status.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 391 |
| Current clients | [Rule 1.7](references/rpc.md) · line 485 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 1028 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Evidence Rule 502](https://www.ndcourts.gov/legal-resources/rules/ndrev/502) — Check the organizational client and representative definitions before assessing privilege. Civil Rule 26 separately governs discovery and trial preparation.

Four indexes and 125 court pages cover conduct, discipline, sanctions and admissions. The separate topical opinion list contains repeat references to the same PDFs. Follow the identified document and check its treatment.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the client, sender and intended recipient. Match the communications to the specific exception claimed. For a production dispute check notice, preservation and court submission under Rule 26.

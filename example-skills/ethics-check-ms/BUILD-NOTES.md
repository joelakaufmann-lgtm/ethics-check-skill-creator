# ethics-check-ms — Build Notes

Built 2026-12-10 with `ethics-check-skill-creator` (`tools/build_ms.py`, `tools/jurisdictions/ms.py`). **Status: Complete by category.** Conduct rules, discipline rules and admission rules are on file in full. No Bar opinion texts. The court-rule citations are indexed.

Three Commission rulings, excluding the fact submissions. Check each requestor’s circumstances.

## Sources

All three are linked from the State of Mississippi Judiciary's "MS Rules of Court" page, https://courts.ms.gov/research/rules/rules.php , read 2026-12-10.

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | "Mississippi Rules of Professional Conduct", https://courts.ms.gov/research/rules/msrulesofcourt/rules_of_professional_conduct.pdf (143 pages, 613,842 bytes, file date Jul 6, 2026, SHA-256 `be2e0b1c67718d2edc43369e88da59569874d8888ef4b75c4ff81c7e5cff6fad`) | Preamble, Scope, Terminology, 57 rules (Rule 1.1 to Rule 8.5), Comment and Code Comparison after each rule; 355,267 characters of text. Headed "Effective July 1, 1987"; latest amendment note July 1, 2026 |
| `references/disciplinary-procedure.md` | "Rules of Discipline for the Mississippi State Bar", https://courts.ms.gov/research/rules/msrulesofcourt/rules_of_discipline.pdf (40 pages, 213,163 bytes, file date Nov 23, 2026, SHA-256 `322b7485670e656f029aec18cdb94ccee0d77414efd179ab8dbadbc8575da7ca`) | Grounds for Discipline and 29 rules; 90,815 characters. Headed "Effective January 1, 1984" |
| `references/admission-discipline.md` | "Rules Governing Admission to the Mississippi Bar", https://courts.ms.gov/research/rules/msrulesofcourt/rules_admission_msbar.pdf (42 pages, 310,804 bytes, file date Mar 18, 2026, SHA-256 `b83c713a3f117dc9f61d87b0acb7b907167428542faf911b2e5a10a5e693a104`) | Rules I to XIV; 108,317 characters. Title page "Including Amendments Through May 30, 2019"; one note "[Amended effective November 10, 2022.]" |
| `references/opinions-index.md`, `opinions-full.md` | court references | 33 Bar numbers and one Bar supplement, with separate Commission rulingss |

Method: the court site refuses scripted requests (HTTP 403 with a browser-challenge page on 2026-12-09), so the pages were read in a web browser on 2026-12-10. No challenge asking for proof of being human appeared. The three PDFs were saved by the browser itself as whole files (not copied as text in slices, so no slice hashes apply); the SHA-256 values above are of the saved files. Text was extracted with `pdftotext -layout`; page numbers were removed and `##` markers added. Nothing else was changed.

## Rights check (2026-12-10)

- `https://courts.ms.gov/robots.txt` was read in full in the browser. It has one group, `User-agent: *`, disallowing `/aocweb/`, `/cleweb/`, `/templates/`, `/MYCIDS/`, `/trialcourts/youthcourt/mycids/`, `/isys/`, `/ISYS/`, `/jquery/`, `/search/`, `/scripts/`, `/barweb/`, `/barapp/`, `/appellatecourts/docket/`, `/layout/scripts/`, several `/employment/` paths, `/MYCIDS_feedback/` and `/upload/`. It does not disallow `/research/`, names no AI agent and sets no crawl delay.
- The only policy page linked in the site footer is the Privacy Policy (https://courts.ms.gov/privacy_policy.php), read in full. It covers data collection, cookies and security and says nothing restricting automated access or reuse of content. No terms-of-use or copyright page was found on the rules page or in the footer.
- The rules are court-adopted (the admission rules are "Adopted by the Board of Bar Admissions and Approved by the Mississippi Supreme Court") and are bundled.
- `https://www.msbar.org/robots.txt` (read 2026-12-09) disallows named AI agents including ClaudeBot, anthropic-ai and Claude-Web. The December 10 build did not open the site. A December 16 browser check located the public ethics directory and member portal. No Bar text was added.

## Known gaps and cautions

1. **No Bar opinion texts.** The original compilation supplies references to check with the Bar. The Mississippi Bar's site is https://www.msbar.org/ .
2. Not on file, though listed on the same court page: Mississippi Rules and Regulations for Mandatory Continuing Legal Education (`continuing_legal_education.pdf`), Mississippi Law Student Limited Practice Rule, Rules of the Mississippi Lawyers and Judges Assistance Program (`rules_of_mslawyers_judges_assistance_program.pdf`), Code of Judicial Conduct. Also not on file: Mississippi Rules of Appellate Procedure (the conduct rules refer to its Rule 46), the Mississippi Code, case law.
3. The court's "Rule Amendments" page (https://courts.ms.gov/research/rules/ruleamendments/ruleamendments.php) was not opened, so the PDFs were not checked against recent amendment orders.
4. The conduct rules' table of rules lists 56 rules; the body has 57 headings (Rule 2.4 is in the body but not in the table). Several table entries are worded differently from the body headings (for example the table reads "7.5 Submission of Advertisements" and the body "RULE 7.5 EVALUATION OF ADVERTISEMENTS"). Both are kept as printed.
5. The discipline rules print no amendment notes, so their currency rests on the PDF's file date alone.
6. Line breaks follow the PDF layout; paragraphs are not rejoined.

## Verification

- Conduct rules: every rule in the table of rules has a heading in the body (the build asserts this); 54 "Comment" headings and 43 "Code Comparison" headings.
- Discipline rules: 29 of 29 table entries matched to headings. Admission rules: 14 of 14.
- The form-feed count of each extraction equals the PDF page count (the build asserts this).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against Supreme Court amendment orders; full opinion or status review.

## Advisory sources checked December 16, 2026

The [index](references/opinions-index.md) extracts 33 distinct MSB opinion numbers plus a separate reference to the supplement to No. 80 from the court publication. The builder takes each explicit “MSB Ethics Opinion” line and records the enclosing rule. It collapses repeated citations under the same rule and retains cross-references across different rules. The heading identifies the reference point, not the subject or current status of the opinion. No Bar website content is reproduced.

## December 16, 2026 source check

[Mississippi court discussion of Ethics Opinion 80](https://courts.ms.gov/images/OPINIONS/CO9664.PDF#page=20) — Paragraph 32 identifies the March 25, 1983 opinion on representing both spouses in a divorce. The conduct reference also cites a supplement to Opinion 80. Obtain both from the Bar through a permitted channel and compare them with current Rule 1.7 before relying on either.

## Opinion reuse review

[Mississippi Bar Opinion 267 in The Mississippi Lawyer](https://msbar.org/wp-content/uploads/2025/11/The-Mississippi-Lawyer_97006_Winter-2025.pdf#page=26) — The official magazine published Opinion 267, rendered November 14, 2024, addressing the stated hypothetical. Check the Bar’s current opinion list for later treatment and obtain permission to republish the opinion separately from the magazine.

## Authority and scope review

[Mississippi Judiciary conduct rules, code comparisons and comments](https://www.courts.ms.gov/research/rules/msrulesofcourt/rules_of_professional_conduct.pdf) — The court publication cites 33 MSB opinion numbers and a separate supplement. For No. 80 compare the Rule 1.7 reference with the Rule 4.3 supplement citation. Obtain both originals and later treatment from the issuer. These citations provide no permission for copying Bar texts.

## December 16 supplemental sources and reuse

See the [Mississippi Ethics Commission process](https://www.ethics.ms.gov/ethicslaws/opinion-process) and [Title 25, Chapter 4](https://www.ethics.ms.gov/ethicsingovernmentlaws), especially § 25-4-17(i). Statutory protection depends on the individual and facts presented. These are issued Commission opinions, not private submissions or unratified staff correspondence. [20-050-E](https://www.ms.gov/msec/ethics/Opinion/Document/20050.pdf), [23-027-E](https://www.ms.gov/msec/ethics/Opinion/Document/23027.pdf) and [26-002-E](https://www.ms.gov/msec/ethics/Opinion/Document/26002.pdf) are dated December 4, 2020, January 12, 2024 and March 6, 2026. Publication years and identifiers can differ. The question, answer, legal provisions and analysis are retained. Read omitted Section II in the original before applying.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Advisory opinion review

[Mississippi Ethics Commission 20-050-E](https://www.ms.gov/msec/ethics/Opinion/Document/20050.pdf) — Three statutory rulings concern public legal work, contracting authority and financial interests. Read the redacted facts in each original before using the analysis. Section II is omitted from the research copies. Bar opinions remain external.

## December 20, 2026 source review

**Comparison.** [Court PDF, p. 74](https://courts.ms.gov/research/rules/msrulesofcourt/rules_of_professional_conduct.pdf#page=74) — Rule 2.4 on third-party neutrals occurs in the court text and explains the 57 body headings against 56 table entries. Include 2.4 in neutral-role research and check later amendments independently.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 940 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1220 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2342 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Mississippi Civil Rule 26](https://courts.ms.gov/research/rules/msrulesofcourt/2026-07-01%20Rules%20of%20Civil%20Procedure%20with%20Advisory%20Committee%20Notes%20(with%20Forms%206-8%20attached).pdf) — For withheld material use 26(b)(6)(A). If production has already occurred, follow the notice, retrieval and preservation provisions in (B).

Rebuilt the three previously saved court compilations. The judiciary site presented an access challenge. Only the identified discovery subsection from Descrybe is included. The surrounding commentary in the connector was fragmented.

[December 20 comparison and supplementary sources](references/source-review.md) · Document the notice and the basis asserted. Verify the forum’s privilege and waiver rules separately before concluding the protection survives. Check return, sequestration and sealed submission against the court PDF.

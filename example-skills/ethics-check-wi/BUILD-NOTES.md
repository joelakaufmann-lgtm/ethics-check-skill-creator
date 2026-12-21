# ethics-check-wi — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_wi.py`, `tools/jurisdictions/wi.py`). **Status: Complete by category.** Conduct rules, lawyer regulation rules and admission rules are on file in full. Three State Bar opinion identifiers are indexed, with no Bar text.

Two public-service rulings on advertising and an of-counsel role, including predecessor guidance.

## Sources

All from the Wisconsin Supreme Court's current rules page, https://www.wicourts.gov/supreme/sc_rules.jsp (marked "Updated: January 6, 2026"), retrieved 2026-12-09. Each chapter is the document behind the page's "Chapter" link, `https://www.wicourts.gov/sc/scrule/DisplayDocument.pdf?content=pdf&seqNo=<n>`.

| Reference file | Chapter (seqNo; release date shown in the court's table; PDF file date) | Contents |
|---|---|---|
| `references/rpc.md` | SCR 20A (1121029; Jul 01, 2023; May 19, 2026) and SCR 20B (1121033; Jul 01, 2023; May 19, 2026) | 62 rule headings, SCR 20:1.0 to SCR 20:8.5 (two printed "Omitted"), Preamble, Scope, Wisconsin Committee Comments, Wisconsin Comments, ABA Comments |
| `references/disciplinary-procedure.md` | SCR 21 (1041506; Oct 30, 2025; Nov 19, 2025), SCR 22 (1041514; Oct 30, 2025; Nov 19, 2025) | 22 and 52 section headings |
| `references/admission-discipline.md` | SCR 40 (1211924; Nov 24, 2026), SCR 31 (1121061; Jan 02, 2026), SCR 10 (1121152; Dec 09, 2025), SCR 11 (132534; Jan 02, 2015), SCR 12 (469402; Jul 01, 2021), SCR 13 (1120963; Jul 01, 2025), SCR 23 (692090; Jul 19, 2012) | 18, 14, 14, 8, 13, 7 and 3 section headings, with the appendices the court prints (SCR 10 includes the State Bar bylaws) |

Method: embedded PDF text via `pdftotext -layout`; page numbers removed; markers added.

## Rights check (2026-12-09)

- The Supreme Court Rules are court rules published by the court. wicourts.gov returned "404" for a robots file; no terms restricting the rule documents were found on the rules page.
- **State Bar of Wisconsin ethics opinions are not bundled.** The State Bar's Terms of Use (wisbar.org, "Legal" section, read 2026-12-09) say no part of the site and no content may be "copied, reproduced, republished, uploaded, posted, publicly displayed, encoded, translated, transmitted or distributed in any way" without "express prior written consent", forbid robots and similar automated access, and prohibit linking without written permission. Three pages were read (home, Terms of Use, Ethics landing page) before the automated-access clause was seen; nothing further was requested. The footer reads "©2026 State Bar of Wisconsin. All rights reserved." The robots file disallows only `/_layouts/`, `/_vti_bin/` and `/_catalogs/`.

## Known gaps and cautions

1. **No State Bar opinion text**, for the rights reason above.
2. **No printed edition date.** The court's documents carry none. The release date in the court's table for chapters 20A and 20B (Jul 01, 2023) is earlier than the files' own creation date (May 19, 2026); the same is true of SCR 10. Which is the date of last amendment was not determined. The text was not compared against the court's rule orders (https://www.wicourts.gov/scrules/orders.htm), which list orders amending SCR 20:8.4, SCR 20:1.15 and SCR 20:1.0.
3. In SCR 20:8.4 the court's document prints a "WISCONSIN COMMENT" between paragraphs (b) and (c). This was checked against a rendered image of the page; it is the source's layout, not an extraction error.
4. Not on file: SCR chapter 30 (Board of Bar Examiners), the Board's own rules, SCR chapters 14 and 50, Wisconsin statutes, circuit court rules, case law.
5. Page breaks in the source leave blank lines inside some paragraphs.

## Verification

- All 62 entries in the chapter 20 index were matched, in order, to a rule heading (the build fails otherwise).
- Section headings in the other chapters were matched as the first indented `SCR <chapter>.<n>` line for each number; counts are printed by the build.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the court's rule orders; any check of State Bar opinions.

## Advisory sources checked December 16, 2026

The [Chapter 20 notes](references/rpc.md) identify E-93-4, E-95-4 and E-01-01. The [three-entry index](references/opinions-index.md) preserves the numbers and rule context, with original research questions. E-95-4 breaks over two lines in the court compilation. Consult the Bar’s original and any later treatment. No Bar text is reproduced.

## December 16, 2026 source check

[Wisconsin Formal Ethics Opinion EF-21-02](https://www.wisbar.org/formembers/ethics/Ethics%20Opinions/EF-21-02%20Working%20Remotely.pdf) — For remote practice, map who can see or hear client communications and how staff are supervised. Compare SCR 20:1.6, 20:5.1 and 20:5.3 with the actual controls. Consult the State Bar’s original because its terms restrict copying.

## Opinion reuse review

[State v. Dorgay, court discussion of EF-20-01](https://www.wicourts.gov/ca/opinion/DisplayDocument.pdf?content=pdf&seqNo=806115#page=9) — The Wisconsin Court of Appeals discusses the Bar’s 2020 guidance in footnote 5. Check the specific conflict and representation after a grievance, then verify the decision’s publication and citation status. The opinion itself remains with the State Bar, whose terms restrict copying.

## Authority and scope review

[Wisconsin Supreme Court Chapter 20 notes](https://www.wicourts.gov/supreme/sc_rules.jsp) — Use the citations in SCR 20:1.5, 20:1.16 and 20:8.3 to locate E-93-4, E-95-4 and E-01-01 respectively. Check the fee type, surrender of client papers or reporting obligations against later authority. The State Bar’s reuse limits still apply.

## December 16 supplemental sources and reuse

The [Commission](https://ethics.wi.gov/Pages/Resources/RequestAdvice.aspx) issues statutory advice. Check Wis. Stat. § 19.46(2), including the conditions on reliance and any later modifications. [2017 ETH 01](https://ethics.wi.gov/Resources/17-01ImproperUseOfOffice.pdf) is the Commission ruling on firm advertising. The email chain is excluded. [2010 GAB 01](https://ethics.wi.gov/Resources/10_01_OfficialsAndLegalAdvice.pdf) is earlier Government Accountability Board guidance on a lawyer-legislator’s of-counsel relationship. The PDF heading controls the identifier for this copy. Verify continuing effect with the successor agency.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Advisory opinion review

[Wisconsin Ethics Commission 2017 ETH 01](https://ethics.wi.gov/Resources/17-01ImproperUseOfOffice.pdf) — Compare a firm advertisement with a résumé listing public office. Separately examine an of-counsel arrangement under 2010 GAB 01 and check current Commission guidance, client duties and statutory reliance. Both rulings concern public service. State Bar texts remain external.

## December 20, 2026 source review

**Publication.** [Court trust account program](https://www.wicourts.gov/services/attorney/trust.htm) — For electronic transactions check the July 1, 2023 changes to SCR 20:1.0, 20:1.5(g) and 20:1.15 together. Identify fiduciary versus trust accounts and overdraft arrangements before applying an exception.

| Topic | Local starting line |
|---|---|
| Confidentiality | [SCR 20:1.6](references/rpc.md) · line 1311 |
| Current clients | [SCR 20:1.7](references/rpc.md) · line 1610 |
| Safekeeping | [SCR 20:1.15](references/rpc.md) · line 3198 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Pending Supreme Court petitions](https://www.wicourts.gov/scrules/pending/) — Petition 26-05 concerns the bar-examination requirement in SCR 40.04(1)(b). Check for a disposing order before treating the petition as an amendment.

Eleven court publications cover both parts of SCR 20 and nine additional chapters. All 62 conduct headings matched the contents. The pending matters list is a dated research lead.

[December 20 comparison and supplementary sources](references/source-review.md) · For an applicant, identify the qualifying route and examination date. Read Chapter 40 first and check the docket for a signed order. Petition 26-08 concerns State Bar officers and has a different scope.

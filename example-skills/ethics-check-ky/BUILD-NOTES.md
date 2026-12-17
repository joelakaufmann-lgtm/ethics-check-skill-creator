# ethics-check-ky — Build Notes

First built 2026-12-09, rebuilt 2026-12-10 with `ethics-check-skill-creator` (`tools/build_ky.py`, `tools/jurisdictions/ky.py`). **Status: Complete by category, December 17, 2026.** On file: the rule text of 64 rules of the Kentucky Rules of Professional Conduct (SCR 3.130) plus the Preamble and Scope, **read through the Descrybe legal research connector, not from the official publication, and not compared against it (unconfirmed)**. No Supreme Court Commentary. Two rule numbers missing or unconfirmed: SCR 3.130(1.15) (safekeeping property), so the skill cannot answer trust-account questions from bundled text, and (2.2). No discipline rules, admission rules or ethics opinions in that baseline. Order 2026-42 is prospective. The separate admission and discipline supplements are unconfirmed.

Twelve unconfirmed Descrybe records supplement the conduct rules. No Bar opinion text.

## December 16, 2026 supplement

The [Kentucky Supreme Court’s Order 2026-42](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf) was entered November 23, 2026. Its amendments take effect July 1, 2027 until further order. Page 51 renumbers the safekeeping rule. The future text cannot establish the operative text of SCR 3.130(1.15) for earlier dates. The order remains separate from all earlier references, which describe only the baseline snapshot.

The order is a public judicial enactment downloaded from the court. The court’s robots exclusions omit the public order path. The linked [state policy](https://www.kentucky.gov/policies/pages/default.aspx) addresses copyright and trademarks. Only the court’s order text is reproduced. No commercial rule service or editorial matter was used for this supplement.

Save the document as `202642.pdf` and run `python3 -I tools/build_court_supplements.py ky <pdf-dir> <references-dir>` to reproduce `references/future-order-2027.md`. The builder verifies the SHA-256 digest, the effective date, entry date and safekeeping heading, and all 207 consecutive page numbers. Each page heading repeats the operative date. Check the PDF for the original typography and signature.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Descrybe legal research connector, records cited "SCR 3.130" and "SCR 3.130(n.n)", read 2026-12-09 (SCR 3.130(8.4) and (8.5) on 2026-12-10). Each record names a page under https://govt.westlaw.com/kyrules/Document/ as its source; the address is printed with each rule. Official publication: https://govt.westlaw.com/kyrules/Index | 65 records: Preamble and Scope (paragraphs I to XXII) and 64 rules; 225 passages; 98,254 characters by the connector's count. `rpc.md` is 121,884 characters. |
| `references/disciplinary-procedure.md`, `admission-discipline.md` | Unconfirmed Descrybe copies | SCR 2.010, 2.014, 2.090, 2.110–2.113, 3.160–3.162, 3.370 and 3.380 |
| `references/opinions-index.md`, `opinions-full.md` | 385 KBA opinion locators, no committee texts | |

**Why a connector.** The Kentucky Court of Justice (https://www.kycourts.gov/Courts/Supreme-Court/Pages/default.aspx) and the Kentucky Bar Association (https://kybar.org/For-Members/Rules-Ethics-Information) both link to https://govt.westlaw.com/kyrules/Index for the Supreme Court Rules. That site answered scripted requests with HTTP 403 and a script challenge, including for its robots file, and no other official copy was found (see the earlier stub's notes, now replaced by this file). The repository owner asked for the rule set to be taken through the connector in this situation; `tools/README.md` step 2 allows it with labelling.

**Method.** For each rule: a connector search by citation (`SCR 3.130(n.n)`, Kentucky, court rules) to find the record, then a reading of that record in document order, all passages. Each response's passages were saved exactly as returned, one file per rule, in a scratch folder outside the repository. `tools/build_ky.py` checks every file against the passage count and character count the connector reported for the record (all 65 match; the connector counts a blank line inside a passage as one character), joins the passages in order with a line break, shows each line break as a paragraph break, and adds a `## SCR 3.130(n.n)` marker, the record's citation and title, and its source address. Nothing was reworded and nothing was filled in.

**What the connector held.** Black-letter rule text only. **No Supreme Court Commentary, no history notes and no effective dates** came back for any record. The Scope text itself says "The Comment accompanying each Rule explains and illustrates the meaning and purpose of the Rule", so comments exist in the official publication and are simply absent here.

## Rules on file (64)

1.0 to 1.14, 1.16 to 1.19, 2.1, 2.3, 2.4, 3.1 to 3.9, 4.1 to 4.6, 5.1 to 5.7, 6.1 to 6.5, 7.01, 7.02, 7.03, 7.04, 7.10, 7.15, 7.20, 7.40, 7.50, 7.60, 8.1 to 8.5.

## Missing or unconfirmed

| Rule number | What happened |
|---|---|
| SCR 3.130(1.15) | 2026-12-09: three searches (one by citation, two by topic) returned no such record. 2026-12-10: two more searches returned no such record (SCR 3.830 and SCR 3.130(1.19) came back instead). Other rules on file refer to client trust accounts (1.17(g), 1.19), so a safekeeping rule very likely exists officially; its number and text were not confirmed. **Needed from the official site. Until then the skill says it cannot answer trust-account questions from bundled text.** |
| SCR 3.130(2.2) | A search by citation on 2026-12-09 returned no such record. Whether Kentucky has a rule with this number was not confirmed. Unchanged on 2026-12-10. |
| Other 7.x numbers | Found: 7.01, 7.02, 7.03, 7.04, 7.10, 7.15, 7.20, 7.40, 7.50, 7.60. Searches by citation for 7.05 and 7.30 returned no record. Two topical advertising searches surfaced no further numbers. Others may exist. |
| Past the end of other series | Searches by citation for 2.5, 3.10 and 4.7 returned no record. No search was made past 1.19, 5.7, 6.5 or 8.5. |

**Filled on 2026-12-10:** SCR 3.130(8.4) "Misconduct" (4 passages, 726 characters; on 2026-12-09 every attempt to read it was refused by the connector's rate limit) and SCR 3.130(8.5) "Disciplinary authority; choice of law" (2 passages, 1,298 characters; not searched on 2026-12-09). The Preamble's cite to Rule 8.4 (paragraph IV) now points to a rule on file. SCR 3.130(8.4) as returned has paragraphs (a) to (e).

The rule list was discovered from search results and cross-references, **not** from the official table of contents, which could not be read.

## Rights check (2026-12-09)

- The rules are rules of the Supreme Court of Kentucky. Court-adopted rule text is bundled under hard rule 4 of `tools/README.md`. The official host is a Thomson Reuters site; its terms and robots file could not be read (403). Only the rule text is reproduced; no editorial material came through the connector.
- **Ethics opinions.** The Kentucky Bar Association lists its ethics opinions at https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions . Its terms page, https://kybar.org/Terms (read 2026-12-09), states: "All contents of the Kentucky Bar Association Web Site are: Copyright 2022 by My Website and/or its suppliers. All rights reserved." Its robots file contains only comments. No opinion text or list was bundled.

## Known gaps and cautions

1. **Unconfirmed text.** Not compared against the official page. Oddities in the connector's text were kept as returned and may or may not be in the official text, for example "Rules 1. 6" in 1.10(b), "third-part neutral" in 1.12(b), "private public body" in 1.11(b)(2), "another lawyers violation" in 5.1(c), "salesperson-in any visual" in 5.7(a)(4), "the persons own insurers" in 7.60.
2. **No comprehensive effective-date check.** Verify the court’s full amendment history separately, including the prospective order discussed above.
3. **No Commentary.**
4. **Missing rules** as listed above: the safekeeping rule, SCR 3.130(1.15), and (2.2). The skill says it cannot answer trust-account questions from bundled text and tells the user to read the rule at the official site.
5. **Selected discipline rules only.** The five unconfirmed texts on file leave gaps in the procedural sequence. Obtain the complete rule set and effective orders before calculating time or acting on a complaint.
6. Not on file: the balance of admission and membership rules, KBA ethics opinions, Attorneys' Advertising Commission regulations and advisory opinions, statutes, case law.

## Connector use

110 successful calls (searches and readings), one at a time. The reading of SCR 3.130(8.4) was then refused with HTTP 429 (no retry-after value) six times over two sessions, after waits of 60 seconds, 70 seconds, 240 seconds and, in the second session, more than 150 seconds. The run stopped there. The limit was not worked around; no further search for 1.15 or 8.5 was attempted that day once the limit was in force. On 2026-12-10 SCR 3.130(8.4) and (8.5) were read and SCR 3.130(1.15) was searched for twice more, one call at a time; the number of calls and any rate-limit events on that day were not recorded in the material handed to this rebuild.

## Verification

- Every saved record matches the connector's own passage count and character count (asserted by `tools/build_ky.py`).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- `python3 -I tools/verify.py` and the skill-creator packager were run.
- Not done: any comparison against https://govt.westlaw.com/kyrules/Index ; any check of the official table of contents; any effective-date check.

## To complete this skill

A browser save (or official PDF) of SCR 3.130 with Commentary from https://govt.westlaw.com/kyrules/Index , or at least of SCR 3.130(1.15) and the SCR 3.130 table of contents; then the SCR 3 discipline rules and SCR 2 admission rules.

## Judicial review supplement · December 16, 2026

Two [Supreme Court decisions](references/court-review.md) address E-423 and E-435. Separate the partial vacatur of E-423 on grand jury practice from the ruling on ineffective-assistance waivers in E-435. These are judicial opinions, separate from the committees’ own publications. The skill remains Partial. Only court text is reproduced. Verify against the final reporter and check subsequent treatment before quoting. Descrybe copies are unconfirmed. The case IDs and PDF hashes are in the supplement. Rebuild with `tools/build_advisories.py ky SOURCE STAGE` using Poppler and the Descrybe research copies named by case ID with the .pdf extension.

## Advisory sources checked December 16, 2026

The [KBA directory](https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions) returned 385 unique links with KBA E-series labels and 385 distinct destinations when checked in Chrome. The [factual index](references/opinions-index.md) preserves the displayed numbers and addresses. All pairs were compared to the captured directory. The 73 other numbers in the range 001–458 had no matching numbered PDF link in that check. Do not infer withdrawal or assume a link verifies a holding. Directory entries and the large unconfirmed rule collection require independent source review. The builder records the missing numbers and the four nonstandard addresses at the end of the list.

## December 16, 2026 source check

[Kentucky Supreme Court Order 2026-42](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf#page=51) — The order renumbers SCR 3.130(1.15) as 3.06(1.15) effective July 1, 2027, subject to further order. For earlier conduct, obtain the applicable safekeeping text separately. The future text cannot fill the current trust-account gap.

## Opinion reuse review

[Kentucky Bar Association ethics opinions](https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions) — The Kentucky Supreme Court vacated parts of E-423 on grand jury practice and upheld E-435 on plea waivers. The included judicial opinions are court texts from Descrybe and require comparison to final copies. The KBA opinions themselves require separate reuse clearance.

## Authority and scope review

[Kentucky Bar Association E-458](https://kybar.org/Portals/0/Admin/Ethics%20Opinions/KBA%20E-458.pdf?ver=a96G8kBH-UZb9QXwPYYH_w%3d%3d) — The new index links 385 numbered PDFs. For a third-party claim on client funds, read E-458 with the missing current SCR 3.130(1.15) and check the basis of the claimed interest. The directory does not resolve status or grant permission to reproduce the texts.

## December 16 supplemental sources and reuse

The public access file for the Kentucky Executive Branch Ethics Commission returned HTTP 403. No usable opinion was recovered from that route. The [Kentucky Public Service Commission recusal notice](https://psc.ky.gov/PSCSCF/2016%20cases/2016-00142/20180227_PSC%20Notice%20Regarding%20Recusal.pdf) references Executive Branch Ethics Commission 08-20. Read the [original ruling](https://ethics.ky.gov/Advisory%20Opinions/08-20.pdf) before relying on it. Neither a reference in a recusal notice nor the earlier judicial decisions supply the missing advisory series. KBA material remains external under its terms.

Selected discipline and admission rule copies came from Descrybe in document order. The source URLs and version identifiers accompany each record. No summaries or third-party annotations were requested for publication. These are unconfirmed research copies. Verify numbering, completeness, punctuation, operative text and amendments before quoting. A series of identifiers does not establish that no intervening rules exist.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Lawyer commissioners · December 17

The [Kentucky Judicial Ethics Committee](https://www.kycourts.gov/Courts/Judicial-Ethics/Pages/default.aspx) describes the effect of reliance under SCR 4.310. Its public archive retains withdrawn opinions and legacy canon numbers. Check the current status and subsequent court review before applying either [JE-54](https://www.kycourts.gov/Courts/Judicial-Ethics/Judicial%20Ethics%20Opinions/JE_054.pdf) on a trial commissioner’s private office or [JE-61](https://www.kycourts.gov/Courts/Judicial-Ethics/Judicial%20Ethics%20Opinions/JE_061.pdf) on appearances by a master commissioner or a partner. The judicial series is separate from KBA advice. Searchable court material confirmed the subjects. Chrome could not obtain the access file, so no court copies are included from this check.

## Advisory opinion review

[Kentucky Supreme Court Rule 3.160, source locator](https://govt.westlaw.com/kyrules/Document/NB633D110B59011ECB0EBBCB8C7078B8C?viewType=FullText&originationContext=documenttoc&transitionType=CategoryPageItem&contextData=%28sc.Default%29) — Compare the five disciplinary and seven admission rule copies with the court’s publication. Distinguish initiation, processing and informal admonition under SCR 3.160 through 3.162. Obtain the current trust-account rule and permission for Bar opinion texts.

## December 17 · practice supplement

[Judicial candidate opinions](references/opinions-full.md) · historical judicial committee texts reproduced in Kentucky Supreme Court decisions. The court adopted JE-98 in Shake (2003) and vacated JE-95 in McDonald (1999). Use the judicial record for each disposition. Verify changes to the canons and later constitutional decisions. Descrybe supplied court passages only. The government edicts rationale covers court text. No commercial summary, standalone committee file or KBA opinion is included.

[Recusal](references/recusal.md) · separate [June 17, 2021 Supreme Court opinion](https://appellatepublic.kycourts.net/api/api/v1/publicaccessdocuments/23308cd74164ca568f1b0910e8e49e5900eab17df88e9dc87b9f1606a43730a5/download). The Chrome capture supplied six pages of judicial text including the sample disclosure. Rebuild with `tools/build_practice12.py`. The availability of these decisions leaves the conduct and admission verification gaps open.

## Opinion source review

[Shake v. Ethics Committee, 122 S.W.3d 577 (Ky. 2003)](https://openjurist.org/122/sw3d/577/shake-v-ethics-committee-of-the-kentucky-judiciary-1881350) — Compare adopted JE-98 on campaign events with vacated JE-95. Verify the current canons and later election cases before advising a lawyer candidate. The Bar’s E-series remains external. Obtain the operative SCR 3.130(1.15) for safekeeping questions.

# ethics-check-ky — Build Notes

**Status: Complete by category, December 17, 2026.** The [connector copy](references/rpc.md) includes 64 conduct rules plus Preamble and Scope. The [safekeeping supplement](references/safekeeping.md) adds SCR 3.130(1.15) with all five paragraphs and SCR 3.130(5.8) on law-related services. SCR 3.130(2.2) was deleted in 2009. The connector material, including twelve selected admission and discipline provisions, remains unconfirmed as a whole. No Supreme Court Commentary or KBA opinion analysis is bundled. The historical judicial advice has its own dispositions.

## Safekeeping and intermediary review · December 17, 2026

- Extracted the court rule alone from [KBA E-458, March 15, 2024, PDF p. 2](https://kybar.org/Portals/0/Admin/Ethics%20Opinions/KBA%20E-458.pdf?ver=a96G8kBH-UZb9QXwPYYH_w%3D%3D#page=2). All five paragraphs matched the corresponding text in the indexed extracts of the Supreme Court orders after joining lines and normalizing whitespace. For (a) and (d) compare [2009-05, pp. 62–63](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/200905.pdf#page=62). For (b) and (c) use [2013-12, § XIII, p. 9](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/201312.pdf#page=9). For (e) use [2017-18, § XVI, p. 10](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/201718.pdf#page=10). Compare the exception with [2020-03, § V, p. 4](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202003.pdf#page=4) on 1.5(f).
- A search result for the [compiled rule](https://govt.westlaw.com/kyrules/Document/N45D4E370BB6A11ECB07CABA075E1F7F9) also matched the five paragraphs. Its April 1, 2022 effective-date label differs from the January 1, 2018 date of the last listed amendment. The direct court downloads returned HTTP 403 and the live compiled document was unavailable. This comparison cannot establish the entire amendment sequence, certify a current edition or resolve that date discrepancy. Verify the signed orders and conduct date before relying on the text.
- [Order 2009-05, § XXII, p. 75](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/200905.pdf#page=75) deleted the intermediary rule effective [July 15, 2009](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/200905.pdf#page=1). The [warning on E-361, p. 1](https://kybar.org/Portals/0/Admin/Ethics%20Opinions/KBA_E-361.pdf#page=1) corroborates deletion. Confirm the older text if material.
- Both KBA PDFs were read directly. E-458 SHA-256 `4365833cef1a6612ac4672de4728deca1fb46796a2e40b32ca3a7004a7376315`. E-361 SHA-256 `c42647e07a7940fd7fd8165f320c9f91452962c27a78fa30855c972bbd5ce1aa`. Keep those files private. The [KBA terms](https://kybar.org/Terms) reserve rights. This extract relies exclusively on the court’s lawmaking authorship under the [government edicts doctrine](https://www.supremecourt.gov/opinions/19pdf/18-1150_7m58.pdf). No committee wording, added emphasis, private annotations or commercial publication features are reproduced.
- [Order 2022-11, § X, p. 7](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202211.pdf#page=7) removed the year label in Commentary to 1.1 through 8.5. [Section XIII, p. 9](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202211.pdf#page=9) added SCR 3.130(5.8) effective April 1, 2022. The December 9–10 run stopped at 5.7. The supplement includes both passages of the Descrybe 5.8 record, read in document order on December 17. All four numbered blocks matched the indexed order apart from opening parentheses on the labels. No publisher commentary is included. The compiled edition remains unconfirmed.
- For `5.8.json` save the connector’s `jurisdiction`, `citation`, `version_id` (`1f4a8824-6e3e-4a71-b180-d8607a9eeaa6`), `total_chunks` (2), `char_count` (894) and `chunks` array of two raw strings in document order. Omit summaries. Rebuild with `python3 -I tools/build_ky_safekeeping.py E-458.pdf 5.8.json NEW_STAGE`. Compare `ethics-check-ky/references/safekeeping.md` under that stage. The Poppler extraction checks both the complete source hash and a separate hash of the five normalized paragraphs. The original connector builder changes only the gap labels in the header.

### December 9–10 baseline

Built with `tools/build_ky.py` and `tools/jurisdictions/ky.py`. The following source inventory and historical review records describe what each pass recovered. See the December 17 supplement above for the later resolution of the two named conduct numbers.

## December 16, 2026 supplement

The [Kentucky Supreme Court’s Order 2026-42](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf) was entered November 23, 2026. Its amendments take effect July 1, 2027 until further order. Page 51 renumbers the safekeeping rule. The future text cannot establish the operative text of SCR 3.130(1.15) for earlier dates. The order remains separate from all earlier references, which describe only the baseline snapshot.

The order is a public judicial enactment downloaded from the court. The court’s robots exclusions omit the public order path. The linked [state policy](https://www.kentucky.gov/policies/pages/default.aspx) addresses copyright and trademarks. Only the court’s order text is reproduced. No commercial rule service or editorial matter was used for this supplement.

Save the document as `202642.pdf` and run `python3 -I tools/build_court_supplements.py ky <pdf-dir> <references-dir>` to reproduce `references/future-order-2027.md`. The builder verifies the SHA-256 digest, the effective date, entry date and safekeeping heading, and all 207 consecutive page numbers. Each page heading repeats the operative date. Check the PDF for the original typography and signature.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Descrybe legal research connector, records cited "SCR 3.130" and "SCR 3.130(n.n)", read 2026-12-09 (SCR 3.130(8.4) and (8.5) on 2026-12-10). Each record names a page under https://govt.westlaw.com/kyrules/Document/ as its source; the address is printed with each rule. Official publication: https://govt.westlaw.com/kyrules/Index | 65 records: Preamble and Scope (paragraphs I to XXII) and 64 rules; 225 passages; 98,254 characters by the connector's count. The body is unchanged by the December 17 header update. |
| `references/disciplinary-procedure.md`, `admission-discipline.md` | Unconfirmed Descrybe copies | SCR 2.010, 2.014, 2.090, 2.110–2.113, 3.160–3.162, 3.370 and 3.380 |
| `references/opinions-index.md`, `opinions-full.md` | 385 KBA opinion locators, no committee texts | |

**Why a connector.** The Kentucky Court of Justice (https://www.kycourts.gov/Courts/Supreme-Court/Pages/default.aspx) and the Kentucky Bar Association (https://kybar.org/For-Members/Rules-Ethics-Information) both link to https://govt.westlaw.com/kyrules/Index for the Supreme Court Rules. That site answered scripted requests with HTTP 403 and a script challenge, including for its robots file, and no other official copy was found (see the earlier stub's notes, now replaced by this file). The repository owner asked for the rule set to be taken through the connector in this situation; `tools/README.md` step 2 allows it with labelling.

**Method.** For each rule: a connector search by citation (`SCR 3.130(n.n)`, Kentucky, court rules) to find the record, then a reading of that record in document order, all passages. Each response's passages were saved exactly as returned, one file per rule, in a scratch folder outside the repository. `tools/build_ky.py` checks every file against the passage count and character count the connector reported for the record (all 65 match; the connector counts a blank line inside a passage as one character), joins the passages in order with a line break, shows each line break as a paragraph break, and adds a `## SCR 3.130(n.n)` marker, the record's citation and title, and its source address. Nothing was reworded and nothing was filled in.

**What the connector held.** Black-letter rule text only. **No Supreme Court Commentary, no history notes and no effective dates** came back for any record. The Scope text itself says "The Comment accompanying each Rule explains and illustrates the meaning and purpose of the Rule", so comments exist in the official publication and are simply absent here.

## Connector rules on file (64)

1.0 to 1.14, 1.16 to 1.19, 2.1, 2.3, 2.4, 3.1 to 3.9, 4.1 to 4.6, 5.1 to 5.7, 6.1 to 6.5, 7.01, 7.02, 7.03, 7.04, 7.10, 7.15, 7.20, 7.40, 7.50, 7.60, 8.1 to 8.5.

## Connector gaps and follow-up

| Rule number | What happened |
|---|---|
| SCR 3.130(1.15) | Five searches on December 9–10 returned no record. A [separate court rule extract](references/safekeeping.md) now supplies (a)–(e). Check the operative edition. |
| SCR 3.130(2.2) | The connector returned no record. [Order 2009-05, § XXII](references/safekeeping.md) confirms deletion. |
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
4. **Safekeeping.** The later extract is a dated rule copy. Confirm applicable bank rules, client and third-party interests, funding and any changes before applying it.
5. **Selected discipline rules only.** The five unconfirmed texts on file leave gaps in the procedural sequence. Obtain the complete rule set and effective orders before calculating time or acting on a complaint.
6. Not on file: the balance of admission and membership rules, KBA ethics opinions, Attorneys' Advertising Commission regulations and advisory opinions, statutes, case law.

## Connector use

110 successful calls (searches and readings), one at a time. The reading of SCR 3.130(8.4) was then refused with HTTP 429 (no retry-after value) six times over two sessions, after waits of 60 seconds, 70 seconds, 240 seconds and, in the second session, more than 150 seconds. The run stopped there. The limit was not worked around; no further search for 1.15 or 8.5 was attempted that day once the limit was in force. On 2026-12-10 SCR 3.130(8.4) and (8.5) were read and SCR 3.130(1.15) was searched for twice more, one call at a time; the number of calls and any rate-limit events on that day were not recorded in the material handed to this rebuild.

## Original connector verification

- Every saved record matches the connector's own passage count and character count (asserted by `tools/build_ky.py`).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- `python3 -I tools/verify.py` and the skill-creator packager were run.
- Not done: any comparison against https://govt.westlaw.com/kyrules/Index ; any check of the official table of contents; any effective-date check.

## Further verification

Check the [current court rules](https://govt.westlaw.com/kyrules/Index), including the status of SCR 3.130(1.15), Commentary, table of contents, SCR 3 discipline rules and SCR 2 admission rules. Comply with access and publication restrictions.

## Judicial review supplement · December 16, 2026

Two [Supreme Court decisions](references/court-review.md) address E-423 and E-435. Separate the partial vacatur of E-423 on grand jury practice from the ruling on ineffective-assistance waivers in E-435. These are judicial opinions, separate from the committees’ own publications. At that stage the skill was Partial. Only court text is reproduced. Verify against the final reporter and check subsequent treatment before quoting. Descrybe copies are unconfirmed. The case IDs and PDF hashes are in the supplement. Rebuild with `tools/build_advisories.py ky SOURCE STAGE` using Poppler and the Descrybe research copies named by case ID with the .pdf extension.

## Advisory sources checked December 16, 2026

The [KBA directory](https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions) returned 385 unique links with KBA E-series labels and 385 distinct destinations when checked in Chrome. The [factual index](references/opinions-index.md) preserves the displayed numbers and addresses. All pairs were compared to the captured directory. The 73 other numbers in the range 001–458 had no matching numbered PDF link in that check. Do not infer withdrawal or assume a link verifies a holding. Directory entries and the large unconfirmed rule collection require independent source review. The builder records the missing numbers and the four nonstandard addresses at the end of the list.

## December 16, 2026 source check

[Kentucky Supreme Court Order 2026-42](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf#page=51) — The order renumbers SCR 3.130(1.15) as 3.06(1.15) effective July 1, 2027, subject to further order. For earlier conduct, obtain the applicable safekeeping text separately. The future text cannot fill the current trust-account gap.

## Opinion reuse review

[Kentucky Bar Association ethics opinions](https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions) — The Kentucky Supreme Court vacated parts of E-423 on grand jury practice and upheld E-435 on plea waivers. The included judicial opinions are court texts from Descrybe and require comparison to final copies. The KBA opinions themselves require separate reuse clearance.

## Authority and scope review

[Kentucky Bar Association E-458](https://kybar.org/Portals/0/Admin/Ethics%20Opinions/KBA%20E-458.pdf?ver=a96G8kBH-UZb9QXwPYYH_w%3d%3d) — The new index links 385 numbered PDFs. For a third-party claim on client funds, read E-458 with the March 2024 quotation of SCR 3.130(1.15) and check the basis of the claimed interest. The directory does not resolve status or grant permission to reproduce the texts.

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

## Source recovery

[Kentucky Supreme Court Order 2009-05, § XXII, p. 75](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/200905.pdf#page=75) — The order deleted SCR 3.130(2.2). A March 2024 quotation supplies the five paragraphs of Rule 1.15. Verify that edition and the separate Rule 5.8 copy before applying either. Keep the scheduled July 2027 renumbering separate.

## December 20, 2026 source review

**Publication.** [Order 2026-42](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf#page=71) — Check the transition from SCR 3.130 to 3.06 before citing 5.8. The order uses future numbering for July 1, 2027. Until then keep the 2024 quotation of 1.15 separate from the undated connector extracts. The court compilation remains unconfirmed.

| Topic | Local starting line |
|---|---|
| Confidentiality | [SCR 3.130(1.6)](references/rpc.md) · line 206 |
| Current clients | [SCR 3.130(1.7)](references/rpc.md) · line 224 |
| Safekeeping | [SCR 3.130(1.15)](references/safekeeping.md) · line 3 |

Connector text for 1.6 and 1.7. Dated quotation for 1.15.

## U.S. rebuild

[Order 2026-42, p. 36](https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf#page=36) — The July 2027 order moves definitions to 3.01.030 while using 3.06(1.0) for general material. Check the 66-rule table before renumbering. Current connector texts remain unconfirmed.

### Publication checks · December 20, 2026

- All nine earlier references rebuilt byte for byte. The [transition table](references/transition.md) maps every item 20–85 in the court order to the 64 numbered conduct records and the two separate texts for 1.15 and 5.8. Item 19, pp. 31–32, deals with the general material separately. Confirmed the definitions heading on the published page 36. Check the order’s July 1, 2027 effective date and any intervening orders before using a destination.
- The build also checks seven selected admission and five discipline records. It retains 385 Bar links, judicial review of E-423 and E-435, historical judicial ethics advice and the JE-101 recusal decision. The connector omits Commentary. Check safekeeping against the current compilation and court action before treating any Bar opinion as current.

### Reproduction

Use the 65 `3.130_*.json` originals, the twelve `ky*.json` rule inputs of `build_central26.py`, `5.8.json`, `e458.pdf`, `202642.pdf`, `c2127431.pdf`, `c5444615.pdf`, `kentucky.json` and `kyje101.pdf`. The existing `build_practice12.py` generator reads `as104.html.txt`, `parisi.html.txt` and `pene.html.txt` before yielding the Kentucky decision. Retain these three archived support inputs. No territorial text is included.

Use a dedicated input folder containing those sources only. The builder checks the SHA-256 inventory of relative filenames and file digests. Run `python3 -I tools/build_southeast_refresh.py ky INPUT example-skills/ethics-check-ky/references --check` with Poppler available. To stage a new copy, omit `--check` and supply a new destination.

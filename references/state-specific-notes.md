# State-Specific Notes

Before generating the skill, scan this file for your target state. These are notable deviations from the ABA Model Rules pattern that affect how the generated SKILL.md should be worded. The list is not exhaustive — when working a state not listed here, confirm with the user whether the state has a rule-numbering divergence, a distinct trust-account regime, or a unique opinion-issuing structure.

## California

- **Rules renumbering (2018).** California reorganized its RPC effective November 1, 2018 to approximate ABA numbering (1.x, 3.x, etc.). Older opinions frequently cite pre-2018 rules (e.g., Rule 3-100, Rule 3-310, Rule 4-100). The generated skill must instruct the downstream AI agent to map pre-2018 citations to the current numbering before quoting.
- **State Bar Act.** The California Business and Professions Code §§ 6000–6238 ("State Bar Act") supplements the CRPC. Include relevant provisions (e.g., § 6068 duties, § 6091 trust account, § 6106 moral turpitude) in `admission-discipline.md`.
- **Multiple opinion sources.** Include (at minimum) COPRAC opinions. Local bar opinions (LACBA, BASF, SDCBA, OCBA) are influential in their regions — note in the skill that local opinions can supplement but do not override COPRAC.
- **Screening.** California historically disfavored screening to cure conflicts outside the government-lawyer context. Confirm current scope of Rule 1.10 and its comments in the source materials.
- **State Bar Court.** California is the only state with a dedicated attorney discipline trial court. The State Bar Court Rules of Procedure go into `disciplinary-procedure.md`.
- **Fee agreements.** California has a written fee-agreement requirement (Bus. & Prof. Code § 6147 for contingency; § 6148 for hourly) that does not track ABA 1.5. Call this out in the skill.

## New York

- **22 NYCRR Part 1200.** The RPC is promulgated by the four Appellate Divisions as an administrative rule (22 NYCRR Part 1200). Preserve the "22 NYCRR § 1200.0" citation form alongside the RPC number.
- **Multiple opinion-issuing bodies.** NYSBA, NYCLA, ABCNY all issue formal opinions. The generated skill should keep them separately identified and indexed.
- **Discipline by Department.** The four Appellate Departments each run their own grievance committees. Include the 22 NYCRR Part 1240 rules plus the departmental rules in `disciplinary-procedure.md`.
- **Judiciary Law.** §§ 474, 478, 484 and related sections are statutory counterparts to several RPC rules (advertising, UPL, fee splitting). Include them in `admission-discipline.md`.
- **IOLA.** New York uses "IOLA" (Interest on Lawyer Accounts), not "IOLTA"; preserve the state's naming.

## Texas

- **TDRPC numbering.** Texas Disciplinary Rules of Professional Conduct use two-digit subparts (Rule 1.01 "Competent and Diligent Representation", Rule 1.06 "Conflict of Interest: General Rule"). Do not silently convert to ABA numbering — preserve the TDRPC numbers.
- **Ethics opinions.** Professional Ethics Committee for the State Bar of Texas, published in the Texas Bar Journal. Opinion numbers in the 600s–700s as of 2025.
- **Advertising.** Texas has a pre-approval regime for lawyer advertising through the State Bar's Advertising Review Department. Include the advertising rules and committee guidance in the skill.
- **Texas Rules of Disciplinary Procedure** are separate from the TDRPC; place them in `disciplinary-procedure.md`.

## Florida

- **Chapter-prefixed rules.** Florida uses `Rule 4-1.1`, `Rule 4-1.7`, etc. (Chapter 4 is the RPC). Preserve the `4-` prefix in all citations.
- **All-in-one bar rules.** The Rules Regulating the Florida Bar combine admissions, RPC, discipline, trust accounts, and advertising in one document. Split into the four reference files during extraction.
- **Advertising pre-approval.** Florida maintains advertising review; include the rules.
- **Trust account rules.** Rules 5-1.1 through 5-1.2 are the trust account rules, separate from Rule 4-1.15. Include both.

## Illinois

- **Illinois Rules of Professional Conduct (IRPC) 2010.** Closely tracks ABA Model Rules but with state-specific amendments (e.g., Rule 1.15 trust account language; Rule 8.4(j) harassment provision).
- **ARDC opinions.** The Attorney Registration and Disciplinary Commission publishes opinions under its own series. Add ISBA Advisory Opinions as a supplementary category.

## Arizona

- **"ER" prefix.** Arizona labels the rules "Ethical Rules" with the ER prefix (ER 1.0, ER 1.6, ER 1.7). Use `ER x.y` in citations, not `Rule x.y`.
- **Arizona Supreme Court Rule 42** contains the RPC; Rules 31 (admission), 41 (duties), 43 (trust account), 48 (admissions) are separately numbered.
- **Opinions** issued by the State Bar Committee on the Rules of Professional Conduct.

## Utah

- **Supreme Court Rules of Professional Practice.** RPC is at Rule 14-301 et seq. (or currently at Rule 1.x — verify with source). IOLTA at Rule 14-1004 / 14-111 depending on the revision. Verify the current numbering before quoting.
- **Ethics Advisory Opinion Committee.** Opinions numbered by year-series (e.g., "Utah Ethics Op. 19-02").

## Washington

- **Three rule sets.** RPC (conduct), APR (Admission and Practice Rules) and ELC (Rules for Enforcement of Lawyer Conduct) are published separately by Washington Courts, one PDF per rule. Map them to `rpc.md`, `admission-discipline.md` and `disciplinary-procedure.md`.
- **Split trust-account rules.** RPC 1.15A and 1.15B, not a single Rule 1.15.
- **Other license types.** LLLT and LPO rules of conduct exist alongside the lawyer RPC; keep them out of a lawyer skill unless asked.
- **Opinions.** WSBA Advisory Opinions database (about 1,500 active opinions back to 1950); archived and unpublished records must be excluded and listed. Opinions before 2006 apply the former rules.
- See `example-skills/ethics-check-wa/BUILD-NOTES.md` for the full build record.

## Lessons from the Texas, Florida and Illinois builds (December 2026)

- **Texas:** the consolidated TDRPC on the State Bar's site was stale (January 2022); the current text (after the October 1, 2024 renumbering) was on the Supreme Court's rules page. Always check the edition date against recent court orders. Opinions are hosted by the Texas Center for Legal Ethics, one page per opinion; some carry "Revised" in the address.
- **Florida:** the Rules Regulating The Florida Bar are published per chapter; Chapters 3, 4 and 5 map to discipline, conduct and trust accounts. Rules 4-7.1 through 4-7.10 are vacant; advertising starts at Rule 4-7.11. The Bar's site restricts redistribution of its content, so opinions were indexed by number and link only.
- **Illinois:** one official PDF holds all Supreme Court Rules; Article VII is admission and discipline, Article VIII is the Rules of Professional Conduct. Safekeeping is split across Rules 1.15, 1.15A, 1.15B and 1.15C. ISBA's terms prohibit reuse of its opinions, so they were indexed by identifier and link only.
- **D.C.:** the D.C. Bar's terms prohibit including its content in another work without written consent. The partial D.C. build covers court admission and unauthorized practice materials. Conduct rules, Rule XI and Bar ethics opinions remain absent.

## Ohio (built December 2026)

- **Sources.** The Supreme Court of Ohio publishes the Rules of Professional Conduct and the Rules for the Government of the Bar (Gov.Bar R.) as single PDFs. Gov.Bar R. V is disciplinary procedure; the rest covers admission, registration, unauthorized practice, CLE and pro hac vice.
- **Comparison notes.** After each rule and comment the Court prints a comparison to the former Ohio Code and to the ABA Model Rule. Keep them; they are part of the official text and show Ohio's departures.
- **Opinions carry a status.** The Board of Professional Conduct publishes a status list (Withdrawn, Modified, Not Current, CPR Opinion, Former CJC Opinion). One opinion can have several designations on separate table rows; merge the continuation rows or the second designation is lost. Put the status in the index and at the top of each opinion.
- **Broken links.** A few links on the status list were dead; the same opinions were reachable from the Board's subject index under a slightly different file name.

## Michigan (built December 2026)

- **Sources.** The Michigan Supreme Court publishes the MRPC, the Rules Concerning the State Bar and the Board of Law Examiners rules as PDFs, each page stamped with the date of the last order. Chapter 9 of the Michigan Court Rules (discipline) is a web page inside the court's online rules book.
- **Rule 1.0** is scope and applicability, not terminology; the Preamble is part of its comment.
- **Opinions.** The State Bar's "Opinions Interpreting MRPC" page lists opinions rule by rule and is the quickest complete list of opinion identifiers for the conduct rules. R- is formal, RI- informal, J- and JI- judicial.

## Lessons from the second pass (December 2026)

- **Read the agency's terms too, not only the bar's.** The Illinois ARDC's site terms forbid copying its material by any means without consent, so its Commission Rules are linked, not bundled.
- **Standards documents can be bar-authored.** Florida's sanctions standards are a Board of Governors document derived from the ABA Standards; treat them like opinions for rights purposes.
- **Check the court's list of amending orders against the date on your rules file.** New York's list showed a Rule 1.16 amendment one month after the bundled rules' stated date.
- **Browser retrieval has limits.** A site that refuses scripted downloads may load in a browser, but the browser can still block saving more than one file per site. Plan for the user to save PDFs by hand, or to allow multiple downloads for that site.
- **A table-of-contents link is not proof a rule is public.** California's Title 9 lists rule 9.24, but its page returned "Access Denied"; record that and move on.

## Lessons from the third pass (December 2026, 40 more jurisdictions)

- **Robots file and terms first, every host, in full.** Several builders fetched pages before reading the robots file and had to discard the work (Missouri, Oklahoma, Hawaii). Some court sites prohibit automated collection outright (Missouri, Oklahoma, South Carolina, Hawaii, Northern Mariana Islands); some bars name AI agents in their robots file (Mississippi) or set a long crawl delay (Connecticut, 120 seconds).
- **A 403 to a script is not a prohibition.** New Hampshire, Massachusetts, Maryland and Mississippi court sites refuse scripted requests but their robots files, read in a browser, allow the rule pages. Read the robots file in the browser before deciding.
- **The compiled rules may live only on a commercial host.** Maryland, Kentucky and Vermont publish their compiled court rules through Westlaw or LexisNexis sites whose terms forbid copying. Look for a court-hosted PDF or adopting order; otherwise it is a browser save by the user.
- **Research connectors are a fallback, with a label.** Descrybe holds some rule sets one rule per record (Kentucky, Missouri, New Jersey, Tennessee) and lacks others (Massachusetts, Maryland, Mississippi, New Hampshire, Oklahoma, South Carolina, Vermont; territories unsupported). It rate-limits hard: one call at a time, save each record before the next call. Text from it is a working copy: say so in the skill and tell the reader to confirm against the official page.
- **Two-column and scanned PDFs.** Idaho's opinions needed a column-aware extractor (`tools/build_id_twocol.py`); West Virginia's opinions are image scans and were indexed, not bundled.
- **Reprints carry other people's typesetting.** A rule set reprinted with a commercial publisher's footer or annotations (Montana discipline rules, Wyoming annotations) is not the same as the court's order; omit annotations and flag the reprint.
- **Adoption by reference.** American Samoa adopts the ABA Model Rules by reference; the skill bundles the adopting rule and says the model text is not bundled.
- **Language.** Puerto Rico's rules are in Spanish and stay in Spanish; the skill answers from the Spanish text.

## D.C.

- **D.C. Rules of Professional Conduct** diverge from ABA Model Rules in several notable respects (e.g., Rule 5.4 permits certain nonlawyer ownership of law firms). Confirm the current scope.
- **D.C. Bar Legal Ethics Committee** issues opinions. Preserve the "D.C. Bar Op. 382" form.

## Multi-jurisdictional flags

If the user is building a skill for a jurisdiction that routinely interacts with federal tribunals (e.g., immigration, patent, SSA, tax), note that federal agencies may have their own rules of practice that coexist with the state RPC. Do not try to cover those agency rules in the state skill — flag them as outside scope and suggest a separate skill.

## Catchall

For any state not listed above, confirm with the user:

1. Current rule numbering (ABA-style or state-specific)?
2. Any recent (within 5 years) major renumbering?
3. Separate state-statute duties (like California's State Bar Act, New York's Judiciary Law)?
4. Screening permitted to cure conflicts? If so, under what circumstances?
5. Trust-account structure (IOLTA, IOLA, or otherwise) and flat-fee / earned-on-receipt treatment?
6. Self-reporting obligation (ABA Model Rule 8.3 is mandatory; some states made it permissive)?
7. Opinion-issuing bodies (state bar only, or also local bars)?

Incorporate the answers into the State-Specific Considerations section of the generated SKILL.md.

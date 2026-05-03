# State-Specific Notes

Before generating the skill, scan this file for your target state. These are notable deviations from the ABA Model Rules pattern that affect how the generated SKILL.md should be worded. The list is not exhaustive — when working a state not listed here, confirm with the user whether the state has a rule-numbering divergence, a distinct trust-account regime, or a unique opinion-issuing structure.

## California

- **Rules renumbering (2018).** California reorganized its RPC effective November 1, 2018 to approximate ABA numbering (1.x, 3.x, etc.). Older opinions frequently cite pre-2018 rules (e.g., Rule 3-100, Rule 3-310, Rule 4-100). The generated skill must instruct downstream Claude to map pre-2018 citations to the current numbering before quoting.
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

"""Data for example-skills/ethics-check-gu/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Guam',
    xx='gu',
    desc='Guam legal-ethics analyst. Applies, in order: the Guam Rules of Professional Conduct as published by the Judiciary of Guam (adopted by Promulgation Order No. PRM 04-002, Sept. 29, 2003; Compiler of Laws edition 12/21/2023; rules without comments), the Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings (effective August 1, 2021; amended May 6, 2024) and the Guam Rules Governing Admission to the Practice of Law (updated through Promulgation Order No. 06-007-19, October 15, 2026). No ethics opinions are bundled. ABA Model Rules are not primary Guam authority. TRIGGERS: Guam ethics, Guam Rules of Professional Conduct, Supreme Court of Guam, Judiciary of Guam, Guam Bar, Regulation Counsel, Commission on Lawyer Regulation, Investigative Committee, Hearing Panel, pro hac vice Guam, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fee agreement, advertising, discipline, reinstatement.',
    grounding='the Guam Rules of Professional Conduct, the Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings and the Guam Rules Governing Admission to the Practice of Law, all promulgated by the Supreme Court of Guam',
    status="**Materials status: Partial.** On file in full: the Guam Rules of Professional Conduct (58 rules, preamble and scope; the court's publication has no comments), the lawyer disciplinary rules (Rules 1 through 34) and the admission rules (Rules 1 through 9 and Appendix A). The attached 2011 mandatory continuing legal education rule is included as a historical search copy. **Not on file:** ethics opinions, the CLE certification form, Appendix 1 to the disciplinary rules (the ABA Standards for Imposing Lawyer Sanctions), Appendices B and C to the admission rules, Guam statutes on attorneys, and case law beyond the Crisostomo excerpt.",
    hierarchy="""1. **Supreme Court of Guam** decisions and disciplinary decisions interpreting the rules. One extract is bundled. Verify the full case and subsequent history.
2. **Guam Rules of Professional Conduct.** Full text as published by the court (rules only): `references/rpc.md`.
3. **Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings.** `references/disciplinary-procedure.md`.
4. **Guam Rules Governing Admission to the Practice of Law.** `references/admission-discipline.md`.
5. **Ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only. The court's source note says the Guam rules were "Adopted from the 2002 ABA Model Rules of Professional Conduct", so later ABA amendments are not Guam text unless the court adopted them. The court's publication carries no comments; any ABA comment you consult is not part of the bundled Guam text.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| [Guam Compiler of Laws, 4 GCA chapter 15](references/public-service.md) | Selected statutes on conflicts, post-employment work and reliance on advice. | Before taking paid representation, check the employee’s authority, agency, duties and separation date. Section 15401(a)(2) addresses requester reliance. The Commission’s 2026-001 concerns a school fundraiser and supplies no lawyer opinion. |
| [People v. Crisostomo, 2026 Guam 4, ¶¶ 30–54](references/imputation.md) | Selected Supreme Court analysis of an actual conflict, imputation and withdrawal. | Compare individual representation with office-wide imputation, screening and timing of withdrawal. Retrieve the entire decision for the facts and result. |
| `rpc.md` | Guam Rules of Professional Conduct, full text of the rules, preamble and scope. No comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Guam Rules Governing Admission to the Practice of Law, Rules 1 through 9 and Appendix A, followed by historical CLE sections 1–9. | CLE, admission, bar examination, character and fitness, pro hac vice, temporary practice. |
| `disciplinary-procedure.md` | Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings, Rules 1 through 34. | Complaints, investigation, hearings, sanctions, reciprocal discipline, reinstatement, trust-account overdraft notification. |
| `opinions-index.md` | Status note: no opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No ethics opinions are bundled, and no list of Guam ethics opinions was found on the court's site in this build. Open `opinions-index.md`. Note that Rule 5(c) of the disciplinary rules is headed "Advisory Opinions Prohibited" for Regulation Counsel. Never state the number, date or holding of an opinion or discipline decision from memory.""",
    committee_short='outside ethics counsel (Regulation Counsel does not give advisory opinions; see Rule 5(c) of the disciplinary rules)',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Guam R. Prof'l Conduct 1.7(a)`; short form `Rule 1.7(a)`.
- **Disciplinary rules:** `Guam R. Lawyer Disciplinary Enforcement & Disability Proceedings 10`.
- **Admission rules:** `Guam R. Governing Admission to the Practice of Law 8.01`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Source of the text.** The court's source note reads "Adopted pursuant to Promulgation Order No. PRM 04-002 (Sept. 29, 2003). Rule 1.2(d) amended by Promulgation Order No. PRM 19-001-01 (Nov. 8, 2019)" and "Adopted from the 2002 ABA Model Rules of Professional Conduct."
- **Rule 1.2(d)** was amended in 2019; read the Guam text, not the Model Rule.
- **Chapter 2 numbering.** Guam has Rule 2.1 (Advisor), Rule 2.2 (Evaluation for Use by Third Persons) and Rule 2.3 (Lawyer Serving as Third-Party Neutral). Do not assume Model Rule numbers.
- **Continuing education.** In the 2011 attachment at the end of `admission-discipline.md`, check Section 3(a) for active status and proration, 3(b) for carry-over, 4–5 for certification and exemptions, 6 for sanctions and 7–8 for eligible activities. Compare the order cover and Section 9. Verify current court orders and forms before calculating credits or filing dates.
- **Advertising.** Rules 7.1 through 7.6 are in the 2002-era form: Rule 7.2 (Advertising), Rule 7.3 (Direct Contact with Prospective Clients), Rule 7.4, Rule 7.5 (Firm Names and Letterheads), Rule 7.6.
- **Rule 5.5** is titled "Multi-jurisdictional Practice of Law"; read it with admission Rules 8 (pro hac vice) and 9 (temporary practice by foreign lawyers, military spouses, reciprocal admission for attorneys admitted in the Commonwealth of the Northern Mariana Islands).
- **Rule 8.3** is titled "Reporting Professional Misconduct".
- **Trust accounts.** Rule 1.15 (Safekeeping Property) and disciplinary Rule 30 (Maintenance of Trust Funds in an Insured Financial Institution; Overdraft Notification; Verification of Bank Accounts).
- **Discipline structure.** Disciplinary Rule 2 (Commission on Lawyer Regulation), Rule 3 (Investigative Committee), Rule 4 (Hearing Panel), Rule 5 (Regulation Counsel), Rule 9 (Grounds for Discipline), Rule 10 (Sanctions), Rule 22 (reciprocal discipline), Rule 25 (reinstatement and readmission), Rule 27 and Rule 27.1 (duties after discipline; employment of disbarred or suspended lawyers), Rule 32 (Statute of Limitations).
- **Sanctions standards.** Disciplinary Rule 34 adopts the ABA Standards for Imposing Lawyer Sanctions; that appendix is not bundled.
- **The rules document has small typographical slips** (kept as published), and its own contents list omits Rule 1.0 and Rule 1.18 although both are in the text.""",
    currency='Rules of Professional Conduct: Compiler of Laws edition stamped 12/21/2023. Disciplinary rules: edition stamped 05222024. Admission rules: updated through Promulgation Order No. 06-007-19 (October 15, 2026). CLE: 2011 order attachment, later history unverified. Opinions: none bundled.',
)

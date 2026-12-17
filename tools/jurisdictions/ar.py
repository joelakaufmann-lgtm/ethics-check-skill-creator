"""Data for example-skills/ethics-check-ar/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Arkansas',
    xx='ar',
    desc='Arkansas legal-ethics analyst. Applies, in order: the Arkansas Rules of Professional Conduct (current copy from the Arkansas Judiciary, including the December 11, 2025 amendments on non-human assistance and Rule 5.3), the Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law (Sections 1 to 28), and the Rules Governing Admission to the Bar, MCLE rules and Client Security Fund rules. Historical legislative conflict advice only. Does not treat ABA Model Rules as primary Arkansas authority. TRIGGERS: Arkansas ethics, Arkansas Rules of Professional Conduct, Committee on Professional Conduct, Office of Professional Conduct, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15 IOLTA trust account, 1.18, 1.19 client files, 3.3, 4.2, 5.3 nonlawyer assistance, 5.5, 7.1, 7.3, 8.3, 8.4, confidentiality, conflict of interest, advertising, artificial intelligence, pro hac vice, unauthorized practice, reporting misconduct, sanctions, reinstatement.',
    grounding="the Arkansas Rules of Professional Conduct and the Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law",
    status="**Materials status.** On file in full, from the Arkansas Judiciary's Court Rules collection: the Arkansas Rules of Professional Conduct with comments, the Procedures Regulating Professional Conduct of Attorneys at Law, the Rules Governing Admission to the Bar (headed current through June 11, 2026), the Rules for Minimum Continuing Legal Education, the Rules of Court Creating Committee on the Unauthorized Practice of Law, and the Rules of the Client Security Fund Committee. Three historical advisory opinions have external links. Historical Attorney General advice on a lawyer-legislator’s financial interest, adopted by the Ethics Commission. **Not on file:** Bar opinion texts, attorney-disciplinary decisions, administrative orders (including Administrative Order No. 25), the Continuing Legal Education Board's regulations, the Arkansas Code, and case law.",
    hierarchy="""1. **Arkansas Supreme Court** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Arkansas Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law**, Sections 1 to 28: `references/disciplinary-procedure.md`.
4. **Rules Governing Admission to the Bar, Rules for Minimum Continuing Legal Education, the unauthorized practice committee rule and the Client Security Fund rules:** `references/admission-discipline.md`.
5. **Ethics opinions.** The Arkansas Bar Association has published advisory opinions. Three historical links appear in `references/advisory-leads.md`. Association texts remain external.
6. **ABA Model Rules and comments** — interpretive only, and only where Arkansas is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `advisory-leads.md` | Three historical association opinion links and research questions. | Referral fees, referral services and adverse-party contact. |
| `rpc.md` | Arkansas Rules of Professional Conduct, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Admission rules, MCLE rules, unauthorized practice committee rule, Client Security Fund rules. | Admission, comity and pro hac vice, student practice, CLE, unauthorized practice, client security fund. |
| `disciplinary-procedure.md` | The Procedures, Sections 1 to 28. | Complaints, the Committee on Professional Conduct and its panels, hearings, sanctions, interim suspension, reinstatement, trust account overdraft notification. |
| `opinions-index.md` | What was checked for ethics opinions. No opinion list. | When an opinion might exist. |
| `opinions-full.md` | Historical Attorney General advice on a lawyer-legislator’s financial interest, adopted by the Ethics Commission. | For votes affecting a firm client, distinguish disclosure from abstention and check loyalty and confidentiality separately. |""",
    opinions_step="""Read `opinions-full.md` for the separate public authority supplement. For votes affecting a firm client, distinguish disclosure from abstention and check loyalty and confidentiality separately. When researching unauthorized practice, read paragraphs 11 and 12 of the UPL Committee Rule in `admission-discipline.md`. Separate a Committee opinion from a court order, a cease-and-desist letter and the respondent’s appeal route. No private Bar opinion texts are bundled. Read `advisory-leads.md` for three historical sources and `opinions-index.md` for the search limits. Say plainly that an opinion may address the question and must be obtained and read at the source. Never state the number, date or holding of an Arkansas ethics opinion from memory. Attorney-disciplinary decisions of the Committee on Professional Conduct are not advisory opinions and are not on file.""",
    committee_short='the Arkansas Bar Association',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Ark. R. Prof'l Conduct 1.7(a)`; short form `Rule 1.7(a)`.
- **Disciplinary procedure:** `Ark. Sup. Ct. P. Regulating Prof'l Conduct § 17`.
- **Admission:** `Ark. R. Governing Admission to the Bar XIV`.
- **Ethics opinions:** cite only after reading the opinion at the source.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Preamble paragraph [13A]** speaks to the appearance of impropriety; it is Arkansas text.
- **Preamble paragraph [22]** addresses an attorney's use of non-human assistance, including artificial intelligence, and refers to Administrative Order No. 25 (not on file).
- **Rule 5.3** is titled "Responsibilities Regarding Nonlawyer Assistance"; its comment says nonlawyer assistance includes technological tools such as generative artificial intelligence platforms.
- **Rule 1.19** covers client files: definition, retention and destruction. It has no Model Rule number counterpart.
- **Rule 1.15** is titled "Safekeeping Property and Trust Accounts" and covers IOLTA and non-IOLTA trust accounts. Section 28 of the Procedures covers trust account overdraft notification.
- **No Rule 2.2 heading** appears in the Arkansas text; the numbering runs from Rule 2.1 to Rule 2.3.
- **Advertising.** Rules 7.1 through 7.5 are all present (7.4 is "Communication of Fields of Practice and Specialization").
- **Rule 8.3** is titled "Reporting Professional Misconduct"; read its exact triggers.
- **Discipline structure.** Section 3 of the Procedures sets out the Committee on Professional Conduct, Section 4 its panels, Section 5 the Office of Professional Conduct. Section 17 lists sanctions; Section 19 the factors considered in imposing them; Section 21 duties of a sanctioned attorney; Section 22 restrictions on former attorneys; Sections 23 and 24 reinstatement and readmission.
- **Admission.** Rule XIV covers practice by comity and pro hac vice appearance; Rule XV student practice; Rule XVI admission on motion; Rule XVIII admission by transfer of a Uniform Bar Examination score.
- **History notes.** Many rules end with a "HISTORY" note naming the per curiam order that amended them.""",
    currency="Rules of Professional Conduct: the Arkansas Judiciary's current copy, labelled \"Rule Current To 06/12/2025\" on the site but including the per curiam amendments of December 11, 2025. Procedures, MCLE, unauthorized practice and Client Security Fund rules: labelled current to 06/12/2025. Admission rules: current through June 11, 2026. Retrieved December 9, 2026. Selected public opinions checked December 16, 2026. Verify originals, laws and later treatment.",
)

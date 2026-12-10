"""Data for example-skills/ethics-check-mn/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Minnesota',
    xx='mn',
    desc='Minnesota legal-ethics analyst. Applies, in order: the Minnesota Rules of Professional Conduct with comments (amendments effective through July 1, 2026), the Rules on Lawyers Professional Responsibility (through July 14, 2021), the Rules for Admission to the Bar, lawyer registration, continuing legal education and Client Security Board rules, and the 26 numbered Lawyers Professional Responsibility Board Opinions with repeal status. All text is from the Minnesota Office of the Revisor of Statutes. Does not treat ABA Model Rules as primary Minnesota authority. TRIGGERS: Minnesota ethics, MRPC, Minnesota Rules of Professional Conduct, RLPR, Lawyers Professional Responsibility Board, LPRB opinion, admonition, Rule 1.5 flat fee, availability fee, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15 trust account, Appendix 1 books and records, 1.18, 3.3, 4.2, 5.5, 5.8, 7.1, 7.3, 8.3, 8.4, confidentiality, conflicts, advertising, bar admission, lawyer registration, CLE, reinstatement.',
    grounding='the Minnesota Rules of Professional Conduct, the Rules on Lawyers Professional Responsibility, the admission and registration rules, and the opinions of the Lawyers Professional Responsibility Board',
    status="**Materials status.** On file in full, from the Minnesota Office of the Revisor of Statutes (retrieved 2026-12-09): the Minnesota Rules of Professional Conduct with comments and Appendix 1; the Rules on Lawyers Professional Responsibility; the Rules for Admission to the Bar; the Rules of the Supreme Court on Lawyer Registration; the Rules of the Minnesota State Board of Continuing Legal Education; the Rules of the Minnesota Client Security Board; and all 26 numbered Lawyers Professional Responsibility Board Opinions (15 are repealed and carry dates only). **Not on file:** the Supervised Practice Rules, the legal certification rules, the Code of Judicial Conduct, Minnesota Statutes, and case law.",
    hierarchy="""1. **Minnesota Supreme Court** decisions interpreting the rules. None are bundled; verify before citing.
2. **Minnesota Rules of Professional Conduct**, with comments and Appendix 1 (Maintenance of Books and Records): `references/rpc.md`.
3. **Rules on Lawyers Professional Responsibility** (the disciplinary procedure rules): `references/disciplinary-procedure.md`.
4. **Rules for Admission to the Bar, lawyer registration, continuing legal education and Client Security Board rules**: `references/admission-discipline.md`.
5. **Lawyers Professional Responsibility Board Opinions.** Opinion No. 1 states that the Board and the Supreme Court consider the opinions "rule interpretations that guide attorneys' professional conduct even though they are not binding on the Court." Index with status: `references/opinions-index.md`; text: `references/opinions-full.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Minnesota is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Minnesota Rules of Professional Conduct, Rules 1.0 to 8.5 with comments, Preamble and Scope, Appendix 1. | Always when a rule is implicated. |
| `admission-discipline.md` | Part 1 Rules for Admission to the Bar; Part 2 lawyer registration; Part 3 continuing legal education; Part 4 Client Security Board. | Admission, house counsel and temporary licenses, registration fees and status, CLE, client security claims. |
| `disciplinary-procedure.md` | Rules on Lawyers Professional Responsibility, Rules 1 to 30. | Complaints, district committee and Director investigations, panels, petitions, reinstatement, duties after discipline. |
| `opinions-index.md` | Table of the 26 Board opinions: number, title, adopted, amended, status. | First, to find an opinion and check whether it is repealed. |
| `opinions-full.md` | Text of the opinions (repealed opinions carry dates only). | After the index identifies an opinion that is not repealed. |""",
    opinions_step="""Open `opinions-index.md` and read the Status column first: 15 of the 26 opinions are repealed and must not be cited as current guidance. For an opinion with no repeal shown, read its full text in `opinions-full.md` before characterizing it, and give its number, adopted date and any amended date as the index shows them. The opinions are advisory rule interpretations (see Opinion No. 1). Do not state the content of any opinion from memory.""",
    committee_short='the Lawyers Professional Responsibility Board or the Office of Lawyers Professional Responsibility',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Minn. R. Prof. Conduct 1.6(b)`; short form `Rule 1.6(b)`. The rules call themselves "MRPC" in Appendix 1.
- **Disciplinary procedure:** `Rule 8, Rules on Lawyers Professional Responsibility` (short form `Rule 8, RLPR`).
- **Admission:** `Rule 7, Minnesota Rules for Admission to the Bar`.
- **Board opinions:** `Minn. Lawyers Prof. Resp. Bd. Op. 24 (adopted September 30, 2016)`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.6** is structured differently from the Model Rule: paragraph (a) bars knowingly revealing information relating to the representation ("Except when permitted under paragraph (b)"), and paragraph (b) lists the permitted disclosures. Read the whole list.
- **Rule 1.5(b)** has Minnesota provisions on flat fees and availability fees and on written fee agreements; it states that fee agreements may not describe any fee as nonrefundable or earned upon receipt.
- **Rule 1.15 and Appendix 1.** Appendix 1 (Maintenance of Books and Records), adopted by the Lawyers Professional Responsibility Board, lists the trust-account books and records; it is at the end of `rpc.md`.
- **Rule 2.2** (Intermediary) is deleted. **Rules 7.4 and 7.5** are repealed effective September 1, 2022; Rules 7.1, 7.2 and 7.3 remain.
- **Rule 5.8** covers employment of disbarred, suspended, or involuntarily inactive lawyers.
- **Rule 8.3** is titled "Reporting Professional Misconduct"; read its exact triggers.
- **Discipline structure** (`disciplinary-procedure.md`): Rule 3 District Ethics Committee; Rule 4 Lawyers Professional Responsibility Board; Rule 5 Director; Rule 6 Complaints; Rule 8 Director's Investigation; Rule 9 Panel Proceedings; Rule 12 Petition for Disciplinary Action; Rule 18 Reinstatement; Rule 20 Confidentiality; Expunction; Rule 25 Required Cooperation; Rule 26 Duties of Disciplined, Disabled, Conditionally Admitted, or Resigned Lawyer.
- **Admission** (`admission-discipline.md`, Part 1): Rule 6 Admission by Examination; Rule 7 Admission Without Examination; Rules 8 to 10 temporary and house counsel licenses; Rule 11 foreign legal consultants; Rule 16 Conditional Admission.
- **The source prints the heading of Rule 7.1 as "7.1" without the word "Rule".** This is the publisher's form, not an omission in this copy.""",
    currency='Rules of Professional Conduct: amendments effective through July 1, 2026. Rules on Lawyers Professional Responsibility: through July 14, 2021. Rules for Admission to the Bar: through December 2, 2026. Board opinions: Nos. 1 to 26 as published on 2026-12-09.',
)

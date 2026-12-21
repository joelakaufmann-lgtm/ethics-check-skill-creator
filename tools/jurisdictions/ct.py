"""Data for example-skills/ethics-check-ct/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Connecticut',
    xx='ct',
    desc='Connecticut legal-ethics analyst. Applies, in order: the Connecticut Rules of Professional Conduct with official Commentaries, and Chapter 2 (Attorneys) of the Superior Court rules, Sections 2-1 through 2-83 (admission, registration, MCLE, grievance procedure, discipline, client security fund), all from the Official 2026 Connecticut Practice Book. Three government-lawyer rulings. Bar and advertising opinions remain external. Does not treat ABA Model Rules as primary Connecticut authority. TRIGGERS: Connecticut ethics, Connecticut Rules of Professional Conduct, Practice Book, Statewide Grievance Committee, grievance panel, disciplinary counsel, presentment, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.14 impaired capacity, 1.15 IOLTA, 3.3, 4.2, 5.5, 7.2, 7.3, 7.4A specialist, 8.3, 8.4, Sec. 2-16 pro hac vice, 2-15A house counsel, 2-27A MCLE, 2-28A advertising filing, 2-32 complaint, 2-53 reinstatement, client security fund.',
    grounding='the Connecticut Rules of Professional Conduct and Chapter 2 (Attorneys) of the Superior Court rules, both as printed in the Official 2026 Connecticut Practice Book',
    status="**Materials status.** On file in full, from the Official 2026 Connecticut Practice Book: the Rules of Professional Conduct with Preamble, Scope and Commentaries; Practice Book Chapter 2, Sections 2-1 through 2-83. Amendments to Sections 2-36, 2-38 and 2-47 adopted June 11, 2026, to take effect January 1, 2027, are not shown. **Admissions.** Read the separate Bar Examining Committee regulations and distinguish the March 2027 changes. **Public-service opinions only.** Three Citizens’ Ethics Advisory Board rulings on government lawyers, representation and outside practice. **Not on file:** bar-association opinions and advertising opinions, the rest of the Practice Book, the General Statutes, and case law.",
    hierarchy="""1. **Connecticut Supreme Court and Appellate Court** decisions, and Superior Court disciplinary decisions, interpreting the rules. None are bundled; verify before citing.
2. **Rules of Professional Conduct** (Connecticut Practice Book). Full text with official Commentaries: `references/rpc.md`. The Scope section says the Commentaries "are intended as guides to interpretation, but the text of each Rule is authoritative."
3. **Practice Book Chapter 2, Sections 2-29 through 2-83** (grievance procedure, discipline, inactive status, client security fund): `references/disciplinary-procedure.md`.
4. **Practice Book Chapter 2, Sections 2-1 through 2-28B** (admission, registration, MCLE, advertising filings): `references/admission-discipline.md`.
5. **Ethics opinions** of the Connecticut Bar Association and advertising advisory opinions of the Statewide Grievance Committee. Bar guidance must be obtained separately. For statutory conflicts in public service, see the Citizens’ Ethics Advisory Board in `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Connecticut is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rules of Professional Conduct, full text with Preamble, Scope, history notes and Commentaries. | Always when a rule is implicated. |
| `admission-discipline.md` | Practice Book Chapter 2 section list and Secs. 2-1 through 2-28B. | Admission, pro hac vice (Sec. 2-16), authorized house counsel (Sec. 2-15A), registration and clients' funds (Sec. 2-27), MCLE (Sec. 2-27A), advertising filings (Secs. 2-28A, 2-28B). |
| `bar-examiners.md` | Bar Examining Committee Articles I–X and dated notices. | Read Article VI with Chapter 2 for character and fitness. Verify amendments and effective dates. |
| `disciplinary-procedure.md` | Practice Book Secs. 2-29 through 2-83. | Complaints, grievance panels, Statewide Grievance Committee, sanctions, presentments, interim suspension, reinstatement, client security fund. |
| `opinions-index.md` | Three public-service rulings, sources and reliance limits. | Government practice or transitions. |
| `opinions-full.md` | Three Citizens’ Ethics Advisory Board rulings on government lawyers, representation and outside practice. | Check the public ethics statute and the published decision before reliance. |""",
    opinions_step="""For a current or former public lawyer, open `opinions-index.md` and `opinions-full.md` for the Citizens’ Ethics Advisory Board rulings. Identify the matter, employer, role and dates. Verify the published decision, statutory coverage, material facts, later authority and limits on reliance. Analyze Rules 1.6, 1.7 and 1.11 separately as applicable. These statutory opinions do not clear conduct under the professional rules. Obtain any relevant bar opinion from its issuer. Do not infer a holding or number from memory.""",
    committee_short='the Connecticut Bar Association Committee on Professional Ethics (or, for advertising, the Statewide Grievance Committee under Sec. 2-28B)',
    report_rule='Rule 8.3',
    citations="""- **Rules of professional conduct:** `Conn. Rules of Prof'l Conduct R. 1.7(a)`; short form `Rule 1.7 (a)`. The Practice Book prints subsection references with a space, as in "Rule 1.0 (f)".
- **Practice Book sections:** `Practice Book § 2-32`; the text itself writes "Section 2-32" and "Sec. 2-32".
- **Ethics opinions:** cite only after reading the opinion at the source, in the form its publisher gives it.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Commentaries are official.** Each rule is followed by a history note and a Commentary printed in the Practice Book.
- **Rule 1.5** requires certain fee communications in writing; read its text for which ones.
- **Rule 1.14** is titled "Client with Impaired Capacity".
- **Rule 1.15** contains the IOLTA account provisions and their definitions. Sec. 2-27 adds registration and clients' funds requirements, including review and audit of accounts.
- **Rule 2.2** (Intermediary) is printed as repealed as of January 1, 2007.
- **Rule 5.5** refers to Practice Book Section 2-44A for the definition of the practice of law. The Practice Book prints this rule's heading without a period after the number.
- **Advertising.** Rule 7.2 is titled "Communications concerning a Lawyer's Services: Specific Rules" and includes a record-keeping requirement; Rules 7.4A to 7.4C cover certification as a specialist; Secs. 2-28A and 2-28B cover mandatory filing of advertisements and advance advisory opinions from the Statewide Grievance Committee.
- **Rule 8.3** includes a sentence barring settlement of a civil dispute on condition that misconduct not be reported; read its exact terms.
- **Discipline structure.** Sec. 2-29 grievance panels; Sec. 2-32 filing complaints; Sec. 2-33 Statewide Grievance Committee; Sec. 2-34A disciplinary counsel; Sec. 2-37 sanctions and conditions; Sec. 2-38 appeal; Sec. 2-39 reciprocal discipline; Sec. 2-42 conduct constituting threat of harm to clients; Sec. 2-47 presentments; Sec. 2-47A disbarment for misappropriation of funds; Sec. 2-53 reinstatement; Sec. 2-82 admission of misconduct and discipline by consent.
- **Admission and practice.** Sec. 2-13 attorneys of other jurisdictions; Sec. 2-15A authorized house counsel; Sec. 2-16 appearing pro hac vice; Sec. 2-27A minimum continuing legal education.
- **Pending changes.** Amendments to Secs. 2-36, 2-38 and 2-47 take effect January 1, 2027 and are not in the bundled text (see the note at the head of `disciplinary-procedure.md`).""",
    currency='Rules of Professional Conduct and Practice Book Chapter 2: Official 2026 Connecticut Practice Book. Amendments adopted June 11, 2026 (effective January 1, 2027) are not included. Three Citizens’ Ethics Advisory Board rulings on government lawyers, representation and outside practice.',
)

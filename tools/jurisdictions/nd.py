"""Data for example-skills/ethics-check-nd/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='North Dakota',
    xx='nd',
    desc='North Dakota legal-ethics analyst. Applies, in order: the North Dakota Rules of Professional Conduct with comments (N.D.R. Prof. Conduct; court pages retrieved 2026-12-09, latest effective date printed 9/1/2026), the North Dakota Rules for Lawyer Discipline (N.D.R. Lawyer Discipl.), the North Dakota Standards for Imposing Lawyer Sanctions and the Admission to Practice Rules. Includes SBAND opinion locators by rule, without opinion text. Does not treat ABA Model Rules as primary North Dakota authority. TRIGGERS: North Dakota ethics, N.D.R. Prof. Conduct, North Dakota Rules of Professional Conduct, SBAND, Disciplinary Board, district inquiry committee, hearing panel, disciplinary counsel, State Board of Law Examiners, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 1.19 client files, 3.3, 4.2, 4.5 inadvertent transmission, 5.5, 7.1, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fees, advertising, pro hac vice, reinstatement, lawyer sanctions.',
    grounding='the North Dakota Rules of Professional Conduct, the North Dakota Rules for Lawyer Discipline, the North Dakota Standards for Imposing Lawyer Sanctions and the Admission to Practice Rules',
    status="**Complete by category.** Three North Dakota Attorney General opinions on a former prosecutor, outside counsel and insurance defense appointments. No SBAND texts. On file in full, from the North Dakota Court System's rule pages (retrieved 2026-12-09): the Rules of Professional Conduct with comments, the Rules for Lawyer Discipline, the Standards for Imposing Lawyer Sanctions and the Admission to Practice Rules. Each rule carries the \"Effective Date\" the court prints on its page. SBAND opinion links are indexed by rule. **Not on file:** SBAND opinion texts, the Rules on Limited Practice of Law by Law Students, continuing legal education rules, the Code of Judicial Conduct, North Dakota Century Code provisions, and case law.",
    hierarchy="""1. **North Dakota Supreme Court** decisions interpreting the rules. None are bundled; verify before citing.
2. **North Dakota Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **North Dakota Rules for Lawyer Discipline** and **North Dakota Standards for Imposing Lawyer Sanctions.** Full text: `references/disciplinary-procedure.md`.
4. **Admission to Practice Rules.** Full text: `references/admission-discipline.md`.
5. **State Bar Association of North Dakota ethics opinions.** Index only. See `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where North Dakota is silent or ambiguous. North Dakota's numbering and text differ from the Model Rules in places.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | North Dakota Rules of Professional Conduct: Preamble, Scope and Rules 1.0 to 9.1, with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Admission to Practice Rules 1 to 18, including pro hac vice admission and registration of nonresident lawyers (Rule 3). | Admission, pro hac vice, temporary license, admission by motion. |
| `disciplinary-procedure.md` | Rules for Lawyer Discipline (Rules 1.0 to 6.8) and Standards for Imposing Lawyer Sanctions. | Complaints, inquiry committees, hearing panels, sanctions, reciprocal discipline, reinstatement, diversion. |
| `opinions-index.md` | 359 SBAND references by rule to 226 distinct PDF links. | When an opinion might exist. |
| `opinion-locators.md` | A separate check of ambiguous labels and links across 359 SBAND entries. | Check the source before citing. |
| `opinions-full.md` | Three North Dakota Attorney General opinions on a former prosecutor, outside counsel and insurance defense appointments. No SBAND texts. | Check issuer, scope and current law. |""",
    opinions_step="""For public counsel, read 95-L-154 on the parole letter and 2001-L-37 with 2002-L-10 on retaining counsel. Check current statutes independently. Use `opinion-locators.md` to narrow the search. Five exact labels lead to multiple PDF addresses. One address carries both 15-02 and 2015-02. Compare PDF captions, dates and revisions before combining records. Reprint rights remain unconfirmed. Find candidate links by rule and identifier in `opinions-index.md`. Keep repeated entries and check for different filenames or versions. Compare the current court rule with the historic topic heading, especially Rule 1.18. Say plainly that an opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short='the State Bar Association of North Dakota',
    report_rule='Rule 8.3',
    citations="""- **Rules:** Rule 9.1 says the rules "may be cited as "N.D.R. Prof. Conduct."": `N.D.R. Prof. Conduct 1.7(a)`; short form `Rule 1.7(a)`.
- **Discipline rules:** Rule 6.8 says they "may be cited as "N.D.R. Lawyer Discipl."": `N.D.R. Lawyer Discipl. 3.1`.
- **Admission rules:** Rule 18 says they "may be cited as "Admission to Practice R."": `Admission to Practice R. 3`.
- **Sanctions standards:** their title-and-citation section says they "may be cited as "N.D. Stds. Imposing Lawyer Sanctions."": `N.D. Stds. Imposing Lawyer Sanctions 9.0`.
- **Official supplemental opinions:** cite the issuing body, number, date and original page or paragraph.
- **Bar ethics opinions:** cite only after reading the opinion at the source, in the form the opinion itself uses.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.0** is titled "Terms" and holds the definitions.
- **Rule numbering differs from the Model Rules in places.** Rule 2.2 is "Evaluation for Use by Third Persons" and Rule 2.3 is "Lawyer Serving as Third-Party Neutral". Do not assume a Model Rule number maps to the same North Dakota rule.
- **Rule 1.15** is titled "Safekeeping Property and Professional Liability Insurance Disclosure".
- **Rule 1.19** covers files, papers, and property related to a representation.
- **Rule 4.5** covers "Inadvertent Transmission".
- **Rule 1.14** is titled "Client With Limited Capacity"; **Rule 1.18** covers duties to a prospective client.
- **Rule 8.3** is titled "Reporting Professional Misconduct"; read its exact triggers.
- **Rule 9.1** gives the title and citation form.
- **Discipline structure.** Rules for Lawyer Discipline 2.1 (The Disciplinary Board), 2.2 (Operations Committee), 2.3 (Hearing Panels), 2.4 (District Inquiry Committees), 2.5 (Disciplinary Counsel); 1.3 forms of discipline; 4.4 reciprocal discipline; 4.5 reinstatement; 6.6 diversion from discipline.
- **Sanctions.** The Standards for Imposing Lawyer Sanctions are bundled after the discipline rules; Standard 9.0 covers aggravation and mitigation.
- **Admission.** Admission to Practice Rule 3 covers pro hac vice admission and registration of nonresident lawyers; Rule 7 admission by motion; Rule 6.1 a temporary license.
- **Effective dates.** Each rule page prints its own "Effective Date"; quote it when currency matters.""",
    currency='All rule sets: North Dakota Court System pages retrieved 2026-12-09; the latest effective date printed on a conduct rule or discipline rule is 9/1/2026, and on an admission rule 11/1/2026. Opinions: SBAND subject pages indexed 2026-12-16. Three Attorney General letters from 1995–2002, checked December 16, 2026.',
)

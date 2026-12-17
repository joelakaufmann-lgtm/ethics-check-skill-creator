"""Data for example-skills/ethics-check-mt/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Montana',
    xx='mt',
    desc='Montana legal-ethics analyst. Applies, in order: the Montana Rules of Professional Conduct (State Law Library of Montana copy; date of last amendment printed as 29OCT2020; no comments), the Rules for Lawyer Disciplinary Enforcement (effective January 1, 2021), the Commission on Practice Operating Rules, and the admission rules (Rules for Admission to the Bar of Montana, Board of Bar Examiners\' Rules, Character and Fitness rules). Historical county attorney advice only. Consult Bar opinions separately. Does not treat ABA Model Rules as primary Montana authority. TRIGGERS: Montana ethics, Montana Rules of Professional Conduct, MRPC, Office of Disciplinary Counsel, ODC, Commission on Practice, RLDE, Review Panel, Adjudicatory Panel, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18 IOLTA, 1.20 prospective clients, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, 8.5, confidentiality, conflict of interest, trust account, fees, advertising, reporting misconduct, grievance, reinstatement, pro hac vice.',
    grounding='the Montana Rules of Professional Conduct, the Rules for Lawyer Disciplinary Enforcement and the Montana admission rules',
    status="**Complete by category, historical public-lawyer opinions only.** On file in full: the Montana Rules of Professional Conduct (59 rule headings; the copy prints no comments), the Rules for Lawyer Disciplinary Enforcement (35 rules), the Commission on Practice Operating Rules, and four admission and practice rule sets. The three Attorney General opinions are for historical research only. **Not on file:** State Bar ethics opinions and the State Bar's annotations, the Rules for Continuing Legal Education, the Rules on Arbitration of Fee Disputes, Montana Code Annotated provisions, and case law.",
    hierarchy="""1. **Montana Supreme Court** decisions interpreting the rules and deciding lawyer discipline. None are bundled; verify before citing.
2. **Montana Rules of Professional Conduct.** Full text: `references/rpc.md`.
3. **Rules for Lawyer Disciplinary Enforcement** and the Commission on Practice Operating Rules. Full text: `references/disciplinary-procedure.md`.
4. **Admission and practice rules** (Rules for Admission to the Bar of Montana; Board of Bar Examiners' Rules; Rules of Procedure of the Committee on Character and Fitness; Rules for the Regulation of the Practice of Law). Full text: `references/admission-discipline.md`.
5. **State Bar of Montana ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Montana is silent or ambiguous. The Montana copy on file prints no comments.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Montana Rules of Professional Conduct, full text. | Always when a rule is implicated. |
| `admission-discipline.md` | Four admission and practice rule sets, full text; note of what is not on file. | Admission, bar examination, character and fitness, practice by out-of-state lawyers. |
| `disciplinary-procedure.md` | Rules for Lawyer Disciplinary Enforcement and Commission on Practice Operating Rules, full text. | Grievances, panels, sanctions, reciprocal discipline, reinstatement, trustees. |
| `opinions-index.md` | Three historical Attorney General opinion locators and a route to the Bar. | When an opinion might exist. |
| `opinions-full.md` | County attorney conflicts and billing, 1919–26. | Historical analysis only. |""",
    opinions_step="""Use `opinions-index.md` and `opinions-full.md` for historical research on county attorney conflicts and billing only. Attribute each to the Attorney General by volume, printed page and date if shown. Never describe the historical opinions as current rules or State Bar advice. Say plainly that a State Bar of Montana ethics opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short="the State Bar of Montana (its General Counsel's office gives informal guidance; see `opinions-index.md`)",
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Mont. R. Prof'l Conduct 1.7(a)`; short form `Rule 1.7(a)`. The source prints headings as "RULE 1.7:".
- **Disciplinary procedure:** `Mont. R. Lawyer Disciplinary Enforcement 9` (the rules call themselves "RLDE").
- **Admission:** `Rules for Admission to the Bar of Montana`, by section as printed.
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the State Bar prints.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Preamble.** Paragraph (1) reads "A lawyer shall always pursue the truth." Paragraph (6) addresses counseling clients on Montana's cannabis-related laws.
- **No comments.** The copy on file prints rule text only. Do not attribute ABA comment language to Montana.
- **Numbering differs from the ABA Model Rules.** Rule 1.17 is "Government Employment"; Rule 1.18 is the Interest on Lawyer Trust Accounts (IOLTA) Program; Rule 1.19 is "Sale of Law Practice"; Rule 1.20 is "Duties to Prospective Clients"; Rule 2.2 is "Evaluation for Use by Third Persons"; Rule 2.3 is "Lawyers Serving as Third-Party Neutral". Always check the Montana number.
- **Advertising.** Rule 7.4 is marked "(eliminated)"; Rules 7.1, 7.2, 7.3 and 7.5 are in force.
- **Rule 8.5** is "Jurisdiction and Certification" and includes a certification requirement for lawyers not admitted in Montana.
- **Rule 1.15** covers safekeeping property; read it with Rule 1.18 for trust accounts.
- **Discipline structure.** RLDE Rule 2 Commission on Practice; Rule 3 Review Panels; Rule 4 Adjudicatory Panels; Rule 5 Office of Disciplinary Counsel; Rule 8 grounds for discipline; Rule 9 discipline and sanctions; Rule 11 limitation on time to bring a complaint; Rule 20 access to disciplinary information; Rule 26 discipline by consent; Rule 27 reciprocal discipline; Rule 29 reinstatement; Rule 30 notice to clients and others; Rule 33 appointment of a trustee.""",
    currency='Rules of Professional Conduct: State Law Library copy, date of last amendment printed as 29OCT2020, retrieved 2026-12-09; not checked against later court orders. Rules for Lawyer Disciplinary Enforcement: effective January 1, 2021. Three historical Attorney General opinions on file. State Bar opinions external.',
)

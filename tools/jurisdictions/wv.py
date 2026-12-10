"""Data for example-skills/ethics-check-wv/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='West Virginia',
    xx='wv',
    desc='West Virginia legal-ethics analyst. Applies, in order: the West Virginia Rules of Professional Conduct with comments (Supreme Court of Appeals; comprehensive amendments effective January 1, 2015; court web copy retrieved 2026-12-09), the Rules of Lawyer Disciplinary Procedure and the Rules for Admission to the Practice of Law. Legal Ethics Opinions (L.E.O.) are indexed by number and title with addresses, but no opinion text is bundled (the published files are image scans). Does not treat ABA Model Rules as primary West Virginia authority. TRIGGERS: West Virginia ethics, West Virginia Rules of Professional Conduct, Lawyer Disciplinary Board, Office of Lawyer Disciplinary Counsel, ODC, L.E.O., Investigative Panel, Hearing Panel, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, confidentiality, conflict of interest, safekeeping property, fees, advertising, solicitation, reporting misconduct, ethics complaint, annulment, reinstatement, pro hac vice.',
    grounding='the West Virginia Rules of Professional Conduct, the Rules of Lawyer Disciplinary Procedure and the Rules for Admission to the Practice of Law',
    status="**Materials status.** On file in full: the Rules of Professional Conduct with comments (court web copy, retrieved 2026-12-09), the Rules of Lawyer Disciplinary Procedure, and the Rules for Admission to the Practice of Law. On file as an index only: 112 entries from the official list of Legal Ethics Opinions. **Not on file:** the text of every Legal Ethics Opinion, the State Bar Bylaws and Administrative Rules, the Standards of Professional Conduct, West Virginia Code provisions on attorneys, and case law.",
    hierarchy="""1. **Supreme Court of Appeals of West Virginia** decisions interpreting the rules and deciding lawyer discipline. None are bundled; verify before citing.
2. **West Virginia Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **Rules of Lawyer Disciplinary Procedure.** Full text: `references/disciplinary-procedure.md`.
4. **Rules for Admission to the Practice of Law.** Full text: `references/admission-discipline.md`. State Bar Bylaws, Administrative Rules and statutes are not on file.
5. **Legal Ethics Opinions (L.E.O.)**, published by the Office of Lawyer Disciplinary Counsel. Index only: `references/opinions-index.md`. No opinion text is bundled.
6. **ABA Model Rules and comments** — interpretive only, and only where West Virginia is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | West Virginia Rules of Professional Conduct, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Rules for Admission to the Practice of Law, full text; note of what is not on file. | Admission, character, pro hac vice, law student practice. |
| `disciplinary-procedure.md` | Rules of Lawyer Disciplinary Procedure, full text. | Complaints, panels, sanctions, reciprocal discipline, reinstatement, advisory opinions. |
| `opinions-index.md` | Official list of Legal Ethics Opinions: identifier, title, address. | To find whether an opinion may exist on a topic. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No opinion text is bundled. Search `opinions-index.md` by title words for an entry that may be on point, and give the user its identifier, title and address exactly as listed. Say plainly that the opinion must be read at the source and that it may have been vacated or superseded; the index carries only the status that the list titles themselves state. Never state the holding or date of an opinion from memory.""",
    committee_short='the Lawyer Disciplinary Board or the Office of Lawyer Disciplinary Counsel (see Rules 2.15 and 2.16 of the Rules of Lawyer Disciplinary Procedure)',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `W. Va. R. Prof'l Conduct 1.7(a)`; short form `Rule 1.7(a)`. The source prints headings as "Rule 1.7".
- **Disciplinary procedure:** `W. Va. R. Lawyer Disciplinary P. 3.15`.
- **Admission:** `W. Va. R. Admission to the Practice of Law 8.0`.
- **Ethics opinions:** `L.E.O. 2024-01` as the official list prints it (only after reading it at the source).""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 2.2** (Intermediary) is marked deleted.
- **Rule 1.15** is "Safekeeping Property"; read it for trust-account duties.
- **Rule 5.5** covers unauthorized practice and multijurisdictional practice.
- **Advertising.** Rules 7.1 through 7.5 are all present (communications, advertising, solicitation of clients, fields of practice, firm names).
- **Rule 8.3** is "Reporting Professional Misconduct"; read its exact triggers.
- **Discipline structure.** Rule 1 Lawyer Disciplinary Board; Rule 2 Investigative Panel (2.14 limitation of complaints); Rule 3 Hearing Panel (3.15 permissible sanctions, 3.16 factors in imposing sanctions, 3.20 reciprocal discipline, 3.28 duties of disbarred or suspended lawyers, 3.30 to 3.33 reinstatement); Rule 4 Office of Disciplinary Counsel.
- **Advisory opinions.** Rule 2.15 covers informal advisory opinions or ethics advice; Rule 2.16 covers formal advisory opinions.
- **Admission.** Rule 3.5 admission by transferred UBE score; Rule 4.0 admission without examination; Rule 8.0 admission pro hac vice; Rule 10.0 legal assistance by law students.
- **Web copies.** The court's terms of use say copies of rules on its site are not the official versions; say so when exact wording matters.""",
    currency='Rules of Professional Conduct: court web copy retrieved 2026-12-09 (comprehensive amendments effective January 1, 2015; no edition date printed). Rules of Lawyer Disciplinary Procedure: web copy retrieved 2026-12-09 (latest amendment note seen: December 16, 2024). Opinions: index only, list as of 2026-12-09.',
)

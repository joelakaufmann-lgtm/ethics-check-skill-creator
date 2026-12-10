"""Data for example-skills/ethics-check-va/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Virginia',
    xx='va',
    desc='Virginia legal-ethics analyst. Applies, in order: the Virginia Rules of Professional Conduct (Rules of the Supreme Court of Virginia, Part 6, Section II; edition dated July 27, 2026) and the disciplinary procedure in Part 6, Section IV, Paragraph 13 (effective December 1, 2025). Virginia State Bar Legal Ethics Opinions (LEOs) are not bundled; the skill points to them. Does not treat ABA Model Rules as primary Virginia authority. TRIGGERS: Virginia ethics, Virginia Rules of Professional Conduct, Virginia State Bar, VSB, LEO, Paragraph 13, district committee, Disciplinary Board, bar counsel, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 2.10, 2.11 mediator, 3.3, 4.2, 5.5, 5.8 lawyer leaving a firm, 7.1, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fee agreement, advertising, reporting misconduct, bar complaint, reinstatement.',
    grounding='the Virginia Rules of Professional Conduct and Paragraph 13 of Part 6, Section IV of the Rules of the Supreme Court of Virginia',
    status="**Materials status.** On file in full: the Virginia Rules of Professional Conduct with comments (July 27, 2026) and Paragraph 13 (December 1, 2025). **Not on file:** every Legal Ethics Opinion, the unauthorized practice rules and opinions, the rest of Part 6 (bar organization, admission-related paragraphs, MCLE), Virginia Code provisions on attorneys, and case law.",
    hierarchy="""1. **Supreme Court of Virginia** decisions and disciplinary decisions interpreting the rules. None are bundled; verify before citing.
2. **Virginia Rules of Professional Conduct.** Full text with comments, Virginia Code Comparison and Committee Commentary: `references/rpc.md`.
3. **Paragraph 13, Procedure for Disciplining, Suspending, and Disbarring Attorneys.** Full text: `references/disciplinary-procedure.md`.
4. **Other parts of Part 6 and Virginia statutes on attorneys.** Not on file; see `references/admission-discipline.md`.
5. **Virginia State Bar Legal Ethics Opinions (LEOs).** **None are bundled**; see `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Virginia is silent or ambiguous. Virginia keeps several rules without a Model Rule counterpart and has deleted others.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Virginia Rules of Professional Conduct, full text with comments and commentary. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: what is not on file and where it is published. | Admission, MCLE, bar organization questions. |
| `disciplinary-procedure.md` | Paragraph 13, full text. | Complaints, district committees, Disciplinary Board, sanctions, reinstatement, duties after suspension or revocation. |
| `opinions-index.md` | Where LEOs are published. No opinion list. | When an LEO might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No Legal Ethics Opinions are bundled. Open `opinions-index.md` for where they are published. Say plainly that an LEO may address the question and must be read at the source. Never state the number, date or holding of an LEO from memory. The rules text itself cites a few LEOs by number; treat those as pointers only.""",
    committee_short='the Virginia State Bar',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Va. Rules of Prof'l Conduct R. 1.7(a)`; short form `Rule 1.7(a)`.
- **Disciplinary procedure:** `Va. Sup. Ct. R. Pt. 6, § IV, ¶ 13-6`.
- **Ethics opinions:** `Va. Legal Ethics Op. 1871` (only after reading it at the source).""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.6** uses Virginia's own two-part definition of protected information (see the Committee Commentary after the rule).
- **Rules 2.10 (Third Party Neutral) and 2.11 (Mediator)** are Virginia rules.
- **Rule 5.8** covers notification to clients when a lawyer leaves a law firm.
- **Advertising.** Rule 7.1 and Rule 7.3 are in force; Rules 7.2, 7.4 and 7.5 are marked deleted. Rule 7.6 covers political contributions.
- **Rule 8.3** is titled "Reporting Misconduct"; read its exact triggers.
- **Rule 1.15** covers safekeeping property and trust accounting.
- **Virginia Code Comparison** notes after most rules map to the former Virginia Code of Professional Responsibility (DR numbers), useful for older authority.
- **Discipline structure.** Paragraph 13-4 and 13-7 district committees; 13-6 Disciplinary Board; 13-8 bar counsel; 13-10 processing of complaints; 13-16 district committee proceedings; 13-25 reinstatement; 13-29 duties of a disbarred or suspended respondent; 13-30 confidentiality.""",
    currency='Rules of Professional Conduct: edition dated July 27, 2026. Paragraph 13: effective December 1, 2025. Opinions: none bundled.',
)

"""Data for example-skills/ethics-check-al/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Alabama',
    xx='al',
    desc='Alabama legal-ethics analyst. Applies, in order: the Alabama Rules of Professional Conduct with comments, the Alabama Rules of Disciplinary Procedure and the Rules Governing Admission to the Alabama State Bar, all as published by the Alabama Judicial System and retrieved December 9, 2026. Alabama State Bar formal opinions are indexed by number and title only; their text is not bundled. Does not treat ABA Model Rules as primary Alabama authority. TRIGGERS: Alabama ethics, Alabama Rules of Professional Conduct, Alabama State Bar, Office of General Counsel, formal opinion, Disciplinary Commission, Disciplinary Board, Disciplinary Hearing Officer, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, IOLTA, 2.2 intermediary, 3.3, 3.10 threatening criminal prosecution, 4.2, 5.5, 7.2, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fee agreement, advertising, reporting misconduct, bar complaint, reinstatement, pro hac vice, authorized house counsel.',
    grounding='the Alabama Rules of Professional Conduct, the Alabama Rules of Disciplinary Procedure and the Rules Governing Admission to the Alabama State Bar',
    status="**Materials status.** On file in full, from the Alabama Judicial System's Rules of Court pages (retrieved December 9, 2026): the Alabama Rules of Professional Conduct with comments, the Alabama Rules of Disciplinary Procedure, and the Rules Governing Admission to the Alabama State Bar. The source prints no single edition date; each rule carries its own amendment notes. **Index only:** 141 Alabama State Bar formal opinions, by number and title with links. **Not on file:** the text of any opinion, the Alabama Standards for Imposing Lawyer Discipline, the continuing legal education, client security fund and specialization rules, Alabama Code provisions on attorneys, and case law.",
    hierarchy="""1. **Supreme Court of Alabama** decisions and disciplinary decisions interpreting the rules. None are bundled; verify before citing.
2. **Alabama Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **Alabama Rules of Disciplinary Procedure.** Full text: `references/disciplinary-procedure.md`.
4. **Rules Governing Admission to the Alabama State Bar.** Full text: `references/admission-discipline.md`.
5. **Alabama State Bar formal opinions.** Indexed by number and title only: `references/opinions-index.md`. No opinion text is bundled.
6. **ABA Model Rules and comments** — interpretive only, and only where Alabama is silent or ambiguous. Never assume the Alabama text matches the Model Rule.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Alabama Rules of Professional Conduct, full text with comments; preamble, scope and terminology. | Always when a rule is implicated. |
| `admission-discipline.md` | Rules Governing Admission to the Alabama State Bar, Rule I through Rule VIII, with fee schedule. | Admission, character and fitness, pro hac vice (Rule VII), authorized house counsel (Rule VIII). |
| `disciplinary-procedure.md` | Alabama Rules of Disciplinary Procedure, Rule 1 through Rule 36. | Complaints, Disciplinary Commission and Disciplinary Board, types of discipline, suspension, reinstatement, confidentiality. |
| `opinions-index.md` | 141 formal opinions by number and title, with links. No text, dates or status. | To find whether an opinion may exist on a topic. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No opinion text is bundled. Search `opinions-index.md` by keyword for a formal opinion whose title matches the issue, give the user its number, title as listed and address, and say that it must be read at the source before it is relied on. The index carries no dates and no withdrawn or superseded status, and several numbers appear twice in the State Bar's list with different titles; say so when it matters. Never state a holding or a date from memory.""",
    committee_short="the Alabama State Bar's Office of General Counsel",
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Ala. R. Prof. Conduct 1.7(a)`; short form `Rule 1.7(a)`.
- **Disciplinary procedure:** `Ala. R. Disc. P. 12`.
- **Admission:** `Rule VII, Rules Governing Admission to the Alabama State Bar`.
- **Ethics opinions:** `Ala. State Bar Formal Op. 2010-02` (only after reading it at the source).""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.6** has its own list of permitted disclosures in paragraph (b); read it rather than assuming the Model Rule exceptions.
- **Rule 1.7** is titled "Conflict of Interest: General Rule" and **Rule 1.8** "Conflict of Interest: Prohibited Transactions".
- **Rule 1.10** is "Imputed Disqualification: General Rule"; read it before saying whether a screen cures a conflict.
- **Rule 1.15** covers safekeeping property and IOLTA; an IOLTA Foundation Disclosure Form follows it. Its note shows an amendment effective 2-15-2025.
- **Rule 2.2 (Intermediary)** is in force in Alabama.
- **Rule 3.10** is "Threatening Criminal Prosecution".
- **Rule 6.6** is "Special Membership for Pro Bono Services"; **Rule 7.6** is "Professional Cards of Nonlawyers"; **Rule 7.7** is rescinded.
- **Rule 8.3** is "Reporting Professional Misconduct"; read its exact wording.
- The index page lists no Rule 1.17 or Rule 1.18.
- **Discipline structure** (Rules of Disciplinary Procedure): Rule 4 the Disciplinary Board; Rule 4.2 the Disciplinary Hearing Officer; Rule 5 the Disciplinary Commission; Rule 6 the General Counsel; Rule 7 local grievance committees; Rule 8 types of discipline; Rule 20 interim and summary suspension; Rule 25 reciprocal discipline; Rule 28 reinstatement; Rule 30 confidentiality; Rule 36 unauthorized practice of law proceeding.
- **Admission Rules III and IV change on January 1, 2027.** The header of `admission-discipline.md` records an order amending Rule III and Rule IV effective January 1, 2027 that is not shown in the bundled text. Tell the user and send them to the source for those two rules.
- **Rescinded disciplinary rules.** Rule 5.1 (Board of Disciplinary Appeals) and Rule 8.1 (Pre-discipline Diversion Program) are printed as rescinded effective 10-6-2008; the source also carries a rescission note under Rule 4.1. Do not apply them.
- **Rule 18, Rules of Disciplinary Procedure** ("Conduct not subject to disciplinary action") addresses a lawyer who receives a formal or informal opinion from the Office of General Counsel.""",
    currency='All three rule sets: as published on the Alabama Judicial System site on December 9, 2026; no single edition date is printed. The latest amendment notes seen in the conduct rules read "effective 1-1-2026". An order amending admission Rule III and Rule IV effective January 1, 2027 is not reflected. Opinions: index only, as listed on December 9, 2026.',
)

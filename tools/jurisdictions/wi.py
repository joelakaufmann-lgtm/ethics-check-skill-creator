"""Data for example-skills/ethics-check-wi/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Wisconsin',
    xx='wi',
    desc='Wisconsin legal-ethics analyst. Applies, in order: the Wisconsin Rules of Professional Conduct for Attorneys (Supreme Court Rules chapter 20, cited SCR 20:1.7 and so on), the lawyer regulation system and its procedures (SCR chapters 21 and 22), and the admission, continuing legal education, State Bar, client protection, IOLTA and unauthorized practice rules (SCR chapters 40, 31, 10, 11, 12, 13, 23), all from the Wisconsin Supreme Court copies retrieved December 9, 2026. State Bar of Wisconsin ethics opinions are not bundled; the skill points to them. Does not treat ABA Model Rules as primary Wisconsin authority. TRIGGERS: Wisconsin ethics, SCR 20, SCR chapter 20, Supreme Court Rules, Office of Lawyer Regulation, OLR, State Bar of Wisconsin, SCR 20:1.5 advanced fee, flat fee, SCR 20:1.6, 1.7, 1.8, 1.9, 1.10, SCR 20:1.15 trust account, IOLTA, 3.3, 4.2, 4.5 guardian ad litem, 5.5, 5.7, 7.1, 7.3, 8.3, 8.4, grievance, referee, reinstatement, diploma privilege, pro hac vice, in-house counsel.',
    grounding='the Wisconsin Supreme Court Rules: SCR chapter 20 (Rules of Professional Conduct for Attorneys), SCR chapters 21 and 22 (lawyer regulation), and SCR chapters 40, 31, 10, 11, 12, 13 and 23',
    status="**Materials status.** On file in full, from the Wisconsin Supreme Court's current rules page as retrieved December 9, 2026: SCR chapter 20 with the comments the court prints; SCR chapters 21 and 22; SCR chapters 40, 31, 10, 11, 12, 13 and 23. The court's documents print no edition date; see each file's Source paragraph. **Not on file:** every State Bar of Wisconsin ethics opinion, SCR chapter 30 and the Board of Bar Examiners' own rules, Wisconsin statutes, circuit court rules, and case law.",
    hierarchy="""1. **Wisconsin Supreme Court** decisions, including disciplinary decisions, interpreting the rules. None are bundled; the rule notes cite some, and those citations are pointers only. Verify before citing.
2. **SCR chapter 20, Rules of Professional Conduct for Attorneys.** Full text with the Wisconsin Committee Comments, Wisconsin Comments and ABA Comments printed by the court: `references/rpc.md`. The Preamble says the Comments "are intended as guides to interpretation, but the text of each rule is authoritative."
3. **SCR chapters 21 and 22**, the lawyer regulation system and its procedures: `references/disciplinary-procedure.md`.
4. **SCR chapters 40, 31, 10, 11, 12, 13 and 23** (admission, continuing legal education, State Bar, members, client protection, IOLTA program, unauthorized practice): `references/admission-discipline.md`.
5. **State Bar of Wisconsin ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
6. **ABA Model Rules** — interpretive only, and only where Wisconsin is silent or ambiguous. The ABA Comments printed in SCR chapter 20 are part of the court's publication; the Wisconsin Committee Comments say where the Wisconsin rule differs and that care should be used when consulting the ABA Comment.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | SCR chapter 20, full text with comments, in two parts (Preamble through SCR 20:1.18; SCR 20:2.1 through SCR 20:8.5). | Always when a rule is implicated. |
| `admission-discipline.md` | SCR chapters 40 (admission), 31 (continuing legal education), 10 (State Bar, including SCR 10.03 on membership, nonresident counsel and in-house counsel), 11, 12 (client protection), 13 (IOLTA program), 23 (unauthorized practice). | Admission, CLE, membership, pro hac vice, in-house registration, client protection fund, practice-of-law definition. |
| `disciplinary-procedure.md` | SCR chapters 21 and 22, full text. | Grievances, office of lawyer regulation, referees, suspension, reciprocal discipline, reinstatement, duties after suspension or revocation. |
| `opinions-index.md` | Three State Bar opinion identifiers cited by the court’s notes. | When an ethics opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""Use E-93-4, E-95-4 and E-01-01 as historical leads only. Read the corresponding SCR 20:1.5, 20:1.16 and 20:8.3 notes and verify later authority before applying them. Open `opinions-index.md` for where they are published. Say plainly that a State Bar of Wisconsin ethics opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory. The notes in `rpc.md` mention a few opinions; treat those as pointers only.""",
    committee_short='the State Bar of Wisconsin',
    report_rule='SCR 20:8.3',
    citations="""- **Rules of professional conduct:** as the court prints them, `SCR 20:1.7(a)`, `SCR 20:1.15(b)(1)`.
- **Other Supreme Court Rules:** `SCR 22.26`, `SCR 40.03`, `SCR 10.03 (4)`.
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the State Bar gives it.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** The rules are cited "SCR 20:" plus the rule number. SCR 20:2.2 and SCR 20:3.10 are printed as "Omitted".
- **SCR 20:1.0** defines Wisconsin terms used in the fee and trust rules, including "Advanced fee", "Flat fee", "Retainer" and "Misrepresentation".
- **Fees.** SCR 20:1.5 has paragraphs on advances for fees and costs, an alternative protection for advanced fees, and withdrawal of non-contingent fees from trust (see the notes headed SCR 20:1.5(f), (g) and (h)).
- **Trust accounts.** SCR 20:1.15 is long and detailed: definitions, segregation of property, types of trust accounts, IOLTA requirements, prompt notice and delivery, security requirements and restricted transactions, record keeping, dishonored payment notification, trust account certificate, multi-jurisdictional practice, fiduciary property, exceptions.
- **SCR 20:4.5** (Guardians ad litem) and **SCR 20:5.7** (Limited liability legal practice) are in the Wisconsin rules.
- **SCR 20:8.4** has paragraphs (f) through (i), which the Wisconsin Committee Comment says "do not have counterparts in the Model Rule"; they include violating a statute, supreme court rule, order or decision regulating lawyers, violating the attorney's oath, failing to cooperate with the office of lawyer regulation, and harassment.
- **Lawyer regulation.** SCR 21.15 (duties of attorneys), SCR 22.03 (investigation), SCR 22.09 and 22.10 (consensual reprimands, diversion), SCR 22.21 and 22.22 (temporary suspension, reciprocal discipline), SCR 22.26 (activities following suspension or revocation), SCR 22.28 to 22.30 (reinstatement).
- **Admission and practice.** SCR 40.03 covers the diploma route to admission; SCR 10.03 (4) covers practice by nonresident counsel with a court's permission and registration of in-house counsel.
- **A layout point.** In SCR 20:8.4 the court's document prints a short "WISCONSIN COMMENT" between paragraphs (b) and (c); the rule text continues after it.""",
    currency="All rules: Wisconsin Supreme Court current rules page (marked \"Updated: January 6, 2026\") as retrieved December 9, 2026; the documents print no edition date. Opinions: none bundled.",
)

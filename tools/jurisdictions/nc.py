"""Data for example-skills/ethics-check-nc/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='North Carolina',
    xx='nc',
    desc='North Carolina legal-ethics analyst. Applies the North Carolina Rules of Professional Conduct (27 N.C. Admin. Code Chapter 2), with comments and history notes, as published by the North Carolina State Bar on December 9, 2026. State Bar ethics opinions and the discipline and admission rules are not bundled; the skill points to them. Does not treat ABA Model Rules as primary North Carolina authority. TRIGGERS: North Carolina ethics, N.C. Rules of Professional Conduct, North Carolina State Bar, Formal Ethics Opinion, FEO, RPC, CPR, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15-1, 1.15-2, 1.15-3 trust account records, 1.18, 1.19, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, 8.6 wrongful conviction, confidentiality, conflict of interest, entrusted property, trust account, fee agreement, advertising, reporting misconduct, grievance.',
    grounding='the North Carolina Rules of Professional Conduct',
    status="**Materials status.** On file in full: the Rules of Professional Conduct with comments and history notes (67 rule pages). **Not on file:** every State Bar ethics opinion, the discipline and disability rules, the admission rules, other State Bar rules in 27 N.C. Admin. Code Chapter 1, Chapter 84 of the General Statutes, and case law.",
    hierarchy="""1. **North Carolina Supreme Court and Court of Appeals** decisions, and Disciplinary Hearing Commission orders, interpreting the rules. None are bundled; verify before citing.
2. **North Carolina Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **State Bar discipline and disability rules, admission rules, and N.C. Gen. Stat. Chapter 84.** Not on file; see `references/disciplinary-procedure.md` and `references/admission-discipline.md`.
4. **North Carolina State Bar ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where North Carolina is silent or ambiguous.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rules of Professional Conduct, full text with comments and history notes. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: not on file, and where it is published. | Admission questions. |
| `disciplinary-procedure.md` | Status note: not on file, and where it is published. | Grievance and discipline procedure. |
| `opinions-index.md` | Where ethics opinions are published. No opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No ethics opinions are bundled. Open `opinions-index.md` for where they are published. The State Bar's page for each rule lists related ethics opinions; send the user there. Never state the number, date or holding of an opinion from memory.""",
    committee_short='the North Carolina State Bar',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `N.C. Rules of Prof'l Conduct R. 1.7(a)`; codified form `27 N.C. Admin. Code 2 Rule 1.7`.
- **Ethics opinions:** by the State Bar's own designation, for example a year and "Formal Ethics Opinion" number (only after reading it at the source).""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** The Preamble and Scope are numbered 0.1 and 0.2.
- **Trust accounting is split across Rules 1.15-1 (Definitions), 1.15-2 (General Rules), 1.15-3 (Records and Accountings) and 1.15-4 (Trust Account Management in a Multi-Member Firm)**; the comment for all four is printed under "Rule 1.15". North Carolina uses the term "entrusted property".
- **Rule 1.19** prohibits sexual conduct with clients.
- **Rule 6.6** is "Action as a Public Official".
- **Rule 7.4** is "Intermediary Organizations"; Rules 7.5 and 7.6 are reserved.
- **Rule 8.3** names the North Carolina State Bar as the body to inform; read its exceptions.
- **Rule 8.6** covers information about a possible wrongful conviction.
- **History notes.** Each rule ends with a History Note giving its statutory authority and amendment dates.""",
    currency='Rules of Professional Conduct: as published by the State Bar on December 9, 2026 (see each rule\'s History Note). Opinions: none bundled.',
)

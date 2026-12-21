"""Data for example-skills/ethics-check-nc/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='North Carolina',
    xx='nc',
    desc='North Carolina legal-ethics analyst. Applies the North Carolina Rules of Professional Conduct (27 N.C. Admin. Code Chapter 2), with comments and history notes, as published by the North Carolina State Bar on December 9, 2026. Covers selected adopted Formal Ethics Opinions and 27 NCAC 1B, 1C, 1F and 1H. Does not treat ABA Model Rules as primary North Carolina authority. TRIGGERS: North Carolina ethics, N.C. Rules of Professional Conduct, North Carolina State Bar, Formal Ethics Opinion, FEO, RPC, CPR, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15-1, 1.15-2, 1.15-3 trust account records, 1.18, 1.19, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, 8.6 wrongful conviction, confidentiality, conflict of interest, entrusted property, trust account, fee agreement, advertising, reporting misconduct, grievance.',
    grounding='the North Carolina Rules of Professional Conduct',
    status="**Materials status.** On file in full: the Rules of Professional Conduct with comments and history notes (67 rule pages). Also on file are 49 selected adopted Formal Ethics Opinions, 27 NCAC 1B on discipline and 1C, 1F and 1H on admission and related practice. **Not on file:** other opinion series, separate examiner regulations, remaining State Bar rules in 27 N.C. Admin. Code Chapter 1, Chapter 84 of the General Statutes, and case law.",
    hierarchy="""1. **North Carolina Supreme Court and Court of Appeals** decisions, and Disciplinary Hearing Commission orders, interpreting the rules. None are bundled; verify before citing.
2. **North Carolina Rules of Professional Conduct.** Full text with comments: `references/rpc.md`.
3. **State Bar discipline and disability rules, admission rules, and N.C. Gen. Stat. Chapter 84.** Read `references/disciplinary-procedure.md` and `references/admission-discipline.md`. Obtain examiner regulations and statutes separately.
4. **North Carolina State Bar ethics opinions.** For 49 selected FEOs see `references/opinions-index.md` and `references/opinions-2026.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where North Carolina is silent or ambiguous.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rules of Professional Conduct, full text with comments and history notes. | Always when a rule is implicated. |
| `admission-discipline.md` | 27 NCAC 1C, 1F and 1H. | Admission questions. |
| `disciplinary-procedure.md` | 27 NCAC 1B. | Grievance and discipline procedure. |
| `opinions-index.md` | Adoption dates, links, subjects and rule leads. | When an opinion might exist. |
| `opinions-2026.md` | Adopted 2026 FEO 3 and proposal statuses. | Editable files, metadata and competing FEO 2 versions. |
| `opinions-full.md` | 48 adopted FEOs from 2016–26. | Match the identifying year and number, then check adoption and later action. |""",
    related_files="Read 1B .0100 and .0200 in `disciplinary-procedure.md` for grievances, hearings and procedure. For admission, student practice, foreign consultants and pro hac vice registration consult `admission-discipline.md`. Verify separate examiner regulations, statutes and CLE.",
    opinions_step="""Use `opinions-index.md` and `opinions-2026.md` to search the adopted Formal Ethics Opinions. Check the identifying year as well as adoption date. Read the full entry in `opinions-full.md` or the 2026 supplement, verify treatment and compare the applicable rule edition. For example, check 2024 FEO 1 on AI and 2026 FEO 1 on title insurance referrals. Obtain any missing opinion at the Bar before describing its conclusions. Separate proposals, withdrawn opinions, CPRs and RPCs.""",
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
- **History notes.** Check each available History Note giving its statutory authority and amendment dates.""",
    currency='Rules of Professional Conduct: as published by the State Bar on December 9, 2026 (see each rule\'s History Note). Administrative rules and original opinion collection retrieved December 16, 2026. Additional FEO status review and 2026 FEO 3 retrieved December 20.',
)

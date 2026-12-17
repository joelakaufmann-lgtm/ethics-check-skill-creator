"""Data for example-skills/ethics-check-il/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Illinois',
    xx='il',
    desc='Illinois legal-ethics analyst. Applies, in order: the Illinois Rules of Professional Conduct of 2010 (Illinois Supreme Court Rules, Article VIII), Supreme Court Rules 701-799 (admission, pro hac vice Rule 707, house counsel Rule 716, registration, ARDC discipline, client protection, MCLE), Cook County 13 A 0006 on pro bono help in custody, and ISBA opinion links only. Does not treat ABA Model Rules as primary Illinois authority. TRIGGERS: Illinois ethics, IRPC, Ill. R. Prof\'l Conduct, Rule 1.5, 1.6, 1.7, 1.9, 1.10, 1.15, 1.15A, 1.15B, 1.15C, 1.18, 3.3, 4.2, 5.5, 8.3, 8.4, duty to report, ARDC, Rule 707, IOLTA, client trust account, conflict of interest, imputation, screening, confidentiality, no-contact, UPL, multijurisdictional practice, advertising, fee division, referral fee, MCLE, ISBA opinion. Use when an Illinois lawyer asks "can I", "is this a conflict", "must I disclose", "can I withdraw", or about discipline or disqualification.',
    grounding='the Illinois Rules of Professional Conduct of 2010 (Article VIII of the Illinois Supreme Court Rules), the Supreme Court Rules on Admission and Discipline of Attorneys (Article VII, Rules 701-799), and Illinois State Bar Association (ISBA) Professional Conduct Advisory Opinions',
    status="**Materials status.** On file in full: Articles VII and VIII of the Illinois Supreme Court Rules (official compilation current November 19, 2026). One 2013 Cook County Board of Ethics opinion on volunteer legal services by a County employee. No ISBA texts. **Not on file:** the text, titles and subject tags of ISBA opinions (ISBA's site terms prohibit redistribution; `opinions-index.md` lists identifiers and official links only) and the ARDC Commission Rules. For any opinion, retrieve and read the official page before citing it.",
    hierarchy="""1. **Illinois Supreme Court** decisions (and Illinois Appellate Court decisions where relevant) interpreting the Rules. None are bundled; verify before citing.
2. **Illinois Rules of Professional Conduct of 2010 (Supreme Court Rules, Article VIII).** Full text with comments and amendment histories: `references/rpc.md`.
3. **Supreme Court Rules, Article VII, Parts A, C and D**: admission, admission on motion, Rule 707 (out-of-state attorneys), limited licenses, MCLE, Commission on Professionalism. Full text: `references/admission-discipline.md`.
4. **Supreme Court Rules, Article VII, Part B**: registration and discipline of attorneys, the Attorney Registration and Disciplinary Commission (ARDC), and related rules. Full text: `references/disciplinary-procedure.md`. The ARDC Commission Rules are not on file.
5. **ISBA Professional Conduct Advisory Opinions.** ISBA is a voluntary bar association; its opinions are advisory and bind neither the Supreme Court nor the ARDC. Identifiers and official links: `references/opinions-index.md`. ISBA text is not bundled. Separately check `references/opinions-full.md` for Cook County Board advice limited to the county ordinance.
6. **ABA Model Rules and comments** — interpretive only, and only where Illinois is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Illinois Rules of Professional Conduct of 2010, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Supreme Court Rules, Art. VII, Parts A, C, D. | Admission, Rule 707, house counsel and other limited licenses, MCLE. |
| `disciplinary-procedure.md` | Supreme Court Rules, Art. VII, Part B. | Registration, ARDC investigations and hearings, sanctions, reinstatement, client protection. |
| `opinions-index.md` | ISBA opinion identifiers with official links. No titles, no topics, no text. | To locate an opinion's official page. |
| `opinions-full.md` | Cook County Board of Ethics 13 A 0006. | County employees volunteering legal services to people in police custody. |""",
    opinions_step="""For volunteer work by Cook County employees read `opinions-full.md`. Check county coverage, payment, the end of the assignment, appearances and separate employer policies. Analyze confidentiality, conflicts and the applicability of Rule 6.5 independently. For county officials defending criminal cases, compare Attorney General 92-009 with ISBA 91-4 as described in `opinions-index.md`. Distinguish adversity from material limitations. Distinguish ARDC ethics inquiry assistance under Commission Rules 603–606 from published ISBA opinions. Present hypothetical facts to avoid identifying the matter and check current limits before contacting the Commission. ISBA opinion text remains external. Use ISBA's own indexes (by subject https://www.isba.org/ethics/subjects, by rule https://www.isba.org/ethics/irpc, by year https://www.isba.org/ethics/years) to find opinions on the issue, or ask the user for candidate opinion numbers, then use `opinions-index.md` to reach each official page. Read an opinion in full at the source before quoting or characterizing it. If you cannot retrieve it, say so and do not describe its holding.

The current Rules took effect January 1, 2010. Opinions issued before then apply earlier rules or the earlier Code. Map them to the current rule in `rpc.md` and check the opinion's page for notes that it was affirmed, modified or withdrawn.""",
    committee_short='the ISBA Standing Committee on Professional Conduct',
    report_rule='Rule 8.3',
    citations="""- **Rules of Professional Conduct:** `Ill. R. Prof'l Conduct (2010) R. 1.7(a)`; short form `Rule 1.7(a)`.
- **Supreme Court Rules:** `Ill. S. Ct. R. 707`.
- **ISBA opinions:** `ISBA Op. 25-01 (2025)`; confirm the form on the opinion itself.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Structure.** The Rules of Professional Conduct are Article VIII of the Illinois Supreme Court Rules; admission and discipline are Article VII (Rules 701-799). Both are court rules with amendment histories printed after each rule.
- **Trust accounts.** Illinois splits safekeeping across Rule 1.15 (General Duties Regarding Safekeeping Property) and Rules 1.15A, 1.15B and 1.15C. Read all four for any trust-account or IOLTA question.
- **Rule 8.3 and Rule 8.4.** Read the Illinois text and comments of both rules for any reporting question; do not assume the Model Rule text.
- **Rule 707** governs out-of-state attorneys providing legal services in proceedings in Illinois; other limited-practice rules (house counsel, legal service program lawyers, foreign legal consultants) are in Part A.
- **The ARDC** is created and governed by Part B (Rule 751 and following); its own Commission Rules are not on file.
- **MCLE** is in Part C (Rules 790-797).
- **ISBA is voluntary.** Its opinions are persuasive only, and this skill carries no ISBA opinion text.""",
    currency="Illinois Supreme Court Rules: official compilation current November 19, 2026. Cook County opinion of September 18, 2013, checked December 17, 2026. Verify current law and later treatment. ISBA opinion list: as shown on ISBA's site on December 9, 2026.",
)

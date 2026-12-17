"""Data for example-skills/ethics-check-nm/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='New Mexico',
    xx='nm',
    desc='New Mexico legal-ethics analyst. Applies, in order: the New Mexico Rules of Professional Conduct with committee commentary (Rule Set 16 NMRA, Rules 16-100 to 16-805 NMRA, from NMOneSource.com, retrieved December 9, 2026), the Rules Governing Discipline (Rule Set 17 NMRA), and the Rules Governing Admission to the Bar, the Client Protection Fund and the Unauthorized Practice of Law (Rule Sets 15, 17A, 17B NMRA). Includes three judicial advisory letters. State Bar opinions and publisher notes are external. Does not treat ABA Model Rules as primary New Mexico authority. TRIGGERS: New Mexico ethics, NMRA, Rule 16-101, 16-105 fees, 16-106 confidentiality, 16-107, 16-108, 16-109, 16-110, 16-115 safekeeping property, 16-118, 16-119 lawyer succession planning, 16-303, 16-402, 16-505, 16-701, 16-703, 16-803, 16-804, Rule 17-204 trust accounting, Disciplinary Board, disciplinary counsel, State Bar of New Mexico, limited license, reinstatement, conflict of interest.',
    grounding='the New Mexico Rules of Professional Conduct (Rule Set 16 NMRA) and the other Supreme Court rule sets on file',
    status="**Materials status.** On file, from the New Mexico Compilation Commission's NMOneSource.com on December 9, 2026: Rule Set 16 (Rules of Professional Conduct, with preamble, scope and committee commentary), Rule Set 17 (Rules Governing Discipline), Rule Set 15 (Rules Governing Admission to the Bar), Rule Set 17A (Client Protection Fund) and Rule Set 17B (Unauthorized Practice of Law). The publisher's \"ANNOTATIONS\" blocks (compiler's notes and case notes) were left out of every file. **Selected public advice:** Advisory Committee on the Code of Judicial Conduct 18-09, 18-02 and 04-02. Probate judge advertising, practice pro tempore and police clients. **Not on file:** State Bar and State Ethics Commission opinions, the annotations, Rule Sets 18, 19, 20 and 24, statutes, and case law.",
    hierarchy="""1. **New Mexico Supreme Court** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Rules of Professional Conduct, Rule Set 16 NMRA.** Full rule text with committee commentary and history notes: `references/rpc.md`. The Scope section says commentaries "do not add obligations to the rules but provide guidance for practicing in compliance with the rules".
3. **Rules Governing Discipline, Rule Set 17 NMRA**, including Rule 17-204 (trust accounting): `references/disciplinary-procedure.md`.
4. **Rules Governing Admission to the Bar (Rule Set 15), the Client Protection Fund (17A) and the Unauthorized Practice of Law (17B):** `references/admission-discipline.md`.
5. **State Bar of New Mexico ethics advisory opinions.** **None are bundled**; see `references/opinions-index.md`.
   - Separate public guidance in `references/opinions-full.md` — Advisory Committee on the Code of Judicial Conduct 18-09, 18-02 and 04-02. Treat the committee letters as nonbinding judicial guidance. Reliance may show good faith. Check current rules, including renumbered provisions, and analyze the lawyer’s independent duties.
6. **ABA Model Rules and comments** — interpretive only, and only where New Mexico is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rule Set 16 NMRA: preamble, scope, 62 rule headings (six marked Withdrawn) with committee commentary. No annotations. | Always when a rule is implicated. |
| `admission-discipline.md` | Rule Set 15 (admission, limited licenses, character and fitness), Rule Set 17A (Client Protection Fund), Rule Set 17B (unauthorized practice of law). | Admission, limited license, client protection fund and unauthorized practice questions. |
| `disciplinary-procedure.md` | Rule Set 17: Disciplinary Board, disciplinary counsel, registration, trust accounting, grounds and types of discipline, procedure, reinstatement. | Complaints, discipline procedure, trust accounts, reciprocal discipline, reinstatement. |
| `opinions-index.md` | Where ethics advisory opinions are published. See also the separate locator table. | When an opinion might exist. |
| `opinion-locators.md` | 102 distinct identifier and URL pairs with duplicate label and destination checks. | Check the source before citing. |
| `opinions-full.md` | Advisory Committee on the Code of Judicial Conduct 18-09, 18-02 and 04-02. | Probate judge advertising, practice pro tempore and police clients. |""",
    opinions_step="""Read `opinions-full.md` for private practice by part-time judges. Treat the committee letters as nonbinding judicial guidance. Reliance may show good faith. Check current rules, including renumbered provisions, and analyze the lawyer’s independent duties. For public contingent-fee engagements, compare final State Ethics Commission opinions 2023-07 and 2024-01. The February minutes record changes to the 2024 draft. Verify procurement law, fee limits and independent judgment separately. See the external source check in `BUILD-NOTES.md`. Use `opinion-locators.md` to narrow the search. The 275 PDF links yield 100 printed labels and 97 URLs. The labels 1984-5 and 2001-1 each lead to two addresses. Verify the PDF captions independently before citing. No public reprint grant was located. No State Bar ethics advisory opinions are bundled. Open `opinions-index.md` for where the State Bar of New Mexico publishes them. Say plainly that an opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short="the State Bar of New Mexico's Ethics Advisory Committee",
    report_rule='Rule 16-803 NMRA',
    citations="""- **Rules:** as the text prints them: `Rule 16-107 NMRA`. Subdivisions are lettered paragraphs with numbered subparagraphs, cited in the text's own form, for example "Subparagraph (2) of Paragraph A of Rule 16-104 NMRA".
- **Discipline rules:** `Rule 17-204 NMRA`.
- **Admission rules:** `Rule 15-303 NMRA`.
- **Ethics opinions:** only after reading the opinion at the source, using the number the State Bar prints.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** New Mexico numbers the rules 16-100 to 16-805 NMRA. Rule 16-100 is Terminology; 16-107 is conflict of interest, current clients; 16-115 safekeeping property; 16-303 candor toward the tribunal; 16-402 communications with person represented by counsel; 16-804 misconduct.
- **Paragraph lettering.** Paragraphs are lettered with capitals (A, B, C); do not convert to (a), (b), (c).
- **Rule 16-119 (Lawyer succession planning)** is a New Mexico rule; read its requirements and exceptions.
- **Withdrawn rules.** Rules 16-202, 16-300 and 16-704 to 16-707 are headed "Withdrawn". The explanatory notes were in the publisher's annotations, which are not on file.
- **Advertising.** Rules 16-701, 16-702 and 16-703 are the active communications and solicitation rules.
- **Rule 16-803 (Reporting professional misconduct).** Read its paragraphs for the triggers and exceptions.
- **Trust accounts.** Rule 16-115 (safekeeping property) is read together with Rule 17-204 (trust accounting) in `disciplinary-procedure.md`.
- **Discipline structure.** Rule 17-101 the Disciplinary Board; 17-105 disciplinary counsel; 17-205 grounds for discipline; 17-206 types of discipline; 17-207 summary suspension; 17-210 reciprocal discipline; 17-212 resigned, disbarred or suspended attorneys; 17-214 reinstatement; 17-304 confidentiality of investigations; 17-307 to 17-316 investigation, charges, hearing and Supreme Court review.
- **Admission.** Rule Set 15 lists licensing methods, among them the UBE score transfer method (15-302), reciprocal license method (15-303), and limited licenses for public employees and public defenders (15-304), military spouse attorneys (15-306) and in-house counsel (15-308).
- **History notes.** Each rule ends with a bracketed note naming the Supreme Court order and effective date; use it to date the text.""",
    currency='Rule text: as served by NMOneSource.com on December 9, 2026 (the Rule Set 16 file was created July 7, 2026). No single edition date is printed; rely on each rule\'s history note. Public advice checked December 17, 2026.',
)

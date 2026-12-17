"""Data for example-skills/ethics-check-in/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Indiana',
    xx='in',
    desc='Indiana legal-ethics analyst. Applies, in order: the Indiana Rules of Professional Conduct with comments (contents page: updated, effective October 1, 2024); the Indiana Rules for Admission to the Bar and the Discipline of Attorneys, including Rule 23 on the Disciplinary Commission, disciplinary proceedings and trust accounts (updated, effective August 1, 2026); and the 13 advisory opinions of the Indiana Supreme Court Disciplinary Commission (2018 to 2025). Indiana State Bar Association opinions are not bundled. Does not treat ABA Model Rules as primary Indiana authority. TRIGGERS: Indiana ethics, Indiana Rules of Professional Conduct, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 2.2 intermediary, 3.3, 4.2, 5.5, 6.7 pro bono reporting, 7.1, 7.3, 8.3, 8.4, Admission and Discipline Rule 23, Disciplinary Commission, advisory opinion, grievance, trust account, IOLTA, overdraft, temporary admission, conflict of interest, confidentiality, flat fee, non-lawyer assistants.',
    grounding='the Indiana Rules of Professional Conduct, the Indiana Rules for Admission to the Bar and the Discipline of Attorneys, and the advisory opinions of the Indiana Supreme Court Disciplinary Commission',
    status='**Materials status.** Complete by category. The full conduct rules with comments, admission and discipline rules with both guidelines, and 13 Commission opinions are bundled. The separate Indiana State Bar Association opinion texts, other rule sets, statutes and cases remain external. Read `references/series-review.md` to distinguish the issuers and check recent amendments.',
    hierarchy="""1. **Indiana Supreme Court** decisions and disciplinary orders interpreting the rules. None are bundled; verify before citing.
2. **Indiana Rules of Professional Conduct**, with comments. Full text: `references/rpc.md`.
3. **Admission and Discipline Rule 23** (Disciplinary Commission and Proceedings, including trust accounts). Full text: `references/disciplinary-procedure.md`.
4. **Other Rules for Admission to the Bar and the Discipline of Attorneys.** Full text: `references/admission-discipline.md`.
5. **Indiana Supreme Court Disciplinary Commission advisory opinions.** Nonbinding; the list page says the advice "is not attributable to the Indiana Supreme Court." Index: `references/opinions-index.md`. Full text: `references/opinions-full.md`.
6. **Indiana State Bar Association Legal Ethics Committee opinions.** A separate series; **none are bundled**.
7. **ABA Model Rules and comments** — interpretive only, and only where Indiana is silent or ambiguous.
8. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `series-review.md` | Opinion coverage and December 16 checks. | Start here to identify the issuer, latest additions and exclusions. |
| `rpc.md` | Rules of Professional Conduct: Preamble, Scope, Rules 1.0 through 8.5 with comments, and the "Use Of Non-Lawyer Assistants" guidelines. | Always when a rule is implicated. |
| `admission-discipline.md` | Admission and Discipline Rules 1 through 22 and 24 through 31 (admission, registration and fees, temporary admission, unauthorized practice, continuing legal education, professional corporations, Judges and Lawyers Assistance Program). | Admission, registration, temporary admission, CLE, practice-entity questions. |
| `disciplinary-procedure.md` | Admission and Discipline Rule 23, Sections 1 through 30. | Grievances, Commission procedure, sanctions, reinstatement, trust accounts, overdraft reporting. |
| `opinions-index.md` | The 13 Disciplinary Commission advisory opinions: number, date, subject, address. | First stop for opinion research. |
| `opinions-full.md` | Full text of those 13 opinions. | After finding candidates in the index. |""",
    opinions_step="""First distinguish the issuer in `series-review.md` and check Rule 23 separately for self-reporting. Open `opinions-index.md`, find candidates by subject, then read each in full in `opinions-full.md` (section `## Disciplinary Commission Opinion #N-YY`). These opinions are nonbinding. Indiana State Bar Association opinions are a separate series and are not on file: say that one may exist and must be read at the source, and never state its number or holding from memory.""",
    committee_short='the Indiana Supreme Court Disciplinary Commission',
    report_rule='Rule 8.3',
    citations="""- **Rules of Professional Conduct:** `Ind. Rules of Prof'l Conduct R. 1.7(a)`; short form `Rule 1.7(a)`.
- **Admission and discipline rules:** `Ind. Admission and Discipline Rule 23, Section 29`.
- **Advisory opinions:** `Ind. Disciplinary Commission Op. #2-25`, using the number as the Commission prints it.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 2.2 (Intermediary)** is in force in Indiana.
- **Rule 6.6** is marked reserved; **Rule 6.7** requires reporting of direct pro bono legal services.
- **Advertising.** Rules 7.1 through 7.5 are all present (7.2 Advertising, 7.4 Communication of Fields of Practice and Specialization, 7.5 Firm Names and Letterheads); read Indiana's text rather than assuming the current Model Rule structure.
- **Non-lawyer assistants.** After Rule 8.5 the rules carry "Use Of Non-Lawyer Assistants", Guidelines 9.1 and following (supervision, permissible and prohibited delegation, duty to inform, letterhead).
- **Trust accounts.** Rule 1.15 (Safekeeping Property) must be read with Admission and Discipline Rule 23, Part V: Section 29 (Trust Account Funds) and Section 30 (Overdraft Notification and Processing).
- **Discipline structure (Rule 23).** Section 2 grounds for discipline; Section 3 types of discipline; Section 10 investigatory procedures; Section 11 Commission consideration of grievances; Section 12 prosecution; Sections 13 and 14 hearing officers; Section 15 Supreme Court review; Section 18 reinstatement; Section 20 discipline imposed by other jurisdictions; Section 26 duties of suspended and disbarred attorneys; Section 27 attorney surrogates.
- **Admission and practice.** Admission and Discipline Rule 3 (admission of attorneys, including temporary admission on petition), Rule 6 (admission without examination), Rule 2 (registration and fees), Rule 24 (unauthorized practice of law), Rule 29 (mandatory continuing legal education).
- **Each rule shows its own effective date** under its heading.""",
    currency='Rules of Professional Conduct: contents page "Updated, Effective October 1, 2024". Admission and Discipline Rules: contents page "Updated, Effective August 1, 2026". The site states its rules are current as of August 1, 2026; retrieved December 9, 2026. Advisory opinions: the Commission\'s list as of December 9, 2026 (latest: #2-25, December 19, 2025). Commission list rechecked December 16, 2026 alongside selected admission orders.',
)

"""Data for example-skills/ethics-check-ut/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Utah',
    xx='ut',
    desc='Utah legal-ethics analyst. Applies, in order: the Utah Rules of Professional Conduct with comments (Supreme Court Rules of Professional Practice, Chapter 3, numbered Rule 3-1.0 to 3-8.5; rules as posted December 9, 2026, latest effective date 11/1/2026), the lawyer discipline and disability rules (Rules 1-501 to 1-591), and the Rules Governing the Utah State Bar (Chapter 4: admission, pro hac vice, IOLTA, Fund for Client Protection, fee disputes), plus MCLE rules. Partial Bar opinion index only. Does not treat ABA Model Rules as primary Utah authority. TRIGGERS: Utah ethics, Utah Rules of Professional Conduct, Supreme Court Rules of Professional Practice, Office of Professional Conduct, OPC, screening panel, Ethics and Discipline Committee, Rule 1.5 fees, 1.6, 1.7, 1.9, 1.10, 1.15, 1.18, 3.3, 4.2, 5.4, 5.5, 5.8 fee sharing, 7.1, 8.3, 8.4, regulatory sandbox, Standing Order No. 15, licensed paralegal practitioner, pro hac vice, IOLTA, conflict of interest.',
    grounding='the Utah Rules of Professional Conduct and the other Supreme Court Rules of Professional Practice on file',
    status="**Materials status.** Added the complete Rule 5.8, six comments and the July 31 order on December 16. On file as posted by the Utah State Courts on December 9, 2026: Chapter 3 (Rules of Professional Conduct, with comments), Chapter 1 rules 1-501 to 1-591 (discipline and disability), Chapter 4 (Rules Governing the Utah State Bar), and Chapter 1 rules 1-601 to 1-619 (MCLE) and 1-701 to 1-705 (Legal Services Innovation). Also included are Standing Order No. 15 (amended September 21, 2022) and a first-page Bar opinion index. **Not on file:** Bar opinion texts, Chapter 5 (Licensed Paralegal Practitioners), Chapter 2 (Code of Judicial Conduct), Utah Code provisions, and case law.",
    hierarchy="""1. **Utah Supreme Court** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Utah Rules of Professional Conduct** (Supreme Court Rules of Professional Practice, Chapter 3). Court text with comments. Rule 3-5.8 includes the full clean PDF text and the adopting order. See `references/rpc.md`.
3. **Lawyer discipline and disability rules** (Rules 1-501 to 1-591), including sanctions and presumptive sanctions: `references/disciplinary-procedure.md`.
4. **Rules Governing the Utah State Bar** (Chapter 4), MCLE rules, Legal Services Innovation rules and Supreme Court Standing Order No. 15: `references/admission-discipline.md`.
5. **Utah State Bar ethics advisory opinions.** Partial index only. See `references/opinions-index.md`. Rule 1-522 states that no court is bound by an ethics opinion's interpretation of the Rules of Professional Conduct, and that the OPC may not prosecute a Lawyer for conduct that complies with an ethics advisory opinion that has not been withdrawn at the time of the conduct.
6. **ABA Model Rules and comments** — interpretive only, and only where Utah is silent or ambiguous. Utah's comments flag some departures from the ABA Model Rule (for example comment [15a] to Rule 5.5).
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Utah Rules of Professional Conduct: preamble and 55 rules with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Chapter 4 (bar organization, admission, authorization to practice, pro hac vice, Fund for Client Protection, IOLTA, fee disputes); MCLE rules 1-601 to 1-619; Legal Services Innovation rules 1-701 to 1-705 and Standing Order No. 15 (Part 4). | Admission, licensing, pro hac vice, IOLTA, MCLE, fee dispute, sandbox questions. |
| `disciplinary-procedure.md` | Rules 1-501 to 1-591: OPC, Ethics and Discipline Committee, screening panels, district court actions, diversion, sanctions, reinstatement. | Complaints, discipline procedure, sanctions, reciprocal discipline, reinstatement. |
| `opinions-index.md` | 15 first-page Bar opinion links and issue dates. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""Search the partial `opinions-index.md` and the full live directory. Check the operative version and withdrawal status on the date of conduct. Say plainly that an opinion may address the question and must be read at the source, and that Rule 1-522 (in `disciplinary-procedure.md`) gives a non-withdrawn opinion a protective effect against OPC prosecution, so checking for one matters. Never state the number, date or holding of an opinion from memory.""",
    committee_short="the Utah State Bar's Ethics Advisory Opinion Committee",
    report_rule='Rule 8.3 (posted as Rule 3-8.3)',
    citations="""- **Rules:** the court site heads each rule with the chapter prefix, for example `Rule 3-1.7`; its index page and the rules' own cross-references use `Rule 1.7`. Give both on first mention, for example `Utah R. Prof'l Conduct 1.7 (Supreme Court Rules of Professional Practice, Rule 3-1.7)`.
- **Discipline rules:** `Utah Sup. Ct. R. Prof'l Practice 1-536`.
- **Bar rules:** `Utah Sup. Ct. R. Prof'l Practice 4-806` (pro hac vice).
- **Ethics opinions:** only after reading the opinion at the source, using the number the Bar prints.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** The rules sit in the Supreme Court Rules of Professional Practice. The site notes that Rule 3-1.0 "was previously UCJA Rule 13-1.0", and one discipline rule is headed "Rule 1-511 [fka Rule 11-511]"; older authorities use that numbering.
- **Licensed paralegal practitioners.** The preamble's preliminary note says the term "lawyer" in the rules includes licensed paralegal practitioners where consistent with their permitted scope of practice.
- **Rule 5.4 and the sandbox.** Rule 3-5.4 (Professional Independence of a Lawyer) is Utah-specific. Rule 3-1.5(e) says fee sharing is permitted as provided in Rules 5.4 and 5.8 and Supreme Court Standing Order No. 15. Read Part 4 of `admission-discipline.md`, including conditional expiration on PDF p. 1. Verify the live order, any extension and the provider’s specific authorization before concluding the activity is permitted. Rules 1-701 to 1-705 describe the Office of Legal Services Innovation and a "pilot legal regulatory sandbox".
- **Rule 5.8 (Fee sharing between lawyers).** The index lists 2025-02, printed 25-02 on the Bar PDF. Its caution concerns a proposed rule. Check Rule 3-5.8 effective November 1, 2026. Both the chapter and individual court page stop mid-sentence in paragraph (b). Use the clean PDF and signed adoption order now in `rpc.md`. Test the Rule 1.5 factors and compare the work anticipated with the work performed. Check for subsequent amendments.
- **Advertising.** Rule 3-7.1 is the only communications rule in the active set; there are no active rules 7.2 through 7.5. Rule 3-7.6 (political contributions) appears in the full chapter view.
- **No Rule 2.2** in the active set.
- **Rule 8.3** refers to "another legal professional"; read the text.
- **Rule 5.5.** Comments [15a] and [18a] describe where Utah differs from the ABA Model Rule.
- **Discipline structure.** The Office of Professional Conduct (OPC) investigates and prosecutes; screening panels of the Ethics and Discipline Committee hear matters (Rules 1-510 to 1-534); where a panel finds probable cause for public discipline, the OPC files an Action in district court (Rule 1-536). Sanctions and presumptive sanctions are in Rules 1-580 to 1-588; reinstatement in Rules 1-590 and 1-591; diversion in Rules 1-550 to 1-555.
- **Professionalism.** Rule 4-301 is the Standards of Professionalism and Civility.
- **Admission and practice.** Rules 4-701 to 4-722 (admission, including admission by motion, House Counsel and Foreign Legal Consultants); Rule 4-806 pro hac vice; Rule 4-809 practice pending admission; Rule 4-1001 IOLTA.
- **Effective dates.** Each rule carries the effective date the site prints; a few rules show none.""",
    currency='All rule text: as posted by the Utah State Courts on December 9, 2026; the latest effective date printed on any bundled rule is 11/1/2026. Standing Order No. 15 retrieved 2026-12-16. Bar opinion metadata as of 2026-12-09, first page only.',
)

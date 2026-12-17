"""Data for example-skills/ethics-check-mi/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Michigan',
    xx='mi',
    desc='Michigan legal-ethics analyst. Applies, in order: the Michigan Rules of Professional Conduct (MRPC, updated with orders effective January 1, 2026), MCR 8.126 on temporary admission and Chapter 9 on professional disciplinary proceedings (Attorney Grievance Commission, Attorney Discipline Board), the Rules Concerning the State Bar of Michigan, the Rules for the Board of Law Examiners, and State Bar of Michigan ethics opinions (R- formal and RI- informal) that interpret the MRPC. Does not treat ABA Model Rules as primary Michigan authority. TRIGGERS: Michigan ethics, MRPC, MCR 9.104, MCR 9.119, MCR 9.120, Attorney Grievance Commission, Attorney Discipline Board, request for investigation, RI- opinion, Rule 1.5, 1.6, 1.7, 1.9, 1.10, 1.15 IOLTA, 1.19, 3.3, 4.2, 5.5, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fee agreement, arbitration clause, advertising, unauthorized practice, reporting misconduct, grievance, reinstatement.',
    grounding='the Michigan Rules of Professional Conduct, Chapter 9 of the Michigan Court Rules, the Rules Concerning the State Bar of Michigan, the Rules for the Board of Law Examiners, and the ethics opinions of the State Bar of Michigan',
    status='**Materials status.** Complete by category. Full texts include the MRPC with comments, MCR Chapter 9 and Rule 8.126, State Bar and Board of Law Examiners rules, and 396 opinions indexed under the MRPC. The wider State Bar archive, statutes, Discipline Board standards and case law remain external. See `references/series-review.md` for recent opinions outside the index.',
    hierarchy="""1. **Michigan Supreme Court** decisions and orders, and Attorney Discipline Board decisions, interpreting the rules. None are bundled; verify before citing.
2. **Michigan Rules of Professional Conduct (MRPC).** Adopted by the Michigan Supreme Court. The comment to Rule 1.0 says the rules alone are the Court's authoritative statement and the comments are published as an aid to the reader. Full text: `references/rpc.md`.
3. **Michigan Court Rules, Chapter 9.** Grounds for discipline, the Attorney Grievance Commission, the Attorney Discipline Board, hearing panels, reciprocal discipline, reinstatement. Full text: `references/disciplinary-procedure.md`.
4. **MCR 8.126** for temporary admission. **Rules Concerning the State Bar of Michigan and Rules for the Board of Law Examiners.** Admission, membership, unauthorized practice, client protection. Full text: `references/admission-discipline.md`.
5. **State Bar of Michigan ethics opinions.** The State Bar describes them as advisory and non-binding. Index: `references/opinions-index.md`. Full text: `references/opinions-full.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Michigan is silent or ambiguous. Michigan's text and numbering differ in places (for example Rule 1.0 and Rule 1.19).
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `series-review.md` | Opinion coverage and December 16 checks. | Start here to identify the issuer, latest additions and exclusions. |
| `temporary-admission.md` | MCR 8.126 in full. | Out-of-state attorneys, sponsorship, motions and waivers. |
| `rpc.md` | MRPC, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Rules Concerning the State Bar of Michigan; Rules for the Board of Law Examiners. | Admission, membership and dues, unauthorized practice, Client Protection Fund, interim administrator planning. |
| `disciplinary-procedure.md` | MCR Chapter 9, full text. | Requests for investigation, hearing panels, types of discipline, conviction and reciprocal discipline, conduct of disbarred or suspended attorneys, reinstatement. |
| `opinions-index.md` | Each bundled opinion: number, date, the State Bar's note on the page, syllabus. | At the start of any question. |
| `opinions-full.md` | Full text of the bundled opinions. | After identifying an on-point opinion; read it in full before quoting. |""",
    opinions_step="""Open `opinions-index.md` and identify every opinion that may address the issue. Then open `opinions-full.md` and read each one in full before quoting it. The index's Syllabus column is the opinion's own syllabus and may be cut short.

Check each opinion's date. The State Bar warns that some opinions, though not expressly superseded, may be outmoded because of later changes in the law or the rules; compare the opinion's reasoning with the current rule in `rpc.md`. Many opinion pages carry a State Bar note at the top (for example that a later opinion modified or refined it, or that cited provisions were later amended); the index repeats that note, so read it first. The bundled set is limited to opinions the State Bar lists as interpreting the MRPC, with gaps including RI-391 through RI-394 and RI-396. Check `series-review.md` and open the original opinion before relying on an external lead. For file requests, check RI-392 before citing an earlier opinion it refined.""",
    committee_short='the State Bar of Michigan ethics committees',
    report_rule='MRPC 8.3',
    citations="""- **Rules:** `MRPC 1.7(a)`.
- **Discipline rules:** `MCR 9.104`.
- **Ethics opinions:** `State Bar of Michigan Ethics Op. RI-388` (informal) or `R-005` (formal), with the date.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.0** is "Scope and Applicability of Rules and Commentary"; Michigan has no separate terminology rule under that number. Its comment includes the Preamble.
- **Rule 1.19** covers arbitration provisions in lawyer-client representation agreements.
- **Rule 1.15** covers safekeeping property and IOLTA accounts.
- **Rule 8.3** requires reporting a "significant violation" to the Attorney Grievance Commission; read the exact wording and exceptions.
- **MCR 9.104** lists grounds for discipline that go beyond violation of the MRPC.
- **Discipline structure.** MCR 9.108 (Attorney Grievance Commission), 9.110 (Attorney Discipline Board), 9.115 (hearing panel procedure), 9.106 (types of discipline).
- **MCR 9.119** covers conduct of disbarred, suspended or inactive attorneys; **MCR 9.120** conviction of a criminal offense and reciprocal discipline; **MCR 9.123** eligibility for reinstatement.
- **Admission and unauthorized practice.** Read MCR 8.126 in `temporary-admission.md` with MRPC 5.5. Also check State Bar Rule 15 and Rule 16 and the Board of Law Examiners rules.""",
    currency='MRPC: updated with orders effective January 1, 2026. MCR Chapter 9: updated with orders effective September 1, 2026. State Bar rules: orders effective October 1, 2026. Board of Law Examiners rules: orders effective September 2, 2026. Opinions: as published December 9, 2026. MCR 8.126 extracted from the December 9 Chapter 8 snapshot. Recent opinion pages checked December 16, 2026.',
)

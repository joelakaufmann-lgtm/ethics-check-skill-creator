"""Data for example-skills/ethics-check-ks/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Kansas',
    xx='ks',
    desc='Kansas legal-ethics analyst. Applies, in order: the Kansas Rules of Professional Conduct (Kansas Supreme Court Rule 240, cited as KRPC 1.7), the Rules Relating to Discipline of Attorneys (Rules 200 to 239), and the attorney admission rules (Rules 700 to 726), continuing legal education rules (Rules 800 to 812) and Rule 241, all as printed in the Kansas Supreme Court 2026 rule book (amendments through January 1, 2026). Two historical municipal conflict opinions. Does not treat ABA Model Rules as primary Kansas authority. TRIGGERS: Kansas ethics, KRPC, Kansas Rules of Professional Conduct, Supreme Court Rule 240, KRPC 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, Disciplinary Administrator, Kansas Board for Discipline of Attorneys, Review Committee, hearing panel, Rule 206 attorney registration, Rule 210 duty to report, diversion, probation, reinstatement, confidentiality, conflict of interest, trust account, IOLTA, advertising, reporting misconduct.',
    grounding='the Kansas Rules of Professional Conduct (Kansas Supreme Court Rule 240) and the Kansas Supreme Court Rules Relating to Discipline of Attorneys',
    status="**Materials status.** On file in full, as printed in the Kansas Supreme Court's 2026 rule book (amendments through January 1, 2026): Rule 240 (the Kansas Rules of Professional Conduct with comments), Rules 200 to 239 with the Internal Operating Rules of the Kansas Board for Discipline of Attorneys, Rules 700 to 726, Rules 800 to 812, and Rule 241. **Index only:** KBA opinions 92-5 and 15-01. Two historical local-government opinions on law-firm interests. The portal dates differ from the letters. **Not on file:** KBA opinion texts, amendments after January 1, 2026, the rest of the rule book, Kansas statutes, and case law.",
    hierarchy="""1. **Kansas Supreme Court** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Kansas Rules of Professional Conduct (KRPC)**, Supreme Court Rule 240. Full text with comments: `references/rpc.md`.
3. **Rules Relating to Discipline of Attorneys**, Supreme Court Rules 200 to 239, with the Board's Internal Operating Rules: `references/disciplinary-procedure.md`.
4. **Rules Relating to Admission of Attorneys (700 to 726), Rules Relating to Continuing Legal Education (800 to 812) and Rule 241 (Lawyers' Fund for Client Protection):** `references/admission-discipline.md`.
5. **Bar ethics opinions.** See `references/opinions-index.md` for KBA opinions 92-5 and 15-01. Treat this guidance as advisory.
6. **ABA Model Rules and comments** — interpretive only, and only where Kansas is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rule 240, the Kansas Rules of Professional Conduct, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Rules 700 to 726 (admission), 800 to 812 (CLE) and Rule 241 (client protection fund). | Admission, permits, restricted licenses, CLE, client protection fund. |
| `disciplinary-procedure.md` | Rules 200 to 239 and the Board's Internal Operating Rules. | Registration, complaints, investigation, diversion, hearings, discipline, probation, reinstatement. |
| `opinions-index.md` | KBA opinions 92-5 and 15-01. | Copying, retention and destruction of client files. |
| `opinions-full.md` | Two historical local-government opinions on law-firm interests. The portal dates differ from the letters. | Identify the actual contracting party and the public role. Check professional conflict rules separately from participation and reporting. |""",
    opinions_step="""Read `opinions-full.md` for the separate public authority supplement. Identify the actual contracting party and the public role. Check professional conflict rules separately from participation and reporting. For simultaneous municipal and county representation, consult the separate historical Attorney General lead in the build notes. Analyze client identity and each present conflict under KRPC 1.7, 1.11 and 1.13 before advising. Open the handbook pages linked from `opinions-index.md`. Read KBA 92-5 for copying costs or 15-01 for retention and destruction. Verify current KRPC text and later KBA guidance before relying on either advisory opinion. If the text cannot be obtained, identify the gap and avoid attributing a holding to the committee.""",
    committee_short='the Kansas Bar Association',
    report_rule='KRPC 8.3 and Rule 210',
    citations="""- **Rules of Professional Conduct:** `KRPC 1.7(a)` (the Prefatory Rule to Rule 240 gives this form).
- **Discipline and admission rules:** `Kan. Sup. Ct. R. 210`, `Kan. Sup. Ct. R. 719`.
- **Ethics opinions:** cite only after reading the opinion at the source.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 240.** The Kansas Rules of Professional Conduct are designated as Supreme Court Rule 240 (Rule 200(c)); the history note shows former Rule 226 was renumbered to Rule 240 effective January 1, 2021. Older authority may use the former numbers.
- **Counselor rules are numbered differently from the Model Rules.** KRPC 2.2 is "Evaluation for Use by Third Persons" and KRPC 2.3 is "Lawyer Serving as Third-Party Neutral".
- **KRPC 1.11** is titled "Successive Government and Private Employment"; **KRPC 8.5** is titled "Jurisdiction". Read the Kansas text; do not assume Model Rule wording.
- **Advertising.** KRPC 7.1 through 7.5 are all in the Kansas rules (7.2 Advertising, 7.3 Solicitation of Clients, 7.4 Communication of Fields of Practice, 7.5 Firm Names and Letterheads).
- **KRPC 1.15** covers safekeeping property and the IOLTA program.
- **Reporting.** KRPC 8.3 (Reporting Professional Misconduct) and Rule 210 (Duty to Assist; Duty to Respond; Duty to Report) both apply; read them together.
- **Rule 206** is attorney registration; **Rule 207** is mandatory disclosure of professional liability insurance.
- **Discipline structure.** Rule 204 sets out the Kansas Board for Discipline of Attorneys, the Review Committee and hearing panels; Rule 205 the Disciplinary Administrator. Rule 212 is the Attorney Diversion Program; Rule 225 types of discipline; Rule 227 probation; Rule 231 notice to clients, opposing counsel and courts following suspension or disbarment; Rule 232 reinstatement; Rule 237 confidentiality and disclosure.
- **Admission.** Rule 716 admission by examination, Rule 717 by score transfer, Rule 719 without examination, Rules 720 and 721 restricted licenses.
- **History notes.** Each rule ends with a bracketed "[History: ...]" note giving amendment dates.""",
    currency="All rule text: the Kansas Supreme Court's 2026 rule book, which states it includes amendments through January 1, 2026; retrieved December 9, 2026. Later amendments were not checked. Selected public opinions checked December 16, 2026. Verify originals, laws and later treatment.",
)

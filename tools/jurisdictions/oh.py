"""Data for example-skills/ethics-check-oh/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Ohio',
    xx='oh',
    desc='Ohio legal-ethics analyst. Applies, in order: the Ohio Rules of Professional Conduct (Prof.Cond.R., as amended effective January 1, 2026), the Supreme Court Rules for the Government of the Bar of Ohio (Gov.Bar R., including Rule V on disciplinary procedure), and advisory opinions of the Ohio Board of Professional Conduct (1986-2026, with each opinion\'s current, modified, withdrawn or CPR status). Does not treat ABA Model Rules as primary Ohio authority. TRIGGERS: Ohio ethics, Prof.Cond.R., Gov.Bar R. V, Board of Professional Conduct, Disciplinary Counsel, certified grievance committee, Rule 1.4(c) malpractice insurance notice, Rule 1.5 fees, 1.6, 1.7, 1.9, 1.10, 1.15 IOLTA, 1.18, 3.3, 4.2, 5.5, 7.3, 8.3, 8.4, confidentiality, conflict of interest, screening, trust account, fee agreement, advertising, pro hac vice, unauthorized practice, reporting misconduct, grievance, reinstatement, ethics opinion.',
    grounding='the Ohio Rules of Professional Conduct, the Supreme Court Rules for the Government of the Bar of Ohio, and the advisory opinions of the Ohio Board of Professional Conduct',
    status="**Materials status.** On file in full: the Ohio Rules of Professional Conduct with comments and the Court's comparison notes, the Rules for the Government of the Bar with appendices, and the Board's advisory opinions listed in `references/opinions-index.md`. **Not on file:** Ohio Revised Code provisions, the Supreme Court Rules of Practice, and case law.",
    hierarchy="""1. **Supreme Court of Ohio** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Ohio Rules of Professional Conduct (Prof.Cond.R.).** Adopted by the Supreme Court of Ohio, effective February 1, 2007; the bundled text is the Court's publication as amended effective January 1, 2026. Full text with comments: `references/rpc.md`.
3. **Supreme Court Rules for the Government of the Bar of Ohio (Gov.Bar R.).** Rule V (disciplinary procedure) and the Board's Procedural Regulations: `references/disciplinary-procedure.md`. All other rules (admission, registration, unauthorized practice, CLE, pro hac vice and the rest) and appendices: `references/admission-discipline.md`.
4. **Ohio Board of Professional Conduct advisory opinions.** Issued under Gov.Bar R. V, Section 2(D), which describes them as nonbinding. Index with status: `references/opinions-index.md`. Full text: `references/opinions-full.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where Ohio is silent or ambiguous. The Court's own "Comparison to ABA Model Rules" note after each rule shows where Ohio departs.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Ohio Rules of Professional Conduct, full text with comments and comparison notes. | Always when a rule is implicated. |
| `admission-discipline.md` | Gov.Bar R. I-IV and VI-XX with appendices. | Admission, registration, unauthorized practice, CLE, pro hac vice, client protection fund. |
| `disciplinary-procedure.md` | Gov.Bar R. V and the Board's Procedural Regulations (Appendix II). | Grievances, certified grievance committees, hearings, sanctions factors, suspensions, reinstatement. |
| `opinions-index.md` | Every advisory opinion: number, year, status, status note, syllabus. | At the start of any question. |
| `opinions-full.md` | Full text of the advisory opinions. | After identifying an on-point opinion; read it in full before quoting. |""",
    opinions_step="""Open `opinions-index.md` and identify every opinion that may address the issue. Then open `opinions-full.md` and read each one in full before quoting it. The index's Syllabus column is the opinion's own syllabus and may be cut short.

Check the Status column for every opinion; an opinion can carry more than one designation. The Board defines them this way: "Withdrawn" means the opinion no longer represents the advice of the Board; "Modified" means a later opinion modified it; "Not Current" means staff marked it as no longer current in its entirety, for reasons such as later rule amendments or case law; "CPR Opinion" means it applies the former Ohio Code of Professional Responsibility, superseded by the Rules of Professional Conduct effective February 1, 2007; "Former CJC Opinion" means it applies the former Ohio Code of Judicial Conduct, superseded effective March 1, 2009. For a CPR opinion, use the "Comparison to former Ohio Code" note after the relevant rule in `rpc.md` to see what changed. The Board's status list was stated as updated through April 30, 2025; confirm status on the Board's site for anything that matters.""",
    committee_short='the Board of Professional Conduct',
    report_rule='Prof.Cond.R. 8.3',
    citations="""- **Rules:** `Prof.Cond.R. 1.7(a)`; the rules themselves give the form "Prof. Cond. Rule".
- **Bar governance and discipline:** `Gov.Bar R. V, Section 13`.
- **Advisory opinions:** `Ohio Bd. of Prof. Conduct, Adv. Op. 2026-03`; earlier opinions were issued under the Board's former name, the Board of Commissioners on Grievances and Discipline.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Comparison notes.** After each rule and its comment, the Court's publication includes a comparison to the former Ohio Code of Professional Responsibility and a comparison to the ABA Model Rule. Use them to see Ohio's departures; do not assume Model Rule text.
- **Rule 1.4(c)** requires a notice to the client about professional liability insurance; read the rule for the threshold and the form of notice.
- **Rule 1.5(d)(3)** addresses fees called "earned upon receipt" or "nonrefundable".
- **Rule 1.15** covers client trust accounts and IOLTA, including notice to the Ohio Access to Justice Foundation.
- **Rule 1.8(j)** addresses sexual activity with a client.
- **Rule 1.10** permits screening in stated circumstances; read the conditions.
- **Rule 2.2** is reserved; there is no Ohio rule under that number.
- **Rule 5.5** covers unauthorized practice, multijurisdictional practice and remote practice.
- **Rule 8.3** uses the phrase "unprivileged knowledge"; read it before applying Model Rule reporting concepts.
- **Rule 8.6 (Protected Speech and Conduct)** is in the Ohio rules.
- **Discipline structure.** Gov.Bar R. V sets out the Board of Professional Conduct, the Office of Disciplinary Counsel and certified grievance committees. Section 13 lists aggravating and mitigating factors. Sections 22 and 23 cover duties of, and employment of, disbarred or suspended attorneys.
- **Pro hac vice.** Gov.Bar R. XII. **Unauthorized practice.** Gov.Bar R. VII. **Registration.** Gov.Bar R. VI. **CLE.** Gov.Bar R. X and Appendix I.""",
    currency='Rules of Professional Conduct: as amended effective January 1, 2026. Gov.Bar R.: copy retrieved December 9, 2026, listing amendments effective through November 1, 2026. Advisory opinions: through Opinion 2026-03; status per the Board\'s list updated through April 30, 2025.',
)

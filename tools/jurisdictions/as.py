"""Data for example-skills/ethics-check-as/SKILL.md. Every statement here must be found in the bundled reference text.
The file is named as.py on purpose; build_skillmd.py loads it by file path."""

DATA = dict(
    STATE='American Samoa',
    xx='as',
    desc='American Samoa legal-ethics analyst (PARTIAL skill). American Samoa adopts model text by reference: High Court Rule (HCR) 104 says attorney and legal practitioner conduct "shall be governed by the American Bar Association Model Rules of Professional Conduct." This skill bundles the adopting rule and the High Court Rules of Conduct (HCR 101-106), Rules of Admission (HCR 131-147) and Disciplinary Rules (HCR 151-183) as reproduced on the American Samoa Bar Association site. The ABA Model Rules themselves are NOT bundled and must be read at the ABA; never quoted from memory. No ethics opinions are bundled. TRIGGERS: American Samoa ethics, High Court of American Samoa, High Court Rules, HCR 104, American Samoa Bar Association, legal practitioner, pro hac vice American Samoa, HCR 145, integrated bar, Ethics and Grievance Committee, disciplinary counsel, hearing panel, Chief Justice, reinstatement, bar admission, reciprocity, Pago Pago.',
    grounding='the High Court Rules of the High Court of American Samoa, including HCR 104, which adopts the American Bar Association Model Rules of Professional Conduct by reference',
    status="**Materials status: Partial.** American Samoa adopts model text by reference. HCR 104 provides that the conduct of attorneys and legal practitioners \"shall be governed by the American Bar Association Model Rules of Professional Conduct.\" **The Model Rules themselves are NOT bundled in this skill** (they are an American Bar Association publication under ABA copyright). For the substance of any conduct question you must read the Model Rule at the ABA's own site and say that you are doing so; do not quote Model Rule text from memory. The bundled page does not say which edition of the Model Rules applies.\n\nOn file: High Court Rules 1-5 (general provisions), 101-106 (Rules of Conduct), 131-147 (Rules of Admission) and 151-183 (Disciplinary Rules), as reproduced on the American Samoa Bar Association site. Whether that copy is current is not confirmed. **Not on file:** the Model Rules, ethics opinions, the remainder of the Code beyond § 31.0104 and cases beyond the selected orders and extracts.",
    hierarchy="""1. **High Court of American Samoa** decisions. Three trial orders and extracts from Parisi and Pene are on file. Verify subsequent history before citing.
2. **High Court Rules of Conduct, HCR 101-106**, including the adopting rule HCR 104: `references/rpc.md`.
3. **American Bar Association Model Rules of Professional Conduct**, which HCR 104 makes the governing conduct standard. **Not bundled.** Read them at the ABA; state the edition you read and that the bundled High Court page does not name an edition.
4. **High Court Disciplinary Rules, HCR 151-183**: `references/disciplinary-procedure.md`.
5. **High Court Rules of Admission, HCR 131-147**: `references/admission-discipline.md`.
6. **Ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| [Unauthorized practice](references/practice.md) | A.S.C.A. § 31.0104 and two 1989 High Court extracts. | Compare the claimed personal interest, legal work for others and the scope of authorization. |
| [American Samoa Government v. Amani, 2 A.S.R.3d 71](references/multiple-clients.md) | The 1998 Amani order on representing co-defendants in the same office. | Track which public defender represented each co-defendant. The trial court allowed one lawyer to withdraw and denied the other two requests. Compare HCR 104 and the later Majhor order. The incorporated edition and a local advisory series remain unverified. |
| [Haleck v. TRT, Inc., CA No. 20-02](references/trial-orders.md) | Two High Court orders on disqualification and withdrawal. | Separate representation of a corporation from representation of directors. Identify who can give consent. For withdrawal, check court permission and prejudice. Verify current HCR 104 and the incorporated edition separately. |
| `rpc.md` | HCR 1-5 and the Rules of Conduct, HCR 101-106, including HCR 104 (adoption of the ABA Model Rules by reference). No Model Rule text. | Always. |
| `admission-discipline.md` | Rules of Admission, HCR 131-147. | Admission, moral character, reciprocity, integrated bar, legal practitioners, pro hac vice. |
| `disciplinary-procedure.md` | Disciplinary Rules, HCR 151-183. | Complaints, informal hearing, formal proceedings, hearing panel, forms of discipline, appeal, reinstatement. |
| `opinions-index.md` | Status note: no opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No ethics opinions are bundled, and the Bar Association's Ethics page lists none of its own. Open `opinions-index.md`. Never state the number, date or holding of an opinion or decision from memory.""",
    committee_short='outside ethics counsel',
    report_rule='the reporting provision of the Model Rules as adopted by HCR 104 (read it at the ABA; it is not bundled)',
    citations="""- **High Court Rules:** `HCR 104`; the rules say they are "cited as ___________HCR."
- **Model Rules (through HCR 104):** `Model Rules of Prof'l Conduct R. 1.7 (as adopted by HCR 104)`, only after reading the rule at the ABA.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Adoption by reference.** HCR 104: "Violations of the Model Rules shall result in an appropriate disciplinary action." The rule is marked "Effective May 17, 1993".
- **Hard Rule 3 of this skill reads differently here.** Because HCR 104 adopts the Model Rules, the Model Rules are the governing conduct text in American Samoa, not merely interpretive. They are still not bundled: say so, read them at the source, and do not rely on ABA comments or later amendments without saying that the High Court Rules page does not address them.
- **Grounds for discipline** are in HCR 155, which includes "any act or omission by a member which breaches the Rules of Professional Conduct, as amended".
- **Courtroom conduct and dress** are in HCR 102.
- **Integrated bar.** HCR 140: "Only a member of the Bar Association may practice law in American Samoa."
- **Legal practitioners.** HCR 143 covers non-attorney legal practitioners; it says no new legal practitioners will be admitted in the future.
- **Pro hac vice.** HCR 145.
- **Discipline structure.** HCR 158 (complaints), HCR 161 (informal hearing before a district court judge at the request of the Chief Justice), HCR 162-163 (formal proceedings and hearing panel), HCR 173 (clear and convincing evidence), HCR 175 (forms of discipline), HCR 178 (appeal to the Chief Justice), HCR 181 (reinstatement), HCR 156 (confidentiality of records).
- **Currency.** The rules say they are effective October 1, 1981, and individual rules carry later "Effective" dates. The copy used here is the Bar Association's web page, last modified in 2020 according to its metadata. Confirm the current text with the Clerk of the High Court for anything that matters.""",
    currency='High Court Rules as reproduced on the American Samoa Bar Association site (page last modified 2020-10-05 according to its metadata), retrieved December 9, 2026; currency not confirmed. Model Rules: not bundled. Opinions: none bundled.',
)

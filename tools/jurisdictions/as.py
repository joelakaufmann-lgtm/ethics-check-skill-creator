"""Data for example-skills/ethics-check-as/SKILL.md. Every statement here must be found in the bundled reference text.
The file is named as.py on purpose; build_skillmd.py loads it by file path."""

DATA = dict(
    authority_scope="HCR 104 incorporates the ABA Model Rules as the governing conduct standard. Verify the applicable edition and identify any secondary or out-of-jurisdiction authority separately.",
    aba_rule="**Apply HCR 104.** Confirm the edition incorporated for the date of conduct. Distinguish the adopted rule text from commentary. Explain any uncertainty about local adoption.",
    STATE='American Samoa',
    xx='as',
    desc='American Samoa legal-ethics analyst for attorneys and legal practitioners. High Court Rule 104 incorporates the ABA Model Rules of Professional Conduct. Read the governing edition at the ABA. The skill includes HCR 1-5, 101-106, 131-147 and 151-183, selected practice authorities and LSC AO-2014-008 on legal aid eligibility in American Samoa. No territorial advisory series is included. Use for High Court admission, Rule 145 pro hac vice, integrated bar, the Ethics and Grievance Committee, attorney discipline, reinstatement, conflicts, withdrawal, unauthorized practice and LSC-funded representation in Pago Pago or elsewhere in the territory.',
    grounding='the High Court Rules of the High Court of American Samoa, including HCR 104, which adopts the American Bar Association Model Rules of Professional Conduct by reference',
    status="**Materials status.** American Samoa adopts model text by reference. HCR 104 provides that the conduct of attorneys and legal practitioners \"shall be governed by the American Bar Association Model Rules of Professional Conduct.\" **The Model Rules themselves are NOT bundled in this skill** (they are an American Bar Association publication under ABA copyright). For the substance of any conduct question you must read the Model Rule at the ABA's own site and say that you are doing so; do not quote Model Rule text from memory. The bundled page does not say which edition of the Model Rules applies.\n\nOn file: High Court Rules 1-5 (general provisions), 101-106 (Rules of Conduct), 131-147 (Rules of Admission) and 151-183 (Disciplinary Rules), as reproduced on the American Samoa Bar Association site. Whether that copy is current is not confirmed. The only advisory is LSC AO-2014-008 on funded legal services in American Samoa. **Not on file:** the Model Rules, local and ABA ethics opinions, the remainder of the Code beyond § 31.0104 and cases beyond the selected orders and extracts.",
    hierarchy="""1. **High Court of American Samoa** decisions. Three trial orders and extracts from Parisi and Pene are on file. Verify subsequent history before citing.
2. **High Court Rules of Conduct, HCR 101-106**, including the adopting rule HCR 104: `references/rpc.md`.
3. **American Bar Association Model Rules of Professional Conduct**, which HCR 104 makes the governing conduct standard. **Not bundled.** Read them at the ABA; state the edition you read and that the bundled High Court page does not name an edition.
4. **High Court Disciplinary Rules, HCR 151-183**: `references/disciplinary-procedure.md`.
5. **High Court Rules of Admission, HCR 131-147**: `references/admission-discipline.md`.
6. **LSC-funded representation.** Read `references/opinions-index.md` and AO-2014-008 for the limited funding question. Apply HCR 104 independently. No local bar opinions are bundled.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| [Unauthorized practice](references/practice.md) | A.S.C.A. § 31.0104 and two 1989 High Court extracts. | Compare the claimed personal interest, legal work for others and the scope of authorization. |
| [American Samoa Government v. Amani, 2 A.S.R.3d 71](references/multiple-clients.md) | The 1998 Amani order on representing co-defendants in the same office. | Track which public defender represented each co-defendant. The trial court allowed one lawyer to withdraw and denied the other two requests. Compare HCR 104 and the later Majhor order. The incorporated edition and a local advisory series remain unverified. |
| [Haleck v. TRT, Inc., CA No. 20-02](references/trial-orders.md) | Two High Court orders on disqualification and withdrawal. | Separate representation of a corporation from representation of directors. Identify who can give consent. For withdrawal, check court permission and prejudice. Verify current HCR 104 and the incorporated edition separately. |
| `rpc.md` | HCR 1-5 and the Rules of Conduct, HCR 101-106, including HCR 104 (adoption of the ABA Model Rules by reference). No Model Rule text. | Always. |
| `admission-discipline.md` | Rules of Admission, HCR 131-147. | Admission, moral character, reciprocity, integrated bar, legal practitioners, pro hac vice. |
| `disciplinary-procedure.md` | Disciplinary Rules, HCR 151-183. | Complaints, informal hearing, formal proceedings, hearing panel, forms of discipline, appeal, reinstatement. |
| `opinions-index.md` | LSC advisory guide and local opinion sources. | Distinguish the place of representation from the client’s origin. |
| `opinions-full.md` | LSC AO-2014-008, December 5, 2014, under CC BY-SA 4.0. | Restrictions on assistance to noncitizens in American Samoa. |""",
    opinions_step="""For LSC-funded counsel, identify where the legal services will be provided. Read `opinions-index.md` and the full AO-2014-008 in `opinions-full.md`. Check later guidance, current appropriations, grant terms and Part 1626 before accepting or declining a matter. Do not extend this funding advice to territorial admission, discipline, conflicts or all services to an American Samoan elsewhere. For local conduct questions, verify HCR 104 and the incorporated edition directly. Never state the number, date or holding of an opinion or decision from memory.""",
    committee_short='outside ethics counsel',
    report_rule='the reporting provision of the Model Rules as adopted by HCR 104 (read it at the ABA; it is not bundled)',
    citations="""- **High Court Rules:** `HCR 104`; the rules say they are "cited as ___________HCR."
- **Model Rules (through HCR 104):** `Model Rules of Prof'l Conduct R. 1.7 (as adopted by HCR 104)`, only after reading the rule at the ABA.
- **Funding advice.** Legal Services Corporation, Office of Legal Affairs, Advisory Opinion AO-2014-008 (Dec. 5, 2014). Identify the specific restriction and the service location.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Adoption by reference.** HCR 104: "Violations of the Model Rules shall result in an appropriate disciplinary action." The rule is marked "Effective May 17, 1993".
- **Edition and comments.** Verify the incorporated ABA edition for the conduct date. Read the governing text at the source. The High Court page leaves the status of later amendments and comments unresolved.
- **Grounds for discipline** are in HCR 155, which includes "any act or omission by a member which breaches the Rules of Professional Conduct, as amended".
- **Courtroom conduct and dress** are in HCR 102.
- **Integrated bar.** HCR 140: "Only a member of the Bar Association may practice law in American Samoa."
- **Legal practitioners.** HCR 143 covers non-attorney legal practitioners; it says no new legal practitioners will be admitted in the future.
- **Pro hac vice.** HCR 145.
- **Discipline structure.** HCR 158 (complaints), HCR 161 (informal hearing before a district court judge at the request of the Chief Justice), HCR 162-163 (formal proceedings and hearing panel), HCR 173 (clear and convincing evidence), HCR 175 (forms of discipline), HCR 178 (appeal to the Chief Justice), HCR 181 (reinstatement), HCR 156 (confidentiality of records).
- **Currency.** The rules say they are effective October 1, 1981, and individual rules carry later "Effective" dates. The copy used here is the Bar Association's web page, last modified in 2020 according to its metadata. Confirm the current text with the Clerk of the High Court for anything that matters.""",
    currency='High Court Rules as reproduced on the American Samoa Bar Association site (page last modified 2020-10-05 according to its metadata), retrieved December 9, 2026; currency not confirmed. Model Rules: not bundled. LSC AO-2014-008 dated December 5, 2014, checked December 17, 2026. Confirm current effect.',
)

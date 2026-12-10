"""Data for example-skills/ethics-check-mo/SKILL.md. Every statement here must be found in the bundled reference text.
The bundled text came through the Descrybe research connector (see tools/build_mo.py); it is incomplete and unconfirmed."""

DATA = dict(
    STATE='Missouri',
    xx='mo',
    desc='Missouri legal-ethics analyst, PARTIAL and UNCONFIRMED. Bundles only part of the Missouri Rules of Professional Conduct (Supreme Court Rule 4, cited in the form Rule 4-1.7): the Preamble and Rules 4-1.0 through 4-1.8 with comments. The text came through the Descrybe connector on December 9, 2026, was not compared against the official Missouri Courts page, and has had no effective-date check; confirm at the official source before quoting. Rule 4-1.9 onward, the discipline rules (Rule 5), the admission rules (Rule 8) and all ethics opinions are not bundled; the skill points to the official source for them. Does not treat ABA Model Rules as primary Missouri authority. TRIGGERS: Missouri ethics, Missouri Rules of Professional Conduct, Rule 4, Rule 4-1.0 terminology, 4-1.1 competence, 4-1.2 scope of representation, limited representation, 4-1.3 diligence, 4-1.4 communication, 4-1.5 fees, 4-1.6 confidentiality, 4-1.7 conflict of interest, 4-1.8 prohibited transactions.',
    grounding='the Missouri Rules of Professional Conduct (Supreme Court Rule 4), of which only the Preamble and Rules 4-1.0 through 4-1.8 are on file',
    status="**Materials status: partial and unconfirmed.** On file: the Preamble and Rules 4-1.0 through 4-1.8 of Supreme Court Rule 4, with comments, as read through the Descrybe legal research connector on December 9, 2026. That text was **not compared against the official page** and no effective-date check was made. **Not on file:** Rule 4-1.9 and every later rule of Rule 4 (the header of `references/rpc.md` lists the rule numbers known to be missing), Rule 5 (discipline), Rule 8 (admission), every ethics opinion, Missouri statutes and case law. For anything not on file, say so and send the user to https://www.courts.mo.gov/page.jsp?id=46 . Before quoting any rule that is on file, tell the user to confirm it at that address.",
    hierarchy="""1. **Supreme Court of Missouri** decisions interpreting the rules. None are bundled; verify before citing.
2. **Rule 4, Rules of Professional Conduct**, with comments. On file in part only (Preamble and Rules 4-1.0 through 4-1.8), unconfirmed: `references/rpc.md`.
3. **Rule 5 (discipline) and Rule 8 (admission).** Not on file; see `references/disciplinary-procedure.md` and `references/admission-discipline.md`.
4. **Missouri ethics opinions.** **None are bundled or listed**; see `references/opinions-index.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where Missouri is silent or ambiguous. Never use a Model Rule to stand in for a Missouri rule that is not on file.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rule 4 in part: Preamble and Rules 4-1.0 through 4-1.8 with comments, from a research connector, unconfirmed. Its header lists rule numbers not on file. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: nothing on file, and where the rules are published. | Admission and related questions. |
| `disciplinary-procedure.md` | Status note: Rule 5 is not on file, and where it is published. | Complaints and discipline questions. |
| `opinions-index.md` | Where opinions are published. No opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No Missouri ethics opinion is bundled or listed. Open `opinions-index.md` for where they are published. Say plainly that an opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short='the body that issues Missouri ethics opinions (not confirmed in this build; see `opinions-index.md`)',
    report_rule='any Missouri rule on reporting professional misconduct (none is on file; confirm at the official source)',
    citations="""- **Rules of Professional Conduct:** the rules cite themselves as `Rule 4-1.7(a)`; keep that form.
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the source uses.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule. Only Rules 4-1.0 through 4-1.8 are on file.

- **Numbering.** Missouri's conduct rules carry the prefix 4- (Rule 4-1.0, Rule 4-1.1 and so on).
- **Rule 4-1.0** is the terminology rule; its definitions run from (a) "Belief" to (n) "Writing".
- **Rule 4-1.2** covers limited representation in paragraphs (c) through (e), including a writing signed by the client and a form headed "Notice and Consent to Limited Representation". The body of that form is **not** in the text on file; get it from the official source. Paragraph (f) covers counselling or assisting criminal or fraudulent conduct.
- **Rule 4-1.5** covers fees; paragraph (e) covers division of a fee between lawyers who are not in the same firm, and paragraph (f) refers to fee dispute resolution.
- **Rule 4-1.7** requires, among other conditions, that "each affected client gives informed consent, confirmed in writing."
- **Rule 4-1.8(e)** covers financial assistance to a client and includes a paragraph (3) on emergency financial assistance by a lawyer representing an indigent client pro bono; read its conditions. **Rule 4-1.8(j)** covers sexual relations with a client.
- **Trust accounts, former-client conflicts, imputation, advertising, misconduct and reporting** are in rules that are not on file. Do not describe them; send the user to the official source.
- **Dates.** The "[Connector data: ...]" line under each heading gives the connector's "Most recently effective" date for that rule; none of these dates was checked.""",
    currency='Rule 4 (Preamble and Rules 4-1.0 through 4-1.8 only): as read through the Descrybe research connector on December 9, 2026; not compared against the official page; latest "Most recently effective" date shown by the connector for a rule on file: November 23, 2021. Nothing else is bundled.',
)

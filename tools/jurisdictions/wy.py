"""Data for example-skills/ethics-check-wy/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Wyoming',
    xx='wy',
    desc='Wyoming legal-ethics analyst. Applies, in order: the Wyoming Rules of Professional Conduct for Attorneys at Law with comments (court PDF named "Eff. 9-21-26"), the Wyoming Rules of Disciplinary Procedure, the Rules and Procedures Governing Admission to the Practice of Law (W.Admission.R.; "eff 8.12.26"), the Rules Governing the Wyoming State Bar and the Authorized Practice of Law, and the Rules Governing Contingent Fees. Case annotations printed in the court\'s PDFs are left out. No ethics opinions are bundled. Does not treat ABA Model Rules as primary Wyoming authority. TRIGGERS: Wyoming ethics, Wyoming Rules of Professional Conduct, Wyoming State Bar, Bar Counsel, Board of Professional Responsibility, BPR, Review and Oversight Committee, ROC, Board of Law Examiners, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15 IOLTA, 1.15A client files, 1.18, 3.3, 4.2, 5.5, 6.1, 7.1, 7.3, 8.3, 8.4, guardian ad litem, contingent fee agreement, pro hac vice, confidentiality, conflict of interest, trust account, reinstatement.',
    grounding='the Wyoming Rules of Professional Conduct for Attorneys at Law, the Wyoming Rules of Disciplinary Procedure, the Rules and Procedures Governing Admission to the Practice of Law, the Rules Governing the Wyoming State Bar and the Authorized Practice of Law, and the Rules Governing Contingent Fees for Members of the Wyoming State Bar',
    status="**Materials status.** On file, from the Wyoming Judicial Branch court-rules pages (retrieved 2026-12-09): the Rules of Professional Conduct for Attorneys at Law with comments and history notes (PDF named \"Eff. 9-21-26\"); the Wyoming Rules of Disciplinary Procedure; the admission rules (PDF named \"eff 8.12.26\"); the Rules Governing the Wyoming State Bar and the Authorized Practice of Law (PDF named \"Nov-2021\", supplemented by the Rule 10 order effective 1/26/2026, retrieved 12/16/2026); and the contingent fee rules (from a 2016 printer's proof). The case annotations and editor's notes printed in those PDFs are left out. **Not on file:** any ethics opinion, continuing legal education rules, unauthorized practice procedure rules, fee arbitration rules, client protection fund rules, Wyoming statutes, and case law.",
    hierarchy="""1. **Wyoming Supreme Court** decisions interpreting the rules. None are bundled; verify before citing.
2. **Rules of Professional Conduct for Attorneys at Law.** Full text with comments and history notes: `references/rpc.md`.
3. **Wyoming Rules of Disciplinary Procedure.** Full text: `references/disciplinary-procedure.md`.
4. **Rules and Procedures Governing Admission to the Practice of Law; Rules Governing the Wyoming State Bar and the Authorized Practice of Law; Rules Governing Contingent Fees.** `references/admission-discipline.md`.
5. **Ethics opinions and Bar Counsel guidance.** **None bundled**; see `references/opinions-index.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Wyoming is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| [County client guide](references/county-client.md) | Page references for ten bodies in AGO 1983-008. | Check statutory duties and possible adversity before identifying the client. |
| `rpc.md` | Rules of Professional Conduct for Attorneys at Law: Preamble, Scope, Rules 1.0 to 8.5 and Appendix I, with comments and history notes. Two versions each of Rule 1.15 and Rule 6.1. | Always when a rule is implicated. |
| `admission-discipline.md` | Part 1 admission rules; Part 2 State Bar and authorized-practice rules (including Rule 8, pro hac vice admission); Part 3 contingent fee rules and Part 4 State Bar Rule 10 amendment. Read the cautions in its header. | Admission, pro hac vice, authorization to practice, contingent fee agreements. |
| `disciplinary-procedure.md` | Wyoming Rules of Disciplinary Procedure, Rules 1 to 27 (two versions of ten rules). | Complaints, Bar Counsel, the BPR, the ROC, discipline, reciprocal discipline, reinstatement. |
| `opinions-index.md` | Two public-source locators and Bar guidance routes. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""For a municipal judge’s defense practice, check 2016-03 and Committee Rule 6(d) in the index. For government counsel, compare the historical county-client analysis in AGO 1983-008 with the current enabling statute. Distinguish appointment power, authority to direct counsel, adversity and consent. See the external source check in `BUILD-NOTES.md`. The 2003 order, section 25 (printed page 32), addressed written Bar Counsel advice and distinguished the requester from another lawyer. Consult the cited historical source in BUILD-NOTES.md. The later disciplinary Rule 25 concerns expenses and costs. Establish which law governed at the time, who requested the advice, and whether a written opinion was approved before discussing reliance. No ethics opinions are bundled, and no list of formal opinions was found in this build. Open `opinions-index.md` for what was found. Say plainly that guidance may exist and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short='Bar Counsel of the Wyoming State Bar',
    report_rule='Rule 8.3',
    citations="""- **Rules:** the rule text on file prints no citation form of its own. Use `Wyo. R. Prof. Conduct 1.7(a)` (a conventional form); short form `Rule 1.7(a)`.
- **Disciplinary procedure:** Rule 27 says "These Rules shall be cited as the Wyoming Rules of Disciplinary Procedure": `Wyoming Rules of Disciplinary Procedure, Rule 9`.
- **Admission rules:** Rule 100 says they "shall be cited as “W.Admission.R.”": `W.Admission.R. 302`.
- **Statutes:** the rules cite Wyoming statutes as `W.S. § 33-5-104`.
- **Ethics opinions:** cite only after reading the document at the source.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Two versions of a rule.** The source prints both the outgoing and the incoming text of Rule 1.15 (Safekeeping Property; "[Effective until September 21, 2026]" and "[Effective September 21, 2026]") and Rule 6.1 (Pro Bono Public Service; change effective August 17, 2026). Both sit under the same `##` marker; use the version in effect on the date that matters and say which one you used.
- **Rule 1.15A** covers client files.
- **Rule 1.15** contains the IOLTA provisions.
- **Guardians ad litem.** The Preamble and Rule 1.2(e) address a lawyer appointed as guardian ad litem.
- **Rule 2.2** is "[Reserved]"; **Rules 7.4 and 7.5** are "[Repealed.]".
- **Appendix I** is an appendix to Rule 1.2 with a notice and consent to limited representation.
- **Rule 8.3** is titled "Reporting Professional Misconduct"; read its exact triggers.
- **Discipline structure.** Rules of Disciplinary Procedure 4 (Review and Oversight Committee, "ROC"), 5 (Bar Counsel), 6 (Board of Professional Responsibility, "BPR"), 7 (Disciplinary Judge), 8 grounds for discipline, 9 forms of discipline, 10 investigations, 11 diversion, 19 discipline imposed by a foreign jurisdiction. Ten of these rules are printed in two versions split at September 1, 2019; use the later one for current matters.
- **Admission rules** are numbered in the 100s to 500s and many are printed in two versions split at August 12, 2026.
- **Contingent fees.** A separate set of rules governs contingent fee agreements (definition, exemptions, procedure, court review, form and contents); read it with Rule 1.5.
- **Business entities.** For conduct from January 26, 2026, start with Part 4 and check later orders. The older State Bar Rule 10 in Part 2 omits nonprofit corporations. Read the new (a), (c)(1)–(6), (f) and (j) with conduct Rule 5.4. Distinguish permitted board participation, control over lawyers, ownership, profit distributions and fee sharing.
- **Pro hac vice** admission is Rule 8 of the Rules Governing the Wyoming State Bar and the Authorized Practice of Law.
- **Annotations left out.** The court's PDFs print case annotations after many rules; they are not in the reference files, so do not expect case summaries there.""",
    currency='Rules of Professional Conduct: court PDF named "Eff. 9-21-26" (latest order effective 9/21/2026). Admission rules: PDF named "eff 8.12.26". Disciplinary procedure: latest orders listed by the court effective 09/01/2019. State Bar rules: PDF named "Nov-2021" and order effective January 26, 2026. Opinions: none bundled.',
)

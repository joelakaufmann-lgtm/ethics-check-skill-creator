"""Data for example-skills/ethics-check-or/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Oregon',
    xx='or',
    desc='Oregon legal-ethics analyst. Applies, in order: the Oregon Rules of Professional Conduct (as effective September 3, 2026), the Oregon State Bar Rules of Procedure (Bar Rules, BR; January 1, 2026), and the Rules for Admission of Attorneys (RFA) and Rules of Licensure (RL), both January 1, 2026. Includes OSB formal ethics opinions for noncommercial informational use only. Does not treat ABA Model Rules as primary Oregon authority. TRIGGERS: Oregon ethics, Oregon Rules of Professional Conduct, Oregon RPC, ORPC, Oregon State Bar, OSB, Bar Rules, BR, Disciplinary Board, State Professional Responsibility Board, SPRB, Disciplinary Counsel, Rule 1.0 informed consent, 1.5, 1.6, 1.7, 1.8, 1.9, 1.10 screening, 1.15-1 trust account, IOLTA, 1.18, 3.3, 3.4, 4.2, 5.5, 5.8 licensed paralegal, 7.1, 7.3, 8.3, 8.4, 8.6 advisory opinions, conflict of interest, confidentiality, fee agreement, bar complaint, reinstatement, MCLE, house counsel.',
    grounding='the Oregon Rules of Professional Conduct, the Oregon State Bar Rules of Procedure (BR), the Rules for Admission of Attorneys (RFA) and the Oregon State Bar Rules of Licensure (RL)',
    status="**Materials status.** On file in full: the Oregon Rules of Professional Conduct (as effective September 3, 2026), without the two correlation tables at the end of the source; the Rules of Procedure (January 1, 2026); the Rules for Admission of Attorneys (January 1, 2026); the Rules of Licensure (January 1, 2026). The separate OSB notice and restrictions in both opinion files govern all use of those documents. Retain the full notice on every copy or excerpt. For commercial or other uses outside that grant, do not load the OSB materials without authorization. The index includes 209 identifiers and 194 texts. **Not on file:** withdrawn or superseded texts, informal advice, the rules for licensed paralegals, the Oregon State Bar Bylaws, the State Bar Act (ORS Chapter 9) and other statutes, court rules on appearance by out-of-state lawyers, and case law.",
    hierarchy="""1. **Oregon Supreme Court** decisions, including disciplinary decisions, interpreting the rules. None are bundled; verify before citing.
2. **Oregon Rules of Professional Conduct.** Full text: `references/rpc.md`. The source prints no comments to the rules; each rule is followed by its amendment history, a "Defined Terms" list, and notes headed "Comparison to Oregon Code" and "Comparison to ABA Model Rule". Those notes are part of the published document, not rule text.
3. **Oregon State Bar Rules of Procedure (BR).** Full text: `references/disciplinary-procedure.md`.
4. **Rules for Admission of Attorneys (RFA) and Rules of Licensure (RL).** Full text: `references/admission-discipline.md`.
5. **Oregon State Bar ethics opinions.** Check the opinion text, date, status and limits on reuse in `references/opinions-index.md`. Rule 8.6 says how a lawyer's good faith effort to comply with an opinion may be considered.
6. **ABA Model Rules and comments** — interpretive only, and only where Oregon is silent or ambiguous. Use the "Comparison to ABA Model Rule" notes to see where Oregon differs.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Oregon Rules of Professional Conduct, full text with the comparison notes. | Always when a rule is implicated. |
| `admission-discipline.md` | Part 1: Rules for Admission of Attorneys (RFA). Part 2: Rules of Licensure (RL): licensure status, fees, professional liability coverage, trust account requirements, mentoring, MCLE, reinstatement, resignation. | Admission, house counsel admission, MCLE, IOLTA certification, administrative suspension, administrative reinstatement. |
| `disciplinary-procedure.md` | Oregon State Bar Rules of Procedure (BR), full text. | Complaints, Disciplinary Counsel, SPRB, Disciplinary Board, sanctions, reciprocal discipline, reinstatement after discipline. |
| `opinions-index.md` | 209 identifiers with status, topics, dates and RPC pointers where available. | When an ethics opinion might exist. |
| `opinions-full.md` | 194 public formal opinions under OSB restrictions. | Read the whole opinion and verify all quotations and dates against its PDF. |""",
    opinions_step="""For noncommercial informational research, search `opinions-index.md` for the issue and check the final table for excluded or superseded items. Read the full match in `opinions-full.md` and the original linked PDF. Apply Rule 8.6 to good-faith compliance and mitigation. Check later opinions, current rules and intervening amendments. For AI matters check 2025-205 and 2026-208 separately. Distinguish prospective-client conflicts under 2026-207 from advance conflict waivers in 2025-206. For excluded material verify the original and explain the gap. Cite by identifier and link. Keep the full OSB notice with any copied text.""",
    committee_short="the Oregon State Bar General Counsel's Office or Legal Ethics Committee (see Rule 8.6)",
    report_rule='Rule 8.3',
    citations="""- **Rules of professional conduct:** `Or. Rules of Prof'l Conduct R. 1.7(a)`; short form `Rule 1.7(a)`. The safekeeping rule is numbered `Rule 1.15-1`.
- **Rules of Procedure:** `BR 1.1(1)` (the form BR 1.6 gives).
- **Rules of Licensure:** `RL 2.1(1)` (the form RL 1.4 gives). **Rules for Admission:** `RFA` plus the rule number (RFA 1.2).
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the Oregon State Bar gives it.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **No comments.** The source prints no comments to the rules. Do not quote ABA comments as Oregon text.
- **Rule 1.0** has Oregon definitions. Its definition of "Knowingly" attributes to the lawyer, for conflict purposes, facts the lawyer "by the exercise of reasonable care should have known". Its definition of "Informed consent" says what the writing must reflect when consent must be confirmed in writing. It also defines licensed paralegal ("LP") terms.
- **Reserved rules.** Rules 1.15-2, 2.2, 3.2, 5.7, 6.1, 6.2, 7.4 and 7.6 are printed as "[RESERVED]".
- **Rule 1.15-1** is the safekeeping rule; trust account (IOLTA) requirements are in Title 6 of the Rules of Licensure.
- **Rule 1.8(j)** addresses sexual relations with a client. **Rule 3.4(g)** addresses threatening to present criminal charges.
- **Rule 5.8** covers business structures involving licensed paralegal and lawyer ownership.
- **Rule 8.3** requires informing the Oregon State Bar and covers licensed paralegals as well as lawyers; read its exact terms and exceptions.
- **Rule 8.6** covers written advisory opinions on professional conduct and the consideration given to them.
- **Discipline structure.** The Rules of Procedure are arranged in titles: general provisions, structure and duties, special proceedings, prehearing procedure, disciplinary hearing, sanctions, suspension for failure to respond, reinstatement, resignation, review, time requirements, and the Unlawful Practice of Law Committee.
- **Admission.** The Rules for Admission of Attorneys cover the Uniform Bar Examination and limited admission of house counsel (RFA 16.1), among other routes. No rule on pro hac vice appearance is in the bundled files.""",
    currency='Rules of Professional Conduct: as effective September 3, 2026. Rules of Procedure, Rules for Admission of Attorneys and Rules of Licensure: January 1, 2026 editions. Public opinion directory reviewed December 16, 2026. Check the date of each opinion separately.',
)

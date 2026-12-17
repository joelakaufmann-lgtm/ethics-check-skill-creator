"""Data for example-skills/ethics-check-sd/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='South Dakota',
    xx='sd',
    desc='South Dakota legal-ethics analyst. Applies, in order: the South Dakota Rules of Professional Conduct, published as the Appendix to SDCL Chapter 16-18 (South Dakota Legislature copy retrieved 2026-12-09; rule text without comments), SDCL chapter 16-19 on discipline of attorneys with the Disciplinary Board rules of procedure, and SDCL chapters 16-16 (admission), 16-17 (State Bar) and 16-18 (powers and duties of attorneys, trust accounting). AG 24-01 on prosecutors in private practice is included. State Bar opinions remain external. Does not treat ABA Model Rules as primary South Dakota authority. TRIGGERS: South Dakota ethics, South Dakota Rules of Professional Conduct, SDCL 16-18, SDCL 16-19, Disciplinary Board, State Bar of South Dakota, Board of Bar Examiners, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 3.3, 4.2, 5.5, 7.1, 7.2, 7.3, 8.3, 8.4, confidentiality, conflict of interest, trust account, fees, advertising, reporting misconduct, attorney discipline, reinstatement, pro hac vice.',
    grounding='the South Dakota Rules of Professional Conduct (Appendix to SDCL Chapter 16-18) and SDCL chapters 16-16 through 16-19',
    status="**Materials status.** On file in full, as the South Dakota Legislature publishes them: the Rules of Professional Conduct (58 rule headings, Preamble and Scope; no comments are printed), SDCL chapter 16-19 with its appendix, and SDCL chapters 16-16, 16-17 and 16-18. **Selected public advice:** Attorney General Official Opinion 24-01. Full-time state’s attorneys and private work. **Not on file:** every State Bar ethics opinion, any comments to the rules, and case law.",
    hierarchy="""1. **South Dakota Supreme Court** decisions interpreting the rules and deciding attorney discipline. None are bundled; verify before citing.
2. **South Dakota Rules of Professional Conduct**, Appendix to SDCL Chapter 16-18. Full text: `references/rpc.md`.
3. **SDCL chapter 16-19, Discipline of Attorneys**, with the Rules of Procedure of the Disciplinary Board. Full text: `references/disciplinary-procedure.md`.
4. **SDCL chapters 16-16 (admission), 16-17 (the State Bar) and 16-18 (powers and duties of attorneys).** Full text: `references/admission-discipline.md`.
5. **State Bar of South Dakota ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
   - Separate public guidance in `references/opinions-full.md` — Attorney General Official Opinion 24-01. Read the full opinion and compare §§ 7-16-9 and 7-16-19 in the applicable code. Separate administrative guidance from the lawyer rules and never promise immunity.
6. **ABA Model Rules and comments** — interpretive only, and only where South Dakota is silent or ambiguous. The South Dakota text on file prints no comments.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | South Dakota Rules of Professional Conduct (Appendix to SDCL Chapter 16-18), full text. | Always when a rule is implicated. |
| `admission-discipline.md` | SDCL chapters 16-16, 16-17 and 16-18 (sections), full text, with the Board of Bar Examiners regulations and State Bar by-laws printed as appendices. | Admission, pro hac vice, State Bar membership, statutory duties of attorneys, trust accounting records, attorney's liens. |
| `disciplinary-procedure.md` | SDCL chapter 16-19 and the Disciplinary Board rules of procedure, full text. | Complaints, investigation, kinds of discipline, reciprocal discipline, reinstatement, confidentiality. |
| `opinions-index.md` | Where ethics opinions are published. See also the separate locator table. | When an opinion might exist. |
| `opinion-locators.md` | 148 opinion number lines across 34 year tabs with selected numerical rule clues. | Check the source before citing. |
| `opinions-full.md` | Attorney General Official Opinion 24-01. | Full-time state’s attorneys and private work. |""",
    opinions_step="""Read `opinions-full.md` for outside work by public prosecutors. Read the full opinion and compare §§ 7-16-9 and 7-16-19 in the applicable code. Separate administrative guidance from the lawyer rules and never promise immunity. Page 1 names both sections. Identify the client, forum and proceeding and check independent conflicts. See the external source check in `BUILD-NOTES.md`. Use `opinion-locators.md` to narrow the search. Use the 2025 tab to locate 2025-01 on conflicts in postconviction representations. Verify current and former client duties and the exact proceeding. Public redistribution of Bar opinion text remains restricted. No State Bar ethics opinions are bundled. Open `opinions-index.md` for where they are published. Say plainly that a State Bar of South Dakota ethics opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory.""",
    committee_short='the State Bar of South Dakota (see `opinions-index.md`)',
    report_rule='Rule 8.3',
    citations="""- **Rules:** the source prints "Rule 1.7." inside the "Appendix to Chapter 16-18" of the South Dakota Codified Laws. Cite `S.D. R. Prof'l Conduct 1.7(a) (SDCL ch. 16-18, App.)`; short form `Rule 1.7(a)`.
- **Statutes and court rules codified in SDCL:** `SDCL 16-19-35`; `SDCL 16-18-20.2`.
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the State Bar prints.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Where the rules live.** The Rules of Professional Conduct are the Appendix to SDCL Chapter 16-18. "Source:" notes under individual rules give the Supreme Court Rule number and effective date of each change.
- **No comments printed.** The Preamble and Scope refer to Comments, but the publication on file prints rule text only. Do not attribute ABA comment language to South Dakota.
- **Rule 2.2** is "Reserved".
- **Advertising.** Rules 7.1 through 7.5 are present; Rule 7.2 (Advertising) is long; read it in full.
- **Statutory duties sit beside the rules.** SDCL 16-18-13 through 16-18-19 state attorney duties (including 16-18-18, duty to respect client's confidence). Check both the rule and the statute.
- **Client assistance.** Separate costs under Rule 1.8(e)(1)–(2) from modest gifts under (e)(3). For gifts, verify indigence, the pro bono representation and the expense. Check all three limits on promises or inducements, reimbursement and publicity. Read the fee-shifting sentence and verify the conduct date against the March 5, 2025 amendment.
- **Trust accounts.** Rule 1.15 (Safekeeping Property) with SDCL 16-18-20.1 (record of client funds) and 16-18-20.2 (trust accounting records and procedures).
- **Pro hac vice.** SDCL 16-18-2.
- **Discipline structure.** SDCL 16-19-24 Disciplinary Board of the State Bar; 16-19-33 specific grounds for discipline; 16-19-35 kinds of discipline authorized; 16-19-35.1 temporary suspension; 16-19-74 reciprocal discipline; 16-19-83 and 16-19-84 reinstatement; 16-19-99 confidentiality of proceedings.
- **Admission.** SDCL chapter 16-16, with the Regulations of the Board of Bar Examiners printed as its appendix.""",
    currency='Rules of Professional Conduct and SDCL chapters 16-16 to 16-19: South Dakota Legislature copy retrieved 2026-12-09 (no edition date printed; latest rule source note seen: effective March 5, 2025). Public advice checked December 17, 2026.',
)

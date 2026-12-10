"""Data for example-skills/ethics-check-id/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Idaho',
    xx='id',
    desc='Idaho legal-ethics analyst. Applies, in order: the Idaho Rules of Professional Conduct with the Commentary adopted by the Idaho Supreme Court (Idaho State Bar copy, current as of March 9, 2026); the Idaho Bar Commission Rules (admission, licensing, MCLE, review of professional conduct, client assistance fund, fee arbitration, unauthorized practice, trust accounts); and the 136 Formal Ethics Opinions of the Idaho State Bar (1944-1999), bundled from scanned originals with the publisher\'s obsolete, disavowed and superseded notes. Does not treat ABA Model Rules as primary Idaho authority. TRIGGERS: Idaho ethics, Idaho Rules of Professional Conduct, IRPC, Idaho State Bar, ISB, Idaho Bar Commission Rules, I.B.C.R., Bar Counsel, Professional Conduct Board, Hearing Committee, formal ethics opinion, Rule 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.16A client files, 1.18, 3.3, 4.2, 5.5, 7.1, 7.3, 8.3, 8.4, conflict of interest, confidentiality, trust account, IOLTA, pro hac vice, house counsel, reinstatement.',
    grounding='the Idaho Rules of Professional Conduct and their Commentary, the Idaho Bar Commission Rules, and the Formal Ethics Opinions of the Idaho State Bar',
    status="**Materials status.** On file in full: the Idaho Rules of Professional Conduct with Commentary (current as of March 9, 2026); the Idaho Bar Commission Rules, Sections I through XIII (no edition date printed; file dated November 4, 2026); and all 136 Formal Ethics Opinions on the Idaho State Bar's list. The opinion text comes from scanned pages and contains character-recognition errors. **Not on file:** Idaho Code provisions on attorneys, Idaho Supreme Court orders and decisions, and any informal guidance from Bar Counsel.",
    hierarchy="""1. **Idaho Supreme Court** decisions and orders interpreting the rules. None are bundled; verify before citing.
2. **Idaho Rules of Professional Conduct**, with the Commentary. Full text: `references/rpc.md`. The source states that the Idaho Supreme Court specifically adopted the comments.
3. **Idaho Bar Commission Rules, Section V (Rules for Review of Professional Conduct).** Full text: `references/disciplinary-procedure.md`.
4. **Idaho Bar Commission Rules, all other sections** (admissions, licensing, MCLE, client assistance fund, fee arbitration, unauthorized practice of law, general rules, specialization, practice sections, lawyer assistance program, trust accounts). Full text: `references/admission-discipline.md`.
5. **Formal Ethics Opinions of the Idaho State Bar** (Nos. 1-136, 1944-1999). Persuasive and dated: the publisher says most do not address the current rules and that many are obsolete, disavowed, overruled or superseded. Index with the publisher's notes: `references/opinions-index.md`; text: `references/opinions-full.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Idaho is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Idaho Rules of Professional Conduct, full text with Commentary (59 rules). | Always when a rule is implicated. |
| `admission-discipline.md` | Idaho Bar Commission Rules, Sections I-IV and VI-XIII. | Admission, pro hac vice, house counsel, licensing, MCLE, client assistance fund, fee arbitration, unauthorized practice, trust accounts and IOLTA. |
| `disciplinary-procedure.md` | Idaho Bar Commission Rules, Section V (Rules 500-525). | Grievances, Bar Counsel, Hearing Committees, Professional Conduct Board, sanctions, interim suspension, reciprocal sanctions, reinstatement. |
| `opinions-index.md` | List of the 136 formal opinions with year, the publisher's description and the publisher's note. | First, to find an opinion and its status note. |
| `opinions-full.md` | Text of the 136 formal opinions from the publisher's scanned PDFs (uncorrected character recognition). | After the index identifies an opinion. Check wording against the linked PDF before quoting. |""",
    opinions_step="""Open `opinions-index.md` and scan the descriptions. Read the **Note** column first: do not rely on an opinion noted as obsolete, disavowed, overruled or superseded without saying so. Then read the opinion in `opinions-full.md`. The text is uncorrected character recognition from scanned pages; confirm any quotation against the PDF linked under the opinion's heading. Tell the user that the opinions date from 1944 to 1999 and that most were written under earlier rules. Never state the number, date or holding of an opinion that is not in these files.""",
    committee_short='Idaho State Bar Bar Counsel (the Board of Commissioners decides whether to issue a formal opinion)',
    report_rule='Rule 8.3',
    citations="""- **Rules:** `Idaho Rules of Professional Conduct, Rule 1.7(a)`; short form `IRPC 1.7(a)`. The source prints headings as "RULE 1.7:".
- **Bar Commission Rules:** `I.B.C.R. 505` (the rules use this abbreviation for themselves).
- **Ethics opinions:** `Idaho State Bar Formal Ethics Op. 130 (1989)`, using the number and year on the publisher's list, and always with the list's note where there is one.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Commentary.** Comments appear under the heading "Commentary". The source states that the Idaho Supreme Court specifically adopted the comments.
- **Rule 1.16A, Client Files,** sits between Rule 1.16 and Rule 1.17; read it for file retention and turnover questions.
- **Rule 2.2** in Idaho is "Lawyer Serving as Third-Party Neutral"; the table of contents has no Rule 2.4.
- **Rule 1.0(k)** defines "Screened"; read it with Rules 1.10, 1.11, 1.12 and 1.18.
- **Rule 8.3** is "Reporting Professional Misconduct"; read its exact triggers and exceptions.
- **Discipline structure (I.B.C.R. Section V).** Rule 502 Professional Conduct Board; 503 Hearing Committees; 504 Bar Counsel; 505 Grounds for Sanctions; 506 Sanctions; 509 General Procedure for Disciplinary Proceedings; 510 Interim Suspension; 511 Formal Charge Proceedings; 513 Reciprocal Sanctions; 516-517 duties and notice after limitations on the right to practice; 518 Reinstatement after Suspension; 521 Access to Information.
- **Trust accounts.** Read Rule 1.15 together with I.B.C.R. Section XIII (Rules 1301-1309: trust accounts, IOLTA accounts, eligible financial institutions, overdraft review).
- **Admission and limited practice (I.B.C.R. Section II).** Rule 225 House Counsel License; 226 Legal Intern License; 227 Pro Hac Vice Admission; 228 Emeritus Attorney Limited License; 229 Military Servicemember and Servicemember Spouse Admission.
- **Other programs.** Section VI Client Assistance Fund; Section VII Fee Arbitration; Section VIII Unauthorized Practice of Law; Section IV Mandatory Continuing Legal Education.
- **Opinions are old.** The last committee opinion was issued in 1992 and one more in 1999. Many concern the former Code of Professional Responsibility or Canons; treat them as background unless the note and the current rule support them.
- **Source oddity.** The Bar Commission Rules PDF prints a few passages twice (end of Sections VI, VII and VIII); the copy keeps them as printed.""",
    currency='Rules of Professional Conduct: current as of March 9, 2026 (per the Idaho State Bar page). Idaho Bar Commission Rules: no edition date printed; PDF file dated November 4, 2026. Formal opinions: complete list as published on December 9, 2026 (Nos. 1-136).',
)

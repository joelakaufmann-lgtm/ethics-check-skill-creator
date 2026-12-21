"""Data for example-skills/ethics-check-tx/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Texas',
    xx='tx',
    desc='Texas legal-ethics analyst. Covers the Texas Disciplinary Rules of Professional Conduct (TDRPC, two-digit numbering, March 7, 2025 edition), the Texas Rules of Disciplinary Procedure (TRDP), the Rules Governing Admission to the Bar of Texas, Government Code ch. 81, historical State Bar Rules with order notes and Opinions 1-710. Does not treat ABA Model Rules as primary Texas authority. TRIGGERS: Texas ethics, TDRPC, TRDP, Rule 1.05, 1.06, 1.09, 1.10, 1.15, 1.18, 3.03, 4.02, 5.05, 7.04, 8.03, 8.04, confidentiality, conflict of interest, imputation, screening, safekeeping property, trust account, IOLTA, fee split, referral fee, advertising filing, solicitation, barratry, UPL, remote practice, pro hac vice, grievance, Chief Disciplinary Counsel, CDC, Commission for Lawyer Discipline, BODA, Professional Ethics Committee opinion. Use when a Texas lawyer asks "can I", "is this a conflict", "must I disclose", "can I withdraw", or about discipline or disqualification.',
    grounding='the Texas Disciplinary Rules of Professional Conduct (TDRPC), the Texas Rules of Disciplinary Procedure (TRDP), the Rules Governing Admission to the Bar of Texas, and the opinions of the Professional Ethics Committee for the State Bar of Texas',
    status="**Materials status.** Use TDRPC with comments, TRDP, admission rules, Government Code chapter 81 and Professional Ethics Committee Opinions 1–710. The October 2021 State Bar Rules are historical. Always read `amendment-orders.md` first. The December 20 rebuild supersedes the earlier note about unavailable governance texts. Later statutes, case law, complete IOLTA program rules and a consolidated current State Bar Rules edition require external checks.",
    hierarchy="""1. **Supreme Court of Texas and Texas courts of appeals** decisions interpreting the TDRPC, the TRDP, or related authority. None are bundled; verify before citing.
2. **Texas Disciplinary Rules of Professional Conduct (TDRPC).** Adopted by the Supreme Court of Texas; the bundled text is the Court's consolidated version effective March 7, 2025. Full text with comments: `references/rpc.md`.
3. **Texas Rules of Disciplinary Procedure (TRDP).** Grievances, classification, investigatory and evidentiary panels, district court trials, the Board of Disciplinary Appeals, compulsory and reciprocal discipline, reinstatement, and the Part XV sanction guidelines. Full text: `references/disciplinary-procedure.md`.
4. **Rules Governing Admission to the Bar of Texas**, including Rule 19 on participation by non-resident attorneys. Full text: `references/admission-discipline.md`. Compare Government Code chapter 81, the historical State Bar Rules and the orders below. For military applicants, the September 18, 2026 order repealed State Bar Rules Article XIV. Start with admission Rule 23. New Rule 22 is only proposed in 26-9084.
5. **Professional Ethics Committee for the State Bar of Texas opinions.** Issued under Tex. Gov't Code §§ 81.091-81.095. Advisory; by statute they are not binding on the Supreme Court. Index: `references/opinions-index.md`. Full text: `references/opinions-full.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Texas is silent or ambiguous. Texas numbering and text differ from the Model Rules throughout.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | TDRPC, full text with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Rules Governing Admission to the Bar of Texas, September 18, 2026. | Admission, character and fitness, non-resident attorney participation, foreign legal consultants. |
| `state-bar-act.md` | Government Code chapter 81. | Statutory powers, committee opinions, unauthorized practice. |
| `state-bar-rules.md` | October 2021 historical Articles I–XIV. | Check the order history before quoting any article. |
| `amendment-orders.md` | Eleven court orders, including proposals and future changes. | Select the version for the event date. |
| `disciplinary-procedure.md` | TRDP, full text. | Grievances, panels, sanctions, appeals, reinstatement. |
| `opinions-index.md` | Every opinion: number, date, caption or question, rules cited, topic tags. | At the start of any question. |
| `opinions-full.md` | Full text of Opinions 1-710. | After identifying an on-point opinion; read it in full before quoting. |""",
    opinions_step="""Open `opinions-index.md` and identify every opinion that may address the issue. Then open `opinions-full.md` and read each one in full before quoting it. The index's topic tags were assigned by keyword and are a discovery aid only, never a statement of the holding.

Check the date of every opinion. Older opinions apply the former Texas Code of Professional Responsibility or the earlier Canons of Ethics rather than the TDRPC, and several TDRPC rules were renumbered effective October 1, 2024. Map any older citation to the current rule in `rpc.md` before relying on the opinion.""",
    committee_short='the Professional Ethics Committee',
    report_rule='TDRPC Rule 8.03',
    citations="""- **Rules:** `Tex. Disciplinary R. Prof'l Conduct 1.06(b)`; short form `Rule 1.06(b)`. Keep the two-digit Texas number.
- **Disciplinary procedure:** `Tex. Rules Disciplinary P. R. 2.10`.
- **Ethics opinions:** `Tex. Comm. on Prof'l Ethics, Op. 710 (2026)`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** Texas rules carry two-digit numbers and do not track ABA numbers: confidentiality is Rule 1.05, the general conflict rule is Rule 1.06, former-client conflicts are Rule 1.09, imputation is Rule 1.10, safekeeping property is Rule 1.15, declining or terminating representation is Rule 1.16, and misconduct is Rule 8.04. Never convert to ABA numbers.
- **2024 renumbering.** Rules 1.10 (Imputation of Conflicts of Interest: General Rule) and 1.18 (Duties to Prospective Clients) are in the current text, and later rules in Part I were renumbered. Opinions and cases before October 1, 2024 may cite Safekeeping Property, Declining or Terminating Representation, and other rules by their former numbers.
- **Rule 1.06(a).** The Texas conflict rule opens with a flat prohibition on representing opposing parties to the same litigation; read paragraphs (a) through (f) together.
- **Rule 1.07 (Conflict of Interest: Intermediary)** has no current Model Rule counterpart.
- **Rule 1.05** defines confidential information for Texas purposes; use the Texas definitions, not Model Rule 1.6 vocabulary.
- **Screening.** "Screened" is a defined term in the Terminology section. Check which rules actually permit screening.
- **Advertising.** Rule 7.04 sets filing requirements with the Advertising Review Committee and Rule 7.05 lists exemptions. Rule 7.06 (Prohibited Employment) is Texas-specific.
- **Rule 5.05** covers both unauthorized practice and remote practice.
- **Rule 5.08 (Prohibited Discriminatory Activities)** is Texas-specific.
- **Discipline structure.** The TRDP gives a respondent an election between an evidentiary panel and district court trial; appeals from panels go to the Board of Disciplinary Appeals. Part XV contains the sanction guidelines.
- **Trust accounts.** Trace TDRPC 1.15(a)–(c) for separation, records, delivery and competing interests. Compare State Bar Rules Article XI §§ 5–6 with the [Foundation rules](https://teajf.org/about_tajf/docs/Rules-Govern-TAJF-Amended-6.15.21.pdf), especially Rules 4–8. Check the current eligibility and reporting rules independently.
- **MCLE.** The new credit in 26-9042, Article XII § 4(J), starts January 1, 2027. Verify the qualifying program and period before calculating credit.
- **Non-resident attorneys.** Rule 19 of the admission rules governs participation in Texas proceedings.""",
    currency='TDRPC: effective March 7, 2025. TRDP: amendments through October 1, 2024. Admission rulebook effective September 18, 2026. Read the December 20 order notes before using governance sources. Opinions: through Opinion 710 (February 2026).',
)

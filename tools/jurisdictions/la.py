"""Data for example-skills/ethics-check-la/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Louisiana',
    xx='la',
    desc='Louisiana legal-ethics analyst. Applies, in order: the Louisiana Rules of Professional Conduct (edition with amendments through May 10, 2023, published by the Louisiana Attorney Disciplinary Board; rules only, no comments), Supreme Court Rule XVII, Section 13 on pro hac vice admission, and the 22 public opinions of the Louisiana State Bar Association Rules of Professional Conduct Committee (2005-2021). Supreme Court Rule XIX (disciplinary procedure) and the rest of Rule XVII are not bundled; the skill points to them. Does not treat ABA Model Rules as primary Louisiana authority. TRIGGERS: Louisiana ethics, Louisiana Rules of Professional Conduct, LADB, Office of Disciplinary Counsel, LSBA, RPCC public opinion, Rule XIX, Rule 1.5 fees, fixed fee, advance deposit, 1.6, 1.7, 1.8(e) financial assistance, 1.9, 1.10, 1.15 IOLTA, 1.18, 3.3, 4.2, 5.5, 7.2, 7.7 advertising filing, 8.3, 8.4, confidentiality, conflict of interest, trust account, lawyer advertising, pro hac vice, reporting misconduct.',
    grounding='the Louisiana Rules of Professional Conduct and the public opinions of the Louisiana State Bar Association Rules of Professional Conduct Committee',
    status="**Materials status.** On file: the Louisiana Rules of Professional Conduct (with amendments through May 10, 2023; later amendments not confirmed), Supreme Court Rule XVII, Section 13 (pro hac vice; an older copy, currency not confirmed), and 22 public ethics opinions of the Louisiana State Bar Association. **Not on file:** Supreme Court Rule XIX (disciplinary procedure) and its appendices, the rest of Rule XVII (bar admission), other Supreme Court rules, Louisiana Revised Statutes, and case law.",
    hierarchy="""1. **Supreme Court of Louisiana** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Louisiana Rules of Professional Conduct.** Rules only (the source prints no comments), with amendments through May 10, 2023: `references/rpc.md`. Check for later amendments at the official source.
3. **Supreme Court Rule XIX (disciplinary procedure).** Not on file; see `references/disciplinary-procedure.md` for where it is published.
4. **Supreme Court Rule XVII (admission).** Only Section 13, pro hac vice admission, is on file: `references/admission-discipline.md`.
5. **Louisiana State Bar Association public ethics opinions.** The Association states they are not binding on any person or tribunal and that public opinions may be cited. Index: `references/opinions-index.md`. Full text: `references/opinions-full.md`.
6. **ABA Model Rules and comments** — interpretive only, and only where Louisiana is silent or ambiguous. The Louisiana publication on file has no comments; do not present ABA comments as Louisiana comments.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Louisiana Rules of Professional Conduct, 62 rule headings, rules only. | Always when a rule is implicated. |
| `admission-discipline.md` | Supreme Court Rule XVII, Section 13 (pro hac vice) and a list of what is not on file. | Pro hac vice questions; other admission questions get a pointer only. |
| `disciplinary-procedure.md` | Status note: Rule XIX is not on file; where it is published. | Any question about complaints, hearings, sanctions or reinstatement. |
| `opinions-index.md` | The 22 public opinions: number, date, title, rules as listed, source. | At the start of any question. |
| `opinions-full.md` | Full text of the 22 public opinions. | After identifying an on-point opinion; read it in full before quoting. |""",
    opinions_step="""Open `opinions-index.md` and identify every public opinion that may address the issue. Then open `opinions-full.md` and read each one in full before quoting it. The set is small (22 opinions, 2005 through 2021), so most questions will have no opinion on point; say so.

The Association's list gives no withdrawn or superseded status. Its page warns that the rules are amended periodically and that lawyers should consult the most current version of the rules when reviewing the opinions. Compare the rule text an opinion quotes with `rpc.md` before relying on it; the advertising rules in particular differ from those cited in the 2005 to 2008 opinions. Private opinions of the Ethics Advisory Service are not published and are not on file.""",
    committee_short="the Louisiana State Bar Association's Ethics Advisory Service",
    report_rule='Rule 8.3',
    citations="""- **Rules:** `La. Rules of Prof'l Conduct R. 1.7(a)`; short form `Rule 1.7(a)`.
- **Disciplinary procedure:** `La. Sup. Ct. R. XIX` (only after reading it at the source; it is not on file).
- **Pro hac vice:** `La. Sup. Ct. R. XVII, § 13`.
- **Ethics opinions:** the Association's recommended form, for example `LSBA-RPCC PUBLIC Opinion 05-RPCC-001 (04/04/2005)`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **No comments.** The Louisiana publication on file prints the rules without comments.
- **Rule 1.5(f)** sets out how fixed fees, minimum fees, advance deposits against fees and advance deposits for costs are handled, and what happens on a fee dispute.
- **Rule 1.4(c) and Rule 1.8(e)** govern financial assistance to clients, including assistance to a client in necessitous circumstances; read the conditions and limits in full.
- **Rule 1.15** covers safekeeping property and contains the IOLTA rules.
- **Rule 2.2** is marked deleted and **Rule 7.3** is marked reserved.
- **Advertising.** Louisiana's advertising rules run from Rule 7.1 through Rule 7.10. Rule 7.2 covers communications about a lawyer's services, including the Louisiana State Bar Association Lawyer Advertising Filing Number; Rule 7.4 direct contact with prospective clients; Rule 7.7 evaluation of advertisements (filing); Rule 7.8 exemptions from the filing and review requirement; Rule 7.10 firm names and letterhead.
- **Rule 5.5(e)** restricts employing or associating with certain lawyers and requires a registration statement to the Office of Disciplinary Counsel; read its terms.
- **Rule 8.3** requires a lawyer to inform the Office of Disciplinary Counsel; paragraph (c) protects information gained in an approved lawyers assistance program or while serving on the Ethics Advisory Service Committee.
- **Pro hac vice.** Rule XVII, Section 13 requires association with a Louisiana-licensed attorney and cites Louisiana Revised Statute 37:214; the copy on file is an older one.
- **Discipline.** Rule XIX is not on file. Do not describe its procedures, sanctions or deadlines from memory.""",
    currency='Rules of Professional Conduct: with amendments through May 10, 2023 (later amendments not confirmed in this build). Rule XVII, Section 13: copy in a file dated July 1, 2015 by its name. Public opinions: through 21-LSBA-RPCC-22 (08/25/2021), as listed on December 9, 2026.',
)

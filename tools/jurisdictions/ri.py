"""Data for example-skills/ethics-check-ri/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Rhode Island',
    xx='ri',
    desc='Rhode Island legal-ethics analyst. Applies Supreme Court Rules Article V with the June 17, 2026 Rule 1.1 order, Article III and Disciplinary Board procedure, Articles II and IV, eight general and 29 numbered Ethics Advisory Panel opinions (2025–26). Distinguishes advisory AI guidance from rules and uses the subject index to locate older opinions. Does not treat ABA Model Rules as primary Rhode Island authority. TRIGGERS: Rhode Island ethics, Rhode Island Rules of Professional Conduct, Article V, Ethics Advisory Panel, Disciplinary Board, Disciplinary Counsel, Rule 1.6, 1.7, 1.9, 1.10, 1.15, 1.19 bookkeeping records, 5.3 legal assistants, 5.5, 7.2, 7.3, 8.3, 8.4, 9.1, confidentiality, conflicts, IOLTA, advertising, pro hac vice, bar complaint, reinstatement.',
    grounding='the Rhode Island Supreme Court Rules, Article V (Rules of Professional Conduct), Article III (Disciplinary Procedure for Attorneys), Articles II and IV, and the opinions of the Supreme Court Ethics Advisory Panel',
    status='**Materials status.** Complete by category. Full texts include Articles II, III, IV and V, Disciplinary Board and Ethics Advisory Panel rules, eight General Informational Opinions and 29 numbered opinions (2025-01 through 2025-15 and 2026-01 through 2026-14). Read the June 17, 2026 Rule 1.1 order alongside Article V. Earlier numbered opinions, statutes and case law remain external. The supplement supersedes the December 9 coverage notes.',
    hierarchy="""1. **Rhode Island Supreme Court** decisions and orders. Read the amendment to Rule 1.1 comment [6] in `references/competence-order.md`. Section 2 explains the advisory status of the attached AI guidance. Verify other orders and decisions separately.
2. **Article V, Rules of Professional Conduct.** Full text with commentary: `references/rpc.md`.
3. **Article III, Disciplinary Procedure for Attorneys, and the Rules of Procedure of the Disciplinary Board.** Full text: `references/disciplinary-procedure.md`.
4. **Article II (admission) and Article IV (periodic registration, trust account overdraft notification, mandatory continuing legal education).** Full text: `references/admission-discipline.md`.
5. **Ethics Advisory Panel opinions.** The Panel is appointed by the Supreme Court under Rule 9.1, which says that a lawyer who acts in accordance with an opinion given by the panel "shall be conclusively presumed to have abided by" the Rules; Panel Rule 5 conditions this on there being no misrepresentation or omission of material fact by the inquiring attorney. General Informational Opinions are on file (`references/opinions-full.md`); read recent numbered opinions in `references/numbered-2025-26.md`. Check who requested the advice before addressing reliance.
6. **ABA Model Rules and comments** — interpretive only, and only where Rhode Island is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `series-review.md` | Opinion coverage and December 16 checks. | Start here to identify the issuer, latest additions and exclusions. |
| `competence-order.md` | June 17, 2026 order and interim AI guidelines. | Always with Rule 1.1 and for technology questions. |
| `numbered-2025-26.md` | 29 numbered Panel opinions, dates and official PDF links. | Every opinion search, including topics in the December 10 subject index. |
| `rpc.md` | Article V, Rules of Professional Conduct, full text with commentary. | Always when a rule is implicated. |
| `admission-discipline.md` | Article II (admission, including pro hac vice and in-house counsel under Rule 9) and Article IV (registration, trust account overdraft notification, MCLE), full text. | Admission, pro hac vice, registration, MCLE questions. |
| `disciplinary-procedure.md` | Article III and the Disciplinary Board's Rules of Procedure, full text. | Complaints, Disciplinary Counsel, the Disciplinary Board, discipline, reciprocal discipline, reinstatement. |
| `opinions-index.md` | Table of the General Informational Opinions; the court's Subject Index of Opinions (numbers by topic, no text); the Rules of the Ethics Advisory Panel. | First, to see whether Panel opinions exist on a topic. |
| `opinions-full.md` | Full text of General Informational Opinions Nos. 1 to 4 and 6 to 9. | When one of those eight is on point. |""",
    opinions_step="""1. Check the table of General Informational Opinions in `opinions-index.md`; if one is on point, read it in `opinions-full.md`. The older ones quote rules as they stood when issued (General Informational Opinion No. 6, for example, quotes a withdrawal rule numbered 1.17); compare the current text in `rpc.md`.
2. Search `numbered-2025-26.md` as well as the Subject Index in `opinions-index.md`. The updated index lists 2026-13 and 2026-14 under CLIENT FILE/PROPERTY. Read each applicable opinion in full and cite its printed issue date.
3. Use `series-review.md` to check coverage and reliance. Retrieve earlier numbered opinions from the court before stating their date or holding.""",
    committee_short='the Rhode Island Supreme Court Ethics Advisory Panel',
    report_rule='Rule 8.3',
    citations="""- **Rules of Professional Conduct:** the Supreme Court Rules refer to them as `Article V, Rule 7.5`; short form `Rule 1.7(a)`.
- **Disciplinary procedure:** `Article III, Rule 6(b) of the Supreme Court Rules`.
- **Admission and registration:** `Article II, Rule 9`; `Article IV, Rule 3`.
- **Ethics opinions:** the court's index cites Panel opinions by number, for example `2024-01`, and general opinions as `Gen. Info. Op. 1 (1990)`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.19** (Required bookkeeping records) is a Rhode Island rule; its commentary notes that it "appeared as Rule 1.16 in the prior version" of the rules. Read it with **Rule 1.15**, which contains the IOLTA provisions.
- **Rule 2.2** is marked "Deleted".
- **Rule 5.3** is followed by "GUIDELINES" on the use of legal assistants.
- **Rules 9.1 and 9.2** establish the Ethics Advisory Panel and say where inquiries go.
- **Advertising and solicitation.** Read Rules 7.1 to 7.5 as Rhode Island prints them; the court's subject index has an entry "Rule 7.2 - Notice to Disciplinary Counsel".
- **Rule 8.3** is "Reporting professional misconduct"; read its exact triggers.
- **Material after Rule 9.2.** The Article V document ends with further material, including a client's statement of rights and responsibilities.
- **Discipline structure (Article III).** Rule 4 the Disciplinary Board; Rule 5 Disciplinary Counsel; Rule 6 procedure; Rule 12 attorneys convicted of crimes; Rule 13 consent to disbarment; Rule 14 reciprocal discipline; Rule 15 disbarred or suspended attorneys; Rule 16 reinstatement; Rule 21 confidentiality.
- **Admission (Article II).** Rule 2 temporary attorney admission; Rule 9 nonresident attorneys, in-house counsel and senior law students, including pro hac vice admissions.
- **Article IV.** Rule 1 periodic registration; Rule 2 trust account overdraft notification; Rule 3 mandatory continuing legal education.""",
    currency='Article V: "Revised October 2023". Article III: "Revised November 2023". Disciplinary Board rules: "Revised October 2023". Article II: "Revised January 6, 2026". Article IV: "Revised March 11, 2026" and "Revised March 16, 2026". Panel rules: "Revised June 2024". Subject index: "Revised December 10, 2026". Base retrieved 2026-12-09. Rule 1.1 order and numbered opinions through December 10 retrieved 2026-12-16.',
)

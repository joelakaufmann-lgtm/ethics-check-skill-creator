"""Data for example-skills/ethics-check-pa/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Pennsylvania',
    xx='pa',
    desc='Pennsylvania legal-ethics analyst. Applies, in order: the Pennsylvania Rules of Professional Conduct (Pa.R.P.C., 204 Pa. Code Chapter 81, with the IOLTA rules), the Pennsylvania Rules of Disciplinary Enforcement (Pa.R.D.E., Chapter 83), the Pennsylvania Bar Admission Rules (Pa.B.A.R., Chapter 71) and the CLE rules (Chapter 82), all from the Pennsylvania Code dated October 3, 2026. Chapter 83 has gaps. Check No. 266. Bar association ethics opinions are not bundled; the skill points to them. Does not treat ABA Model Rules as primary Pennsylvania authority. TRIGGERS: Pennsylvania ethics, Pa.R.P.C., Pa.R.D.E., Disciplinary Board, Office of Disciplinary Counsel, Rule 1.5, 1.6, 1.7, 1.9, 1.10, 1.15 IOLTA, 1.18, 1.19 lobbyist, 3.3, 3.10 subpoena to lawyer, 4.2, 5.5, 5.8, 7.3, 8.3, 8.4, Rule 217 formerly admitted attorney, Rule 219 annual registration, confidentiality, conflict of interest, trust account, fee agreement, advertising, pro hac vice, reciprocal discipline, reinstatement.',
    grounding='the Pennsylvania Rules of Professional Conduct, the Pennsylvania Rules of Disciplinary Enforcement, the Pennsylvania Bar Admission Rules and the Pennsylvania Rules for Continuing Legal Education',
    status="**Materials status.** Archived copies of 204 Pa. Code Chapter 81 (Rules of Professional Conduct with comments, and the IOLTA rules), Chapter 83 (Rules of Disciplinary Enforcement), Chapter 71 (Bar Admission Rules) and Chapter 82 (CLE). **Chapter 83 gap.** Read the separate Rule 222 and check amendments to Rules 102, 201 and 219 in No. 266. **Historical advice:** the 1917 Attorney General’s letter on a state lawyer defending a prosecution. **Index only:** PBA 2020-300, Joint Formal Opinion 2024-200 and four Philadelphia municipal sources. **Not on file:** bar and municipal opinion texts, the Disciplinary Board Rules and Procedures (204 Pa. Code Chapters 85 to 93), statutes, and case law.",
    hierarchy="""1. **Supreme Court of Pennsylvania** decisions in disciplinary matters and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Pennsylvania Rules of Professional Conduct (Pa.R.P.C.).** Full text with comments: `references/rpc.md`.
3. **Pennsylvania Rules of Disciplinary Enforcement (Pa.R.D.E.).** Use `references/disciplinary-procedure.md` with `references/court-orders.md`. The Disciplinary Board's own rules are not on file.
4. **Pennsylvania Bar Admission Rules (Pa.B.A.R.) and Rules for Continuing Legal Education (Pa.R.C.L.E.).** Full text: `references/admission-discipline.md`.
5. **Bar ethics opinions.** See `references/opinions-index.md` for PBA 2020-300 and Joint Formal Opinion 2024-200. Treat this guidance as advisory.
6. **ABA Model Rules and comments** — interpretive only, and only where Pennsylvania is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | 204 Pa. Code Chapter 81: Rules of Professional Conduct with comments; IOLTA rules and related regulations. | Always when a rule is implicated. |
| `admission-discipline.md` | Chapter 71 (Bar Admission Rules) and Chapter 82 (CLE). | Admission, reciprocity, pro hac vice (Pa.B.A.R. 301), in-house counsel license, CLE. |
| `disciplinary-procedure.md` | Chapter 83, Rules of Disciplinary Enforcement. | Complaints, discipline types, procedure, convictions, reciprocal discipline, formerly admitted attorneys, reinstatement, annual registration, client security fund. |
| `court-orders.md` | Five Supreme Court orders and Pa.R.D.E. 222. | Judicial service, registration, emeritus, client security, RPC 5.5 and 1.15. |
| `opinions-index.md` | PBA 2020-300, Joint Formal Opinion 2024-200 and four city opinions. | Remote work, AI and Philadelphia lawyers in government. |
| `opinions-full.md` | 1917 Attorney General’s letter. | Historical public employment conflict only. |""",
    opinions_step="""For public employment and private defense, read `opinions-full.md` only for historical context. Apply current Rules 1.7 and 1.11 and verify agency restrictions. Use `opinions-index.md` to locate PBA 2020-300 on remote work and the Pennsylvania and Philadelphia bar committees’ Joint Formal Opinion 2024-200 on generative AI. Verify current rules and later guidance before relying on either advisory opinion. For municipal practice, check the separate city links and identify the requester, role and facts before considering any reliance under city law. If the text cannot be obtained, identify the gap and avoid attributing a holding to the committee.""",
    committee_short='the Pennsylvania and Philadelphia bar association ethics committees',
    report_rule='Pa.R.P.C. 8.3',
    citations="""- **Rules:** `Pa.R.P.C. 1.7(a)`; Pennsylvania Code form `204 Pa. Code § 81.4, Rule 1.7`.
- **Disciplinary enforcement:** `Pa.R.D.E. 217`.
- **Admission:** `Pa.B.A.R. 301`.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Rule 1.15** is long and detailed in Pennsylvania (definitions, IOLTA accounts, records); the IOLTA rules in Subchapter B of Chapter 81 follow the conduct rules in `rpc.md`.
- **Rule 1.19 (Lawyers Acting as Lobbyists)**, **Rule 3.10 (Issuance of Subpoenas to Lawyers)** and **Rule 5.8 (Dealing in Investment Products)** are Pennsylvania rules to check before assuming Model Rule coverage.
- **Rule 1.6** has mandatory and permissive disclosure paragraphs; read (b) and (c) separately.
- **Rule 7.7** is reserved.
- **Pa.R.D.E. 203 and 204** set grounds and types of discipline; **208** is procedure; **214** convictions; **216** reciprocal discipline; **217** duties of formerly admitted attorneys; **218** reinstatement; **219** annual registration and administrative suspension; **402** confidentiality of disciplinary information.
- **Emeritus practice.** In Chapter 83, use the second Rule 403 heading for eligibility, scope and renewal. The first records a 1980 reservation. Check the 2023 amendment and later orders before confirming status.
- **Admission.** Pa.B.A.R. 204 (reciprocity), 206 (score transfer), 301 (pro hac vice), 302 (limited in-house corporate counsel license).
- **Source notes.** Each section ends with the Pennsylvania Code's "Source" note giving its amendment history; use it to date a provision.""",
    currency='All four chapters: Pennsylvania Code as posted December 9, 2026, stated by the site to reflect changes effective through 56 Pa.B. 6640 (October 3, 2026). The Chapter 83 capture omits Rule 222. One historical public advisory, February 20, 1917, verified December 17, 2026. Bar and municipal guidance remains external.',
)

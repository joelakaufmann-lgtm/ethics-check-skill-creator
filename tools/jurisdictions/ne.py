"""Data for example-skills/ethics-check-ne/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Nebraska',
    xx='ne',
    desc='Nebraska legal-ethics analyst. Applies, in order: the Nebraska Rules of Professional Conduct with comments (Neb. Ct. R. of Prof. Cond. §§ 3-501.0 to 3-508.5, as posted by the Nebraska Judicial Branch on December 9, 2026), the Discipline Procedures for Lawyers (§§ 3-301 to 3-328), the admission, trust fund, unauthorized practice and in-house counsel rules (Chapter 3, Articles 1, 9, 10, 12), and 267 Nebraska Ethics Advisory Opinions for Lawyers (1968 to 2026) in full text. Does not treat ABA Model Rules as primary Nebraska authority. TRIGGERS: Nebraska ethics, Nebraska Rules of Professional Conduct, § 3-501.5 fees, § 3-501.6 confidentiality, § 3-501.7, § 3-501.9, § 3-501.10 screening, § 3-501.15 safekeeping property, § 3-503.3, § 3-504.2, § 3-505.5, § 3-507.1, § 3-508.3, § 3-508.4, Counsel for Discipline, Committee on Inquiry, Disciplinary Review Board, Lawyers\' Advisory Committee, ethics advisory opinion, trust account, pro hac vice, in-house counsel, conflict of interest.',
    grounding='the Nebraska Rules of Professional Conduct (Neb. Ct. R. of Prof. Cond. §§ 3-501.0 to 3-508.5) and the other Nebraska Supreme Court rules on file',
    status="**Materials status.** On file in full, as posted by the Nebraska Judicial Branch on December 9, 2026: Chapter 3, Article 5 (Rules of Professional Conduct, with comments), Article 3 (Discipline Procedures for Lawyers), Article 1 (admission), Article 9 (trust fund requirements), Article 10 (unauthorized practice of law) and Article 12 (in-house counsel). Ethics advisory opinions: 290 list rows indexed, 267 in full text; 18 are scanned PDFs without a text layer and 5 have no file on the list page. **Not on file:** Articles 2, 4, 6, 7, 8 and 11 of Chapter 3, statutes, and case law.",
    hierarchy="""1. **Nebraska Supreme Court** decisions in disciplinary cases and other decisions interpreting the rules. None are bundled; verify before citing.
2. **Nebraska Rules of Professional Conduct** (Chapter 3, Article 5). Full text with comments: `references/rpc.md`.
3. **Discipline Procedures for Lawyers** (Chapter 3, Article 3): `references/disciplinary-procedure.md`.
4. **Admission, trust fund, unauthorized practice and in-house counsel rules** (Articles 1, 9, 10, 12): `references/admission-discipline.md`.
5. **Nebraska Ethics Advisory Opinions for Lawyers** (Lawyers' Advisory Committee; see § 3-305). Advisory only. Index: `references/opinions-index.md`; full text: `references/opinions-full.md`. The publisher warns that opinions before the September 1, 2005 revision "have not necessarily been revised to fit the current Rules".
6. **ABA Model Rules and comments** — interpretive only, and only where Nebraska is silent or ambiguous.
7. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rules of Professional Conduct: revisor's note, preamble, scope, 57 sections with comments. | Always when a rule is implicated. |
| `admission-discipline.md` | Article 1 (admission, pro hac vice § 3-122), Article 9 (trust accounts), Article 10 (unauthorized practice of law), Article 12 (in-house counsel). | Admission, pro hac vice, trust account, unauthorized practice and in-house registration questions. |
| `disciplinary-procedure.md` | Article 3: grounds and types of discipline, Advisory Committee, Disciplinary Review Board, Committee on Inquiry, Counsel for Discipline, procedure, reciprocal discipline. | Grievances, discipline procedure, suspension, reciprocal discipline. |
| `opinions-index.md` | 290 rows: opinion number, year, whether text is on file, question presented, file link. | To find candidate opinions. |
| `opinions-full.md` | Full text of 267 opinions. | After the index identifies an opinion; read it in full before citing. |""",
    opinions_step="""Search `opinions-index.md` for candidate opinions, then read each one in full in `opinions-full.md` (section `## Opinion NN-N`) before citing it. Check the year: the publisher warns that opinions issued before the Rules of Professional Conduct were revised effective September 1, 2005 "have not necessarily been revised to fit the current Rules", so test any older opinion against the current rule text. The site gives no withdrawn or superseded status; do not assume an opinion is current. Where the index says the text is not on file, give the file link and say the opinion must be read at the source. Never state an opinion's holding from memory.""",
    committee_short="the Lawyers' Advisory Committee (§ 3-305)",
    report_rule='§ 3-508.3',
    citations="""- **Rules:** as the court prints them: `Neb. Ct. R. of Prof. Cond. § 3-501.7(a)`. The text's own cross-references use the original numbering ("Rule 1.7"); the revisor's note explains the mapping (Rule 1.0 is § 3-501.0, Rule 8.5 is § 3-508.5).
- **Discipline rules:** `Neb. Ct. R. § 3-310`.
- **Admission and other Chapter 3 rules:** `Neb. Ct. R. § 3-122`.
- **Ethics opinions:** `Nebraska Ethics Advisory Opinion for Lawyers No. 25-01`, with the year.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Numbering.** Sections run § 3-501.0 (Terminology) to § 3-508.5. Keep the § 3-50x.x form in citations; the revisor's note at the top of `rpc.md` explains how it maps to the original rule numbers.
- **Screening and support persons.** The definition of "Screened" in § 3-501.0(k) speaks of "a lawyer or support person"; read § 3-501.10 with it before saying whether a screen cures an imputed conflict.
- **Advertising.** § 3-507.1 was amended March 25, 2020 and § 3-507.5 is marked "[Reserved.]" (deleted March 25, 2020).
- **Trust accounts.** § 3-501.15 (safekeeping property) is read together with Article 9, §§ 3-901 to 3-907 (interest-bearing trust accounts, overdraft notification, certification, audit).
- **§ 3-508.3 (Reporting professional misconduct).** Paragraph (c) covers information protected by Rule 1.6 and information gained while participating in an approved lawyers assistance program.
- **Discipline structure.** § 3-303 grounds for discipline; § 3-304 types of discipline; § 3-306 Disciplinary Review Board; § 3-307 District Committee on Inquiry; § 3-308 Counsel for Discipline; §§ 3-309 and 3-310 procedure; § 3-311 disability inactive status; § 3-312 temporary suspension; § 3-316 notification requirements by disbarred or suspended members; § 3-321 reciprocal discipline.
- **Advisory opinions.** § 3-305 creates the Advisory Committee and its power to render an advisory opinion regarding anticipatory conduct.
- **Admission.** § 3-119 admission by motion; § 3-120 conditional admission; § 3-122 pro hac vice admission. In-house counsel registration is §§ 3-1201 to 3-1204.
- **Unauthorized practice.** Article 10 begins with a general definition (§ 3-1001) and a general prohibition (§ 3-1003) with exceptions (§ 3-1004).""",
    currency='Rule text: as posted by the Nebraska Judicial Branch on December 9, 2026; no edition date is printed, and the latest amendment date printed in Article 5 is March 25, 2020. Opinions: the list as posted December 9, 2026, newest opinion 26-02.',
)

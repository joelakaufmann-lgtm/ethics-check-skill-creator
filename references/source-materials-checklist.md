# Source Materials Checklist

Before building an `ethics-check-<state>` skill, confirm the user can supply each of these five categories. All five should come from the jurisdiction's official publications — not law-firm write-ups, study aids, or Wikipedia.

## The five always-needed categories

### 1. Rules of Professional Conduct (RPC)

The state's operative body of lawyer-discipline rules.

- Most states have adopted the ABA Model Rules with local amendments.
- **California** uses its own Rules of Professional Conduct (renumbered 2018 to align partially with ABA numbering, but with significant substantive divergence) plus the **State Bar Act** (Cal. Bus. & Prof. Code §§ 6000 et seq.).
- **New York** uses the Rules of Professional Conduct codified at 22 NYCRR Part 1200.
- **Texas** uses the Texas Disciplinary Rules of Professional Conduct (TDRPC), published as part of the State Bar Rules.
- **D.C.** uses the D.C. Rules of Professional Conduct.
- Output file: `references/rpc.md`

### 2. Supreme Court / Bar admissions, discipline, and trust account rules

Usually published separately from the RPC.

- **Nevada**: Nevada Supreme Court Rules Part III (SCR 39–119, 49, 49.1, 49.2, 42, 73, 78.5, 79, etc.).
- **California**: California Rules of Court Title 9 (Rules on Law Practice, Attorneys, and Judges) + State Bar Rules + State Bar Act.
- **Utah**: Utah Supreme Court Rules of Professional Practice (Rules 14-100 et seq.), including Rule 14-111 (IOLTA).
- **Arizona**: Arizona Supreme Court Rule 31 et seq., Rule 41 (duties), Rule 43 (trust account), Rule 48 (admissions).
- **Texas**: Texas Rules of Disciplinary Procedure + Texas State Bar Rules.
- **Florida**: Rules Regulating the Florida Bar (Chapters 1–5) — RPC is Chapter 4.
- **New York**: 22 NYCRR Parts 1200 (RPC), 1240 (discipline), 1210 (IOLA), 1500 (CLE); Judiciary Law articles.
- Output file: `references/admission-discipline.md`

### 3. Disciplinary Rules of Procedure

The procedural rules governing bar complaints, grievance panels, disciplinary boards, and appeals.

- Often a standalone document; sometimes integrated into the court rules.
- **California**: State Bar Court Rules of Procedure.
- **Nevada**: Disciplinary Rules of Procedure (Amended 11/2/2023) + Standing Committee Rules of Procedure (2021).
- **Texas**: Texas Rules of Disciplinary Procedure.
- **Florida**: Rule Regulating the Florida Bar Chapter 3 (Rules of Discipline).
- Output file: `references/disciplinary-procedure.md`

### 4. State bar Formal Ethics Opinions

Advisory opinions issued by the state bar's ethics committee. Usually numbered, usually with year.

- **Nevada**: State Bar of Nevada Standing Committee on Ethics and Professional Responsibility, Formal Opinions 1–61 (1986–2025) plus pre-1986 compilation.
- **California**: State Bar of California Standing Committee on Professional Responsibility and Conduct (COPRAC), Formal Opinion numbers; plus local bar opinions (LACBA, BASF, SDCBA).
- **Utah**: Utah State Bar Ethics Advisory Opinion Committee opinions.
- **Arizona**: Arizona State Bar Committee on the Rules of Professional Conduct Ethics Opinions.
- **Texas**: Professional Ethics Committee for the State Bar of Texas opinions (Op. 1–700+).
- **Florida**: The Florida Bar Ethics Opinions (usually cited "Op. 73-1", "Op. 21-1", etc.).
- Output files: `references/opinions-index.md` and `references/opinions-full.md`

### 5. Controlling case law summary (optional but preferred)

Not always packaged in the bundle, but include a short list of the jurisdiction's leading cases on the key topics (confidentiality, conflicts, trust accounts, disqualification, UPL). If the user can't provide cases, instruct the generated skill to hand off to `research-assistant` (Lexis+) whenever a case-law answer is needed.

- This is usually embedded in SKILL.md rather than its own reference file.

## Canonical public sources (for user self-collection)

If the user does not have a bundle, point them to:

| Category | Default source |
|---|---|
| State RPC | State supreme court website or state bar website |
| Admissions/discipline rules | State supreme court website |
| Disciplinary procedure | State supreme court or state bar discipline section |
| Ethics opinions | State bar ethics committee page (look for "Ethics Opinions" or "Advisory Opinions") |
| Case law | Lexis+, Westlaw, or the state's court opinion search |

### Source used for each jurisdiction's conduct rules in `example-skills/` (December 10, 2026)

The address is the one stated in the header of each skill's bundled rules file. It is where the text was taken from (or, for Kentucky, Missouri, New Jersey and Tennessee, the official address of text that was read through the Descrybe research connector and is unconfirmed). Sources for discipline rules, admission rules and opinions are in each skill's `BUILD-NOTES.md`. Check the address still works and read the site's robots file and terms before using it.

| Jurisdiction | Status | Conduct-rules source |
|---|---|---|
| Alabama | Partial | https://judicial.alabama.gov/library/RulesBarConduct |
| Alaska | Partial | https://courts.alaska.gov/rules/index.htm |
| American Samoa | Partial | https://asbar.org/court-rule/high-court-rules/ |
| Arizona | Partial | https://tools.azbar.org/RulesofProfessionalConduct/ViewRule.aspx?id= |
| Arkansas | Partial | https://opinions.arcourts.gov/ark/cr/en/nav_date.do |
| California | Partial | See `example-skills/ethics-check-ca/BUILD-NOTES.md` |
| Colorado | Partial | https://content.leg.colorado.gov/sites/default/files/images/olls/crs2023-court-rules.pdf |
| Connecticut | Partial | https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf |
| Delaware | Partial | https://courts.delaware.gov/forms/download.aspx?id=160568 |
| District of Columbia | Partial | https://www.dcbar.org/terms-conditions |
| Florida | Partial | https://www-media.floridabar.org/uploads/2026/11/2027_04-OCT-Chapter-4-RRTFB.pdf |
| Georgia | Partial | https://www.gabar.org/handbook/ |
| Guam | Partial | https://guamcourts.gov/sites/default/files/Guam_Rules_of_Professional_Conduct.pdf |
| Hawaii | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Idaho | Complete | https://isb.idaho.gov/wp-content/uploads/IRPC-acc.pdf |
| Illinois | Partial | https://www.illinoiscourts.gov/rules/supreme-court-rules |
| Indiana | Partial | https://rules.incourts.gov/Content/prof-conduct/default.htm |
| Iowa | Partial | https://www.legis.iowa.gov/law/courtRules/courtRulesListings |
| Kansas | Partial | https://www.kscourts.gov/KSCourts/media/KsCourts/Rules/2026-RuleBook.pdf |
| Kentucky | Partial | https://govt.westlaw.com/kyrules/Index |
| Louisiana | Partial | https://www.ladb.org/docs/Publication/ROPC/ROPC.pdf |
| Maine | Complete | https://www.courts.maine.gov/rules/text/mr_prof_conduct_plus_2023-09-28.pdf |
| Maryland | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Massachusetts | Partial | https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-307-rules-of-professional-conduct |
| Michigan | Partial | https://www.courts.michigan.gov/siteassets/rules-instructions-administrative-orders/rules-of-professional-conduct/michigan-rules-of-professional-conduct.pdf |
| Minnesota | Complete | https://www.revisor.mn.gov/court_rules/rule/prcond-toh/ |
| Mississippi | Partial | https://courts.ms.gov/research/rules/rules.php |
| Missouri | Partial | https://www.courts.mo.gov/page.jsp?id=46 |
| Montana | Partial | https://courts.mt.gov/external/rules/mtr_prof_cond.pdf |
| Nebraska | Complete | https://nebraskajudicial.gov/supreme-court-rules/chapter-3-attorneys-and-practice-law/article-5-nebraska-rules-professional-conduct |
| Nevada | Complete | See `example-skills/ethics-check-nv/BUILD-NOTES.md` |
| New Hampshire | Partial | https://www.courts.nh.gov/new-hampshire-rules-professional-conduct |
| New Jersey | Partial | https://www.njcourts.gov/attorneys/rules-of-court |
| New Mexico | Partial | https://nmonesource.com/nmos/nmra/en/item/5699/index.do |
| New York | Partial | See `example-skills/ethics-check-ny/BUILD-NOTES.md` |
| North Carolina | Partial | https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/rules-of-professional-conduct/ |
| North Dakota | Partial | https://www.ndcourts.gov/legal-resources/rules/ndrprofconduct |
| Northern Mariana Islands | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Ohio | Complete | https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/ProfConduct/profConductRules.pdf |
| Oklahoma | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Oregon | Partial | https://www.osbar.org/_docs/rulesregs/orpc.pdf |
| Pennsylvania | Partial | https://www.pacodeandbulletin.gov/Display/pacode?file=/secure/pacode/data/204/chapter81/chap81toc.html&d=reduce |
| Puerto Rico | Partial | https://poderjudicial.pr/Documentos/Supremo/Reglas/Reglas-Conducta-Profesional-Puerto-Rico.pdf |
| Rhode Island | Partial | https://www.courts.ri.gov/Courts/SupremeCourt/Documents/Supreme-Rules-Article5.pdf |
| South Carolina | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| South Dakota | Partial | https://sdlegislature.gov/Statutes/16-18-A |
| Tennessee | Partial | https://www.tncourts.gov/courts/supreme-court/rules/supreme-court-rules/rule-8-rules-professional-conduct |
| Texas | Complete | https://www.txcourts.gov/media/1459244/texas-disciplinary-rules-of-professional-conduct-pdf.pdf |
| U.S. Virgin Islands | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Utah | Partial | https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter=03 |
| Vermont | Stub | Not built; see `example-skills/DOWNLOADS-NEEDED.md` |
| Virginia | Partial | https://www.vsb.org/common/Uploaded%20files/docs/rules-rpc-complete.pdf |
| Washington | Complete | https://www.courts.wa.gov/court_rules/ |
| West Virginia | Partial | https://www.courtswv.gov/legal-community/court-rules/west-virginia-rules-professional-conduct |
| Wisconsin | Partial | https://www.wicourts.gov/supreme/sc_rules.jsp |
| Wyoming | Partial | https://www.wyocourts.gov/app/uploads/2026/06/WY-Rules-Prof-Conduct-Eff.-9-21-26.pdf |

Do not instruct the user to use secondary sources (treatises, CLE outlines, Wikipedia) as source text. Those can inform the topical index, but the rule and opinion text must come from the official publication.

## Pre-run confirmation

Before extraction, confirm with the user:

1. Which of the five categories is present?
2. For any missing category, proceed with a gap or pause?
3. Are there state-specific supplemental materials (e.g., California's State Bar Act; New York's Judiciary Law §§ 474, 478, 484; Texas's Government Code Chapter 81) that should be included?
4. Have any rules been recently amended? Use the most current version.

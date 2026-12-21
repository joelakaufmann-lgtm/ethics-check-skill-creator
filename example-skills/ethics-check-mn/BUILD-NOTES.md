# ethics-check-mn — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_mn.py`, `tools/jurisdictions/mn.py`). **Status: Complete.** Conduct rules, disciplinary procedure rules, admission rules and the Board's opinions are all on file from one official publisher.

## Sources

All from the Minnesota Office of the Revisor of Statutes, Minnesota Court Rules, Professional Rules, https://www.revisor.mn.gov/court_rules/pr/ , retrieved 2026-12-09. Edition lines are quoted from each set's table of headnotes.

| Reference file | Rule set and address | Edition line | Contents |
|---|---|---|---|
| `references/rpc.md` | Minnesota Rules of Professional Conduct, https://www.revisor.mn.gov/court_rules/rule/prcond-toh/ | "With amendments effective through July 1, 2026" | 59 rule headings (1.0 to 8.5; 2.2 deleted, 7.4 and 7.5 repealed), Preamble and Scope, comments, Appendix 1 |
| `references/disciplinary-procedure.md` | Rules on Lawyers Professional Responsibility, .../rule/prrule-toh/ | "With amendments effective through July 14, 2021" | 31 rules (1 to 30 and 6Z) |
| `references/admission-discipline.md` Part 1 | Rules for Admission to the Bar, .../rule/pradmi-toh/ | "With amendments effective through December 2, 2026" | 19 rules |
| Part 2 | Rules of the Supreme Court on Lawyer Registration, .../rule/prsupr-toh/ | "With amendments effective through May 1, 2026" | 25 rules |
| Part 3 | Rules of the Minnesota State Board of Continuing Legal Education, .../rule/prboar-toh/ | "With amendments effective through June 23, 2026" | 14 rules and 4 appendix or form pages |
| Part 4 | Rules of the Minnesota Client Security Board, .../rule/prclsb-toh/ | "With amendments effective through July 1, 2024" | 4 rules (35 numbered subrules) |
| `references/opinions-index.md`, `opinions-full.md` | Lawyers Professional Responsibility Board Opinions, .../rule/prlawy-toh/ | none printed | 26 opinions: 11 with text, 15 repealed (dates only) |

Method: each rule is its own page; 184 pages were downloaded one at a time with a pause, client name `Mozilla/5.0 (compatible; research-client)`. The builder takes the rule body from each page, converts markup to plain text one paragraph per block, joins a paragraph letter that the page sets in its own heading element to the paragraph it labels, and adds `##` markers. Nothing is reworded.

## Rights check (2026-12-09)

- The rules are court rules adopted by the Minnesota Supreme Court. The publisher is the Office of the Revisor of Statutes, an office of the Minnesota Legislature.
- The opinions are issued by the Lawyers Professional Responsibility Board, a Supreme Court board (README rule 4: issuer is a court body), and are published by the Revisor alongside the rules.
- `https://www.revisor.mn.gov/robots.txt` (read 2026-12-09) disallows `/alpha/`, `/beta/` and three search or status paths; it does not disallow `/court_rules/`.
- No copyright notice or terms of use were found on the court-rules pages read.

## Known gaps and cautions

1. Not on file: Supervised Practice Rules, Rules of the Minnesota State Board of Legal Certification, Professionalism Aspirations, Code of Judicial Conduct, Rules of Board on Judicial Standards, Minnesota Statutes, case law.
2. The court's own site, https://www.mncourts.gov/ , refused an automated check when the stub was written and was not used. The Revisor's text was **not compared** against Supreme Court rule orders. The Revisor's edition line for the conduct rules (July 1, 2026) is the only currency check.
3. The Rules on Lawyers Professional Responsibility show amendments only through July 14, 2021 at the Revisor. Whether later court orders exist that the Revisor has not yet incorporated was not checked.
4. Source oddities, kept as published: the heading of Rule 7.1 is printed "7.1" without the word "Rule"; the table of headnotes for the Board opinions links Opinion 15 to the page for Opinion 1 (the Opinion 15 page was fetched directly at `.../pr/subtype/lawy/id/15/`); Rule 5.7's heading ends with a period.
5. The `##` markers in `admission-discipline.md` carry a prefix naming the rule set, because four sets each start at Rule 1. The prefix is not part of the source.
6. The four continuing legal education appendix or form pages are included as published; the Revisor notes that forms there are for reference.
7. The lawyers' regulator site https://lprb.mncourts.gov/ was not used as a source; opinions there were not compared with the Revisor's copies.

## Verification

- Conduct rules: every rule number in the table of headnotes (59, counting 1.0) has a `## Rule` section. Lawyers Professional Responsibility: 31 pages, 31 sections. Admission 19, registration 25, CLE 14 plus 4 appendix pages, Client Security Board 4 pages with 35 subrule headings against 35 in the table.
- Opinions: 26 index rows, 26 sections in `opinions-full.md`; repeal dates come from each opinion page.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text by search.
- Not done: comparison with Supreme Court orders; reading every page by eye.

## December 20, 2026 source review

**Comparison.** [Board opinion register](https://lprb.mncourts.gov/lawyers-professional-responsibility-board-opinions/) — The Board lists 1, 8, 13, 17, 19, 20 and 22–26 outside the repeal group. The other 15 numbers are repeal records, including the entry labeled Option 15. Never count those records as operative texts.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 359 |
| Current clients | [Rule 1.7](references/rpc.md) · line 445 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 981 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Evidence Rule 502](https://www.revisor.mn.gov/court_rules/ev/id/502/pdf/) — For accidental production, establish privilege first. Apply Rule 502 to waiver and Civil Rule 26.02(f)(2) to what follows notice.

Reprocessed 194 Revisor pages. The conduct extract includes 59 rules. The specialist certification source groups numbered subsections under four main sections. The Board table includes 15 repeal entries among 26 numbers.

[December 20 comparison and supplementary sources](references/source-review.md) · Document prevention, detection, notice and corrective steps. Distinguish the reach of an agreement between parties from the effect of a court order. Check current Board status before using an opinion.

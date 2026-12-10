# ethics-check-la — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_la.py`, `tools/jurisdictions/la.py`). **Status: Partial.** Conduct rules and the Bar Association's 22 public ethics opinions are on file. Disciplinary procedure (Supreme Court Rule XIX) is not on file. Of the admission rule (Rule XVII) only Section 13, pro hac vice, is on file.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Louisiana Attorney Disciplinary Board, "Louisiana Rules of Professional Conduct, With amendments through May 10, 2023", https://www.ladb.org/docs/Publication/ROPC/ROPC.pdf | 62 rule headings, Rule 1.0 through Rule 8.5 (Rule 2.2 marked deleted, Rule 7.3 marked reserved); rules only, no comments |
| `references/admission-discipline.md` | Louisiana Attorney Disciplinary Board, "Pro Hac Vice - Rule", https://www.ladb.org/docs/Publication/PHV-Rule-07012015.pdf | Supreme Court Rule XVII, Section 13 only (5 pages) |
| `references/disciplinary-procedure.md` | none | Status note with official addresses |
| `references/opinions-index.md`, `references/opinions-full.md` | Louisiana State Bar Association, https://www.lsba.org/Members/EthicsAdvisory.aspx and the 22 PDF files it links under https://www.lsba.org/documents/Ethics/ | 22 public opinions, 05-LSBA-RPCC-001 (4/4/2005) through 21-LSBA-RPCC-22 (08/25/2021) |

Method: direct download with `curl` and a generic client name, one request at a time; embedded PDF text via `pdftotext -layout`; page numbers and the rules PDF's per-page footer removed; `##` markers added. No research connector was used for Louisiana.

## Rights check (2026-12-09)

- **Rules.** Rules of the Supreme Court of Louisiana, published by the Louisiana Attorney Disciplinary Board. The Board's site has no robots file and no terms of use were found.
- **Opinions.** The Bar Association's site has no robots file. No terms-of-use page was found; the Disclaimers page (https://www.lsba.org/NewsAndPublications/Disclaimers.aspx) disclaims accuracy and liability and does not restrict reuse. The opinions page says public opinions "may be cited" and that the Committee's opinions are not binding. Nothing read restricts reuse, so the 22 public opinions are bundled under rule 4 of the build procedure. The Association is the author; if it objects, replace the full text with the index.

## Known gaps and cautions

1. **Rule XIX (disciplinary procedure) and its appendices are not on file.** The Supreme Court's site (https://www.lasc.org/Supreme_Court_Rules?p=RuleXIX) returns a script-only page to a direct download; no other official copy was found. The site map lists no static copy. Needs a browser save.
2. **Rule XVII (admission) is not on file except Section 13.** Same reason (https://www.lasc.org/Supreme_Court_Rules?p=RuleXVII).
3. **Currency of the conduct rules not confirmed.** The edition is dated May 10, 2023 and the PDF was created May 24, 2023. The Court's news pages, which list rule orders, are script-only and could not be read. The site map shows a later-looking notice titled "CALL FOR COMMENTS - Proposed Louisiana Rule of Professional Conduct 1.5"; whether any amendment followed is unknown.
4. **Section 13 copy is old.** The file name carries 07012015 and the PDF was created in June 2015.
5. The Bar Association's list repeats the rules line inside the title for opinion 07-LSBA-RPCC-013 and prints "Rules 1.4, 1.5, 1.6 and, and 1.15" for 12-LSBA-RPCC-019; both are copied as listed. The list numbers the newest opinion "21-LSBA-RPCC-22" while the opinion itself is headed "Public Opinion 21-RPCC-22".
6. The list gives no rules line for the two newest opinions and no withdrawn or superseded status for any opinion.
7. Not on file: other Supreme Court rules, Louisiana Revised Statutes, case law, private ethics opinions.

## Verification

- All 62 rule numbers in the PDF's table of contents were matched, in order, to a heading in the text.
- 22 items on the Association's list, 22 PDFs downloaded, 22 sections in `opinions-full.md`, 22 index rows; every PDF yielded text.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- `tools/verify.py` and the skill packager were run.
- Not done: comparison of the rules against the Supreme Court's own pages or rule orders.

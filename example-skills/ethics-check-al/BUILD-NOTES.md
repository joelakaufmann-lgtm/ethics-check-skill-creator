# ethics-check-al — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_al.py`, `tools/jurisdictions/al.py`). **Status: Partial.** Conduct rules, disciplinary procedure rules and admission rules are on file in full. Formal opinions are indexed by number and title only; no opinion text is bundled.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Alabama Judicial System, Supreme Court and State Law Library, "Alabama Rules of Professional Conduct", https://judicial.alabama.gov/library/RulesBarConduct | 59 PDFs: preamble (with scope and terminology), 57 rule documents (Rule 1.1 to Rule 8.5; Rule 7.7 printed as rescinded), IOLTA Foundation Disclosure Form; comments included |
| `references/disciplinary-procedure.md` | Same site, "Alabama Rules of Disciplinary Procedure", https://judicial.alabama.gov/library/RulesBarDisProc | 43 PDFs: preamble, 41 rule documents (Rule 1 to Rule 36; Rules 4.1, 5.1 and 8.1 printed as rescinded), Appendix A |
| `references/admission-discipline.md` | Same site, "Rules Governing Admission to the Alabama State Bar", https://judicial.alabama.gov/library/RulesBarAdmission | 12 PDFs: 9 rule documents (Rule I to Rule VIII, with VI(A) and VI(B)), two Rule VII application forms, fee schedule |
| `references/opinions-index.md` | Alabama State Bar, Office of General Counsel, "Opinions", https://www.alabar.org/office-of-general-counsel/formal-opinions/ (8 list pages) | 141 rows: number, title as listed, opinion page, PDF address |
| `references/opinions-full.md` | — | Status note only |

Method: each index page links one PDF per rule under https://judicial.alabama.gov/docs/library/rules/ . All 114 PDFs were downloaded one at a time with curl, and the embedded text extracted with `pdftotext -layout`. Each PDF's own title lines are kept. `##` markers were added from the index page's link labels. No page numbers or running headers were present to remove.

**Edition date.** The source prints none. Each rule carries its own bracketed amendment notes. The court's Rule Changes page (https://judicial.alabama.gov/rules/index) was read on the build date and compared with those notes:

- Conduct rules: the latest entry is the amendment to Rules 7.1, 7.2, 7.3 and 8.5 effective January 1, 2026 (dated 05/13/2025); the bundled text of those four rules shows it. The Rule 1.15 amendment effective February 15, 2025 is also shown.
- Disciplinary procedure: the latest entry is the amendment to Rule 1(a)(1) effective January 1, 2026; the bundled text shows it.
- Admission: the bundled text shows the amendments effective March 19, 2026 (Rule III.A.(5)) and 10-13-2026 (Rule VII). **It does not show the "Order amending Rule III and Rule IV ... effective January 1, 2027"** (dated 04/30/2026), which was not yet in force on the build date.

## Rights check (2026-12-09)

- **Rules.** Court rules published by the Alabama Judicial System; the site footer reads "Copyright © 2026 Alabama Judicial System". No terms of use page was found. https://judicial.alabama.gov/robots.txt returned 404 (no robots file). Court-adopted rules are bundled under hard rule 4.
- **Opinions.** The Alabama State Bar site footer reads "© 2026 Alabama State Bar, All Rights Reserved." Its robots file disallows only `/wp-admin/`. A privacy policy was found; no terms permitting reuse were found. Whether the State Bar counts as a state agency for hard rule 4 was not confirmed in this build. Result: the opinion text is not bundled; the index gives identifiers, titles as listed and links, as `ethics-check-fl` and `ethics-check-il` do.

## Known gaps and cautions

1. **No opinion text.** The index has no dates and no withdrawn, superseded or modified status, because the State Bar's list gives none (one title carries "(rev. 7/21/2017)").
2. **Duplicate opinion numbers.** Nine numbers appear twice in the State Bar's list with different titles (1990-08, 1991-05, 1993-09, 1993-22, 1994-07, 1994-08, 1994-09, 1994-10, 1994-11). They are copied as listed. Two rows (1989-31 and 1983-183) have no PDF link on the list page.
3. **Pending admission amendment** to Rule III and Rule IV effective January 1, 2027 is not in the text (see above).
4. Not on file: Alabama Standards for Imposing Lawyer Discipline (https://judicial.alabama.gov/library/RulesBarStd; one section reproduces American Bar Association standards), Rules for Mandatory Continuing Legal Education, Client Security Fund Rules, Rules of Specialization, the legal internship rule, Alabama Code provisions on attorneys, case law.
5. The conduct-rules index lists no Rule 1.17 or Rule 1.18. This is what the official page shows; it was not checked against a court order.
6. `pdftotext -layout` keeps the PDFs' indentation; a few lines break in odd places where the PDF itself does.

## Verification

- Every PDF linked from the three index pages was downloaded and is non-empty; for each rule document the rule number in the index label was matched to the heading inside the PDF (the build script asserts this).
- The opinion row count (141) equals the count stated on the State Bar's page.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Amendment notes were compared with the court's Rule Changes page (above).
- Not done: comparison of rule text against the individual amending orders; reading any opinion.

## December 16, 2026 source check

[Alabama State Bar Formal Opinion 2026-01](https://www.alabar.org/office-of-general-counsel/formal-opinions/artificial-intelligence-use-best-practices-under-existing-professional-conduct-rules/) — For AI-assisted work, document the inputs, the provider’s access and the lawyer who checked the output against primary sources. Test competence and confidentiality separately under Rules 1.1 and 1.6. Read the Bar’s opinion online because public redistribution permission remains unconfirmed.

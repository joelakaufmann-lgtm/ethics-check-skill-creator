# ethics-check-pa — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_pa.py`, `tools/jurisdictions/pa.py`). **Status: Partial.** Conduct, discipline, admission and CLE rules are on file in full. Two bar opinions indexed, no opinion texts.

## Sources

All from the Pennsylvania Code site, https://www.pacodeandbulletin.gov/, Title 204, one page per chapter, retrieved 2026-12-09. The site states it reflects changes effective through 56 Pa.B. 6640 (October 3, 2026).

| Reference file | Chapter | Sections |
|---|---|---|
| `references/rpc.md` | 81, Rules of Professional Conduct (Subchapter A) plus IOLTA rules and regulations (Subchapters B to D) | 94 |
| `references/disciplinary-procedure.md` | 83, Pennsylvania Rules of Disciplinary Enforcement | 56 |
| `references/admission-discipline.md` | 71, Bar Admission Rules (34) and 82, Continuing Legal Education (32) | 66 |

Method: the chapter page's HTML converted to plain text, one paragraph per block; section headings marked; the site's navigation and footer removed.

## Rights check (2026-12-09)

The site's footer states: "No part of the information on this site may be reproduced for profit or sold for profit." This library is non-commercial and its license prohibits commercial use, so the text is bundled. Anyone reusing this skill commercially would breach both that notice and the license. The site's robots file restricts only one named search crawler from the code pages.

## Known gaps and cautions

1. **No ethics opinion texts.** The December 16 review identified the PBA committee and its Philadelphia co-issuer on the AI opinion. Both indexed opinions require separate reuse clearance.
2. Not on file: Disciplinary Board Rules and Procedures (204 Pa. Code Chapters 85 to 93), statutes, case law.
3. Paragraph indentation from the Code is not preserved; rely on the subdivision letters and numbers.
4. Chapter 83 has two headings numbered Rule 403 in the source (one reserved, one "Emeritus Status"); both are kept.
5. The Pennsylvania Code can lag the Pennsylvania Bulletin. Check the Bulletin for amendments after October 3, 2026.

## Verification

- Section counts match the section-break markers in each source page (94, 56, 34, 32).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text, with the opinion issuers checked separately against the linked sources.
- Not done: comparison against the Code's PDF edition.

## December 16, 2026 source check

[Pennsylvania and Philadelphia Joint Formal Opinion 2024-200](https://www.padisciplinaryboard.org/attorney-news-june-2024) — The Disciplinary Board’s June 2024 bulletin links the two associations’ AI opinion and identifies it as advisory. Before filing, verify each citation against the original decision and apply Pennsylvania Rule 3.3. Obtain the full opinion from the publisher and check reuse terms.

## Opinion reuse review

[Pennsylvania Disciplinary Board attorney resources](https://www.padisciplinaryboard.org/for-attorneys/resources) — The Board and Office of Disciplinary Counsel decline case-specific ethics advice and direct lawyers to other resources, including the Pennsylvania Bar Association. Check the named issuer of a joint opinion such as 2024-200 and obtain publication terms from the participating associations. The Board’s case search covers a different collection.

## Authority and scope review

[Philadelphia Board of Ethics General Counsel 2015-504](https://www.phila.gov/ethicsboard/Advisory%20Opinions/GC.Op.2015-504.pdf) — The published municipal advice concerns a private attorney considering city board service. Identify contacts with the City, the lawyer’s clients and the forum before applying local law or statewide conflict rules. The municipal source is distinct from PBA guidance. Reprint authority remains unconfirmed.

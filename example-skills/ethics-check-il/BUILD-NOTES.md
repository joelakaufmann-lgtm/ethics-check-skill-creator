# ethics-check-il — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator`. **Status: Partial** (rules complete; opinion text not bundled).

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Illinois Supreme Court Rules, official compilation digitally signed by the Reporter of Decisions, "Current November 19, 2026" (linked from https://www.illinoiscourts.gov/rules/supreme-court-rules) | Embedded PDF text via `pdftotext -layout`; no OCR; page numbers removed | Article VIII, Illinois Rules of Professional Conduct of 2010, with comments and amendment histories; 59 rule headings marked |
| `references/admission-discipline.md` | Same | Same | Article VII, Parts A (admission), C (MCLE), D (Commission on Professionalism) |
| `references/disciplinary-procedure.md` | Same | Same | Article VII, Part B (registration and discipline) |
| `references/opinions-index.md` | Illinois State Bar Association, "Browse Ethics Opinions by Year", https://www.isba.org/ethics/years | Link list only | 389 opinion identifiers with official addresses; no titles, topics or text |
| `references/opinions-full.md` | — | — | Status note only |

## Why the opinions are not bundled

ISBA's Terms and Conditions (https://www.isba.org/terms) state that materials on its site are ISBA's copyrighted property, may not be reproduced or distributed without ISBA's express permission, and may not be used to create other publications or online services without its express written consent. Nothing beyond each opinion's identifier and address was taken.

## Not on file

ARDC Commission Rules (https://www.iardc.org/); ISBA opinion text; case law.

## Verification

1. Rules 1.6, 1.7, 1.15, 1.15A, 1.15B and 1.15C present with operative text.
2. `opinions-index.md` has 389 rows, matching the distinct opinion links on ISBA's by-year page.
3. Frontmatter parses; description 973 characters.
4. Authority hierarchy puts Illinois authority first; ABA material is interpretive only.
5. No unresolved placeholders.
6. Every Illinois-specific statement in `SKILL.md` was checked against the bundled rule text.

## Next steps

1. Ask ISBA for permission to bundle opinion text.
2. Add the ARDC Commission Rules from the ARDC's own publication.

## ARDC Commission Rules (checked 2026-12-09)

The Rules of the ARDC are published at https://www.iardc.org/Files/Rules_of_the_ARDC.pdf (linked from https://www.iardc.org/Home/Rules). The December 9 collection excluded them. The ARDC Website Terms of Use prohibit using any automatic or manual process to copy material on the site without prior written consent. The skill points to the official link. A permission request is drafted in `docs/permission-requests/ardc.md`.

## Advisory sources checked December 16, 2026

The [January 2026 Commission rules](https://iardc.org/Files/Rules_of_the_ARDC.pdf) distinguish telephone research assistance from published opinions. Review Rules 603–606 on the nature of a request, response, evidentiary limits and record handling. The program does not provide a public opinion archive. The skill retains publisher directions only.

## December 16, 2026 source check

[Illinois State Bar Association Opinion 26-01](https://www.isba.org/ethics/opinions/2601) — When co-counsel is removed from the Master Roll for MCLE noncompliance, verify the dates and reinstatement status. Evaluate client notice, continued work and Rule 8.3 reporting separately. ISBA’s terms restrict redistribution of the opinion.

## Opinion reuse review

[ISBA Opinion 89-04, July 1989](https://www.isba.org/ethics/opinions/8904) — The ISBA addresses a prosecutor’s communication with a represented defendant who initiated contact. Verify the opinion’s status and compare the historical provisions with current Rule 4.2. ISBA terms require express permission for redistribution, so use the existing 389-entry index and consult the full opinion at the source.

## Authority and scope review

[Illinois ARDC Rules 603–606](https://iardc.org/Files/Rules_of_the_ARDC.pdf) — Rule 604 distinguishes ethics inquiry research assistance from advisory opinions. Use hypothetical facts for an inquiry and check Rules 605–606 before assuming a record will exist or a response can be offered in discipline proceedings. The separate ISBA series still requires a permission check.

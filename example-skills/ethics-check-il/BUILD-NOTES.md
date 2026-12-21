# ethics-check-il — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator`. **Status: Complete by category.** One 2013 Cook County Board of Ethics opinion on volunteer legal services by a County employee. No ISBA texts.

A comparison of two historical approaches to the county board conflict. No permission to publish the association text.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Illinois Supreme Court Rules, official compilation digitally signed by the Reporter of Decisions, "Current December 16, 2026" (linked from https://www.illinoiscourts.gov/rules/supreme-court-rules) | Embedded PDF text via `pdftotext -layout`; no OCR; page numbers removed | Article VIII, Illinois Rules of Professional Conduct of 2010, with comments and amendment histories; 59 rule headings marked |
| `references/admission-discipline.md` | Same | Same | Article VII, Parts A (admission), C (MCLE), D (Commission on Professionalism) |
| `references/disciplinary-procedure.md` | Same | Same | Article VII, Part B (registration and discipline) |
| `references/opinions-index.md` | Illinois State Bar Association, "Browse Ethics Opinions by Year", https://www.isba.org/ethics/years | Link list only | 389 opinion identifiers with official addresses; no titles, topics or text |
| `references/opinions-full.md` | Cook County Board of Ethics | Public redacted PDF, OCR and visual check | 13 A 0006 |

## Why ISBA opinions are not bundled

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

## December 16 supplemental sources and reuse

The [Attorney General’s policy](https://illinoisattorneygeneral.gov/Page-Attachments/opinionpolicy.pdf) identifies the office’s statutory advisees. [Official Opinion 92-009](https://illinoisattorneygeneral.gov/dA/eb4e801c06/1992%2092-009%20GOVERNMENTAL%20ETHICS%20AND%20CONFLICT%20OF%20INTEREST%20County%20Board%20Member%20Lawyer%20Representing%20Criminal%20Defendant.pdf) concerns a board member’s defense practice. Compare pages 1–2, 7 and 8 with the then-effective conduct rules and obtain ISBA 91-4 independently. The public scan’s text layer has significant recognition errors. Check the images. No redistribution grant was confirmed for the letter. The ISBA restriction remains in place. The original question and comparison are provided as a research aid only.

## December 17, 2026 · Cook County formal opinion

The [Cook County Board of Ethics](https://www.cookcountyil.gov/service/board-ethics-advisory-opinions) explains that the opinions it publishes are formal, binding on those covered by the ordinance and redacted when appropriate. Its [procedural rules §§ 4.10–4.12](https://www.cookcountyil.gov/sites/g/files/ywwepo161/files/documents/2025-04/Ethics%20Procedural%20Rules_Approved04242025.pdf#page=15) limit reliance to the activity addressed or one indistinguishable in all material respects. Check for reconsideration, amendment or supersession before use. The [public directory](https://datacatalog.cookcountyil.gov/resource/vs34-eczv.json) identifies [13 A 0006](https://opendocs.cookcountyil.gov/ethics/advisory-opinions/13-A-0006-ADVISORY-OPINION-Providing-Volunteer-Legal-Services-to-Persons-in-Chicago-Policy-Custody-Redacted-for-Publication.pdf) as the September 18, 2013 opinion. The directory uses “Policy” in the title. The scanned ruling uses “Police”. The lawyer’s specific County job is redacted. No identification was attempted.

The local ruling is included as an official administrative determination under the [government edicts principle, Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). The ruling itself reserves application of other law and office policy. It grants no rights to reproduce the Board’s graphics or a private bar publication. Only the public text is transcribed. The posted four-page scan has SHA-256 `941056f151c418e67c3cd51d626813453c453443412e7cfcfa4c77431490e2aa`. OCR was compared against all four page images and the redactions preserved. To regenerate, run `python3 -I tools/build_il26.py PATH_TO_REDACTED_PDF NEW_REFERENCE_DIR` and compare `opinions-full.md` with this revision.

## Advisory opinion review

[Cook County Board of Ethics 13 A 0006](https://opendocs.cookcountyil.gov/ethics/advisory-opinions/13-A-0006-ADVISORY-OPINION-Providing-Volunteer-Legal-Services-to-Persons-in-Chicago-Policy-Custody-Redacted-for-Publication.pdf) — Check whether the County employee volunteers without pay, enters an appearance or continues after custody. Rule 4.11 limits reliance on this Cook County opinion. Analyze professional duties and office policy separately. ISBA opinions remain external.

## December 20, 2026 source review

**Publication.** [ISBA committee](https://www.isba.org/committees/professionalconduct) — ISBA describes an advisory function. Check professional conduct rules and ARDC discipline separately. The Cook County volunteer opinion is limited to its own local context. For records also read 1.15A–C.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 920 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1218 |
| Safekeeping | [Rule 1.15 through 1.15C](references/rpc.md) · lines 2563, 2677, 2749, 2965 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Supreme Court Rules](https://ilcourtsaudio.blob.core.windows.net/antilles-resources/resources/7ae8a196-2a43-4484-9666-43098da60282/S_Ct_Rules_full.pdf) — The December 16 compilation prints the January 1, 2027 version of Rule 756. Use the preserved November 19 text to check registration issues in late 2026.

Regenerated Articles VII and VIII from the newer court PDF and preserved the earlier Rule 756 through its amendment history. The ARDC rules and ISBA texts remain external. The local Cook County opinion has separate scope.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the registration year and check the self-assessment and pro bono reporting provisions against both editions. The publisher uses the same PDF address for successive versions. The copy below is from the archived November 19 edition. The file disciplinary-procedure.md contains the December 16 compilation.

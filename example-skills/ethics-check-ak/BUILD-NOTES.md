# ethics-check-ak — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ak.py`, `tools/jurisdictions/ak.py`). **Status: Complete by category.** Conduct rules and the Alaska Bar Rules (admission, discipline and the other parts) are on file in full. The December 17 supplement adds two Commission on Judicial Conduct opinions on former public defenders and pro bono work. Alaska Bar opinions are indexed by number with status notes and links only.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Alaska Court System, Court Rules page (https://courts.alaska.gov/rules/index.htm), "Professional Conduct", https://courts.alaska.gov/rules/docs/prof.pdf (72 pages; file dated Oct 7, 2026) | Preamble, Scope, 58 rule headings (Rule 2.2 marked deleted), Comment and Alaska Comment sections |
| `references/disciplinary-procedure.md` | same page, "Bar Rules", https://courts.alaska.gov/rules/docs/bar.pdf (59 pages; file dated Oct 23, 2026) | Part II, Rules of Disciplinary Enforcement: 29 rule headings (Rules 9 to 33.2) |
| `references/admission-discipline.md` | same PDF | Table of contents; Part I (8 rules); Parts III to VI (40 rule headings) |
| `references/opinions-index.md` | Alaska Bar Association, "Adopted Ethics Opinions: Chronological", https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-chronological/ | 144 entries: number, the Bar's parenthetical notes, link to the official PDF |
| `references/opinions-full.md` | Alaska Commission on Judicial Conduct | 2019-01 and 2004-01 |

Method: the PDFs are set in two columns. Each page was read with `pdftotext -layout` as a left half and then a right half, with the running header and page number cropped off; pages where a word crosses the middle (the tables of contents: pages 1 to 2 of the conduct rules, 1 to 6 of the Bar Rules) were read full width. Five stray outline tags ("0B", "1B", "2B", "3B", "4B") printed beside headings in the conduct rules PDF were removed. `## Rule` markers were added in table-of-contents order.

The PDFs print no edition date. The Court Rules page calls them the "Complete unannotated Alaska Rules of Court", "Including any currently effective, recent rule changes adopted after the print edition's publication deadline", and lists under "Recent Rule Changes" that Bar Rules 2, 3, 4 and 5 were amended by SCO 2054, effective October 21, 2026; the Bar Rules text on file carries SCO 2054 in its history notes.

## Rights check (2026-12-09)

- `https://courts.alaska.gov/robots.txt` read in full: it disallows `/cip/`, `/mediation/` and `/covid19/deleted/` only. The rules are court-adopted. The court site's "Terms of Use" link leads to a State of Alaska page (doa.alaska.gov) that refused scripted access (403, script challenge), so those terms were not read; nothing was fetched from that site.
- `https://alaskabar.org/robots.txt` read in full: it disallows WordPress system paths, feeds, query strings and `.php` files, not the opinion pages. The Bar's pages carry "© 2025 Alaska Bar Association. All Rights Reserved." and no terms granting reuse were found. The opinions are written by the Bar's ethics committee and adopted by its Board of Governors. Opinion text and the Bar's opinion titles were therefore not bundled; only the list page was fetched (no opinion PDFs).

## Known gaps and cautions

1. **No Bar opinion text or titles. See the separate topical locator file.** The index gives number, notes and link. Two entries (2025-1, 2025-2) carry no parenthetical note on the Bar's page.
2. Not on file: Bylaws of the Alaska Bar Association, Alaska Statutes, Code of Judicial Conduct, case law.
3. Bar Rules 11.1 and 43.5 are printed without the period after the rule number that the other headings have.
4. Parts IV and VI of the Bar Rules have no title in the source; the heading "PART VI." appears only in the table of contents.
5. Line breaks and end-of-line hyphens are as printed in the PDF columns. A paragraph that runs from one column or page to the next shows a blank line at the break.

## Verification

- All 58 conduct-rule numbers and all 77 Bar Rule numbers in the PDFs' tables of contents were matched to a heading in the text, in order (the build asserts this).
- Word count of the conduct rules PDF body area against the extracted text: 65,410 against 65,409.
- Opinion index: 144 entries, all with distinct numbers, checked against the PDF links on the Bar's list page.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against individual Supreme Court Orders; no Bar opinion was read.

## Finding opinions · December 16, 2026

[Additional locators](references/opinion-locators.md) · [Alaska Bar topical directory](https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-topical/). 148 number strings grouped under 60 topics, reconciled with the 144-entry chronological index. Reviewed the public publisher directory in Chrome. The earlier index is retained as a record of the base collection. Only factual identifiers, links or navigation clues are provided. Repeated links, topic headings, dates and withdrawal labels are search leads. Check each underlying PDF and current treatment separately. No opinion texts added.

Rebuild the supplement with `tools/build_west33.py SOURCE NEW_STAGE`. Input `ak.txt` SHA-256 `15c11c3c11a656da2b262c8af927890ede90f1b635d06eb4d40be845ed3472c8`.

## December 16, 2026 source check

[Alaska Bar Ethics Opinion 2026-1](https://alaskabar.org/wp-content/uploads/2026-1.pdf) — A motion to withdraw can put a client’s confidences at risk. Check Rule 1.16 and the tribunal’s requirements, then test each proposed disclosure under Rule 1.6 before explaining good cause. The Bar’s PDF remains external pending reuse clearance.

## Opinion reuse review

[Alaska Bar Opinion 2003-2 and earlier 91-2](https://alaskabar.org/wp-content/uploads/2003-2.pdf) — The Bar marks 91-2 modified by 2003-2. For estate representation, read both versions and distinguish the personal representative from the heirs before using an older citation. The Bar reserves rights and no redistribution grant for either text was located.

## Authority and scope review

[Alaska Bar topical directory](https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-topical/) — Cross-check 2001-1, 2022-1, 2023-1 and 76-4 against the chronological index. Each is present only as a number string in the topical results. A different format or a cross-reference may explain an apparent gap. Bar reprint permission remains unconfirmed.

## Additional verification · December 16, 2026

Compare the two recorded directories by URL as well as number. Three topical labels are linked as follows. These matches describe the earlier public link capture. Confirm the printed captions and current status independently.

| Topic label | Link target | Check |
| --- | --- | --- |
| 2001-1 | [2001-01.pdf](https://alaskabar.org/wp-content/uploads/2001-01.pdf) | Record the printed identifier before normalizing the zero. |
| 2022-1 | [2022-1-1.pdf](https://alaskabar.org/wp-content/uploads/2022-1-1.pdf) | Do not infer a revision from the final filename suffix. |
| 2023-1 | [2023-1.pdf](https://alaskabar.org/wp-content/uploads/2023-1.pdf) | Two topical links have a single target. |
| 76-4 | [89-2.pdf](https://alaskabar.org/wp-content/uploads/89-2.pdf) | The [chronological row](references/opinions-index.md) for 89-2 expressly records withdrawal of 76-4. This is a cross-reference. |

The Bar’s reserved rights remain unresolved. This check used the preserved links and index. The PDF bodies were not confirmed and no Bar material is republished beyond identifiers and locators.

## Advisory opinion review

[Alaska Bar 89-2, withdrawal cross-reference](https://alaskabar.org/wp-content/uploads/89-2.pdf) — The chronological entry for 89-2 lists 76-4 as withdrawn. The other three topical labels have direct PDF targets. Verify dates, captions, amendments and reuse permission before treating them as additions to the chronological inventory.

## Judicial ethics and prior practice · December 17, 2026

[Source index and texts](references/opinions-full.md) · Two Commission on Judicial Conduct opinions on former public defenders and pro bono work. The Alaska Bar series remains external.

[Commission publication list](https://acjc.alaska.gov/advopinions.html) · [2019-01](https://acjc.alaska.gov/docs/WEBav2019-01.pdf) and [2004-01](https://acjc.alaska.gov/docs/WEBav2004-01.pdf). These formally adopted public texts address a lawyer joining the bench after public defense and judicial participation under Rule 6.1. Check the law on the date of assignment and the difference between encouraging legal service and asking for money.

[Commission Rule of Procedure 19, p. 18](https://acjc.alaska.gov/docs/ACJCRulesOfProcedure.pdf#page=18) requires a written request and a Commission vote. For the requesting judge, reliance on the formal opinion is an absolute defense before the Commission on identical facts and a good-faith defense on distinguishing facts. Informal oral guidance has no equivalent effect. This assessment covers only the two published texts and leaves confidential requests untouched. The defense cannot be transferred to a lawyer disciplinary proceeding. Both texts were extracted from native PDFs.

**Reuse assessment.** The project treats these specific formally issued legal interpretations as government legal texts under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf), based on the issuing body, assigned function and limited effect explained above. This is a project judgment. No express general license was found. Bar publications, third-party editorial content and website graphics are excluded.

**Replay.** After the base build, use `python3 -I tools/build_northern12.py SOURCE NEW_STAGE` with the public PDFs named and hashed there. Replace only `references/opinions-full.md` from the staged jurisdiction. The earlier Bar locators remain separate.

## Opinion source review

[Alaska Commission on Judicial Conduct 2019-01](https://acjc.alaska.gov/docs/WEBav2019-01.pdf) — Distinguish personal representation from agency affiliation when a public defender joins the bench. Compare 2004-01 on pro bono recruitment. Rule 19 protects the requesting judge in Commission proceedings under specific conditions.

## December 20, 2026 source review

**Comparison.** [Court rules, pp. 33–34](https://courts.alaska.gov/rules/docs/prof.pdf#page=33) — Rule 1.15(a) matches the saved five-year period after termination. Opinion coverage remains a separate question. The four unmatched topical labels are 2001-1, 2022-1, 2023-1 and 76-4. Preserve the exact spelling until the original PDFs resolve possible numbering variants. The 148 topical labels do not establish four additional issued texts.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1299 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1779 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 4036 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Evidence Rule 503](https://courts.alaska.gov/rules/docs/ev.pdf) — For a joint representation, test the joint-client exception before claiming privilege. Check Civil Rule 26 separately for discovery and expert material.

The two court compilations yielded all 58 conduct and 77 bar headings. The additional extracts read each PDF column in sequence. The 144 opinion records remain a separate search aid.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the client, representative and recipient of each communication. Compare confidentiality under Rule 1.6 with the parties and dispute covered by Rule 503(d). Use the separate family procedure for divorce and separation disclosures.

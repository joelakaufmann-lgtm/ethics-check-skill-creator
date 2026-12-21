# ethics-check-ga — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ga.py`, `tools/jurisdictions/ga.py`). **Status: Complete by category.** Conduct rules, discipline rules and the other State Bar rules are on file in full. The December 16 update adds [admission rules](references/admission-rules.md) and [five opinions in Supreme Court decisions](references/opinions-full.md).

## Court opinions recovered December 16, 2026

The [2014](https://www.gasupreme.gov/2014-opinions/), [2017](https://www.gasupreme.gov/2017-opinions/), [2022](https://www.gasupreme.gov/2022-opinions/), [2024](https://www.gasupreme.gov/2024-opinions/) and [2026](https://www.gasupreme.gov/2026-opinions/) registers are the starting points for checking the five dockets. Descrybe supplied PDF research copies of the judicial decisions and their appendices. These are separate from the Bar website. Case IDs, original file digests and verification notes appear in the file. Obtain the corresponding generated PDFs via the case IDs and use the file names in `tools/build_court_updates.py`. New renderings can change digests. Review any difference. Compare the court text and versions directly before relying. S26U0157 has conflicting dates in the PDF wrapper (June 16) and court text (August 11, 2026). Confirm the final reporter version.

## Sources

The original five files come from one saved copy of the State Bar of Georgia's online Handbook, https://www.gabar.org/handbook/, retrieved 2026-12-09 with `curl`. The page carries the whole Handbook (745 entries) as one data block. The address in the stub, https://www.gabar.org/barrules/handbook.cfm, returns "not found"; the Handbook is now at the address above (also reached from https://www.gabar.org/general-counsel/georgia-rules-of-professional-conduct).

| Reference file | Handbook section | Contents |
|---|---|---|
| `references/rpc.md` | Part IV, Chapter 1: Rules 4-101, 4-102, Contents, Preamble, Scope, Rules 1.0 to 9.5 | 65 numbered rule headings with comments (2.2 reserved; 7.4 and 7.5 reserved with no text) |
| `references/disciplinary-procedure.md` | Part IV: Rules 4-103 to 4-111; Chapter 2 (Rules 4-201 to 4-228); Chapter 3 (reserved); Chapter 4 (Rules 4-401 to 4-404) | 65 rule headings, some reserved |
| `references/admission-discipline.md` | Parts I, II, III (reserved), V, VI, VII, VIII, IX, X, XI, XII, XIII (reserved), XIV (rules only), XV, XVI | 179 headings |
| `references/opinions-index.md` | "Formal Advisory Opinions" list | 90 titles, numbers only |
| `references/opinions-full.md` | Separate court supplement | 13-1, 16-2, 20-1, 22-1, 24-1 |

The Handbook page prints no edition or "current through" date. Rule 5-101 (on file) says the Supreme Court of Georgia may amend the Rules of the State Bar on motion of the State Bar. The State Bar's home page on the retrieval date linked news items headed "Supreme Court of Georgia Approves Amendments to the Rules and Regulations of the State Bar of Georgia" dated 2025-11-20 and 2026-08-03, and a "Notice of Motion to Amend" dated 2026-11-19. Whether the Handbook text reflects those orders was not checked.

## Method, and one thing to know about paragraph labels

Each entry's HTML body was converted to plain text by `tools/build_ga.py`. Words are unchanged. A check run during the build compared, for all 745 entries, the character sequence of the tag-stripped source with the converted text less the drawn labels: the only differences were labels (in 8 entries the check also tripped on labels that the source does type; those were read and are intact).

**Paragraph labels are drawn, not copied.** In most rules the source does not type "(a)", "(1)", "(i)". It marks paragraphs as nested ordered lists, and the State Bar's stylesheet (`/ResourcePackages/GABar/modules/bar-rules/dist/assets/index.css`) draws the label from the nesting depth: lower-case letter, then number, then lower-case roman, then capital letter, each in parentheses. The build does the same. The result matches the rules' own cross-references wherever checked (for example Rule 1.6 refers to "paragraph (b) (1) (i)", and Rule 1.0 runs from drawn "(a)" to "(z)" and then continues with typed "(aa)"). Two cautions:

1. In five entries the list markup itself asks for a different style at the second level (roman instead of a number): Rule 3.5 (c); Rule 3.6 (a list inside the Comment); Rule 4-201.1; Rule 1-203; Rule 7-302. The build follows the stylesheet there, so Rule 3.5 shows (c) (1) to (3). The State Bar's page was not viewed in a browser, so what a reader sees there was not confirmed.
2. Rule 1.15(II) and Rule 3.6 each contain more than one separate top-level list; each list starts again at "(a)".

## Rights check (2026-12-09)

- Robots file (https://www.gabar.org/robots.txt): crawl delay of 2 seconds; only `/mxt/Authservice/` disallowed. The first three probe requests were made half a second apart, before the robots file had been read; later requests were spaced 2 seconds apart. The Handbook page was fetched twice (two addresses that serve the same page).
- Terms of Use (https://www.gabar.org/terms-of-use): the site is "owned and administered by the State Bar of Georgia". Section II.D grants "a limited license to access and make personal use of the Website" and says "Other than page caching, you are not authorized to download or modify the Website or any portion of it, except with express written consent of the State Bar." The license excludes "any derivative use of this site or its contents" and "any use of data mining, robots, spiders, crawlers, or similar data gathering and extraction tools." Section II.E.2 says links to pages other than the home page are not permitted without written authorization.
- Treatment. The Rules of the State Bar of Georgia are court-adopted rules (Rule 1-101: created "Pursuant to the authority of this court"; Rule 5-101: amended by the Supreme Court of Georgia), and this library bundles court-adopted rules. They are bundled here. **The maintainer should decide whether the Terms of Use change that**, since the only copy found is on the State Bar's site and it was taken with a scripted download. No Supreme Court of Georgia publication of the bar rules was found on https://www.gasupreme.gov/rules/.
- No Bar website opinion text was collected. Rule 4-403(e) points to Georgia Reports. Check court approval and amendments there. The December 16 supplement contains five judicial appendices from a separate source.
- Left out as bar-authored: Internal Rules of the State Disciplinary Board, of the State Disciplinary Review Board and of the Formal Advisory Opinion Board; Rules of the Clerk of the State Disciplinary Boards; Bylaws; Standing Policies; division bylaws; the Topical Index and Rules Index to the opinions; Unlicensed Practice of Law Advisory Opinions.
- Part VIII (CLE) entries include "CCLC Regulations" printed under the rules they implement; they are kept because they sit inside the rule entries.

## Known gaps and cautions

1. **85 other identifiers have no corresponding text.** `opinions-index.md` does not say which opinions the Supreme Court approved, or which are withdrawn.
2. The [Office of Bar Admissions](https://www.gabaradmissions.org/rules) supplied a 26-page [court compilation](https://www.gabaradmissions.org/getpdfform.action?id=200) revised November 1, 2022. Retrieved December 16, 2026 and extracted using Poppler with `tools/build_court_updates.py` (mode `ga`). Check later orders, dates and forms before reliance.
3. **No edition date** on the source (see above).
4. The Handbook's stand-alone "Contents" entry does not list Rule 2.4 and calls Rule 1.14 "Client under a Disability"; the rule text for 2.4 is present and Rule 1.14 is headed "Client With Diminished Capacity". The table of contents inside Rule 4-102 (d) is separate.
5. Rule headings are in the capitalization and punctuation the source uses ("RULE 1.4. COMMUNICATION.", "RULE 9.4: JURISDICTION AND RECIPROCAL DISCIPLINE").
6. Earlier versions of rules that the page carries as "Revisions" were not used.
7. Uniform court rules on pro hac vice admission, Georgia statutes and general case law are not on file.

## Verification

- 64 rule numbers in the source's Contents entry were each matched to a heading; the one heading not in that list is Rule 2.4.
- Word-preservation check over all entries (see Method).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: viewing the Handbook in a browser to confirm drawn labels; comparison against Supreme Court of Georgia orders.

## December 16, 2026 source check

[Supreme Court register for S26U0157](https://www.gasupreme.gov/2026-opinions/) — Check the final published version of 24-1. The research copy’s header says June 16 while the decision says August 11, 2026. Verify substitute and corrected decisions for 16-2 and 20-1. The remaining 85 identifiers have no text here.

## December 20, 2026 source review

**Comparison.** [Issued FAO 24-1](https://www.gabar.org/docs/default-source/office-of-general-counsel/faos/fao-no-24-1_issued.pdf) — The issued document reports Supreme Court approval August 11, 2026. Use that approval date rather than the June header on the research copy. Confirm the official reporter and treatment of the remaining appendices.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 660 |
| Current clients | [Rule 1.7](references/rpc.md) · line 759 |
| Safekeeping | [Rule 1.15(I) through 1.15(III)](references/rpc.md) · lines 1203, 1242, 1309 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Final copy, 325 Ga. 195](https://www.gasupreme.gov/wp-content/uploads/2026/08/s26u0157.pdf) — Use August 11, 2026 for FAO 24-1. The new court supplement covers four decisions. Read the scanned 16-2 attachment at the court. For 13-1 only the research copy is on file.

### Publication checks · December 20, 2026

- Rebuilt all six earlier files byte for byte. The December 9 Handbook produces 65 numbered conduct headings, including Rule 2.4 which the contents omit, 65 discipline headings, 179 other headings and 90 advisory identifiers. The fresh Handbook request failed certificate verification. The [admission PDF](https://www.gabaradmissions.org/getpdfform.action?id=200) matched the archived November 1, 2022 revision. Verify later changes.
- The [court copies](references/opinion-status.md) add three final texts, 325 Ga. 195, 319 Ga. 306 and 313 Ga. 803, plus the first two pages of the revised 16-2. Verified the [May 6, 2022 correction](https://www.gasupreme.gov/2022-opinions/) and [December 2017 substitution and April 2018 revision](https://www.gasupreme.gov/2017-opinions/) in the court registers. The latter decision retracts 10-2. Read the court’s Rule 1.14(c) note alongside the Rule 1.6 discussion. Compare Rule 4-403(e) before assigning weight. The other 85 Handbook entries remain identifiers only.
- Court opinions and rules are judicial publications. No additional Bar website opinion text was copied. Court PDF pages and digests accompany the new texts.

### Reproduction

Use the archived `handbook.html`, the five `gaorder{0,1,2,3,7}.pdf` research copies and `gaadm.pdf` from the earlier passes. Save the four new Supreme Court PDFs linked in the supplement with the filenames from their URLs.

Use a dedicated input folder containing those sources only. The builder checks the SHA-256 inventory of relative filenames and file digests. Run `python3 -I tools/build_southeast_refresh.py ga INPUT example-skills/ethics-check-ga/references --check` with Poppler available. To stage a new copy, omit `--check` and supply a new destination.

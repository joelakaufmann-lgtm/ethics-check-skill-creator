# ethics-check-nc — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nc.py`, `tools/jurisdictions/nc.py`). **Status: Complete by category.** December 16, 2026 supplements include administrative rules and 48 adopted Formal Ethics Opinions.

## State Bar supplements

- The [reprint policy](https://www.ncbar.gov/publications-resources/reprint-permission/) expressly permits reproduction of adopted ethics opinions, conduct rules and administrative rules with citation or an ownership notice. Material is the property of the North Carolina State Bar. We retain individual links and attribution. No Journal articles or proposed opinions copied.
- [Discipline](references/disciplinary-procedure.md) covers the 54 rules in 27 NCAC 1B .0100 and .0200 including forms. [Related practice](references/admission-discipline.md) covers 29 rules in 1C, 1F and 1H. The [directory](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/governing-rules/) separately listed a proposal for .0120, excluded here. Verify that provision for subsequent adoption.
- [Opinion index](references/opinions-index.md) and [texts](references/opinions-full.md) cover the 48 non-proposal Formal Ethics Opinion URLs for 2016–26 identified in the [public sitemap](https://www.ncbar.gov/sitemap-1.xml). Each corresponding page displayed adopted status. Numbering has gaps. The collection starts with 2016 FEO 2. The latest identified is 2026 FEO 1, adopted October 30. An identifier year can differ from adoption year. Check later treatment and effective rules.
- For offline reconstruction use `tools/build_advisories.py nc SOURCE STAGE` with the directory as `gr.html`, sitemap as `sitemap1.xml`, linked rule pages as `nc1b0101.html` etc. and opinion pages as `nc2026-1.html` etc. The builder checks identifiers, status, counts and page structure. It omits page furniture and separate summaries. Check formatting, list numbering, footnotes and forms against the originals.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | North Carolina State Bar, Rules of Professional Conduct, https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/rules-of-professional-conduct/, one page per rule, retrieved 2026-12-09 | 67 pages: 0.1 and 0.2 (Preamble, Scope), 1.0 through 8.6, including 1.15-1 through 1.15-4 |

Method: each page's rule content converted to plain text; line breaks inside paragraphs (an artifact of the page's markup) joined; the list of related ethics opinions on each page left out.

## Rights check (2026-12-09)

The North Carolina State Bar is a state agency and the rules are codified in the Administrative Code. The site's footer reads "Copyright © North Carolina State Bar"; the December 9 search did not find terms (see the later permission check above); the robots file does not restrict the rule pages.

## Known gaps and cautions

1. Earlier opinions, CPR and RPC series, withdrawals and additional status changes require live research.
2. Verify current [Board of Law Examiners regulations](https://www.ncble.org/), statutes and forms separately.
3. Rule titles are in the capitalization the State Bar's site uses.
4. Two of the 67 pages have no History Note (65 notes found).

## Verification

- 67 pages listed on the State Bar's rules page; 67 retrieved and converted.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Administrative Code as published by the Office of Administrative Hearings.

## December 16, 2026 source check

[North Carolina State Bar discipline rule .0127](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/governing-rules/1b-discipline-and-disability-rules/0100-discipline-and-disability-of-attorneys/0127-imposition-of-discipline-findings-of-incapacity-or-disability-notice-to-courts/) — For notice after a final determination, distinguish discipline under paragraph (a) from incapacity or disability under (b). Check the specific order, decision maker and required recipients against the current 27 NCAC 1B text. Review the Bar’s publication terms before including its compilation.

## Opinion reuse review

[North Carolina State Bar reprint permission](https://www.ncbar.gov/publications-resources/reprint-permission/) — The State Bar expressly permits reproduction of adopted ethics opinions and administrative rules with attribution. The selection includes 2024 FEO 1 on artificial intelligence and extends through 2026 FEO 1. Check earlier series, amendments and separate examiner requirements at the source.

## December 20, 2026 source review

**Publication.** [Proposed 2026 FEO 2](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/ethics-opinions/opinions/proposed-2026-formal-ethics-opinion-2/) — The State Bar marks the proposed fee dispute and non-disparagement opinion withdrawn. Exclude it from the adopted series. The bundled 2026 FEO 1 addresses a different subject. Verify any later reissue.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 445 |
| Current clients | [Rule 1.7](references/rpc.md) · line 541 |
| Safekeeping | [Rule 1.15-1 through 1.15-4](references/rpc.md) · lines 1245, 1299, 1365, 1453 |

Check the applicable edition and later amendments.

## U.S. rebuild

[2026 FEO 3](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/ethics-opinions/opinions/proposed-2026-formal-ethics-opinion-3/) — Adopted July 24 despite its “proposed” URL. Search the 48-entry index and the new supplement for 49 adopted texts. The two versions of FEO 2 remain outside that selection.

### Publication checks · December 20, 2026

- Rebuilt 67 conduct pages, 54 discipline and 29 practice provisions and the 48-entry opinion selection. A fresh governing directory, sitemap and 2026 FEO 1 page produced the same earlier references. Check the separate trust accounting rules 1.15-1 through 1.15-3 and their histories before relying on the general trust provision.
- Inspected all six proposal URLs for 2026 in the [sitemap](https://www.ncbar.gov/sitemap-1.xml) against their individual status labels. The [new supplement](references/opinions-2026.md) adds the adopted text on editable electronic documents. Read the discussion of metadata, confidentiality and technological competence. The first FEO 2 page says withdrawn. The [other FEO 2](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/ethics-opinions/opinions/proposed-2026-formal-ethics-opinion-2-1/) and numbers 4, 5 and 6 show publication for comment on October 29, 2026. No proposed text is included.
- The State Bar’s [reprint permission](https://www.ncbar.gov/publications-resources/reprint-permission/) applies to adopted texts with attribution. Older series remain outside this selection.

### Reproduction

Combine the archived `urls.txt` and `rules/` with the 131 `nc*.html` advisory and administrative inputs described above. Use December 20 captures for `gr.html`, `sitemap1.xml` and `nc2026-1.html`. Save each additional page from the supplement as `proposed-N.html` using the final URL suffix (2, 2-1, 3, 4, 5 or 6).

Use a dedicated input folder containing those sources only. The builder checks the SHA-256 inventory of relative filenames and file digests. Run `python3 -I tools/build_southeast_refresh.py nc INPUT example-skills/ethics-check-nc/references --check` with Poppler available. To stage a new copy, omit `--check` and supply a new destination.

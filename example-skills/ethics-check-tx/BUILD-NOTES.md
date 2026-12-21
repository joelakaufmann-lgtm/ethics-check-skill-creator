# ethics-check-tx — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator`. **Status: Complete** for rules, disciplinary procedure, admission rules and ethics opinions; the [December 20 rebuild](#us-rebuild) adds the two previously missing bar-governance sources.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Supreme Court of Texas, "Texas Disciplinary Rules of Professional Conduct (Effective March 7, 2025)", https://www.txcourts.gov/media/1459244/texas-disciplinary-rules-of-professional-conduct-pdf.pdf | Embedded PDF text via `pdftotext -layout`; no OCR; page numbers removed | Preamble, Terminology, Rules 1.01 through 9.01 with comments; 54 rule headings marked |
| `references/disciplinary-procedure.md` | Supreme Court of Texas, "Texas Rules of Disciplinary Procedure (Including Amendments Effective October 1, 2024)", https://www.txcourts.gov/media/1457737/trdp.pdf | Same | Parts I through XVII |
| `references/admission-discipline.md` | Texas Board of Law Examiners, Rules Governing Admission to the Bar of Texas (rulebook), https://ble.texas.gov/txrulebook | Same | Rules 1 through 23 and the appended statutes and materials in the rulebook |
| `references/opinions-full.md` | Opinions of the Professional Ethics Committee for the State Bar of Texas, as hosted by the Texas Center for Legal Ethics, https://www.legalethicstexas.com/resources/opinions/ | One page per opinion; HTML converted to text without editing | 710 opinions, Nos. 1 through 710 (through February 2026) |
| `references/opinions-index.md` | Same | Number and date from each page; caption is the opinion's own question or headline; cited authorities pattern-matched; topics keyword-assigned and disclosed as such | Master table (710 rows), topic cross-reference, rule cross-reference |

All retrieved 2026-12-09.

## Rights note

The opinions are issued by a committee appointed by the Supreme Court of Texas under Tex. Gov't Code §§ 81.091-81.095. The host site carries a general copyright notice but no terms restricting reuse were found on it, and its robots file does not disallow the opinion pages. If you redistribute this skill, make your own assessment.

## Gaps at the original build

- State Bar Act, Tex. Gov't Code ch. 81 (the statutes site requires a browser).
- State Bar Rules, including MCLE and IOLTA program provisions.
- Case law.

An earlier consolidated TDRPC PDF on the State Bar's site is dated January 31, 2022 and predates the October 1, 2024 renumbering. It was not used.

## Verification

1. Rules 1.05 (confidentiality), 1.06 (conflicts) and 1.15 (safekeeping property) present with operative text. All 54 rules in the table of contents located.
2. 710 opinion sections in `opinions-full.md` = 710 rows in the index master table; no gaps in the number sequence. Opinions 642 and 644 are the host's "Revised" versions. Opinion 620 is published at a misspelled address on the host (`/opinon-620/`).
3. Frontmatter parses; description 1,001 characters.
4. Authority hierarchy puts Texas authority first; ABA material is interpretive only.
5. No unresolved placeholders.
6. Every Texas-specific statement in `SKILL.md` was checked against the bundled rule text.

## Known limitations

- Opinion 1 has no date on the host's page.
- 84 opinions received no topic tag from the keyword pass; they are still in the master table.
- Rule numbers cited in pre-October 2024 opinions may be former numbers.

## Next steps

1. Verify legislation and rule orders after the [governance rebuild](#us-rebuild).
2. Smoke-test: "Can a Texas lawyer represent two co-defendants in the same civil suit?" (expect Rule 1.06) and "Does a Texas lawyer have to file a firm website with the Bar?" (expect Rules 7.04 and 7.05).

The first review below predates recovery of both governance publications. See the [rebuild evidence](#us-rebuild) for their actual scope.

## December 20, 2026 source review

**Publication.** [Supreme Court order 26-9042, ¶ 2](https://www.txcourts.gov/media/1462880/269042.pdf#page=1) — The June 12 final order sets January 1, 2027 for the Article XII amendments. Do not apply them to a 2026 event. Use 1.05 for confidentiality and 1.06 for current conflicts. The Bar publication and [Government Code chapter 81](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=GV&Value=81) could not be authenticated in full. Verify the edition and the applicable article directly before advising on MCLE or administration.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.05](references/rpc.md) · line 896 |
| Current clients | [Rule 1.06](references/rpc.md) · line 1202 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2355 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Order 26-9074](https://www.txcourts.gov/media/1463343/269074.pdf) — September 18, 2026 repeal of Article XIV. Use admission Rule 23 for military applicants. The rebuild adds chapter 81, historical State Bar Rules and eleven order records. Rule 22 is proposed. New § 4(J) MCLE credit starts January 1, 2027. Verify later changes.

### Publication checks · December 20, 2026

- [State Bar Act](references/state-bar-act.md) from [the Legislature](https://tcss.legis.texas.gov/resources/GV/htm/GV.81.htm). All 104 distinct section headings and 12 subchapters, including E-1 and E-2. Section 81.092(c) addresses the effect of committee opinions. Verify session laws separately. The HTML preserves the statutory text without the PDF extraction’s repeated spurious “AA” characters.
- [State Bar Rules](references/state-bar-rules.md) from the [Bar’s October 2021 PDF](https://www.texasbar.com/AM/Template.cfm?ContentID=54938&Section=governing_documents1&Template=%2FCM%2FContentDisplay.cfm). All 14 articles in their historical form. Compare the [selected orders](references/amendment-orders.md), including the marked editions of 25-9073 p. 3 and 26-9042 p. 4. Never quote flattened insertions and deletions. The [Foundation publication](https://teajf.org/about_tajf/docs/Rules-Govern-TAJF-Amended-6.15.21.pdf) through June 15, 2021 is external. Confirm current implementing rules and bank eligibility.
- Fresh downloads of the three court and examiner PDFs above matched the December 9 inputs byte for byte. Re-extraction matched all 54 TDRPC headings and the existing discipline and admission texts. Rule 1.05 distinguishes privileged and unprivileged information. Rule 1.06(a) addresses opponents in the same litigation. Rule 1.15(a) measures five years after termination of representation. Confirm the relevant date before converting old numbers. The September 18 rulebook reserves Rule 22. A proposed expedited license cannot be assumed available.
- The [opinion directory](https://www.legalethicstexas.com/resources/opinions/) still showed 710, with 710 dated February 2026. Rebuilt the 710 local files and matched the complete numbered sequence to the index. Retain 642 and 644 as revised. The check did not revisit all 710 live pages or determine every later withdrawal.

### Reproduction

Run `python3 -I tools/build_southern_refresh.py tx SOURCE STAGE` with Python and Poppler. Use the filenames tdrpc.pdf, trdp.pdf, ble_rules.pdf, GV.81.htm, bar.pdf, opinions.html, and the eleven court PDFs by docket number without hyphens, e.g. 269074.pdf. Preserve the original December ops/1.html through ops/710.html. The builder pins every source or ordered file collection and writes eight references. Use the existing references folder in place of STAGE and add `--check` to compare. Only enactments and original research notes were added. Existing advisory rights remain unresolved. The order list is selective.

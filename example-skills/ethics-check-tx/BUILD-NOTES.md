# ethics-check-tx — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator`. **Status: Complete** for rules, disciplinary procedure, admission rules and ethics opinions; two bar-governance sources are not on file (below).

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

## Not on file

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

1. Add the State Bar Act and State Bar Rules from hand-downloaded official copies.
2. Smoke-test: "Can a Texas lawyer represent two co-defendants in the same civil suit?" (expect Rule 1.06) and "Does a Texas lawyer have to file a firm website with the Bar?" (expect Rules 7.04 and 7.05).

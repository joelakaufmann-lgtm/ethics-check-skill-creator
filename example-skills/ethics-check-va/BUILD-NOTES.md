# ethics-check-va — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_va.py`, `tools/jurisdictions/va.py`). **Status: Partial.** Conduct rules and disciplinary procedure are on file in full. No Legal Ethics Opinions; no admission or bar-organization rules.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Virginia State Bar, "Virginia Rules of Professional Conduct", dated July 27, 2026, https://www.vsb.org/common/Uploaded%20files/docs/rules-rpc-complete.pdf | 61 rule headings (three marked deleted), preamble, comments, Virginia Code Comparison, Committee Commentary |
| `references/disciplinary-procedure.md` | Virginia State Bar, Part 6, Section IV, Paragraph 13, "Effective – December 1, 2025", https://vsb.org/common/Uploaded%20files/docs/rules-para13.pdf | 32 subparagraphs, 13-1 through 13-31 |

Method: embedded PDF text via `pdftotext -layout`; page numbers and the rules PDF's per-page date stamp removed; markers added.

## Rights check (2026-12-09)

The rules are Rules of the Supreme Court of Virginia, published by the Virginia State Bar, a state agency. The site's footer reads "© Virginia State Bar"; no terms of use were found; the robots file does not restrict the documents.

## Known gaps and cautions

1. **No LEOs.** Not bundled for lack of time. The numbering runs to at least 1871, so this is a large set. See `example-skills/DOWNLOADS-NEEDED.md`.
2. Not on file: the rest of Part 6, admission rules, unauthorized practice rules and opinions, Virginia Code provisions, case law.
3. The rules PDF's own table of contents has a broken page reference for Rule 6.5; the rule text is present.
4. Rule headings in the source vary in form ("RULE 1.6", "Rule 6.5."); the markers normalize the number only.

## Verification

- All 61 rule numbers in the table of contents were matched to a heading in the text; all 32 Paragraph 13 headings were matched.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Supreme Court's own rule orders.

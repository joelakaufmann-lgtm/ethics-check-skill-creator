# ethics-check-nc — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nc.py`, `tools/jurisdictions/nc.py`). **Status: Partial.** The Rules of Professional Conduct are on file in full. Nothing else is.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | North Carolina State Bar, Rules of Professional Conduct, https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/rules-of-professional-conduct/, one page per rule, retrieved 2026-12-09 | 67 pages: 0.1 and 0.2 (Preamble, Scope), 1.0 through 8.6, including 1.15-1 through 1.15-4 |

Method: each page's rule content converted to plain text; line breaks inside paragraphs (an artifact of the page's markup) joined; the list of related ethics opinions on each page left out.

## Rights check (2026-12-09)

The North Carolina State Bar is a state agency and the rules are codified in the Administrative Code. The site's footer reads "Copyright © North Carolina State Bar"; no terms of use were found; the robots file does not restrict the rule pages.

## Known gaps and cautions

1. **No ethics opinions.** Not bundled for lack of time; the set is large. See `example-skills/DOWNLOADS-NEEDED.md`.
2. **No discipline or admission rules.** Not yet located as a single official document.
3. Rule titles are in the capitalization the State Bar's site uses.
4. Two of the 67 pages have no History Note (65 notes found).

## Verification

- 67 pages listed on the State Bar's rules page; 67 retrieved and converted.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Administrative Code as published by the Office of Administrative Hearings.

## December 16, 2026 source check

[North Carolina State Bar discipline rule .0127](https://www.ncbar.gov/for-lawyers/ethics-and-governing-rules/governing-rules/1b-discipline-and-disability-rules/0100-discipline-and-disability-of-attorneys/0127-imposition-of-discipline-findings-of-incapacity-or-disability-notice-to-courts/) — For notice after a final determination, distinguish discipline under paragraph (a) from incapacity or disability under (b). Check the specific order, decision maker and required recipients against the current 27 NCAC 1B text. Review the Bar’s publication terms before including its compilation.

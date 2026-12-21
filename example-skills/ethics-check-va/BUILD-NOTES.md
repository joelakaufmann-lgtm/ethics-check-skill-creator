# ethics-check-va — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_va.py`, `tools/jurisdictions/va.py`). **Status: Complete by category.** Updated December 16, 2026 with [Part One A](references/admission-discipline.md), an [order register](references/opinions-index.md) and [orders with attached opinions](references/opinions-full.md).

## December 16 court supplements

The [Supreme Court rules](https://www.vacourts.gov/static/courts/scv/rulesofcourt.pdf), PDF pages 52–87, include Rules 1A:1 through 1A:9 and forms. Verify the relevant category of admission. The [court amendments register](https://www.vacourts.gov/courts/scv/amend) yielded 23 LEO order documents by filename, covering 28 different opinion numbers. Two scans have links only (1884 and a group action on eight opinions). The other 21 entries provide the available text, including amendments, attachments and a vacatur. An order count is not an opinion count. In particular, April 2020 vacated the January 2020 approval of 1890. Use the separate January 2021 order to check the modified text. Read both entries for 1750.

The repository’s `tools/build_court_updates.py` (mode `va`) pins the public court PDFs by SHA-256. Poppler preserves text but can lose amendment marks and footnote boundaries. Check the linked originals before reliance. The Virginia State Bar’s wider archive has not been copied.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Virginia State Bar, "Virginia Rules of Professional Conduct", dated July 27, 2026, https://www.vsb.org/common/Uploaded%20files/docs/rules-rpc-complete.pdf | 61 rule headings (three marked deleted), preamble, comments, Virginia Code Comparison, Committee Commentary |
| `references/disciplinary-procedure.md` | Virginia State Bar, Part 6, Section IV, Paragraph 13, "Effective – December 1, 2025", https://vsb.org/common/Uploaded%20files/docs/rules-para13.pdf | 32 subparagraphs, 13-1 through 13-31 |

Method: embedded PDF text via `pdftotext -layout`; page numbers and the rules PDF's per-page date stamp removed; markers added.

## Rights check (2026-12-09)

The rules are Rules of the Supreme Court of Virginia, published by the Virginia State Bar, a state agency. The site's footer reads "© Virginia State Bar"; no terms of use were found; the robots file does not restrict the documents.

## Known gaps and cautions

1. The selected order series cannot answer questions about omitted LEOs. Check the [Bar](https://vsb.org/) and subsequent court action.
2. Not on file: the rest of Part 6, general examination admission rules, unauthorized practice rules and opinions, Virginia Code provisions, case law.
3. The rules PDF's own table of contents has a broken page reference for Rule 6.5; the rule text is present.
4. Rule headings in the source vary in form ("RULE 1.6", "Rule 6.5."); the markers normalize the number only.

## Original rule checks (December 9)

- All 61 rule numbers in the table of contents were matched to a heading in the text; all 32 Paragraph 13 headings were matched.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Supreme Court's own rule orders.

## December 16, 2026 source check

[Supreme Court amendment register](https://www.vacourts.gov/courts/scv/amend) — For LEO 1890, follow the April 2020 vacatur to the January 2021 modified approval. Verify the two scanned orders, remaining Bar opinions and general examination rules separately.

## December 20, 2026 source review

**Publication.** [State Bar adoption list](https://vsb.org/IP/Site/news/RulesFiltered/rule-changes-typefilter-leo-adopt.aspx) — The listing for LEO 1901 records Supreme Court approval November 24, 2025 on fees and generative AI. The heading retains the word proposed. Verify the approval order and later status before citing it.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1600 |
| Current clients | [Rule 1.7](references/rpc.md) · line 2300 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 4773 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Rule 1A:8 order](https://www.vacourts.gov/static/courts/scv/amendments/rule_1a_8.pdf) — The court marks the July 17 military-spouse order vacated September 4, 2026. Do not use its printed September 15 date as authority for admission.

Both VSB PDFs rebuilt the 61 conduct headings and 32 paragraph 13 sections. The separate admission supplement and opinion records keep their earlier dates. This comparison does not supply a replacement Rule 1A:8.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the proposed start of practice and verify the operative admission rule and any replacement order before advising on eligibility. The vacated copy is included only as a dated research lead.

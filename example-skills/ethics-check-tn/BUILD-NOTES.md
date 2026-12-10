# ethics-check-tn — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_tn.py`, `tools/jurisdictions/tn.py`). **Status: Partial.** On file: the Rules of Professional Conduct (through a research connector, unverified against the official page) and the Board of Professional Responsibility's Formal Ethics Opinions. Not on file: Tennessee Supreme Court Rule 9 (discipline) and the admission rules.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Tenn. Sup. Ct. R. 8. Official page: https://www.tncourts.gov/courts/supreme-court/rules/supreme-court-rules/rule-8-rules-professional-conduct | **Not from the official page.** Read through the Descrybe legal research connector (its record "Tenn. Sup. Ct. R. 8", which names the official page as its source), in document order, 20 pages, 344 passages, 465,745 characters. | Preamble, Scope, 59 rule headings (RPC 1.0 through RPC 8.5; RPC 7.2, 7.4 and 7.5 shown as deleted and reserved), comments, definitional cross-references |
| `references/opinions-full.md`, `references/opinions-index.md` | Board of Professional Responsibility of the Supreme Court of Tennessee, https://www.tbpr.org/for-legal-professionals/formal-ethics-opinions | The list page and one page per opinion, saved by scripted download (one request at a time) and converted to text | 204 list entries, 1980 through 2025; 41 marked Vacated or Withdrawn on the list |
| `references/admission-discipline.md`, `references/disciplinary-procedure.md` | none | Status notes | Where the rules are published |

## Why the connector was used

Every address tried on www.tncourts.gov, including its robots file, answered a scripted request with a script challenge page instead of content (2026-12-09). The Board's Rules page (https://www.tbpr.org/rules) only links to the court site. No other official copy of Rule 8 was found, so step 2 of the build procedure was followed.

How the connector text was captured: the connector's replies were taken from the build session's own tool-result log and assembled by `tools/build_tn.py`, so the passage text was not retyped. Passages are joined in order; one that starts in lower case is joined to the previous one with a space, others with a line break. Each "RULE n.n:" heading was put on its own line and a `## RPC n.n` marker added. Nothing else was changed.

## Rights check (2026-12-09)

- Rule 8 is a rule of the Tennessee Supreme Court.
- Formal Ethics Opinions are issued by the Board of Professional Responsibility, a body of the Tennessee Supreme Court. Read on its site: the footer line "© 2026 Board of Professional Responsibility of the Supreme Court of Tennessee", the privacy policy, the disclaimer page, and the robots file (which disallows `/admin`, `/attorneys/search` and `/informational-releases/search` only). Nothing found restricts reuse of the opinions; no terms of use page was found. The opinions were bundled on that basis. If the Board objects, replace the text with links.

## Known gaps and cautions

1. **Rule 8 is unverified.** It was not compared against the official page. The connector's copy ends with the history note "Amended by order filed and effective November 15, 2022". Whether the Court has amended Rule 8 since was not checked. Treat the edition date as unknown.
2. Line breaks in `rpc.md` follow the connector's passages, not the official page. "See" often stands alone on a line. The connector's text has no "CHAPTER 8" heading before RULE 8.1 (Chapters 1 through 7 have headings).
3. No table of contents came with the connector text, so the 59 headings were checked only for unbroken numbering, not against an official contents list.
4. **Rule 9 and the admission rules are not on file.** Reading them through the connector would have taken more calls than the build allowed. The address is http://tncourts.gov/courts/supreme-court/rules/supreme-court-rules and it needs a browser.
5. The Board's site carried a notice on 2026-12-09 of a Supreme Court order filed December 4, 2026 amending Rule 9, Sections 10 and 27. That order is not on file.
6. Opinion 2017-F-163 appears twice on the Board's list (once marked "Vacated*", once with no marking, at different addresses). Both are kept; the second is labelled "(list entry 2)".
7. Opinion 80-F-1 has a second list entry at an address ending "supplemental"; it is labelled "80-F-1 (supplemental)".
8. Opinion pages use numbered lists; the text conversion shows list items with a hyphen and does not reproduce the numbers.
9. Status is only what the Board's list shows. A page marked Vacated may still carry the old text below a notice.

## Verification

- All 344 connector passages present, numbered 1 through 344 with none missing (the connector reported 344 passages in 20 pages).
- 204 list entries, 204 saved pages, 204 sections, 204 index rows; no page was empty.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: any comparison of Rule 8 with the official page; any check of the Court's rule orders.

# ethics-check-mo — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_mo.py`, `tools/jurisdictions/mo.py`). **Status: Partial, and the conduct rules themselves are incomplete.** On file: the Preamble and Rules 4-1.0 through 4-1.8 of Supreme Court Rule 4 with comments, through a research connector, unconfirmed. Not on file: the rest of Rule 4, Rule 5, Rule 8, all ethics opinions.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | **Not from the official page.** Read through the Descrybe legal research connector on 2026-12-09, one record per rule (citations "Mo. Sup. Ct. R. 4-preamble", "Mo. Sup. Ct. R. 4-1.0" ...), each in document order. The connector names a Missouri Courts page as each record's source (printed under each rule heading); its stated address for the rule set is https://www.courts.mo.gov/page.jsp?id=198902. Official rules index: https://www.courts.mo.gov/page.jsp?id=46 | 10 records: Preamble, Rules 4-1.0 through 4-1.8, with comments; 58 passages, 136,207 characters as counted by the connector |
| the other four reference files | none | status notes and pointers only |

## Why the connector was used, and what was not used

The robots file of www.courts.mo.gov states in its comment block that access to any Missouri judicial website by a site data scraper or similar software, for the purpose of collecting data through automated, repetitive querying, is expressly prohibited. Nothing was fetched from courts.mo.gov or any other Missouri judicial site in this build.

An earlier build attempt had saved scripted copies of the rule pages before that sentence was read. **Those copies were not used**: they were not read, copied from or compared against. `tools/build_mo.py` and `tools/jurisdictions/mo.py` were rewritten for the connector text. The repository owner asked for whole rule sets to be taken from the connector in this situation.

## How the connector text was captured

- The build session's tool-result log could not be read (the permission system refused), so the passages were **copied into files by the model from the tool results in front of it**, not captured byte for byte. As a check, the connector reports a character count for each record (passage lengths plus two characters between passages); all 10 saved records match their count exactly. A matching count does not prove every character is right.
- The connector's summaries were not saved. Its closing lines ("First adopted", "Most recently effective", "Rule family") are shown in a "[Connector data: ...]" line; its "Official linked materials" lists are left out. Passages are joined with a blank line. `##` markers added.
- Connector use: 31 calls attempted, 23 answered, 8 refused with a rate limit (status 429, no retry time given). After the last answered call, six attempts over about 35 minutes, with waits of 1, 2.5, 6, 10 and 10 minutes, were all refused, and retrieval stopped there. The limit was never worked around.
- **Call discipline lapse:** one helper agent sent two searches in the same step (for 4-1.3 and 4-1.5) instead of one at a time. All other calls were made singly.

## Rights check (2026-12-09)

The rules are rules of the Supreme Court of Missouri (court-adopted). The comments were returned as part of each rule record. No bar-authored material is bundled. Opinions: an earlier attempt recorded an "All Rights Reserved" notice on the opinions site; no opinion and no opinion identifier is bundled, and the earlier attempt's opinion list (taken from the scripted copy) was not used.

## Known gaps and cautions

1. **Rule 4 is incomplete.** Retrieval stopped after Rule 4-1.8 because the connector kept refusing calls. Rule numbers named in the text on file or shown by the connector, and not on file: 4-1.9, 4-1.10, 4-1.11, 4-1.12, 4-1.13, 4-1.14, 4-1.145, 4-1.155, 4-1.16, 4-1.17, 4-1.18, 4-1.22, 4-2.1, 4-2.2, 4-2.4, 4-3.3, 4-3.4, 4-4.1, 4-4.2, 4-4.3, 4-4.4, 4-5.1, 4-5.3, 4-5.4, 4-5.5, 4-5.7, 4-6.2, 4-8.1, 4-8.3, 4-8.4, 4-8.5. Other rules may exist; no table of contents was obtained, so the full list of Rule 4 rule numbers is not known from this build. Records the connector showed in searches but which were not read: 4-1.9, 4-1.13, 4-1.22, 4-2.1, 4-2.2 (shown as reserved), 4-4.4, 4-5.7, 4-8.4, 4-8.5, and part-heading records "4-3", "4-4" and "4-8.1 to 4-9.1".
2. **Unverified.** Not compared against the official page. No effective-date check; the latest "Most recently effective" date the connector shows for a rule on file is November 23, 2021.
3. Rule 4-1.2: the body of the "Notice and Consent to Limited Representation" form is not in the connector's record (heading only, plus a link to a file on the court site). Nothing was added.
4. Oddities kept as returned: Rule 4-1.5 "determination.." and "Rule 4-1..8(a)"; Rule 4-1.7 comment [23] "co plaintiffs" and a doubled full stop; Rule 4-1.8 comment [13] "fee- shifting"; a mix of curly and straight quotation marks.
5. Paragraph breaks follow the connector's passages and may fall where the official page has none.
6. Rule 5 (discipline), Rule 8 (admission), other Supreme Court Rules, statutes and case law: not on file. "Rule 5" and "Rule 8" as the discipline and admission rules come from the build instructions, not from bundled text.
7. To finish: read the remaining records through the connector when it answers again (same file format, see `tools/build_mo.py`), or save the rule pages in a browser.

## Verification

- All 10 records: passages numbered without gaps, passage count and character count equal to the connector's figures.
- Every jurisdiction-specific statement in `SKILL.md` about a rule on file was checked by grep against `references/rpc.md`.
- Not done: comparison against the official page; effective-date check; completeness against a table of contents.

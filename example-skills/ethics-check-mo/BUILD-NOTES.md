# ethics-check-mo — Build Notes

First built 2026-12-09, rebuilt 2026-12-10 with `ethics-check-skill-creator` (`tools/build_mo.py`, `tools/jurisdictions/mo.py`). **Status: Complete by category.** On file: Supreme Court Rule 4 (Rules of Professional Conduct) with comments, Preamble and Rules 4-1.0 through 4-9.1, **from the Descrybe research connector, unconfirmed: confirm against the official text at https://www.courts.mo.gov/page.jsp?id=46 before relying on it.** See the selected Rule 5 and 8 and binding formal opinion supplements below.

Eight formal Advisory Committee texts and 48 unconfirmed discipline and admission rule records.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | **Not from the official page.** Read through the Descrybe legal research connector, one record per rule (citations "Mo. Sup. Ct. R. 4-preamble", "Mo. Sup. Ct. R. 4-1.0" ...), each in document order. Preamble and Rules 4-1.0 to 4-1.8 on 2026-12-09; everything else on 2026-12-10. The connector names a Missouri Courts page as each record's source (printed under each rule heading); its stated address for the rule set is https://www.courts.mo.gov/page.jsp?id=198902. Official rules index: https://www.courts.mo.gov/page.jsp?id=46 | 68 connector records: the Preamble; 64 rule records (4-1.0 to 4-1.18, 4-1.145, 4-1.155, 4-1.22; 4-2.1 to 4-2.4, with 4-2.2 shown as reserved; 4-3.1 to 4-3.9; 4-4.1 to 4-4.4; 4-5.1 to 4-5.7; 4-6.1 to 4-6.6; 4-7.1 to 4-7.6; 4-8.1 to 4-8.5; 4-9.1), with comments; and 3 heading records ("4-3", "4-4", "4-8.1 to 4-9.1"). 214 passages, 472,156 characters as counted by the connector. `rpc.md` is 455,793 characters. |
| `references/opinions-index.md` | Advisory Committee formal directory | 13 links |
| Rule 5 and Rule 8 | Descrybe | 48 unconfirmed records |
| Formal opinions | Advisory Committee | Eight texts |

## Why the connector was used, and what was not used

The robots file of www.courts.mo.gov states in its comment block that access to any Missouri judicial website by a site data scraper or similar software, for the purpose of collecting data through automated, repetitive querying, is expressly prohibited. Nothing was fetched from courts.mo.gov or any other Missouri judicial site in this build.

An earlier build attempt had saved scripted copies of the rule pages before that sentence was read. **Those copies were not used**: they were not read, copied from or compared against. `tools/build_mo.py` and `tools/jurisdictions/mo.py` were rewritten for the connector text. The repository owner asked for whole rule sets to be taken from the connector in this situation.

## How the connector text was captured

- The passages were **copied into files by the model from the tool results in front of it**, not captured byte for byte (on the first day the session's tool-result log could not be read). As a check, the connector reports a character count for each record (passage lengths plus two characters between passages); **all 68 saved records match their count exactly**. A matching count does not prove every character is right.
- The connector's summaries were not saved. Its closing lines ("First adopted", "Most recently effective", "Rule family") are shown in a "[Connector data: ...]" line; its "Official linked materials" lists are left out. Passages are joined with a blank line. `##` markers added. Heading records are printed as `#` lines before the first rule of their part.
- **History of the retrieval.**
  - 2026-12-09: 31 calls attempted, 23 answered, 8 refused with a rate limit (status 429, no retry time given). After the last answered call, six attempts over about 35 minutes, with waits of 1, 2.5, 6, 10 and 10 minutes, were all refused, and retrieval stopped at Rule 4-1.8. The limit was never worked around. The skill was first published with only the Preamble and Rules 4-1.0 to 4-1.8.
  - 2026-12-10: the rest was read in three runs of 34, 37 and 38 connector calls, with no rate-limit events.
- **Call discipline lapse (2026-12-09):** one helper agent sent two searches in the same step (for 4-1.3 and 4-1.5) instead of one at a time. All other calls that day were made singly.

## Rights check (2026-12-09)

The rules are rules of the Supreme Court of Missouri (court-adopted). The comments were returned as part of each rule record, as was the "Overdraft Reporting" advisory committee regulation printed in the Rule 4-1.15 record. No bar-authored material is bundled. Opinions: an earlier attempt recorded an "All Rights Reserved" notice on the opinions site; the base build included no opinion text, and the earlier attempt's opinion list (taken from the scripted copy) was not used.

## Known gaps and cautions

1. **Unconfirmed text.** Not compared against the official page (the site prohibits automated collection). **No amendment check was run.** The latest "Most recently effective" date the connector shows for a rule on file is December 1, 2021 (Rule 4-4.4); whether the Court has amended any rule since is not known from this build.
2. **Completeness is believed, not confirmed.** Every rule number cited in the text on file is on file. For each part the next number in sequence was searched: 4-3.10, 4-4.5, 4-5.8, 4-6.7, 4-7.7, 4-8.6 and 4-9.2 returned no record; 4-1.19 and 4-2.5 were not tried. No official table of contents was obtained, so a rule the connector does not hold would not be noticed. Nothing between 4-1.18 and 4-1.22 is on file.
3. No heading records came back for parts 4-1, 4-2, 4-5, 4-6 and 4-7; their part titles are not in `rpc.md`.
4. Rule 4-1.2: the body of the "Notice and Consent to Limited Representation" form is not in the connector's record (heading only, plus a link to a file on the court site). Nothing was added.
5. Oddities kept as returned: Rule 4-1.5 "determination.." and "Rule 4-1..8(a)"; Rule 4-1.7 comment [23] "co plaintiffs" and a doubled full stop; Rule 4-1.8 comment [13] "fee- shifting"; Rule 4-1.11(b) "Rule 4-11(a)"; Rule 4-1.15 "adversary committee", "thee are", "maybe held"; Rule 4-6.5 "Rule family" line cut short; Rule 4-7.2 "in a which" and "lanquage"; Rule 4-8.4 comment [1] missing full stop before "Rule 4-8.4(a)"; a mix of curly and straight quotation marks.
6. Paragraph breaks follow the connector's passages and may fall where the official page has none.
7. Check the separate discipline and admission extracts, especially Rule 5.26 for trustees and Rule 8.105 for in-house counsel. The conduct rules also refer to Rules 6.01(m), 9 and 15, which remain external. Statutes and case law are absent.
8. The Advisory Committee formal index supplies identifiers only. Check the originals and distinguish informal guidance.
9. To finish: compare `rpc.md` against the official pages in a browser, check for amendments, and save the discipline and admission rules.

## Verification

- All 68 records: passages numbered without gaps, passage count and character count equal to the connector's figures (checked again by `tools/build_mo.py` on each run).
- Document order: Preamble, then rules by part and number (4-1.145 after 4-1.14, 4-1.155 after 4-1.15), heading records before the first rule of their part.
- Every jurisdiction-specific statement in `SKILL.md` was checked by search against `references/rpc.md`.
- Not done: comparison against the official page; amendment or effective-date check; completeness against an official table of contents.

## Advisory sources checked December 16, 2026

The [Advisory Committee formal directory](https://mo-legal-ethics.org/formal-opinions-search/) contained 13 distinct “View Opinion” targets, checked in Chrome and compared with the [local list](references/opinions-index.md). Only the numeric targets and links are included. The earlier site-wide reservation remains relevant. The omission of 116 carries no status inference. Verify the operative Missouri rule and any later committee or court action.

## December 16, 2026 source check

[Missouri Advisory Committee formal opinions](https://mo-legal-ethics.org/formal-opinions-search/) — The Committee identifies formal opinions under Rule 5.30(a) as binding and lists Opinion 128 on nonrefundable fees as amended October 24, 2018. Check that version against Rules 4-1.5 and 4-1.15 and distinguish informal guidance. Consult the publisher’s text directly pending reuse clearance.

## Opinion reuse review

[Missouri Advisory Committee formal opinions](https://mo-legal-ethics.org/formal-opinions-search/) — Check Formal Opinion 128 on nonrefundable fees and its current status under Rule 5.30(a). Distinguish formal opinions from informal advice. No express right to copy the collection was identified, so obtain publication terms from the Advisory Committee.

## Authority and scope review

[Missouri Advisory Committee Formal Opinion 125](https://mo-legal-ethics.org/formal-opinion/125/) — Read the reference note on later trust-account amendments before using an older formal opinion. Thirteen formal links are indexed. The absence of 116 from that list cannot establish withdrawal. Verify Rule 5.30(a) separately and obtain permission before copying the committee texts.

## December 16 supplemental sources and reuse

The [Advisory Committee directory](https://mo-legal-ethics.org/formal-opinions-search/) identifies formal opinions as binding. The separate [Rule 5.30 research copy](references/disciplinary-procedure.md) now supplies the governing distinction. Paragraph (a) makes formal opinions binding and directs publication, (b) provides for Supreme Court review and (c) distinguishes nonbinding informal opinions. The separate publication site carries a general copyright reservation. The limited basis here covers the court committee’s binding official legal texts only. No authority is claimed over its design, index descriptions, subject labels, reference notes, informal opinions or commentary. No automated request was made to the Missouri Courts website. Compare the eight opinions (115 and 122–128) against the official journal, especially 115 as amended, the text of 125 after the 2013 and 2021 rule changes and the October 24, 2018 amendment of 128. The reference notes are omitted and their original footnote markers can remain. The research copies do not settle subsequent judicial treatment.

Selected discipline and admission rule copies came from Descrybe in document order. The source URLs and version identifiers accompany each record. No summaries or third-party annotations were requested for publication. These are unconfirmed research copies. Verify numbering, completeness, punctuation, operative text and amendments before quoting. A series of identifiers does not establish that no intervening rules exist.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Advisory opinion review

[Missouri Supreme Court Advisory Committee, Formal Opinion 127](https://mo-legal-ethics.org/formal-opinion/127/) — Read 127 with 115 on electronic copies, originals and client ownership. Eight binding formal opinions are included. Check for Supreme Court review under Rule 5.30(b). Verify the unconfirmed Descrybe copies of Rules 4, 5 and 8 independently. Informal advice and website commentary remain external.

## December 20, 2026 source review

**Comparison.** [Formal opinion directory](https://mo-legal-ethics.org/formal-opinions-search/) — All 13 formal identifiers match the directory, 115 and 117–128. No 116 entry appeared. The directory does not validate the connector’s Rule 4 sequence. Verify the court text before quoting.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 4-1.6](references/rpc.md) · line 346 |
| Current clients | [Rule 4-1.7](references/rpc.md) · line 414 |
| Safekeeping | [Rule 4-1.15](references/rpc.md) · line 1002 |

Unconfirmed connector text.

## U.S. rebuild

[RSMo 491.060](https://revisor.mo.gov/main/OneSection.aspx?section=491.060) — For attorney testimony start with subdivision (3), then check client consent and the precise exceptions. Evaluate the separate duty of confidentiality under Rule 4-1.6.

Rebuilt the archived connector text of Rule 4. A separate retrieval of all 16 chunks for 4-1.145 and 4-1.15 matched after whitespace normalization. The additional statute is from the Revisor. These checks do not establish a fresh edition of all court rules.

[December 20 comparison and supplementary sources](references/source-review.md) · For a dispute involving client funds identify the account under 4-1.145 and then check the duties and records in 4-1.15. For testimony and discovery, check judicial treatment of the statute independently.

# ethics-check-nj — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nj.py`, `tools/jurisdictions/nj.py`). **Status: Partial, and unconfirmed.** The conduct rules are on file, but the text came through a legal research connector, not from the official publisher, and has not been compared against the official page. No discipline rules, admission rules or opinions.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Descrybe legal research connector (court rules, New Jersey), read 2026-12-09, one document per rule. The connector states a source address for each rule in the form `https://www.njcourts.gov/attorneys/rules-of-court?id=RPC%201.6&search=...&section=Part%201`; all 57 are listed in the file. | 57 rule documents, RPC 1.0 through RPC 8.5 (RPC 2.2 is "(Reserved)"), each with its history note; 10 carry an Official Comment or Court comment (RPC 1.6, 1.11, 1.18, 3.6, 4.2, 4.4, 5.3, 7.1, 7.5, 8.4) |
| other four reference files | none | status notes and pointers only |

Why the connector: the official publisher is the New Jersey Judiciary, https://www.njcourts.gov/attorneys/rules-of-court . With the generic client name that page and a document address under `/sites/default/files/` returned HTTP 403 with a bot-wall page, while `robots.txt` was served and does not disallow the rules pages. No other official copy was found. The tools README (step 2) allows a research connector in that case, and the repository owner asked for the rule set to be taken that way.

Method: for each rule, one search by citation ("RPC 3.4") to find the document, and one document-order read to get the connector's passage count and character count for the whole document. The passages were saved exactly as returned, one JSON file per rule, in a scratch folder outside the repository. `tools/build_nj.py` joins each rule's passages with a blank line, adds `## RPC` markers and the address comments, and refuses to build if a file's passage count or length disagrees with the connector's counts. 96 connector calls, one at a time; no rate-limit response was received.

## Rights check (2026-12-09)

The Rules of Professional Conduct and the comments bundled here are adopted by the Supreme Court of New Jersey (the history notes and comment headings say so); court-adopted rules are bundled under the project's rule. The official site's terms of use could not be read because the site refuses scripted access. The connector's own terms were not reviewed in this build; the text is court rule text, reproduced with its stated official address.

## Known gaps and cautions

1. **Not compared against the official page. No effective-date check was run.** The connector's copy has no edition date. The latest amendment in the history notes is "July 23, 2026 to be effective September 1, 2026" (RPC 1.8(k) and RPC 1.13(a)), so the copy looks recent, but that is an inference, not a check.
2. **How the rule list was found.** RPC 1.0 through RPC 1.18 were found by topic searches and RPC 2.1 onward by searching each number by citation, in order. Searches for RPC 2.5, RPC 5.7 and RPC 8.6 returned no such document. The ends of the other series (after RPC 1.18, 3.9, 4.4, 6.5 and 7.5) were **not** separately searched. Every "RPC x.x" cross-reference inside the 57 documents points to a rule that is on file. No preamble, scope note or table of contents was found in the connector, so the list could not be matched against an official table of contents.
3. **Oddities left as returned:** "information about 10 the whereabouts" (RPC 1.6 comment) and "other property 20 shall be kept" (RPC 1.15(a)) look like stray page numbers; "seek the advise of independent legal counsel" (RPC 1.8(h)(2)); "1:21- 1B" (RPC 7.5(d)(2)); "and(6)" run together in RPC 5.5(c)(5); "July 15,2024" in the RPC 4.2 note; subparagraph "(4)" of RPC 1.7(b) run onto the line of "(3)". Line breaks inside a passage are the connector's.
4. **Comments.** Most rules have no comment in the connector's copy. Whether the official page carries comments the connector lacks was not checked.
5. **Not on file:** R. 1:20 (discipline; the connector lists it but it was not retrieved, to keep within the request budget), admission and practice rules, R. 1:21-6 (recordkeeping), the client protection fund rules, all ethics opinions, statutes, case law. The names of the opinion-issuing bodies were not confirmed; the reference files repeat only what the rule text itself says.

To finish this jurisdiction: save the official rules page (RPC section and Part 1 rules) in a browser, compare `rpc.md` against it, and add the discipline and admission rules. See `example-skills/DOWNLOADS-NEEDED.md`.

## Verification

- All 57 rule files: passage count equal to the connector's count, and length equal to the connector's character count to within one character.
- Every rule's first passage starts with its own heading, every last passage contains the history note, and every stated address carries the rule's own number.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text (63 phrase checks, all found).
- `python3 -I tools/verify.py`: no failures for this folder. Packaged with the skill-creator packager.
- Not done: comparison with the official page; effective-date check against the Court's rule orders; a table-of-contents match.

## Judicial review supplement · December 16, 2026

Two [Supreme Court decisions](references/court-review.md) address Opinion 635 and Docket 22-95. Read the two court modifications together and check the distinction between endorsement and fee deduction. These are judicial opinions, separate from the committees’ own publications. The skill remains Partial. Only court text is reproduced. Verify against the final reporter and check subsequent treatment before quoting. Descrybe copies are unconfirmed. The case IDs and PDF hashes are in the supplement. Rebuild with `tools/build_advisories.py nj SOURCE STAGE` using Poppler and the Descrybe research copies named by case ID with the .pdf extension.

## December 16, 2026 source check

[New Jersey Supreme Court review of ACPE Opinion 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf) — On February 18, 2025 the Court vacated Opinion 745 on referral payments to out-of-state lawyers. Verify certification, the receiving lawyer’s role and applicable conditions under Rule 1:39-6(d) and RPC 1.5(e). Consult the Court’s opinion itself before relying on a committee digest.

## Opinion reuse review

[New Jersey Supreme Court review of Opinion 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf) — Check the Supreme Court’s review of Opinion 745 for fee sharing. The included judicial texts from Descrybe address Opinion 635 and Docket 22-95 and require comparison to final copies. No general permission to redistribute the Advisory Committee’s separate publications was confirmed.

# ethics-check-nj — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nj.py`, `tools/jurisdictions/nj.py`). **Status: Complete by category, with unconfirmed rule copies.** The conduct rules are on file, but the text came through a legal research connector, not from the official publisher, and has not been compared against the official page. The December 16 additions are described below.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Descrybe legal research connector (court rules, New Jersey), read 2026-12-09, one document per rule. The connector states a source address for each rule in the form `https://www.njcourts.gov/attorneys/rules-of-court?id=RPC%201.6&search=...&section=Part%201`; all 57 are listed in the file. | 57 rule documents, RPC 1.0 through RPC 8.5 (RPC 2.2 is "(Reserved)"), each with its history note; 10 carry an Official Comment or Court comment (RPC 1.6, 1.11, 1.18, 3.6, 4.2, 4.4, 5.3, 7.1, 7.5, 8.4) |
| Part I, advisory opinions and court reviews | See the supplements below | Selected material only |

Why the connector: the official publisher is the New Jersey Judiciary, https://www.njcourts.gov/attorneys/rules-of-court . With the generic client name that page and a document address under `/sites/default/files/` returned HTTP 403 with a bot-wall page, while `robots.txt` was served and does not disallow the rules pages. No other official copy was found. The tools README (step 2) allows a research connector in that case, and the repository owner asked for the rule set to be taken that way.

Method: for each rule, one search by citation ("RPC 3.4") to find the document, and one document-order read to get the connector's passage count and character count for the whole document. The passages were saved exactly as returned, one JSON file per rule, in a scratch folder outside the repository. `tools/build_nj.py` joins each rule's passages with a blank line, adds `## RPC` markers and the address comments, and refuses to build if a file's passage count or length disagrees with the connector's counts. 96 connector calls, one at a time; no rate-limit response was received.

## Rights check (2026-12-09)

The Rules of Professional Conduct and the comments bundled here are adopted by the Supreme Court of New Jersey (the history notes and comment headings say so); court-adopted rules are bundled under the project's rule. The official site's terms of use could not be read because the site refuses scripted access. The connector's own terms were not reviewed in this build; the text is court rule text, reproduced with its stated official address.

## Known gaps and cautions

1. **Not compared against the official page. No effective-date check was run.** The connector's copy has no edition date. The latest amendment in the history notes is "July 23, 2026 to be effective September 1, 2026" (RPC 1.8(k) and RPC 1.13(a)), so the copy looks recent, but that is an inference, not a check.
2. **How the rule list was found.** RPC 1.0 through RPC 1.18 were found by topic searches and RPC 2.1 onward by searching each number by citation, in order. Searches for RPC 2.5, RPC 5.7 and RPC 8.6 returned no such document. The ends of the other series (after RPC 1.18, 3.9, 4.4, 6.5 and 7.5) were **not** separately searched. Every "RPC x.x" cross-reference inside the 57 documents points to a rule that is on file. No preamble, scope note or table of contents was found in the connector, so the list could not be matched against an official table of contents.
3. **Oddities left as returned:** "information about 10 the whereabouts" (RPC 1.6 comment) and "other property 20 shall be kept" (RPC 1.15(a)) look like stray page numbers; "seek the advise of independent legal counsel" (RPC 1.8(h)(2)); "1:21- 1B" (RPC 7.5(d)(2)); "and(6)" run together in RPC 5.5(c)(5); "July 15,2024" in the RPC 4.2 note; subparagraph "(4)" of RPC 1.7(b) run onto the line of "(3)". Line breaks inside a passage are the connector's.
4. **Comments.** Most rules have no comment in the connector's copy. Whether the official page carries comments the connector lacks was not checked.
5. **Not on file:** full Part I, the client protection fund rules, the full committee archive and comprehensive decision history.

Compare every rule against the court publication and review intervening notices before reliance.

## Verification

- All 57 rule files: passage count equal to the connector's count, and length equal to the connector's character count to within one character.
- Every rule's first passage starts with its own heading, every last passage contains the history note, and every stated address carries the rule's own number.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text (63 phrase checks, all found).
- `python3 -I tools/verify.py`: no failures for this folder. Packaged with the skill-creator packager.
- Not done: comparison with the official page; effective-date check against the Court's rule orders; a table-of-contents match.

## Published ethics rulings and court rules · December 16, 2026

The [five State Library PDFs](references/opinions-index.md) are reproduced in [the opinion file](references/opinions-full.md). ACPE 735 was modified by the Supreme Court on May 22, 2025. Consult [the court opinion](https://law.justia.com/cases/new-jersey/supreme-court/2025/a-61-62-19.html) and the December 8, 2025 Supplement together. Read joint rulings 740, 741 and 742 with the current rules on referral fees, nonlawyer involvement and remote practice. Confirm applicability, current status and later orders independently. Only this selection is included.

The Supreme Court confirms the effect of published opinions under R. 1:19-6 in [In re Opinion 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf). The project treats the court-appointed committee’s rulings binding on ethics committees, and the court rules, as official legal edicts under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). No reuse permission is inferred for private commentary, third-party materials or other library holdings.

The official rules page refused the December 16 Chrome request (HTTP 403). The [discipline](references/disciplinary-procedure.md) and [related rules](references/admission-discipline.md) files contain 32 unconfirmed Descrybe documents retrieved in document order. They include the Rule 1:20 glossary and 24 discipline provisions, R. 1:19-6, 1:21-1, 1:21-6 and 1:24-1 through -4. These are research copies, without verification against official editions. The rejoined text differs by up to one character per document from the connector count. R. 1:20-6 joins one character longer. Check all paragraph breaks, citations, numbering and subsequent amendments.

Run `python3 -I tools/build_nj_east33.py CAPTURES STAGE` on the five PDFs and 32 JSON captures named in the builder. It verifies the PDF digests, citations, passage counts and length differences. Compare the regenerated files separately from the conduct and court review builders.

## Judicial review supplement · December 16, 2026

Two [Supreme Court decisions](references/court-review.md) address Opinion 635 and Docket 22-95. Read the two court modifications together and check the distinction between endorsement and fee deduction. These are judicial opinions, separate from the committees’ own publications. The judicial reviews do not substitute for committee text.

## December 16, 2026 source check

[New Jersey Supreme Court review of ACPE Opinion 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf) — On February 18, 2025 the Court vacated Opinion 745 on referral payments to out-of-state lawyers. Verify certification, the receiving lawyer’s role and applicable conditions under Rule 1:39-6(d) and RPC 1.5(e). Consult the Court’s opinion itself before relying on a committee digest.

## Opinion reuse review

[New Jersey Supreme Court review of Opinion 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf) — Check the Supreme Court’s review of Opinion 745 for fee sharing. The included judicial texts from Descrybe address Opinion 635 and Docket 22-95 and require comparison to final copies. No general permission to redistribute the Advisory Committee’s separate publications was confirmed.

## Authority and scope review

[New Jersey ACPE Opinion 735 Supplement](https://dspace.njstatelib.org/server/api/core/bitstreams/7c6986cb-65ab-4e9d-af56-1cd31c518fbd/content) — The December 2025 Supplement explains the Court’s May modification on paid keyword searches and landing-page disclosure. Read both with the June 2019 original. Four published ACPE rulings and one supplement are included as official determinations under Rule 1:19-6. Confirm the 32 additional court rule documents and the conduct rules against the Judiciary.

## December 20, 2026 source review

**Publication.** [ACPE 745](https://www.njcourts.gov/sites/default/files/notices/2024/03/ACPEOpinion745Referral%20Fees.pdf#page=1) — For referral fees start with Opinion 745, dated March 7, 2024. Keep 735 and its supplement separate. This committee publication cannot authenticate the connector’s RPC text or establish later amendments.

| Topic | Local starting line |
|---|---|
| Confidentiality | [RPC 1.6](references/rpc.md) · line 256 |
| Current clients | [RPC 1.7](references/rpc.md) · line 304 |
| Safekeeping | [RPC 1.15](references/rpc.md) · line 545 |

Unconfirmed connector text.

## U.S. rebuild

[State Library ACPE 747](https://dspace.njstatelib.org/server/api/core/bitstreams/44da9c08-f5e9-4842-bd44-eeb85aced2a4/content) — The quoted RPC 1.15(b)–(c) matches the connector text. Read [747 and 748](references/acpe-747.md) together for disputed funds and liens. The court rules remain unconfirmed. Verify the applicable edition, later opinions and court review.

### December 20, 2026

- Regenerated 57 RPC entries including reserved 2.2, ten sets of Official Comments, 32 Part I documents, five earlier ACPE publications with their index and two court decisions from captures. All six prior files reproduced exactly. The [Judiciary page](https://www.njcourts.gov/attorneys/rules-of-court) again returned 403. The passage comparison with the committee opinion cannot establish the current rule. Check the stray number in 1.15(a), mandatory disclosures in 1.6(b), and the public-entity limit in 1.7(b)(1) directly with the court.
- Added both September 17, 2024 publications from the State Library, ten PDF pages total. Apply the dispute analysis in 747 separately from entitlement under 748. Obtain current Rule 4:57 before considering court deposit. Verify Rule 1:19-6 and subsequent treatment. Check the 735 modification and Supplement above. The court [vacated 745](https://www.njcourts.gov/system/files/court-opinions/2025/a_44_23.pdf). For later research check [amended 746](https://dspace.njstatelib.org/server/api/core/bitstreams/6080d796-7355-4451-aaac-4d941b7980c4/content) on self-representation and [749](https://dspace.njstatelib.org/server/api/core/bitstreams/bf0605a2-2316-44f1-8e9b-9dbbe93c6ec1/content) with the [A-40-25 review order](https://www.njcourts.gov/system/files/cases/briefs/a_40_25_order_granting_petition_for_review.pdf). Verify the disposition before relying on 749.
- ACPE 746 quotes only parts of RPC 4.2. The omission includes the litigation control group language. Both quoted fragments matched. ACPE 749 page 3 quotes RPC 1.7(a)(2) and former 1.8(k). The words matched after apostrophe normalization, but the connector places the latter text at 1.8(l). Its history reports renumbering former (k) and (l) to (l) and (m) effective September 1, 2026. Confirm the July 23 order independently before using these numbers. These two publications were used for comparison only.
- Reproduce offline with Poppler and Python using `python3 -I tools/build_atlantic_refresh.py nj INPUTS example-skills/ethics-check-nj/references --check`. Use the original `rpc_*.json`, Part I `r*.json`, five State Library `nj*-0.pdf` files, court captures `c2282530.pdf` and `c2089316.pdf`, and the four linked State Library PDFs as `nj746.pdf` through `nj749.pdf`. Replace the destination and flag with a new directory to write the seven files.

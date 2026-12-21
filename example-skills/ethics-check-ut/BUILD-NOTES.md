# ethics-check-ut — Build Notes

Built 2026-12-09, expanded 2026-12-16 with `ethics-check-skill-creator` (`tools/build_ut.py`, `tools/jurisdictions/ut.py`). **Status: Complete by category.** Two historical judicial ethics opinions on combining law practice with a referee or justice court role. No State Bar texts. Conduct rules, discipline rules and bar and admission rules are on file in full. Standing Order No. 15 is on file. Bar advisory opinion coverage is limited to a partial index.

## Sources

Chapter texts from the Utah State Courts rules site, Supreme Court Rules of Professional Practice, "view all" chapter pages, retrieved 2026-12-09.

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Chapter 3, https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter=03 | Preamble and 55 rules (3-1.0 through 3-8.5) with comments; latest effective date printed 11/1/2026 |
| `references/disciplinary-procedure.md` | Chapter 1, https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter=01 | 56 rules, 1-501 through 1-591 |
| `references/admission-discipline.md` | Chapter 4, https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter=04 ; and Chapter 1 as above | Chapter 4, 96 rules (4-101 through 4-1120); rules 1-601 to 1-619 (19); rules 1-701 to 1-705 (5) |
| `references/admission-discipline.md`, Part 4 | [Utah Supreme Court Standing Order No. 15](https://legacy.utcourts.gov/rules/urapdocs/15.pdf) | 17 pages, amended September 21, 2022. Downloaded December 16, 2026. |
| `references/opinions-index.md` | [Utah State Bar](https://www.utahbar.org/ethics-opinions/) | 15 first-page PDF links, identifiers and listed issue dates only. |

Method: direct download with `curl` and a generic client name, one request at a time; each rule's heading, printed effective date and body converted to plain text; the site's "Rule printed on ..." notice dropped; `##` markers added. No research connector was used for Utah.

## Rights check (2026-12-09)

- **Rules.** Rules of the Utah Supreme Court on the courts' own site. The robots file does not restrict the rules pages. Bundled.
- **Opinions.** Utah State Bar, https://www.utahbar.org/ethicsopinions/ . Robots file restricts only `/wp-admin/`. The Terms of Service (updated April 23, 2026) bind site users, grant no permission to reproduce site content, and bar obtaining materials "through any means not intentionally made available"; they do not address reuse of the opinions. The opinion list is loaded by script past its first page (the page declares 18 pages). Only factual metadata is included.

## Known gaps and cautions

1. **No State Bar advisory opinion texts.** Rule 1-522 gives a non-withdrawn opinion protective effect, so this gap matters; the skill tells the user to check the Bar's site.
2. **Supreme Court Standing Order No. 15** (cited in Rule 3-1.5(e) and Rule 4-802) is included as linked by the [court’s standing order list](https://legacy.utcourts.gov/rules/urap-scso.php). Check the conditional expiration on p. 1 and any later orders or provider-specific authorizations.
3. Not on file: Chapter 1 rules 1-101 to 1-401, Chapter 2 (Code of Judicial Conduct), Chapter 5 (Licensed Paralegal Practitioners), Utah Code provisions, case law.
4. The chapter view shows only currently active rules; repealed, renumbered and reserved rules are hidden by the site.
5. Rule 3-7.6 appears in the Chapter 3 view with no effective date, but is not linked on the index page (https://legacy.utcourts.gov/rules/scrp.php). Rule 3-1.3 also shows no effective date, as do two Chapter 1 rules outside the bundled range.
6. The site heads the conduct rules "Rule 3-1.7" in the chapter view and "Rule 1.7" on the index page. The reference file keeps the chapter-view heading; the rules' own cross-references use the short form.
7. One heading reads "Rule 1-511 [fka Rule 11-511]"; it is kept as printed.

## Verification

- Chapter 3: all 54 conduct rules linked on the index page were matched to a heading in the chapter view (plus Rule 3-7.6 and the preamble).
- Rules 1-501 to 1-591: 56 on the index page, 56 in the file. Chapter 4: 96 and 96 (the index writes three of them 4-0301 to 4-0303).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- `tools/verify.py` and the skill packager were run.
- Rebuild with `ut15.pdf` (Poppler pdftotext required) and the original first page `bar_ops.html` beside the chapter files. The builder pins the order hash, checks for 17 nonempty pages and requires 15 unique opinion identifiers.
- Not done: comparison against the Supreme Court's rule-amendment orders.

## Rule 5.8 recovered · December 16, 2026

The [approved rules notice](https://legacy.utcourts.gov/utc/rules-approved/2026/10/21/rules-of-professional-conduct-effective-november-1-2026/) provides both the clean Rule 5.8 and the July 31 order. This supersedes the earlier note below about retrieving the order. [Conduct reference](references/rpc.md) now contains both, effective November 1, 2026. The chapter truncation was confirmed by comparing every word of the available HTML through “include” with the clean text. Paragraph (b) continues with Rule 1.5 factors and a comparison of anticipated with actual work. Six comments follow. Distinguish the rule from commentary and a dated Bar opinion discussing the proposal.

- [Clean Rule 5.8](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rule-5.8-CLEAN-11.01.2026.pdf) · SHA-256 `c9b08eeab585516a8804e5541a5388f4136c0238ea66ad12a941dc24c28a1c36`
- [Signed adoption order](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rules-1.0-1.4-1.5-5.4-new-rule-5.8-and-8.4-effective-11-1-26-signed.pdf) · SHA-256 `7c97eec78d9a370b7c5872e12eb5762c72b838fe9ed2d73a60dced50b2f6a9e7`

The public Utah Supreme Court publications were retrieved December 16, 2026. The builder patches the known truncated extract with the court texts, normalized with Poppler and reflowed paragraphs. The signature image is omitted. Recheck the official PDFs on a change of source. Other amendments adopted together require their own verification.

## December 16, 2026 source check

[Standing Order 15](https://legacy.utcourts.gov/rules/urapdocs/15.pdf) — Read the September 2022 order with Rules 3-1.5 and 4-802 and check for amendments. Review pages 2–18 of the Bar directory and verify permission before collecting opinion text.

## Opinion reuse review

[Utah Opinion 25-02 and later Rule 3-5.8](https://legacy.utcourts.gov/rules/view.php?rule=3-5.8&type=scrp) — The August 2025 referral-fee PDF flags a proposal that preceded Rule 3-5.8, effective November 1, 2026. The court webpage and local rule both break off in paragraph (b), so obtain the signed order before advising. The Bar offers no express redistribution grant for the opinion.

## Authority and scope review

[Utah Supreme Court Rule 5.8, final clean PDF](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rule-5.8-CLEAN-11.01.2026.pdf) — The July 31 order and clean text resolve the earlier truncation. Compare anticipated and actual work under paragraph (b) and Rule 1.5. Read all six comments and check later orders before using 25-02. Bar opinion texts remain external.

## Additional official texts · December 16, 2026

[Source index and texts](references/opinions-full.md) · Two historical judicial ethics opinions on combining law practice with a referee or justice court role. No State Bar texts.

[UCJA 3-109(9)](https://legacy.utcourts.gov/rules/view.php?rule=3-109&type=UCJA) expressly assigns evidentiary effect to compliance with an informal written opinion under the judicial code. The two informal judicial opinions are historical. They lack the binding effect of formal Council opinions. The separate lawyer opinion protections of Rule 1-522 do not apply to this set. The official court pages were read in Chrome after the command-line client received 406. The current site access record consulted through the web reader did not exclude these publication pages. The limited reuse assessment covers the formally issued government legal texts and their specific legal effect under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a project assessment. Separate bar publications, editorial material and private guidance remain excluded.

Rebuild this supplement separately with `python3 -I tools/build_west26.py SOURCE NEW_STAGE`. Use the pinned PDF editions and Chrome body text captures in the builder. The earlier opinion status notes describe the base collection. Verify against the published source and check subsequent action before quotation or reliance.

## Advisory opinion review

[Utah Ethics Advisory Committee, Informal Opinion 07-2](https://www.utcourts.gov/en/court-records-publications/publications/judicial-ethics-opinions/ethics-opinions/2007/07-2.html) — Identify the judicial role, court and type of law practiced before applying 07-2 or 96-1. Compliance with an informal judicial opinion is evidence of good faith under UCJA 3-109(9). Check the separate lawyer opinion process under Rule 1-522.

## December 20, 2026 source review

**Publication.** [Standing order list](https://legacy.utcourts.gov/rules/urap-scso.php) — The list describes Order 15 as a pilot and shows a September 21, 2022 amendment. Verify later program orders and the provider’s actual authorization. Participation cannot be inferred from a business model.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 3-1.6](references/rpc.md) · line 419 |
| Current clients | [Rule 3-1.7](references/rpc.md) · line 501 |
| Safekeeping | [Rule 3-1.15](references/rpc.md) · line 1047 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Supreme Court order](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rules-1.0-1.4-1.5-5.4-new-rule-5.8-and-8.4-effective-11-1-26-signed.pdf) — The November 1, 2026 amendments include new Rule 5.8. Use the corrected 3-1.0(r) referral fee and (s) screened definitions when checking cross-references.

Rebuilt three chapters, checked the individual terminology page and index, and retained Standing Order 15. The corrected version also places writing at (v). The signed order sets the effective date.

[December 20 comparison and supplementary sources](references/source-review.md) · For a payment to another lawyer, identify the date, the work performed and any referral-only compensation. Compare Rules 1.5, 5.4 and 5.8 and the terminology in 1.0. Verify any separate authorization under the innovation program.

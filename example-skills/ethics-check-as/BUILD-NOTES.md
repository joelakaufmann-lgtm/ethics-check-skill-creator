# ethics-check-as — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_as.py`, `tools/jurisdictions/as.py`). **Status: Complete by category.** The single advisory addresses LSC-funded legal services in the territory. No territorial advisory series or incorporated ABA text is included.

## Legal aid eligibility · December 17, 2026

[The research guide](references/opinions-index.md) separates an LSC-funded lawyer’s authority to represent someone in American Samoa from representation elsewhere and from local conduct and admission rules. [AO-2014-008](references/opinions-full.md) is the only advisory text included. It addresses two restrictions tied to LSC funding. It gives no general permission to practice or to accept a client.

- **Identification.** Chrome retrieved the [Office of Legal Affairs index](https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions), [original PDF](https://www.lsc.gov/sites/default/files/LSC/pdfs/AO-2014-008.pdf) and [terms](https://www.lsc.gov/terms-use). The title, date, identifier and service area agree. Mark Freedman and Ronald S. Flagg signed the December 5, 2014 advice. [EX-2000-1019](https://www.lsc.gov/sites/default/files/LSC/laws/pdfs/olaeo/EX-2000-1019.pdf) addressed the different Oklahoma question and remains external.
- **Authority and currency.** The issuer warns that later opinions or legal changes can supersede advice. Read [45 CFR Part 1626](https://www.ecfr.gov/current/title-45/subtitle-B/chapter-XVI/part-1626), especially §§ 1626.3 and 1626.10, against the governing appropriation and grant. The eCFR displayed December 15, 2026 as its currency date. No continued applicability of the 2014 guidance is assumed. The [Bar’s HCR 104 page](https://asbar.org/court-rule/high-court-rules/) still leaves the incorporated edition unidentified. No superseding order was verified.
- **Separate rights.** The LSC-authored PDF is hosted on LSC’s site with no separate rights notice. Its non-data [terms](https://www.lsc.gov/terms-use) grant [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The opinion file retains original citations, attribution and license, documents the formatting changes and allows commercial reuse. The software license is separate. LSC logos, site content and cited third-party publications are excluded.
- **Rebuild.** Original PDF SHA-256 `2ccabf75afc90a1cefd9c683a549267bdcd66b1e6ccd5d6c558a7e7b74684cc6`. Run `python3 -I tools/build_as4.py AO-2014-008.pdf STAGE` with Poppler. After verifying the three pages, seven footnotes and both signatories, replace the two opinion placeholders from `tools/build_as.py` with the two staged files. Preserve the separate distribution notice in `LICENSE.md`.

## Adoption of model text by reference

American Samoa does not publish its own rules of professional conduct. High Court Rule 104 reads: "The conduct of attorneys and legal practitioners shall be governed by the American Bar Association Model Rules of Professional Conduct. Violations of the Model Rules shall result in an appropriate disciplinary action." (marked "Effective May 17, 1993"). The adopting rule is bundled verbatim. **The ABA Model Rules themselves are NOT bundled**: they are under American Bar Association copyright and were neither fetched nor reproduced. The skill therefore cannot quote the governing conduct text; it sends the user to the ABA. The page does not say which edition of the Model Rules applies.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | American Samoa Bar Association, "High Court Rules (HCR)", https://asbar.org/court-rule/high-court-rules/ | Part I (HCR 1-5) and Part VII, Rules of Conduct (HCR 101-106) |
| `references/admission-discipline.md` | Same page | Part IX, Rules of Admission (HCR 131-147), 17 headings |
| `references/disciplinary-procedure.md` | Same page | Part X, Disciplinary Rules (HCR 151-183), 33 headings |

Method: the page's content block converted to plain text with `tools/common.py`; navigation and the page's contents list removed; markers added. Parts II to VI and VIII of the High Court Rules (administration, clerk, marshal, law library, papers, contempt) are on the page but not bundled.

## Source caution

The copy is on the Bar Association's site, not a High Court site; no High Court site was found in this build. The page has no edition date; its metadata gives a last-modified date of 2020-10-05. Currency is not confirmed.

## Rights check (2026-12-09)

Read: the robots file of asbar.org (no path disallowed). The site footer reads "© 2020 American Samoa Bar Association. All Rights Reserved."; no terms of use page was found, and the Admissions page's "Conditions of Use" is a disclaimer about that page's accuracy. The bundled text is rules of the High Court of American Samoa. No bar-authored text is bundled.

## Known gaps and cautions

1. **The governing conduct rules (ABA Model Rules) are not bundled.** This is the main limit of the skill.
2. **No local bar opinions.** The Bar's Ethics page lists none of its own and points to the ABA's ETHICSearch service.
3. Currency of the High Court Rules copy is not confirmed.
4. Use HCR 104 for the status of the ABA Model Rules. They govern conduct here by incorporation. Verify the relevant edition and effective dates.
5. Code and case coverage is selective. Section 31.0104, three High Court orders and extracts from Parisi and Pene are available.

## Verification

- Rule headings found: HCR 1-5 and the reserved 6-10; 101-106 and reserved 107-110; 131-147; 151-183. The page's own contents list was compared by eye; the page has no rules numbered 148-150.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against any copy held by the Clerk of the High Court.

## Additional sources checked December 16, 2026

[trial-orders](references/trial-orders.md) — Two High Court orders on disqualification and withdrawal. Separate representation of a corporation from representation of directors. Identify who can give consent. For withdrawal, check court permission and prejudice. Verify current HCR 104 and the incorporated edition separately.

Only judicial writings or court rules from the linked publications are included. Third-party summaries and annotations are excluded. Check the original text, extraction and later amendments before relying on this copy.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[American Samoa High Court Rule 104](https://asbar.org/high-court-rules/) — Rule 104 makes the ABA Model Rules governing standards for attorneys and legal practitioners. This copy does not identify a specific edition. Confirm the applicable edition and local modifications with the High Court and consult the authorized ABA text for any quotation.

## Opinion reuse review

[American Samoa Government v. Amani](https://asbar.org/case-law/2asr3d71/) — Use the High Court decision to research appointed counsel, conflicts and withdrawal. The Bar’s grievance page points researchers to ABA services. Neither source establishes a locally issued advisory collection or permission to copy ABA opinions.

## Authority and scope review

[Haleck v. TRT, Inc., CA No. 20-02](https://asbar.org/case-law/7asr3d133-d26/) — The High Court used HCR 104 to examine joint representation of a corporation and its directors. Compare the 2003 order with the 2004 Majhor withdrawal order. These judicial decisions neither establish a current model-rule edition nor supply local advisory opinions.

## Public source supplement · December 17, 2026

[American Samoa Government v. Amani, 2 A.S.R.3d 71](references/multiple-clients.md) · Chrome retrieved the March 24, 1998 Trial Division order on December 16. Only the High Court order and footnotes are retained as judicial text. Publisher headnotes and commentary are excluded. The [Bar committee page](https://asbar.org/ethics-and-grievance-committee/) directs complaints to the committee without providing an opinion archive.

## Advisory opinion review

[American Samoa Government v. Amani, 2 A.S.R.3d 71](https://asbar.org/case-law/2asr3d71/) — Track which public defender represented each co-defendant. The trial court allowed one lawyer to withdraw and denied the other two requests. Compare HCR 104 and the later Majhor order. The incorporated edition and a local advisory series remain unverified.

## December 17 · practice supplement

[Practice authority](references/practice.md) · Chrome supplied [§ 31.0104](https://asbar.org/code-annotated/31-0104-unauthorized-practice-of-law-penalty/), [Parisi, Part II](https://asbar.org/10asr2d106/) and [Pene, unauthorized practice analysis](https://asbar.org/case-law/american-samoa-govt-pene-v/). Only statute and judicial text are extracted under the government edicts rationale. Excludes Bar headnotes, annotations, site material and external model text. See `tools/build_practice12.py` for source checks and excerpt boundaries.

## Opinion source review

[American Samoa High Court, Parisi v. Parisi](https://asbar.org/10asr2d106/) — Determine whose claim is being pursued and who benefits. Compare a nominal assignment with letters and negotiations on another’s behalf. Verify High Court authorization, the edition incorporated by HCR 104 and any local advisory publication.

## Coverage reconciliation

[Legal Services Corporation, Office of Legal Affairs, AO-2014-008 (2014)](https://www.lsc.gov/sites/default/files/LSC/pdfs/AO-2014-008.pdf) — Identify where the program would provide legal services. Check current funding terms and Part 1626 before relying on the 2014 advice. Verify HCR 104 and its incorporated edition separately. No territorial advisory series is included. The LSC opinion file is under CC BY-SA 4.0.

## December 20, 2026 source review

**Publication.** [High Court Rule 104](https://asbar.org/high-court-rules/) — The published text names the ABA Model Rules without a dated edition. Check the incorporating authority for the event date. Legal Services Corporation advice on a funded program does not resolve the local edition.

| Topic | Local starting line |
|---|---|
| Confidentiality | [HCR Rule 104](references/rpc.md) · line 85 |
| Current clients | [HCR Rule 104](references/rpc.md) · line 85 |
| Safekeeping | [HCR Rule 104](references/rpc.md) · line 85 |

Incorporation only. Confirm the ABA edition.

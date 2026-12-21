# ethics-check-or — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_or.py`, `tools/jurisdictions/or.py`). **Status: Complete by category.** Conduct rules, disciplinary procedure, admission rules and licensure rules are on file in full. Updated December 16, 2026 with 194 formal opinion texts (743 PDF pages) and 209 indexed identifiers.

## Sources

The three original rule files are from the Oregon State Bar's rules page, https://www.osbar.org/rulesregs, retrieved 2026-12-09.

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | "OREGON RULES OF PROFESSIONAL CONDUCT (as effective September 3, 2026)", https://www.osbar.org/_docs/rulesregs/orpc.pdf | 62 rule headings (eight printed "[RESERVED]"), amendment histories, Defined Terms lists, comparison notes. Pages 33 to 36 (correlation tables) left out |
| `references/disciplinary-procedure.md` | "OSB Rules of Procedure, January 1, 2026", https://www.osbar.org/_docs/rulesregs/RulesofProcedure.pdf | 88 rules (BR), with forms |
| `references/admission-discipline.md` | "Rules for Admission of Attorneys, January 1, 2026", https://www.osbar.org/_docs/rulesregs/admissions.pdf; "OSB Rules of Licensure, January 1, 2026", https://www.osbar.org/_docs/rulesregs/RulesofLicensure.pdf | 73 RFA rule headings; 74 RL rule headings |

Method: the conduct rules are printed in two columns. `pdftotext`'s reading-order mode put several passages in the wrong column order and removed line-end hyphens, so the text was rebuilt from word positions (`pdftotext -tsv`): left column, then right column, one line per printed line, hyphens kept. The build checks that no word is lost or repeated and that no left-column word crosses into the right column. Paragraph spacing is not preserved; indented lines get three leading spaces. The other three documents are single-column and use `pdftotext -layout`; running footers, page numbers and an invisible zero-width character (U+FEFF, inside a few words of the source) were removed.

## Rights check (2026-12-09)

- The robots file at https://www.osbar.org/robots.txt is empty.
- All five reference files carry the full copyright and trademark notice. The Oregon State Bar's Copyright Notice (https://www.osbar.org/copyright.html) reserves all rights and authorizes viewing, reproducing and distributing the site's documents only "for informational purposes" and "for non-commercial purposes", with the notice attached. The Terms of Use (https://www.osbar.org/termsofuse.html) were also read.
- **Rules are bundled** as court-approved rules: BR 1.2 says the Rules of Procedure "are adopted by the Board and approved by the Supreme Court pursuant to ORS 9.005(8) and ORS 9.542"; RL 1.3 says no amendment to the Rules of Licensure takes effect "until approved by the Supreme Court". The Rules of Professional Conduct record adoption and amendment dates and refer to the Oregon Supreme Court; the document does not print an adoption order.
- **Rules for Admission of Attorneys:** the document does not itself state how it was adopted. ORS 9.210 (read at https://www.oregonlegislature.gov/bills_laws/ors/ors009.html on 2026-12-09) refers to admission requirements "prescribed by law and the rules of the Supreme Court", and ORS 9.542 to rules "subject to the approval of the Supreme Court" relating to admission proceedings. On that basis the RFA is treated as a court rule set and bundled. A maintainer who reads the Copyright Notice more strictly should remove Part 1 of `admission-discipline.md`.
- The December 9 decision to withhold formal opinions assumed unrestricted distribution. The separately sold collection was never used. See the narrower terms and public sources below.

## Public opinion supplement · December 16, 2026

The [OSB Copyright Notice](https://www.osbar.org/copyright.html) authorizes distribution of OSB-owned web documents for informational, noncommercial purposes with the notice included. The [Terms of Use](https://www.osbar.org/termsofuse.html) and notice were reviewed separately. The two opinion files each include the complete copyright and trademark notices from the December 9 publisher capture, checked against the published notice. The site’s script supplies the current year. Keep the full notice with every copy or excerpt. This is a separate, narrower permission. The project licence cannot extend it to other uses or grant third-party rights. Obtain separate permission where necessary.

The [public directory](https://www.osbar.org/ethics/toc.html) was checked by web search. Chrome refused the informational HTML pages on this pass. The separately published, individually linked public PDFs were available directly. No restricted database or purchased book was used. [Index](references/opinions-index.md) and [texts](references/opinions-full.md) cover the numbered sequence through 2026-209, including 2026 revision labels. The final table carries the 15 withdrawn or superseded identifiers. For [2024-204](https://www.osbar.org/_docs/ethics/2024-204.pdf), the opening of footnote 16 on page 5 was corrected after visual comparison with the PDF and a separate Tesseract OCR check. The builder restricts that repair to the verified edition. For 2021-198 confirm the approval date with the publisher.

The repository’s `tools/build_west_advisories.py` takes a folder with the retained `copyright.html` and the dated public PDFs (for example `2025-205.pdf`), then a fresh output folder. It verifies SHA-256, opinion number and revision headers and preserves page boundaries using Poppler. Check publisher titles, footnotes, ligatures, blank pages, hyphenation and dates directly. Approval months and RPC numbers are search aids. Citation matching is incomplete and may include historical references. The December 16 source check below records the earlier caution about collection-wide rights. The supplement uses only the stated permission.

## Known gaps and cautions

1. No informal opinions. The 15 withdrawn or superseded records have no local text.
2. The two tables at the end of the conduct rules (former Oregon Code DR numbers against the rules, pages 33 to 36) are left out; they did not extract reliably.
3. On the contents page of `rpc.md` the entries run left column then right column.
4. Not on file: Rules of Professional Conduct for Licensed Paralegals, Rules for Licensing Paralegals, Bylaws and Policies, Client Security Fund Rules, Fee Dispute Resolution Rules, ORS Chapter 9, court rules on out-of-state lawyers, case law.
5. The rules page lists two Rules of Professional Conduct documents; only the lawyer rules (`orpc.pdf`) were taken.

## Verification

- All 62 rule numbers on the contents page were matched, in order, to a heading; 88 BR, 73 RFA and 74 RL headings were matched, in order, to their tables of contents (the build fails or reports otherwise).
- The rebuilt conduct-rule text was compared with `pdftotext`'s own reading-order output; the differences examined were passages that tool had placed in the wrong column order.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- The December 9 rule review did not compare Supreme Court orders or examine opinions. The December 16 supplement checks the directory and PDF identifiers. No independent legal or line-by-line review.

## December 16, 2026 source check

[Oregon Formal Opinion 2025-205](https://www.osbar.org/_docs/ethics/2025-205.pdf) — Before using AI, check where client data goes, who reviews output and how research time is billed. Compare the opinion with current Oregon Rules 1.1, 1.5 and 1.6. Consult the Bar PDF directly because redistribution rights for the collection remain unresolved.

## Opinion reuse review

[Oregon State Bar copyright notice](https://www.osbar.org/copyright.html) — The public directory has 209 identifiers. The skill includes 194 opinion texts, including a visually verified correction to 2024-204, and lists 15 withdrawn or superseded items separately. Use OSB material only for informational, noncommercial purposes and keep the entire notice with every copy or excerpt.

## December 20, 2026 source review

**Publication.** [Bar publication history](https://www.osbar.org/ethics/ethicsops.html) — The publisher withdrew the 1991–2004 series as formal authority on issuing the 2005 replacements. Match the conduct date, then check the individual PDF for later revisions or withdrawal. Preserve the full publisher notice and noncommercial limits.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 494 |
| Current clients | [Rule 1.7](references/rpc.md) · line 599 |
| Safekeeping | [Rule 1.15-1 through 1.15-2](references/rpc.md) · lines 1353, 1436 |

Check the applicable edition and later amendments.

## U.S. rebuild

[ORS chapter 40](https://www.oregonlegislature.gov/bills_laws/ors/ors040.html) — Read ORS 40.225 and 40.227 together for law practitioner communications, exceptions and evidence obtained without the client’s consent.

Four Bar rule publications cover conduct, procedure, admissions and licensure. The evidence text comes from the Legislature. Historical opinions from the earlier series require an independent replacement and withdrawal check.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the practitioner and any representative. Examine confidentiality and the privilege holder under Rule 503, then the specific communication and admissibility protections of 503-1. Check subsequent session laws.

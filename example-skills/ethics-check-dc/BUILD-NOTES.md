# ethics-check-dc — Build Notes

**Complete by category, with historical rules and Rule 49 opinions only.** The December 10 court archive includes admission and practice rules, 17 native-text UPL opinions, seven scanned opinions and one scanned letter. The December 16 supplement adds OCR and historical conduct and disciplinary amendments. The current consolidated conduct and disciplinary rules and D.C. Bar opinions remain external.

Run `python3 -I tools/build_dc.py BROWSER STAGE` for the base and `python3 -I tools/build_advisories.py dc BROWSER NEW_STAGE` for the three supplements. Use separate stage directories. The latter reads PDFs already in the same court archive, records SHA-256 digests, and uses Poppler and Tesseract English at 300 dpi. OCR may vary by version. The first pages of the scans were visually checked for identifiers and dates. Verify all passages against the linked images. Conduct excerpts use only designated clean pages from court promulgation orders, excluding proposed and redlined text. The April order was filed April 7 and listed April 8. The July correction is linked alongside the April material.

## Sources

Everything came from `www.dccourts.gov`, read through a Chrome browser on 2026-12-10 (the site answered scripted requests with HTTP 403 on 2026-12-09, so no script fetched from it). PDFs were saved by the browser, one at a time.

| Reference file | Source | Contents |
|---|---|---|
| `references/admission-discipline.md` | "Rules of the DC Court of Appeals", https://www.dccourts.gov/court-of-appeals/court-of-appeals-resources/rules-of-the-dc-court-of-appeals (page marked "Last Updated : 02/04/2026"), one PDF per rule | D.C. App. R. 46 (12 pages, 30,670 characters), 46-A (2 pages, 3,267), 46-B (3 pages, 6,751), 48 (5 pages, 15,142), 49 with Commentary (31 pages, 91,789). No edition date is printed; file properties show Apr 7, 2026 (Rule 46), Nov 16, 2020 (46-A), Jun 12, 2024 (46-B and 48), Apr 3, 2026 (Rule 49) |
| `references/opinions-full.md` | "Committee on Unauthorized Practice of Law", https://www.dccourts.gov/court-of-appeals/dc-bar-admissions/committee-on-unauthorized-practice-of-law (page marked "Last Updated : 02/09/2026") | 17 opinions with a text layer: 1-98 to 13-04 and 21-12 to 24-20 |
| `references/opinions-index.md` | same page; link labels and addresses copied through the browser (4,449 characters, SHA-256 check passed) | all 24 opinions and the advisory letter, with which are on file; addresses only for D.C. Bar Legal Ethics Committee opinions |
| `references/rpc.md`, `references/disciplinary-procedure.md` | "Court of Appeals Orders and Notices", https://www.dccourts.gov/court-of-appeals/court-of-appeals-orders-and-notices , all 37 list pages (367 rows) read in the browser, one page at a time with a 3-second pause; the 25 rows naming the conduct rules, Rule XI or the Rules Governing the Bar copied through the browser (5,302 characters, SHA-256 check passed) | status notes, the court's list of its own orders, and the one-page order No. M-223-05 of August 1, 2006 in full |

Method for PDFs: embedded text via `pdftotext -layout`; bare page numbers removed; `##` markers added. For the two lists: the page's text was hashed in the page (SHA-256 of the UTF-8 text), copied out, written to a scratch file and the file's hash compared; the only difference was the trailing newline the editor adds, which the build strips.

## Rights check (2026-12-10)

- `https://www.dccourts.gov/robots.txt` was read in full. It applies to all user agents, disallows `/core/`, `/profiles/`, `/admin/`, `/search/`, `/user/...`, `/media/oembed` and some README files, and names no AI agent. The paths used here (`/court-of-appeals/...`, `/sites/default/files/...`) are not disallowed. No crawl delay is given.
- The site's "Disclaimer" page (https://www.dccourts.gov/dc-courts/policies/disclaimer, "Last Updated : 01/14/2026") disclaims accuracy and liability and says official statutes, court rules and orders should be consulted; it does not restrict reuse or automated access. The "Privacy Policy" page is about visitor data only. No terms-of-use page was found.
- The rules are court rules. The Committee on Unauthorized Practice of Law is appointed by the court under D.C. App. R. 49(d), so its opinions are a court body's.
- `dcbar.org`: not visited in this build. Its Terms & Conditions (read 2026-12-09, see the earlier stub notes) limit use to personal, noncommercial viewing and bar copying into another work without written consent. Nothing from it is bundled; only addresses are given.

## Known gaps and cautions

1. **Current conduct rules external.** See `references/conduct-orders.md` and `references/conduct-2015.md` for historical texts. Verify current text at https://www.dcbar.org/for-lawyers/legal-ethics/rules-of-professional-conduct .
2. **Current Rule XI external.** Use the January 2016 compilation with the deletion effective March 1 and subsequent orders. M-230-07 in `references/rule-xi-2008.md` omits unchanged provisions and is subject to later amendments.
3. **No D.C. Bar Legal Ethics Committee opinions,** not even an index.
4. **Eight Committee on Unauthorized Practice of Law documents are scanned images** with no text layer: Opinions 14-04, 15-05, 16-05, 17-06, 18-06, 19-07, 20-08 and the Advisory Letter Concerning Executive Branch Lobbying. See `references/upl-scans.md` for unverified OCR.
5. The opinions quote Rule 49 as it read when each was issued (for example a "360 day" period and earlier subsection numbers). The court's page gives no status for any opinion.
6. The copy of Rule 49 has a Rule 49(c)(14) (Community Justice Worker Programs), while Rule 49(a)(2) reads "Rules 49(c)(1)-(13)". The text is left as the court published it.
7. The rule PDFs print no edition or effective date. The court's amendment orders were not compared against the rule text.
8. The orders list reaches back to 2001 and is not a complete amendment history.
9. Not on file: the other Court of Appeals rules, the complete Rules Governing the District of Columbia Bar, Board on Professional Responsibility rules, the D.C. Code, case law, the Committee's article "How Lawyers Can Avoid the Unauthorized Practice of Law" linked on its page. The court's admissions site (admissions.dcappeals.gov) and any site of the Board on Professional Responsibility were not visited.

## Verification

- The build asserts: each rule PDF begins with the expected rule heading; Rule 49 has sections (a) to (e), items (c)(1) to (c)(14) and one "COMMENTARY" heading (20 "Commentary to Rule 49(...)" headings follow); 25 opinion links, each with its saved file; each text-layer opinion's first lines carry the opinion number its link gives; 25 order rows.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison of rule text against amendment orders; reading of the scanned opinions; any check of the D.C. Bar's current pages.

## Additional sources checked December 16, 2026

[conduct-2015](references/conduct-2015.md) · [discipline-2016](references/discipline-2016.md) — Historical Rule XI and its later deletion order, plus conduct materials on imputation, safekeeping and communications. Read the March 1, 2016 deletion first and confirm all later amendments. Use [the 2015 order](references/conduct-2015.md) for the historical texts of Rules 1.10, 1.15 and 7.1. The current compilations remain external.

Only judicial writings or court rules from the linked publications are included. Third-party summaries and annotations are excluded. Check the original text, extraction and later amendments before relying on this copy.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[D.C. Bar Ethics Opinion 388](https://www.dcbar.org/for-lawyers/legal-ethics/ethics-opinions-210-present/ethics-opinion-388) — For generative AI use, check retention, access and reuse of client information against D.C. Rules 1.1 and 1.6. Obtain the current rules separately from the D.C. Bar and distinguish this advisory opinion from the court’s Rule 49 opinions. The Bar restricts republication.

## Opinion reuse review

[D.C. Court of Appeals UPL Committee Opinion 20-08](https://www.dccourts.gov/sites/default/files/matters-docs/rule49_opinion20-08.pdf) — Opinion 20-08 addresses notices of bar status under former Rule 49(c)(8). The court’s archived UPL materials and promulgation orders provide historical guidance, with scanned pages requiring visual verification. D.C. Bar publication restrictions leave the full current conduct and disciplinary compilations and the Bar’s separate ethics opinions external.

## Authority and scope review

[D.C. Court of Appeals, M-250-15](https://www.dccourts.gov/sites/default/files/2017-06/M-250-15.pdf) — The court publication contains all 22 Rule XI section headings for January 31, 2016. Apply the March 1 deletion of § 19(f) and verify later orders before using any provision. The 2015 conduct texts supplement the 2025 orders. Only court committee Rule 49 opinions are bundled. Consult the Bar’s separate conduct opinions online.

## December 20, 2026 source review

**Comparison.** [Rule XI § 8](https://dcbar.org/about/who-we-are/rules-and-bylaws/rules-governing-the-district-of-columbia-bar/rule-xi-disciplinary-proceedings) — The Bar publication and 2016 extract agree on the 20-day petition answer period in § 8(e), subject to extension. Check service under § 8, default under (f) and controlling court orders before calculating a date. Other sections remain unreconciled.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/conduct-orders.md) · lines 16, 172 |
| Current clients | [Rule 1.7](references/conduct-orders.md) · line 26 |
| Safekeeping | [Rule 1.15](references/conduct-2015.md) · line 401 |

Selected orders only. Verify the full current provisions.

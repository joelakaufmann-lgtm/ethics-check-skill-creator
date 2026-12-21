# Hawaiʻi build notes

**Complete by category, December 12, 2026.** The skill includes conduct rules, admission and related court rules, disciplinary procedure and Board opinions. This describes coverage. Verify the version in effect on the relevant date, especially for trust accounting and discipline.

## Sources and editions

The three court PDFs came from new manual browser saves on December 12. The [Judiciary directory](https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt) also lists separate instruments. Filenames and hashes identify the copies used.

| Publication | Contents and limits | SHA-256 |
|---|---|---|
| [Exhibit A, HRPC](https://www.courts.state.hi.us/wp-content/uploads/2024/09/hrpcond_ada.pdf) | 104 pages. Preamble, Scope, 57 rules, committee comments and amendment notes through changes effective January 1, 2026. Latest page release 12/25. | `2c23837aed79b774285dc95076c3dc62df5e55427c76bc935f9567d5880f4c24` |
| [Rules of the Supreme Court](https://www.courts.state.hi.us/wp-content/uploads/2025/07/rsch_ada.pdf) | 130 pages. Latest page release 06/26. Rule 2 and its 27 numbered sections are in the discipline reference. The remaining 25 rule numbers and appendix are in the admission reference. | `28dbec8404a6d8a5bad8d61f8fd89758657b759c1a1ac6690aa78af7aaf590aa` |
| [Exhibit A-2, Board rules](https://www.courts.state.hi.us/wp-content/uploads/2024/09/rdb_ada.pdf) | 24 pages. All 33 rules with amendment notes. Latest page release 12/25. | `4c17022cf8b5fb4e4cd9a98276709dea131fc95f85e5de87ecb16fa845ab5f36` |
| [Disciplinary Board formal opinions](https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/) | Index retrieved December 12. Its 22 entries include 19 linked PDFs, one joint document for 18 and 22, and three deletions. Each section of [the texts](references/opinions-full.md) links to its PDF with its own digest. | `167458c53c44dcce85f58e62056448cd6382c037ce1e33a4add7eba2d6785583` |

## Interpretation and remaining work

- The HRPC cover attributes comments to the committee and says they do not bind courts. The [Board publication](https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/) describes formal opinions as binding on members and identifies disciplinary consequences. Compare the advisory language in RSCH 2.4(e)(7) and Board Rules 3(c) and 8(b). Verify controlling authority before assigning weight.
- The Board compilation’s cover stops at January 1, 2023. The amendment notes for Rules 8 and 22 state an October 23, 2025 effective date. The [Board order in DB No. 25-8001](https://dbhawaii.org/wp-content/uploads/250712-Order-Amending-DB-Rules-22-and-8b.pdf) gives June 26, 2025 for 8(b) and 22. Check which order controls. The text preserves the PDF’s dates, including July 21, 2026 under RSCH 2.8.
- The RSCH PDF repeats versions and portions of Rule 15. Obtain the [separate July 2026 judicial disclosure order](https://www.courts.state.hi.us/wp-content/uploads/2026/07/2026_rsch15am_ada.pdf) listed in the earlier directory review. Check forms in the original. The separate Rules Governing Trust Accounting and Board of Bar Examiners procedures are also outstanding. HRPC 1.15(a) explicitly points to Rule 4 of the trust accounting rules.
- The [index](references/opinions-index.md) preserves deletion and supersession notes for 35, 39 and 49. Check updated law before relying on older opinions. No. 50, page 2, actually prints “1.17” in the conflicts paragraph. Compare HRPC 6.5(a)(1) directly. Informal advice, case law and statutes are outside this skill.

## Collection and reproduction

The [state access terms](https://portal.ehawaii.gov/page/terms-of-use/) preclude automated access to the Judiciary site. Prior automated test copies were excluded. Use browser saves for updates. This build reproduces the Supreme Court’s public rule publications, with the committee comments identified separately.

The Board is a separate publisher. Fresh requests for its index and the 19 linked PDFs were spaced at least 20 seconds apart. The [disclaimer](https://dbhawaii.org/disclaimer/) concerns reliance. The site footer reserves rights. As with the Ohio build, the basis for including these formal texts is the Supreme Court Board’s official publication function under RSCH 2.4(e)(7). No express redistribution license was identified. Review rights before external distribution and use links only if needed. The software license supplies no additional rights to third-party material.

## Reproduction and checks

Run `tools/build_hi.py` and `tools/build_hi_opinions.py` on the dated local source folder, then generate instructions with `tools/build_skillmd.py` and `tools/jurisdictions/hi.py`. The tools README describes inputs and replay.

- Poppler extracted columns in reading order. The builders remove page furniture, restore the HRPC font’s ʻokina and add navigation headings. All three numbered sequences matched the contents. A separate whole-document comparison found equal normalized word counts by word after removing headings and page furniture. This check cannot establish reading order.
- Compared the operative text of HRPC 1.6, 1.7 and 1.15 against separately cropped columns on PDF pages 22, 27 and 56, ignoring whitespace. Inspected the page images. Twelve opinions used PDF text. Tesseract OCR of seven scans (31, 32, 36, 40, 44, 47 and 48) was checked against all eight images. The reviewed transcripts include corrections to citations, date lines and reading order. Use the images for exact typography and signatures.
- Tested retrieval for concurrent conflicts and the need for separate accounting rules. No independent legal review, exhaustive amendment search or full line-by-line comparison was performed.

## December 20, 2026 source review

**Publication.** [Trust accounting Rule 4(c)](https://www.courts.state.hi.us/wp-content/uploads/2024/09/rgta_ada.pdf#page=5) — The separate court publication measures six years from the later of completion of employment or the last account transaction. Check its record categories and amendments alongside HRPC 1.15 and RSCH 11. The separate publication remains external.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1535 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1980 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 4883 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Disciplinary Board order DB No. 25-8001](https://dbhawaii.org/wp-content/uploads/250712-Order-Amending-DB-Rules-22-and-8b.pdf) — The order gives June 26, 2025 for Rules 8(b) and 22. The compilation gives October 23. Check the governing date and the strikeout on page 4. Court texts remain the December 12 browser editions.

On December 20, 2026 the builders reproduced all five base files byte for byte from three manually saved court PDFs, the Board list, 19 opinion PDFs and reviewed OCR. The separately retrieved Board list matched the archived listing for all 22 entries, including the joint document and three deletions. The linked opinion PDFs were not downloaded again. No automated Judiciary requests were made. The [order review](references/order-review.md) maps all 57 conduct rules and distinguishes adoption, signature, filing, publication and effectiveness. The trust accounting publication and later Judiciary orders still require separate review.

Run `python3 tools/replay.py ARCHIVE hi` with the saved materials under `ARCHIVE/hi/src`. Add the two Board publications named in the review to that directory. Run `python3 tools/build_western_refresh.py hi ARCHIVE/hi/src example-skills/ethics-check-hi/references --check`. Inspect the original deletion marks if the order or its hash changes.

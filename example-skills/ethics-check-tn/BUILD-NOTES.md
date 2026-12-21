# Tennessee build notes

**Complete by category, December 16, 2026.** Conduct, admission, discipline and published Board opinions are represented. Verify the law for the relevant date. The publication dates and status labels do not certify currency.

## Sources and limitations

- [Court rules directory](https://www.tncourts.gov/court-rules/212). The [conduct reference](references/rpc.md) now uses the Court's own Rule 8 publication, including comments and 59 RPC headings. The last amendment entry is November 15, 2022. The new RPC 1.6, 1.7 and 1.15 passages match the prior edition's letters and digits, including comments.
- [Admission, licensing and CLE](references/admission-discipline.md). Rules 6, 7, 19 and 21 include all 17 licensing articles and nine CLE sections. The Rule 7 history includes November 13, 2026. Check the [Board of Law Examiners](https://tnble.org/rules-policies/) for separate policies, instructions and current forms.
- [Disciplinary enforcement](references/disciplinary-procedure.md). Rule 9 includes §§ 1–37 and the December 4, 2026 amendment history. For registration check §§ 10.8(d), 10.11(a)–(d) and 27.7(d) against the relevant year. The separate signed order and incorporated statutes are outside this collection.
- [Board of Professional Responsibility](https://www.tbpr.org/for-legal-professionals/formal-ethics-opinions). The December 9, 2026 [index](references/opinions-index.md) and [texts](references/opinions-full.md) preserve all 204 listed entries from 1980–2025, 41 marked Vacated or Withdrawn. The supplement to 80-F-1 is separate. Both entries for 2017-F-163 now link to the [August 23, 2019 vacatur](https://docs.tbpr.org/pub/inre-petition-to-stay-the-effectiveness-of-formal-ethics-opn%202017-f-163.pdf), including the entry lacking a status label. Always check for later action and distinguish formal from advisory opinions under § 5.4.

## Collection and reproduction

The Court's public rule pages were read in Chrome. Its robots file did not restrict these pages. Its [privacy policy](https://www.tncourts.gov/privacy-policy) concerns visitor data. The Board's official opinion pages were retrieved individually on December 9. The Board reserves copyright. The privacy policy, disclaimer and robots file reviewed then showed no restriction on these opinion pages. The text extraction preserves listed status and uses hyphens in place of list numbering. The basis for inclusion is the Board's official publication role under Rule 9, § 5.

No express license to redistribute third-party materials was identified. The software license supplies no additional rights. Retain issuer attribution and switch to links if an issuer objects.

## Reproduction

The December 16 court references identify each URL, filename and SHA-256. For HTML, save the rendered body.innerText in UTF-8 without an added newline. The builder verifies the original digest, strips the menu and footer, normalizes spaces and adds navigation headings. Use the original for automatic list markers, attachments and layout. The December 9 opinion list file tbpr_feo.html has SHA-256 5d1570848cd52386e56225fd7b7278f792a6642ace2dea03988ad76f5bc74700.

Use tools/build_tn.py with tbpr_feo.html, ops/NNN.html in list order and court-20261216/ (r6.txt, r7.txt, r8.txt, r9.txt, r19.txt and r21.txt) in the private source folder. tools/build_south.py handles the new court publications. Supply that source folder and a separate references output folder to the builder. Regenerate SKILL.md from tools/jurisdictions/tn.py using tools/build_skillmd.py. For verification use tools/replay.py with the archive root and tn. The tests cover reference structure and selected issue paths. No independent legal review, exhaustive order search or live case history check was performed.

## December 16, 2026 source check

[Board opinion archive](https://www.tbpr.org/for-legal-professionals/formal-ethics-opinions) — The Board entries for 2017-F-163 disagree on status. The Supreme Court vacated the opinion in M2018-01932-SC-BAR-BP. Both records now flag that action. Check later Rule 9 orders before calculating a deadline.

## December 20, 2026 source review

**Comparison.** [Supreme Court disposition](https://docs.tbpr.org/pub/inre-petition-to-stay-the-effectiveness-of-formal-ethics-opn%202017-f-163.pdf#page=1) — The court vacated 2017-F-163 on August 23, 2019. A search hit is historical. Check the applicable prosecutor disclosure rule and subsequent orders independently.

| Topic | Local starting line |
|---|---|
| Confidentiality | [RPC 1.6](references/rpc.md) · line 405 |
| Current clients | [RPC 1.7](references/rpc.md) · line 517 |
| Safekeeping | [RPC 1.15](references/rpc.md) · line 1205 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Supreme Court decision, p. 14](https://docs.tbpr.org/pub/inre-petition-to-stay-the-effectiveness-of-formal-ethics-opn%202017-f-163.pdf#page=14) — The full decision now accompanies both vacated 2017-F-163 entries. Check its qualifications on prosecutor disclosure. The Board archive stops in 2025.

### Publication checks · December 20, 2026

- Rebuilt all five earlier references byte for byte, including 59 RPC headings, six court publications and 204 entries. The Board marked 41 vacated or withdrawn. Check the withdrawal of 2025-F-172 on April 21, 2025 separately from the two records of 2017-F-163. The live list could not be downloaded directly.
- Added the [14-page judicial decision](references/prosecutor-disclosure.md) from the Board’s court PDF. The verification checks the docket, page count, both archived records, vacatur and qualified conclusion. Read the Court’s discussion of timing and scope on pp. 11–14 with RPC 3.8(d). The 2019 decision does not resolve subsequent changes.

### Reproduction

Use the six archived texts in `court-20261216/`, `tbpr_feo.html`, `ops/001.html` through `ops/204.html` and the linked Supreme Court decision as `vacatur.pdf`.

Use a dedicated input folder containing those sources only. The builder checks the SHA-256 inventory of relative filenames and file digests. Run `python3 -I tools/build_southeast_refresh.py tn INPUT example-skills/ethics-check-tn/references --check` with Poppler available. To stage a new copy, omit `--check` and supply a new destination.

# ethics-check-me — Build Notes

**Status: Complete by category, December 17, 2026.** The directory and this record use the same test. The skill includes conduct rules, admission rules, disciplinary procedure and Professional Ethics Commission opinion texts. The package contains 228 opinion bodies and a research guide linked to the recovered text of Opinion 221.

The December 9 build called the skill Partial because of the missing text, external follow-ups and character damage. The archive review below supersedes the initial search results. The December 17 review reconciled the rating against the actual files and the live index. No missing opinion was inferred from its title or counted as a text.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | State of Maine Judicial Branch, https://www.courts.maine.gov/rules/text/mr_prof_conduct_plus_2023-09-28.pdf, headed "Last reviewed and edited September 28, 2023 / Including amendments effective September 28, 2023" | Preamble and 61 rule headings (Rule 1.17 abrogated, Rule 2.2 reserved), comments, reporter's notes, advisory notes |
| `references/disciplinary-procedure.md` | https://www.courts.maine.gov/rules/text/m_bar_r_plus_2025-07-14.pdf, headed "Last reviewed and edited July 14, 2025 / Includes amendments effective July 10, 2025" | Maine Bar Rules 1 to 33 with reporter's notes |
| `references/admission-discipline.md` | https://www.courts.maine.gov/rules/text/m_bar_admiss_r_only_2025-03-15.pdf, headed "Last reviewed and edited March 10, 2025 / Includes amendments effective March 15, 2025" | Maine Bar Admission Rules, 20 rule headings |
| `references/opinions-index.md` | Board of Overseers of the Bar, https://www.mebaroverseers.org/attorney_services/ethics_opinions.html | 229 rows: number, title, date, status note, "Enduring Ethics Opinion" column, address |
| `references/opinions-full.md` | https://www.mebaroverseers.org/attorney_services/opinion.html?id=<id>, one page per opinion | 229 sections; 228 with text |

The original five sources were retrieved 2026-12-09 with `curl`, one request at a time, client name `Mozilla/5.0 (compatible; research-client)`. PDFs: embedded text via `pdftotext -layout`; page numbers removed; markers added. Opinion pages: converted to plain text; navigation and footer removed.

## Rights check (2026-12-09)

- `www.courts.maine.gov` and `www.mebaroverseers.org`: neither serves a robots file (both answered 404).
- The rules are rules of the Maine Supreme Judicial Court, published by the court.
- The opinions are issued by the Professional Ethics Commission, which Maine Bar Rule 8 establishes within the Board of Overseers of the Bar; the Board is created by the court's rules. Each opinion page is headed "Issued by the Professional Ethics Commission". The issuer is a court body, so the opinions are bundled.
- The Board's pages carry the footer "Copyright © 2013 All rights reserved." and link to Maine.gov's site policies (https://www.maine.gov/portal/policies/index.html). The policies read (privacy, linking, content disclaimer) contain no restriction on reuse or on automated access. The footer also says that if the site conflicts with the rules "the rules prevail".
- `www.maine.gov/robots.txt` disallows `/tools/whatsnew/`. The "Enduring Ethics Opinion" documents are served from `https://www.maine.gov/tools/whatsnew/attach.php?id=...`, so they were **not** fetched.

## Known gaps and cautions

1. **Character damage.** Two earlier editions supported the limited restorations below. Lost characters, including section signs, may still affect a quotation or a citation.
2. **Opinion 221.** The [research guide](references/opinion-221.md) compares four matching captures with the current blank body and identifies two discrepancies with primary law. Confirm treatment after publication.
3. **Attachments.** The [archive table](references/opinion-updates.md) gives the Board row, historical attachment and a page-specific research check for every link. The raw documents remain external.
4. **Vacated opinions.** Five opinions are marked "Vacated by Opinion #N" in their titles (#121, #126, #146, #206, #214). Their text is still bundled, with the note kept in the heading and in the index's status column.
5. Opinions issued before August 1, 2009 apply the former Code of Professional Responsibility.
6. Not on file: Maine statutes (Title 4 M.R.S.), Board regulations and case law.
7. The Board's site also carries its own web copy of the conduct rules, labelled "Including amendments through November 1, 2014". It is older than the court's PDF and was not used.
8. The conduct rules' table of contents lists Rule 1.17 but not Rule 1.17A; both are in the text.

## December 9 verification

- Conduct rules: all 60 rule numbers in the table of contents matched a heading in the text; one extra heading (1.17A) is in the text only.
- Maine Bar Rules: headings 1 to 33 found in order. Bar Admission Rules: all 20 numbers in the "Table of Rules" matched.
- Opinions: the list is numbered #1 to #229 without a gap; every list row has a page; the title and date on each page matched the list row (229 of 229).
- The court's rules page lists "Recent rule amendments" (2025 Me. Rules 01 to 08, 2026 Me. Rules 01 to 04); by their file names none amends the Rules of Professional Conduct. 2025 Me. Rules 07 (Maine Bar Rules, effective July 10, 2025) is the amendment the bundled Bar Rules edition names.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison of each rule against the amendment orders; any check of the opinions against PDF originals.

## Catch-all questions

- Issuer of opinions: Professional Ethics Commission of the Board of Overseers of the Bar (court body). Advisory; admissible under Maine Bar Rule 8(e).
- Citation forms seen in the sources: "M.R. Prof. Conduct 8.4(c)", "M. Bar R. 5(a)", "M. Bar Admission R. 11", "Opinion #227", "Maine Professional Ethics Opinion No. 189 (2005)".

## Audit and supplements · December 17, 2026

- [Judicial Branch rule list](https://www.courts.maine.gov/rules/index.html). Chrome downloads of the three linked core editions matched the December 9 PDFs byte for byte. The [conduct](references/rpc.md), [discipline](references/disciplinary-procedure.md) and [admission](references/admission-discipline.md) copies have 61, 33 and 20 rule headings respectively. Edition labels still control. Verify any intervening orders before reliance.
- Compared the [live Commission index](https://www.mebaroverseers.org/attorney_services/ethics_opinions.html) with [all 229 entries](references/opinions-index.md) by identifier, title, date, follow-up column and source record ID. The [opinion file](references/opinions-full.md) has 229 numbered sections. Only 228 contain text. The [March 13, 2020 page for 221](https://www.mebaroverseers.org/attorney_services/opinion.html?id=2261243) still contains no opinion body. No substitute was inserted. Five vacated opinions remain for history. At that stage all 54 labeled entries still needed separate verification. The protected attachment path was not accessed. The December 9 character damage warning remains.
- Added the [Maine Assistance Program rules](references/assistance.md) from the [April 2025 court edition](https://www.courts.maine.gov/rules/text/mr_map_2025-04-11.pdf) and [Lawyers’ Fund rules](references/client-protection.md) from the [April 2019 edition](https://www.courts.maine.gov/rules/text/mrlfcp_2019-04-24.pdf). Chrome retrieved the court PDFs. Only court-promulgated text is included, with the tables of contents omitted. The first includes the preamble and ten rules. The second has eighteen headings, including reserved Rule 16. Check the PDF for joined words.
- Replay the original collection with `tools/build_me.py`. The supplements come from `tools/build_me_wy4.py`, which verifies PDF digests and checks rule order. The review did not compare every opinion with a separate signed original.

## Coverage reconciliation

[Maine Board of Overseers of the Bar, Commission index](https://www.mebaroverseers.org/attorney_services/ethics_opinions.html) — All four categories are present. The live page for Opinion 221 is blank. Use the recovered archive and check the 54 labeled entries, the additional #226 PDF and five vacaturs before relying on individual opinions. The assistance program and client protection fund have separate rules.

## Archive verification · December 17, 2026

- **Opinion 221.** The article from its heading through footnote 4 matches byte for byte in the November 2020 and October 2022 series and the January 2021 and December 2022 single-opinion captures. The matching 18,559 bytes have SHA-256 `0d35267c30f661dc4fcca7e5bfa6db57882dddc1dca1283335dff6894e47bb73`. See [all four copies](references/opinion-221.md). The May 2024 capture and the live edition lack the body. That omission alone establishes neither withdrawal nor continuing authority.
- **Maine attachments.** Compared all 229 entries with the Board index and verified 55 archived PDF captures against their Internet Archive catalogue digests. The 54 labeled rows point to 51 distinct files. The unlabeled link under #226 adds a 52nd distinct file, for 145 pages in all. It supplies four footnotes missing from the HTML on insurance, authentication, deposits and retention. The PDF for #216 is another copy of that opinion. The pairs #77/#86, #151/#170 and #183/#194 each share a document. The June label under #61 says #85, but the PDF discusses #61, #30 and #98. Match the subject and linked file before drawing conclusions.
- **Punctuation.** Compared the December individual bodies with the Board’s [November 2020](https://web.archive.org/web/20201112003625/https://www.mebaroverseers.org/attorney_services/opinion.html) and [October 2022](https://web.archive.org/web/20221011052935/https://mebaroverseers.org/attorney_services/opinion.html) collections. For common opinions through #223 other than #221, required identical ASCII letter and digit sequences. Only a single question mark between those characters could change and only where both earlier copies agreed on one approved mark. The edits restore 1,713 apostrophes, 29 em dashes and four ellipses in 186 bodies. All other characters in the 228 existing bodies are unchanged. Check the remaining ambiguous marks, missing symbols and titles manually.
- **Reproduction.** The archive was consulted independently of the restricted Maine.gov attachment path. The Board’s footer reserves rights. The December 9 rationale for the 228 existing texts was the Commission’s public role under Bar Rule 8. No blanket redistribution permission was verified. New material consists of original analysis, locators, metadata and the limited punctuation corrections. The archive HTML and attachment files stay outside the public package. See the repository’s `tools/maine_archive.py`, `tools/maine-marks.json`, `tools/maine-attachments.csv` and `tools/build_me_attachments.py` for checksums and replay.

## Source recovery

[Maine Professional Ethics Commission, Opinion 221, March 13, 2020](https://web.archive.org/web/20210116212933/https://www.mebaroverseers.org/attorney_services/opinion.html?id=2261243) — Four archived copies agree through footnote 4. Check government service, consent and supervision in both directions. The live page is blank. The Board’s 54 labeled attachment rows cover 51 distinct PDFs. A further unlabeled link under #226 supplies four footnotes.

## December 20, 2026 source review

**Comparison.** [Board Opinion 206](https://www.mebaroverseers.org/attorney_services/opinion.html?id=469412) — The Board confirms vacatur by 211 on December 12, 2012. The index flags 121, 126, 146, 206 and 214 as vacated. Keep the archival copy of 221 separate from live authority. Later treatment of 221 and attachment rights remain open.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1722 |
| Current clients | [Rule 1.7](references/rpc.md) · line 2259 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 5452 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Maine Evidence Rule 502](https://www.courts.maine.gov/rules/text/mr_evid_only_2018-06-29.pdf) — For shared communications, check the persons covered by Rule 502 and the exceptions. Civil Rule 26 separately addresses inadvertent production.

Rebuilt the conduct, bar and admission compilations and retained the Board opinion archive. The separately recovered Opinion 221 and vacatur checks remain necessary. The old review dates printed on the compilations still matter.

[December 20 comparison and supplementary sources](references/source-review.md) · Confirm who received the communication and in what capacity. For disclosure during discovery, record notice, preservation and return steps before assessing waiver. The November 1, 2026 evidence amendment reviewed here addresses Rule 902.

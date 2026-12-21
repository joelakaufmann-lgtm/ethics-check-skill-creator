# ethics-check-oh — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_oh.py`, `tools/jurisdictions/oh.py`). **Status: Complete** for rules, bar governance and discipline rules, and advisory opinions. Statutes and case law are not on file.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Supreme Court of Ohio, "Ohio Rules of Professional Conduct (Effective February 1, 2007; as amended effective January 1, 2026)", https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/ProfConduct/profConductRules.pdf | Embedded PDF text via `pdftotext -layout`; page numbers removed; rule markers added | 59 rule headings (Rule 2.2 is reserved), comments, and the Court's comparison notes |
| `references/disciplinary-procedure.md` | Supreme Court of Ohio, "Supreme Court Rules for the Government of the Bar of Ohio", https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/govbar/govbar.pdf | Same | Gov.Bar R. V and Appendix II (Procedural Regulations of the Board of Professional Conduct) |
| `references/admission-discipline.md` | Same publication | Same | Gov.Bar R. I-IV, VI-XX and the remaining appendices |
| `references/opinions-full.md` | Ohio Board of Professional Conduct advisory opinions, https://www.ohioadvop.org/ | One PDF per opinion, `pdftotext -layout` | 465 opinions, 1986 through 2026-03 |
| `references/opinions-index.md` | The Board's "Advisory Opinion Status List" (stated as updated through April 30, 2025), https://www.ohioadvop.org/advisory-opinion-status/, plus the Board's 2025 and 2026 year pages | Status and comments copied from the list; syllabus taken from each opinion | 467 rows |

## Rights check (2026-12-09)

- Rules: adopted and published by the Supreme Court of Ohio.
- Advisory opinions: issued by a board of the Supreme Court under Gov.Bar R. V, Section 2(D). No terms of use were found on ohioadvop.org or bpc.ohio.gov; the footer of bpc.ohio.gov reads "© 2026 Ohio Board of Professional Conduct". Neither site's robots file restricts the opinions. The opinions were bundled on that basis. If the Board objects, replace the text with links.

## Known gaps and cautions

1. **Two opinions have no text:** 1987-02 and 2017-08. The Board's links for them returned "not found". They are in the index with their status.
2. **Status is as of April 30, 2025.** Opinions 2025-03 and 2026-01 through 2026-03 were found on the Board's year pages and are marked "(not on status list)". Any status change after April 30, 2025 is not reflected.
3. An opinion can carry several designations; the index joins them with semicolons in the order the Board lists them.
4. The Board's subject index (https://www.ohioadvop.org/advisory-opinion-index/) is not reproduced.
5. Ten opinions were retrieved from the link given in the Board's subject index because the link in the status list was broken.
6. Not on file: Ohio Revised Code provisions, the Supreme Court Rules of Practice, the Code of Judicial Conduct, and case law.

## Verification

- 59 rule headings found against 60 table-of-contents entries; the one without a heading is Rule 2.2, which the table of contents marks as reserved.
- Opinion sections: 465; index rows: 467 (the two extra are the opinions with no text).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: a line-by-line comparison of extracted text against the PDFs. Layout extraction can misplace footnotes and multi-column text; read the official PDF when exact wording matters.

## December 20, 2026 source review

**Publication.** [Board status list](https://ohioadvop.org/advisory-opinion-status/) — The list remains dated April 30, 2025. It treats 87-002 as former judicial code material and links withdrawal of 93-009 to 2017-8. Neither missing opinion has a verified body here. Do not infer present status from a missing flag.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1410 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1750 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 3756 |

Check the applicable edition and later amendments.

## U.S. rebuild

[2026-Ohio-3835](https://www.supremecourt.ohio.gov/rod/docs/pdf/0/2026/2026-Ohio-3835.pdf) — Gov.Bar VI(4)(D) was adopted in August 2026 for July 1, 2027. The action did not approve the accompanying proposal for (C).

Both Supreme Court compilations were rebuilt. The civil selection retains the separately identified staff notes. The archive still lacks the texts for 1987-02 and 2017-08.

[December 20 comparison and supplementary sources](references/source-review.md) · Distinguish the September 30 publication from the effective date. For inadvertently produced materials, read Civ.R. 26(B)(6)(b) and check the governing privilege and waiver law independently.

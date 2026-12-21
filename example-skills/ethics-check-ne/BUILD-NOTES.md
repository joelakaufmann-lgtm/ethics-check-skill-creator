# ethics-check-ne — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ne.py`, `tools/jurisdictions/ne.py`). **Status: Complete, with gaps in the opinions.** Conduct rules, discipline rules, admission rules and ethics advisory opinions are all bundled; 23 of the 290 listed opinions have no text here (see Known gaps).

## Sources

All from the Nebraska Judicial Branch, https://nebraskajudicial.gov , retrieved 2026-12-09 with `curl`, one request at a time.

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Nebraska Supreme Court Rules, Chapter 3, Article 5, https://nebraskajudicial.gov/supreme-court-rules/chapter-3-attorneys-and-practice-law/article-5-nebraska-rules-professional-conduct (printer-friendly version `/book/export/html/8800`) | Revisor's note, preamble, scope, 57 sections (§§ 3-501.0 to 3-508.5; § 3-507.5 is "[Reserved.]") with comments |
| `references/disciplinary-procedure.md` | Chapter 3, Article 3, Discipline Procedures for Lawyers (`/book/export/html/8748`) | Preface, definitions, 28 sections (§§ 3-301 to 3-328) |
| `references/admission-discipline.md` | Chapter 3, Articles 1, 9, 10 and 12 (`/book/export/html/8711`, `8896`, `8904`, `8928`) | Admission (30 sections), trust fund requirements (7), unauthorized practice of law (21), in-house counsel (4) |
| `references/opinions-index.md`, `references/opinions-full.md` | "Lawyer Ethics Opinions", https://nebraskajudicial.gov/administration/professional-ethics/attorney-discipline-ethics/lawyer-ethics-opinions (15 list pages) and the PDF linked from each row | 290 rows indexed; 267 opinions in full text, 1968 to 2026 |

Edition: the rules pages print no edition or "current through" date. Article 5 is headed "Adopted June 8, 2005, effective September 1, 2005. Renumbered and codified as §§ 3-501.0 to 3-508.5, effective July 18, 2008"; the latest amendment date printed in it is March 25, 2020. The court's rule-amendment orders were not checked.

Method: rules converted from the site's printer-friendly page markup with `tools/common.py` `html_to_text`; opinions from the embedded PDF text with `pdftotext -layout`. Markers added; nothing reworded.

## Rights check (2026-12-09)

- `robots.txt` read first: it restricts only administrative, search and login paths, not the rules, the opinion list or the opinion files.
- The rules are rules of the Nebraska Supreme Court.
- The opinions are issued by the Lawyers' Advisory Committee, whose members the list page describes as attorneys appointed by the Nebraska Supreme Court (see also § 3-305), and are published on the court's own site. They were treated as the work of a court body.
- The site footer reads "© 2026 Nebraska Judicial Branch". No terms-of-use page was found on the site; its footer links only a privacy policy on another state site, which was not read.
- nebar.com (Nebraska State Bar Association): only `robots.txt` was read. Nothing was taken from it.

## Known gaps and cautions

1. **18 opinions are scanned PDFs with no text layer** (11-02, 11-01, 10-06 to 10-01, 09-10 to 09-05, 94-5, 89-1, 75-1, 71-4) and **5 rows have no file on the list page** (81-4, 81-3, 76-14, 76-9, 74-11). They are indexed with that note and no text. No character recognition was attempted.
2. **No opinion status.** The publisher gives none. Its list page warns that opinions before the September 1, 2005 revision "have not necessarily been revised to fit the current Rules". Most bundled opinions are older than that.
3. Opinion numbers 12-11 and 81-1 each appear twice on the list with different files; both files are bundled, the second under a heading that carries its file name.
4. Bold type marks the black-letter rule on the site; it is not carried over. Two tables (one in Article 1, one in Article 3) are flattened to one cell per paragraph. Links inside the text are dropped, their words kept.
5. Bare numeric lines were removed from opinion text as page numbers; a line consisting only of a number that was real content would also have been removed.
6. Not on file: Chapter 3 Articles 2, 4 (MCLE), 6, 7, 8 (State Bar Association) and 11 (succession planning); statutes; case law.

## Verification

- Article 5: the section headings found (57) match the runs announced by the eight group headings ("§§ 3-501.1 to 3-501.18" and so on) plus § 3-501.0; none missing, none extra. Articles 1, 3, 9, 10 and 12: section numbers are unbroken runs.
- Opinions: 290 list rows = 267 text sections + 18 scanned + 5 without a file; all 285 file downloads returned HTTP 200.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison with the court's amendment orders; reading each opinion for later withdrawal or modification.

## December 20, 2026 source review

**Comparison.** [Opinion 81-1, first PDF](https://nebraskajudicial.gov/sites/default/files/opinions/81-1_0.pdf) — This PDF and the [second file](https://nebraskajudicial.gov/sites/default/files/opinions/81-1_1.pdf) both address membership in a nonprofit. The foreclosure summary is mismatched. Do not attribute it to either file. Of 290 rows, 267 have text, 18 lack a text layer and five lack a PDF.

| Topic | Local starting line |
|---|---|
| Confidentiality | [§ 3-501.6](references/rpc.md) · line 374 |
| Current clients | [§ 3-501.7](references/rpc.md) · line 441 |
| Safekeeping | [§ 3-501.15](references/rpc.md) · line 997 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Nebraska discovery rule](https://nebraskajudicial.gov/supreme-court-rules/chapter-6-trial-courts/article-3-nebraska-court-rules-discovery-civil-cases-effective-january-1-2025/%C2%A7-6-326-general-provisions-governing-discovery) — Use the current court page for § 6-326(b)(4)–(5). The older print export stops at 2022 and omits the 2025 privilege and production provisions.

Six fresh Chapter 3 exports rebuilt the core rules. The discipline text corrects the spelling of Attorney Services. The discovery selection uses the page showing the September 3, 2025 amendment. The privilege statute ends before the annotations.

[December 20 comparison and supplementary sources](references/source-review.md) · For an unexpected document, distinguish a recipient’s own knowledge from receipt of a formal notice. Compare the withholding and waiver provisions with Neb. Rev. Stat. § 27-503. The separate 81-1 opinion indexing issue remains open.

# ethics-check-ct — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ct.py`, `tools/jurisdictions/ct.py`). **Status: Complete by category, public-service opinions only.** Conduct rules with commentaries and all of Practice Book Chapter 2 (admission and discipline) are on file in full. Three Citizens’ Ethics Advisory Board rulings on government lawyers, representation and outside practice.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/bar-examiners.md` | [Bar Examining Committee](https://ctbaradmissions.jud.ct.gov/regulations) | Regulations with amendment dates flagged separately. |
| `references/rpc.md` | Official 2026 Connecticut Practice Book, https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf (linked from https://www.jud.ct.gov/pb.htm), printed pages 4 to 68 | Preamble, Scope, 60 rule headings (Rule 2.2 repealed), history notes, official Commentaries |
| `references/admission-discipline.md` | Same book, Chapter 2 (Attorneys), printed pages 117 onward | Chapter section list; Secs. 2-1 through 2-28B (37 sections) |
| `references/disciplinary-procedure.md` | Same book, Chapter 2, through printed page 169 | Secs. 2-29 through 2-83 (61 sections) |

Edition: the title page reads "OFFICIAL 2026 CONNECTICUT PRACTICE BOOK (Revision of 1998)". The Explanatory Notes say this edition contains amendments published in the Connecticut Law Journals dated June 24, 2025, and August 12, 2025.

Method: the Practice Book is printed in two columns. `pdftotext`'s reading-order mode misplaced some passages and removed line-end hyphens (turning "Section 1-" / "9 (c)" into "Section 19 (c)"), and cropping by column cut letters, so the text was rebuilt from word positions (`pdftotext -tsv`): left column, then right column, one line per printed line, hyphens kept. The build checks that no word is lost or repeated and that no left-column word crosses into the right column. Running headers and page numbers were removed. Paragraph spacing is not preserved; indented lines get three leading spaces.

## Rights check (2026-12-09)

- The December 9 review of https://www.jud.ct.gov/robots.txt reported access to the Practice Book. The December 20 check found agent-specific restrictions. Use the existing archive.
- The book carries the notice "© 2026 by the Secretary of the State, State of Connecticut" and is published by The Commission on Official Legal Publications. The rules and commentaries are court-adopted rules and are bundled on that basis. No licence terms for the book were found on the Practice Book page.
- **Not taken from the book:** the "Lawyers' Principles of Professionalism", which the Explanatory Notes say were "adapted here, with the permission of the Connecticut Bar Association".
- **Connecticut Bar Association opinions are not bundled.** The association's robots file sets "Crawl-delay: 120". Three requests were made (robots file and home page close together, before the delay was read; the opinions page 2 minutes later); a fourth, for the privacy policy page, was sent too soon and returned 403. No terms-of-use page was read, so the reuse position is unclear, and nothing more was requested. The opinions are written by the association's Committee on Professional Ethics, not a court body.
- **Statewide Grievance Committee advertising advisory opinions** (Sec. 2-28B): not located in this build.

## Known gaps and cautions

1. **No bar or advertising opinions.**
2. **Amendments effective January 1, 2027 are not included.** The Connecticut Law Journal notice of June 23, 2026 (https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf) lists amendments to Secs. 2-36, 2-38 and 2-47, adopted June 11, 2026. It lists no amendment to the Rules of Professional Conduct. Other 2026 notices on the Practice Book page (appellate rules) were not read.
3. Source oddities kept as printed: the heading of Rule 5.5 has no period after the number; Sec. 2-83 prints "af-ter" and "pur-suant" (confirmed against a rendered page image).
4. Other gaps include the rest of the Practice Book (including the Code of Judicial Conduct), the General Statutes, case law.
5. The division of Chapter 2 into two files at Sec. 2-29 is this skill's.

## Verification

- All 60 rules in the list printed before Rule 1.0 were matched, in order, to a heading whose words agree with the listed title; all 98 sections in Chapter 2's list likewise (the build fails otherwise).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the Connecticut Law Journal publications of the amendments; any check of bar opinion holdings.

## Public-service advisory rulings · December 16, 2026

[Three indexed rulings](references/opinions-index.md) and [their texts](references/opinions-full.md) cover 2013-2, 2014-7 and 2025-3. Consult the original links, issue dates and jurisdictional limits in the index. The statute treats the advisory decisions as binding on the Board until amended or revoked and as final decisions for appeal. Check statutory conditions, including the identity and good faith of anyone claiming a reliance defense. The 23 PDF pages are reproduced as extracted text without seals, signature images or graphic layout.

The project treats the Citizens’ Ethics Advisory Board rulings as official administrative rulings interpreting the ethics statute under [Conn. Gen. Stat. § 1-81(a)(3)](https://www.cga.ct.gov/current/pub/chap_010.htm#sec_1-81). The basis is the [Copyright Office Compendium § 313.6(C)(2), pp. 37–38](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf), which addresses government edicts including administrative rulings. This assessment is limited to the ruling text. It grants no rights to privately authored material or other website content. Check the statutory scope before using a ruling and consult the relevant bar and lawyer conduct rules separately.

Use the named originals and filenames in `tools/build_east33.py`. Rebuild into a new directory with `python3 -I tools/build_east33.py ct CAPTURES STAGE` and compare both files with the published references. Content checks cover the ruling text or source PDFs. They do not establish current status.

## December 16, 2026 source check

[Connecticut Bar Informal Opinion 25-4](https://www.ctbar.org/docs/default-source/publications/ethics-opinions-informal-opinions/2025-opinions/ethics-opinion-2025-4.pdf) — In a public agency setting, separate firsthand knowledge of misconduct from allegations and identify information covered by confidentiality. Compare Rule 8.3(a) and its exceptions with the committee’s factual assumptions. Read the original online because reuse permission remains unconfirmed.

## Opinion reuse review

[Connecticut Bar Informal Opinion 24-1](https://www.ctbar.org/docs/default-source/publications/ethics-opinions-informal-opinions/2024-opinions/ethics-opinion-2024-01-on-cba-letterhead.pdf) — The committee addresses Rule 3.7 in a child-protection matter involving a fundraising campaign. Test whether counsel would be a necessary witness and compare the exceptions. Consult the PDF online pending reuse clearance, and distinguish the separate advertising process in Practice Book § 2-28B.

## Authority and scope review

[Connecticut Advisory Opinion 2025-3](https://portal.ct.gov/-/media/ethics/advisory_opinions/2025/advisory-opinion-no-2025-3.pdf?rev=9dceed3d7cfa416692fc584758aee8d8&hash=E1BFCBC386C0797A0B0A1B9C30994EC0) — The Citizens’ Ethics Advisory Board considered a public agency attorney’s private mediation and document drafting. The package includes three rulings under § 1-81(a)(3) as official administrative decisions. Apply the lawyer conduct rules separately. Bar and advertising opinions remain external.

## December 20, 2026 source review

**Comparison.** [Office of State Ethics 2025-3](https://portal.ct.gov/-/media/ethics/advisory_opinions/2025/advisory-opinion-no-2025-3.pdf?hash=E1BFCBC386C0797A0B0A1B9C30994EC0&rev=9dceed3d7cfa416692fc584758aee8d8#page=1) — The September 18, 2025 date and subjects of private mediation and drafting agree with the index. Use the saved 2026 Practice Book and check the later publication notices. For outside work separate Rules 1.7 and 1.11 from state public ethics rulings 2013-2, 2014-7 and 2025-3. The court compilation could not be reconfirmed online.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 1246 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1575 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 3583 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Bar Examining Committee regulations](https://ctbaradmissions.jud.ct.gov/regulations) — Use the new [regulations file](references/bar-examiners.md) with the 2026 Practice Book. Check the August 17, 2026 education amendment and separate the January 1, 2027 discipline changes from the March 1, 2027 examination changes. The Practice Book was rebuilt from an archive.

### December 20, 2026

- Re-extracted the December 9 official Practice Book capture. Matched all 60 rule headings, including repealed 2.2, and 98 Chapter 2 headings. Rule 1.6(b) imposes a duty distinct from the discretion in (c). Check 1.7(b)(4) for written confirmation. Under 1.15 compare the advance-fee agreement in (d), third-party interest and distribution in (e)–(g), and IOLTA in (h). The [June 23 notice](https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf) requires a separate check of §§ 2-36, 2-38 and 2-47 for 2027. No new retrieval from www.jud.ct.gov given its crawler restrictions.
- Fetched the Committee's eleven panels, 69 article entries and two amendment PDFs from its separate admissions site. Compare Article VI-8 on candor and VIII on house counsel with Chapter 2. The displayed compilation does not establish every provision's effective date. Review the linked amendments visually. Keep future redlines separate from the operative provisions.
- Rebuilt the three public-service rulings and index from prior captures. Their public-sector scope does not supply private-practice bar opinions. Check later authority and the relevant issuer directly.
- Reproduce offline with Poppler and Python using `python3 -I tools/build_atlantic_refresh.py ct INPUTS example-skills/ethics-check-ct/references --check`. Supply `PB.pdf`, `pblj_8752.pdf`, `ct25.pdf`, `ct14.pdf`, `ct13.pdf`, the regulations HTML as `cb.html` and the August and March notices linked in the new file as `ct-amend.pdf` and `ct-changes.pdf`. Replace the destination and flag with a new directory to write all six files.

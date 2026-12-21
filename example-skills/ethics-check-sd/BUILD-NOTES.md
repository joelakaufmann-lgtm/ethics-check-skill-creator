# ethics-check-sd — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_sd.py`, `tools/jurisdictions/sd.py`). **Status: Complete by category.** Conduct rules, discipline, admission, State Bar and attorney-duty chapters are on file in full as the Legislature publishes them. The December 17 supplement adds one official Attorney General opinion on outside practice by full-time state’s attorneys. State Bar opinions remain external.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | South Dakota Legislature, Codified Laws, Appendix to Chapter 16-18, "South Dakota Rules of Professional Conduct", https://sdlegislature.gov/Statutes/16-18-A | 58 rule headings, Rule 1.0 to Rule 8.5 (Rule 2.2 "Reserved"), Preamble, Scope. No comments printed. |
| `references/disciplinary-procedure.md` | SDCL chapter 16-19, "Discipline of Attorneys", https://sdlegislature.gov/Statutes/16-19 | 80 section headings and Appendix A, Rules of Procedure of the Disciplinary Board of the State Bar of South Dakota. |
| `references/admission-discipline.md` | SDCL chapters 16-16, 16-17 and 16-18 (sections), https://sdlegislature.gov/Statutes/16-16 , /16-17 , /16-18 | 46, 14 and 50 section headings; Regulations of the Board of Bar Examiners and State Bar by-laws as printed in the appendices. |

Method: the Legislature's site is a script-driven page; the text was taken from the site's own data addresses (`https://sdlegislature.gov/api/Statutes/Statute/<chapter>`), one request per chapter with a generic client, and the HTML in each record converted to text with `tools/common.py`. Retrieved 2026-12-09. The State Bar of South Dakota's site links to the Legislature's page for the Rules of Professional Conduct.

## Rights check (2026-12-09)

- sdlegislature.gov: robots file disallows only a few image and viewer paths; the data addresses used are not among them. Statutes and court rules.
- statebarofsouthdakota.com: robots file allows all. Terms of Service (https://www.statebarofsouthdakota.com/terms-conditions/): a user agrees "not to modify, rent, lease, loan, sell, distribute or create derivative works based on the Service" and not to access the Service "by any means other than through the interface that is provided"; footer "All Rights Reserved". The ethics opinions are written by the State Bar, so they were not bundled or indexed, and no opinion page was downloaded. The bar's home page, terms page and opinions list page were each read once; the list page was fetched in the same step as the terms and nothing from it is reproduced beyond its address and the numbering form.

## Known gaps and cautions

1. **No State Bar ethics opinions**, for the rights reason above. Pointer in `references/opinions-index.md`.
2. **No edition date.** The Legislature's pages print none. The latest change seen in the rules' "Source:" notes is effective March 5, 2025 (Supreme Court Rule 25-06). On December 16, 2026, compared [Supreme Court Rule 25-06, pp. 1–2](https://ujs.sd.gov/media/gbfh2qrv/scrule_rsrc_20250305134719.pdf) to Rule 1.8(e). The gift provision, all three restrictions and the fee-shifting sentence appear in the codification. The order states immediate effectiveness on March 5, 2025. Later amendments still require a live check.
3. **No comments.** The Preamble and Scope mention Comments, but the appendix as published prints rule text only. Whether comments were adopted was not determined in this build.
4. **Oddity in the source data.** The record for the appendix (16-18-A) holds the appendix, then the sections of chapter 16-18, then the appendix a second time. The first copy was kept; it was checked to be identical to the appendix inside the chapter record. One "Source:" note reads "(Supreme 06)" where others read "(Supreme Court Rule 18-06)"; that is how the source prints it.
5. Not on file: case law; any State Bar material other than what the code prints.

## Verification

- All 58 rule numbers in the appendix's table of contents were matched to a heading in the text.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: section-by-section comparison of chapter tables of contents with body headings (repealed and transferred ranges are printed only in the tables of contents); exhaustive comparison against Supreme Court rule orders.

## Finding opinions · December 16, 2026

[Additional locators](references/opinion-locators.md) · [South Dakota State Bar year tabs](https://www.statebarofsouthdakota.com/ethics-opinions/). 148 opinion number lines across 34 year tabs with selected numerical rule clues. Reviewed the public publisher directory in Chrome. The earlier index is retained as a record of the base collection. Only factual identifiers, links or navigation clues are provided. Repeated links, topic headings, dates and withdrawal labels are search leads. Check each underlying PDF and current treatment separately. No opinion texts added.

Rebuild the supplement with `tools/build_west33.py SOURCE NEW_STAGE`. Input `sdy.json` SHA-256 `df6e0aeff77ad549d33d63c474aae2c41ddcd828866dba60e258d5ac691d2ba6`.

## December 16, 2026 source check

[Supreme Court Rule 25-06](https://ujs.sd.gov/media/gbfh2qrv/scrule_rsrc_20250305134719.pdf) — Compare all three restrictions and the fee-shifting language in Rule 1.8(e) with the March 5, 2025 order. Check later orders and obtain the relevant Bar opinion separately.

## Opinion reuse review

[South Dakota Ethics Committee 2023-05 and 2023-03](https://www.statebarofsouthdakota.com/ethics-opinions/) — For an out-of-state deposition, compare 2023-05 with the admission requirements of the forum. For sales-tax reserves from structured fees, check ownership under 2023-03 and Rule 1.15. The Bar restricts distribution of its materials.

## Authority and scope review

[South Dakota State Bar year tabs](https://www.statebarofsouthdakota.com/ethics-opinions/) — Use the 2025 tab to locate 2025-01 on conflicts in postconviction representations. Verify current and former client duties and the exact proceeding. Public redistribution of Bar opinion text remains restricted.

## Additional verification · December 16, 2026

[Attorney General Official Opinion 24-01, March 12, 2024](https://atg.sd.gov/OfficialOpinions/Official%20Opinion%2024-01.pdf) addresses full-time state’s attorneys. Page 1 prints § 7-16-9 in the question, then § 7-16-19 and § 7-16-9 in the answer. Check both in the applicable code and read the conclusion on printed page 3 before relying on either number. Identify whether the work involves a private party, compensation, a pending matter and a state court. Independently evaluate personal interests, client adversity, former government work and nonpublic information.

The [issuing office](https://atg.sd.gov/OurOffice/OfficialOpinions/) cautions that later treatment and obsolescence require independent review. Public access and statewide significance did not establish republication rights. That review left the text external. The December 17 supplement records additional evidence.

## Advisory opinion review

[South Dakota Attorney General Official Opinion 24-01](https://atg.sd.gov/OfficialOpinions/Official%20Opinion%2024-01.pdf) — Compare the printed citations to §§ 7-16-9 and 7-16-19 before applying the March 2024 opinion. Separate courtroom representation from other private work and check conflicts independently. The link does not establish redistribution rights.

## Outside work by public prosecutors · December 17, 2026

[Source index and texts](references/opinions-full.md) · One official Attorney General opinion on outside practice by full-time state’s attorneys. State Bar opinions remain external.

The [official March 12, 2024 ruling](https://atg.sd.gov/OfficialOpinions/Official%20Opinion%2024-01.pdf) concerns a full-time state’s attorney’s outside practice. All three scan pages were checked against the transcription. Preserve the discrepancy on page 1. In [chapter 7-16](https://sdlegislature.gov/api/Statutes/7-16.html?all=true), § 9 sets public litigation duties and § 19 contains the restriction the opinion quotes and interprets. Recheck later law and professional obligations independently.

The additional basis for including the ruling is the Attorney General’s formal advisory and supervisory function under [SDCL 1-11-1(5)](https://sdlegislature.gov/api/Statutes/1-11.html?all=true) together with the administrative reliance described in [Official Opinion 16-02, pp. 3–4](https://atg.sd.gov/OfficialOpinions/Official%20Opinion%20No.%2016-02.pdf#page=3). The office asserts legal effect and discusses qualified immunity based partly on decisions from other states. [County of Spink v. Heinold Hog Market, Inc., 299 N.W.2d 811, 812 (S.D. 1980)](https://law.justia.com/cases/south-dakota/supreme-court/1980/299-nw2d-811.html) recognizes administrative guidance pending a judicial decision or legislative change. Courts remain free to disagree. This review establishes neither immunity nor a defense to lawyer discipline. Only the specific formal opinion under that supervisory authority is included.

**Reuse assessment.** The project treats these specific formally issued legal interpretations as government legal texts under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf), based on the issuing body, assigned function and limited effect explained above. This is a project judgment. No express general license was found. Bar publications, third-party editorial content and website graphics are excluded.

**Replay.** After the base build, use `python3 -I tools/build_northern12.py SOURCE NEW_STAGE` with the public PDFs named and hashed there. Replace only `references/opinions-full.md` from the staged jurisdiction. The earlier Bar locators remain separate.

## Opinion source review

[South Dakota Attorney General Official Opinion 24-01](https://atg.sd.gov/OfficialOpinions/Official%20Opinion%2024-01.pdf) — Page 1 switches between §§ 7-16-9 and 7-16-19. Read the full-time restriction in § 19, then check the client, forum, proceeding and independent professional duties. This administrative guidance cannot guarantee immunity.

## December 20, 2026 source review

**Comparison.** [Codified appendix 16-18-A](https://sdlegislature.gov/api/Statutes/Statute/16-18-A) — The Legislature’s JSON matched the archived input byte for byte. Compare the statutory appendix with later orders. For counseling on state-authorized conduct check the qualification in 1.2(e) and federal exposure. The saved appendix lacks separate commentary. Do not reconstruct comments from ABA material.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 333 |
| Current clients | [Rule 1.7](references/rpc.md) · line 357 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 569 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Evidence chapter 19-19](https://sdlegislature.gov/api/Statutes/Statute/19-19) — For communications through an intermediary, read SDCL 19-19-502 with 15-6-26(b). Separate evidentiary protection from the professional duty of confidentiality.

Five legislative records cover chapters 16-16 through 16-19 and the conduct appendix. Two further records supply the selected evidence and discovery provisions. Check subsequent Supreme Court orders.

[December 20 comparison and supplementary sources](references/source-review.md) · Determine whether the intermediary fits a defined role, who holds the privilege and which exception may apply. For discovery identify the nature and purpose of the material requested.

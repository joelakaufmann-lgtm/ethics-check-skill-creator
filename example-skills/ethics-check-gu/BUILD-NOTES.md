# ethics-check-gu — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_gu.py`, `tools/jurisdictions/gu.py`). **Status: Partial.** Conduct rules, disciplinary rules and admission rules are on file. No ethics opinions; no continuing legal education rule.

## Sources

All linked from the Supreme Court of Guam's rules page, https://guamcourts.gov/courts-council/supreme-court/rules-procedure .

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Judiciary of Guam, "Guam Rules of Professional Conduct", stamped "COL 12/21/2023", https://guamcourts.gov/sites/default/files/Guam_Rules_of_Professional_Conduct.pdf | Preamble, Scope, 58 rules (1.0 to 8.5). No comments. |
| `references/disciplinary-procedure.md` | "Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings", stamped "COL 05222024", https://guamcourts.gov/sites/default/files/GRLDEDP.pdf | Rules 1 to 34 (35 headings, including Rule 27.1). Appendix 1 omitted. |
| `references/admission-discipline.md` | "Guam Rules Governing Admission to the Practice of Law", updated through Promulgation Order No. 06-007-19 (October 15, 2026), https://guamcourts.gov/sites/default/files/GRGAPL_2026-10-16.pdf | Rules 1 to 9 (43 numbered sub-rules) and Appendix A. Appendices B and C omitted. |

Method: embedded PDF text via `pdftotext -layout`; page numbers, per-page running titles and the "COL" date stamps removed; markers added. Lines holding only a number are removed by the shared cleanup, which also drops the footnote reference "1" printed on its own line on the title pages.

## Model text

The court's source note says the rules were "Adopted from the 2002 ABA Model Rules of Professional Conduct." Guam publishes its own full rule text, and that court publication is what is bundled. No text was taken from the American Bar Association. Appendix 1 to the disciplinary rules (the ABA Standards for Imposing Lawyer Sanctions, adopted by disciplinary Rule 34) is an ABA text and was left out.

## Rights check (2026-12-09)

Read: the robots file of guamcourts.gov (disallows administrative and system paths only; `/sites/default/files/` is not restricted) and the "Website Terms of Use" page. The terms state "All text, images, and content on this website are protected by U.S. and International copyright laws" and contain no term on automated access or reuse. The bundled files are rules promulgated by the Supreme Court of Guam. No bar-authored material is bundled. The Guam Bar Association site was not read.

## Known gaps and cautions

1. **No ethics opinions.** None found on the court's site; disciplinary Rule 5(c) is headed "Advisory Opinions Prohibited". Whether the Guam Bar Association publishes opinions is not confirmed.
2. **Continuing legal education rule not on file.** The court's copy (https://guamcourts.gov/sites/default/files/Rule_re_Mandatory_Continuing_Legal_Education.pdf) is a scanned 2011 order with a faulty text layer; it needs a hand transcription.
3. The four promulgation orders listed on the court's current promulgation-orders page (25-001-01, 26-001-01, 06-007-18, 26-002-01) do not concern the Rules of Professional Conduct. Orders from 2024 and the court's older list were not reviewed.
4. The rules document's contents list omits Rule 1.0 and Rule 1.18; both are in the text. Small typographical slips in the source are kept.
5. Not on file: Guam statutes on attorneys, Supreme Court of Guam decisions, the ABA comments (not part of the court's publication).

## Verification

- All 56 rule numbers in the rules' contents list were matched to a heading in the text, plus Rules 1.0 and 1.18; headings are in order. All 35 disciplinary-rule headings and all 43 admission sub-rule headings matched their contents lists.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the promulgation orders themselves.

# ethics-check-ca — Build Notes

**Status: Complete by category.** The 2026 annual editions of the [conduct rules](references/rpc.md) and [State Bar Act](references/state-bar-act.md) replace the prior 2023 rules and statutory pointer. Verify amendment orders and operative dates separately.

## Materials reviewed December 16, 2026

- [Admission and client funds](references/admission-discipline.md) includes Title 4 Division 1 and Title 2 Divisions 1.5, 3, 4 and 5. Other divisions, fees, forms and later orders still need a live check.
- [Rules of Procedure](references/disciplinary-procedure.md) contains the November 1, 2026 edition (232 PDF pages). Check local rules separately.
- [Title 9](references/rules-of-court-title-9.md) includes 49 [Judicial Council rules](https://courts.ca.gov/cms/rules/index/nine) from December 9. The individual Rule 9.24 page was unavailable in that pass. The December 20 rebuild below recovered its text.
- [Index](references/opinions-index.md) and [opinion texts](references/opinions-full.md) cover 179 COPRAC identifiers. The first 177 were compiled April 14, 2026. Two more, 2026-210 and 2026-211, were added December 9. These remain subject to the original collection’s limits.
- Cross-check § 6068(b) for court respect. Keep self-reporting under § 6068(o) separate from the duties concerning another lawyer in Rule 8.3.

## Reproduction

The eight State Bar PDF sources and original SHA-256 digests are recorded in the corresponding files and in the repository’s `tools/build_court_updates.py` (mode `ca`). The builder uses Poppler, separates the two columns of the rule and statute bodies and checks every body page against full-width character counts. It omits front matter and running headers and footers. Check tables, charts, annotations, indentation and page breaks against the originals. See the [publisher policies](https://www.calbar.ca.gov/policies). No independent legal or line-by-line review.

## Missing California opinions

The [State Bar list](https://www.calbar.ca.gov/legal-professionals/ethics-compliance-practice-resources/ethics/ethics-opinions) links ten opinions absent from this collection. The links below come from the saved publisher index. The legacy host [disallows automated retrieval](https://www.calbar.org/robots.txt). Obtain an authorized copy and verify the full text and status before relying on any of them.

[1985-86](https://www.calbar.org/ethics/Opinions/1985-86.htm) · [1986-87](https://www.calbar.org/ethics/Opinions/1986-87.htm) · [1986-88](https://www.calbar.org/ethics/Opinions/1986-88.htm) · [1986-89](https://www.calbar.org/ethics/Opinions/1986-89.htm) · [1986-90](https://www.calbar.org/ethics/Opinions/1986-90.htm) · [1987-91](https://www.calbar.org/ethics/Opinions/1987-91.htm) · [1987-92](https://www.calbar.org/ethics/Opinions/1987-92.htm) · [1987-93](https://www.calbar.org/ethics/Opinions/1987-93.htm) · [1987-94](https://www.calbar.org/ethics/Opinions/1987-94.htm) · [1987-95](https://www.calbar.org/ethics/Opinions/1987-95.htm)

## December 16, 2026 source check

[State Bar rule publications](https://www.calbar.ca.gov/legal-professionals/rules/rules-professional-conduct/current-rules-professional-conduct) — Read Rule 1.6 with § 6068(e) and identify the relevant effective dates. Verify amendments since the annual editions and ten missing COPRAC texts from 1985–87. See the later Rule 9.24 recovery below.

## December 20, 2026 source review

**Publication.** [State Bar rule history](https://www.calbar.ca.gov/legal-professionals/rules/rules-of-professional-conduct) — Trace the January 2023 changes to 1.4 and 1.15 and the separate August 2023 effective date of 8.3 before using the 2026 compilation for older conduct. Verify the State Bar Act and procedure rules separately.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 891 |
| Current clients | [Rule 1.7](references/rpc.md) · line 1315 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 2752 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Supreme Court order adopting Rule 9.24](https://courts.ca.gov/system/files/rules-court/2025-11-19-rules-effective-12-01-2025.pdf) — From December 1, 2025, read Rule 9.24 and the actual suspension or probation order before treating an ethics exam as required. The rebuilt Title 9 includes 50 entries, including Rule 9.81 effective August 1, 2026. Ten linked COPRAC opinions remain unavailable.

### December 20, 2026 · source comparison

- **Rules of Court.** All 49 individual [Judicial Council pages](https://courts.ca.gov/cms/rules/index/nine) matched the saved bodies after whitespace normalization. The HTML contents omit Rule 9.24. Its operative paragraphs in the [Title 9 PDF](https://courts.ca.gov/system/files?file=file%2Froc-title-9.pdf) match the clean text attached to Order 2025-11-19-01. That order also addresses 9.9.5(f)(2) and 9.10. The PDF omits 9.81. The [separate order](https://courts.ca.gov/system/files/file/2026-06-17-rules-effective-08-01-2026.pdf) confirms its August 1 effective date. For 9.7 check the annual declaration in the body even though the page title mentions only the oath.
- **Conduct and statute.** All eight State Bar PDF digests matched the original edition. Rebuilt the annual conduct and statutory volumes, the five selected State Bar divisions and November 1 procedure. In 1.6(a)–(d) check § 6068(e) and the requirements before disclosure. Distinguish 1.7(c) written disclosure from (a)–(b) informed written consent and apply (d). For advance flat fees check both conditions in 1.15(b) and compare the agreement to COPRAC 2026-210. Two PDF line breaks inside words were joined in the conduct text. [Order 04-22-26-01](https://www.calbar.ca.gov/sites/default/files/portals/0/documents/ethics/ADMIN-ORDER-04-22-26-01-S294427-RULE-7.3.pdf) was filed April 23 and took effect June 1, 2026. Check 7.3(f) on solicitation in domestic violence restraining order matters. Do not apply it retroactively.
- **Opinions.** The [publisher list](https://www.calbar.ca.gov/legal-professionals/ethics-compliance-practice-resources/ethics/ethics-opinions) had 201 distinct CAL-number rows, including 12 marked “Not Published.” The remaining 189 match the 179 indexed and bundled identifiers plus the ten missing links above. No additional opinion text copied. This check does not establish later treatment, withdrawal or rights to reuse.
- **Limits.** Verify subsequent orders, local procedure, statutory amendments and omitted divisions. This project treats adopted statutory and court text as government edicts. Preserve the limits on publisher annotations and third-party commentary in the original build.

### Offline replay

Run `python3 -I tools/build_pacific_refresh.py ca INPUTS example-skills/ethics-check-ca/references --check`. Save the eight State Bar PDFs using the keys in `tools/build_court_updates.py` with a `.pdf` extension. Add `nine.html` for the table of contents, its 49 linked pages named after the final path component plus `.html`, `title9.pdf`, `title9-order.pdf`, `981.pdf`, `73.pdf` and the opinion directory as `coprac.html`. Use the links above. For staging replace the references path with a new directory and omit `--check`. The 53 additional court files plus contents are pinned as a group. Check the COPRAC list by identifier and status, allowing for changing HTML navigation.

# U.S. Virgin Islands · December 16, 2026

**Partial.** Three court publications are available as research copies. No complete order history, current compilation, separate Rule 212, agency forms, federal local rules, ethics opinions, statutory or case collection. No independent practitioner review.

## Inputs and checks

| Publication | Edition and extraction |
| --- | --- |
| [Rule 211](https://www.vicourts.org/common/pages/DisplayFile.aspx?itemId=17624388) · [conduct](references/rpc.md) | Retrieved directly from the Judiciary December 16. The PDF metadata shows April 20, 2021. It has 35 PDF pages, the first unnumbered, and 65 distinct headings including the reserved entry and six supplemental safekeeping provisions. No consolidated through-date established. |
| [Court library](https://www.vicourts.org/rules) · [Rules 201–206](references/admission-discipline.md) | VI Bar Rules.docx, saved by browser in the December 10 collection. Eleven numbered headings including 202.1–202.5. Rule 203(a) gives December 23, 2013 as promulgation and February 1, 2014 as the conduct transition. Check prior law for earlier conduct. |
| [Court library](https://www.vicourts.org/rules) · [Rule 207](references/disciplinary-procedure.md) | VI SCt Rules - Atty Discipline.docx, same collection. All 29 sections. Rule 207.28 specifies July 1, 2014 and addresses pending proceedings. Retained the source spacing “207. 9” in the general procedures heading. |

The recovered Word files match the earlier checksums. Both show a February 5, 2019 modification date, which does not date their legal content. Word paragraphs were extracted from document.xml. Seven automatic list markers were restored from numbering.xml. Line breaks, indentation, fonts and page layout differ. The PDF uses Poppler layout text with page markers. Inspect the originals before quoting.

**Amendments.** The [orders page](https://supreme.vicourts.org/offices_of_the_court/office_of_the_clerk/promulgation_and_administrative_orders) opened in Chrome but did not display usable order rows. Compare all three texts with intervening and subsequent orders before applying them. Do not rely on the older 2008 admission and discipline compilation.

**Conflicting descriptions.** [The Supreme Court](https://supreme.vicourts.org/offices_of_the_court/office_of_disciplinary_counsel/attorney_discipline) and Rule 207.2 refer to the Board on Professional Responsibility. The [general Judiciary site](https://www.vicourts.org/professional_regulation/office_of_disciplinary_counsel/attorney_discipline) describes an Ethics and Grievance Committee. Check the current rules, procedure and office directly. The [research index](references/opinions-index.md) points to a reciprocal discipline decision. [Advisory texts](references/opinions-full.md) are absent.

**Research checks.** Inspect 211.1.6 and 211.1.7 on PDF pages 4–5 and 211.1.15 on pages 10–11. The consent prerequisites in 211.1.7 continue across a page break. For contested funds, 211.1.15(e) distinguishes the disputed and undisputed portions. The five-year record provision in this copy appears in (a) and 211.1.15-1(a). No current bank eligibility determination or opinion quotation can be made from this set.

**Reuse and replay.** Only territorial court rule material, project analysis and links are included. No site content, Bar opinions or ABA commentary collected for distribution. Check applicable source terms before reuse. The exact SHA-256 digests of the three inputs are pinned in tools/build_vi.py. Put the PDF under 211.pdf with the two Word files using the names above. Run `python3 -I tools/build_vi.py SOURCE STAGE/ethics-check-vi/references` with pdftotext available, then `python3 -I tools/build_skillmd.py STAGE vi`. Use a fresh destination and compare the generated files and notices before packaging.

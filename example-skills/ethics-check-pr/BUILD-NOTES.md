# ethics-check-pr — Build Notes

Built December 9, 2026 with `tools/build_pr.py`, updated December 17 with `tools/build_caribbean12.py` and `tools/jurisdictions/pr.py`. **Status: Complete by category.** The Spanish court materials cover conduct, discipline and admission. A [1901 Attorney-General endorsement](references/opinions-full.md) supplies historical ethics advice on the two professional roles of prosecutor and notary. No current Colegio series is bundled. See the [2026 rulings](references/discipline-2026.md) and the [earlier disciplinary decision](references/ethics-ruling.md) separately.

## Which rules are in force (established from the Tribunal Supremo's site)

- The Poder Judicial's rules list (https://poderjudicial.pr/leyes-y-reglamentos-de-la-rama-judicial/) and its page https://poderjudicial.pr/reglas-de-conducta-profesional/ link the "Reglas de Conducta Profesional de Puerto Rico" and Resolución ER-2025-02.
- Press release of June 17, 2025 on the same site: the new rules "entrarán en vigor el 1 de enero de 2026, fecha en que quedará derogado el Código de Ética Profesional actual, aprobado en 1970."
- Resolución ER-2025-02, page 6, says the same, adds that disciplinary proceedings for violations before that date are governed by the Cánones de Ética Profesional of 1970, and says the Regla 7.2(b)(2) provisions on the lawyer referral service do not take effect until the Tribunal approves criteria. The paragraph is quoted in the header of `references/rpc.md`.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | Tribunal Supremo de Puerto Rico, "Reglas de Conducta Profesional de Puerto Rico", https://poderjudicial.pr/Documentos/Supremo/Reglas/Reglas-Conducta-Profesional-Puerto-Rico.pdf (218 pages; file created September 22, 2025) | Fe de errata, contents, Alcance, 56 reglas (1.0 to 8.5) each with comentarios |
| `references/disciplinary-procedure.md` | "Reglamento del Tribunal Supremo de Puerto Rico (2011)", https://poderjudicial.pr/Documentos/Supremo/Reglas/Reglamento-Tribunal-Supremo.pdf, compilation listing amendments through Resolución ER-2023-0001 (June 14, 2023) | Reglas 14 and 15 |
| `references/admission-discipline.md` | Same Reglamento, Reglas 12 and 13; and "Reglamento para la Admisión de Aspirantes al Ejercicio de la Abogacía y la Notaría (Revisado a octubre de 2022)", https://poderjudicial.pr/Documentos/junta/reglamento/REGLAMENTO-JUNTA-ENMENDADO.PDF | 2 reglas; 56 regla headings |
| `references/codigo-etica-1970.md` | "Código de Ética Profesional (1970) (Según enmendado)", https://poderjudicial.pr/Documentos/Leyes-Reglamentos/Codigo-de-Etica-Profesional-de-Puerto-Rico-1970.pdf | 38 cánones (former code) |

Method: embedded PDF text via `pdftotext -layout`; page numbers and per-page running titles removed; markers added. The original court texts are in Spanish and were not translated. The effective-date paragraph from Resolución ER-2025-02 was typed by hand from the page image, because that PDF is a scan whose text layer has recognition errors; the build script checks its key phrases against the text layer.

## Rights check (2026-12-09)

The original December 9 build contains rules and regulations adopted by the Tribunal Supremo de Puerto Rico and published on the Poder Judicial's own site. The site's robots file disallows only `/wp-admin/`. The rules compilation carries the note that it is an official document of the Tribunal Supremo subject to changes and corrections in the official compilation and publication process. No bar-authored material is bundled. The Colegio de Abogados y Abogadas site was not read.

## Known gaps and cautions

1. **No current advisory coverage.** The historical public service advice cannot establish modern duties. The disciplinary decision 2024 TSPR 118, applies the former Cánones. Verify Canon 35 against the judicial text on PDF pages 2 and 13 because the preliminary summary lists 25.
2. Amendments after each compilation were not checked: the Reglas (after September 2025), the Reglamento del Tribunal Supremo (after June 2023), the admission regulation (after October 2022). Whether the Tribunal has approved the referral-service criteria for Regla 7.2(b)(2) or adopted separate disciplinary procedure rules is not confirmed.
3. Not on file: the full Resolución ER-2025-02 (78 scanned pages, including separate opinions), the court's English version of the rules, the Ley Notarial and Reglamento Notarial, the continuing legal education regulation, the rest of the Reglamento del Tribunal Supremo, statutes, other case law.
4. Regla 14 of the Reglamento del Tribunal Supremo was compiled before the new Reglas and may still refer to the former code.
5. Footnotes of the Reglamento del Tribunal Supremo appear where the page layout put them.

## Verification

- All 56 regla numbers in the Reglas' contents were matched to a heading in the text, in order; 56 "COMENTARIOS" headings found. All 56 admission-regulation headings and all 38 cánones matched their contents lists.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the bound Decisiones de Puerto Rico; review of amendments after the compilation dates.

## Additional sources checked December 16, 2026

[discipline-2026](references/discipline-2026.md) — The Spanish judicial texts of 2026 TSPR 21 and 114. Identify the date of each act, including any later court requirement to respond. Compare Reglas 3.3, 8.1 and 8.4 with the former Canons. Use decisions as judicial authority and verify later history.

Only judicial writings or court rules from the linked publications are included. Third-party summaries and annotations are excluded. Check the original text, extraction and later amendments before relying on this copy.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[Puerto Rico ER-2025-02 special education requirement](https://poderjudicial.pr/tribunal-supremo/programa-de-educacion-juridica-continua/requisito-especial/) — The court’s program describes a one-time six-credit requirement on the new conduct rules, with exceptions. Check the lawyer’s status, qualifying courses and proof of compliance by December 31, 2026, even if ordinary credits are complete. Confirm any extension directly with the program.

## Opinion reuse review

[In re Santiago Maldonado, 2024 TSPR 118](https://dts.poderjudicial.pr/ts/2024/2024tspr118.pdf) — This disciplinary decision applies the former Canons. Use the body and judgment in Spanish to check the cited Canons, then identify the rules governing the date at issue. Check separately with the Colegio for any published Comisión de Ética consultations and reuse terms. No redistributable advisory collection was confirmed.

## Authority and scope review

[In re Matías Balaguer, 2026 TSPR 21](https://dts.poderjudicial.pr/ts/2026/2026tspr21.pdf) — Separate the original complaint from the date of a later court order or response. Compare 2026 TSPR 114 on repeated noncompliance. The two Spanish disciplinary decisions illustrate the transition to the new rules. A locally published advisory series with redistribution permission remains unverified.

## Public source supplement · December 17, 2026

[Oficina de Ética Gubernamental, Consultas Externas](references/servicio-publico.md) · Chrome retrieved the Office’s public instructions and the Supreme Court translation of ER-2025-02. The table host excludes automated retrieval. The guide links to the original publications and summarizes how to verify the record. No consultation text or translated court commentary was copied.

## Advisory opinion review

[Oficina de Ética Gubernamental, Consultas Externas](https://www.eticapr.com/asesoramiento) — Search the official table without accents. Compare the requesting official’s facts, dates and type of determination with Regla 1.11. The public landing page and court translation were checked. Individual responses remain external.

## Historical government lawyer advice reviewed December 17, 2026

- James S. Harlan, *Opinions of the Attorney-General of Porto Rico*, vol. I (The Banks Law Publishing Company, New York, 1903). [Page 87](https://archive.org/download/opinionsattorne00genegoog/opinionsattorne00genegoog.pdf#page=108) contains the December 16, 1901 endorsement to the Acting Governor. [Page 174](https://archive.org/download/opinionsattorne00genegoog/opinionsattorne00genegoog.pdf#page=195) is a separate July 19, 1902 recommendation to the Chief Justice on an application, without an adjudication. Transcribed both complete signed communications from the scans in English, excluding publisher summaries. Checked the title and publication year on scan page 10. The [U.S. Copyright Office](https://www.copyright.gov/what-is-copyright/) explains the expiration of copyright for U.S. publications of this vintage. The source volume predates 1931. No scan images or archive metadata are republished. Input `ia.pdf`, SHA-256 `0b796a521d62ac99cb83ce188bf1a9a5bc29c5b8b909d4659cc1b16b25ef7732`.
- [U.S. DOJ, Office of Legal Counsel, November 2, 1981](https://www.justice.gov/olc/opinion/ethical-issues-raised-assistant-united-states-attorneys%E2%80%99-representation-judges). Excerpts from [5 Op. O.L.C. 318–322](https://www.justice.gov/file/149676/dl?inline=) identify District of Puerto Rico examples and discuss representing federal judges. Omitted the quotation in note 5, ABA discussion and quotation on pp. 320–321 and notes 6–10. Review the full PDF for qualifications before using the options. The federal memo is supplementary. The local advisory category rests on p. 87 of Harlan alone. Input `olc.pdf`, SHA-256 `6a95d2c186f1c4cb3f26cb631ebfe8a6512f09f634a72f647d8098b037779953`.

[DOJ copyright status](https://www.justice.gov/legalpolicies) permits copying and distribution of Department website information absent a contrary notice. Used the federal authors’ text only, with attribution and without seals, images or editorial headnotes. Retain the limits on third-party material. For offline replay place the three verified PDFs specified in `tools/build_caribbean12.py` together and run `python3 tools/build_caribbean12.py SOURCE NEW_STAGE` with Poppler installed. The script checks hashes and pagination, joins soft hyphens and fixes selected OCR errors. Compare all quotations and footnote references to the scans.

The two historical advice files replace the original empty opinion placeholders in the base build. Keep the original Spanish court references.

## Opinion source review

[Puerto Rico Attorney-General, December 16, 1901, vol. I, p. 87](https://archive.org/download/opinionsattorne00genegoog/opinionsattorne00genegoog.pdf#page=108) — The Attorney-General advised the Acting Governor that a prosecutor could not properly practice as a notary. A separate 1902 recommendation on character leaves admission unresolved. Federal OLC excerpts discuss representing judges in the District of Puerto Rico. Check current professional, notarial and public employment rules independently. No modern Colegio series is bundled.

## December 20, 2026 source review

**Publication.** [Tribunal Supremo notice](https://poderjudicial.pr/tribunal-supremo-aprueba-las-nuevas-reglas-de-conducta-profesional-para-la-abogacia-y-la-notaria-en-puerto-rico/) — The court places the transition from the 1970 code to the new rules on January 1, 2026. Keep the Spanish text and check later orders. Identify whether the person acted as abogado or notario before applying the rule.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Regla 1.6](references/rpc.md) · line 1571 |
| Current clients | [Regla 1.7](references/rpc.md) · line 2017 |
| Safekeeping | [Regla 1.15](references/rpc.md) · line 4343 |

Check the applicable edition and later amendments.

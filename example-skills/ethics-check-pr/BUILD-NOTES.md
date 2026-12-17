# ethics-check-pr — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_pr.py`, `tools/jurisdictions/pr.py`). **Status: Partial.** Conduct rules (with comentarios), disciplinary procedure and admission rules are on file in Spanish. Two [2026 rulings](references/discipline-2026.md) supplement the earlier [disciplinary decision](references/ethics-ruling.md) under the former code is included. No advisory opinions are bundled.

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

Method: embedded PDF text via `pdftotext -layout`; page numbers and per-page running titles removed; markers added. All text is in Spanish and was not translated. The effective-date paragraph from Resolución ER-2025-02 was typed by hand from the page image, because that PDF is a scan whose text layer has recognition errors; the build script checks its key phrases against the text layer.

## Rights check (2026-12-09)

The original December 9 build contains rules and regulations adopted by the Tribunal Supremo de Puerto Rico and published on the Poder Judicial's own site. The site's robots file disallows only `/wp-admin/`. The rules compilation carries the note that it is an official document of the Tribunal Supremo subject to changes and corrections in the official compilation and publication process. No bar-authored material is bundled. The Colegio de Abogados y Abogadas site was not read.

## Known gaps and cautions

1. **No advisory opinions.** The one disciplinary decision, 2024 TSPR 118, applies the former Cánones. Verify Canon 35 against the judicial text on PDF pages 2 and 13 because the preliminary summary lists 25.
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

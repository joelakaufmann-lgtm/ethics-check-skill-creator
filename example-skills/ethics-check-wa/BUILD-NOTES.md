# ethics-check-wa — Build Notes

Original edition built 2026-09-27 with `ethics-check-skill-creator`. Package: `ethics-check-wa.skill` (validated by the skill-creator packager). Unpacked source: `ethics-check-wa/`.

## Original September sources

| Reference file | Source | Method | Sections |
|---|---|---|---|
| `references/rpc.md` | Washington Courts, Rules of Professional Conduct — https://www.courts.wa.gov/court_rules/?fa=court_rules.list&group=ga&set=RPC | One official PDF per rule; embedded text extracted with `pdftotext -layout`. No OCR. | Fundamental Principles; Preamble/Scope; RPC 1.0A–8.5 (64 rule sections); Appendix (RPC 3.6 guidelines) |
| `references/admission-discipline.md` | Washington Courts, Admission and Practice Rules — same site, set=APR | Same | APR 1–28 plus APR 11 regulations (deleted), APR 12 regulations (reserved/deleted), APR 15 procedural regulations (54 sections) |
| `references/disciplinary-procedure.md` | Washington Courts, Rules for Enforcement of Lawyer Conduct — same site, set=ELC | Same | ELC Titles 1–16 (133 sections) |
| `references/opinions-full.md` | WSBA Advisory Opinions database — https://ao.wsba.org/ | Each opinion's print-friendly record (`print.aspx?ID=n`), HTML converted to text without editing | 1,492 default-search records, 1950–2026, through Op. 202602 |
| `references/opinions-index.md` | Same | Database fields verbatim; topic tags machine-assigned by keyword and disclosed as such | Master table (1,492), topic cross-reference, rule cross-reference, archived-record table (57) |

The September edition was labeled through 2025. The December 20 rebuild below corrects this date. Not included, by design: LLLT RPC, LPO RPC, Code of Judicial Conduct, federal local rules.

## Original verification results

1. **Coverage spot check** — RPC 1.6, 1.7, 1.9, 1.10, 1.15A, 1.15B, and 8.3 each present once, in full, with operative text and amendment histories confirmed. All 64 lawyer-RPC sections present (1.0A–8.5 including deleted/reserved rules).
2. **Opinions sanity check** — 1,492 record sections = 1,492 master-index rows; the number sets are identical. 57 archived stubs indexed only; 13 unpublished records (superseded "D" drafts, test records, hidden entries) excluded and listed in the index's reliability notes.
3. **Frontmatter** — YAML parses; `name: ethics-check-wa`; description 1,007 characters (< 1,024).
4. **Authority hierarchy** — Washington Supreme Court / Court of Appeals → RPC → APR → ELC → WSBA CPE Advisory Opinions → ABA (interpretive only) → other jurisdictions.
5. **Fabrication / placeholder check** — no unresolved `<PLACEHOLDER>`, `TODO`, or `XXX` tokens in the skill (one "XXX Law Group" is an anonymized firm name inside an original opinion). Every Washington-specific assertion in SKILL.md was checked against the extracted rule text; the only cases named are the ones cited inside the official RPC comments, and SKILL.md says so and requires verification before reliance.
6. **Packaging** — `python -m scripts.package_skill` validation passed.

## Known limitations

- The WSBA database's topic search is keyword-driven; the index's Topics column is a discovery aid, not a holding summary.
- Two active opinions (Nos. 1719 and 1845) have no text in the database; they are flagged in the index.
- Opinions before 2006 apply the former CPR or pre-2006 RPC; the skill instructs mapping to current rules before reliance.
- Rules and opinions change; the skill's "Currency" section tells downstream use to confirm at the source for high-stakes questions.

## Suggested next steps

1. Install `ethics-check-wa.skill` in Claude Code / Cowork.
2. Smoke-test with two questions, e.g., "Can a Washington lawyer keep a flat fee out of trust?" (expect RPC 1.5(f)(2) and 1.15A) and "A lateral hire worked on the other side of my case at her old firm — can we screen?" (expect RPC 1.10(e) with notice and 'convincing evidence').
3. Optionally run `skill-creator` description optimization / evals.

## December 20, 2026 source review

**Comparison.** [WSBA status guidance](https://wsba.org/for-legal-professionals/ethics/about-advisory-opinions) — The local entries for 1719 and 1845 have no text. Neither is evidence of a holding. Search the issuer by number, distinguish a missing body from withdrawal, and check pre-2006 citations against the applicable RPC.

| Topic | Local starting line |
|---|---|
| Confidentiality | [RPC 1.6](references/rpc.md) · line 1583 |
| Current clients | [RPC 1.7](references/rpc.md) · line 1914 |
| Safekeeping | [RPC 1.15A through 1.15B](references/rpc.md) · lines 3865, 4169 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Washington Supreme Court orders](https://www.courts.wa.gov/court_rules/?fa=court_rules.ruleorderpage) — Use the September 1, 2026 amendments to RPC 1.16, RPC 1.5 comment 6, APR 6, APR 15P and ELC 9.2 for the appropriate dates. Order 25700-A-1716 seeks comment on AI proposals. Verify adoption separately. The 1,492 WSBA records include withdrawn and blank entries.

### December 20, 2026 · verification

- Rebuilt all 254 distinct court PDFs linked in the [RPC](https://www.courts.wa.gov/court_rules/?fa=court_rules.list&group=ga&set=RPC), [APR](https://www.courts.wa.gov/court_rules/?fa=court_rules.list&group=ga&set=APR) and [ELC](https://www.courts.wa.gov/court_rules/?fa=court_rules.list&group=ga&set=ELC) directories. The 67 RPC files include 64 numbered rules, fundamental principles, the shared preamble and scope PDF, and an appendix. The 54 APR and 133 ELC files include reserved and deleted entries. Every text layer agreed with the prior corresponding block after whitespace normalization. The earlier 2025 cutoff understated the coverage. The original PDFs control formatting.
- The [selected order register](references/orders.md) identifies five September 1 changes and four separate comment proceedings. Read RPC 1.16(a) and (a)(4) on inquiry and attempted misuse for crime or fraud. Separate ELC 9.2(a) self-reporting from the response and service sequence in 9.2(c). Do not calculate dates without checking service, intervening orders and current rules.
- For disclosure, distinguish RPC 1.6(b)(1) from the other exceptions. For a current conflict under 1.7(a), check consentability and the form of consent under (b). Separate fee deposits in 1.15A(c)(2) from 1.5(f) and record retention in 1.15B(a). [Discovery and waiver](references/discovery.md) adds the full Superior Court CR 26 and ER 502, with the statutory privilege linked separately. Check forum, local rules, privilege exceptions and case treatment.
- Matched 1,492 unique identifiers in the WSBA index to the 1,492 bundled records. The September rows comprise 1,231 labeled active with bodies, 258 withdrawn, 902 marked superseded, and two labeled active with no text. The publisher still showed empty detail fields for [1719](https://ao.wsba.org/print.aspx?ID=793) and [1845](https://ao.wsba.org/print.aspx?ID=1038). [202602](https://ao.wsba.org/print.aspx?ID=1716) matched the unauthorized-practice subject. Keep 57 archive locators separate. No wholesale recheck of subsequent treatment. The project treats adopted court text as government edicts. No new advisory texts were added. WSBA republication rights remain unconfirmed.

### Offline replay

Run `python3 -I tools/build_pacific_refresh.py wa INPUTS example-skills/ethics-check-wa/references --check`. Save the court contents pages as `RPC.html`, `APR.html`, `ELC.html` and the linked rule PDFs and nine order PDFs with the last URL component as the filename, preserving %20. Save CR 26 and ER 502 as `cr26.pdf` and `er502.pdf`. The builder pins a combined digest of filenames and individual hashes. Use a new output directory without `--check` to regenerate the five references. Keep the historical WSBA files separate.

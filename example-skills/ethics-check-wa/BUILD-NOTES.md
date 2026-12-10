# ethics-check-wa — Build Notes

Built 2026-09-27 with `ethics-check-skill-creator`. Package: `ethics-check-wa.skill` (validated by the skill-creator packager). Unpacked source: `ethics-check-wa/`.

## Sources (official publications only)

| Reference file | Source | Method | Sections |
|---|---|---|---|
| `references/rpc.md` | Washington Courts, Rules of Professional Conduct — https://www.courts.wa.gov/court_rules/?fa=court_rules.list&group=ga&set=RPC | One official PDF per rule; embedded text extracted with `pdftotext -layout`. No OCR. | Fundamental Principles; Preamble/Scope; RPC 1.0A–8.5 (64 rule sections); Appendix (RPC 3.6 guidelines) |
| `references/admission-discipline.md` | Washington Courts, Admission and Practice Rules — same site, set=APR | Same | APR 1–28 plus APR 11 regulations (deleted), APR 12 regulations (reserved/deleted), APR 15 procedural regulations (54 sections) |
| `references/disciplinary-procedure.md` | Washington Courts, Rules for Enforcement of Lawyer Conduct — same site, set=ELC | Same | ELC Titles 1–16 (133 sections) |
| `references/opinions-full.md` | WSBA Advisory Opinions database — https://ao.wsba.org/ | Each opinion's print-friendly record (`print.aspx?ID=n`), HTML converted to text without editing | 1,492 active opinions (matches the database's own active count), 1950–2026, through Op. 202602 |
| `references/opinions-index.md` | Same | Database fields verbatim; topic tags machine-assigned by keyword and disclosed as such | Master table (1,492), topic cross-reference, rule cross-reference, archived-record table (57) |

Rule text is current through the September 1, 2025 amendments shown in the rules' own bracketed histories. Not included, by design: LLLT RPC, LPO RPC, Code of Judicial Conduct, federal local rules.

## Verification results

1. **Coverage spot check** — RPC 1.6, 1.7, 1.9, 1.10, 1.15A, 1.15B, and 8.3 each present once, in full, with operative text and amendment histories confirmed. All 64 lawyer-RPC sections present (1.0A–8.5 including deleted/reserved rules).
2. **Opinions sanity check** — 1,492 full-text sections = 1,492 master-index rows; the number sets are identical. 57 archived stubs indexed only; 13 unpublished records (superseded "D" drafts, test records, hidden entries) excluded and listed in the index's reliability notes.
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

# U.S. extraction guide

For international builds follow the [international workflow](international.md). Preserve original scripts and keep each profession’s authorities separate.

How to convert raw source materials (PDFs, DOC files, or a pre-extracted markdown bundle) into the five reference files that the generated skill needs.

## If the user supplies a pre-extracted markdown bundle

This is the fastest path (and the one used for Nevada). The bundle typically has a "Document Index" followed by labeled sections like `## Document 1: …`.

Use `Grep` or `Bash` to find document section offsets:

```bash
grep -n "^## Document " <bundle-path>
```

Then use `sed -n '<start>,<end>p'` to slice each section into the right reference file. Map the documents as follows:

| Bundle section | Goes into |
|---|---|
| State RPC | `references/rpc.md` |
| Supreme Court Rules / Bar admissions / trust account rules | `references/admission-discipline.md` |
| Standing committee / disciplinary procedure rules | `references/disciplinary-procedure.md` |
| Ethics opinions (all of them, in order) | `references/opinions-full.md` |

Then **hand-build `opinions-index.md`** from the list of opinion sections — see `output-skill-template.md` for the index structure.

## If the user supplies PDFs individually

1. Confirm that each file opens as a PDF and inspect the rendered title page, any amendment dates, and the relevant pages. Use a PDF skill where available.
2. Extract text using embedded text where possible; fall back to OCR only when the PDF is image-based. Flag OCR output at the top of the reference file: "⚠ Sections marked [OCR] were extracted via OCR and should be spot-checked against the source PDF."
3. Concatenate multiple opinions into `opinions-full.md` in numerical order, preserving clear `## Opinion_XX_<short_title>_<year>` headings.

## If the user supplies only URLs to the state bar / court website

1. Check access terms, robots directives and reuse conditions before collecting from the official source. Save the requested URL, final URL, date and SHA-256 with the download.
2. Do **not** scrape from Wikipedia, treatises, or secondary sources. The RPC and opinions must come from the jurisdiction's canonical publication.
3. Each fetched page goes through the same normalization as PDF extraction.

## Section-break heuristics by state

The bundle you receive may not line up cleanly. Use these anchors:

- **Nevada**: `NEV ADA RULES OF PROFESSIONAL CONDUCT` (note OCR splits "NEVADA"); `Rule 1.0. Terminology`; `IN THE SUPREME COURT OF THE STATE OF NEVADA`; `Opinion_01`.
- **California**: `Rule 1.0 Purpose and Function` (CRPC post-2018) or `Rule 3-100` (pre-2018). `State Bar Act` begins with "Division 3. Professions and Vocations Generally". Ethics opinions begin with "Formal Opinion No." or "COPRAC Op."
- **Utah**: `Rule 1.0` (RPC). Supreme Court Rules are "Rule 14-XXX". Ethics opinions are "Utah Ethics Op. NN-NN".
- **Arizona**: RPC is `ER 1.0` etc. (Ethical Rule prefix). Supreme Court Rules are `Rule 31` et seq. Opinions are "Ariz. Ethics Op. XX-XX".
- **Texas**: `Rule 1.01` (TDRPC uses two-digit subparts). Rules of Disciplinary Procedure are separate. Opinions are "Tex. Op. XXX".
- **Florida**: `Rule 4-1.1` (Florida uses chapter prefix `4-`). Opinions are "Fla. Bar Op. XX-X".
- **New York**: `Rule 1.1` (22 NYCRR § 1200.0 — note NY uses a regulation format). Ethics opinions come from NYSBA, NYCLA, ABCNY in separate series — preserve the issuing body.

## Quality checks during extraction

- **Rule count sanity check.** Most Model-Rules states have ~55–60 distinct rules (1.0–1.18, 2.1–2.4, 3.1–3.9, 4.1–4.4, 5.1–5.7, 6.1–6.5, 7.1–7.5, 8.1–8.5). If your extracted file is missing large blocks, re-extract.
- **Opinion count sanity check.** Note the state bar's published opinion count (e.g., Nevada 1–61). Match identifiers and revisions with the index. Account for separate summaries, archives and missing or index-only text.
- **OCR confidence.** Spot-check OCR'd sections by looking for garbled characters ("NEV ADA", "cr oss", "1.0A" becoming "1.OA"). Flag in a note at the top of the file.
- **Character encoding.** Preserve smart quotes, en/em dashes, and section (§) symbols. Do not normalize to ASCII — legal citations depend on §.

## Don't

- Don't paraphrase or summarize rule text during extraction. Copy verbatim.
- Don't strip footnotes, comments, or official comment blocks — the skill user may need them.
- Don't drop revision markers. "Rev. 2020" on an opinion is citation-critical.
- Don't merge the five reference files. Keep them discrete so the downstream AI agent can load only what it needs (progressive disclosure).

---
name: ethics-check-skill-creator
description: >
  Meta-skill that builds a state-specific legal-ethics analyst skill for any
  U.S. jurisdiction. Given a target state and its primary-source materials
  (Rules of Professional Conduct, Supreme Court or Bar admissions and
  disciplinary rules, disciplinary procedure rules, and state bar formal
  ethics opinions), produces a ready-to-install Claude or Gemini skill named
  ethics-check-STATE that mirrors the architecture of ethics-check-nv,
  grounding every answer in that state's primary authority rather than the
  ABA Model Rules. TRIGGERS: create an ethics skill for California, Utah,
  Arizona, Texas, Florida, New York, or any state; build a state ethics
  checker; ethics-check-CA, ethics-check-UT; replicate ethics-check-nv;
  clone the ethics skill; state-specific RPC analyst; multi-state ethics
  skill; bar ethics skill for a given state. Use whenever the user asks to
  generate, scaffold, or replicate a state-ethics analyst skill.
---

# ethics-check-skill-creator

A meta-skill that produces a new `ethics-check-<state>` skill tailored to the target jurisdiction, using the same architecture that powers `ethics-check-nv`.

The output skill is always built around **primary state authority** and is explicitly instructed not to treat the ABA Model Rules (or any other state's rules) as controlling. Every state has its own quirks — California uses its own numbering scheme and keeps some pre-2018 rules in spirit; several states have adopted the ABA Model Rules with local amendments; a handful (notably California, New York in part) have distinct disciplinary systems. This skill enforces the per-state discipline from the start.

## The output you are building

For any target state "XX", the skill produces a folder named `ethics-check-<xx>/` (lowercase state abbreviation, e.g., `ethics-check-ca`, `ethics-check-ut`, `ethics-check-ny`) with this structure, which must be packaged as `ethics-check-<xx>.skill`:

```
ethics-check-<xx>/
├── SKILL.md
└── references/
    ├── rpc.md                    # Rules of Professional Conduct (full text)
    ├── admission-discipline.md   # Supreme Court / Bar rules on admission, discipline, trust accounts, IOLTA, CLE
    ├── disciplinary-procedure.md # Disciplinary Rules of Procedure (if separately published)
    ├── opinions-index.md         # Topical index of state bar ethics opinions
    └── opinions-full.md          # Full text of the opinions
```

See `references/output-skill-template.md` for the fully detailed SKILL.md template to drop into the generated skill.

Worked examples live in `example-skills/` (see its `README.md` for status). `ethics-check-wa` and `ethics-check-tx` show complete builds with `BUILD-NOTES.md`; `ethics-check-fl` and `ethics-check-il` show how to ship an index of identifiers and links when a bar's terms restrict redistribution of its opinions; folders containing only `STATUS.md` are jurisdictions not yet built. When asked for a jurisdiction that has a stub, read its `STATUS.md` for starting points, and treat every name in it as unconfirmed.

## Workflow

Use the **TodoList** tool to track all six steps. Do not skip verification.

### Step 1 — Scope the target jurisdiction

Use `AskUserQuestion` to confirm these inputs before any file work:

1. **Target state.** State name and two-letter postal abbreviation.
2. **Source materials.** Does the user already have a materials bundle (like the Nevada `.zip` archive) or individual PDFs? Where are they (uploaded path, workspace folder, URLs)?
3. **Which components are present?** Ask the user to confirm availability of each of the five "always-needed" categories listed in `references/source-materials-checklist.md`. For any missing category, ask whether to (a) proceed without it and flag the gap, or (b) pause so the user can supply it.
4. **Output location.** Default is the user's selected workspace folder. Confirm.

If the user does not have the materials, do not scrape the web to fabricate them. Offer a concrete collection plan — the `references/source-materials-checklist.md` file lists the canonical public sources for each state's rules and opinions. Ask the user to download and upload.

### Step 2 — Extract and normalize the source materials

If the user supplies PDFs, use the `pdf` skill to extract text. If they supply a pre-extracted markdown bundle (like the Nevada example), split it by logical sections into the five reference files above, mirroring the Nevada bundle layout.

Extraction rules:

- **Preserve rule numbers and operative text verbatim.** Never rewrite rule language.
- **Preserve opinion numbers, years, and revision markers** (e.g., "Rev. 2020"). These are load-bearing citations.
- **Flag OCR-derived text** if confidence is low. Note at the top of each reference file which sections were OCR'd.
- **Do not merge rules into a paraphrase.** The whole point of the generated skill is to quote primary text.

If a state publishes its rules online (e.g., on the state supreme court or state bar website) but the user cannot provide a PDF, the user can paste the text or authorize use of `WebFetch` against the canonical source. Before retrieving or bundling anything from a bar or court website, read its terms of use and robots file. Where they restrict copying or redistribution and the user has no permission, bundle identifiers and links only and record the reason in the reference file and in `BUILD-NOTES.md`. Do not use secondary sources (law firm summaries, Wikipedia, blog posts) as the rules text — only the jurisdiction's official publication.

See `references/extraction-guide.md` for the state-by-state bundle-splitting procedure, including heuristics for each section break.

For a build from official websites rather than a user bundle, follow the procedure in `tools/README.md` ("Adding a jurisdiction"). `tools/` holds the downloader, the text-cleanup helpers, the SKILL.md generator, the library check (`tools/verify.py`) and one build script per jurisdiction as worked examples. Three points from that procedure apply to every build: read each site's robots file in full and its terms of use before the first request; if a court site refuses scripted requests but its robots file and terms allow access, read it through the user's browser and check the copied text against a hash computed in the page; and if neither route is allowed, stop and list the official address for the user to save by hand (see `example-skills/DOWNLOADS-NEEDED.md`). Text taken from a research connector instead of the official page must be labelled as unconfirmed in the generated skill.

### Step 3 — Build the opinions index

Open each opinion (or the pre-extracted opinions file) and build `opinions-index.md` with:

- A table mapping **opinion number → short title → year → topic → rules implicated**.
- A **topic cross-reference** (confidentiality, conflicts, trust accounts, UPL, advertising, etc.) pointing at the opinion numbers.
- **Reliability notes** warning about superseded opinions, renumbering after any major rules overhaul (e.g., California's 2018 renumbering, Nevada's 2006 transition from SCR 150–203.5), and revision markers.

Do **not** paraphrase holdings in the index beyond a one-line topic tag. The skill tells the downstream AI agent (Claude or Gemini) to always open `opinions-full.md` before quoting, so the index must not tempt reliance on summaries.

### Step 4 — Generate the state-specific SKILL.md

Read `references/output-skill-template.md` and fill in the placeholders:

- `<STATE>` — full state name (e.g., "California", "Utah").
- `<xx>` — lowercase postal abbreviation (e.g., "ca", "ut").
- `<XX>` — uppercase postal abbreviation.
- `<RPC_CITATION>` — the state's preferred rule citation form (e.g., `Cal. R. Prof. Conduct`, `RPC`, `DR`, `Texas Disciplinary R. Prof'l Conduct`). When unsure, ask the user or default to the form in the user's jurisdiction's Bluebook Table 1.3.
- `<COURT_RULES_NAME>` — name of the admissions/discipline rules volume (e.g., "California Rules of Court Title 9", "Utah Supreme Court Rules of Professional Practice").
- `<ETHICS_COMMITTEE_NAME>` — the issuing body of the state's ethics opinions (e.g., "State Bar of California Standing Committee on Professional Responsibility and Conduct (COPRAC)", "Utah State Bar Ethics Advisory Opinion Committee").
- `<SPECIAL_RULES>` — state-specific items (e.g., California Rule 5-100 predecessor / current Rule 3.10; California's separate State Bar Act in the Business and Professions Code; New York's Part 1200; Texas's Disciplinary Rules vs. Disciplinary Rules of Professional Conduct distinction).
- `<IOLTA_RULE>` — the state's IOLTA citation.
- `<TRIGGERS>` — state-specific keywords in addition to the generic ones.

The description field must stay under **1024 characters** — the skill packager enforces this. Keep it aggressive enough to trigger (mirror the NRPC skill's pushiness) but tight.

### Step 5 — Validate and package

Run the skill-creator's validator and packager:

```bash
python -m scripts.package_skill <path/to/ethics-check-xx> <output-directory>
```

If validation fails (description length, missing frontmatter, bad file names), fix and re-run. The packager produces `ethics-check-xx.skill`.

For Claude, save the packaged file to the user's workspace folder (the one they selected) and return a `computer://` link so they can install it. For Gemini, instruct the user that they can simply copy the raw `ethics-check-<xx>` directory into their `.agents/skills/` or `~/.gemini/config/skills/` folder without needing the `.skill` file.

### Step 6 — Verification pass

Before handing off, run a short quality check on the generated skill:

1. **Coverage spot check.** Open `references/rpc.md` of the output and verify at least three high-use rules are present in full: Rule 1.6 (confidentiality), Rule 1.7 (current-client conflicts), Rule 1.15 (trust accounts). If the state numbers differ (California), verify the equivalents (e.g., Cal. R. 1.6, 1.7, 1.15).
2. **Opinions sanity check.** Confirm the opinions index table row count matches the number of opinion sections in `opinions-full.md`.
3. **Frontmatter check.** Confirm the YAML frontmatter parses and description is under 1024 characters.
4. **Authority-hierarchy check.** Confirm SKILL.md lists the state's own rules and opinions as primary, not the ABA Model Rules.
5. **Fabrication check.** Grep the generated files for any citation placeholders (e.g., `TODO`, `XXX`, unresolved `<…>` tokens) and remove them. Never ship a skill with unresolved placeholders.

Report the results of all six checks to the user, and only then deliver the `.skill` file.

## Hard Rules

1. **Never invent authority.** If source materials are missing, build only the sections you have and flag the gap — never ghostwrite rules or opinions.
2. **Do not treat ABA Model Rules as primary.** The generated skill must instruct the downstream AI agent to apply the target state's rules first; ABA Model Rules (where adopted) are referenced only as background.
3. **Respect state-specific regimes.** California and New York in particular diverge significantly from ABA Model Rules numbering and scope. Do not cut-and-paste the Nevada authority hierarchy without adjustment — use the template's placeholder system.
4. **Keep reference files editable.** Do not compress, minify, or reflow the source text. The downstream AI agent will open these files and quote from them.
5. **Flag OCR uncertainty.** If the user's PDFs required OCR, include a disclaimer at the top of the affected reference files so the downstream AI agent knows to double-check against the official source.
6. **Preserve revision history.** When the state has renumbered its rules (e.g., California 2018), keep both the current numbering and a short note about the transition, so older opinions cross-reference cleanly.

## State-Specific Considerations (quick reference)

The output-skill template is state-agnostic, but a few jurisdictions require named adjustments. Before generating, scan `references/state-specific-notes.md` for the target state and fold in any flagged issues.

## Handing off

After the `.skill` file is delivered, suggest the user:

1. Install it in Claude Code, Cowork, or Gemini IDE.
2. Run one or two ethics questions through it as a smoke test.
3. Iterate — the `skill-creator` skill can optimize the generated skill's description and run evals if the user wants formal benchmarking.

If the user wants multiple states at once (e.g., "do this for UT, AZ, and ID"), run the workflow sequentially rather than in parallel — each state needs a separate materials pass.

## Reference Files

| File | Purpose |
|---|---|
| `references/source-materials-checklist.md` | The five always-needed source categories, plus the canonical public source for each state. |
| `references/extraction-guide.md` | How to split a combined bundle into the five reference files, and how to handle PDFs, DOC files, and OCR. |
| `references/output-skill-template.md` | The full `SKILL.md` template for the generated skill, with placeholders. |
| `references/state-specific-notes.md` | Adjustments for jurisdictions that diverge from the ABA/Nevada pattern (California, New York, Texas, D.C., federal admin tribunals). |
| `scripts/build_ethics_skill.sh` | Optional helper script that wraps the extraction + packaging steps for a provided bundle. |
| `tools/` | Build tooling used for the example library: `README.md` (procedure), `fetch.sh`, `common.py`, `build_skillmd.py`, `verify.py`, and a `build_<xx>.py` per jurisdiction. |
| `example-skills/` | Built, partial, and stub skills for every U.S. jurisdiction; `ROADMAP.md` and `CONTRIBUTING.md` in the repository root explain what is next and how to add to it. |

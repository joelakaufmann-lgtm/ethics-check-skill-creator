# Build tools

Helper scripts used to build the skills in `example-skills/`. They are part of the base skill (MIT). Python 3 standard library only, plus `pdftotext` (poppler) and `curl`.

| File | What it does |
|---|---|
| `common.py` | Cleans `pdftotext -layout` output and converts HTML fragments to text without rewording. |
| `fetch.sh` | Downloads a numbered sequence of pages, one at a time with a pause. Read the site's terms and robots file first. |
| `build_skillmd.py` | Fills the generated-skill `SKILL.md` template from `jurisdictions/<xx>.py` and enforces the 1,024-character description limit. |
| `jurisdictions/<xx>.py` | The jurisdiction-specific wording for one skill. Every statement must be found in the bundled reference text. |
| `build_tx_rules.py`, `build_tx_opinions.py`, `build_fl.py`, `build_il.py` | Worked examples: turn downloaded sources into reference files. Each takes the folder of raw downloads and the output `references/` folder as arguments. |
| `build_stubs.py`, `stubs_data.py` | Wrote the placeholder `STATUS.md` files. |
| `verify.py` | Checks the whole library. Run it before every pull request. |

Raw downloads are not kept in the repository. Keep them in a scratch folder, one directory per jurisdiction, and keep scripts out of that folder.

```bash
python3 tools/build_skillmd.py example-skills tx
python3 tools/verify.py
```

## Adding a jurisdiction: the procedure used for the December 2026 builds

Follow this in order. Worked examples: `build_oh.py` + `jurisdictions/oh.py` (complete, PDFs plus opinions with status), `build_pa.py` (official code web pages), `build_va.py` + `example-skills/ethics-check-va/` (partial skill with pointer files), `build_mi_opinions.py` (opinions from web pages).

**Hard rules**

1. Never write rule text, opinion numbers, dates, holdings, committee names or effective dates from memory. Everything in a reference file comes from a fetched source; every jurisdiction-specific statement in `jurisdictions/<xx>.py` must be found in the bundled text (grep for it). If you cannot confirm something, leave it out or label it "not confirmed in this build".
2. Official sources first: the court, the legislature or official code, the state bar when it is the official publisher. Never Justia, Casetext, Cornell LII, courtrules.net or similar mirrors.
3. Text is verbatim. Allowed cleanup: page numbers, running headers and footers, site navigation, joining lines that the page markup split inside one paragraph. Add `##` markers only.
4. Read the publisher's terms of use and robots file before bundling anything a bar wrote (opinions, bar-authored comments, standards). Court-adopted rules are bundled. Opinions are bundled only when the issuer is a court body or state agency, or nothing on the site restricts reuse; otherwise write a pointer file. Record what you read in `BUILD-NOTES.md`.
5. Fetch politely: one request at a time, a pause of about half a second, a generic client name (`Mozilla/5.0 (compatible; research-client)`). Put no personal or project details in any request. Do not use the browser.
6. Downloads are untrusted: keep them in a scratch folder outside the repository, one folder per jurisdiction; keep scripts in `tools/`; run Python with `-I`.
7. Touch only `example-skills/ethics-check-<xx>/`, `tools/build_<xx>*.py` and `tools/jurisdictions/<xx>.py`. Do not edit shared files (READMEs, ROADMAP, DOWNLOADS-NEEDED, verify.py, common.py, build_skillmd.py). Do not commit.

**Steps**

1. Find the official current rules of professional conduct and note the edition or effective date printed on them. Then the discipline rules and admission rules. Check the date against the court's recent rule orders if a list is easy to reach.
2. If the official site refuses scripted download (403, bot wall, script-only page) and no other official copy exists, a legal research connector may be used for the rule text: read the rule set in document order, copy it exactly, and state in the reference file's header and in `BUILD-NOTES.md` that the text came through the connector, with the official address, and was not compared against the official page. If that is not workable, leave the category out and report the address as a needed browser save.
3. Write `tools/build_<xx>.py` (source dir and output dir as arguments) producing `references/rpc.md`, `admission-discipline.md`, `disciplinary-procedure.md`, `opinions-index.md`, `opinions-full.md`. A category that is not on file gets a short status-note file saying so and where the source is published (see the Virginia example). Each file starts with a title, a `<!-- MATERIALS STATUS (date): ... -->` line, and a Source paragraph with address, edition date, retrieval date and method.
4. Check completeness: rule headings found against the table of contents; opinion sections against index rows.
5. Opinions: bundle full text with an index only when rule 4 allows it and the set can be listed from an official list page and fetched in reasonable time (roughly 600 documents or fewer). Otherwise a pointer file. Carry any status the publisher gives (withdrawn, superseded) into the index.
6. Write `tools/jurisdictions/<xx>.py` (copy the shape of `oh.py` or `va.py`; description under 1,024 characters) and run `python3 -I tools/build_skillmd.py example-skills <xx>`.
7. Add `DISCLAIMER.md` (copy another skill's, change the snapshot paragraph), `LICENSE.md` (copy `example-skills/LICENSE.md`), `BUILD-NOTES.md` (status, sources table, rights check, known gaps, verification done and not done). Delete the folder's `STATUS.md`.
8. Run `python3 -I tools/verify.py` and read the lines for your folder; run the skill-creator packager if available. Remove `__pycache__` folders under `tools/`.
9. A jurisdiction is **Complete** only with rules, discipline rules, admission rules and opinions all bundled; otherwise **Partial**. If not even the conduct rules can be obtained, leave the stub in place and add an "Update" section to its `STATUS.md` saying what was tried.

# Build tools

Helper scripts used to build the skills in `example-skills/`. They are part of the base skill (MIT). Use Python 3.10 or later, Poppler (`pdftotext` and `pdfinfo`) and `curl`. The optional packager also uses PyYAML.

| File | What it does |
|---|---|
| `common.py` | Cleans `pdftotext -layout` output and converts HTML fragments to text without rewording. |
| `fetch.sh` | Downloads a numbered sequence of pages, one at a time with a pause. Read the site's terms and robots file first. |
| `build_skillmd.py` | Fills the generated-skill `SKILL.md` template from `jurisdictions/<xx>.py` and enforces the 1,024-character description limit. |
| `jurisdictions/<xx>.py` | The jurisdiction-specific wording for one skill. Every statement must be found in the bundled reference text. |
| `build_tx_rules.py`, `build_tx_opinions.py`, `build_fl.py`, `build_il.py` | Worked examples: turn downloaded sources into reference files. Each takes the folder of raw downloads and the output `references/` folder as arguments. |
| `build_stubs.py`, `stubs_data.py` | Wrote the placeholder `STATUS.md` files. |
| `verify.py` | Checks the whole library. Run it before every pull request. |

## International source guides

Use [the international workflow](../references/international.md) and the standalone builder for non-U.S. work. The two-letter builders, five-file split and December replay commands below cover U.S. jurisdictions only.

```bash
python3 -I scripts/international.py list gbr
python3 -I scripts/international.py build outputs/review gbr-ew gbr-sct gbr-nir --license example-skills/LICENSE.md
python3 -I tools/verify.py
python3 -m unittest discover -s tests
```

For a library update edit the profile, check the access log, rebuild to staging and compare with the existing guide. The verifier expects the published guides to match their profile, template, source records and library licence. Keep enriched editions separate until their coverage and reproduction rights have been reviewed.

## Keeping new downloads traceable

For permitted public HTML sequences use `bash tools/fetch.sh DIRECTORY 'https://publisher.example/opinion-%d/' FIRST LAST DELAY_SECONDS`. Choose a new directory for each edition. The script records URLs, HTTP results and SHA-256 in `downloads.jsonl`. Use only public URLs without credentials. The `_done` marker requires success for the entire requested range. Repeating the same request reuses previously saved pages only if the URL and checksum match. Examine page titles and contents before building. The script cannot determine whether a publisher allows reuse or whether the text is complete.

## Recovering a previous build

Keep a durable, private copy of the original downloads outside Git. Use one directory per jurisdiction and date. Keep source filenames, requested and final URLs, dates, SHA-256 checksums, any access or reuse restrictions, and the exact builder command. Do not treat temporary storage as an archive. Verify checksums before rebuilding and inspect failed responses even when their extensions look right.

For the December layout, run `python3 -I tools/replay.py /path/to/December` in a repository checkout. Append codes such as `ma ms dc` for a subset. This runs local builders on temporary copies and compares generated references byte for byte. It skips hand-written pointers, imported examples and skill packaging. A match does not establish legal accuracy, completeness, currency or reuse rights.

Older collections may contain only search pages for a later build. Full replay reports and skips the collections in `LATER_INPUTS` in `replay.py` if the required later capture is absent. If any are present, the builder runs and reports incomplete or changed inputs. An explicit request for a missing source set fails. Maryland always runs from the notes in its builder.

| Input relative to December | Builder use |
|---|---|
| `<xx>/src/` | Default input, including Kentucky and New Jersey connector copies |
| `ma/browser/`, `ms/browser/`, `nh/browser/`, `dc/browser/` | Browser captures. Keep nested directories and the two D.C. text lists intact. |
| `mo-descrybe/src/` | Unconfirmed Missouri connector records |
| `tx/src/` and `tx/ops/` | Separate rules and opinions builders |
| `mi/src/` | Both Michigan builders use the same input |
| `hi/src/` | Both Hawaiʻi builders use this folder. See the December 12 instructions below. |
| `mp/src/` | The Northern Mariana Islands builder uses the three public court PDFs below. |
| `fl/src/` and `probe/` | Florida takes the probe directory as its third argument |
| `pkg/` | Earlier .skill archives. Check contents against the chosen revision before using them. |

The five imported examples (AZ, CA, NV, NY, WA) have separate histories. See their build notes.

### December 20 U.S. review

For Nevada save the four [Legislature publications](../example-skills/ethics-check-nv/BUILD-NOTES.md) as `rpc.html`, `scr.html`, `nrs049.html` and `nrcp.html` in a private input directory. Keep the original bytes. Compare a changed file by provision and effective date before revising its digest in `build_nv.py`. To include the December 3 remote-practice supplement, save ADKT 633 and both clean exhibits as `633.pdf`, `633A.pdf` and `633B.pdf` under ORDERS. Use Poppler pdftotext. Omit `--orders ORDERS` for the two base rulebooks and privilege and discovery selection only.

```bash
python3 -I tools/build_nv.py INPUTS STAGING --orders ORDERS
python3 -I tools/build_nv.py INPUTS example-skills/ethics-check-nv/references --check --orders ORDERS
python3 -I tools/us_review.py
python3 -m unittest discover -s tests -p 'test_us_review.py'
```

Each December 20 section in BUILD-NOTES.md contains a dated finding and local starting lines. Confirm the headings and any limitations before changing a table. Keep the generated instructions and corresponding wiki note in sync. Run `python3 -I tools/us_review.py --write` to regenerate the [report](../docs/us-source-review.md) after review. Use a new dated section for subsequent research. The report checks the recorded findings offline and does not fetch source updates.

### December 17 primary sources and archives

[Source recovery](../wiki/recovery/index.md) · [Maine opinion archive](../wiki/maine/index.md)

- **Maine Opinion 221 and punctuation.** Run `python3 -I tools/maine_archive.py CAPTURES MAINE_SRC NEW_MARKS_FILE` with the six HTML inputs listed in `SOURCES` and the December `me/src` directory. Use identity replays for the dated captures and keep originals private. Verify the output against `tools/maine-marks.json`. It records the digest of each affected extracted body and the zero-based positions of punctuation changes. The base `build_me.py` applies only those reviewed substitutions. For new editions, compare the source text first. The 221 guide is separate editorial work. Never treat the blank current body as evidence of withdrawal.
- **Maine attachment ledger.** The reviewed `tools/maine-attachments.csv` maps the Board row and record ID to the archive timestamp, PDF page count, SHA-256 and original research check. For an offline replay save the reviewed captures privately as `ROW-TIMESTAMP.bin`. Run `python3 -I tools/build_me_attachments.py CAPTURES NEW_FILE` with Poppler and compare with `references/opinion-updates.md` in the Maine package. Verify the 54 labeled rows and the extra unlabeled #226 link. Duplicated checksums have specific explanations in the guide.
- **Kentucky.** Run `python3 -I tools/build_ky_safekeeping.py E458_PDF RULE_5_8_JSON NEW_STAGE` against the reviewed KBA PDF and connector record. Compare the separate supplement against the current court edition. Keep the dated quotation distinct from Bar commentary.
- **Northern Mariana Islands.** Recheck the [chronology and order sources](../example-skills/ethics-check-mp/references/amendments.md) separately from the base builder. A press release or legislative record cannot supply missing operative text.

### December 17 coverage reconciliation

The [sixth review](../wiki/reconciliation/index.md) covers four newly represented advisory categories and a separate Maine audit. Use `python3 -I tools/<builder>.py SOURCE NEW_STAGE` with reviewed private captures, Poppler and a fresh output path per builder. Verify the hashes in each builder and compare the staged references with the package before publication. Keep the LSC source, attribution, changes and CC BY-SA 4.0 notices with each adaptation.

| Builder | Inputs and output |
|---|---|
| `build_as4.py` | Pass the `AO-2014-008.pdf` file itself as SOURCE. The two American Samoa opinion files are written directly into NEW_STAGE. |
| `build_mp4.py` | `mlsc13.pdf` and `cfr25.pdf` produce the Northern Mariana Islands opinion text and the updated board governance rules. |
| `build_vi4.py` | `olc77-31.pdf` produces the two Virgin Islands opinion files for the federal prosecutor advisory. |
| `build_me_wy4.py` | `map.pdf` and `fund.pdf` produce the two Maine court rule supplements. `ao17.html.txt` (rendered page text) and `cfr.pdf` produce the Wyoming advisory and regulation. |

The last three builders stage files under `ethics-check-<code>/references/`. Keep the separately curated index and research notes when updating supplements. A replay of the earlier base sources alone cannot verify later additions.

### December 17 opinion source review

The [fifth review](../wiki/provenance/index.md) covers 12 U.S. skills. Rebuild from permitted local source copies with `python3 -I tools/<builder>.py SOURCE NEW_STAGE`. Use an empty, previously nonexistent output path for each builder. Compare the staged `ethics-check-<code>/references/` files with the checked-in copies. Review the original scans when a hash or a page boundary changes. The raw captures remain outside the public repository.

| Builder | Scope and source boundary |
|---|---|
| `build_northern12.py` | Alaska and New Mexico judicial advice and South Dakota official opinion 24-01. The PDF names and checksums are in `SOURCES`. Preserve the citation discrepancy in 24-01. |
| `build_caribbean12.py` | Puerto Rico volume I, the federal excerpts on representing judges and the separate Virgin Islands jurisdiction memorandum. The latter leaves the ethics category open. |
| `build_kentucky12.py` | Use primary passages from cases c1881350 and c1773318 in `kentucky.json`. Verify the court’s disposition of each historical judicial opinion. |
| `build_practice12.py` | Chrome inner text for American Samoa and the original PDFs for Kentucky, the Northern Mariana Islands and Guam. Names and SHA-256 values appear in `HASHES`. Uses Poppler. Only the federal opinion on representing Guam fills an advisory category. |

Pennsylvania and New Hampshire use checked transcriptions. Verify the letters against the linked volume pages. The New Hampshire court order is a separate authority. Wyoming contains an original guide to a linked publication. Legacy replay compares unaffected outputs only. Run the relevant supplemental builders as well as `tools/replay.py`. Confirm that each new “Opinion source review” entry matches its build notes and that the scope warning appears beside each upgraded download.

### December 17 advisory opinion review

The [advisory review](../wiki/advisories/index.md) covers 26 U.S. skills. Keep each “Advisory opinion review” paragraph identical in the wiki note and packaged build record. Regenerate the instructions, update the imported Arizona skill manually and verify the limits next to the downloads. Check the source editions and [publication conditions](../example-skills/TERMS-AUDIT.md).

Run each builder as `python3 -I tools/BUILDER.py SOURCE NEW_STAGE`. Use the local captures named in each module. Keep original downloads outside the repository. Compare the staged references with the individual skill files. The base replay excludes replaced files and supplemental sources checked separately.

| Builder | What to check |
|---|---|
| `build_central26.py` | Five public opinion sets, plus Kentucky and Missouri court-rule research copies. Confirm Missouri’s formal series against the opinion index. |
| `build_il26.py` | For this builder pass the redacted Cook County PDF and a new references directory. Verify that all three redactions are intact. |
| `build_east26.py` | Maryland, Vermont and Delaware public advisory texts and the New Hampshire candidate directory. Track ambiguous numbers separately. |
| `build_west26.py` | Arizona court orders and historical transcription, Colorado and Utah judicial advice, and North Dakota Attorney General letters. Preserve the marked name omission in 95-L-154. |
| `build_territories26.py` | Statutory excerpts for Guam and the Northern Mariana Islands, the American Samoa trial order and the Oklahoma judicial panel and court passages. Check PDF extraction against the originals. The Puerto Rico and Virgin Islands guides are original research notes. |

### December 16 authority and scope review

The [authority review](../wiki/authority/index.md) collects the findings for 33 jurisdictions. Keep the “Authority and scope review” paragraph in each wiki note aligned with its build record. Check the scope notice beside each upgraded download. The label describes category coverage. It does not certify currency or rights for an entire series.

Run each offline builder from the repository root with `python3 -I tools/` followed by its command below. Use a fresh output directory and the source names in the module. Compare all outputs to the corresponding references before packaging. Preserve the source edition and check for later court action. Keep source captures outside the published tree.

| Command or module | Inputs and checks |
|---|---|
| `build_public_ethics.py SOURCE STAGE [as dc gu mp ok pr sc vi]` | Hash-checked source editions. Compare the nine staged court, legislative and commission files, including both D.C. supplements. Keep the March 2016 deletion ahead of the earlier Rule XI text. |
| `build_east33.py ct\|ma\|nh SOURCE NEW_REFERENCE_DIR` | Use one lowercase code per run. Check the official public-service opinions separately from the unconfirmed New Hampshire rule copies. |
| `build_nj_east33.py SOURCE NEW_REFERENCE_DIR` | Use the State Library PDFs and the court rule JSON format described in the module. Verify the supplement to Opinion 735 alongside the original. |
| `build_west33.py SOURCE STAGE` | Six finding aids from browser text, link pairs and the North Dakota rule index. Exclude private summaries. |
| `build_midwest33.py` | Imported by the IA, KY, MO, MS and WI builders. Check the Iowa transcription against printed page 103 and compare each other set of identifiers with the issuing directory. |

### December 16 opinion and reuse review

The [opinion review](../wiki/reuse/index.md) draws each finding from the matching jurisdiction note. Keep its “Opinion reuse review” paragraph identical to the packaged build notes. Regenerate the jurisdiction instructions after editing a note and check the imported NY and AZ skills separately. Consult the [permissions audit](../example-skills/TERMS-AUDIT.md) before reusing any text.

Run these offline builders from the repository root with `python3 -I tools/` followed by the indicated command. Use the source captures and PDF editions in the corresponding build notes. Use a new directory for each staged result. Compare every emitted file with the corresponding reference before packaging. The legacy replay comparison excludes the separately generated files.

| Command | Staged references and checks |
|---|---|
| `build_advisories.py CODE SOURCE STAGE` | FL court admission and three approved UPL opinions, NC adopted opinions and two rule sets, KY and NJ court reviews, or DC scanned UPL materials and selected orders. Use lowercase codes. Verify the original scans before quoting the OCR. |
| `build_central_advisories.py SOURCE STAGE` | Alabama opinions from the two named judicial research PDFs. Keep informal letters within the decisions. |
| `build_west_advisories.py SOURCE STAGE` | Oregon directory and formal texts from the dated copyright page and 194 PDFs. Recheck the publisher notice against `oregon-notice.md`, used by `build_or.py` for rule files. Preserve the entire notice and check restrictions for every release. |
| `build_ny_history.py SOURCE STAGE` | The scan and matching OCR as `nybook.pdf` and `nybook.txt`, 15 Senate pages as `nysenateSECTION.html` and Board compilation as `nybole.pdf`. The July rules extract and joint-order notes have separate sources. |
| `build_ethics_rulings.py SOURCE STAGE [mp pr vi vt]` | Stages subdirectories by skill for four judicial decisions. The decisions remain separate from advisory coverage. Compare dates, dissenting views and subsequent law. |

### December 16 review of 47 U.S. skills

The [coverage review](../wiki/coverage/index.md) links all 47 notes to the primary sources or research leads. Each corresponding build record has a dated source check. The instruction builder reads its publication label from the repository’s build notes, even when generating to a temporary folder. Update the record and the wiki together. Review the three imported instruction files (AZ, CA and NY) separately.

Use fresh staging directories. The replay tool checks the base references only where `MANUAL` or `SUPPLEMENTS` lists separate files. Retain the staged output and verify each supplement independently against the checked-in reference before merging. Keep source downloads private.

| Builder | Additional inputs or separate comparison |
|---|---|
| `build_court_updates.py CODE SOURCE STAGE` | Run once per code with the public PDFs named in `SOURCES` (key plus .pdf), `VA_ORDERS` or `GA_ORDERS`. The last uses the listed Descrybe case IDs for judicial copies. The script checks SHA-256 and uses Poppler’s pdftotext. Review column order, charts, amendment marks and final court versions. |
| `build_series.py mi` and `build_series.py ri` | Pass the input folder then the staged references folder. Use Michigan ch8.htm or the Rhode Island competence order and 29 opinion PDFs. The three series reviews and Arkansas leads are editorial notes. |
| `build_court_supplements.py ia` or `ky` | Pass the input folder then the staged references folder. Use the six Iowa chapters or Kentucky Order 2026-42. Keep the future order separate. |
| `build_la.py` and `build_tn.py` | Include `court-20261216/` inside each jurisdiction’s src directory. `build_south.py` checks the named browser captures and Louisiana appendix PDF. |
| `build_wv_opinions.py` | Use the `wv/src/leo` directory with the 112 PDFs. Run before `build_wv.py`. Expect uncorrected OCR. Compare the page markers with the scans. |
| ND, UT, WY, VI and GU | Retain the North Dakota topic HTML files under `nd/src/nd/`, Utah’s `ut15.pdf`, Wyoming’s `rule10-2026.pdf`, the Virgin Islands `212.pdf` and Guam’s `gu_cle.pdf` in their respective inputs. |

### December 16 inputs for the five partial U.S. builds

Use a separate private archive directory for each collection. Leave previous downloads intact. These snapshots have different coverage limits. Review the linked build notes and source dates before using a new edition.

| Jurisdiction | Inputs relative to the archive root |
|---|---|
| [Maryland](../example-skills/ethics-check-md/BUILD-NOTES.md) | No input files. The builder renders selected Title 19 research notes and citations. Regeneration does not recheck the court orders. |
| [Oklahoma](../example-skills/ethics-check-ok/BUILD-NOTES.md) | In `ok/src/`, keep the archived court index `t5.html`, Foundation copy `trust.pdf`, Board compilation `rules.pdf` and OBA files `post-sitemap1.xml` through `post-sitemap10.xml`. The two PDFs cover Rule 1.15 and historical admission rules. Check the later Rule Five order separately. |
| [South Carolina](../example-skills/ethics-check-sc/BUILD-NOTES.md) | Copy the contents of `sc-practice-of-law/` to `sc/src/` so that `sc/src/manifest.json` sits alongside the Part IV rule files. Preserve nested directories including Rule 407. The builder excludes the appendices. |
| [U.S. Virgin Islands](../example-skills/ethics-check-vi/BUILD-NOTES.md) | Put `211.pdf`, `212.pdf`, `VI Bar Rules.docx` and `VI SCt Rules - Atty Discipline.docx` directly in `vi/src/`. Keep the historical court files separate from the obsolete compilation. Check subsequent orders. |
| [Vermont](../example-skills/ethics-check-vt/BUILD-NOTES.md) | Use `vt/src/` with the twelve PDFs named in the build notes and `bar-conflicts.html`. Retain the historical texts, amendment orders and future changes separately. The Bar file supplies conflict opinion locators. |

Run `python3 -I tools/replay.py /path/to/archive md ok sc vi vt` to require all five. To regenerate the analyst instructions separately, use `python3 -I -B tools/build_skillmd.py outputs/staging md ok sc vi vt`. When calling the reference builders directly, supply the source folder and a fresh output path ending in `references`. Maryland takes only that output path. For example, use `python3 -I tools/build_md.py outputs/staging/ethics-check-md/references` and `python3 -I tools/build_sc.py /path/to/sc-practice-of-law outputs/staging/ethics-check-sc/references`. Let the builders create those output directories.

### December 12 inputs for Hawaiʻi and the Northern Mariana Islands

For each source folder save the retrieval date as `YYYY-MM-DD` in `retrieved.txt`. These builds use a single retrieval date per jurisdiction. If collecting on different days, record dates per document and adjust the source labels. Keep the archive private. For older collections a full replay reports and skips an absent `hi/` or `mp/`. Explicitly requesting either code requires its inputs.

- **Hawaiʻi.** Use manual saves of `hrpcond_ada.pdf`, `rsch_ada.pdf` and `rdb_ada.pdf`. Do not automate collection from the Judiciary. For the separate Disciplinary Board publisher, save the index as `db_fo.html` and the 19 linked documents with original basenames under `fo/`. Check the Board’s terms and request delay first. For each image-only document (31, 32, 36, 40, 44, 47 and 48), compare the transcription with each page. Put the lowercase SHA-256 of the PDF on the first line of `ocr/<number>.txt`, then the checked text from the caption onward. The builder rejects a mismatched scan. See the [edition record](../example-skills/ethics-check-hi/BUILD-NOTES.md).
- **Northern Mariana Islands.** Use permitted manual saves of `court_rule-r07-u72.pdf` and `Rules of Admission. 2025.08.04.pdf`, plus the April 2, 2026 order as `nextgen-order.pdf`. The Title IX builder checks the 27-page edition against its contents. Keep the scoring order separate and preserve its citations. The [2015 discipline edition](../example-skills/ethics-check-mp/BUILD-NOTES.md) omits the later Rule 5(d). Review the warnings and tests when adding a new order or replacing an edition.

For local sources under `outputs/us-sources/`, run `python3 -I tools/replay.py outputs/us-sources hi mp`. Generate the instructions separately using `python3 -I -B tools/build_skillmd.py outputs/staging hi mp`. Both modules supply a custom body to preserve their different authority rules.

## December 20 state rebuilds

Open the [state register](../wiki/rebuild/index.md) for the scope and legal limits of each build. The [first review](../docs/us-source-review.md) includes six other U.S. jurisdictions. Keep the retrieved files outside Git. All commands below are local and take saved inputs. The public checkout alone can run the manifest, edition and wiki tests.

### Reproduce the 28 state comparisons

Start with a separate working copy of the archive described below, including the saved opinion sources. Apply the files in [us-rebuild.csv](us-rebuild.csv) inside each state’s replay input folder. Most use `CODE/src`, Mississippi uses `ms/browser` and Missouri uses `mo-descrybe/src`. Paths beginning with `comparisons/` go under the same folder. Preserve the prior edition and the new download when the URL was reused. Illinois needs the November 19 PDF as `comparisons/il-previous.pdf` and the December 16 PDF as `il_rules_full.pdf`. The earlier archive by itself cannot reproduce the updated Illinois, Nebraska, Rhode Island and Utah outputs.

The manifest records the filename, role, SHA-256 and publication address. Rows marked `archive` use saved sources. Rows marked `primary` identify the downloads for the rulebook comparison. Descrybe entries identify the version and chunk count. The text file contains only the source chunks in document order joined by two newlines and a final newline. Exclude connector summaries. For each state the set digest covers the ordered primary or archive rows as UTF-8 filename, one space, lowercase digest and LF. Older opinion inputs and specialist supplements outside the manifest retain their own provenance.

```sh
python3 -I tools/rebuild_us.py /path/to/working-archive
python3 -I tools/rebuild_us.py /path/to/working-archive il ri ut
```

The script checks input hashes, runs the base builders in isolation and compares the resulting files and [supplement selections](us-rebuild.json) with the library. Add `--output /path/to/empty-folder` to stage the comparison files while still checking the base files. Review new or changed dates and the full text between the specified headings before changing the manifest. Recheck scans, columns, annotations, strikeouts and source-site reuse restrictions at the publisher.

### Reproduce the remaining state builds

Use the source layout and edition in each skill’s build notes. For the regional scripts in the table run `python3 -I tools/SCRIPT CODE INPUTS example-skills/ethics-check-CODE/references --check`, replacing each uppercase parameter. Arizona takes no code. Without `--check`, supply a new staging directory as the destination. The scripts compare the files they produce. Independent publications and previously validated historical imports can remain outside a given script.

| Script | States | Inputs and scope |
|---|---|---|
| `build_nv.py` | NV | Run `python3 -I tools/build_nv.py INPUTS example-skills/ethics-check-nv/references --orders ORDERS --check` for the pilot and its remote-practice supplement. |
| `build_pacific_refresh.py` | CA, WA | State publication directory with rules, orders and index material. |
| `build_arizona_refresh.py` | AZ | State source directory. Reproduces the selected orders supplement. |
| `build_western_refresh.py` | CO, HI, WY | State source directory. Compare base outputs separately with `replay.py`. |
| `build_atlantic_refresh.py` | CT, NJ, NY | Shared regional source folder with the three state directories. |
| `build_northeast_refresh.py` | MA, MD, NH, PA | State directory with archived inputs and new authorities. |
| `build_southern_refresh.py` | FL, LA, TX | State directory with rule, opinion and order inputs. |
| `build_southeast_refresh.py` | GA, KY, NC, SC, TN | State directory with individual captures and supplements. |

### Check a release

Keep the original December 20 source review in each skill. The first paragraph under `## U.S. rebuild` supplies the later finding in generated instructions and the wiki. Update the matching jurisdiction page, its source record and relevant topic pages before refreshing navigation. The [wiki maintenance guide](../wiki/AGENTS.md) describes how to preserve the history.

```sh
python3 -I tools/us_review.py
python3 -I tools/verify.py
python3 tools/ethics_wiki.py refresh
python3 tools/ethics_wiki.py check
python3 -m unittest discover -s tests
```

## Wiki history recovery

The [recovery table](wiki-history-recovery.csv) records edits made in Git between
[a3d259b](https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator/commit/a3d259b5b40f9f3e5bcd39c4bce84bd29e5247a0)
and [05e7b04](https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator/commit/05e7b0433281cacf26fc4f06f35a10a940746064)
that preceded history entries 418–419 and 426–446. Each row gives the next
sequence number and the SHA-256 of the exact note bytes in each commit. The
five blank fields denote new guides. For the other 18 notes the earlier text
was recovered from Git and saved in the version archive. The next history
entry for each note already preserved its intervening version.

The separate 26 outstanding edits were recorded in entries 502–527. The
original log remains intact. The wiki test compares every transition with the
archived text and this fixed table, even in a checkout without Git history.
Record new changes through the [wiki workflow](../wiki/AGENTS.md).

## Generating a jurisdiction entry

```bash
python3 -I -B tools/build_skillmd.py outputs/staging tx
python3 -I tools/verify.py
```

## Adding a jurisdiction: the procedure used for the December 2026 builds

Follow this in order. Worked examples: `build_oh.py` + `jurisdictions/oh.py` (complete, PDFs plus opinions with status), `build_pa.py` (official code web pages), `build_va.py` + `example-skills/ethics-check-va/` (partial skill with pointer files), `build_mi_opinions.py` (opinions from web pages).

**Hard rules**

1. Never write rule text, opinion numbers, dates, holdings, committee names or effective dates from memory. Everything in a reference file comes from a fetched source; every jurisdiction-specific statement in `jurisdictions/<xx>.py` must be found in the bundled text (grep for it). If you cannot confirm something, leave it out or label it "not confirmed in this build".
2. Official sources first: the court, the legislature or official code, the state bar when it is the official publisher. Never Justia, Casetext, Cornell LII, courtrules.net or similar mirrors.
3. Text is verbatim. Allowed cleanup: page numbers, running headers and footers, site navigation, joining lines that the page markup split inside one paragraph. Add `##` markers only.
4. Read the publisher's terms and robots file before collecting material. Check access and redistribution separately. If permission is unclear, use only permitted identifiers or pointers. Record the basis in `BUILD-NOTES.md`.
5. Use one request at a time and honor publisher delays. Stop on an access restriction. Where permitted, a normal browser save can preserve a document that requires rendering. Check the file signature, edition, hash and contents before extraction.
6. Keep raw downloads separate from trusted code. Run the repository builders with `python3 -I` and write results to staging.
7. Keep changes scoped to the requested work. Update coverage and download notes when their status changes.

**Steps**

1. Find the official current rules of professional conduct and note the edition or effective date printed on them. Then the discipline rules and admission rules. Check the date against the court's recent rule orders if a list is easy to reach.
2. If the official site refuses scripted download (403, bot wall, script-only page) and no other official copy exists, a legal research connector may be used for the rule text: read the rule set in document order, copy it exactly, and state in the reference file's header and in `BUILD-NOTES.md` that the text came through the connector, with the official address, and was not compared against the official page. If that is not workable, leave the category out and report the address as a needed browser save.
3. Write `tools/build_<xx>.py` (source dir and output dir as arguments) producing `references/rpc.md`, `admission-discipline.md`, `disciplinary-procedure.md`, `opinions-index.md`, `opinions-full.md`. A category that is not on file gets a short status-note file saying so and where the source is published (see the Virginia example). Each file starts with a title, a `<!-- MATERIALS STATUS (date): ... -->` line, and a Source paragraph with address, edition date, retrieval date and method.
4. Check completeness: rule headings found against the table of contents; opinion identifiers against the index, including revisions and any declared gaps.
5. Opinions: bundle full text with an index only when rule 4 allows it and the set can be listed from an official list page and fetched in reasonable time (roughly 600 documents or fewer). Otherwise a pointer file. Carry any status the publisher gives (withdrawn, superseded) into the index.
6. Write `tools/jurisdictions/<xx>.py` (copy the shape of `oh.py` or `va.py`; description under 1,024 characters) and run `python3 -I -B tools/build_skillmd.py outputs/staging <xx>`. Compare the result against any existing skill before copying reviewed changes into the library.
7. Add `DISCLAIMER.md` (copy another skill's, change the snapshot paragraph), `LICENSE.md` (copy `example-skills/LICENSE.md`), `BUILD-NOTES.md` (status, sources table, rights check, known gaps, verification done and not done). Delete the folder's `STATUS.md`.
8. Run `python3 -I tools/verify.py` and read the lines for your folder; use `python3 scripts/package_skill.py path/to/ethics-check-xx output-directory` for a local archive after review.
9. Use **Complete** for coverage of all core categories, disclosing omissions. Use **Partial** for narrower usable coverage, even where conduct rules are missing. Identify unsupported questions explicitly. Keep a stub when there is no usable scope.

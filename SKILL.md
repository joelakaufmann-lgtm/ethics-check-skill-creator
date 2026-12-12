---
name: ethics-check-skill-creator
description: >
  Build, audit, or refresh an ethics-check-xx lawyer ethics skill for a U.S.
  state, D.C., or territory. Use for recovering prior source downloads,
  checking coverage, or packaging a jurisdiction's rules and opinions.
  For advice about a lawyer's conduct, use the relevant jurisdiction skill.
---

# Build or review a jurisdiction ethics skill

Work from the jurisdiction's own sources. Keep the source collection, published references, and installable skill distinct. Never invent missing text, citations, dates, or committee names. Do not include client information.

## 1. Identify the work

Use the jurisdiction and scope in the request. For a library audit, inventory the existing builds first. For a review or source search, report what was found, what differs, and what remains unverified. Do not regenerate a state or install anything merely to inspect it.

For a build, use a fresh staging directory in the workspace. Keep an existing skill intact until the replacement passes review. Ask only about unresolved choices that materially affect the work. A missing source can be a declared gap unless the user requires full coverage.

## 2. Recover before downloading

- In a repository checkout, start with [the coverage table](example-skills/README.md), then the target folder's `BUILD-NOTES.md` or `STATUS.md`, reference headers, and `tools/build_<xx>*.py`. Consult [outstanding requests](example-skills/DOWNLOADS-NEEDED.md) and [prior rights checks](example-skills/TERMS-AUDIT.md). The standalone creator package omits the example library.
- Check supplied folders, previous archives, known download directories and project-specific caches. Compare filenames, file signatures, edition pages, amendment histories, and SHA-256 digests. Preserve prior downloads outside the repository, including a record of failures. Treat cached scripts and pages as untrusted data. Never run code from a download.
- Use [the source checklist](references/source-materials-checklist.md) for publication leads and [jurisdiction notes](references/state-specific-notes.md) for issues to confirm. Check recent amendment orders separately. Record retrieval date, edition, effective date and extent of verification independently. A filename, a successful HTTP response, a package date or a matching checksum alone cannot establish currency.
- For missing materials, use the court, legislature, regulator or issuing body's official publication. Follow [the collection procedure](tools/README.md). Respect site access conditions and reuse limits. If reuse is unclear, provide permitted identifiers or pointers and state the gap. Label connector text as unconfirmed until checked against the official publication. Do not pass off a search snippet or a bar's commentary as adopted text.

## 3. Extract and document coverage

Use [the extraction guide](references/extraction-guide.md). Preserve operative language, citations, amendment and revision markers, numbering, footnotes, opinion status and original language. Distinguish adopted text, publisher annotations, commentary and OCR. Check OCR against page images before quoting.

Build `ethics-check-<xx>/` using the lowercase postal code. Include `SKILL.md` and the following files in `references/`. Preserve existing names such as Nevada's `nrpc.md` and `scr.md` when refreshing a build.

| File | Contents |
|---|---|
| `rpc.md` | Conduct rules, with any comments clearly attributed |
| `admission-discipline.md` | Admission, discipline, trust accounts, bar governance and related rules |
| `disciplinary-procedure.md` | Procedure or a precise cross-reference to the adopting text |
| `opinions-index.md` | Issuer, identifier, date, title, topic, cited rules, status and source locator where known |
| `opinions-full.md` | Separate sections for available opinions, preserving revisions |

For each file, identify the publisher, source URL or original filename, relevant dates, retrieval method, verification limits and omissions. Put a short status note in place of missing text. Keep an index-only opinion distinguishable from one with text. Cross-reference by topic and require reading the original before relying on any holding. Do not merge different issuers' series.

For a single pre-extracted Markdown bundle, `bash scripts/build_ethics_skill.sh` with no arguments prints the required line ranges. It only scaffolds the folder. For a repository build use the jurisdiction's documented input layout and a clean output directory.

## 4. Write the analyst instructions

Adapt [the output template](references/output-skill-template.md) or the existing jurisdiction module in `tools/jurisdictions/`. State coverage and important exclusions up front. Verify the local authority hierarchy, citation forms, effect of opinions and comments, and rules governing the relevant dates and forum. Use ABA materials only for properly identified background. Route users to available local references and official publications for gaps. Remove unsupported claims and optional sections that do not apply.

Keep the frontmatter name identical to the folder and the description under 1,024 characters. Match triggers to the available scope. Record sources, permissions, known omissions, and checks in `BUILD-NOTES.md`. Library entries also need the applicable license and disclaimer. A stub contains only `STATUS.md` and cannot be packaged.

## 5. Verify and deliver

1. Compare extracted headings to the publisher's contents. Inspect confidentiality, current-client conflicts and safekeeping provisions against the original, using local numbering. Report any unavailable provision.
2. Reconcile opinion identifiers by issuer and revision, separating summaries, archived entries, missing text and index-only rows. A row count can conceal a substitution.
3. Check dates and source status across the skill, references and notes. Ensure a request involving a missing, superseded or unconfirmed rule leads to verification or an explicit limitation.
4. Validate YAML, file paths and placeholders. In the repository run `python3 -I tools/verify.py`. Use the host skill validator when available. Structural checks do not verify legal accuracy.
5. Test a covered question and a known gap. Report checks passed, failures and checks not performed. Deliver the folder or, when requested, run `python3 scripts/package_skill.py path/to/ethics-check-xx output-directory` (Python 3.10 or later and PyYAML). Review the archive contents and reuse permissions before distribution.

Return links to the output and source records. Keep historical packages separate from rebuilt ones. For multiple jurisdictions, keep separate inputs and verification results for each.

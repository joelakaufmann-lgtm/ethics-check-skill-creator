# Contributing

Rules of professional conduct are amended, opinions are issued and withdrawn, and no one person can watch 56 U.S. jurisdictions plus the rest of the world. Corrections, updates and new jurisdictions are the point of this repository.

## Ways to help

1. **Fix something stale.** A rule was amended, an opinion was withdrawn, a link died. Open an issue or a pull request that cites the primary source.
2. **Complete a partial skill.** Each `example-skills/ethics-check-<xx>/BUILD-NOTES.md` lists what is missing.
3. **Build a stub.** Pick a folder in `example-skills/` that has only a `STATUS.md`, run the base skill against official materials, and replace the stub.
4. **Improve the base skill.** Templates, extraction guidance and state notes live in `SKILL.md` and `references/`.
5. **Take a roadmap item.** See `ROADMAP.md` for federal regimes and non-U.S. jurisdictions.

## Ground rules for jurisdiction content

- **Primary sources only.** Rule and opinion text comes from the court's or regulator's own publication, never from summaries, treatises or memory.
- **Verbatim.** Do not reword, summarize or reflow rule or opinion text. Mark anything that went through OCR.
- **Say where it came from.** Every reference file names its source, address, edition or effective date, and retrieval date. Update `BUILD-NOTES.md` with what changed.
- **Check the publisher's terms before bundling.** Court rules are generally free to reproduce. Bar-association opinions often are not. If redistribution is restricted and you do not have permission, ship identifiers and links and say so.
- **Declare gaps.** A missing category is recorded in the reference file and in the build notes. It is never papered over.
- **No fabricated authority.** No invented citations, opinion numbers, holdings or dates. No unresolved placeholders.
- **No client information.** No client identifiers, matter facts, privileged communications or work product in issues, pull requests, commit messages or test prompts. Use generic hypotheticals.
- **Update the tables.** When a jurisdiction's status changes, update `example-skills/README.md` and `ROADMAP.md`.

## Checks before you open a pull request

1. `SKILL.md` frontmatter parses, `name` matches the folder, and `description` is under 1,024 characters.
2. The rules on confidentiality, current-client conflicts and safekeeping property are present in full, or the gap is declared.
3. The number of rows in `opinions-index.md` equals the number of opinion sections in `opinions-full.md` (or the index says why there is no full text).
4. The authority hierarchy puts the jurisdiction's own law first and treats ABA material as interpretive only.
5. Every jurisdiction-specific statement in `SKILL.md` can be found in the bundled text.

## Licensing of contributions

- Contributions to the base skill (repository root, `references/`, `scripts/`) are licensed under the MIT License in `LICENSE.md`.
- Contributions under `example-skills/` are licensed under the Kaufmann Law Ethics Tool License v1.0 in `example-skills/LICENSE.md`, including its prohibition on monetization.
- By contributing you confirm that you have the right to license your contribution on those terms. Third-party source text stays the property of its publisher.

## How

1. Fork the repository and create a branch.
2. Keep each pull request to one jurisdiction or one logical change.
3. Describe what changed and cite the primary authority for any rule or opinion update.

## Maintainer

Joel Kaufmann, Kaufmann Law.

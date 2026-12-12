# ethics-check-skill-creator — Disclaimer

This `ethics-check-skill-creator` is a software tool that builds other software tools. It is not legal advice, and using it does not create an attorney-client relationship with the author or any contributor.

## What this tool is, and what it is not

This meta-skill builds jurisdiction-specific legal ethics tools from public materials and publication records. It supports extraction, indexing, research guides, templates and packaging. **It does not adjudicate, interpret, or validate the legal correctness of source materials.** The international source guides require checking official text independently.

Templates and coverage change. Review dates describe work performed on particular sources. They provide no assurance that any rule, decision or guidance document is current. Check the applicable edition and all subsequent changes independently.

## Output skills are also not legal advice

A skill produced by running this meta-skill is also a software tool, not legal advice. Output skills are triage aids for the lawyer using them — they do not replace independent professional judgment, primary-source verification, consultation with qualified counsel, or compliance with the user's firm policies, client engagement terms, or any applicable court order or protective order.

The user who runs the meta-skill is responsible for:

1. **Source-material verification.** Confirming the status, completeness and date of each instrument or decision with its issuing authority.
2. **OCR and extraction integrity.** Spot-checking extracted text against the original PDFs or official publications for OCR errors, missing pages, dropped footnotes, or formatting artifacts that change meaning.
3. **Renumbering and supersession.** Confirming that the materials reflect any recent renumbering (e.g., California's 2018 RPC overhaul) and that superseded opinions are clearly marked. The meta-skill flags these where the user supplies the necessary metadata, but it cannot detect supersession from the rule text alone.
4. **Authority hierarchy.** Confirming the competent regulator and the legal weight of each source for the practitioner, forum and date.
5. **Multi-jurisdictional issues.** Identifying every applicable home and host regime, including admission, scope of practice, registration and choice-of-law rules. Each may require independent advice.

## Confidentiality and source-handling

The meta-skill is intended to be run **locally** as a Claude Code or Gemini IDE skill on a workstation the user controls, against an LLM (Claude, Gemini, etc.) accessed under terms that meet the user's confidentiality and data-handling requirements. Even so, the user should not feed personally identifiable information, client identifiers, matter-specific facts, privileged communications, or work product into the meta-skill at any stage. The inputs the meta-skill needs are public primary-source materials (rules and opinions) — nothing more.

If a state bar or supreme court publishes its rules or opinions under terms that restrict redistribution, the user is responsible for honoring those terms when bundling materials into a generated skill.

## Warranties and liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, non-infringement, or that the meta-skill will produce a generated skill suitable for any particular use. The author and contributors accept no liability for any decision made in reliance on the meta-skill, on any skill produced by it, or on any output of either. See the `LICENSE.md` file for the complete terms.

## If you are unsure

If you are not certain whether a generated skill accurately reflects the applicable professional-responsibility regime, do not deploy it for live use. Verify against the official rules and opinions, and consult bar counsel, the state bar's ethics hotline, or qualified outside counsel before relying on the generated skill's output for any contemplated course of conduct.

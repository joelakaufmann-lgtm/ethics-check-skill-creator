# ethics-check-skill-creator — Disclaimer

This `ethics-check-skill-creator` is a software tool that builds other software tools. It is not legal advice, and using it does not create an attorney-client relationship with the author or any contributor.

## What this tool is, and what it is not

This meta-skill scaffolds a state-specific legal-ethics analyst skill (an `ethics-check-<state>` skill) from primary-source materials supplied by the user. It performs file extraction, normalization, indexing, templating, and packaging. **It does not adjudicate, interpret, or validate the legal correctness of the source materials it ingests, the rules they contain, or the opinions they cite.** A generated skill is only as accurate, current, and complete as the materials the user feeds into it.

The meta-skill itself is a snapshot current as of **Sunday, May 3, 2026**. The bundled templates, extraction guidance, and state-specific notes are subject to change. State professional-responsibility regimes change continuously — new rules, amendments, and ethics opinions issue regularly, and several states are on multi-year overhauls of their conduct rules. The meta-skill cannot detect those changes; the user must.

## Output skills are also not legal advice

A skill produced by running this meta-skill is also a software tool, not legal advice. Output skills are triage aids for the lawyer using them — they do not replace independent professional judgment, primary-source verification, consultation with qualified counsel, or compliance with the user's firm policies, client engagement terms, or any applicable court order or protective order.

The user who runs the meta-skill is responsible for:

1. **Source-material verification.** Confirming that the rules of professional conduct, supreme-court or bar admissions and disciplinary rules, disciplinary procedure rules, and formal ethics opinions fed into the meta-skill are the **current**, **complete**, and **official** versions published by the target state's controlling authority — not law-firm summaries, treatise excerpts, or third-party reproductions.
2. **OCR and extraction integrity.** Spot-checking extracted text against the original PDFs or official publications for OCR errors, missing pages, dropped footnotes, or formatting artifacts that change meaning.
3. **Renumbering and supersession.** Confirming that the materials reflect any recent renumbering (e.g., California's 2018 RPC overhaul) and that superseded opinions are clearly marked. The meta-skill flags these where the user supplies the necessary metadata, but it cannot detect supersession from the rule text alone.
4. **Authority hierarchy.** Confirming that the generated skill correctly identifies the target state's primary authority (its own RPC, supreme-court rules, and formal ethics opinions) and does not treat the ABA Model Rules or another state's authority as primary.
5. **Multi-jurisdictional issues.** Recognizing that ethics questions touching pro hac vice admission, in-house registration, unauthorized practice, and choice-of-law (e.g., ABA Model Rule 8.5 or its state analog) require independent consultation of every implicated jurisdiction's authority — a single-state output skill is structurally incapable of resolving them.

## Confidentiality and source-handling

The meta-skill is intended to be run **locally** as a Claude Code or Gemini IDE skill on a workstation the user controls, against an LLM (Claude, Gemini, etc.) accessed under terms that meet the user's confidentiality and data-handling requirements. Even so, the user should not feed personally identifiable information, client identifiers, matter-specific facts, privileged communications, or work product into the meta-skill at any stage. The inputs the meta-skill needs are public primary-source materials (rules and opinions) — nothing more.

If a state bar or supreme court publishes its rules or opinions under terms that restrict redistribution, the user is responsible for honoring those terms when bundling materials into a generated skill.

## Warranties and liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, non-infringement, or that the meta-skill will produce a generated skill suitable for any particular use. The author and contributors accept no liability for any decision made in reliance on the meta-skill, on any skill produced by it, or on any output of either. See the `LICENSE.md` file for the complete terms.

## If you are unsure

If you are not certain whether a generated skill accurately reflects the target state's professional-responsibility regime, do not deploy it for live use. Verify against the official rules and opinions, and consult bar counsel, the state bar's ethics hotline, or qualified outside counsel before relying on the generated skill's output for any contemplated course of conduct.

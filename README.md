# ethics-check-skill-creator

A Claude meta-skill that scaffolds state-specific legal-ethics analyst skills (`ethics-check-<state>`) from primary-source materials supplied by the user. Each generated skill mirrors the architecture of `ethics-check-nv` and is grounded in its target state's own rules, supreme-court / bar rules, disciplinary procedure rules, and formal ethics opinions — not the ABA Model Rules.

---

## Important: Read Before Use

### This Is Not Legal Advice

This meta-skill is software. It does not provide legal advice, and using it does not create an attorney-client relationship with the author or any contributor. The same is true of any skill it produces — a generated `ethics-check-<state>` skill is a triage aid for the lawyer using it, not a substitute for independent professional judgment, primary-source verification, or consultation with qualified counsel.

See `DISCLAIMER.md` for the full statement.

### Research and Development Status

This project is published for research and development purposes only. It is not a production-grade compliance product, and it does not produce production-grade compliance products. The templates, extraction guidance, and state-specific notes will change. State professional-responsibility regimes evolve continuously; the meta-skill cannot detect that evolution and does not attempt to. Do not rely on it as a system of record, a compliance control, or any element of a law firm's professional-responsibility program.

---

## What the Meta-Skill Does

Given a target U.S. state and a set of primary-source materials for that state, the meta-skill produces an installable Claude skill named `ethics-check-<state>` (e.g., `ethics-check-ca`, `ethics-check-ut`, `ethics-check-ny`) with the following structure:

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

The meta-skill walks through scoping the jurisdiction, ingesting and normalizing the user's source materials, building a topical index of formal ethics opinions, generating the per-state `SKILL.md` from a placeholder template, validating the output, and packaging the result as an installable `.skill` file.

The full workflow lives in `SKILL.md`.

---

## What the Meta-Skill Does Not Do

- **It does not fetch, scrape, or invent primary authority.** The user must supply the rules, opinions, and other materials. The meta-skill will not synthesize a missing rule, ghostwrite a missing opinion, or substitute persuasive authority for the target state's own.
- **It does not validate the legal correctness or currency of source materials.** Garbage in, garbage out. The user is responsible for confirming that the materials are official, complete, and current.
- **It does not assess multi-jurisdictional questions.** Generated skills are calibrated to a single state. Questions implicating pro hac vice admission, in-house registration, unauthorized practice, or choice-of-law require independent consultation of every implicated jurisdiction.
- **It does not perform conflict-checking, redaction, billing review, trust-account reconciliation, or any compliance function** beyond rule-application analysis on hypotheticals.

---

## Recommended Deployment: Run Locally as a Claude Code Skill

The strongly recommended deployment model is to run this meta-skill **locally**, installed as a Claude Code skill on a workstation you control, against a Claude model accessed under terms that meet your firm's confidentiality and data-handling requirements (for example, an enterprise tier with a no-training agreement, or a deployment that runs entirely within your organization's environment).

Local execution keeps prompt assembly, source-material extraction, and intermediate files on the user's machine. The same recommendation applies to any skill produced by this meta-skill.

### Do Not Enter Personal, Client, or Privileged Information

The meta-skill does not need real client facts to produce a generated skill. The inputs it needs are public primary-source materials — rules of professional conduct, supreme-court or bar admissions and disciplinary rules, disciplinary procedure rules, and formal ethics opinions. Do not paste client identifiers, matter facts, privileged communications, or work product into the meta-skill at any stage.

When testing a generated skill, use generic hypotheticals, placeholders, and abstracted fact patterns. If you need to analyze a real matter, abstract the relevant facts into a generic hypothetical first, run the generated skill, and then verify the result against primary authority and, where appropriate, a human ethics consultation.

### Public Cloud Models May Not Be Secure or Confidential

If this meta-skill (or any skill produced by it) is run against a public, consumer-tier cloud model — including any general-availability chat product without an enterprise data-handling agreement — the inputs and outputs **may not be secure or confidential**. Consumer-tier cloud models commonly:

- log prompts and responses on the provider's infrastructure;
- may use prompts and responses to improve or train future models, depending on the product tier and the user's settings;
- may be accessible to provider personnel for safety, abuse-monitoring, or quality-assurance purposes; and
- transmit data across networks and jurisdictions outside the user's control.

For lawyers, sending client confidences to such a service can implicate the analog of ABA Model Rule 1.6 (confidentiality), Model Rule 1.1 cmt. 8 (technological competence), Model Rule 5.3 (responsibilities regarding nonlawyer assistance), and the firm's own outside-counsel guidelines and engagement terms. **The user, not the meta-skill, is responsible for ensuring that any model and deployment used with this meta-skill — or with any generated skill — satisfies the user's confidentiality, privilege, and data-protection obligations.**

---

## Source-Material Responsibilities

When supplying source materials to the meta-skill, the user is responsible for:

1. **Officiality.** Using the state supreme court's or state bar's official publication of the rules and opinions, not law-firm summaries, treatise excerpts, or third-party reproductions.
2. **Currency.** Confirming the materials reflect the latest amendments and any recent renumbering (e.g., California's 2018 RPC overhaul) and that superseded opinions are marked.
3. **Completeness.** Confirming that all five reference categories listed in `references/source-materials-checklist.md` are present (or that any missing category is consciously flagged in the generated skill).
4. **Redistribution rights.** Confirming that the materials may be redistributed under the license attached to the generated skill. State rules and opinions sometimes carry copyright, terms of use, or attribution requirements that survive bundling.

The meta-skill flags OCR uncertainty and missing categories where it can detect them, but final responsibility for the integrity of the inputs sits with the user.

---

## Scope and Limitations

The meta-skill's templates, extraction guidance, and state-specific notes are current as of **Sunday, May 3, 2026**. Bug-fixes, template improvements, and new state-specific notes will follow as needed. The meta-skill itself cannot tell you whether your target state's rules or opinions have changed — that is the user's responsibility.

The meta-skill is calibrated to U.S. state-bar regimes. It does not currently scaffold ethics skills for federal administrative tribunals (e.g., USPTO, SEC, immigration courts), foreign jurisdictions, or non-bar regulatory regimes. Some adaptations are possible by hand-editing the output template; the user should not expect the meta-skill to handle those out of the box.

---

## License

This meta-skill is distributed under the **MIT License**. See `LICENSE.md`.

The MIT license applies to the meta-skill itself — its `SKILL.md`, reference templates, and helper scripts. **It does not automatically attach to skills produced by running the meta-skill.** When you generate an `ethics-check-<state>` skill, you choose the license for the generated skill, and you are responsible for confirming that any source materials bundled into it may be redistributed under that license.

---

## Warranty and Liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, or non-infringement. The author and contributors accept no liability for any decision made in reliance on the meta-skill, on any skill produced by it, or on any output of either. See `LICENSE.md` and `DISCLAIMER.md` for the complete terms.

---

## If You Are Unsure

If you are not sure whether a particular set of source materials, a particular target state, or a particular generated skill is fit for your intended use, do not deploy it. Consult counsel.

---

## Version

**v1** — Templates and guidance current as of Sunday, May 3, 2026.

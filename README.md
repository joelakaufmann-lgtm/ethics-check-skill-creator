# ethics-check-skill-creator

A meta-skill that scaffolds state-specific legal-ethics analyst skills (`ethics-check-<state>`) from supplied or recovered materials and official publications. Each generated skill mirrors the architecture of `ethics-check-nv` and is grounded in its target state's own rules, supreme-court / bar rules, disciplinary procedure rules, and formal ethics opinions — not the ABA Model Rules.

This tool produces a skill folder that is natively compatible with **Gemini Antigravity** and can also be packaged as a **Claude Code** skill.

---

## Start Here

**The base skill is the starting point.** `SKILL.md` and `references/` in this repository's root are the meta-skill. Whatever jurisdiction you practice in, run the base skill against that jurisdiction's current official materials and you get an `ethics-check-<xx>` skill you can verify yourself.

**`example-skills/` shows what comes out.** It holds one folder for each of the 56 U.S. jurisdictions (50 states, D.C., and five territories):

| Status | Count | Jurisdictions |
|---|---|---|
| Complete | 8 | Nevada, Washington, Texas, Ohio, Minnesota, Nebraska, Idaho, Maine |
| Partial | 41 | See the table in `example-skills/README.md` |
| Stub (starting points only) | 7 | Hawaii, Maryland, Oklahoma, South Carolina, Vermont, U.S. Virgin Islands, Northern Mariana Islands |

The complete and partial skills can be installed as they are, but they are snapshots. Treat them as worked examples and as a head start, not as a substitute for building from current sources. Details and per-jurisdiction notes are in [`example-skills/README.md`](example-skills/README.md).

**Where this is going.** [`ROADMAP.md`](ROADMAP.md) lays out the build order for the remaining U.S. jurisdictions, federal practice regimes (USPTO, immigration, tax, securities), and major legal markets outside the United States, starting with England and Wales, Singapore, Hong Kong, and Canada.

### Help Keep This Current

Rules are amended. Opinions are issued, revised, and withdrawn. A skill that was right in May can be wrong in December, and no single maintainer can watch every jurisdiction.

If you practice in a jurisdiction covered here, you are the person best placed to notice when something is stale. Please:

- open an issue or pull request when a rule or opinion has changed, citing the primary source;
- finish a partial skill (each folder's `BUILD-NOTES.md` lists what is missing);
- build your own jurisdiction from a stub and contribute it back; or
- improve the base skill's templates and guidance.

[`CONTRIBUTING.md`](CONTRIBUTING.md) has the ground rules. The short version: primary sources only, verbatim text, declared gaps, no client information.

---

## Important: Read Before Use

### This Is Not Legal Advice

This meta-skill is software. It does not provide legal advice, and using it does not create an attorney-client relationship with the author or any contributor. The same is true of any skill it produces — a generated `ethics-check-<state>` skill is a triage aid for the lawyer using it, not a substitute for independent professional judgment, primary-source verification, or consultation with qualified counsel.

See `DISCLAIMER.md` for the full statement.

### Research and Development Status

This project is published for research and development purposes only. It is not a production-grade compliance product, and it does not produce production-grade compliance products. The templates, extraction guidance, and state-specific notes will change. State professional-responsibility regimes evolve continuously; the meta-skill cannot detect that evolution and does not attempt to. Do not rely on it as a system of record, a compliance control, or any element of a law firm's professional-responsibility program.

---

## What the Meta-Skill Does

Given a target U.S. state and a set of primary-source materials for that state, the meta-skill produces an installable Claude or Gemini skill named `ethics-check-<state>` (e.g., `ethics-check-ca`, `ethics-check-ut`, `ethics-check-ny`) with the following structure:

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

The meta-skill walks through scoping the jurisdiction, ingesting and normalizing the user's source materials, building a topical index of formal ethics opinions, generating the per-state `SKILL.md` from a placeholder template, and validating the output. For Claude users, it optionally packages the result as an installable `.skill` file. For Gemini users, the raw folder serves as the skill directly.

The full workflow lives in `SKILL.md`.

---

## What the Meta-Skill Does Not Do

- **It does not fetch, scrape, or invent primary authority.** The user must supply the rules, opinions, and other materials. The meta-skill will not synthesize a missing rule, ghostwrite a missing opinion, or substitute persuasive authority for the target state's own.
- **It does not validate the legal correctness or currency of source materials.** Garbage in, garbage out. The user is responsible for confirming that the materials are official, complete, and current.
- **It does not assess multi-jurisdictional questions.** Generated skills are calibrated to a single state. Questions implicating pro hac vice admission, in-house registration, unauthorized practice, or choice-of-law require independent consultation of every implicated jurisdiction.
- **It does not perform conflict-checking, redaction, billing review, trust-account reconciliation, or any compliance function** beyond rule-application analysis on hypotheticals.

---

## Recommended Deployment: Run Locally

The strongly recommended deployment model is to run this meta-skill **locally**, installed as a Claude Code or Gemini IDE skill on a workstation you control, against an LLM model accessed under terms that meet your firm's confidentiality and data-handling requirements (for example, an enterprise tier with a no-training agreement, or a deployment that runs entirely within your organization's environment).

Local execution keeps prompt assembly, source-material extraction, and intermediate files on the user's machine. The same recommendation applies to any skill produced by this meta-skill.

### Recover and verify a previous build

Start with the [source checklist](references/source-materials-checklist.md), [coverage table](example-skills/README.md), and the jurisdiction’s build notes. Check [remaining gaps](example-skills/DOWNLOADS-NEEDED.md) before downloading anything. The [offline rebuild guide](tools/README.md#recovering-a-previous-build) lists the December archive layout. Keep raw downloads outside Git.

```bash
python3 -I tools/verify.py
python3 -I tools/replay.py /path/to/December ms ma dc
python3 scripts/package_skill.py . outputs
```

The last command uses Python 3.10 or later and PyYAML and creates a creator-only archive. It excludes example skills, their third-party text and local outputs. Run it in a fresh output folder to preserve earlier builds. Check the intended files and rights before sharing any package.

### Installing for Gemini vs. Claude

**For Gemini Antigravity:**
The generated `ethics-check-<xx>` directory is already perfectly formatted for Gemini. Simply copy or move the folder into one of your Gemini customization roots:
- **Workspace-specific**: `.agents/skills/ethics-check-<xx>/`
- **Global**: `~/.gemini/config/skills/ethics-check-<xx>/`

**For Claude Code:**
Copy the generated folder into `~/.claude/skills/ethics-check-<xx>/` (or a project's `.claude/skills/`). To produce a single installable `.skill` file instead, run the included packager from the repository root with `python3 scripts/package_skill.py path/to/ethics-check-xx output-directory`.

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
3. **Completeness.** Checking the four core categories in `references/source-materials-checklist.md` and flagging missing material. Case law is optional.
4. **Redistribution rights.** Confirming that the materials may be redistributed under the license attached to the generated skill. State rules and opinions sometimes carry copyright, terms of use, or attribution requirements that survive bundling. In building the example skills, court-adopted rules were reproducible everywhere, but several bar associations' terms restricted reuse of their ethics opinions; those skills carry opinion identifiers and links instead of text.

The meta-skill flags OCR uncertainty and missing categories where it can detect them, but final responsibility for the integrity of the inputs sits with the user.

---

## Scope and Limitations

The creator and selected source notes were reviewed December 11, 2026. Check the edition in each reference file and any later amendment orders. Dates on packages and build notes alone do not establish currency.

The meta-skill is calibrated to U.S. state-bar regimes. It does not yet scaffold ethics skills for federal administrative tribunals (e.g., USPTO, SEC, immigration courts), jurisdictions outside the United States, or non-bar regulatory regimes. Those are on the roadmap, together with the template changes they require (split professions, regulator handbooks, tribunal decisions in place of bar opinions, naming). See [`ROADMAP.md`](ROADMAP.md). Until then, some adaptations are possible by hand-editing the output template; the user should not expect the meta-skill to handle those out of the box.

---

## License

This meta-skill is distributed under the **MIT License**. See `LICENSE.md`.

The MIT license applies to the meta-skill itself — its `SKILL.md`, reference templates, and helper scripts. **It does not automatically attach to skills produced by running the meta-skill.** When you generate an `ethics-check-<state>` skill, you choose the license for the generated skill, and you are responsible for confirming that any source materials bundled into it may be redistributed under that license.

**The skills in `example-skills/` are not MIT-licensed.** They are distributed under the **Kaufmann Law Ethics Tool License v1.0**, a non-commercial public-benefit license that prohibits monetization. See `example-skills/LICENSE.md`. That license covers the original instructions, structure, and indexes; the rule and opinion text reproduced in the reference files belongs to its publishers or is public regulatory text.

---

## Warranty and Liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, or non-infringement. The author and contributors accept no liability for any decision made in reliance on the meta-skill, on any skill produced by it, or on any output of either. See `LICENSE.md` and `DISCLAIMER.md` for the complete terms.

---

## If You Are Unsure

If you are not sure whether a particular set of source materials, a particular target state, or a particular generated skill is fit for your intended use, do not deploy it. Consult counsel.

---

## Version

**v2** — December 10, 2026. Adds `example-skills/` (8 complete, 41 partial, 7 stubs), `ROADMAP.md`, and `CONTRIBUTING.md`. Templates and extraction guidance are unchanged from v1 (May 3, 2026).

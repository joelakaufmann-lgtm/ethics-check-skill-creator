# ethics-check-skill-creator

Build, review and package lawyer ethics skills grounded in the applicable legal system, regulator and profession. The creator includes a U.S. workflow and a separate [international directory](references/international.md).

---

## Start Here

**[Browse the interactive ethics wiki](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/)** · [Download by jurisdiction](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/index.md) · [Coverage and remaining research](docs/jurisdictions-needed.md) · [Open questions](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/review/index.md)

Choose **Download .skill** in the directory or on a jurisdiction page. Each package includes its build notes, licence and disclaimer. Check the [reuse review](example-skills/TERMS-AUDIT.md), including attribution in North Carolina and restrictions on Oregon materials. The [opinion reuse review](wiki/reuse/index.md) explains Oregon’s noncommercial restrictions, North Carolina’s attribution requirement and the limits of each supplement. The [creator .skill](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/skills/ethics-check-skill-creator.skill) is available separately. [SHA-256 checksums](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/skills/SHA256SUMS.txt) cover all downloads in the current deployment.

Open the [lawyer ethics wiki](wiki/index.md) to [find a jurisdiction](wiki/jurisdictions/index.md), [compare research questions](wiki/topics/index.md) or [review gaps and conflicting records](wiki/review/index.md). Each entry links to the original project files. Open the repository root as an Obsidian vault to keep those links within the vault.

For a searchable offline reader, run `python3 tools/ethics_wiki.py refresh` from the `ethics-check-skill-creator` checkout with PyYAML and Pandoc installed. Open `outputs/ethics-wiki.html` in your browser. Keep the generated `outputs/skills/` folder beside it for downloads. Run `python3 tools/ethics_wiki.py check` to validate the Markdown navigation, source hashes and coverage without Pandoc. See [wiki maintenance](wiki/AGENTS.md) for the update workflow.

The [Pages workflow](.github/workflows/ethics-wiki.yml) builds the reader on pushes to `main`. It publishes `outputs/pages/index.html` and the validated packages and checksum list in `outputs/pages/skills/`. Source links open the matching revision on GitHub. Keep private downloads and working files outside the public checkout.

Use [the creator](SKILL.md) to build a skill from official materials, or choose an existing example. The repository contains 101 installable jurisdiction entries. The [coverage report](docs/jurisdictions-needed.md) identifies the sources each one still needs.

### International text editions

The [international library](example-skills/INTERNATIONAL.md) contains **45 guides for 22 markets** covering the United Kingdom, Germany, France, China (mainland), Singapore, Japan, the United Arab Emirates, the Cayman Islands, the British Virgin Islands, Luxembourg, the Netherlands, Belgium, Switzerland, Hong Kong (SAR of China), Australia, Canada, Brazil, New Zealand, Ireland, India, South Korea and South Africa.

Select the local regulator, legal system and professional branch before looking up a duty. Each guide bundles dated source texts where retrieval was possible, with the publisher, edition as printed and rights status in every file. The [December 20 update](docs/international-source-update.md) covers 21 guides. The [coverage table](docs/international-coverage.md) shows what each guide holds and the [hand-download list](docs/international-hand-downloads.md) shows what refused automated access. **A bundled text is a dated copy. Check the official publication before relying on it.**

**Rights.** No publisher permission has been obtained for a bundled text unless its file quotes an open licence. The maintainer chose to include the texts in this free public library and to seek permission afterwards. [Draft requests](docs/permission-requests/README.md) are on file and none has been sent. A publisher that wants its text removed can open an issue. Disciplinary decisions that name individuals are indexed without their text.

[Practice lessons from disciplinary decisions](example-skills/INTERNATIONAL-PRINCIPLES.md) brings together 39 lessons across ten jurisdiction guides. The [Hong Kong notes](example-skills/ethics-check-hkg/BUILD-NOTES.md) record the Bar’s notice against storing its website material and the decision to bundle the texts without permission.

The [December 12 collection record](example-skills/INTERNATIONAL-COLLECTION.md), [redistribution, privacy, OCR and currency review](example-skills/INTERNATIONAL-REVIEW.md) and [instrument inventory](example-skills/international-instruments.csv) describe the earlier links-only release. The review’s rights findings still describe each publisher’s terms. The December 18 decision did not change them.

```bash
python3 -I scripts/international.py list
python3 -I scripts/international.py build outputs/review gbr-ew hkg can-on
python3 scripts/package_skill.py outputs/review/ethics-check-hkg outputs/packages
```

The standalone creator includes all profiles, the [access log](references/international-sources.csv), templates and builder. Links into `example-skills/` refer to the repository checkout. Use Python 3.10 or newer and install PyYAML for packaging.

### United States

[50-state rebuilds](wiki/rebuild/index.md) · [December 20 source review](docs/us-source-review.md) · [Nevada rebuild](example-skills/ethics-check-nv/BUILD-NOTES.md) · [Remaining work](docs/us-source-improvement.md)

The U.S. library covers all 50 states, D.C. and five territories. Each has an installable skill rated **Complete by category**.

| Status | Count | Jurisdictions |
|---|---|---|
| Complete | 56 | Alabama, Alaska, American Samoa, Arizona, Arkansas, California, Colorado, Connecticut, Delaware, District of Columbia, Florida, Georgia, Guam, Hawaii, Idaho, Illinois, Indiana, Iowa, Kansas, Kentucky, Louisiana, Maine, Maryland, Massachusetts, Michigan, Minnesota, Mississippi, Missouri, Montana, Nebraska, Nevada, New Hampshire, New Jersey, New Mexico, New York, North Carolina, North Dakota, Northern Mariana Islands, Ohio, Oklahoma, Oregon, Pennsylvania, Puerto Rico, Rhode Island, South Carolina, South Dakota, Tennessee, Texas, U.S. Virgin Islands, Utah, Vermont, Virginia, Washington, West Virginia, Wisconsin, Wyoming |
| Partial | 0 | None |

**[Coverage reconciliation](wiki/reconciliation/index.md)** · [Review the four additions and Maine](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/reconciliation/index.md) · [Remaining source checks](docs/jurisdictions-needed.md)

Each skill covers professional conduct, admission or related rules, discipline and advisory opinions. Check dates and scope before relying on any source. Three of the four new additions draw on Legal Services Corporation (LSC) opinions for specific legal aid programs.

| Jurisdiction | Scope of the new advice |
|---|---|
| [American Samoa](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/as.md) | LSC AO-2014-008 on client eligibility restrictions for services provided in American Samoa. |
| [Northern Mariana Islands](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/mp.md) | LSC AO-2013-007 on appointments of lawyers to the Micronesian Legal Services Corporation board. Check the version of 45 CFR Part 1607 effective January 1, 2025. |
| [U.S. Virgin Islands](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/vi.md) | Federal OLC 77-31 on Virgin Islands prosecutors as constitutional convention delegates. The Hatch Act has since changed. |
| [Wyoming](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/wy.md) | LSC AO-2017-003 on appointed representation in civil commitments. A short extract from judicial opinion 2016-03 addresses a part-time municipal judge. |

### December 17 source recovery

[Download the three updated skills](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/recovery/index.md) · [Search the Maine archive](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/maine/index.md)

**Maine.** Four captures of the Board’s [Opinion 221](https://web.archive.org/web/20210116212933/https://www.mebaroverseers.org/attorney_services/opinion.html?id=2261243) agree through all four footnotes. The skill contains 228 opinion texts, including five marked vacated, plus an original guide to the recovered opinion. The 54 labeled attachments cover 51 distinct PDFs. An unlabeled link in row #226 supplies a separate opinion copy with four additional footnotes. The public package links to the archived originals.

[The latest checks](docs/jurisdictions-needed.md#source-recovery) also cover Kentucky’s client property rule and the Northern Mariana Islands Rule 5(d) history. The signed Rule 5(d) order remains outstanding.

**[Previous 12 downloads](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/provenance/index.md)** · [Opinion source review](wiki/provenance/index.md)

The previous review added advisory material to eight entries.

| Jurisdictions | New advice and its limits |
|---|---|
| Alaska and New Mexico | Judicial ethics opinions on prior public defense, pro bono activity and private practice while judging. Check independent lawyer obligations. |
| Guam | A federal Office of Legal Counsel opinion on a former Navy lawyer representing Guam under 18 U.S.C. § 207(a)(1). Territorial advice remains outstanding. |
| Kentucky | Judicial candidate opinions reproduced by the Supreme Court. It adopted JE-98 and vacated JE-95. Verify current safekeeping rules separately. |
| New Hampshire, Pennsylvania and Puerto Rico | Historical public-lawyer opinions from 1913, 1917 and 1901 respectively. Verify current law independently. |
| South Dakota | Attorney General Official Opinion 24-01 on outside practice by full-time state’s attorneys. Read the different statutory references on page 1. |

**[Review all 26 updates and download individual skills](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/advisories/index.md)** · [Advisory opinions and limits](wiki/advisories/index.md) · [Continuing source checks](docs/jurisdictions-needed.md)

The previous review brought fourteen more skills to Complete. Illinois includes one Cook County ruling on volunteer legal services. Missouri adds eight formal opinions and 48 unconfirmed court rule records. For Arizona, Arkansas, Illinois, Kansas, Maryland, Mississippi, North Dakota and Wisconsin, check the historical or public role involved. Colorado, Delaware, Oklahoma, Utah and Vermont include judicial ethics advice relevant to lawyers working in or entering judicial office. Verify separate lawyer duties and current court rules before applying any of these materials.

**[Review the 33 skills and download them individually](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/authority/index.md)** · [Sources and limits](wiki/authority/index.md)

The preceding review added seven skills with material for conduct, admission or related rules, discipline and opinions. This category test permits historical or narrowly focused opinions. For a government lawyer, check the public-service statute and the professional conduct rules separately. A complete rating gives no assurance that a specific rule or opinion is current.

| Skill | What changed or remains limited |
|---|---|
| [Connecticut](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/ct.md) | Three Citizens’ Ethics Advisory Board rulings on government lawyers, outside work and representation. |
| [District of Columbia](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/dc.md) | Historical Rule XI, all 22 sections as of January 31, 2016, and the March 1 deletion of § 19(f). Selected 2015 and 2025 conduct orders. Only 24 Rule 49 opinions and one letter on unauthorized practice. |
| [Iowa](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/ia.md) | One 1925 Attorney General advisory on a county attorney representing private landowners. Historical research only. |
| [Massachusetts](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/ma.md) | Three historical State Ethics Commission rulings on public employment and conflicts, from 1980, 1987 and 1988. |
| [Montana](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/mt.md) | Three historical Attorney General opinions on public lawyers from volumes covering 1919–26. |
| [New Jersey](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/nj.md) | Four Supreme Court Advisory Committee opinions and a supplement to 735, plus 32 unconfirmed Part I rule copies. |
| [South Carolina](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/sc.md) | Five State Ethics Commission opinions from 1991–92 on representation by government lawyers. The three Bar opinions remain links only. |

**[Explore the earlier opinion review and download the 38 updated skills](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/reuse/index.md)**

The preceding review added these five collections.

| Skill | Scope of the additional material |
|---|---|
| [Alabama](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/al.md) | Two informal Bar letters in Supreme Court decisions. The formal series remains an index. |
| [Florida](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/fl.md) | Three court-approved advisories on unlicensed practice only, plus admission rules. |
| [New York](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/ny.md) | 45 historical NYCLA questions and answers from a 1919 printing, 15 statutory sections and Board of Law Examiners rules. No modern opinion series. |
| [North Carolina](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/nc.md) | 49 adopted formal opinions, 54 disciplinary rules and 29 admission and related rules. Retain attribution. |
| [Oregon](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/jurisdictions/or.md) | 194 formal opinions. Use only for informational, noncommercial purposes and preserve the entire State Bar notice with each copy or excerpt. |

The [earlier review of 47 skills](https://joelakaufmann-lgtm.github.io/ethics-check-skill-creator/#/coverage/index.md) moved nine to Complete.

All U.S. downloads are dated snapshots. Check the [directory](example-skills/README.md) and each skill’s build notes before relying on the local text.

The [roadmap](ROADMAP.md) tracks U.S. gaps, international source verification and additional regimes.

### Help Keep This Current

Rules are amended. Opinions are issued, revised, and withdrawn. A skill that was right in May can be wrong in December, and no single maintainer can watch every jurisdiction.

If you notice an outdated rule or missing source in your jurisdiction, you can help keep the library current.

- Open an issue or pull request with a primary source when a rule or opinion changes.
- Fill a gap recorded in a jurisdiction’s `BUILD-NOTES.md`.
- Contribute a verified source for an uncovered topic.
- Improve the base skill’s templates and guidance.

[`CONTRIBUTING.md`](CONTRIBUTING.md) has the ground rules. The short version: primary sources only, verbatim text, declared gaps, no client information.

---

## Important: Read Before Use

### This Is Not Legal Advice

This meta-skill is software. It does not provide legal advice, and using it does not create an attorney-client relationship with the author or any contributor. The same is true of any skill it produces — a generated `ethics-check-<code>` skill is a triage aid for the lawyer using it, not a substitute for independent professional judgment, primary-source verification, or consultation with qualified counsel.

See `DISCLAIMER.md` for the full statement.

### Research and Development Status

This project is for research and development. Its templates, extraction guidance and jurisdiction notes evolve. It does not monitor changes in law. Do not rely on it as a compliance control or system of record.

---

## What the Meta-Skill Does

International builds contain a separate Markdown reference for each profession or regulatory track, source records in `BUILD-NOTES.md`, and a disclaimer. See [the international workflow](references/international.md) for adding verified texts or another jurisdiction.

A typical U.S. build uses the following files.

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

The creator helps scope the jurisdiction, extract sources, index opinions and validate the result. The packager produces a `.skill` archive for one skill at a time.

The full workflow lives in `SKILL.md`.

---

## What the Meta-Skill Does Not Do

- **It cannot supply missing authority from memory.** Recover or obtain the original publication, confirm applicability and record any gaps.
- **It does not validate the legal correctness or currency of source materials.** Garbage in, garbage out. The user is responsible for confirming that the materials are official, complete, and current.
- **Cross-border matters need separate checks.** Identify home and host duties, admission, applicable law and forum rules independently. No single guide resolves competing jurisdictions.
- **It does not perform conflict-checking, redaction, billing review, trust-account reconciliation, or any compliance function** beyond rule-application analysis on hypotheticals.

---

## Recommended Deployment: Run Locally

The strongly recommended deployment model is to run this meta-skill **locally**, installed as a Claude Code or Gemini IDE skill on a workstation you control, against an LLM model accessed under terms that meet your firm's confidentiality and data-handling requirements (for example, an enterprise tier with a no-training agreement, or a deployment that runs entirely within your organization's environment).

Local execution keeps prompt assembly, source-material extraction, and intermediate files on the user's machine. The same recommendation applies to any skill produced by this meta-skill.

### Recover and verify a previous build

For a U.S. build, start with the [source checklist](references/source-materials-checklist.md), [coverage table](example-skills/README.md), and the jurisdiction’s build notes. Check [remaining gaps](example-skills/DOWNLOADS-NEEDED.md) before downloading anything. The [offline rebuild guide](tools/README.md#recovering-a-previous-build) lists the December archive layout. Keep raw downloads outside Git.

```bash
python3 -I tools/verify.py
python3 -I tools/replay.py /path/to/December ms ma dc
python3 scripts/package_skill.py . outputs
```

The last command uses Python 3.10 or later and PyYAML and creates a creator-only archive. It excludes example skills, their third-party text and local outputs. Run it in a fresh output folder to preserve earlier builds. Check the intended files and rights before sharing any package.

### Installing a skill

For Codex, copy the complete skill folder into `~/.codex/skills/`. Use the full folder name, such as `ethics-check-can-on` for Ontario or `ethics-check-ca` for California.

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

Check local professional secrecy, privilege, supervision, data protection and contractual obligations before choosing a deployment. Use only public legal search terms for live verification.

---

## Source-Material Responsibilities

When supplying source materials to the meta-skill, the user is responsible for:

1. **Source.** Consult the legislature, court, regulator or other authorised publisher directly.
2. **Currency.** Confirming the materials reflect the latest amendments and any recent renumbering (e.g., California's 2018 RPC overhaul) and that superseded opinions are marked.
3. **Completeness.** Check the applicable U.S. or international checklist and flag each omission. Include controlling case law when the question requires it.
4. **Redistribution rights.** Check licences, access conditions and attribution requirements for every publisher, document and translation. Where rights are unclear, include only permitted references and describe the gap.

The meta-skill flags OCR uncertainty and missing categories where it can detect them, but final responsibility for the integrity of the inputs sits with the user.

---

## Scope and Limitations

International source research began December 12, 2026. The December 18 text editions include [updates to 21 guides on December 20](docs/international-source-update.md). U.S. snapshots have independent dates and limitations. Check each applicable edition and subsequent amendments. The [roadmap](ROADMAP.md) identifies work still needed, including specialist federal practice regimes.

---

## License

This meta-skill is distributed under the **MIT License**. See `LICENSE.md`.

The MIT license applies to the meta-skill itself — its `SKILL.md`, reference templates, and helper scripts. **It does not automatically attach to skills produced by running the meta-skill.** When you generate an `ethics-check-<code>` skill, you choose the license for the generated skill, and you are responsible for confirming that any source materials bundled into it may be redistributed under that license.

The original instructions, structure and indexes in `example-skills/` are covered by the [Kaufmann Law Ethics Tool License v1.0](example-skills/LICENSE.md), which prohibits monetization. Reproduced sources have their own terms. The [Legal Services Corporation](https://www.lsc.gov/terms-use) opinions in American Samoa, the Northern Mariana Islands and Wyoming are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). You may reuse those materials commercially with attribution and the required notices. Link the license, indicate changes and share adaptations under the same terms. See the [source-by-source review](example-skills/TERMS-AUDIT.md).

---

## Warranty and Liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, or non-infringement. The author and contributors accept no liability for any decision made in reliance on the meta-skill, on any skill produced by it, or on any output of either. See `LICENSE.md` and `DISCLAIMER.md` for the complete terms.

---

## If You Are Unsure

If you are not sure whether a particular set of source materials, a particular target jurisdiction, or a particular generated skill is fit for your intended use, do not deploy it. Consult counsel.

---

## Version

**December 21, 2026** — Reconciled the wiki history and restored missing snapshots. Added checks for the history and packaged builder dependencies. The reader now preserves links to specific sections and filters international text editions.

**December 20, 2026** — Rebuilt or supplemented [all 50 state skills](wiki/rebuild/index.md) after the Nevada pilot, checked [56 U.S. jurisdictions](docs/us-source-review.md) and updated [21 international guides](docs/international-source-update.md). Each state record identifies which editions and supplements were checked.

**December 18, 2026** — Added New Zealand, Ireland, India, South Korea and South Africa. Converted all 45 international guides to text editions with source texts collected by automated download. No publisher permission has been obtained. See the [coverage table](docs/international-coverage.md).

**December 17, 2026** — Reviewed groups of 26, 12 and four U.S. skills. Fourteen, eight and four respectively moved to Complete by category. Reconciled Maine’s directory entry and build notes. All 56 U.S. skills now cover all four categories.

**December 16, 2026** — Reviewed the 33 U.S. skills still rated Partial after the previous review of 38. Seven more now cover all four categories. The 40 international guides remain available separately.

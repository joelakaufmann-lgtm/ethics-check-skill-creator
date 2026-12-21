---
type: Checklist
title: Choose, use or refresh a skill
description: Choose an analyst skill, international guide or creator workflow and test a gap.
tags: [ethics, research, using-the-skills]
generated: { by: Codex, at: 2026-12-20T07:31:30Z }
sources:
  - id: skill
    kind: authorised-local
    resource: ../SKILL.md
    title: Ethics skill creator
    pinpoint: Identify the work and verify the result
    sha256: c93dcf92049e5b988a55271f6bb6e6e4a31d0b83d4a0aff058114f7707d1bf05
    last_checked: 2026-12-18
  - id: example-skills-ethics-check-me-build-notes-c3b0ab9fef-20261220-rebuild
    kind: authorised-local
    resource: ../example-skills/ethics-check-me/BUILD-NOTES.md
    title: Maine build notes
    pinpoint: December 17 coverage reconciliation
    sha256: 6cf462286af3052c8764c71ff4bf87acb231ab7dfec32fbd6b4ef382f6af39e3
    last_checked: 2026-12-20
  - id: example-skills-ethics-check-ky-safekeeping
    kind: authorised-local
    resource: ../example-skills/ethics-check-ky/references/safekeeping.md
    title: Kentucky safekeeping
    pinpoint: Dated SCR 3.130 extracts and deletion history
    sha256: 66e77f3c7e0ae7025aa1c69dcad72f9204de88546081b85621465f2f93238bc7
    last_checked: 2026-12-17
practice_area: professional-responsibility
document_kind: research-guide
trigger: Choose an analyst skill, international guide or creator workflow and test a gap.
origin: seeded
---

# Choose, use or refresh a skill

[Wiki index](../index.md) · [Jurisdictions](../jurisdictions/index.md) · [Source catalogue](../sources/index.md)

Use the [creator](../../SKILL.md) to build or audit a skill. Use a jurisdiction’s own analyst instructions or source guide for a research question. The wiki points to the right files and records where the search can fail.

## Choose by task

| Task | Open first | Stop and check |
|---|---|---|
| Search an existing U.S. snapshot | The jurisdiction page, then its skill and build notes | A **Complete** label covers categories. [Maine](../jurisdictions/me.md) has an archive guide for #221 alongside 228 opinion texts. Review the issuer and subject limits for [D.C.](../jurisdictions/dc.md) or any other Complete skill. |
| Find the regulator and publications | The [forum guide](choosing-a-forum.md) and the relevant professional role | International **text editions** bundle dated copies of source texts with research instructions. Check the controlling originals. A successful access check can describe a directory. |
| Fill a gap | The [review queue](../review/index.md), build notes and [collection checklist](../../references/source-materials-checklist.md) | The [coverage report](../../docs/jurisdictions-needed.md) lists the next check for each U.S. entry. |
| Install a skill | The [library instructions](../../example-skills/README.md) and the chosen folder | Use **Download .skill** in the interactive directory. Keep all references, build notes, licence and disclaimer together. |
| Refresh or package | The [creator workflow](../../SKILL.md), [builder documentation](../../tools/README.md) and [contribution guide](../../CONTRIBUTING.md) | Preserve prior editions. Review permissions, run the library checks and test a missing-source question before distributing. |

## Try a research question

> Using only the Kentucky skill, which materials support a search for trust accounting? Identify the edition that needs verification and show where you would check it.

[Kentucky](../jurisdictions/ky.md) now includes [the March 2024 quotation of Rule 1.15](../../example-skills/ethics-check-ky/references/safekeeping.md). Verify the applicable compilation. The [separate renumbering order](../../example-skills/ethics-check-ky/references/future-order-2027.md) is scheduled for July 1, 2027.

> A lawyer admitted in Ontario will appear in the DIFC Courts. Which files should I open first?

Start separate research records for [Ontario](../jurisdictions/can-on.md) and the [DIFC](../jurisdictions/are-difc.md). Confirm professional role, individual and firm registration, location of work and date before deciding whether the [onshore guide](../jurisdictions/are-onshore.md) is also relevant. These records identify sources to check, without deciding practice rights.

## Refresh without losing the earlier edition

1. Identify the package, the source edition and its limits. Compare the [U.S. source list](../../example-skills/DOWNLOADS-NEEDED.md) or [international collection record](../../example-skills/INTERNATIONAL-COLLECTION.md) with local notes.
2. Work in a separate staging directory. For a U.S. build, follow the [extraction guide](../../references/extraction-guide.md) and [local notes](../../references/state-specific-notes.md). For international guides, update the appropriate [profile and publication records](../../references/international.md) as a separate skill maintenance task.
3. Test a known heading, an omitted source and a change of date. Compare identifiers, issuer and status against originals. Run `python3 -I tools/verify.py` from the repository root.
4. Update the wiki’s evidence links and [review questions](../review/index.md). Keep unresolved differences visible. See [how to maintain this wiki](../AGENTS.md).

Use only generic research questions here. See the project’s [disclaimer](../../DISCLAIMER.md) and the [example library licence](../../example-skills/LICENSE.md).

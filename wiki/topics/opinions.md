---
type: Checklist
title: Finding an ethics opinion you can verify
description: Check the issuer, identifier, source text and status before using an opinion.
tags: [ethics, research, opinions]
generated: { by: Codex, at: 2026-12-17T06:01:23Z }
sources:
  - id: example-skills-ethics-check-ne-references-opinions-index
    kind: authorised-local
    resource: ../example-skills/ethics-check-ne/references/opinions-index.md
    title: Nebraska opinion index
    pinpoint: 81-1 and 81-1_1.pdf
    sha256: e92e3889bbabff6426f8564c29f472ba56aa4baa06c9c71ffd637bcc9cb50163
    last_checked: 2026-12-16
  - id: example-skills-ethics-check-ne-references-opinions-full
    kind: authorised-local
    resource: ../example-skills/ethics-check-ne/references/opinions-full.md
    title: Nebraska opinion texts
    pinpoint: Both 81-1 headings
    sha256: dc575948d511cf71daa7e4cb05517aa5e4ead234a787ecf4d8b7a751ef1420ff
    last_checked: 2026-12-16
  - id: example-skills-ethics-check-ok-opinions-index
    kind: authorised-local
    resource: ../example-skills/ethics-check-ok/references/opinions-index.md
    title: Oklahoma opinions index
    pinpoint: 242 and 242-2
    sha256: 5ce795df8f87b9a3d9d86f0d68077e6e9ff71686c071953ebfe8ac8579756054
    last_checked: 2026-12-16
  - id: example-skills-ethics-check-vt-opinions-index
    kind: authorised-local
    resource: ../example-skills/ethics-check-vt/references/opinions-index.md
    title: Vermont opinions index
    pinpoint: Conflicts index and duplicate links
    sha256: d6b0db542569a5f32fbbba590770ac5bf88061ef17c5851700c309bcb0625c49
    last_checked: 2026-12-16
  - id: example-skills-ethics-check-sc-opinions-index
    kind: authorised-local
    resource: ../example-skills/ethics-check-sc/references/opinions-index.md
    title: South Carolina opinions index
    pinpoint: 25-01 and related locators
    sha256: 216c93b297ad1139c73c1742e08a94f2359616a538b612b62a7d05fde4f16a9f
    last_checked: 2026-12-16
practice_area: professional-responsibility
document_kind: research-guide
trigger: Check the issuer, identifier, source text and status before using an opinion.
origin: seeded
---

# Finding an ethics opinion you can verify

[Wiki index](../index.md) · [Rule editions](editions.md) · [Client funds](client-funds.md)

An opinion search can return the wrong issuer, a misleading summary or a status entry with no text. Track the **issuer, number, document, revision and status date** separately. These examples come from the local library.

## A number with two different subjects

Search the [Nebraska](../jurisdictions/ne.md) [opinion index](../../example-skills/ethics-check-ne/references/opinions-index.md) for `81-1`. One row describes mortgage foreclosures and links to `81-1_0.pdf`. The other describes a lawyer’s membership in a nonprofit and links to `81-1_1.pdf`.

**Unresolved mismatch.** Both sections in the [bundled texts](../../example-skills/ethics-check-ne/references/opinions-full.md) discuss the nonprofit. Their bodies match after excluding the headings, source lines and surrounding whitespace. The [build notes](../../example-skills/ethics-check-ne/BUILD-NOTES.md) flag duplicate numbers for 81-1 and 12-11. Comparing all 267 extracted bodies with whitespace removed gives 265 distinct texts. That count says nothing about the number of original publications.

Keep both source identifiers. Compare the publisher’s index and the two original PDFs before attributing either subject to 81-1. The saved foreclosure summary alone cannot support a conclusion about that issue.

## When one number points to several documents

- [Oklahoma’s index](../../example-skills/ethics-check-ok/references/opinions-index.md) includes both 242 and 242-2. The [Oklahoma skill](../jurisdictions/ok.md) flags different subjects. Compare the original documents before calling either a revision.
- [Vermont’s conflict index](../../example-skills/ethics-check-vt/references/opinions-index.md) pairs 145 labels with 172 distinct PDF destinations. Start with the [Vermont skill](../jurisdictions/vt.md) and check the date, issuer and history of each candidate.
- [South Carolina](../jurisdictions/sc.md) includes [three selected advisory opinion locators](../../example-skills/ethics-check-sc/references/opinions-index.md). For 25-01, check the original facts and the applicable trust-account rules before applying it to an electronic payment.

## Which version is safe to cite?

- [Tennessee](../jurisdictions/tn.md) has duplicate records for 2017-F-163. The [Board index](../../example-skills/ethics-check-tn/references/opinions-index.md) flags the vacatur on both entries. Verify the court action before using an apparent match.
- For [Virginia](../jurisdictions/va.md), match the number and the date in the [court register](../../example-skills/ethics-check-va/references/opinions-index.md). Approval of LEO 1890 was vacated in 2020 and a modified version was approved in 2021.
- The [Georgia court appendices](../../example-skills/ethics-check-ga/references/opinions-full.md) show why the [Handbook list](../jurisdictions/ga.md) alone cannot establish a holding. Compare any modifications and later corrections to the final court text.
- For [Rhode Island](../jurisdictions/ri.md), distinguish the general series from the [numbered Panel opinions](../../example-skills/ethics-check-ri/references/numbered-2025-26.md). For [West Virginia](../jurisdictions/wv.md) use the [scanned sources](../../example-skills/ethics-check-wv/references/opinions-index.md) to verify each OCR match.

## Three checks before citing

| Question | What the files show | Next check |
|---|---|---|
| Which committee? | The [District of Columbia](../jurisdictions/dc.md) [index](../../example-skills/ethics-check-dc/references/opinions-index.md) lists 24 unauthorized practice opinions and an advisory letter. The [collection record](../../example-skills/ethics-check-dc/BUILD-NOTES.md) identifies 17 opinion texts. | For a D.C. Bar Legal Ethics Committee question, follow the separate publication leads. That series has no entries in this index. |
| How recent is the status? | The [Ohio](../jurisdictions/oh.md) [index](../../example-skills/ethics-check-oh/references/opinions-index.md) marks 2017-08 as current but lacks the text. It lists 2026-03 without a status determination. | The [build notes](../../example-skills/ethics-check-oh/BUILD-NOTES.md) date the status list to April 30, 2025. Retrieve the full opinion and check for subsequent changes independently. |
| Did the issuer replace it? | The [Hawaiʻi](../jurisdictions/hi.md) [index](../../example-skills/ethics-check-hi/references/opinions-index.md) directs readers from deleted No. 35 to No. 45. Nos. 18 and 22 share a document. | Read the [corresponding text](../../example-skills/ethics-check-hi/references/opinions-full.md) and verify the latest PDF. Review the [different descriptions of an opinion’s weight](../../example-skills/ethics-check-hi/BUILD-NOTES.md) before assigning it legal effect. |

Record which version of the rule the opinion discussed and whether the issuer has since withdrawn, modified or superseded it. If the text or status is unavailable, identify that gap alongside the citation. For tribunal findings and appeal outcomes, see [how to read disciplinary decisions](disciplinary-lessons.md).

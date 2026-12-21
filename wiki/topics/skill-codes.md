---
type: Checklist
title: Which skill code should I use?
description: Distinguish similar place names and codes when choosing a jurisdiction folder.
tags: [ethics, research, codes]
generated: { by: Codex, at: 2026-12-20T07:31:30Z }
sources:
  - id: references-international
    kind: authorised-local
    resource: ../references/international.md
    title: International build directory
    pinpoint: Select the profile
    sha256: f585d87ff11289dc73ddb64fe4cee8d6788fae1ba99aee295d8a27b622482d6b
    last_checked: 2026-12-18
  - id: example-skills-readme-20261220-rebuild
    kind: authorised-local
    resource: ../example-skills/README.md
    title: Example skill directory
    pinpoint: U.S. coverage
    sha256: ce637d59d95e28072db3ffe6eed3d016b2e908d1564ff19d20fc988c947a0d05
    last_checked: 2026-12-20
practice_area: professional-responsibility
document_kind: research-guide
trigger: Distinguish similar place names and codes when choosing a jurisdiction folder.
origin: seeded
---

# Which skill code should I use?

[Wiki home](../index.md) · [All codes](../jurisdictions/index.md) · [Decide the forum](choosing-a-forum.md)

Use the suffix after `ethics-check-`. In this library a two-letter code always refers to a U.S. entry. International guides use a three-letter code plus a local suffix where needed. The [profile directory](../../references/international.md) explains the convention. Some short codes that look like countries refer to states.

| If you see | The library means | For the other search |
|---|---|---|
| `ca` | [California](../jurisdictions/ca.md) | Choose the Canadian province or territory, for example [Ontario](../jurisdictions/can-on.md) (`can-on`) or [British Columbia](../jurisdictions/can-bc.md) (`can-bc`). |
| `de` | [Delaware](../jurisdictions/de.md) | Use `deu` for [Germany](../jurisdictions/deu.md). |
| `ky` | [Kentucky](../jurisdictions/ky.md) | Use `cym` for the [Cayman Islands](../jurisdictions/cym.md). |
| `vi` | [U.S. Virgin Islands](../jurisdictions/vi.md), the territorial lawyer skill | Use `vgb` for the [British Virgin Islands](../jurisdictions/vgb.md). |
| `wa` | [Washington](../jurisdictions/wa.md) | Use `aus-wa` for [Western Australia](../jurisdictions/aus-wa.md). For Washington, D.C., start with [District of Columbia](../jurisdictions/dc.md) (`dc`). |
| `mp` | [Northern Mariana Islands](../jurisdictions/mp.md) | [Guam](../jurisdictions/gu.md) (`gu`) and [American Samoa](../jurisdictions/as.md) (`as`) have separate entries. |

## When one prefix has several guides

A national search can return a list. Decide which role and forum to investigate before choosing a result.

- `gbr` spans [England and Wales](../jurisdictions/gbr-ew.md), [Scotland](../jurisdictions/gbr-sct.md) and [Northern Ireland](../jurisdictions/gbr-nir.md).
- `are` spans [onshore practice](../jurisdictions/are-onshore.md), the [DIFC](../jurisdictions/are-difc.md) and the [ADGM](../jurisdictions/are-adgm.md). The ADGM page has distinct litigation and provider references.
- `can` and `aus` each need the local suffix. For example, [Québec](../jurisdictions/can-qc.md) has its own guide and [Tasmania](../jurisdictions/aus-tas.md) separates the two professions within one guide.

From the repository root, `python3 -I scripts/international.py list can` lists the Canadian guides offline. Use the [U.S. directory](../../example-skills/README.md) for domestic codes and check whether a skill exists before trying to install it.

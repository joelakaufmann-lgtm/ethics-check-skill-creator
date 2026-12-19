# International lawyer ethics builds

Use one skill per governing legal system, province, territory or distinct forum. The 45 profiles below cover 22 markets. Each is an installable research guide once built. A profile holds research instructions. Source texts live in the guide’s text edition. A profile review date records source discovery and access, never legal currency.

## Select the profile

Keep two-letter names for U.S. jurisdictions. Elsewhere use the lowercase ISO 3166-1 alpha-3 code plus a local suffix where needed. Suffixes can describe a forum or regime. For example, `ca`, `de`, `wa`, `ky` and `vi` still mean California, Delaware, Washington, Kentucky and the U.S. Virgin Islands. Do not translate geographic names mechanically.

| Market | Profiles | Selection |
|---|---|---|
| United Kingdom | [gbr-ew](international/gbr-ew.md), [gbr-sct](international/gbr-sct.md), [gbr-nir](international/gbr-nir.md) | England and Wales, Scotland and Northern Ireland. Separate solicitors, barristers and Scottish advocates. |
| Germany | [deu](international/deu.md) | Identify the local chamber and status, including in-house and cross-border practice. |
| France | [fra](international/fra.md) | Check the local barreau and CARPA rules alongside national instruments. |
| China (mainland) | [chn](international/chn.md) | Verify the province or municipality, licence, firm and local bar. |
| Singapore | [sgp](international/sgp.md) | Check practitioner class and the entity handling client assets. |
| Japan | [jpn](international/jpn.md) | Use the Japanese original and identify the local bar. |
| United Arab Emirates | [are-onshore](international/are-onshore.md), [are-difc](international/are-difc.md), [are-adgm](international/are-adgm.md) | Check emirate, licence and court. DIFC and ADGM have distinct rules. |
| Cayman Islands | [cym](international/cym.md) | Verify commencement dates and individual versus entity duties. |
| British Virgin Islands | [vgb](international/vgb.md) | Check the applicable part of Schedule 4. Reserve vi for the U.S. Virgin Islands. |
| Luxembourg | [lux](international/lux.md) | Distinguish the Luxembourg and Diekirch bars. |
| Netherlands | [nld](international/nld.md) | Check the local order and effect of each conduct rule. |
| Belgium | [bel](international/bel.md) | Establish membership in the OBFG or OVB system, including in Brussels. |
| Switzerland | [che](international/che.md) | Check the registering canton, local supervision and authoritative language. |
| Hong Kong (SAR of China) | [hkg](international/hkg.md) | Separate solicitors and barristers. Bundled texts have no publisher permission. Keep the rights notice with each text. |
| Australia | [aus-act](international/aus-act.md), [aus-nsw](international/aus-nsw.md), [aus-nt](international/aus-nt.md), [aus-qld](international/aus-qld.md), [aus-sa](international/aus-sa.md), [aus-tas](international/aus-tas.md), [aus-vic](international/aus-vic.md), [aus-wa](international/aus-wa.md) | Select state or territory and profession. Check local adoption of uniform rules. |
| Canada | [can-ab](international/can-ab.md), [can-bc](international/can-bc.md), [can-mb](international/can-mb.md), [can-nb](international/can-nb.md), [can-nl](international/can-nl.md), [can-ns](international/can-ns.md), [can-nt](international/can-nt.md), [can-nu](international/can-nu.md), [can-on](international/can-on.md), [can-pe](international/can-pe.md), [can-qc](international/can-qc.md), [can-sk](international/can-sk.md), [can-yt](international/can-yt.md) | Select province or territory. Québec avocats have a separate code. The Federation model is background. |
| Brazil | [bra](international/bra.md) | Confirm the relevant OAB seccional and Portuguese text. |
| New Zealand | [nzl](international/nzl.md) | Check the practising certificate and whether the lawyer practises on own account. |
| Ireland | [irl](international/irl.md) | Separate solicitors and barristers. Check which regulator and code applies. |
| India | [ind](international/ind.md) | Identify the State Bar Council and the forum. |
| South Korea | [kor](international/kor.md) | Separate Korean attorneys and foreign legal consultants. Use the Korean original. |
| South Africa | [zaf](international/zaf.md) | Separate attorneys and advocates. Check the provincial council and trust account status. |

For a national library, build each applicable profile. For a particular matter, determine practising rights, place, capacity, forum, regulator and conduct date. Identify home and host rules independently. A city, office address, spoken language or client location alone may be insufficient. Clarify any remaining uncertainty before treating any source as controlling.

## Build from the directory

From the creator folder, list codes or build in a fresh directory. The builder is offline and refuses existing destinations. Add `--license example-skills/LICENSE.md` in the repository for library contributions. For independent work choose the licence for the output separately.

```bash
python3 -I scripts/international.py list can
python3 -I scripts/international.py build outputs/review can-on can-qc
python3 -I scripts/international.py build outputs/library --all
python3 scripts/package_skill.py outputs/review/ethics-check-can-on outputs/packages
```

Read the selected profile, its official links and the generated build notes. [Source records](international-sources.csv) distinguish opened pages, portal-only results, access limits and unconfirmed locators. An opened page may be a directory or historical text. Record access restrictions and stop on a refusal. For a source guide, test routing and a known gap without offering a legal conclusion from the links alone.

## Learn from disciplinary decisions

In a profession file, use `### Lessons from decisions` for original practice questions. Give the deciding body, neutral locator, pinpoint, result and limits. Distinguish admissions, contested findings, dismissals, sanctions and publisher summaries. Cite the decision or an authorised search page and supply search terms. Read the applicable rules separately and check current publication, corrections and appeals. Omit names, distinctive client facts and quotations. A lesson can identify a risk without establishing liability or predicting a penalty.

For [Hong Kong](international/hkg.md) read the [Hong Kong Bar Association notice](https://www.hkba.org/content/legal-notice). Until December 18, 2026 the project consulted Hong Kong sources live only. The maintainer then decided to collect and bundle Hong Kong texts and to seek permission afterwards. No permission has been obtained. Keep the rights notice with every Hong Kong text and remove a text when its publisher asks.

## Text editions

A guide becomes a text edition when its folder holds a `BUNDLE.json` manifest listing reference files with their category, publisher, address, edition as printed, original SHA-256 and rights status. Run `python3 -I scripts/international.py refresh example-skills CODE --license example-skills/LICENSE.md` to regenerate the instructions, build notes and disclaimer from the profile and the manifest. Assemble bundled files mechanically from the saved original. Never retype legal text. Index disciplinary decisions that name individuals without their text. Give a missing category a short status note and list it under `gaps`.

## Build or refresh a substantive reference

1. Establish the legal basis for regulation, reserved activities and scope of admission. Map each profession separately, including individual, firm, in-house and foreign roles as appropriate. Keep any choice-of-law, mobility, cross-border or supranational analysis distinct. For European work verify the relevant CCBE instrument, implementation, persons and activities covered.
2. Start with governing legislation, delegated regulations and applicable regulator codes. Check controlling judgments at the appropriate level, tribunal reasons and any appellate history. Separate binding rules from annotations, practice notes and guidance. Verify the legal status of each instrument locally. Never fill gaps from another jurisdiction or model rules.
3. For each source record issuer, exact title, URL, language, instrument identifier, date retrieved, method, edition, commencement, later changes, permitted use, attribution and gaps. Check publisher terms, access restrictions and rights for each format and translation before collection or redistribution. Use identifiers and permitted pointers when rights are unresolved. Keep original documents and hashes outside the skill.
4. Preserve authentic text and native citations, script, paragraph numbering, amendment markers and footnotes. Identify each authoritative version. Check OCR against the page. Answer in the user’s language, quote the original where permitted, and label any translation. Surface material discrepancies.
5. Use the [analyst template](international-template.md). Keep each profession’s hierarchy and rule file. Add separate linked files in `references/` for verified texts, admission and disciplinary procedure, decisions, regulator guidance, client money, privilege and anti-money-laundering when available. Distinguish a professional duty of secrecy from evidentiary privilege. Check reporting, non-disclosure and safeguards separately.
6. Index decisions by tribunal, case number, date, pinpoint, outcome, status and appeal. Keep public summaries distinct from reasons. Check anonymisation and publication restrictions. Reconcile identifiers with any bundled text.
7. For an enriched build, update the source-only status in the skill, notes, disclaimer and references to reflect the actual coverage. Verify secrecy, current-client conflicts and safekeeping against original provisions or declare each gap. Test both professional tracks where applicable, a missing authority, an out-of-date edition and a cross-border issue. Package only reviewed files.

## Add another jurisdiction

Work in a copy of the creator. Follow [Singapore](international/sgp.md) for a single profession or [Hong Kong](international/hkg.md) for multiple professions. Each `references/international/<code>.md` starts with a title, a blank line, `Source review: YYYY-MM-DD`, another blank line and a scope paragraph. Put any jurisdiction-wide storage restriction or rights notice in a separate scope paragraph beginning with `**Storage.**` or `**Rights.**` so it appears in both the skill and build notes. Start each profession with `## key | Label`, a blank line and local instructions with official HTTPS links. Keys become filenames. Record each new URL once in the CSV with a review date and `opened`, `portal`, `limited` or `lead`. Add the directory entry and rebuild only the affected skills in staging. Compare against the prior build before replacing any library copy.

An unlisted jurisdiction can also be built manually using the template and the same checks. If the correct regulator or a usable primary source cannot be identified, document the gap in a status note and keep that entry out of installable packages.

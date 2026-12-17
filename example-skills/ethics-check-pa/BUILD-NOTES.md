# ethics-check-pa — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_pa.py`, `tools/jurisdictions/pa.py`). **Status: Complete by category.** Conduct, discipline, admission and CLE rules are on file in full. One historical public advisory is on file. Two bar opinions and four Philadelphia municipal opinions are indexed only.

## Sources

Rule chapters from the Pennsylvania Code site, https://www.pacodeandbulletin.gov/, Title 204, one page per chapter, retrieved 2026-12-09. The site states it reflects changes effective through 56 Pa.B. 6640 (October 3, 2026).

| Reference file | Chapter | Sections |
|---|---|---|
| `references/rpc.md` | 81, Rules of Professional Conduct (Subchapter A) plus IOLTA rules and regulations (Subchapters B to D) | 94 |
| `references/disciplinary-procedure.md` | 83, Pennsylvania Rules of Disciplinary Enforcement | 56 |
| `references/admission-discipline.md` | 71, Bar Admission Rules (34) and 82, Continuing Legal Education (32) | 66 |

Method: the chapter page's HTML converted to plain text, one paragraph per block; section headings marked; the site's navigation and footer removed.

## Rights check (2026-12-09)

The site's footer states: "No part of the information on this site may be reproduced for profit or sold for profit." This library is non-commercial and its license prohibits commercial use, so the text is bundled. Anyone reusing this skill commercially would breach both that notice and the license. The site's robots file restricts only one named search crawler from the code pages.

## Known gaps and cautions

1. **No bar or municipal opinion texts.** The December 16 review identified the PBA committee and its Philadelphia co-issuer on the AI opinion. Both indexed opinions require separate reuse clearance.
2. Not on file: Disciplinary Board Rules and Procedures (204 Pa. Code Chapters 85 to 93), statutes, case law.
3. Paragraph indentation from the Code is not preserved; rely on the subdivision letters and numbers.
4. Chapter 83 retains two Rule 403 headings. The 1980 reservation is historical. Use the second heading for emeritus status. It traces adoption in 2018 and amendments in [2019](https://www.pacourts.us/assets/opinions/Supreme/out/Order%20Entered%20%2010396192456147730.pdf?cb=1) and [2023, No. 235](https://www.pacourts.us/assets/opinions/Supreme/out/Order%20-%20105608782232172186.pdf?cb=1). Compare the [Board’s Rule 102 definition](https://www.padisciplinaryboard.org/for-attorneys/rules/rule/5/) and check for later changes.
5. The Pennsylvania Code can lag the Pennsylvania Bulletin. Check the Bulletin for amendments after October 3, 2026.

## Verification

- Section counts match the section-break markers in each source page (94, 56, 34, 32).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text, with the opinion issuers checked separately against the linked sources.
- Not done: comparison against the Code's PDF edition.

## December 16, 2026 source check

[Pennsylvania and Philadelphia Joint Formal Opinion 2024-200](https://www.padisciplinaryboard.org/attorney-news-june-2024) — The Disciplinary Board’s June 2024 bulletin links the two associations’ AI opinion and identifies it as advisory. Before filing, verify each citation against the original decision and apply Pennsylvania Rule 3.3. Obtain the full opinion from the publisher and check reuse terms.

## Opinion reuse review

[Pennsylvania Disciplinary Board attorney resources](https://www.padisciplinaryboard.org/for-attorneys/resources) — The Board and Office of Disciplinary Counsel decline case-specific ethics advice and direct lawyers to other resources, including the Pennsylvania Bar Association. Check the named issuer of a joint opinion such as 2024-200 and obtain publication terms from the participating associations. The Board’s case search covers a different collection.

## Authority and scope review

[Philadelphia Board of Ethics General Counsel 2015-504](https://www.phila.gov/ethicsboard/Advisory%20Opinions/GC.Op.2015-504.pdf) — The published municipal advice concerns a private attorney considering city board service. Identify contacts with the City, the lawyer’s clients and the forum before applying local law or statewide conflict rules. The municipal source is distinct from PBA guidance. Reprint authority remains unconfirmed.

## December 16, 2026 · Additional sources and reuse

The [four municipal links](references/opinions-index.md) distinguish private work, constituent services, returning under contract and referral fees. [City terms](https://www.phila.gov/terms-of-use/) do not permit general redistribution of these documents. Only locators and original issue checks are included. [Board Regulation 4](https://www.phila.gov/media/20210606173631/BOE-regulation-4.pdf) distinguishes opinions from other advice and limits the effect of state-law discussions. The [judicial advisory board](https://www.pacourts.us/page/1722) restricts access to its individual opinions. No restricted collection was accessed.

## Advisory opinion review

[Philadelphia Board of Ethics General Counsel 2024-502](https://www.phila.gov/ethicsboard/Advisory%20Opinions/gc.op.2024-502.pdf) — Identify how a lawyer in City service received a referral and whether a City transaction or nonpublic information was involved. Four municipal links are separate from the two bar opinions. The City restricts republication. Use the later Rule 403 heading for emeritus status.

## Historical public advisory · December 17, 2026

[Attorneys at Law](references/opinions-full.md) is a complete historical letter on the ethics of a state lawyer defending a prosecution. It supplies no contemporary bar guidance. Compare [the official volume](https://www.attorneygeneral.gov/wp-content/uploads/1917_1918_AG_Brown_opinions.pdf#page=355), PDF pages 355–356, printed pp. 369–370. Checked against both page images and the title page. SHA-256 `6bdecd3ea9240872aa00e98f84b9a529a49045e37e0c5e8cb9d4dc1b9ed3e5a6`.

The 1921 Pennsylvania publication is [in the U.S. public domain by expiration](https://copyright.cornell.edu/publicdomain). The [Office’s policy](https://www.attorneygeneral.gov/accessibility-and-privacy-policy/) protects copyrighted material. Only the original letter is transcribed. No website content, scan or logos accompany it. No endorsement is implied.

## Opinion source review

[Pennsylvania Attorney General · Attorneys at Law (1917)](https://www.attorneygeneral.gov/wp-content/uploads/1917_1918_AG_Brown_opinions.pdf#page=355) — Historical advice only. Check current Rules 1.7 and 1.11, agency restrictions and the government client’s role before considering private defense. Bar and Philadelphia opinions remain external.

# New York Ethics Check

An Agent Skills-compatible skill for New York lawyer ethics, professional responsibility, Appellate Division discipline-adjacent issues, engagement-letter and retainer requirements, trust-account (IOLA) questions, UPL, multijurisdictional practice, and advertising/solicitation issues.

The repository root is the skill folder: it contains `SKILL.md` plus the bundled `references/` files. That layout is intentionally portable across Codex and Claude skill runtimes that support the common Agent Skills pattern.

## Scope

This skill is calibrated to New York authority, including:

- New York Rules of Professional Conduct, 22 NYCRR Part 1200, adopted rules only through July 1, 2026
- A court-published unofficial rules-only cross-check text (January 1, 2017)
- 22 NYCRR Part 1215 (Written Letter of Engagement) including §§ 1215.1 and 1215.2
- The Standards of Civility, 22 NYCRR Part 1200, Appendix A (as amended January 24, 2020)
- Pointers to the Joint Rules of the Appellate Divisions (Part 1240 discipline, Part 118 registration, Part 137 fee disputes, Part 1400 domestic relations), Judiciary Law counterparts
- [IOLA regulations and bank reporting](references/client-funds.md) with currency cautions
- 45 historical NYCLA questions and answers in the 1919 printing. Obtain modern association opinions from the issuer and verify every pre-2009 citation under the applicable rules.

It is not an ABA Model Rules skill. ABA, Restatement, and other-state authority should be treated only as background unless New York authority makes it relevant.

## Materials Status

**Edition warning.** The [July 1, 2026 edition](https://nysba.org/wp-content/uploads/2026/09/NYSBA-NY-Rules-of-Professional-Conduct-as-amended-through-July-1-2026-1.pdf) replaces the June 1, 2026 copy whose internal heading said November 10, 2025. The old copy omitted the June 1 changes to Rule 8.4(g)(2) on pregnancy outcomes and reproductive healthcare and autonomy and predated the [July 1 amendment to Rule 1.16](https://www.nycourts.gov/LegacyPDFS/RULES/jointappellate/Signed%20Letter%20to%20DOS-Joint%20Order%206.1.26.pdf). Both changes are included here. Rule 7.4 is reserved. Verify the conduct date and [court amendments](https://www.nycourts.gov/rules/amendments-joint-rules-departments-appellate-division) before relying on this edition.

This package has material for all four categories. The NYCLA opinion texts are historical OCR from a 1919 printing. Consult [the build notes](BUILD-NOTES.md) for the 2018 discipline cutoff, separate 2026 examination rules, statutory sources, omitted current opinions and other gaps.

## Third-Party Materials

The [NYSBA Professional Standards page](https://nysba.org/attorney-resources/professional-standards/) links the Preamble, Scope and Comments. These are separate association guidance. The court-adopted rule controls. The [NYSBA explanatory note and sample letter](https://nysba.org/wp-content/uploads/2020/01/SampleLetterofEngagement.pdf) are also available separately. The sample cites the former Code. Check the [court’s Part 1215](https://www.nycourts.gov/legal-professional/letters-engagement) and applicable fee rules before using a form.

The [skill license](LICENSE.md) covers the original instructions, structure and annotations. The linked association materials are excluded from this package.

## Install

This folder is the skill. Copy `ethics-check-ny/` into your skills directory (for example ``/.claude/skills/`, ``/.codex/skills/`, or `.agents/skills/`). See `../README.md` for details.

## Use

Invoke the skill by name:

```text
Use $ethics-check-ny to analyze whether a New York lawyer may accept a flat fee without an engagement letter on a $10,000 matter.
```

For substantive questions, the skill is designed to quote operative New York rule text, distinguish adopted Rules from NYSBA Comments, flag its own corpus gaps, map DR-era citations to current Rules, and surface issues that require current primary-source verification (via Lexis+ or the official sources at nycourts.gov and dos.ny.gov).

## Important Limits

This is not legal advice and does not create an attorney-client relationship. Do not use it as a substitute for current primary-source research, conflict checking, client-specific legal advice, firm policy review, or consultation with qualified ethics counsel.

The opinion archive is historical only. Check later authorities and obtain the relevant current opinion from its issuer before advising on a live matter.

Do not enter personal, client, privileged, confidential, or matter-identifying information unless your deployment environment satisfies your professional-responsibility and data-protection obligations.

## License

Kaufmann Law Ethics Tool License v1.0, a non-commercial public-benefit license. See [LICENSE.md](LICENSE.md). The license covers the original components of this skill only; see Third-Party Materials above.

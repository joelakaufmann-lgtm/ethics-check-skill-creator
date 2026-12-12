# New York Ethics Check

An Agent Skills-compatible skill for New York lawyer ethics, professional responsibility, Appellate Division discipline-adjacent issues, engagement-letter and retainer requirements, trust-account (IOLA) questions, UPL, multijurisdictional practice, and advertising/solicitation issues.

The repository root is the skill folder: it contains `SKILL.md` plus the bundled `references/` files. That layout is intentionally portable across Codex and Claude skill runtimes that support the common Agent Skills pattern.

## Scope

This skill is calibrated to New York authority, including:

- New York Rules of Professional Conduct, 22 NYCRR Part 1200, historical version with conflicting dates, with the NYSBA Preamble, Scope, and Comments clearly flagged as guidance not adopted by the courts
- A court-published unofficial rules-only cross-check text (January 1, 2017)
- 22 NYCRR Part 1215 (Written Letter of Engagement), with the NYSBA explanatory note and sample letter
- The Standards of Civility, 22 NYCRR Part 1200, Appendix A (as amended January 24, 2020)
- Pointers to the Joint Rules of the Appellate Divisions (Part 1240 discipline, Part 118 registration, Part 137 fee disputes, Part 1400 domestic relations), Judiciary Law counterparts, and IOLA rules
- The map of New York's opinion-issuing bodies (NYSBA, N.Y.C. Bar, NYCLA, county bars) and the DR-to-Rule mapping caveat for pre-2009 authority

It is not an ABA Model Rules skill. ABA, Restatement, and other-state authority should be treated only as background unless New York authority makes it relevant.

## Materials Status

**Edition warning.** The NYSBA file is labeled June 1, 2026 but its internal heading says November 10, 2025. Check the [court amendments](https://www.nycourts.gov/rules/amendments-joint-rules-departments-appellate-division) before use. The bundled Rule 1.16 predates the [joint order effective July 1, 2026](https://www.nycourts.gov/LegacyPDFS/RULES/jointappellate/Signed%20Letter%20to%20DOS-Joint%20Order%206.1.26.pdf). For conduct on or after that date, read the amended rule and check for later orders.

This skill was built from a partial source bundle, and it says so out loud. On file in full: the RPC with NYSBA Comments, the 2017 rules-only compilation, Part 1215, and the Standards of Civility. On file since December 9, 2026: 22 NYCRR Part 1240 (as amended May 22, 2018). **Not on file:** departmental disciplinary rules, admission/registration/IOLA rule text, most Judiciary Law text and all ethics opinions. Six unconfirmed connector extracts are in `references/judiciary-law.md`. Each reference file carries a `MATERIALS STATUS` header; where a source is not on file, the skill is instructed to say so and require verification against the official source rather than answer from memory.

## Third-Party Materials

The black-letter Rules of Professional Conduct are public regulatory text (22 NYCRR Part 1200). The Preamble, Scope, and Comments reproduced in `references/rpc.md` are published by the New York State Bar Association, and the Part 1215 explanatory note and sample engagement letter in `references/admission-discipline.md` are NYSBA publications. Those materials belong to their respective publishers and are **not** covered by this skill's license (the Kaufmann Law Ethics Tool License v1.0, see `LICENSE.md`), which applies only to the original skill instructions, structure, and annotations. If you redistribute this repository, you are responsible for your own copyright analysis of the bundled third-party text.

## Install

This folder is the skill. Copy `ethics-check-ny/` into your skills directory (for example `~/.claude/skills/`, `~/.codex/skills/`, or `.agents/skills/`). See `../README.md` for details.

## Use

Invoke the skill by name:

```text
Use $ethics-check-ny to analyze whether a New York lawyer may accept a flat fee without an engagement letter on a $10,000 matter.
```

For substantive questions, the skill is designed to quote operative New York rule text, distinguish adopted Rules from NYSBA Comments, flag its own corpus gaps, map DR-era citations to current Rules, and surface issues that require current primary-source verification (via Lexis+ or the official sources at nycourts.gov and dos.ny.gov).

## Important Limits

This is not legal advice and does not create an attorney-client relationship. Do not use it as a substitute for current primary-source research, conflict checking, client-specific legal advice, firm policy review, or consultation with qualified ethics counsel.

The bundled corpus is a snapshot with known gaps (see Materials Status above). No ethics opinions are bundled — the skill is instructed never to cite a New York ethics opinion it has not retrieved and read in full. Verify current law before relying on any output, especially for active matters, disciplinary issues, escrow/IOLA questions, conflicts, candor-to-tribunal issues, confidentiality exceptions, UPL/MJP, advertising, or questions involving imminent action. Discipline is administered separately by the four Appellate Departments, and departmental variation can matter.

Do not enter personal, client, privileged, confidential, or matter-identifying information unless your deployment environment satisfies your professional-responsibility and data-protection obligations.

## License

Kaufmann Law Ethics Tool License v1.0, a non-commercial public-benefit license. See [LICENSE.md](LICENSE.md). The license covers the original components of this skill only; see Third-Party Materials above.

# ethics-check-ny — Build Notes

**Status: Partial.** Built July 1, 2026 from a partial source bundle; Part 1240 added December 9, 2026. Each reference file carries a `MATERIALS STATUS` header.

| Reference file | State |
|---|---|
| `references/rpc.md` | On file. Rules of Professional Conduct, 22 NYCRR Part 1200, as amended through June 1, 2026, with the NYSBA Preamble, Scope, and Comments. |
| `references/rpc-official-2017.md` | On file. Official rules-only compilation (January 1, 2017) for cross-checking. |
| `references/civility-standards.md` | On file. Standards of Civility (22 NYCRR Part 1200, App. A). |
| `references/admission-discipline.md` | Part 1215 (engagement letters) on file; admission, registration, IOLA, and Judiciary Law text **not on file**. |
| `references/disciplinary-procedure.md` | On file: 22 NYCRR Part 1240 as posted by the First Department (as amended May 22, 2018), retrieved 2026-12-09 through a browser because nycourts.gov refuses automated retrieval. A Joint Order dated April 7, 2021 (effective April 8, 2021) amending Part 1240 is not reflected. Departmental rules not on file. |
| `references/opinions-index.md`, `references/opinions-full.md` | **Empty.** No NYSBA, N.Y.C. Bar, or NYCLA opinions are bundled. |

## Third-party text

The Comments in `rpc.md` and the Part 1215 explanatory note and sample letter are New York State Bar Association publications. They are not covered by this skill's license. See the Third-Party Materials section of `README.md`.

## What is needed to complete it

1. The April 7, 2021 joint order amending Part 1240, and the departmental rules.
2. Judiciary Law §§ 90, 474, 478, 484, 487 and related sections.
3. Admission, registration (Part 118), IOLA, and fee-dispute (Part 137) rules.
4. Ethics opinions from NYSBA, the New York City Bar, and NYCLA, kept separately identified, subject to each publisher's terms of use.

Imported into this library on 2026-12-09. Only the license references and install instructions in `README.md` and `DISCLAIMER.md` were changed.

## Currency check against the courts' list of joint orders (2026-12-09)

Read from https://www.nycourts.gov/rules/amendments-joint-rules-departments-appellate-division through a browser. Orders amending Part 1200 listed there since 2025:

- dated January 2, 2025, effective January 1, 2025: Rules 1.10 and 3.4
- dated June 25, 2025, effective July 7, 2025: Rules 1.8, 1.10, 1.11, 1.12 and 1.18
- dated November 5, 2025, effective November 10, 2025: Rules 1.0, 1.7, 1.8, 1.11, 1.12, 2.4, 4.1, 5.4 and others (the list entry was read in truncated form)
- dated May 27, 2026, effective June 1, 2026: Rules 1.0, 7.1, 7.3 and 7.4; and Rule 8.4(g) with section 1210.1(10)
- dated June 1, 2026, effective July 1, 2026: Rule 1.16

`rpc.md` is labelled as current through June 1, 2026. **The July 1, 2026 amendment to Rule 1.16 is therefore later than the file's stated date and has not been checked against it.** The rules-only PDFs on nycourts.gov could be read in the browser but not saved, because Chrome blocked repeated downloads from that site.


### PDFs that loaded in the browser but could not be saved (2026-12-09)

- Rules-only Part 1200, Third Department copy: https://www.nycourts.gov/ad3/agc/rules/22NYCRR-Part-1200.pdf
- Part 1240, Fourth Department copy: https://www.nycourts.gov/courts/ad4/clerk/attymttrs/Part-1240-Rules-for-Attorney-Disciplinary-Matters.pdf
- Joint Order amending Part 1240 (matched to the April 7, 2021 entry by its position on the courts' list; confirm the date when opened): https://www.nycourts.gov/LegacyPDFS/RULES/jointappellate/Joint%20Order%20-%20Part%201240.pdf
- Part 1200 as amended January 1, 2017 (already in this skill as `rpc-official-2017.md`): https://www.nycourts.gov/LegacyPDFS/rules/jointappellate/NY-Rules-Prof-Conduct-1200.pdf

Saving these into a folder and re-running the build would close the Rule 1.16 and Part 1240 currency gaps. Whether the Third Department copy is current must be checked against its own date when it is opened.

## Judiciary Law (added 2026-12-09)

`references/judiciary-law.md` holds §§ 476, 485-a, 486, 487, 488 and 492 as returned by the Descrybe research connector, each with the official nysenate.gov address the connector gave. The text was typed into the file from the connector's output and has not been compared against the official page. §§ 478 and 484 were also returned but left out because of their length; §§ 90, 468-a and 497 were not retrieved.

# Roadmap

The goal is one grounded `ethics-check-<xx>` skill for every U.S. jurisdiction, then for federal practice regimes and the major legal markets outside the United States. Current status for each U.S. jurisdiction is in [`example-skills/README.md`](example-skills/README.md).

Everything here is open to contributors. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## 1. United States: 56 jurisdictions

As of December 10, 2026: 8 complete, 41 partial, 7 stubs. Sources awaiting a hand download are listed in `example-skills/DOWNLOADS-NEEDED.md`.

### Finish what is started

| Jurisdiction | What is missing | What is in the way |
|---|---|---|
| California | State Bar Act, Rules of the State Bar, Rules of Procedure of the State Bar; rules newer than the 2023 edition; topic tags for opinions 2026-210 and 2026-211 | leginfo.legislature.ca.gov refused automated retrieval; use a browser. Title 9 and the 2026 opinions were added 2026-12-09 |
| New York | Current rules-only Part 1200 (Rule 1.16 was amended effective July 1, 2026); the April 2021 amendment to Part 1240; Judiciary Law; admission, registration and IOLA rules; all opinions | nycourts.gov works in a browser, but Chrome blocked saving more than one file; the PDFs are listed in the skill's BUILD-NOTES. NYSBA terms restrict reuse (permission letter drafted); N.Y.C. Bar and NYCLA need a terms check |
| Arizona | Verbatim Ethical Rules and Supreme Court Rules; full text of 297 opinions; post-2016 Ethics Advisory Committee opinions | The State Bar's rules and opinions database returned server errors on 2026-12-09; retry, or use the court's publication |
| Florida | Ethics opinion text; sanctions standards text; admission rules | The Florida Bar's site restricts redistribution; permission letter drafted |
| Illinois | ISBA opinion text; Rules of the ARDC | ISBA and ARDC terms both prohibit copying without written consent; permission letters drafted |
| Texas | State Bar Act (Gov't Code ch. 81) and State Bar Rules | The statutes site needs a browser; download by hand |
| District of Columbia | Everything | D.C. Bar terms prohibit reuse without written consent (letter drafted). Court of Appeals Rules 46, 46-A, 47, 48 and 49 are individual PDFs on dccourts.gov, readable in a browser; Rule XI is hosted only by the D.C. Bar. See `example-skills/ethics-check-dc/STATUS.md` |

### Build order for the stubs

1. **Next:** the 7 remaining stubs (Hawaii, Maryland, Oklahoma, South Carolina, Vermont, U.S. Virgin Islands, Northern Mariana Islands), each of which needs a person to save the official rules by hand because the official host prohibits automated access or does not publish the text (see `example-skills/DOWNLOADS-NEEDED.md`), then opinions and missing rule sets for the partial skills, many of which need a bar's permission.
2. **Then:** Maryland, Minnesota, Missouri, Tennessee, Indiana, Wisconsin, Oregon, Connecticut, Louisiana, South Carolina, Utah.
3. **Then:** Kentucky, Oklahoma, Alabama, Kansas, Iowa, Arkansas, Mississippi, Nebraska, New Mexico, Idaho, Hawaii, New Hampshire, Maine, Rhode Island, Delaware, Montana, West Virginia, South Dakota, North Dakota, Alaska, Vermont, Wyoming.
4. **Territories:** Puerto Rico (Spanish-language sources), Guam, U.S. Virgin Islands, Northern Mariana Islands, American Samoa.

The order roughly follows the size of each bar. It is a suggestion; build whichever jurisdiction you practice in.

### Lessons from the first builds

- Court-published rules were retrievable and reproducible everywhere they were tried. Ethics opinions are where rights and access problems appear.
- Check the publisher's terms of use and robots file before downloading anything in bulk.
- Opinions issued by a court-appointed or statutory committee (Texas, Nevada, Washington) have been easier to bundle than opinions of voluntary bar associations (Illinois).
- Some official sites refuse automated retrieval. Plan for hand downloads.

## 2. Federal practice regimes

Lower priority, and each is a separate skill because these rules sit alongside a lawyer's state rules.

| Regime | Core sources |
|---|---|
| USPTO practitioners | USPTO Rules of Professional Conduct, 37 C.F.R. Part 11; Office of Enrollment and Discipline decisions |
| Immigration practice | EOIR and DHS rules of professional conduct for practitioners, 8 C.F.R. Parts 1003 and 292 |
| Tax practice | Treasury Department Circular 230, 31 C.F.R. Part 10 |
| Securities practice | SEC Rule 102(e) and the attorney conduct rules, 17 C.F.R. Parts 201 and 205 |
| Military practice | Service-specific rules of professional conduct for judge advocates |
| Federal courts | Local rules adopting or modifying state rules, by district |

Federal regulations are public-domain text, so these should bundle cleanly. Confirm each citation at the source before building.

## 3. Outside the United States

The names of rulebooks and regulators below are starting points from general knowledge. Confirm each at the source before building.

### Tier 1

| Jurisdiction | Likely core sources | Notes |
|---|---|---|
| England and Wales, solicitors | SRA Standards and Regulations, including the Principles and the Codes of Conduct; Solicitors Disciplinary Tribunal decisions | Split profession: solicitors and barristers need separate skills or clearly separated references |
| England and Wales, barristers | BSB Handbook, including the Code of Conduct; Bar Tribunals and Adjudication Service decisions | |
| Singapore | Legal Profession Act; Legal Profession (Professional Conduct) Rules; Law Society of Singapore practice directions and guidance; Court of Three Judges decisions | |
| Hong Kong | Legal Practitioners Ordinance (Cap. 159); Hong Kong Solicitors' Guide to Professional Conduct; Hong Kong Bar Association Code of Conduct | Split profession |
| Canada | Federation of Law Societies of Canada Model Code as background; then Ontario (Law Society of Ontario Rules of Professional Conduct), British Columbia, Alberta, Quebec | One skill per province. Quebec sources are in French and follow a different code structure |

### Tier 2

| Jurisdiction | Likely core sources |
|---|---|
| Australia | Legal Profession Uniform Law jurisdictions first (Australian Solicitors' Conduct Rules; Barristers' Conduct Rules), then Queensland and the remaining states and territories |
| New Zealand | Lawyers and Conveyancers Act; Rules of Conduct and Client Care |
| Ireland | Law Society of Ireland guide to professional conduct; Bar of Ireland Code of Conduct; Legal Services Regulatory Authority materials |
| Scotland | Law Society of Scotland practice rules; Faculty of Advocates guide to conduct |
| Northern Ireland | Law Society of Northern Ireland regulations; Bar of Northern Ireland Code of Conduct |

### Tier 3

Dubai International Financial Centre and Abu Dhabi Global Market; India (Bar Council of India Rules); the CCBE Code of Conduct for European Lawyers, then Germany, France and the Netherlands; Japan; South Korea; Mainland China; Brazil; South Africa.

### What the base skill needs first

The template and workflow assume a U.S. state. Before the first non-U.S. build:

1. **Naming.** Two-letter U.S. postal codes collide with country codes (`ca` is California here; Canada needs something else). Proposed: three-letter country codes with an optional subdivision, for example `ethics-check-gbr-ew`, `ethics-check-can-on`, `ethics-check-sgp`, `ethics-check-hkg`.
2. **Split professions.** Solicitor and barrister regimes need separate rule files and separate authority hierarchies.
3. **Different source types.** Regulator handbooks and statutes in place of Rules of Professional Conduct; tribunal and court disciplinary decisions in place of bar ethics opinions; regulator guidance and practice notes as a distinct, lower tier.
4. **Authority hierarchy.** Statute, then regulator rules, then tribunal decisions, then guidance. No ABA layer at all.
5. **Language.** Non-English sources stay in the original language; the skill answers in the user's language and quotes the original.
6. **Licensing.** Many regulators publish under open terms (for example the UK Open Government Licence for some material) and many do not. Check each one.
7. **Adjacent regimes.** Anti-money-laundering, client-money and privilege rules are often part of professional conduct outside the United States and may deserve their own reference files.

## 4. Keeping it current

A snapshot starts aging the day it is taken. Open items:

- A per-jurisdiction "last verified" date in the coverage table.
- A lightweight check that re-fetches each source's edition date and flags a change.
- Corrections from practitioners in each jurisdiction, which matter more than either of the above.

# ethics-check-md — Maryland

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Maryland Attorneys' Rules of Professional Conduct (Md. Rules, Title 19, Chapter 300) |
| Court site (rules, admission and discipline rules) | https://www.mdcourts.gov/ (site refused an automated check on 2026-12-09; confirm by hand) |
| Regulator or bar site | https://www.msba.org/ (responded 2026-12-09) |
| Ethics opinions | Maryland State Bar Association Committee on Ethics |

## Known quirks to check

- Rules cite as Md. Rule 19-301.1 and so on; preserve that form. MSBA is a voluntary bar.

## What a build needs

The five source categories in [`references/source-materials-checklist.md`](../../references/source-materials-checklist.md):

1. Rules of professional conduct, with official comments if the jurisdiction adopted them.
2. Admission, discipline and trust-account rules.
3. Disciplinary procedure rules.
4. Ethics opinions, with each issuing body kept separate.
5. Leading cases (optional).

Before bundling any text, read the publisher's terms of use. Court rules are generally free to reproduce; bar-association opinions often are not. Where redistribution is restricted, ship an index of identifiers and links and say so, as `ethics-check-fl` and `ethics-check-il` do.

Also answer the catch-all questions at the end of [`references/state-specific-notes.md`](../../references/state-specific-notes.md).

## Claim this jurisdiction

Run the base skill (`ethics-check-skill-creator`, the repository root) against official materials, then open a pull request that replaces this file with the finished skill and a `BUILD-NOTES.md`. See [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

## Update (2026-12-09): build attempted, not built

No rule text could be obtained by script from an official source, so this folder remains a stub.

- **Maryland Judiciary sites refuse scripted requests.** `https://www.mdcourts.gov/robots.txt`, `https://www.mdcourts.gov/rules`, `https://www.mdcourts.gov/lawyers/attygrievance`, `https://www.mdcourts.gov/ble` and `https://www.courts.state.md.us/attygrievance/rules` each returned HTTP 403 with a challenge page ("Please enable JS and disable any ad blocker") to the client name `Mozilla/5.0 (compatible; research-client)`.
- **The online Maryland Rules refuse scripted requests.** `https://govt.westlaw.com/mdc/Browse/Home/Maryland/MarylandCodeCourtRules` and `https://govt.westlaw.com/mdc/Index` returned HTTP 403 with a "Just a moment..." script challenge. That the Westlaw-hosted copy is the Judiciary's designated online publication was not confirmed in this build, because the Judiciary's own pages could not be read.
- **Research connector.** One search of the Descrybe connector (court rules, Maryland) for "Md. Rule 19-301.1 Competence" returned court-site documents (standards of conduct for mediators, case-management plans, an administrative order) and no Title 19 rule. The connector does not appear to hold the Maryland Rules, so it was not used.
- **Opinions.** The Maryland State Bar Association is a voluntary bar. Its "Terms & Conditions" page (`https://www.msba.org/terms-and-conditions`, read 2026-12-09) forbids members from reproducing or distributing content accessed with a membership pass and says nothing that permits reuse of ethics opinions; its separate "Copyright" page was not read. Expect a pointer file, not bundled opinions, unless the bar gives permission.

### Needed to build: browser saves

| What | Official address | Why |
|---|---|---|
| Maryland Rules, Title 19, Chapter 300 (Maryland Attorneys' Rules of Professional Conduct, Rules 19-300.1 to 19-308.5), with comments | https://govt.westlaw.com/mdc/Browse/Home/Maryland/MarylandCodeCourtRules (browse to Title 19, Chapter 300), or the rules page at https://www.mdcourts.gov/rules | Both hosts return 403 to scripts |
| Title 19, Chapter 700 (Discipline, Inactive Status, Resignation) and Chapter 400 (Attorney Trust Accounts) | same | same |
| Title 19, Chapters 100 and 200 (State Board of Law Examiners and Character Committees; Admission to the Bar) | same | same |

The title and chapter names in this table are from general knowledge and were **not** confirmed at the source. Save each chapter as a complete web page or PDF into a scratch folder, then write `tools/build_md.py` following `tools/README.md`. Preserve the citation form the official text prints (the stub records it as Md. Rule 19-301.1 style).

**Second connector attempt (2026-12-09), still not built:** four more Descrybe searches for Maryland found no Title 19 rule: (1) "Md. Rule 19-301.7" (court rules); (2) "Maryland Attorneys' Rules of Professional Conduct Rule 19-301.7 Conflict of Interest General Rule ..." (all types); (3) "Maryland Rules Title 19 Attorneys Chapter 300 Rule 19-301.6 confidentiality of information ..." (court rules); (4) "Md. Rule 19-308.4 Misconduct ..." (court rules). The connector's Maryland court-rule collection, as returned, is made of documents posted on mdcourts.gov (circuit and District Court case-management plans, administrative orders, standards of conduct for mediators and other dispute-resolution practitioners); the all-types search added only agency regulations and Code sections. The Maryland Rules themselves, which are published on the Westlaw-hosted site, did not appear in any result (they are only cited inside those documents, for example Rule 19-722 in an administrative order), so the rule set is treated as not held.

## Update (2026-12-10): Judiciary site read in a browser; no complete current copy there; not built

The Maryland Judiciary's own site was read page by page in a browser on 2026-12-10 (no scripted requests). Result: the Judiciary does not publish the current text of the Maryland Rules, Title 19, on its own site. It sends readers to the Westlaw-hosted copy (`govt.westlaw.com`), which this project does not open or copy because that host's terms prohibit this use. This folder therefore remains a stub.

**Robots and terms (mdcourts.gov).** `https://www.mdcourts.gov/robots.txt` was read in full: for all agents it disallows only `/core/`, `/profiles/`, README files, `/admin/`, `/comment/reply/`, `/filter/tips`, `/node/add/`, `/search/`, `/search?`, `/user/register`, `/user/password`, `/user/login`, `/user/logout` and `/media/oembed` (and the same under `/index.php/`); it names no AI agent and sets no crawl delay. `https://www.mdcourts.gov/reference/termsdisclaimer` ("Terms of Use/Disclaimer") holds a privacy statement and a disclaimer (information "is believed to be accurate but is not guaranteed"); it says nothing about copyright, reuse or automated access. Pages first show an automatic "Verifying the device..." screen that clears by itself in a browser; nothing was clicked or entered. `https://www.courts.state.md.us/robots.txt` serves a robots file that begins with the same text; no other page was opened on that name.

**What the Judiciary's site does publish (confirmed at the source):**

| Page | What is there |
|---|---|
| `https://www.mdcourts.gov/rules` (Standing Committee on Rules of Practice and Procedure) | Committee description only. It states: "The Maryland Rules are available through Westlaw. Please note that the Maryland Judiciary neither administers the website nor assumes any responsibility for the accuracy of the information provided outside of its own site." |
| `https://www.mdcourts.gov/rules/ruleschanges` | Rules Committee reports (213th to 230th on the first of several list pages, plus an older archive) and the Supreme Court's Rules Orders and errata, as PDFs. These carry proposed and adopted amendments to particular rules, not a compiled current rule set. None was opened in this build. Open items seen: a Notice of Proposed Amendment to Rule 19-220 (11/20/2026) and the 229th and 230th Reports, all set for the Court's open meeting of 01/05/2027. |
| `https://www.mdcourts.gov/attygrievance/rules` (Attorney Grievance Commission) | A table of contents only, "for informational purposes", for Chapter 300 (Rule 19-300.1 Preamble, Rule 19-301.0 to Rule 19-308.5, Appendices 19-B, 19-C, 19-D) and Chapter 400 (Rules 19-401 to 19-413). Every entry links to `govt.westlaw.com`. No rule text. The page says the revised rules were effective July 1, 2016. |
| `https://www.mdcourts.gov/attygrievance` | A notice linking one PDF, "Changes to Maryland Rule 19-301.15" (`/sites/default/files/import/attygrievance/pdfs/rule19_301_15changes.pdf`): one rule only; not opened. |
| `https://www.mdcourts.gov/ble/baradmissionrules` (State Board of Law Examiners) | States that the Board and bar admission are governed by Title 19, Chapters 100 and 200, and links to the Westlaw-hosted copy for them. Hosts the Board's own "Rules of the Board" (`/sites/default/files/import/ble/pdfs/rulesoftheboard.pdf`), an amended Board Rule 1 and a repeal of former Board Rule 8 (notices dated September 11, 2026). Also hosts a historical file, `/sites/default/files/rules/supporting/178title19chapters100x300.pdf`, described on the page as the 178th Rules Committee Report, Part III, enacted by the Court's Rules Order of June 6, 2016, kept for applicants who passed an exam given before March 1, 2019. None of these files was opened. |

**Confirmed names (from the Attorney Grievance Commission page):** Title 19 "Attorneys": Chapter 100 State Board of Law Examiners and Character Committees; Chapter 200 Admission to the Bar; Chapter 300 Maryland Attorneys' Rules of Professional Conduct; Chapter 400 Attorney Trust Accounts; Chapter 500 Pro Bono Legal Services; Chapter 600 Client Protection Fund; Chapter 700 Discipline, Inactive Status, Resignation. The page prints rule numbers with the federal-style number in parentheses, for example "Rule 19-301.7. Conflict of Interest-General Rule (1.7)" (the page uses en and em dashes).

**What the Judiciary's site does not publish:** the current compiled text of Chapter 300 (with comments), Chapter 400, Chapter 700, or Chapters 100 and 200. `https://www.mdcourts.gov/lawyers/attygrievance` returns "Page not found"; the Commission's page is `https://www.mdcourts.gov/attygrievance`.

**Why nothing was built.** The only whole-chapter file on the Judiciary's site is the 2016 committee report, which is a historical document kept for a closed class of applicants; the Rules Orders since then are amendment fragments. Presenting either as the current rule set would be wrong, and a skill without the current conduct rules is not useful. The Rules of the Board alone (a state-agency text that could be bundled) do not make a skill.

**What would allow a build:** permission from Thomson Reuters or the Judiciary to use the Westlaw-hosted text; or a current compiled copy from another official Maryland source (not looked for in this build: the Maryland Register and the State Law Library's site); or user-supplied copies of the chapters. If a build is later made from the 2016 file plus every later Rules Order touching Title 19, each order must be read and applied in sequence and the result labelled as a reconstruction, not an official compilation.

**Opinions.** Unchanged from the 2026-12-09 update: the Maryland State Bar Association is a voluntary bar and its terms restrict reuse; its opinions were not taken. The Judiciary's site also lists a Judicial Ethics Committee (`https://www.mdcourts.gov/ethics`), which concerns judges; it was not opened.

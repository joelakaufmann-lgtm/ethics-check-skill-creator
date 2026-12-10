# ethics-check-hi — Hawaii

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Hawaii Rules of Professional Conduct |
| Court site (rules, admission and discipline rules) | https://www.courts.state.hi.us/ (responded 2026-12-09) |
| Regulator or bar site | https://dbhawaii.org/ (responded 2026-12-09) |
| Ethics opinions | Disciplinary Board of the Hawaii Supreme Court / Office of Disciplinary Counsel (formal opinions) |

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

## Update (2026-12-09 build attempt)

Not built: the conduct rules could not be taken from a source that permits scripted download. The build scripts are written and tested, so a browser save of three PDFs finishes the job.

What was found:

1. **Official rules.** The Hawaiʻi State Judiciary lists the court rules at `https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt` (page "Last Updated: October 12, 2026"). Relevant rows and the effective dates shown there: "Exhibit A: Hawaiʻi Rules of Professional Conduct" 01/01/2026; "Rules of the Supreme Court" 07/01/2026, with a separate order amending Rule 15 (judicial financial disclosure) effective 07/23/2026; "Exhibit A-2: Rules of the Disciplinary Board of the Hawaiʻi Supreme Court" 10/23/2025; "Hawaiʻi Board of Bar Examiners Rules of Procedure" 07/01/2026; "Rules Governing Trust Accounting" 01/01/2014. The page offers each set as htm and pdf; for the conduct rules the htm copy was older than the pdf (it lacks pages marked "Release: 12/25"), so use the pdf.
2. **Terms.** The Judiciary site's robots file allows general access, but its footer "Terms of Use" link (`https://portal.ehawaii.gov/page/terms-of-use/`, State of Hawaiʻi) says the user agrees "not to access, or attempt to access ... any of the Services through any automated means (including, but not limited to, use of scripts, web crawlers or screen scrapers)". The rule PDFs had already been downloaded by script when the terms were read. Because of that term, nothing from those downloads was put in this repository; they were used only to test the build scripts in a scratch folder.
3. **No other usable official copy.** The Disciplinary Board's site (`https://dbhawaii.org/resources/`) links to the Judiciary's copies of the conduct rules and the Disciplinary Board rules. It hosts its own PDF of the Rules of the Supreme Court (`https://dbhawaii.org/wp-content/uploads/RSCH-SCRU-11-0000068.pdf`, file dated 2024-2025), but that file's text layer does not extract as readable text.
4. **Research connector (Descrybe).** Eight attempts over about thirty minutes to search its Hawaii court-rule collection were refused with a rate limit (HTTP 429); other builds were sharing the connector. Whether it holds the Hawaiʻi Rules of Professional Conduct is therefore not known.
5. **Formal opinions.** The Disciplinary Board of the Hawaiʻi Supreme Court lists its formal opinions in effect at `https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/` : 22 list entries, of which three are marked deleted (Nos. 35, 39, 49) and 19 link a PDF (one PDF covers Nos. 18 and 22). The page says formal opinions "are binding on all members of the bar". That site's robots file sets only a 20-second crawl delay; its "Disclaimer" page does not restrict reuse; its footer reads "ALL RIGHTS RESERVED". The 19 PDFs were downloaded with a 20-second pause. Twelve have a text layer; seven (Nos. 31, 32, 36, 40, 44, 47, 48) are scanned images with no text layer. The opinions were not put in the repository because a stub folder may hold only this file.

To finish (about ten minutes of hand work):

1. In a browser, save from the Judiciary's rules page the three PDFs "Exhibit A: Hawaiʻi Rules of Professional Conduct" (`hrpcond_ada.pdf`), "Rules of the Supreme Court" (`rsch_ada.pdf`) and "Exhibit A-2: Rules of the Disciplinary Board" (`rdb_ada.pdf`) into one folder.
2. Run `python3 -I tools/build_hi.py <folder> example-skills/ethics-check-hi/references <date saved>`. It writes `rpc.md` (57 rules matched to the table of contents in testing), `admission-discipline.md` (Rules of the Supreme Court except Rule 2) and `disciplinary-procedure.md` (Rule 2 plus the 33 Disciplinary Board rules), and checks rule headings against each table of contents. In testing, a word-for-word comparison with the PDFs differed only in running headers, page marks and line-end hyphens.
3. Save `https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/` as `db_fo.html` and the PDFs it links into `<folder>/fo/`, then run `python3 -I tools/build_hi_opinions.py <folder> example-skills/ethics-check-hi/references`. The seven image-only opinions are listed in the index as not on file; they would need to be typed or read by character recognition and proofread.
4. Write `tools/jurisdictions/hi.py`, the three documents every built skill carries, and delete this file.

The conduct-rules PDF prints the ʻokina as "#" in its text layer ("Hawai#i"); the script restores it. Several rule headings are letter-spaced in the source ("S P E C I A L CONFLICTS ...") and are left as extracted.

## Update (2026-12-10): research connector does not hold the conduct rules

Two searches of the Descrybe research connector (court rules, Hawaii), one by subject ("Hawaii Rules of Professional Conduct Rule 1.6 confidentiality of information") and one by citation ("Haw. R. Prof. Conduct 1.15"), returned only the Hawaiʻi Rules of Civil Procedure, Rules of Appellate Procedure and Intermediate Court of Appeals rules. Those rules cite the Hawaiʻi Rules of Professional Conduct (for example HRCP 11.1 and 25.1), but no record of the conduct rules themselves came back, so the rule set is treated as not held. This folder stays a stub until the three PDFs named above are saved by hand; `tools/build_hi.py` and `tools/build_hi_opinions.py` are ready for them.

# ethics-check-ok — Oklahoma

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Oklahoma Rules of Professional Conduct (5 O.S. ch. 1, app. 3-A) |
| Court site (rules, admission and discipline rules) | https://www.oscn.net/ (responded 2026-12-09) |
| Regulator or bar site | https://www.okbar.org/ (responded 2026-12-09) |
| Ethics opinions | Oklahoma Bar Association (ethics opinions; Legal Ethics Advisory Panel) |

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

Not built. No rule text was obtained. What was tried:

- **Rules.** The Oklahoma State Courts Network index for Title 5 (https://www.oscn.net/applications/oscn/Index.asp?ftdb=STOKST05&level=1) responded and lists the Title 5 appendices as one document per section (addresses of the form `DeliverDocument.asp?CiteID=<number>`). The Oklahoma Bar Association's Ethics Counsel page (https://www.okbar.org/ethics-counsel/) links to that same index for the rules. But the OSCN robots file (https://www.oscn.net/robots.txt) reads `User-agent: *` / `Disallow: /` (only `/rss/` and `/recaptcha/` are allowed), so no scripted download of the rule documents was made. Only the index page was fetched, before the robots file was read.
- **Legislature.** The Oklahoma Legislature's Title 5 file (https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os5.pdf, 14 pages) holds the statutes only, not the appendices with the court rules. That site's robots file also has `Disallow: /` for all agents.
- **Research connector.** One search of the Descrybe connector (court rules, Oklahoma) for the Rules of Professional Conduct returned only Court of Criminal Appeals rules and Oklahoma Supreme Court Rules; no Rules of Professional Conduct document was returned. Treated as not held.
- **Ethics opinions.** The OBA publishes ethics opinions at https://www.okbar.org/ethics-opinions/ and https://www.okbar.org/ethics-opinions-post-1979/ . The OBA terms of use (https://www.okbar.org/terms-of-use/) were downloaded but not analysed, because there were no rules to build on. Read them before bundling anything.

**Needed:** browser saves from OSCN of Title 5, Chapter 1, Appendix 3-A (Rules of Professional Conduct), Appendix 1-A (the discipline rules; confirm the title at the source) and the admission rules appendix, or the site operator's permission for a scripted download.

- **Second connector attempt (2026-12-09), still not built.** Three more Descrybe searches found no text of the Oklahoma Rules of Professional Conduct: (1) "Oklahoma Rules of Professional Conduct 5 O.S. ch. 1, app. 3-A, Rule 1.7 Conflict of Interest: Current Clients" (all types); (2) "Okla. Stat. tit. 5, ch. 1, app. 3-A, Rule 1.6 Confidentiality of Information ..." (court rules); (3) "Okla. Stat. tit. 5 Appendix 3-A Oklahoma Rules of Professional Conduct lawyer misconduct safekeeping property client trust account" (statutes). Court-rule results were only Oklahoma Supreme Court Rules (source address on govt.westlaw.com/okjc) and Court of Criminal Appeals rules (okcca.net); statute results for Title 5 were sections 2, 3 and 4 from the Legislature's os5.pdf, which does not carry the appendices; the rest were Administrative Code sections for other professions. No Title 5 appendix document came back in four searches in total, so the rule set is treated as not held.

# ethics-check-nh — New Hampshire

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | New Hampshire Rules of Professional Conduct |
| Court site (rules, admission and discipline rules) | https://www.courts.nh.gov/ (site refused an automated check on 2026-12-09; confirm by hand) |
| Regulator or bar site | https://www.nhbar.org/ (responded 2026-12-09) |
| Ethics opinions | New Hampshire Bar Association Ethics Committee |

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

Not built. What was tried, in order:

1. **Court site.** `https://www.courts.nh.gov/robots.txt` returned HTTP 403 ("Access Denied") to a scripted request with a generic client name. Nothing further was requested from that site.
2. **Research connector (Descrybe).** Three searches of its New Hampshire court-rule collection (for Rule 1.1 competence, Rule 1.6 confidentiality and Rule 1.15 safekeeping property of the Rules of Professional Conduct) returned no document from the Rules of Professional Conduct. The connector does hold other New Hampshire court rules, with source addresses on `www.courts.nh.gov`: Supreme Court Rule 37 (Attorney Discipline System), Rule 42D (foreign legal consultants), Rules 50 and 50-A (trust accounts and certification), Rule 58.8, the Code of Judicial Conduct, and trial-court rules. Those were seen in search results only; none was copied. Because the conduct rules could not be obtained, no reference file was written.
3. **New Hampshire Bar Association site.** `https://www.nhbar.org/robots.txt` allows general access. Only the page sitemap was read; it lists `https://www.nhbar.org/resources/professionalism-and-ethics/` and `https://www.nhbar.org/resources/ethics/obtain-answers/`. No rule text, Ethics Committee Comment or opinion was fetched, and the bar's terms of use were not located, so nothing bar-authored was bundled.

What a build needs from a person with a browser:

- The current New Hampshire Rules of Professional Conduct saved from the court's site (`https://www.courts.nh.gov/`, court rules section; the exact page address could not be confirmed because the site refused the request). Note on saving whether the court's own page prints the "Ethics Committee Comments" written by the New Hampshire Bar Association; if it does, read the bar's terms before bundling those comments.
- Supreme Court Rules 37 and 37A (discipline), 42 and related admission rules, 50 and 50-A (trust accounts), saved from `https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire` (address as given by the research connector; not opened in this build).
- The New Hampshire Bar Association Ethics Committee opinions are bar-authored; read the bar's terms of use before deciding between bundling and a pointer file.

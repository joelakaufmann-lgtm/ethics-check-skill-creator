# ethics-check-ms — Mississippi

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Mississippi Rules of Professional Conduct |
| Court site (rules, admission and discipline rules) | https://courts.ms.gov/ (site refused an automated check on 2026-12-09; confirm by hand) |
| Regulator or bar site | https://www.msbar.org/ (responded 2026-12-09) |
| Ethics opinions | The Mississippi Bar (ethics opinions) |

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

No skill was built. What was tried:

- **courts.ms.gov** answered the request for `robots.txt` with HTTP 403 and a browser-challenge page. Nothing else was requested from it.
- **msbar.org** `robots.txt` allows unnamed clients but disallows a list of named AI agents (among them ClaudeBot, anthropic-ai and Claude-Web) and carries content signals (`search=yes, ai-train=no`). The build was run by such an agent, so nothing further was fetched from the site and its terms of use were not read.
- **Research connector (Descrybe).** Three `court_rule` searches for Mississippi, using the conduct rules' name and distinctive rule language, returned only the Mississippi Rules of Appellate Procedure and Rules of Civil Procedure. The connector does not appear to hold the Mississippi Rules of Professional Conduct, so no text was taken from it.

Needed to build: a browser save of the current Mississippi Rules of Professional Conduct from the Mississippi Judiciary site (the connector's records for other rule sets give addresses under `https://courts.ms.gov/research/rules/msrulesofcourt/`; the exact file name for the conduct rules was not confirmed), and likewise the discipline rules and the "Rules Governing Admission to the Mississippi Bar" (that name appears in the text of M.R.A.P. 46 as returned by the connector; the discipline rules' exact title was not confirmed).

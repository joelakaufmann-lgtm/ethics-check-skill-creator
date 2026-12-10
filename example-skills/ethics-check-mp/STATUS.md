# ethics-check-mp — Northern Mariana Islands

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Rules of professional conduct as adopted by the Supreme Court of the Commonwealth of the Northern Mariana Islands (confirm the adopting rule and whether the ABA Model Rules are incorporated by reference) |
| Court site (rules, admission and discipline rules) | https://www.cnmilaw.org/ (responded 2026-12-09) |
| Regulator or bar site | https://www.cnmibar.net/ (responded 2026-12-09) |
| Ethics opinions | CNMI Bar Association; CNMI Supreme Court |

## Known quirks to check

- Small body of local authority; expect heavy reliance on the adopted model text.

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

No rule text was collected, so nothing is bundled.

What was tried, in order:

1. https://www.cnmilaw.org/ now redirects to https://cnmilaw.gov/ (CNMI Law Revision Commission), whose home page lists "Court Rules" at https://cnmilaw.gov/court-rules .
2. The robots file of cnmilaw.gov was read in full. It states that, as a condition of accessing the site, visitors agree to its content signals, which are `search=yes, ai-train=no, use=reference` for all agents; it gives no `ai-input` signal; and it disallows the whole site to a list of named AI agents that includes `ClaudeBot`, `anthropic-ai` and `Claude-Web`. General agents are otherwise allowed. Because this build is run by an AI agent and would copy full rule text into an AI skill, the builder treated the site as closed to it and fetched nothing beyond the home page and the robots file. A person may reach a different view after reading the file.
3. The Judiciary's own site, https://www.nmijudiciary.gov/ (robots file allows general access), was read: its "Court Rules" page and "Rules of Admission" page hold no rule text in the page source and link to cnmilaw.gov for court rules. Its site map lists no page for attorney discipline or professional conduct.
4. The Descrybe research connector was asked for Northern Mariana Islands court rules and answered that the jurisdiction is not supported.
5. https://www.cnmibar.net/ was not read.

Not confirmed in this build: which rule of the Commonwealth Supreme Court governs lawyer conduct, and whether it adopts the ABA Model Rules by reference.

Needed to build: a person saves from https://cnmilaw.gov/court-rules (in a browser, after reading the site's conditions) the Commonwealth's rules on attorney discipline and procedure, the rule that sets the standard of professional conduct, and the rules of admission. If the conduct standard is the ABA Model Rules by reference, the skill will be Partial and will bundle only the adopting rule.

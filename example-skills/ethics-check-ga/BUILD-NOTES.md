# ethics-check-ga — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ga.py`, `tools/jurisdictions/ga.py`). **Status: Partial.** Conduct rules, discipline rules and the other State Bar rules are on file in full. No Formal Advisory Opinion text; no Supreme Court admission rules.

## Sources

Everything comes from one saved copy of the State Bar of Georgia's online Handbook, https://www.gabar.org/handbook/, retrieved 2026-12-09 with `curl`. The page carries the whole Handbook (745 entries) as one data block. The address in the stub, https://www.gabar.org/barrules/handbook.cfm, returns "not found"; the Handbook is now at the address above (also reached from https://www.gabar.org/general-counsel/georgia-rules-of-professional-conduct).

| Reference file | Handbook section | Contents |
|---|---|---|
| `references/rpc.md` | Part IV, Chapter 1: Rules 4-101, 4-102, Contents, Preamble, Scope, Rules 1.0 to 9.5 | 65 numbered rule headings with comments (2.2 reserved; 7.4 and 7.5 reserved with no text) |
| `references/disciplinary-procedure.md` | Part IV: Rules 4-103 to 4-111; Chapter 2 (Rules 4-201 to 4-228); Chapter 3 (reserved); Chapter 4 (Rules 4-401 to 4-404) | 65 rule headings, some reserved |
| `references/admission-discipline.md` | Parts I, II, III (reserved), V, VI, VII, VIII, IX, X, XI, XII, XIII (reserved), XIV (rules only), XV, XVI | 179 headings |
| `references/opinions-index.md` | "Formal Advisory Opinions" list | 90 titles, numbers only |
| `references/opinions-full.md` | none | Status note |

The Handbook page prints no edition or "current through" date. Rule 5-101 (on file) says the Supreme Court of Georgia may amend the Rules of the State Bar on motion of the State Bar. The State Bar's home page on the retrieval date linked news items headed "Supreme Court of Georgia Approves Amendments to the Rules and Regulations of the State Bar of Georgia" dated 2025-11-20 and 2026-08-03, and a "Notice of Motion to Amend" dated 2026-11-19. Whether the Handbook text reflects those orders was not checked.

## Method, and one thing to know about paragraph labels

Each entry's HTML body was converted to plain text by `tools/build_ga.py`. Words are unchanged. A check run during the build compared, for all 745 entries, the character sequence of the tag-stripped source with the converted text less the drawn labels: the only differences were labels (in 8 entries the check also tripped on labels that the source does type; those were read and are intact).

**Paragraph labels are drawn, not copied.** In most rules the source does not type "(a)", "(1)", "(i)". It marks paragraphs as nested ordered lists, and the State Bar's stylesheet (`/ResourcePackages/GABar/modules/bar-rules/dist/assets/index.css`) draws the label from the nesting depth: lower-case letter, then number, then lower-case roman, then capital letter, each in parentheses. The build does the same. The result matches the rules' own cross-references wherever checked (for example Rule 1.6 refers to "paragraph (b) (1) (i)", and Rule 1.0 runs from drawn "(a)" to "(z)" and then continues with typed "(aa)"). Two cautions:

1. In five entries the list markup itself asks for a different style at the second level (roman instead of a number): Rule 3.5 (c); Rule 3.6 (a list inside the Comment); Rule 4-201.1; Rule 1-203; Rule 7-302. The build follows the stylesheet there, so Rule 3.5 shows (c) (1) to (3). The State Bar's page was not viewed in a browser, so what a reader sees there was not confirmed.
2. Rule 1.15(II) and Rule 3.6 each contain more than one separate top-level list; each list starts again at "(a)".

## Rights check (2026-12-09)

- Robots file (https://www.gabar.org/robots.txt): crawl delay of 2 seconds; only `/mxt/Authservice/` disallowed. The first three probe requests were made half a second apart, before the robots file had been read; later requests were spaced 2 seconds apart. The Handbook page was fetched twice (two addresses that serve the same page).
- Terms of Use (https://www.gabar.org/terms-of-use): the site is "owned and administered by the State Bar of Georgia". Section II.D grants "a limited license to access and make personal use of the Website" and says "Other than page caching, you are not authorized to download or modify the Website or any portion of it, except with express written consent of the State Bar." The license excludes "any derivative use of this site or its contents" and "any use of data mining, robots, spiders, crawlers, or similar data gathering and extraction tools." Section II.E.2 says links to pages other than the home page are not permitted without written authorization.
- Treatment. The Rules of the State Bar of Georgia are court-adopted rules (Rule 1-101: created "Pursuant to the authority of this court"; Rule 5-101: amended by the Supreme Court of Georgia), and this library bundles court-adopted rules. They are bundled here. **The maintainer should decide whether the Terms of Use change that**, since the only copy found is on the State Bar's site and it was taken with a scripted download. No Supreme Court of Georgia publication of the bar rules was found on https://www.gasupreme.gov/rules/.
- Formal Advisory Opinions are bar-published text on the same site, so under the Terms of Use they are **not bundled**; only their numbers are listed. Rule 4-403 (e) says an opinion the Supreme Court approves or modifies is published in the official Georgia Reports, and Rule 14-1.2 calls the State Bar "an official arm of the Court". A later build could take the Court-approved opinions from the Court's own reports, or ask the State Bar for permission.
- Left out as bar-authored: Internal Rules of the State Disciplinary Board, of the State Disciplinary Review Board and of the Formal Advisory Opinion Board; Rules of the Clerk of the State Disciplinary Boards; Bylaws; Standing Policies; division bylaws; the Topical Index and Rules Index to the opinions; Unlicensed Practice of Law Advisory Opinions.
- Part VIII (CLE) entries include "CCLC Regulations" printed under the rules they implement; they are kept because they sit inside the rule entries.

## Known gaps and cautions

1. **No opinion text.** `opinions-index.md` does not say which opinions the Supreme Court approved, or which are withdrawn.
2. **No admission rules.** Rule 2-101 points to the Rules Governing Admission to the Practice of Law adopted by the Supreme Court of Georgia. https://www.gabaradmissions.org/ returned an almost empty page to a scripted request; the rules were not located.
3. **No edition date** on the source (see above).
4. The Handbook's stand-alone "Contents" entry does not list Rule 2.4 and calls Rule 1.14 "Client under a Disability"; the rule text for 2.4 is present and Rule 1.14 is headed "Client With Diminished Capacity". The table of contents inside Rule 4-102 (d) is separate.
5. Rule headings are in the capitalization and punctuation the source uses ("RULE 1.4. COMMUNICATION.", "RULE 9.4: JURISDICTION AND RECIPROCAL DISCIPLINE").
6. Earlier versions of rules that the page carries as "Revisions" were not used.
7. Uniform court rules on pro hac vice admission, Georgia statutes and case law are not on file.

## Verification

- 64 rule numbers in the source's Contents entry were each matched to a heading; the one heading not in that list is Rule 2.4.
- Word-preservation check over all entries (see Method).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: viewing the Handbook in a browser to confirm drawn labels; comparison against Supreme Court of Georgia orders.

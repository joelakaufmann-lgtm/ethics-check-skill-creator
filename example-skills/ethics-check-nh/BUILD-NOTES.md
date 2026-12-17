# ethics-check-nh — Build Notes

Built 2026-12-10 with `ethics-check-skill-creator` (`tools/build_nh.py`, `tools/jurisdictions/nh.py`). **Status: Partial.** On file: the text of the Rules of Professional Conduct with the court's own comments, and Supreme Court Rules 50 and 50-A. Not on file: bar-authored and ABA comments, and all ethics opinions. Eight discipline and admission provisions are available as unconfirmed Descrybe copies.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | New Hampshire Judicial Branch, "New Hampshire Rules of Professional Conduct", https://www.courts.nh.gov/new-hampshire-rules-professional-conduct | Statement of Purpose and 62 rules (Rule 1.0 to Rule 8.5), rule text and court comments; 102,460 characters copied. No edition date is printed on the page |
| `references/admission-discipline.md` | "Rules of The Supreme Court of the State of New Hampshire", https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire | Rule 50, Rule 50-A and the repealed appendix heading; 19,778 characters copied. No edition date is printed. Also a list of related rules |
| `references/disciplinary-procedure.md` | source guide | Unconfirmed Rules 37 and 37A in the supplement |
| `references/opinions-index.md`, `opinions-full.md` | pointer files | no opinions |

## Method (browser, 2026-12-10)

The court's site refused scripted requests on 2026-12-09, so the pages were read in a Chrome tab. Each of the two pages delivers its whole rule book in one HTML document and pages through it on the client side. In the tab, the page's own HTML was parsed, each rule block's text was taken with `innerText`, and spacing was normalized in the tab before hashing (non-breaking spaces to spaces, runs of spaces and tabs collapsed, lines trimmed, empty lines dropped; the same cleanup `tools/common.py` applies to HTML). For the conduct rules, each block was cut at the first paragraph headed "Ethics Committee Comment" or an ABA comment heading.

The browser tool returns at most about 1,000 characters per call, so the text was read out in chunks of at most 900 characters (115 chunks for the conduct rules, 23 for Rules 50 and 50-A), not the 12,000-character slices first planned. Each chunk carried the first 8 hex digits of its SHA-256; non-ASCII characters were sent as `\uXXXX` escapes, and from chunk 51 on `=` and `@` were escaped too. The tool's output filter withheld nine of the conduct-rule chunks on first read; three came through once `=` and `@` were escaped, and six were re-read in smaller pieces and reassembled. Every chunk was written to the scratch folder and its hash checked; the joined text was then checked against the whole-text SHA-256 computed in the tab. All checks passed:

- Conduct rules: 102,460 characters, SHA-256 `d50062e254254d679063a7775c1de32a29729c72efc2c78fa70bedd0357e15d0`.
- Rules 50 and 50-A: 19,778 characters, SHA-256 `7bc005d82c63a08fb9b89f04331b1fecfa57c9f2dc52e82bcd3113632ea59110`.

`tools/build_nh.py` repeats these checks each time it runs. The `@@PAGE`/`@@END` and `##PAGE`/`##END` lines in the scratch text were added in the tab as page separators and are not source text.

## Rights check (2026-12-10)

- `https://www.courts.nh.gov/robots.txt` was read in full: for all agents it disallows `/core/`, `/profiles/`, `/admin/`, `/search/`, `/user/` sign-in paths, `/node/add/`, `/comment/reply/`, `/filter/tips`, `/media/oembed` and README files. Rule pages are not disallowed, and no agent is barred by name.
- The court site has no terms-of-use or copyright page. Its footer links only to the State's Privacy Policy at `https://www.nh.gov/policies/privacy-policy` (`https://www.nh.gov/robots.txt` read in full; same rules as the court's). That policy covers personal information and carries a warranty disclaimer; it does not restrict reuse or automated reading. The State's policies menu lists only Privacy, Accessibility and Language Translation.
- The court's "Court Rules" page (`https://www.courts.nh.gov/resources/court-rules`) says: "This is not an official publication of the court rules. Although efforts have been made to ensure accuracy, errors may appear in the rules on this website".
- **Ethics Committee Comments.** The court's page prints them after most rules. The Statement of Purpose says they "are provided by the Ethics Committee of the New Hampshire Bar Association". The bar's "Notice About Ethics Materials" (`https://www.nhbar.org/a-note-about-ethics-materials/`) says "The New Hampshire Supreme Court has not adopted the ABA Model Code Comments or the New Hampshire Comments". `https://www.nhbar.org/robots.txt` was read in full (it disallows only WordPress system folders). The bar's pages carry "© New Hampshire Bar Association" and no terms-of-use page was found. Reuse rights are therefore unclear, and the Ethics Committee Comments were **left out**. One of them (Rule 3.6) sits inside the rule block on the court's page; it reached the scratch text and `tools/build_nh.py` removes it.
- **ABA comments.** Written by the American Bar Association, not adopted by the court. Left out. The ABA's terms were not read.
- **Ethics opinions.** Bar-authored; pointer file only, for the same reason.

## Known gaps and cautions

1. **Unconfirmed.** Verify Rules 37, 37A, 42 and 42A through 42E with the court. See the supplement below.
2. **No comments other than the court's own.** The Ethics Committee Comments explain where New Hampshire departs from the Model Rules; read them on the court's page.
3. **No Bar opinion texts.** The December 16 locator list identifies candidate URLs only. They are at https://www.nhbar.org/ethics-opinions2/ .
4. **No edition date.** Neither court page prints one. Amendment orders were not checked.
5. The court's page is, by its own statement, not the official publication.
6. Rule 1.2(g)(1) on the page refers to "The form set forth in section (g) of this Rule" while the form is printed under paragraph (h); Rules 1.16(e) and 4.2 refer to "Rule 1.2(f)(1)". The text is reproduced as the page prints it.
7. Line layout inside the two forms (Rule 1.2 and Rule 1.19) follows the page's text order; the page's column layout is not kept.

## Verification

- 63 blocks on the conduct-rules page (Statement of Purpose and 62 rules); every rule heading from Rule 1.0 to Rule 8.5 is present. One further block on the page has no heading or content and was skipped.
- Chunk hashes and whole-text hashes passed, as above.
- No line "Ethics Committee Comment" and no ABA comment heading remains in `rpc.md` (the build asserts the first).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against Supreme Court rule orders or the printed rules; no systematic opinion status review.

## Court rule supplement · December 16, 2026

The [eight rule extracts](references/court-rules.md) add Supreme Court Rules 37, 37A and 42 through 42E. The court site refused a Chrome request (HTTP 403). The [discipline office](https://www.nhattyreg.org/) links to the same discipline locators. These are unconfirmed Descrybe copies of court rules, treated as judicial enactments with no permission inferred for private commentary. Verify every applicable version, amendment and deadline separately.

Run `python3 -I tools/build_east33.py nh CAPTURES STAGE` on document-order JSONs named nh37.json through nh42E.json using the same fields as the New Jersey supplement. The builder checks citation, rule headings, locator, passage count and rejoined lengths within one character. This technical comparison does not establish currency or completeness.

## December 16, 2026 source check

[NHBA advisory opinion 2012-13/04 on cloud computing](https://www.nhbar.org/ethics/opinion-2012-13-04/) — This advisory opinion addresses safeguarding client information when a lawyer uses cloud services. Check the provider’s access, retention and deletion terms against current Rules 1.6 and 5.3. Consult the Bar’s text directly and check later guidance before relying on this older opinion.

## Opinion reuse review

[NHBA Ethics Committee notice on opinions and articles](https://www.nhbar.org/a-note-about-ethics-materials/) — Distinguish the Bar’s responses to specific inquiries from practical ethics articles and from the court’s disciplinary committee. Before using an older opinion, verify the rule version and later amendments. No general right to redistribute committee material was confirmed, and key court rules are also missing.

## Authority and scope review

[New Hampshire Bar Opinion 2005-06/04](https://www.nhbar.org/ethics/opinion-2005-06-04/) — For a town manager also serving as counsel, check whether the lawyer would review their own conduct or contract. Compare Rules 1.7 and 2.1 with office incompatibility law. The Bar text remains external. Check the eight unconfirmed discipline and admission texts against court publications.

## December 16, 2026 · Additional sources and reuse

The [Bar post sitemap](https://www.nhbar.org/post-sitemap.xml), listed in the [access file](https://www.nhbar.org/robots.txt), supplied 163 matching path occurrences including one exact repeat. The [offline builder](../../tools/build_east26.py) generated [162 candidate links](references/opinion-locators.md) grouped under 159 number strings. They are leads only. Check the printed number, revision and status of each original. Three groups point to more than one path and several older paths contain only a number. No summaries or Bar texts were copied. No general reproduction permission was verified.

## Advisory opinion review

[NHBA Opinion 2022-23/02](https://www.nhbar.org/2022-23-02-public-prosecutors-and-referral-fees/) — For a prosecutor offered referral fees, verify the role, source of the referral and applicable fee and conflict rules. The 162 candidate links come from the public sitemap. Three number strings have multiple paths. Read each original before citing. No Bar text is included.

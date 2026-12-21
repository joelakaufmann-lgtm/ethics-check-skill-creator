# ethics-check-nh — Build Notes

Built 2026-12-10 with `ethics-check-skill-creator` (`tools/build_nh.py`, `tools/jurisdictions/nh.py`). **Status: Complete by category.** On file: the text of the Rules of Professional Conduct with the court's own comments, and Supreme Court Rules 50 and 50-A. The 1913 judicial ethics letter and 1985 court order are historical. Bar-authored and ABA comments and all bar ethics opinions remain external. Eight discipline and admission provisions are available as unconfirmed Descrybe copies.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | New Hampshire Judicial Branch, "New Hampshire Rules of Professional Conduct", https://www.courts.nh.gov/new-hampshire-rules-professional-conduct | Statement of Purpose and 62 rules (Rule 1.0 to Rule 8.5), rule text and court comments; 102,460 characters copied. No edition date is printed on the page |
| `references/admission-discipline.md` | "Rules of The Supreme Court of the State of New Hampshire", https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire | Rule 50, Rule 50-A and the repealed appendix heading; 19,778 characters copied. No edition date is printed. Also a list of related rules |
| `references/disciplinary-procedure.md` | source guide | Unconfirmed Rules 37 and 37A in the supplement |
| `references/opinions-index.md` | Bar guide | external opinions |
| `references/opinions-full.md` | 1914 Attorney General report | Letter to Justice Gage |
| `references/court-review.md` | Descrybe c8089775 | 1985 judicial rulemaking |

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

The [Bar post sitemap](https://www.nhbar.org/post-sitemap.xml), listed in the [access file](https://www.nhbar.org/robots.txt), supplied 163 matching path occurrences including one exact repeat. The [offline builder](https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator/blob/a3d259b5b40f9f3e5bcd39c4bce84bd29e5247a0/tools/build_east26.py) generated [162 candidate links](references/opinion-locators.md) grouped under 159 number strings. They are leads only. Check the printed number, revision and status of each original. Three groups point to more than one path and several older paths contain only a number. No summaries or Bar texts were copied. No general reproduction permission was verified.

## Advisory opinion review

[NHBA Opinion 2022-23/02](https://www.nhbar.org/2022-23-02-public-prosecutors-and-referral-fees/) — For a prosecutor offered referral fees, verify the role, source of the referral and applicable fee and conflict rules. The 162 candidate links come from the public sitemap. Three number strings have multiple paths. Read each original before citing. No Bar text is included.

## Historical role limits · December 17, 2026

[The complete Gage letter](references/opinions-full.md) conveys the Attorney General’s views through his secretary on judicial impartiality and the line between judicial acts and prosecution. It disclaims control over procedure and discourages wider publication at that time. The State subsequently printed it in [the 1914 volume](https://archive.org/details/annualreports19142newh), pp. 259–261. Verified by reading the title page and PDF pages 341–343. Only the historical letter is transcribed, [public domain in the U.S. by expiration](https://copyright.cornell.edu/publicdomain). PDF SHA-256 `cce6dda560927cfb3842a9121fd0eed7d105fa816a64dabe1eef58a2eb6c9ae3`.

[The 1985 court order](references/court-review.md) concerns town counsel. The court’s work is reproduced under the [government edicts doctrine](https://www.supremecourt.gov/opinions/19pdf/18-1150_7m58.pdf). Descrybe research PDF `c8089775`, SHA-256 `5c179b9be6a634730ea2cc0fe002f164688d8f7760388d51818dabbf05b017fd`. Extracted with `pdftotext -layout` from the heading through the final order. Omitted generated labels, pagination and footers. Cross-checked against [the reported text](https://law.justia.com/cases/new-hampshire/supreme-court/1985/126-nh-293.html). The [Bar’s index](https://www.nhbar.org/ethics-opinions-1983-84-thru-1980/) lists 1983-84/5. The PDF says 1983-4/5. Read Part II for town counsel. Bar material remains external.

When rebuilding, preserve the manually checked advisory in place of the original builder’s placeholder and retain the court order separately. Category coverage is narrow. Confirm current judicial rules, discipline and admission procedures independently.

## Opinion source review

[New Hampshire Attorney General · Letter to Justice Gage (1913)](https://archive.org/download/annualreports19142newh/annualreports19142newh.pdf#page=341) — Historical judicial advice only. Check current judicial rules, Rule 1.12A and any prosecutorial role independently. NHBA Formal Opinion 1983-4/5 remains external. Confirm the eight discipline and admission extracts with the court.

## December 20, 2026 source review

**Publication.** [Attorney Discipline Office, 2024 report](https://www.nhattyreg.org/2024%20Annual%20Report.pdf#page=2) — The historical report describes an oath requirement under Rules 37 and 37A. The court text remained inaccessible for comparison. For a discipline inquiry open both Rule 37 and 37A in court-rules.md. Withhold a deadline until the applicable procedure, service event and amendments are confirmed. Treat the admission extracts the same way.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 319 |
| Current clients | [Rule 1.7](references/rpc.md) · line 339 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 591 |

Check the applicable edition and later amendments.

## U.S. rebuild

[General Court RSA 311](https://gc.nh.gov/rsa/html/XXX/311/311-mrg.htm) — The publication marks January 1, 2030 for repeal of § 2-a. Check later legislation, supervision and court rules. The court copies remain undated.

### December 20, 2026

- Reassembled all 115 conduct and 23 trust-account chunks from the December archive with individual and whole-text digest checks. This reproduces 62 conduct rules and Rules 50 and 50-A. The court site again returned 403. Rebuilt the eight additional court rules from connector captures. Their text remains unconfirmed.
- The official [statutory file](references/chapter-311.md) adds all 24 Chapter 311 entries and source notes. Four entries are repealed. Section 2-a separately shows repeal of paragraph II. Confirm later enactments. Check Rule 5.3 for supervision, 5.5 for authorization, and compare the statutory lien in § 13 to the handling of disputed funds under 1.15 and Rule 50. Verify restrictions before relying on statutory admission or corporate-practice language. Check duties to current clients and confidentiality under 1.7 and 1.6 independently.
- The re-fetched [NHBA sitemap](https://www.nhbar.org/post-sitemap.xml) reproduced the same 162 candidate locators. The 1913 advice and 1985 court material remain separate historical files. No new opinion text or status verification. The legislature’s statutory text and histories were treated as government edicts. Bar opinions remain external.
- Run `python3 -I tools/build_northeast_refresh.py nh INPUTS example-skills/ethics-check-nh/references --check` with Python 3.10+. Supply the two archived folders `rpc` and `r50`, eight `nhNN.json` files as named in `tools/build_east33.py`, `nhbar.xml` from the Bar sitemap and `ch311.html` from the legislature. Replace the destination and flag with a new directory to generate six files.

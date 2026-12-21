# ethics-check-ks — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_ks.py`, `tools/jurisdictions/ks.py`). **Status: Complete by category.** Conduct rules, discipline rules and admission rules are on file in full as of January 1, 2026. KBA opinions remain external and amendments after January 1, 2026 were not checked.

Two historical local-government opinions on law-firm interests. The portal dates differ from the letters.

## Sources

One source: Kansas Supreme Court, "Reports of Rules Adopted by the Supreme Court of the State of Kansas", 2026 Edition, published by the Official Reporter, https://www.kscourts.gov/KSCourts/media/KsCourts/Rules/2026-RuleBook.pdf (712 pages). Its title page states: "Rules include historical notes, supplemental Supreme Court orders and guidelines, and amendments through January 1, 2026."

| Reference file | Part of the rule book | Rule headings |
|---|---|---|
| `references/rpc.md` | Rule 240, Kansas Rules of Professional Conduct, with Prefatory Rule, Preamble, Scope and comments | 57 (KRPC 1.0 to 8.5) |
| `references/disciplinary-procedure.md` | Rules Relating to Discipline of Attorneys, Rules 200 to 239 (including repealed 208A and 216A as printed), and the Internal Operating Rules of the Kansas Board for Discipline of Attorneys | 42 |
| `references/admission-discipline.md` | Rules Relating to Admission of Attorneys, Rules 700 to 726 | 27 |
| | Rules Relating to Continuing Legal Education, Rules 800 to 812 | 13 |
| | Rule 241, Lawyers' Fund for Client Protection | 1 |
| `references/opinions-index.md`, `opinions-full.md` | Two KBA links and two historical public opinions | |

Method: direct download of the PDF with `curl` (generic client name); embedded text via `pdftotext -layout`; each page's running header and page numbers removed; `##` markers added. End-of-line hyphenation is left as printed.

**How the address was found.** The court's web pages (https://kscourts.gov/ , https://kscourts.gov/Rules-Orders/Rules , the sitemap) returned 403 with a bot-check page to scripted requests. A single search of the Descrybe research connector for the Kansas conduct rules returned a result whose source address was the rule book PDF above; that PDF downloaded normally. **No rule text was taken from the connector**; it was used only to learn the official address.

## Rights check (2026-12-09)

- The rule book is the Supreme Court's own publication ("Published annually under authority of law by direction of the Supreme Court of Kansas"); it carries no copyright notice.
- The court site's terms of use could not be read (pages refused scripted access). Its robots file allows all paths for general clients, disallows a list of named AI-training crawlers, and carries a content signal "search=yes,ai-train=no,use=reference". This build fetched one document with a generic client name and uses it as reference text, not for model training.
- **Ethics opinions.** The Kansas Bar Association's site (https://www.ksbar.org/) was checked: home page, "Legal Resources" and "Member Benefits" pages. None links a public collection of ethics opinions. The site shows "© 2013-2026 Kansas Bar Association" and a privacy policy; no terms of use were found. Nothing was bundled. On December 16 the court’s succession planning handbook supplied the text of KBA opinions 92-5 and 15-01. Only their locations and research prompts are included pending reuse clearance.

## Known gaps and cautions

1. **Currency.** Text is current through January 1, 2026 by the book's own statement. Rule changes ordered during 2026 are not reflected and could not be checked because the court's rules and orders pages refused scripted access.
2. **No KBA opinion texts.** Two Kansas Bar Association opinions are indexed.
3. Not on file: the rest of the rule book (appellate, eCourt, district court rules, including the rules on out-of-state attorneys that Rule 202 refers to), judicial conduct rules, Kansas statutes, case law, and the case annotations the book's preface says are published online.
4. Words hyphenated at the end of a printed line stay split in the text, which can defeat an exact-phrase search.
5. The STATUS stub said rule numbers were reorganized: confirmed in the text. Rule 200 says the discipline rules are numbered 200 through 240 effective January 1, 2021, and the Rule 240 history note says former Rule 226 was renumbered to Rule 240.

## Verification

- Rule numbers in the book's table of contents were matched to headings in the body: 57 of 57 KRPC rules, 42 of 42 discipline rules, 40 of 40 admission and CLE rules; none missing, none extra.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against the per-rule web pages on the court's site; any check of 2026 orders.

## December 16, 2026 source check

[Kansas Bar Legal Ethics Opinion 92-5](https://kscourts.gov/KSCourts/media/KsCourts/Attorney%20Discipline/Succession-Planning-Handbook-Rev-04-2025.pdf#page=95) — The court’s succession handbook reproduces this 1992 opinion on copying a client file. Check whether counsel was paid in full, discharged and facing any pending action before comparing the file request with current KRPC 1.16(d). Court hosting alone does not establish reuse rights for the bar opinion.

## Opinion reuse review

[KBA Legal Ethics Opinion 15-01, September 28, 2015](https://kscourts.gov/KSCourts/media/KsCourts/Attorney%20Discipline/Succession-Planning-Handbook-Rev-04-2025.pdf#page=99) — The Kansas court’s succession handbook reproduces the KBA’s file-retention opinion. Compare confidentiality, original property and any continuing need for records under Rules 1.6 and 1.15 before choosing a destruction date. Obtain the KBA’s redistribution terms separately because inclusion in a handbook does not establish reuse rights.

## Authority and scope review

[Kansas Attorney General Opinion 79-25, March 8, 1979](https://ksag.washburnlaw.edu/opinions/1979/1979-025.pdf) — For a lawyer holding both county and city offices, separate statutory compatibility of the offices from matter-specific conflicts. This public-lawyer advisory predates the current KRPC. Verify present rules and later authority. A public copy alone does not establish redistribution rights.

## December 16 supplemental sources and reuse

The [Kansas Public Disclosure Commission portal](https://kpdc.kansas.gov/opinions/) publishes prior commissions’ statutory interpretations. Under [K.S.A. 75-4303a(a)](https://www.kslegislature.gov/media/statute/075_000_0000_chapter/075_043_0000_article/075_043_0003a_section/075_043_0003a_k.pdf), verify the requester, facts, conduct consistent with the opinion and applicable statutory version before invoking the presumption of compliance. The actual letters [1997-15](https://www.kansas.gov/kpdc-opinion/opinion/view/971) and [2001-03](https://www.kansas.gov/kpdc-opinion/opinion/view/1153) bear April 10, 1997 and February 15, 2001 dates, respectively. The directory displays January dates. Verify the adopted text, the individual’s role, the party to each contract and the current law before relying. Names in these historical responses identify the original inquiries. Mailing addresses and repeating page headers were omitted.

The limited reuse basis for these official rulings or court enactments is the government edicts principle described in [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a source-specific assessment. No general website or private association license is claimed. Rebuild the supplement with `tools/build_central26.py`. Whitespace was normalized. Check original pagination, symbols, dates and subsequent action.

## Advisory opinion review

[Kansas Commission on Governmental Standards and Conduct 1997-15](https://www.kansas.gov/kpdc-opinion/opinion/view/971) — Two historical local-conflict opinions concern a city attorney’s law partner and a municipal judge’s continuing firm work. Check which person or firm contracts with the city and distinguish statutory disclosures from professional or judicial disqualification. Consult KBA texts separately.

## December 20, 2026 source review

**Publication.** [Rule 240 history](https://kscourts.gov/KSCourts/media/KsCourts/Rules/Rule-240-Prefatory-Rule.pdf?ext=.pdf#page=1) — The court identifies January 1, 2021 as the renumbering of 226 to 240 without amendment. Carry that mapping into older opinions, then check the individual KRPC provision for later amendments.

| Topic | Local starting line |
|---|---|
| Confidentiality | [KRPC 1.6](references/rpc.md) · line 817 |
| Current clients | [KRPC 1.7](references/rpc.md) · line 1107 |
| Safekeeping | [KRPC 1.15](references/rpc.md) · line 2533 |

Check the applicable edition and later amendments.

## U.S. rebuild

[K.S.A. 60-426a](https://ksrevisor.gov/statutes/chapters/ch60/060_004_0026a.html) — Read the privilege in 60-426 before applying the waiver provisions in 60-426a. Check the scope of a party agreement and any court order.

The fresh 712-page 2026 court rulebook reproduced the saved extracts. The compilation ends January 1, 2026. The additional two Revisor sections include the statutory history and exclude annotations.

[December 20 comparison and supplementary sources](references/source-review.md) · Identify the communication, client and any exceptions. Record who received the information, where the disclosure occurred and what was done to correct an inadvertent disclosure. Check subsequent court-rule orders separately.

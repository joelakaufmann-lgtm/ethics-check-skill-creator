# Oklahoma build notes

**Complete by category · December 17, 2026.** Only historical Rule 8.2, a Foundation Rule 1.15 copy, selected 2023 procedural provisions, the May 2025 admission compilation and narrow judicial-panel advice. The separate OBA series remains external. Verify the operative rules and amendments.

## Sources and checks

| Material | Provenance and limits |
| --- | --- |
| [OSCN Title 5](https://www.oscn.net/applications/oscn/Index.asp?ftdb=STOKST05&level=1) | Recovered December 9, 2026 HTML index. Appendix 3-A has 59 records including Preamble and Scope, Appendix 1-A has 98 and Appendix 5 has 17. Matched headings to distinct CiteIDs within each appendix. The separate statutory Title 5 PDF does not supply these rules. |
| [Rule 1.15](https://www.okbarfoundation.org/wp-content/uploads/2022/11/Rule-1.15-Amended-Version-.pdf) | Downloaded December 16. [Oklahoma Bar Foundation](https://www.okbarfoundation.org/iolta/) identifies the October 10, 2022 change and January 1, 2023 implementation. Compare the effective date in the Supreme Court order with the operational date for interest rate comparability. The Foundation copy is a working text. Check [the court version](https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=493000) before quoting or applying it. |
| [Board of Bar Examiners](https://okbbe.com/rules) | Redirected to the [PDF](https://okbbe.com/api/ok/browse-pdf/975) on December 16. The compilation labels itself revised May 12, 2025. Retains “(date)” in Rule Two §6. The [November 24, 2026 announcement](https://okbbe.com/news) reports a NextGen UBE score of 616 and links to [a newer Rule Five order](https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=553817). Consult the signed order, affected examination dates and transfer requirements separately. No silent integration of later text. |
| [Professional discipline](https://www.okbar.org/gc/) | OBA Office of the General Counsel functions reviewed December 16. No complete Appendix 1-A text, procedural deadlines, separate governance compilations, opinions of courts or later orders included. |
| [Oklahoma Bar Association sitemap](https://www.okbar.org/sitemap_index.xml) | Downloaded ten post sitemaps on December 16. Matched 341 occurrences to 332 distinct links with 328 numeric stems. Four variants and two absent numbers are documented in [the opinion index](references/opinions-index.md). The [pre-1979](https://www.okbar.org/ethics-opinions/) and [post-1979](https://www.okbar.org/ethics-opinions-post-1979/) landing pages displayed unrelated articles. Do not infer series, issuer, title or continued authority from the number alone. |

The court index resolves Rules [1.6](https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=479339) and [1.7](https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=448851). Their complete court text remains unavailable in this build. The OBA articles linked in the conduct reference are research leads. No comparison of either full rule with court originals, exhaustive amendment search, legal validation or review of every opinion was performed.

## Access and redistribution

- Respect [OSCN access restrictions](https://www.oscn.net/robots.txt). The original project retrieval of the index preceded the robots check. This build used the preexisting index for titles and locators only and made no automated requests to OSCN. Seek a permitted consolidated copy for the remaining court text.
- The [Foundation](https://www.okbarfoundation.org/robots.txt) allowed access and the Board robots URL returned 404. These checks concern access only. Following the project’s [reuse approach](https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator/blob/main/example-skills/TERMS-AUDIT.md), only court rule text is reproduced from the public PDFs. Neither publisher’s surrounding editorial content nor its original files are packaged. This is not independent rights clearance.
- The [OBA terms](https://www.okbar.org/terms-of-use/) dated September 3, 2026 and [robots directives](https://www.okbar.org/robots.txt) were reviewed. Keep the opinions, articles and other publisher materials at the source. Only factual locators and original research notes appear here.

## Rebuild

Save the exact inputs privately as listed below. The builder checks the SHA-256 of each input or group before use. For a newer edition or changing sitemap, review the differences and update the pinned digests, source notes, unresolved issues and counts together.

| Input | SHA-256 |
| --- | --- |
| t5.html | d80cae821767e8f05bb96a57fecaa9e2ef503b40c8ec65b2d135001e7d8324e8 |
| trust.pdf | 3a455fb6bd82d4c84644fb6006853c3334f1ea0b80cca3cad04ed7b40aec3c33 |
| rules.pdf | 4423d0977094535694f3fed869b58abf18364f3a9d0e515dd3e6321d551808da |
| post-sitemap1.xml through post-sitemap10.xml concatenated in numeric order without separators | c783861bd136eec4226a12364cde04d96c9082f6e75549d2d1b7954b86dc4057 |

Run from the repository root with Python 3.10+ and Poppler, substituting the location of the private inputs.

```sh
python3 -I tools/build_ok.py /path/to/ok/src outputs/staging/ethics-check-ok/references
python3 -I -B tools/build_skillmd.py outputs/staging ok
```

Both PDFs had embedded text. Checked all eight safekeeping pages for folios and paragraph sequence (a) through (o). Checked the nine admission pages for folios, full-page token counts against the two columns, and Rules One through Sixteen in order. Visually checked selected pages in both PDFs. Preserved source wording, with whitespace normalization, removal of folios and added navigation. The builder generates references only. Retain the licence, disclaimer and these notes when packaging.

## Review prompts

- **A client earmarks funds for a specific payment. Can the lawyer take a fee from them?** Check the purpose, any changed authority and the bar on fee setoff in the supplied Rule 1.15(f). Distinguish competing claims under (e). Confirm the court version and applicable law before a conclusion.
- **When must a lawyer answer a formal disciplinary complaint?** Locate RGDP §6.4, obtain the complaint, service evidence and effective provisions. The local index does not supply the deadline.
- **Does No. 242 resolve a referral-service question?** The two addresses disagree. Require the original publication before relying on either.

## Additional sources checked December 16, 2026

[title-5](references/title-5.md) — Selected Title 5 statutes from the locally supplied PDF. Edition unconfirmed. For duties, collections and liens, check the dated statutory text against session laws. Sections 5-12 and 5-13 do not replace the disciplinary rules.

The supplied os5.pdf is a legislative text. Its metadata alone cannot establish provenance or currency. The publication checked online differed in bytes. The OSCN browser returned a challenge page, so no court rules were obtained from that request.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[Oklahoma Supreme Court amendment to Rule 6.2A](https://law.justia.com/cases/oklahoma/supreme-court/2023/2023-ok-37.html) — The order at 2023 OK 37 addresses interim suspension under Rule 6.2A. Check the verified complaint, required concurrence and alleged immediate harm against the latest signed order. This third-party copy is a research lead only, so verify later changes through authorized court access.

## Opinion reuse review

[Oklahoma Legal Ethics Advisory Panel rules](https://www.okbar.org/advisory-rules/) — Identify the panel, the question about prospective conduct and the date before relying on an opinion. Distinguish informal Ethics Counsel advice. The 332 URL locators remain unverified and the panel’s process does not establish a reprint licence.

## Authority and scope review

[Oklahoma Title 5, Attorneys and State Bar](https://oksenate.gov/publications/oklahoma-statutes) — The local statutory copy identifies attorney duties, receipts, liens and admission powers. It lacks the full conduct and discipline appendices. Verify statutory revisions and check each Bar identifier individually. No reprint grant was confirmed for the advisory series.

## Public source supplement · December 17, 2026

[Oklahoma Judicial Ethics Advisory Panel 2007-2](references/candidate.md) · Descrybe supplied primary passages on December 16. Used c4061825 (2007-2, paragraphs 1–6 with supersession notice and signatures), c2601778 (2010-1, paragraphs 1–5 only, OCR numbering repaired), c2637124 (2007 OK 22, historical Rule 8.2 excerpt, normalized paragraph marker), c9449273 and c9449274 (2023 OK 37 and 38, selected procedure only). The court expressly ratified the panel’s authority and requires publication. Under [2020 OK 33, Rules 8–9](https://law.justia.com/cases/oklahoma/supreme-court/2020/2020-ok-33.html), reliance can matter in disciplinary review but cannot bind the disciplinary bodies. Official panel and court texts only under the project government-edicts assessment. Excluded editorial summaries and separate OBA opinions. Verify against original orders before quoting. The April 2011 judicial code postdates both opinions. Chrome also located eight State Ethics Commission opinion links. None was used as lawyer authority.

## Advisory opinion review

[Oklahoma Judicial Ethics Advisory Panel 2007-2](https://openjurist.org/162/p3d/985/judicial-ethics-opinion-2007-2-5324872) — Check the replacement of 98-16 before analyzing acknowledgements to campaign contributors. Historical lawyer Rule 8.2(b) connects candidates to the judicial code. Opinion 2010-1 addresses a departing lawyer’s former clients and leaves costs unanswered. Verify the post-2011 code and current disciplinary rules.

## December 20, 2026 source review

**Comparison.** [OSCN Rule 1.15](https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=493000) — Paragraphs (a)–(g) matched the Foundation copy after normalizing spacing and apostrophes. Check (f) for restricted funds. The court history lists 2022 OK 82 effective January 1, 2023. Paragraphs (h) onward and the two full appendices still need comparison.

| Topic | Local starting line |
|---|---|
| Confidentiality | External Rule 1.6 |
| Current clients | External Rule 1.7 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 75 |

External confidentiality and conflicts texts. Foundation copy for funds.

## U.S. rebuild

[Title 12, section 2502](https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os12.pdf) — Check the public agency exception in subsection D and the waiver conditions in E. Keep the evidence statute separate from professional confidentiality.

The saved Foundation trust rule, examiner materials and Title 5 locator inputs were replayed. The legislative Title 12 PDF supplies the separate privilege section. This rebuild does not supply the outstanding full conduct or discipline compilation.

[December 20 comparison and supplementary sources](references/source-review.md) · For a public client, identify the investigation, claim or action and the judicial finding required. Check Rules 1.6 and 1.7 directly at OSCN before advising on disclosure or conflicts. Both professional rules remain external.

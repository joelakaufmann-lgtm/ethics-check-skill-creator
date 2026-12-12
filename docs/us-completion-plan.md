# Finishing the seven U.S. ethics skills

As of December 12, 2026, [Hawaiʻi](../example-skills/ethics-check-hi/BUILD-NOTES.md) has material across all four categories and the [Northern Mariana Islands](../example-skills/ethics-check-mp/BUILD-NOTES.md) has a partial skill. Five [stubs](../example-skills/README.md) remain. Check the U.S. Virgin Islands, Maryland and Vermont court publications while collecting South Carolina and Oklahoma files.

## Browser download checklist

The three main Hawaiʻi PDFs, the 2015 NMI discipline rules and the August 2025 NMI Rules of Admission are in hand. The most useful follow-up is the **NMI Rule 5(d) order**. Skip opinion downloads, paid database exports and page-by-page saves.

| Priority | Where to look | What to save if permitted |
|---|---|---|
| Hawaiʻi (`hi`) · supplemental | [Judiciary rules of court](https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt) | Rules Governing Trust Accounting, Board of Bar Examiners Rules of Procedure and the separate July 2026 order amending RSCH Rule 15. |
| Northern Mariana Islands (`mp`) · outstanding | [Law Revision Commission](https://cnmilaw.gov/court-rules) | **February 12, 2026 Rule 5(d) adoption order** or an updated discipline compilation containing 5(d). The local conduct standard is in Rule 3(1). No ABA download. |
| South Carolina (`sc`) | [Judicial Branch court rules](https://www.sccourts.org/resources/judicial-community/court-rules/) → Appellate Court Rules → Part IV | A combined Part IV file if offered. Otherwise prioritize **407** (conduct, including the nested rules and comments) and **413** (discipline), then **402** (admission) and **417** (financial recordkeeping). Avoid the similarly numbered evidence rules. |
| Oklahoma (`ok`) | [OSCN Title 5](https://www.oscn.net/applications/oscn/Index.asp?ftdb=STOKST05&level=1) → Chapter 1 | **Appendix 3-A** (conduct, including preamble, scope and comments) and **Appendix 1-A** (discipline) if available as whole documents. Skip the Legislature’s short `os5.pdf`. The [Board of Bar Examiners](https://okbbe.com/rules) publishes the admission rules separately. |

The following browser saves were received and used on December 12. For updates use the Judiciary directory and follow the [state’s access terms](https://portal.ehawaii.gov/page/terms-of-use/).

- [x] [Exhibit A · Conduct](https://www.courts.state.hi.us/wp-content/uploads/2024/09/hrpcond_ada.pdf)
- [x] [Rules of the Supreme Court](https://www.courts.state.hi.us/wp-content/uploads/2025/07/rsch_ada.pdf)
- [x] [Exhibit A-2 · Disciplinary Board](https://www.courts.state.hi.us/wp-content/uploads/2024/09/rdb_ada.pdf)
- [x] [Northern Mariana Islands · 2015 discipline rules](https://cnmilaw.gov/docs/lrc-uploads/2015/court_rule-r07-u72.pdf)
- [x] [Northern Mariana Islands · August 4, 2025 Rules of Admission](https://www.nmijudiciary.gov/rulesofadmission)
- [ ] **Northern Mariana Islands · Obtain the signed February 12, 2026 Rule 5(d) amendment order.** The [Judiciary notice](https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program) confirms adoption. Verify the text and effective date for Lawyer Assistance Program protections against the order before updating the discipline reference, warnings and tests.

Save original PDFs, Word files or complete HTML with the source URL and save date. Keep the cover, contents, notes and effective dates. Use a private folder per code, such as `outputs/us-sources/hi/` in this checkout. Check the publisher’s terms separately before reproducing text.

If a site offers only a list of links, **stop there**. The archived Oklahoma index alone has 59 conduct links and 98 discipline links. Seek a consolidated court copy or permission for collection before considering individual saves.

## Court sources already located

1. **U.S. Virgin Islands (`vi`).** Start here. The Judiciary hosts a [35-page Rule 211](https://www.vicourts.org/common/pages/DisplayFile.aspx?itemId=17624388) spanning 211.1.0 through 211.8.5, including the trust-account provisions. Both recovered [Rules 201–207 files](../example-skills/ethics-check-vi/STATUS.md) match their recorded hashes. Compare all three sources against [promulgation orders](https://supreme.vicourts.org/offices_of_the_court/office_of_the_clerk/promulgation_and_administrative_orders) from adoption onward. A 2019 Word file timestamp does not establish the edition. Exclude the obsolete 2008 compilation.
2. **Vermont (`vt`).** Use the Judiciary’s [conduct rules](https://www.vtcourts.gov/sites/default/files/documents/VermontRulesofProfessionalConduct.pdf) and [Administrative Order 9](https://www.vtcourts.gov/sites/default/files/documents/A.O.%209%20-%204.1.21.pdf) as historical starting points. Check [older bar memos](https://www.vtcourts.gov/about-vermont-judiciary/memos-vermont-bar) and [promulgated orders](https://www.vtcourts.gov/attorneys/rules/promulgated), including the [July 2026 discipline changes](https://www.vtcourts.gov/PROMULGATED-AO9Rules13D15A16B17C18and27A--STAMPED). Compare the [July 2026 admission rules](https://www.vtcourts.gov/sites/default/files/documents/900-00014%20-%20Rules%20of%20Admission%202026.07.01.pdf) with later orders. Keep the [January 1, 2027 changes](https://www.vtcourts.gov/PROMULGATEDRulesofAdmission9band13STAMPED) separate until effective.
3. **Maryland (`md`).** Start an amendment log with the [June 2016 adopting order](https://www.mdcourts.gov/sites/default/files/rules/order/178troparts1x2x3.pdf) and its Title 19 attachments for [Chapters 100–300](https://www.mdcourts.gov/sites/default/files/rules/supporting/178title19chapters100x300.pdf) and [400–700](https://www.mdcourts.gov/sites/default/files/rules/supporting/178title19chapters400x700.pdf). Prioritize 300, 400 and 700, then 100 and 200. Trace [adopted orders and errata](https://www.mdcourts.gov/rules/ruleschanges) by effective date. Test that the [Rule 19-301.15 amendment](https://www.mdcourts.gov/sites/default/files/rules/order/ro223cats8to13.pdf) is reflected from July 1, 2025. Check headings against the [Commission index](https://www.mdcourts.gov/attygrievance/rules).

For Vermont and Maryland, label reconstructed text and cite every change. If an amendment cannot be reconciled, request a dated court-issued compilation or a permitted copy of the specific missing provision. Limit the skill to verified topics in the meantime. Skip Westlaw and Lexis exports.

## Work after the browser saves

- **Hawaiʻi.** The [rules](../tools/build_hi.py) and [opinion](../tools/build_hi_opinions.py) builders reproduced all five references. The [Board list](https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/) yielded 19 documents including joint Nos. 18 and 22. The three deletion notes and seven reviewed scans are indexed. Resolve the dates in the [build notes](../example-skills/ethics-check-hi/BUILD-NOTES.md) before advising on a transition.
- **Northern Mariana Islands.** The [builder](../tools/build_mp.py) reproduced the 2015 discipline rules, August 2025 Title IX and April 2026 exam order. See the [citation check](../example-skills/ethics-check-mp/BUILD-NOTES.md#admission-checks) for the local essay provision. The [Judiciary confirmed Rule 5(d) took effect](https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program). Check the signed order and intervening changes when available. Verify the relevant ABA edition separately.
- **South Carolina and Oklahoma as files arrive.** Check each set against its own contents and later orders. Verify [South Carolina financial recordkeeping](https://www.scbar.org/for-lawyers/quicklinks/legal-resources/ethics-advisory-opinions/ethics-advisory-opinion-25-01/) against Rule 417 itself. Check Oklahoma’s May 2025 admission edition for amendments. If full sets remain unavailable, identify exactly which questions the available text supports.

## Ethics opinions

After the rules pass, check each issuer’s publication and reuse terms. For the remaining states, start with the bar indexes for [Maryland](https://www.msba.org/site/site/content/Resources-and-Tools-Content/Ethics-Opinions-and-Hotline.aspx), [Vermont](https://www.vtbar.org/advisory_ethics/), [South Carolina](https://www.scbar.org/for-lawyers/quicklinks/legal-resources/ethics-advisory-opinions/?page=1) and [Oklahoma after 1979](https://www.okbar.org/ethics-opinions-post-1979/). Check Oklahoma’s earlier series separately. For both territories, confirm whether a public lawyer-ethics opinion series exists. Keep disciplinary decisions, judicial ethics and government ethics separate.

## Acceptance checklist for each jurisdiction

- [ ] Log publisher, source URL, access and reuse terms, retrieval date, SHA-256, edition, amendment history and effective dates. Keep originals outside version control. Separate proposals, future changes and adopted text.
- [ ] Build in staging using the [repository procedure](../tools/README.md). Add the jurisdiction module, reproducible builder, five references, `SKILL.md`, build notes, license and disclaimer. Document missing categories in their reference files.
- [ ] Compare headings and the full confidentiality, current-client conflict and safekeeping provisions to the source. Reconcile opinion identifiers, revisions and withdrawals by issuer. Use links when reuse is unresolved. Test one supported question and one known gap.
- [ ] Rebuild from clean inputs, run `python3 -I tools/verify.py` and `python3 -m unittest discover -s tests`, and check the installable folder. Replace the stub only after review. Update the coverage tables, source checklist and download tracker together.
- [ ] Mark **Partial** for useful limited coverage. Reserve **Complete** for bundled material across conduct, admission and related rules, disciplinary procedure and opinions. Keep a **Stub** if there is no usable scope. Record remaining restrictions and verification dates even for a complete skill.

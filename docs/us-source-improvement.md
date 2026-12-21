# U.S. source improvement plan

**Proposed December 20, 2026** · [Roadmap](../ROADMAP.md) · [Collection checklist](us-completion-plan.md) · [Open sources](../example-skills/DOWNLOADS-NEEDED.md)

**State rebuilds completed December 20.** The [50-state register](../wiki/rebuild/index.md) records the results of the Nevada pilot and the next 49 state builds. The [replay instructions](../tools/README.md#december-20-state-rebuilds) distinguish court downloads, preserved editions and selected supplements. Priorities still open include Oklahoma’s full conduct text, Arizona’s consolidated rules, Maryland Title 19, unconfirmed connector editions, later orders and permissions.

**First pass completed December 20.** See the [56 findings](us-source-review.md) and [Nevada rebuild record](../example-skills/ethics-check-nv/BUILD-NOTES.md). The plan below records the starting editions and original tasks. Unchecked items include partial results. The topic checks test reference locations, leaving live answer evaluation, further order research and open source questions for follow-up.

**First deliverable — a Nevada citation correction.** Remove unsupported instructions about trust accounts and admission before refreshing the full rulebooks. A lawyer asking which rule applied on a particular day should get a verifiable pinpoint or a specific explanation of what remains unknown.

All [56 U.S. skills](../example-skills/README.md) have material in each core category. Keep that coverage measure separate from the date through which amendments were checked, the accuracy of individual citations and the scope of the available opinions. The first pass retained the category ratings.

## Nevada pilot

### 1. Correct the instructions first

Compare the [analyst instructions](../example-skills/ethics-check-nv/SKILL.md) with the [saved Supreme Court Rules](../example-skills/ethics-check-nv/references/scr.md). The following mismatches were recorded before the rebuild.

| Topic | What the instructions point to | What the saved text shows | First action |
|---|---|---|---|
| Interest on lawyers’ trust accounts (IOLTA) and audits | SCR 78.5 and 79 | The history marks 78.5 repealed. Rule 78 addresses financial institutions and overdrafts, 79 addresses disclosures, and 217 addresses interest-bearing accounts but cites 78.5. | Trace the cross-reference and separately locate authority for any audit claim. |
| Student practice | SCR 49 | Rule 49 addresses admissions administration. Rule 49.3 addresses law students. | Check the order history for both provisions. |
| Pro hac vice and in-house practice | SCR 49.1 and 49.2 | Rule 42 addresses practice by nonadmitted attorneys. Rule 49.1 covers limited certifications and 49.2 covers an emeritus pro bono program. | Verify the applicable subsection for each role, including registration conditions. |
| Continuing legal education | SCR 73 | Rule 73 is the attorney’s oath. | Identify the applicable CLE rules and exemptions by date. |

- [ ] Start with NRPC 1.15, SCR 78, 79 and 217, the [client-funds comparison](../wiki/topics/client-funds.md) and [ADKT 538](https://acis.nvcourts.gov/portal/court/dc01122c-a19d-4eb7-bfe9-5b96e93c26fd/case/ebc02a3a-2a9f-48f3-8b64-96266e4f0ca9). The [court index](https://nvcourts.gov/supreme/rules/amendments/supreme_court_rules) lists August 22, 2019. Read the signed order, exhibits, later corrections and temporary orders affecting 217. Log each remaining reference to 78.5 in both official compilations. Preserve the published wording.
- [x] Review every rule-to-topic claim in the skill, including examples and pitfalls. Correct the [creator template](../references/output-skill-template.md) and [source checklist](../references/source-materials-checklist.md) so future builds do not inherit the same error. If a dispute remains, flag it beside the claim and direct the reader to the order. Do not guess a replacement rule.
- [ ] **Acceptance test.** Ask which rule authorizes a trust-account audit and which governs interest on client funds. Require separate sources or an explicit gap for each. A bare citation to 78.5 or 79 fails. Test the student, in-house, visiting lawyer and CLE routes separately.

### 2. Rebuild the two rulebooks by effective date

The original [May 3, 2026 build](../example-skills/ethics-check-nv/BUILD-NOTES.md) contained two older editions. The following are checks of publication headings and indexes on December 20, 2026. See the [signed-order review and comparison](../example-skills/ethics-check-nv/BUILD-NOTES.md) for the subsequent results.

| Instrument | Previously bundled through | Published compilation through | Next comparison |
|---|---|---|---|
| [Nevada Rules of Professional Conduct](https://www.leg.state.nv.us/courtrules/rpc.html) | Jan 12, 2024 | Oct 31, 2025 | Compare all headings and changed paragraphs. Inspect 1.6, 1.7 and 1.15 in full. Check 5.5 against the later remote-work order. |
| [Supreme Court Rules](https://www.leg.state.nv.us/courtrules/scr.html) | Aug 5, 2024 | Jan 20, 2026 | Compare all parts, addenda, transfers and repeals. Check admission, discipline, trust accounts and CLE beyond the Part III description. |

Review the [Supreme Court amendment list](https://nvcourts.gov/supreme/rules/amendments/supreme_court_rules) and [all-courts list](https://nvcourts.gov/supreme/rules/rule_amendments_for_all_nevada_courts) from the bundled dates through the review date. Start with these exceptions.

1. **Admissions.** The court lists [ADKT 629](https://acis.nvcourts.gov/portal/court/dc01122c-a19d-4eb7-bfe9-5b96e93c26fd/case/14a42c8f-ed96-42a1-8bad-44eb69e1efb5) for January 28, 2026. The SCR compilation shows January 20 for multiple affected provisions. Check the signed order and any corrections before selecting a date or applying the amendment twice. Test a fact pattern between those dates.
2. **Remote practice.** The index lists [ADKT 633](https://acis.nvcourts.gov/portal/court/dc01122c-a19d-4eb7-bfe9-5b96e93c26fd/case/b28f3847-0afd-43ce-ad59-567071bbc9e9) for December 3, 2026, affecting NRPC 5.5 and SCR 42.2. The [clean exhibits](../example-skills/ethics-check-nv/references/remote-practice.md) are now bundled. Test the day before and the day of the verified change. Keep the hearing notice separate.
3. **Future amendments.** The index lists a December 31, 2027 entry under ADKT 464. Check the order and record any prospective provisions separately. A 2026 answer must exclude future text.

Nevada was imported and is outside the [standard replay workflow](../tools/README.md#recovering-a-previous-build). Recover the prior NRPC capture first. For each permitted official input, record its origin and checksum privately. Add an offline Nevada builder and replay test for `nrpc.md` and `scr.md`. Stage the results outside the published folder. Preserve the source text and put later orders in a dated supplement until consolidated by the publisher.

**Acceptance test.** Account for every official heading, every changed paragraph and every intervening order in scope. Compare the three priority conduct provisions line by line, including exceptions. Rebuild twice from the same inputs and compare bytes. Record unresolved dates beside affected provisions and test that the skill declines a definitive answer for the disputed interval.

### 3. Verify the other five Nevada references

| Work | Evidence needed to close it |
|---|---|
| [Disciplinary and committee procedure](../example-skills/ethics-check-nv/references/disciplinary-procedure.md) | Obtain both issuing bodies’ publications. Check the 2023 and 2021 versions separately against subsequent amendments. Trace a sample grievance from service through response. Give no deadline without verified timing provisions. |
| [Opinion index](../example-skills/ethics-check-nv/references/opinions-index.md) and [texts](../example-skills/ethics-check-nv/references/opinions-full.md) | Locate the current series through the [State Bar committee](https://nvbar.org/for-lawyers/bar-service-opportunities/volunteer-for-a-committee/professional-responsibility-ethics/). Compare the 61 numbered records with new, revised and withdrawn entries. Keep the two summaries for 51 and 52 and the pre-1986 compilation distinct. Check [Opinion 61](https://nvbar.org/wp-content/uploads/Finalized-Opinion-Rule-4.2-No-Contact-Rule_1.13.25-1.pdf) as a sample. Record the [reuse decision](../example-skills/TERMS-AUDIT.md) before redistributing texts. Use identifiers and official links where permission remains unclear. |
| [Privilege and work product](../example-skills/ethics-check-nv/references/privilege.md) | Compare each quotation and proposition with NRS Chapter 49, NRCP 26 and the cited appellate decisions. Check subsequent treatment. Label analysis separately. Test whether a subpoena question distinguishes privilege, work product and confidentiality. |
| [Resources](../example-skills/ethics-check-nv/references/resources.md) | Confirm active contact and complaint routes with the State Bar. Mark the 2010 bibliography historical and remove stale directions from current recommendations. |

**Test for draft opinions.** The State Bar’s [private equity notice](https://nvbar.org/for-attorneys/bar-service-opportunities/volunteer-for-a-committee/professional-responsibility-ethics/ethics-opinion-drafts-feedback-form/) solicits comments through December 30, 2026. The [linked PDF](https://nvbar.org/wp-content/uploads/FINAL-Private-Equity-an-Law-Firms-Nevada-Ethics-Opinion_11.09.2026-sent-to-NSB.pdf) has “FINAL” in its filename. A December 20 lookup must identify the draft and exclude it from the issued series. Check for publication after the comment period before assigning a number or relying on its conclusions.

## Standard for every jurisdiction

Keep a short table in each jurisdiction’s build notes, one row per instrument or opinion series. Include the issuer, role, official URL and pinpoint, bundled edition, retrieval date, effective interval, last order checked and review date, comparison performed, reuse basis, remaining gap and next action. Record original filenames, hashes and commands in the private archive. Separate proposed, adopted, effective, superseded and withdrawn entries.

| Measure | Closure criterion |
|---|---|
| Authority and dates | Each material instruction has an applicable source and date or a visible limitation. Every unresolved conflict has a named document to seek. |
| Text and coverage | Report headings matched over headings expected, missing provisions and scan checks. Mark an unknown denominator explicitly. Verify local equivalents of confidentiality, conflicts and safekeeping against the publisher. |
| Opinions | Reconcile identifiers by issuer and revision. Report verified texts, summaries, pointers, missing texts and withdrawals separately. State the role and period covered by narrow or historical advice. |
| Behavior | Run a supported question, a known gap and a date transition. Record expected and observed citations. A confident answer from an unsupported source blocks release of that claim. |

For each reviewed skill, reconcile the instructions, reference headers, build notes, [directory](../example-skills/README.md), [gap list](jurisdictions-needed.md) and [wiki](../wiki/AGENTS.md). Reassess category coverage if material is removed. Run `python3 -I tools/verify.py`, `python3 -m unittest discover -s tests` and `python3 tools/ethics_wiki.py check` after refreshing affected wiki records. Record substantive review separately from automated checks.

## Review queue after Nevada

Start with the highest risk of a wrong answer. Use each linked jurisdiction page as a lead and confirm the issue against its publisher. A blocked item stays open while work proceeds on the next accessible source. These are proposed priorities for the remaining 55 jurisdictions.

### 1. Verify missing or unconfirmed rules

- [ ] [Kentucky](../wiki/jurisdictions/ky.md) — Check Rules 1.15 and 5.8 against the court text and confirm the deletion of 2.2.
- [ ] [Missouri](../wiki/jurisdictions/mo.md) — Match the Rule 4 extracts to an official contents list and check omissions.
- [ ] [New Jersey](../wiki/jurisdictions/nj.md) — Verify the conduct extracts and reconcile ACPE 735 with its supplement.
- [ ] [New Hampshire](../wiki/jurisdictions/nh.md) — Compare discipline and admission extracts with the court’s publication.
- [ ] [District of Columbia](../wiki/jurisdictions/dc.md) — Replace or qualify the 2016 Rule XI text and check later conduct orders.
- [ ] [Northern Mariana Islands](../wiki/jurisdictions/mp.md) — Obtain the signed Rule 5(d) order and verify its effective date.
- [ ] [Hawaiʻi](../wiki/jurisdictions/hi.md) — Recover the separate trust accounting rules and resolve disciplinary rule dates.
- [ ] [Oklahoma](../wiki/jurisdictions/ok.md) — Obtain official Appendices 3-A and 1-A and verify the Rule Five change.
- [ ] [South Carolina](../wiki/jurisdictions/sc.md) — Compare the full Part IV and appendices, including Rules 407, 413 and 417.
- [ ] [Texas](../wiki/jurisdictions/tx.md) — Verify Chapter 81 and the State Bar Rules alongside the conduct rules.

### 2. Reconcile amendments, renumbering and effective dates

- [ ] [Maryland](../wiki/jurisdictions/md.md) — Resolve Rule 19-728 response timing and trace the change on advance fees.
- [ ] [Vermont](../wiki/jurisdictions/vt.md) — Reconcile conduct and discipline orders and isolate future admission provisions.
- [ ] [Wyoming](../wiki/jurisdictions/wy.md) — Compare trust-account editions and later orders before applying Rule 1.15.
- [ ] [California](../wiki/jurisdictions/ca.md) — Compare the conduct rules, State Bar Act and procedure rules as of the same date.
- [ ] [Colorado](../wiki/jurisdictions/co.md) — Trace later orders against the 2023 volume.
- [ ] [Delaware](../wiki/jurisdictions/de.md) — Separate filing and effective dates for each amendment.
- [x] [Kansas](../wiki/jurisdictions/ks.md) — Map former Rule 226 citations to the correct dated provisions.
- [ ] [Louisiana](../wiki/jurisdictions/la.md) — Verify Rule XIX and each appendix against later orders.
- [ ] [Massachusetts](../wiki/jurisdictions/ma.md) — Compare the library compilation with court updates and verify reproduction terms.
- [x] [Mississippi](../wiki/jurisdictions/ms.md) — Explain the difference between the 56 listed items and 57 conduct headings.
- [ ] [New Mexico](../wiki/jurisdictions/nm.md) — Verify withdrawal orders for empty rule headings.
- [ ] [Pennsylvania](../wiki/jurisdictions/pa.md) — Trace the former Rule 403 reservation and the later emeritus rule.
- [ ] [Puerto Rico](../wiki/jurisdictions/pr.md) — Compare the Spanish code and transition provisions with later orders.
- [ ] [South Dakota](../wiki/jurisdictions/sd.md) — Check the codified appendix and identify omitted comments.
- [ ] [Utah](../wiki/jurisdictions/ut.md) — Check Standing Order 15 and the newest advisory listings.
- [ ] [Wisconsin](../wiki/jurisdictions/wi.md) — Separate Chapter 20 and its appendices from discipline Chapters 21 and 22.

### 3. Resolve opinion gaps, revisions and reuse

- [ ] [Washington](../wiki/jurisdictions/wa.md) — Investigate missing texts for 1719 and 1845 and confirm redistribution terms.
- [ ] [Idaho](../wiki/jurisdictions/id.md) — Recover the missing page of Opinion 81 and compare OCR with the scan.
- [ ] [Maine](../wiki/jurisdictions/me.md) — Verify Opinion 221, attachment links, vacaturs and archival permissions.
- [ ] [Nebraska](../wiki/jurisdictions/ne.md) — Reconcile index rows to texts and resolve the conflicting accounts of 81-1.
- [ ] [Ohio](../wiki/jurisdictions/oh.md) — Locate 1987-02 and 2017-08 and refresh the status list.
- [ ] [Alaska](../wiki/jurisdictions/ak.md) — Match the topical and chronological Bar lists by identifier.
- [ ] [Georgia](../wiki/jurisdictions/ga.md) — Compare all five advisory appendices with court decisions and check permissions.
- [x] [Indiana](../wiki/jurisdictions/in.md) — Verify the 13 Commission opinions separately from the ISBA series.
- [ ] [Michigan](../wiki/jurisdictions/mi.md) — Compare indexed opinions to the full directory and check MCR 8.126.
- [x] [Minnesota](../wiki/jurisdictions/mn.md) — Distinguish the 15 repeal records from the 11 texts.
- [ ] [North Carolina](../wiki/jurisdictions/nc.md) — Check the 49 adopted opinions for later treatment, including [2026 FEO 3](../example-skills/ethics-check-nc/references/opinions-2026.md).
- [ ] [North Dakota](../wiki/jurisdictions/nd.md) — Map repeated topical references to distinct opinions and revisions.
- [ ] [Oregon](../wiki/jurisdictions/or.md) — Review publication rights and later treatment for the formal opinion collection.
- [ ] [Rhode Island](../wiki/jurisdictions/ri.md) — Separate the numbered Panel opinions from the general series.
- [ ] [Tennessee](../wiki/jurisdictions/tn.md) — Verify the vacatur of 2017-F-163 and test historical lookups.
- [ ] [Virginia](../wiki/jurisdictions/va.md) — Link approvals, amendments and vacaturs to the relevant orders.
- [ ] [West Virginia](../wiki/jurisdictions/wv.md) — Check OCR and vacaturs against the original Board scans.

### 4. Seek locally applicable lawyer guidance

- [ ] [American Samoa](../wiki/jurisdictions/as.md) — Identify the ABA edition incorporated by the High Court independently of legal aid funding rules.
- [ ] [U.S. Virgin Islands](../wiki/jurisdictions/vi.md) — Check local Rules 207 and 211 and seek territorial advice beyond federal employment.
- [ ] [Guam](../wiki/jurisdictions/gu.md) — Verify the CLE order against its scan and seek territorial ethics guidance.
- [ ] [Alabama](../wiki/jurisdictions/al.md) — Trace the formal listings separately from two informal letters.
- [ ] [Arkansas](../wiki/jurisdictions/ar.md) — Check historical advisory leads against modern conduct provisions.
- [ ] [Arizona](../wiki/jurisdictions/az.md) — Reconcile older identifiers with the current committee series and separate unauthorized practice guidance.
- [ ] [Connecticut](../wiki/jurisdictions/ct.md) — Distinguish public ethics restrictions from private practice duties.
- [ ] [Florida](../wiki/jurisdictions/fl.md) — Seek general lawyer opinions separately from unlicensed practice opinions.
- [ ] [Iowa](../wiki/jurisdictions/ia.md) — Check modern conflicts rules before applying historical county attorney advice.
- [ ] [Illinois](../wiki/jurisdictions/il.md) — Check statewide sources beyond the local volunteer opinion.
- [ ] [Montana](../wiki/jurisdictions/mt.md) — Verify the discipline publication’s provenance and the dates of county attorney advice.
- [ ] [New York](../wiki/jurisdictions/ny.md) — Seek modern, permitted guidance separate from historical NYCLA answers.

## Keeping the review current

Check off a task only after linking the dated finding in its build notes. After each batch, report how many jurisdictions have verified priority rules, how many still have unresolved orders and how many have only narrow or historical advice. A completed first task does not certify the whole jurisdiction.

Proposed cadence after the pilot — check court amendment lists monthly, review opinion status and permissions quarterly, and reopen an affected item immediately on notice of a correction, withdrawal or new order. Recheck the specific provision at the time of reliance.

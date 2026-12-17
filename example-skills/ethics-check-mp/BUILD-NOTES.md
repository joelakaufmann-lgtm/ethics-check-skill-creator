# Northern Mariana Islands build notes

**Partial, December 12, 2026.** This edition covers the local grounds for discipline, historical disciplinary procedure, the August 2025 Title IX admission rules and the April 2026 examination order. Verify current requirements before relying on any provision.

## Source record

| Court publication | Origin, edition and use | SHA-256 |
|---|---|---|
| [NMI Rules of Attorney Discipline and Procedure](https://cnmilaw.gov/docs/lrc-uploads/2015/court_rule-r07-u72.pdf) | Manual browser save on December 12, 2026. NMI Supreme Court Administrative Order 2015-ADM-0005-RUL signed March 3, 2015, effective February 14, 2015. PDF pages 2 and 5–21 contain the adoption order, introduction and 22 rules. Printed page 2 supplies the standalone Rule 3 excerpt. | `01e2ca10e98144bf93315232bae7f0571552d40e7ab3b7419cb665cedd6d538a` |
| [Title IX, Rules of Admission](https://www.nmijudiciary.gov/rulesofadmission) | User-supplied browser save from the Issuu viewer on December 12, 2026, `Rules of Admission. 2025.08.04.pdf`. The cover and running headers identify the August 4, 2025 edition. PDF pages 4–27 contain Rules 70–75, all 24 subrules and the notes. | `84c3c3ea92c7aa110b965535873abe36a968024160aa53e8c556d86262e438e9` |
| [Order Setting Passing Score for NextGen Uniform Bar Examination](https://www.nmijudiciary.gov/_files/ugd/71f2b5_265ea6cd46094871aef41d6b184c8c11.pdf) | Judiciary PDF retrieved December 12, 2026. No. 2025-ADM-0006-RUL, April 2, 2026. Paragraph 1 identifies the August 4, 2025 adoption of the NextGen UBE through the Rules of Admission. Paragraph 3 cites both 72-1 and 71-1 as printed. | `9d692bd149584a10e6df51d934d469831c5995b429ca80909bba3fe83500079b` |

## Admission checks

The [admission reference](references/admission-discipline.md) keeps the 2025 text and 2026 order separate. Rule 70-1(b) retains a 2011 scope provision. The order’s first paragraph identifies August 4, 2025 as the date the Court adopted the NextGen exam through the Rules of Admission. Paragraph 3 cites 71-1(d)(2) for the local essays. The supplied edition puts the provision at 72-1(d)(2) on printed page 10. Rule 71-1 on printed page 5 ends at (b). Preserve the citation as published and check for a later correction.

The builder checked all six divisions and 24 subrules against both contents pages for title, number, sequence and starting page. The 24 pages of text matched a second Poppler extraction in raw order after normalizing whitespace, the Rule 71 heading dash and page furniture. Reviewed images of the cover, eligibility, scoring, pro hac vice, intern supervision and oath provisions. The Judiciary page is the reference link. The downloaded file was identified from its cover and browser metadata, without a second copy from a different publisher.

## Material gaps

1. **Rule 5(d) has taken effect.** The [Judiciary’s February 2026 announcement](https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program) confirms a February 12 adoption order concerning Lawyer Assistance Program protections. The supplied compilation ends Rule 5 at (c). The announcement does not supply the operative text. Obtain the signed order or a newer compilation for the exact language and effective date. Check for other intervening amendments.
2. Rule 3(1) invokes the most recent ABA Model Rules. Read the applicable authenticated edition and check local modifications for the relevant date. The [ABA publication link](https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/model_rules_of_professional_conduct_table_of_contents/) displayed an outage notice during review. No separate Model Rules edition or comments are included. The client confidentiality, concurrent conflict and safekeeping provisions could not be compared. Rules 5 and 7(e) address other subjects.
3. Check subsequent admission orders, the separate Appendix of Forms and current fees for the application at issue. The 27-page Title IX PDF ends with the oath in Rule 75-2. It does not include the forms referenced by Rule 70-1(c). Separate trust-account materials, statutes and cases other than [Feliciano, 1999 MP 3](references/ethics-ruling.md) are absent.
4. No local public lawyer-ethics opinion series was verified. The opinion files contain only leads. Check the [Bar Association](https://www.cnmibar.net/) and [Judiciary](https://www.nmijudiciary.gov/) before drawing conclusions about availability.

## Collection and verification

The [Law Revision Commission](https://cnmilaw.gov/court-rules) restricts named automated agents and signals reference use. The original rule build used the user-supplied court PDF without automated collection from the Commission. The Judiciary permits general crawling and reserves rights on its site. The original compilation includes the Supreme Court’s public rules and orders. The later supplement includes a judicial decision. The site presentation, news article, private commentary and ABA materials are excluded. Reassess access and reproduction terms before collecting updates or distributing externally.

`tools/build_mp.py` uses Poppler layout extraction. It removes the e-filing stamps, running headers and page numbers, adjusts spacing and adds headings. The 2026 alert is editorial and appears separately from the historical text. Generate the instructions from `tools/jurisdictions/mp.py` with `tools/build_skillmd.py`.

The 22 numbered headings matched the table of contents in order. All nine Rule 3 grounds were identified. The extracted introduction and rule text matched the continuous PDF text after excluding navigation, editorial notes and whitespace. Checked the Rule 3 and examination order page images. Tested retrieval for reciprocal discipline and the gaps for Rule 5(d) and client confidentiality. No independent legal review or comprehensive amendment check was performed.

## Additional sources checked December 16, 2026

[discipline-2019](references/discipline-2019.md) — The September 2019 discipline compilation with all 22 rules. Use this compilation alongside the 2015 order. It predates Rule 5(d). Obtain the signed 2026 order before advising about voluntary assistance.

Only judicial writings or court rules from the linked publications are included. Third-party summaries and annotations are excluded. Check the original text, extraction and later amendments before relying on this copy.

The repository’s `tools/build_public_ethics.py` records input digests and extracts the selected texts from local captures. See the new reference for dates, source links and limits.

## December 16, 2026 source check

[Northern Mariana Islands Rule 5(d) adoption notice](https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program) — The Judiciary confirms a February 12, 2026 adoption order for confidentiality in voluntary lawyer assistance. Obtain the signed order and check exceptions and reporting duties before advising on disclosure. The announcement cannot establish the rule’s precise scope.

## Opinion reuse review

[In re Feliciano, 1999 MP 3](https://cnmilaw.gov/docs/supreme/1999-MP-03.pdf) — Compare the former-client and imputed-conflict analysis with the version of Rules 1.9 and 1.10 applicable to the matter. This is judicial analysis. A local advisory series, the operative Rule 5(d) order and permission for incorporated model text still need verification.

## Authority and scope review

[Law Revision Commission, attorney discipline rules effective September 17, 2019](https://www.cnmilaw.gov/docs/courtrules/R07.pdf) — The later compilation includes 22 rules. Rule 5 still ends with subdivision (c), before the 2026 Lawyer Assistance Program change. Confirm the signed order, incorporated model text and any Bar advice independently. No cleared advisory series was found.

## Public source supplement · December 17, 2026

[CNMI Office of the Public Auditor 2015-03](references/postemployment.md) · Chrome retrieved the [public advisory directory](https://opa.cnmi.gov/ethics-opinions/) and the public scan. Checked the subject using OCR. Retained only a locator to this opinion and official statutory text from the Law Revision Commission. Verify the PDF images because the statutory PDFs produced optional-layer warnings in Poppler. The signed Rule 5(d) order remains outstanding.

## Advisory opinion review

[CNMI Office of the Public Auditor 2015-03](https://opa.cnmi.gov/wp-content/uploads/2026/03/72815-GovernmentEthicsCodeAdvisoryOpinionon2015-03.pdf) — Compare the former regulator’s involvement in permit proceedings with post-employment assistance under 1 CMC § 8543. Counsel requested the opinion, but the former employees’ status as lawyers is unconfirmed. Use it as a statutory research lead only.

## December 17 · practice supplement

[Prosecutor screening](references/screening.md) · ¶¶ 28, 29 and 35 from the [Law Revision Commission slip opinion](https://cnmilaw.org/pdf/supreme/2025-MP-06.pdf). Court text only, extracted with `tools/build_practice12.py`. Compare the certified opinion. Six recent Public Auditor summaries (2025-01 through 2025-05 and 2026-01) were also checked. A staff lawyer signing a summary does not establish that the requester was a lawyer seeking professional guidance. No summary is reproduced.

## Opinion source review

[Commonwealth v. Torres, 2025 MP 6](https://cnmilaw.org/pdf/supreme/2025-MP-06.pdf) — Trace each prosecutor’s access to privileged information, reporting line and disqualification. Compare the evidence of screening for other lawyers in ¶¶ 28–29 and 35. Obtain the certified decision and signed Rule 5(d) order. No local lawyer advisory was verified.

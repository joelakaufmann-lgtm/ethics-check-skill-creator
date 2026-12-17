# Louisiana build notes

**Complete by category, December 16, 2026.** This describes coverage of conduct, admission, discipline and ethics opinions. The conduct PDF is dated **May 10, 2023**. Verify intervening orders and the versions governing the relevant events.

## Sources and limitations

- [Conduct rules](references/rpc.md). The [Supreme Court directory](https://www.lasc.org/Supreme_Court_Rules) linked the [Louisiana Attorney Disciplinary Board publication](https://www.ladb.org/docs/Publication/ROPC/ROPC.pdf). A new download matched the December 9 PDF byte for byte. All 62 rule numbers agree with the table of contents, including deleted 2.2 and reserved 7.3. The publication contains no comments.
- [Admission and education](references/admission-discipline.md). [Rule XVII](https://www.lasc.org/Supreme_Court_Rules?p=RuleXVII) §§ 1–16 and appendix text replace the 2015 pro hac vice excerpt. Obtain the linked Part C form separately. [Rule XVIII](https://www.lasc.org/Supreme_Court_Rules?p=RuleXVIII) §§ 1–6 address enrollment and status. Check automatic list numbering in § 5 in the original. [Rule XXX](https://www.lasc.org/Supreme_Court_Rules?p=RuleXXX) includes CLE rules 1–7 and accompanying regulations, including changes effective January 1, 2026.
- [Disciplinary procedure](references/disciplinary-procedure.md). [Rule XIX](https://www.lasc.org/Supreme_Court_Rules?p=RuleXIX) includes 39 section headings through § 32, the August 27, 2026 sanctions commentary and appendices A–E. See Appendix A Rule 9(e) for the September 30, 2026 amendment. Appendix C's last amendment note lacks a closing bracket on the Court page. Appendix E is a blank form extracted with Poppler. Use the original PDF for filing.
- [LSBA](https://www.lsba.org/Members/EthicsAdvisory.aspx). The December 9, 2026 [index](references/opinions-index.md) and [texts](references/opinions-full.md) contain the 22 public opinions listed, 2005–2021. The list supplies no withdrawal history and omits the rules line for the two newest entries. Its last number is 21-LSBA-RPCC-22 while the opinion prints 21-RPCC-22. The entries for 07-LSBA-RPCC-013 and 12-LSBA-RPCC-019 retain repeated wording from the list. Check the current rules and opinion status. Private advice is excluded.

## Collection and reproduction

The Court's public rules and blank form were obtained directly. Its robots address returned 404 and no restriction on these publications was identified. The Board publishes the conduct rules. The December 9 LSBA [disclaimer](https://www.lsba.org/NewsAndPublications/Disclaimers.aspx) review identified no reuse restriction. The Association permits citation of public opinions and describes them as nonbinding. The original PDFs were extracted with pdftotext -layout. The conduct rule extraction removes recurring page footers and adds navigation headings.

No express license to redistribute third-party materials was identified. The software license supplies no additional rights. Retain issuer attribution and switch to links if an issuer objects.

## Reproduction

The December 16 court references identify each URL, filename and SHA-256. For HTML, save the rendered body.innerText in UTF-8 without an added newline. The builder verifies the original digest, strips the menu and footer, normalizes spaces and adds navigation headings. Use the original for automatic list markers, attachments and layout. The December 9 opinion list file lsba_eth.html has SHA-256 3a2f9421f78b1d5653a377f6ea8c91b5f47aaacf1c60d6ab04874902c9e741b9.

Use tools/build_la.py with la_rpc.pdf, lsba_eth.html, ops/*.pdf and court-20261216/ (xvii.txt, xviii.txt, xxx.txt, xix.txt, appendixA.txt through appendixD.txt and appendixE.pdf) in the private source folder. tools/build_south.py handles the new court publications. Supply that source folder and a separate references output folder to the builder. Regenerate SKILL.md from tools/jurisdictions/la.py using tools/build_skillmd.py. For verification use tools/replay.py with the archive root and la. The tests cover reference structure and selected issue paths. No independent legal review, exhaustive order search or live case history check was performed.

## December 16, 2026 source check

[Supreme Court Rule XIX](https://www.lasc.org/Supreme_Court_Rules?p=RuleXIX) — Start with the specific Rule XIX proceeding and its appendix. Confirm any later orders against the May 2023 conduct edition and check the citation and date of each advisory opinion.

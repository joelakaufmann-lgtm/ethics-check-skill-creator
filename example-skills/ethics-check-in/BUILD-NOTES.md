# ethics-check-in — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_in.py`, `tools/jurisdictions/in.py`). **Status: Complete.** Full texts cover conduct, discipline, admission and ethics opinions. This measures category coverage. Check the limits below for omitted series and updates.

## December 16, 2026 review

Reconciled all 13 Commission opinions against the official list and checked educational waiver and CLE provisions against two 2026 orders. The ISBA directory, subject index and a self-reporting example are external research leads only. Its separate opinion series remains outside this snapshot.

The five base references were reproduced byte-for-byte from the December archive before updating their coverage notes. The builders now include the updated notes. The analysis and source links in `references/series-review.md` are separately maintained.

## Sources

| Reference file | Source | Method | Contents |
|---|---|---|---|
| `references/rpc.md` | Indiana Rules of Court, "Indiana Rules of Professional Conduct", https://rules.incourts.gov/Content/prof-conduct/default.htm . Contents page: "Adopted, Effective January 1, 1987; Updated, Effective October 1, 2024" | One page per rule, saved by scripted download and converted to text | Preamble, Scope, 60 rules (1.0 through 8.5; Rule 6.6 reserved) with comments, and "Use Of Non-Lawyer Assistants" (63 pages) |
| `references/disciplinary-procedure.md` | Same site, "Indiana Rules for Admission to the Bar and the Discipline of Attorneys", Rule 23, https://rules.incourts.gov/Content/admission-discipline/rule23/current.htm . Set contents page: "Updated, Effective August 1, 2026" | Same | Rule 23 contents page and its five parts, Sections 1 through 30 |
| `references/admission-discipline.md` | Same rule set, https://rules.incourts.gov/Content/admission-discipline/default.htm | Same | Rules 1 through 22 and 24 through 31, plus the continuing legal education guidelines page and the Judges and Lawyers Assistance Program guidelines page (39 pages) |
| `references/opinions-full.md`, `references/opinions-index.md` | Indiana Supreme Court Disciplinary Commission advisory opinions, https://www.in.gov/courts/ojar/attorney-resources/opinions | One PDF per opinion, `pdftotext -layout`; number, date and subject from the list page | 13 opinions, #1-18 through #2-25 |

The rules site's home page states: "The rules published here are current as of August 1, 2026."

## Rights check (2026-12-09), and one open question

- The rules are rules of the Indiana Supreme Court, published by the Court.
- The advisory opinions are issued by the Indiana Supreme Court Disciplinary Commission, an agency of the Court. The list page and the opinions carry no reuse restriction.
- **Open question about the download method.** The rules site (rules.incourts.gov) has no robots file (the address returns "not found") and its pages show no terms or copyright notice. It also offers each rule set as a Word and a PDF download. After the pages had been saved, the Indiana courts' "Online Services Terms of Use" (https://www.in.gov/courts/policies/tou) was read. It governs "online applications" at several addresses, one of which is "incourts.gov", and it forbids automated collection of content and copying beyond ordinary use of an application. Whether those terms reach the published court rules at rules.incourts.gov is not clear from their text. The 110 rule pages were saved by script before those terms were read. **A maintainer should decide** whether to keep this copy or to rebuild it from the PDF the site offers for download through a browser (see the report for the addresses). No further scripted requests were made to that site after the terms were read.
- The December 9 extraction excluded the Indiana State Bar Association. The December 16 review adds external pointers only. No additional automated collection from the rule site was performed.

## Known gaps and cautions

1. **No Indiana State Bar Association Legal Ethics Committee opinions.** A separate series from a voluntary bar; terms unknown.
2. Judicial ethics advisory opinions and attorney disciplinary orders are not on file.
3. The Rules of Professional Conduct contents page is dated October 1, 2024, while the site as a whole says August 1, 2026; individual rules show their own effective dates. For the two admission orders checked, see `references/series-review.md`.
4. Three rule headings print without a period after the number ("Rule 5.7 Responsibilities ...", "Rule 6.5 ...", "Rule 6.7 ..."); they are kept as printed.
5. Admission and Discipline Rule 25 (judicial disciplinary proceedings) and Rule 28 (judicial education) are included because they are part of the same rule set.
6. Tables on the pages are shown with cells joined by " | ".
7. Opinion text comes from PDF layout extraction; footnotes sit where the page puts them.
8. Not on file: Indiana Code provisions, other rule sets, case law.

## Verification

- Every link on each contents page was matched to a saved page, and each page's heading was matched to the contents entry (63 conduct pages; 45 admission and discipline pages including the Rule 23 parts).
- Rule 23: 30 section headings found in the five part pages, matching Sections 1 through 30 of its contents page.
- 13 opinions on the list, 13 PDFs, 13 sections, 13 index rows; each PDF's text contains its own opinion number.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison with the site's PDF edition of the rules; comprehensive comparison with every rule order.

## December 16, 2026 source check

[Disciplinary Commission opinion list](https://www.in.gov/courts/ojar/attorney-resources/opinions) — All 13 Commission identifiers match the court list. Confirm the issuer before applying those opinions. For an ISBA citation, use the separate Legal Ethics Committee index and obtain the text independently.

## December 20, 2026 source review

**Comparison.** [Commission directory](https://secure.in.gov/courts/ojar/attorney-resources/opinions) — All 13 Commission numbers match the local index, from 1-18 through 2-25. Look up flat fee arrangements under 2-25. Preserve the Commission’s advisory status and keep the ISBA and judicial series separate.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 361 |
| Current clients | [Rule 1.7](references/rpc.md) · line 437 |
| Safekeeping | [Rule 1.15](references/rpc.md) · line 987 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Indiana Trial Rule 26](https://rules.incourts.gov/Content/trial/rule26/current.htm) — For an accidental production, use Trial Rule 26(B)(5)(b) with Evidence Rule 502(b). Record the preventive steps and how quickly the error was corrected.

Replayed the saved court pages and Commission materials. Court-site terms remain unresolved for automated collection. The additional discovery and evidence texts are Descrybe transcriptions of the published rules. Check the originals for quotations.

[December 20 comparison and supplementary sources](references/source-review.md) · Separate the effect of a private agreement from an agreement incorporated into a court order. Verify the effective date of the forum’s rule and the underlying privilege before assuming any protection.

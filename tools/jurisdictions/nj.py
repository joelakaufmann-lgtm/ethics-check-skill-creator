"""Data for example-skills/ethics-check-nj/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='New Jersey',
    xx='nj',
    desc='New Jersey legal-ethics analyst. Applies the New Jersey Rules of Professional Conduct (RPC 1.0 through RPC 8.5, with history notes and the Official Comments that accompany some rules). IMPORTANT: the rule text came through the Descrybe connector on 2026-12-09, not from the official njcourts.gov page, and is unconfirmed: it was not compared against the official text and no effective-date check was run. Discipline rules (R. 1:20), admission rules and ethics opinions are not bundled; the skill points to them. Does not treat ABA Model Rules as primary New Jersey authority. TRIGGERS: New Jersey ethics, NJ RPC, Rules of Professional Conduct, RPC 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.13 litigation control group, 1.15, 1.18, 3.3, 4.2, 4.4, 5.5, 7.1, 7.3, 7.5, 8.3, 8.4, confidentiality, conflict of interest, screening, public entity consent, trust account, fee agreement, attorney advertising, reporting misconduct.',
    grounding='the New Jersey Rules of Professional Conduct (RPC), in a copy obtained through the Descrybe legal research connector and not yet confirmed against the official page',
    status="**Materials status.** On file: the New Jersey Rules of Professional Conduct, 57 rule documents (RPC 1.0 through RPC 8.5), with history notes and the Official Comments that accompany 10 of them. **The text was obtained through the Descrybe legal research connector on 2026-12-09 because the official page, https://www.njcourts.gov/attorneys/rules-of-court , refuses scripted access. It was not compared against the official page and no effective-date check was run. Confirm the wording at that address before quoting any rule, and say so in every answer that quotes one.** **Not on file:** the discipline rules (R. 1:20), admission and practice rules, recordkeeping rule R. 1:21-6, every ethics opinion, and other case law.",
    hierarchy="""1. **Supreme Court of New Jersey** decisions interpreting the rules. See `references/court-review.md` for two unconfirmed judicial copies. Verify the originals before citing.
2. **New Jersey Rules of Professional Conduct (RPC)** with history notes and Official Comments: `references/rpc.md`. Unconfirmed connector copy; see the header of that file.
3. **Court rules on discipline, admission, practice and recordkeeping.** Not on file; see `references/disciplinary-procedure.md` and `references/admission-discipline.md`.
4. **New Jersey ethics opinions.** **None are bundled**, and the issuing bodies were not confirmed in this build; see `references/opinions-index.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where New Jersey is silent or ambiguous. New Jersey's text differs from the Model Rules in many places, and most New Jersey rules carry no comment.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | New Jersey Rules of Professional Conduct, 57 rule documents with history notes and Official Comments. Connector copy, not confirmed against the official page. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: what is not on file and where it is published. | Admission, practice, recordkeeping and trust-account questions. |
| `disciplinary-procedure.md` | Status note: discipline rules are not on file. | Grievance and discipline questions. |
| `court-review.md` | Supreme Court review of Opinion 635 and Docket 22-95. | Read the two court modifications together and check the distinction between endorsement and fee deduction. |
| `opinions-index.md` | Where to start looking for opinions. No opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""For Opinion 635 and Docket 22-95 use `court-review.md` to check what the Supreme Court modified, vacated or sustained. Verify the reporter independently. Read the two court modifications together and check the distinction between endorsement and fee deduction. Original committee texts remain separate. No ethics opinions are bundled, and this build did not confirm which bodies issue them. Open `opinions-index.md`. Say plainly that an opinion may address the question and must be found and read at the official source. Never state the number, date or holding of an opinion from memory. The rule text itself names a "Committee on Attorney Advertising" (RPC 7.1(b), RPC 7.3) and cites "In re ACPE Opinion 705" (comment under RPC 1.11); treat those as pointers only.""",
    committee_short='the responsible New Jersey advisory committee (not confirmed in this build; see `opinions-index.md`)',
    report_rule='RPC 8.3',
    citations="""- **Rules:** `RPC 1.7(a)`, the form the rules themselves use; in documents for other jurisdictions add "N.J." before it.
- **Court rules:** `R. 1:21-6`, the form the rules themselves use (not on file; read at the source before citing).
- **Ethics opinions:** only after reading the opinion at the source; no citation form was confirmed in this build.""",
    specific="""Each point below is a pointer to text in `rpc.md`. Read the text before stating the rule, and remember that the copy is unconfirmed.

- **RPC 1.1 (Competence)** is framed as gross negligence and a "pattern of negligence or neglect".
- **RPC 1.2(d)** has a paragraph on counseling a client about "New Jersey’s marijuana laws".
- **RPC 1.5(b)** requires the basis or rate of the fee to be "communicated in writing to the client"; its history note records an amendment effective April 1, 2025.
- **RPC 1.6(b)** says a lawyer "shall reveal" information to the proper authorities in the listed cases; paragraph (d) lists permissive disclosures; paragraph (e) defines reasonable belief for the rule. Two Official Comments follow.
- **Public entities.** RPC 1.7(b)(1) says "a public entity cannot consent to any such representation"; RPC 1.8(m) and RPC 1.9(d) have similar sentences.
- **RPC 1.8(k)** (sexual relations with a client) is recorded as added July 23, 2026 to be effective September 1, 2026; RPC 1.8(l) covers lawyers employed by a public entity.
- **Screening.** "Screened" is defined in RPC 1.0(l) by reference to RPC 1.10(f); see RPC 1.10(c), RPC 1.9(b), RPC 1.11(c), RPC 1.12(b) and RPC 1.18(c).
- **Litigation control group.** RPC 1.13(a) defines it; RPC 4.2 and RPC 4.3 apply it, with Official Comments to RPC 4.2.
- **RPC 1.15** requires records to be preserved "for a period of seven years" and compliance with R. 1:21-6 ("Recordkeeping"), which is not on file.
- **RPC 1.16(d):** "No lawyer shall assert a common law retaining lien."
- **RPC 2.2** is "(Reserved)".
- **RPC 3.4(g)** addresses criminal charges used "to obtain an improper advantage in a civil matter"; **RPC 3.5(d)** addresses discussions about a judge's post-retirement employment.
- **RPC 4.4(b)** covers documents "inadvertently sent" and "wrongfully obtained"; the Official Comment discusses metadata.
- **RPC 5.1(a) and RPC 5.3(a)** place duties on the law firm or organization itself; **RPC 5.1(d)** restricts political contributions while a municipal court judge is associated with the firm.
- **RPC 5.5(b) and (c)** set the conditions for lawyers not admitted in New Jersey.
- **Advertising.** RPC 7.1(a)(3) (comparisons and the required disclaimer), RPC 7.1(b) (Committee on Attorney Advertising), RPC 7.2(b) (retain copies "for three years"), RPC 7.3(b)(4) and (5) (mass-disaster events; letters marked "ADVERTISEMENT"), RPC 7.5 (firm names and trade names, with two Official Comments).
- **RPC 8.3(d)** carves out knowledge obtained through a Lawyers Assistance Program.
- **RPC 8.4(g)** covers bias or discrimination "in a professional capacity"; its history note records an amendment effective April 1, 2025, and a long Official Comment follows.
- **Comments.** Only 10 of the 57 rule documents carry a comment. Do not supply ABA comments as if they were New Jersey's.""",
    currency='Rules of Professional Conduct: text obtained through the Descrybe legal research connector on 2026-12-09; it carries no edition date, was not compared against the official page, and no effective-date check was run. The latest amendment recorded in the bundled history notes is "July 23, 2026 to be effective September 1, 2026" (RPC 1.8 and RPC 1.13). Discipline rules, admission rules and opinions: none bundled.',
)

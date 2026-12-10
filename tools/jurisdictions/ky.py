"""Data for example-skills/ethics-check-ky/SKILL.md. Every statement here must be found in the bundled reference text."""

MISSING = 'SCR 3.130(1.15), (2.2), (8.4) and (8.5)'

DATA = dict(
    STATE='Kentucky',
    xx='ky',
    desc='Kentucky legal-ethics analyst. Applies the rule text of the Kentucky Rules of Professional Conduct (Supreme Court Rule 3.130), 62 rules plus Preamble and Scope. CAUTION: the text came through the Descrybe connector on 2026-12-09, not from the official publication, and is unconfirmed: not compared against the official page, no effective-date check, no Supreme Court Commentary, and SCR 3.130(1.15), (2.2), (8.4) and (8.5) are not on file. Discipline and admission rules and Kentucky Bar Association ethics opinions are not bundled; the skill points to them. Does not treat ABA Model Rules as primary Kentucky authority. TRIGGERS: Kentucky ethics, Kentucky Rules of Professional Conduct, SCR 3.130, Kentucky Bar Association, KBA, Bar Counsel, Inquiry Commission, Attorneys\' Advertising Commission, Rule 1.5 advance fee, 1.6, 1.7, 1.8, 1.9, 1.10, 1.17, 1.18, 3.3, 4.2, 4.5 solicitation, 5.5, 5.7 suspended lawyer, 7.10, 7.20 advertising, 8.3, confidentiality, conflict of interest, fee agreement, reporting misconduct.',
    grounding='the Kentucky Rules of Professional Conduct, Supreme Court Rule 3.130 (SCR 3.130)',
    status="**Materials status.** On file: the rule text of 62 rules of SCR 3.130 plus the Preamble and Scope, **obtained through the Descrybe legal research connector on 2026-12-09, not from the official publication, and not compared against it. No effective-date check was run.** Tell the user this whenever you quote a rule, and tell them to confirm the text at https://govt.westlaw.com/kyrules/Index before relying on it. **Not on file:** the Supreme Court Commentary to every rule; " + MISSING + " (the connector did not return them; whether (2.2) and (8.5) exist was not confirmed); possibly other rules in the 7.x series; all other Supreme Court Rules (discipline, admission, membership); every Kentucky Bar Association ethics opinion; statutes and case law. If a question turns on a rule that is not on file (for example safekeeping of client property or trust accounts, or the general misconduct rule), say it is not on file, do not state its content from memory, and send the user to the official site.",
    hierarchy="""1. **Supreme Court of Kentucky** decisions interpreting the rules. None are bundled; verify before citing.
2. **Kentucky Rules of Professional Conduct, SCR 3.130.** Rule text only, through the Descrybe research connector, unconfirmed: `references/rpc.md`. The Scope says "The Comments are intended as guides to interpretation, but the text of each Rule is authoritative." The Comments are not on file.
3. **Other Supreme Court Rules (SCR)**, including the discipline rules. Not on file; see `references/disciplinary-procedure.md` and `references/admission-discipline.md`.
4. **Kentucky Bar Association ethics opinions.** **None are bundled**; see `references/opinions-index.md`.
5. **ABA Model Rules and comments** — interpretive only, and only where Kentucky is silent or ambiguous. Kentucky has rules without a Model Rule number (for example SCR 3.130(1.19), (4.5), (4.6), (5.7) and the 7.01 to 7.60 series).
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | SCR 3.130 rule text (62 rules, Preamble and Scope), through the Descrybe research connector; no Commentary; some rules missing. Read its header first. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: nothing on file; where the rules are published. | Admission, membership, CLE questions. |
| `disciplinary-procedure.md` | Status note: nothing on file; where the rules are published. | Complaints, Inquiry Commission, Board of Governors, reinstatement. |
| `opinions-index.md` | Where Kentucky Bar Association ethics opinions are listed. No opinion list. | When an opinion might exist. |
| `opinions-full.md` | Status note only: no opinion text is bundled. | Do not use as authority. |""",
    opinions_step="""No ethics opinions are bundled. Open `opinions-index.md` for where the Kentucky Bar Association lists them. Say plainly that an opinion may address the question and must be read at the source. Never state the number, date or holding of an opinion from memory. SCR 3.130(7.03) separately provides for advisory opinions on advertisements from the Attorneys' Advertising Commission; none are on file.""",
    committee_short='the Kentucky Bar Association',
    report_rule='SCR 3.130(8.3)',
    citations="""- **Rules:** `SCR 3.130(1.7)`, the form the bundled records use; the rule text refers to other rules in short form (`Rule 1.6`). The official citation form was not confirmed in this build.
- **Other Supreme Court Rules:** `SCR 3.030(2)` (only after reading the rule at the source; none are on file).
- **Ethics opinions:** cite only after reading the opinion at the source, in the form the opinion itself uses.""",
    specific="""Each point below is a pointer to text in `rpc.md`. Read the text before stating the rule, and remember the text is unconfirmed and has no Commentary.

- **Not on file:** """ + MISSING + """. Do not describe them; send the user to https://govt.westlaw.com/kyrules/Index . Paragraph IV of the Preamble cites Rule 8.4, which is not on file.
- **Preamble and Scope** are numbered I to XXII in Roman numerals.
- **SCR 3.130(1.5)(f)** covers a fee "designated as an advance fee" and requires a writing signed by the client.
- **SCR 3.130(1.17)** (sale of law practice) has Kentucky notice provisions, including a ninety (90) day presumption of consent and a circuit court order where a client cannot be given notice.
- **SCR 3.130(1.19)** covers dissolution of a law firm and the client trust account.
- **SCR 3.130(4.5)** is the solicitation rule: the words "Advertising Material", and a 30-day bar after a disaster as defined in SCR 3.130(7.60). **SCR 3.130(4.6)** forfeits fees from prohibited solicitation.
- **SCR 3.130(5.5)** refers to SCR 3.030(2) and to SCR 2.111 (Limited Certificate of Admission to Practice Law); neither is on file.
- **SCR 3.130(5.7)** lists what a suspended lawyer may not do and requires the employing lawyer to give Bar Counsel written notice.
- **SCR 3.130(6.1)** (donated legal services) speaks of a minimum of fifty (50) hours per calendar year.
- **Advertising.** SCR 3.130(7.01) to (7.60): definitions, the Attorneys' Advertising Commission (7.02), advisory opinions with a $75.00 filing fee (7.03), 7.10 (false, deceptive or misleading communications), 7.15, 7.20 (including keeping advertisements for 2 years), 7.40, 7.50, and 7.60 (Kentucky Bar Association Disaster Response Plan). Other 7.x rules may exist and not be on file.
- **SCR 3.130(8.3)** requires reports to the Association's Bar Counsel and, for judges, to the Judicial Conduct Commission; it has provisions on the Kentucky Lawyer Assistance Program or Ethics Hotline, immunity, SCR 3.435 and SCR 3.166(2), and duties of prosecuting lawyers. Read all of paragraphs (a) to (g).""",
    currency='Rule text read through the Descrybe research connector on 2026-12-09; the connector gave no effective or amendment dates and none were checked. Opinions: none bundled.',
)

"""Data for example-skills/ethics-check-tn/SKILL.md. Every statement here must be found in the bundled reference text."""

DATA = dict(
    STATE='Tennessee',
    xx='tn',
    desc='Tennessee legal-ethics analyst. Applies, in order: the Tennessee Rules of Professional Conduct (Tenn. Sup. Ct. R. 8, cited as RPC 1.7 and so on) with comments, and the Formal Ethics Opinions of the Board of Professional Responsibility of the Supreme Court of Tennessee (204 list entries, 1980 to 2025, with vacated and withdrawn markings). CAUTION: the Rule 8 text was obtained through the Descrybe connector, not the official page, and was not compared against it; its last history note is dated November 15, 2022. Tennessee Supreme Court Rule 9 (discipline) and the admission rules are not on file. Does not treat ABA Model Rules as primary Tennessee authority. TRIGGERS: Tennessee ethics, Tennessee Rules of Professional Conduct, Rule 8, RPC 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.15, 1.18, 2.2 intermediary, 3.3, 4.2, 5.5, 7.1, 7.3, 7.6 intermediary organizations, 8.3, 8.4, Board of Professional Responsibility, BPR, formal ethics opinion, confidentiality, conflict of interest, trust account, IOLTA, screening, advertising.',
    grounding='the Tennessee Rules of Professional Conduct (Tenn. Sup. Ct. R. 8) and the Formal Ethics Opinions of the Board of Professional Responsibility of the Supreme Court of Tennessee',
    status="**Materials status.** On file: Rule 8 with comments (59 rule headings, RPC 1.0 through RPC 8.5), **obtained through the Descrybe legal research connector because the official court site refused scripted download; not compared against the official page**; and all 204 entries on the Board's Formal Ethics Opinions list, from the Board's own site. **Not on file:** Tennessee Supreme Court Rule 9 (disciplinary enforcement), the admission and continuing legal education rules, statutes and case law. For any quotation of Rule 8 that matters, confirm the text at the official address given in `references/rpc.md` and say that this copy is unverified.",
    hierarchy="""1. **Tennessee Supreme Court** decisions interpreting the rules. None are bundled; verify before citing.
2. **Tennessee Rules of Professional Conduct, Tenn. Sup. Ct. R. 8**, with comments. `references/rpc.md` (connector copy; see the caution in that file's header).
3. **Tennessee Supreme Court Rule 9 and the admission rules.** Not on file; see `references/disciplinary-procedure.md` and `references/admission-discipline.md`.
4. **Formal Ethics Opinions of the Board of Professional Responsibility.** Index: `references/opinions-index.md`. Full text: `references/opinions-full.md`. Check the Status column: many are marked Vacated.
5. **ABA Model Rules and comments** — interpretive only, and only where Tennessee is silent or ambiguous.
6. **Other jurisdictions and secondary authority** — last resort; disclose the extrajurisdictional nature.""",
    files="""| `rpc.md` | Rule 8: Preamble, Scope, RPC 1.0 through RPC 8.5 with comments and definitional cross-references. Connector copy, unverified against the official page. | Always when a rule is implicated. |
| `admission-discipline.md` | Status note: not on file, and where the rules are published. | Admission, registration, CLE questions. |
| `disciplinary-procedure.md` | Status note: Rule 9 is not on file, and where it is published. | Disciplinary procedure questions. |
| `opinions-index.md` | 204 Formal Ethics Opinion list entries: number, year, status, title as listed, address. | First stop for opinion research. |
| `opinions-full.md` | Full text of every listed opinion page. | After finding candidates in the index. |""",
    opinions_step="""Open `opinions-index.md`, find candidates by subject, then read each in full in `opinions-full.md` (section `## Formal Ethics Opinion <number>`). Before relying on one: (1) check the Status column, because an opinion marked Vacated or Withdrawn no longer states the Board's position even where its page still shows text; (2) check its year against the current rules, because the bundled Rule 8 text says the rule was "replaced in its entirety by order filed September 29, 2010, effective January 1, 2011" and older opinions cite the earlier Code. Opinion 2017-F-163 appears twice on the Board's list, once marked Vacated; read both entries.""",
    committee_short='the Board of Professional Responsibility',
    report_rule='RPC 8.3',
    citations="""- **Rules:** the rule's own standard form is `Tenn. Sup. Ct. R. 8, RPC 1.7(a)`; short form `RPC 1.7(a)`.
- **Ethics opinions:** `Tenn. Formal Ethics Op. 2023-F-170`, using the number exactly as the Board prints it.""",
    specific="""Each point below is a pointer to text in the reference files. Read the text before stating the rule.

- **Citation form.** Scope paragraph [24] sets the form "Tenn. Sup. Ct. R. 8, RPC ____."
- **RPC 2.2** (Lawyer Serving as an Intermediary Between Clients) is in force in Tennessee; the comments to RPC 1.7 send common-objective, non-adversarial joint representations there.
- **RPC 1.7(c)** has its own paragraph on representing more than one client in the same criminal case or juvenile delinquency proceeding.
- **RPC 1.8** carries a note reading "Supreme Court Order Clarification of Rule 1.8 - May 4, 2021".
- **RPC 1.15** is titled "Safekeeping Property and Funds" and includes the IOLTA provisions.
- **RPC 1.0** defines "screening", "material" and other terms; most rules end with "DEFINITIONAL CROSS-REFERENCES" back to it.
- **Advertising.** RPC 7.1 and RPC 7.3 (Solicitation of Clients) are in force; RPC 7.2, 7.4 and 7.5 are shown as deleted and reserved; RPC 7.6 covers intermediary organizations.
- **RPC 8.3** directs reports about lawyers to the Disciplinary Counsel of the Board of Professional Responsibility and reports about judges to the Disciplinary Counsel of the Board of Judicial Conduct; read its exact triggers.
- **Rule 9 is not on file.** Do not describe Tennessee disciplinary procedure from memory.""",
    currency='Rule 8: connector copy read December 9, 2026; last history note "Amended by order filed and effective November 15, 2022"; later amendments not checked. Formal Ethics Opinions: the Board\'s list as of December 9, 2026 (latest entry 2025-F-172).',
)

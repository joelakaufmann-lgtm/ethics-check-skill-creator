# Source Materials Checklist

Before building an `ethics-check-<state>` skill, confirm the user can supply each of these five categories. All five should come from the jurisdiction's official publications — not law-firm write-ups, study aids, or Wikipedia.

## The five always-needed categories

### 1. Rules of Professional Conduct (RPC)

The state's operative body of lawyer-discipline rules.

- Most states have adopted the ABA Model Rules with local amendments.
- **California** uses its own Rules of Professional Conduct (renumbered 2018 to align partially with ABA numbering, but with significant substantive divergence) plus the **State Bar Act** (Cal. Bus. & Prof. Code §§ 6000 et seq.).
- **New York** uses the Rules of Professional Conduct codified at 22 NYCRR Part 1200.
- **Texas** uses the Texas Disciplinary Rules of Professional Conduct (TDRPC), published as part of the State Bar Rules.
- **D.C.** uses the D.C. Rules of Professional Conduct.
- Output file: `references/rpc.md`

### 2. Supreme Court / Bar admissions, discipline, and trust account rules

Usually published separately from the RPC.

- **Nevada**: Nevada Supreme Court Rules Part III (SCR 39–119, 49, 49.1, 49.2, 42, 73, 78.5, 79, etc.).
- **California**: California Rules of Court Title 9 (Rules on Law Practice, Attorneys, and Judges) + State Bar Rules + State Bar Act.
- **Utah**: Utah Supreme Court Rules of Professional Practice (Rules 14-100 et seq.), including Rule 14-111 (IOLTA).
- **Arizona**: Arizona Supreme Court Rule 31 et seq., Rule 41 (duties), Rule 43 (trust account), Rule 48 (admissions).
- **Texas**: Texas Rules of Disciplinary Procedure + Texas State Bar Rules.
- **Florida**: Rules Regulating the Florida Bar (Chapters 1–5) — RPC is Chapter 4.
- **New York**: 22 NYCRR Parts 1200 (RPC), 1240 (discipline), 1210 (IOLA), 1500 (CLE); Judiciary Law articles.
- Output file: `references/admission-discipline.md`

### 3. Disciplinary Rules of Procedure

The procedural rules governing bar complaints, grievance panels, disciplinary boards, and appeals.

- Often a standalone document; sometimes integrated into the court rules.
- **California**: State Bar Court Rules of Procedure.
- **Nevada**: Disciplinary Rules of Procedure (Amended 11/2/2023) + Standing Committee Rules of Procedure (2021).
- **Texas**: Texas Rules of Disciplinary Procedure.
- **Florida**: Rule Regulating the Florida Bar Chapter 3 (Rules of Discipline).
- Output file: `references/disciplinary-procedure.md`

### 4. State bar Formal Ethics Opinions

Advisory opinions issued by the state bar's ethics committee. Usually numbered, usually with year.

- **Nevada**: State Bar of Nevada Standing Committee on Ethics and Professional Responsibility, Formal Opinions 1–61 (1986–2025) plus pre-1986 compilation.
- **California**: State Bar of California Standing Committee on Professional Responsibility and Conduct (COPRAC), Formal Opinion numbers; plus local bar opinions (LACBA, BASF, SDCBA).
- **Utah**: Utah State Bar Ethics Advisory Opinion Committee opinions.
- **Arizona**: Arizona State Bar Committee on the Rules of Professional Conduct Ethics Opinions.
- **Texas**: Professional Ethics Committee for the State Bar of Texas opinions (Op. 1–700+).
- **Florida**: The Florida Bar Ethics Opinions (usually cited "Op. 73-1", "Op. 21-1", etc.).
- Output files: `references/opinions-index.md` and `references/opinions-full.md`

### 5. Controlling case law summary (optional but preferred)

Not always packaged in the bundle, but include a short list of the jurisdiction's leading cases on the key topics (confidentiality, conflicts, trust accounts, disqualification, UPL). If the user can't provide cases, instruct the generated skill to hand off to `research-assistant` (Lexis+) whenever a case-law answer is needed.

- This is usually embedded in SKILL.md rather than its own reference file.

## Canonical public sources (for user self-collection)

If the user does not have a bundle, point them to:

| Category | Default source |
|---|---|
| State RPC | State supreme court website or state bar website |
| Admissions/discipline rules | State supreme court website |
| Disciplinary procedure | State supreme court or state bar discipline section |
| Ethics opinions | State bar ethics committee page (look for "Ethics Opinions" or "Advisory Opinions") |
| Case law | Lexis+, Westlaw, or the state's court opinion search |

Do not instruct the user to use secondary sources (treatises, CLE outlines, Wikipedia) as source text. Those can inform the topical index, but the rule and opinion text must come from the official publication.

## Pre-run confirmation

Before extraction, confirm with the user:

1. Which of the five categories is present?
2. For any missing category, proceed with a gap or pause?
3. Are there state-specific supplemental materials (e.g., California's State Bar Act; New York's Judiciary Law §§ 474, 478, 484; Texas's Government Code Chapter 81) that should be included?
4. Have any rules been recently amended? Use the most current version.

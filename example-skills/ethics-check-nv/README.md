# Nevada Ethics Check

A Claude-based research tool that triages Nevada professional-responsibility questions against the Nevada Rules of Professional Conduct (NRPC), Nevada Supreme Court Rules (SCR), the Disciplinary and Standing Committee Rules of Procedure, and Nevada Formal Ethics Opinions.

---

## Important: Read Before Use

### This Is Not Legal Advice

This tool is software. It is not legal advice, and using it does not create an attorney-client relationship with the author, contributors, or any affiliated party. The tool's output is a triage aid for the lawyer using it — it does not replace independent professional judgment, primary-source verification, or consultation with qualified counsel. If you are not certain whether a contemplated course of conduct complies with Nevada's professional-responsibility regime, do not act in reliance on this tool's output. Consult Nevada bar counsel, the State Bar of Nevada's Ethics Hotline, or qualified outside counsel.

### Research and Development Status

This project is published for research and development purposes only. It is not a production-grade compliance product. The rules, statutes, and ethics opinions it relies on continue to evolve, and the codebase, prompts, and authority snapshot are subject to change without notice. Do not rely on it as a system of record, a compliance control, or a substitute for any element of a law firm's professional-responsibility program.

---

## Recommended Deployment: Run Locally as a Claude Code Skill

The strongly recommended deployment model is to run this tool **locally**, installed as a Claude Code skill on a workstation you control, against a Claude model accessed under terms that meet your firm's confidentiality and data-handling requirements (for example, an enterprise tier with a no-training agreement, or a deployment that runs entirely within your organization's environment).

Local execution as a Claude Code skill keeps the prompt assembly, tool invocations, and any working files on the user's machine, narrows the surface where sensitive content is exposed, and lets the user (and the user's firm) audit and control what leaves the workstation.

### Do Not Enter Personal, Client, or Privileged Information

Regardless of how you deploy the tool, **do not enter personally identifiable information, client identifiers, matter-specific facts, privileged communications, work product, or any other confidential information** into the tool's prompts. Use generic hypotheticals, placeholders, and abstracted fact patterns instead. The tool is designed to analyze rule-application questions; it does not need real names, account numbers, file numbers, or verbatim communications to do so.

If you need to analyze a real matter, abstract the relevant facts into a generic hypothetical before running the tool, and verify the result against primary authority and, where appropriate, a human ethics consultation.

### Public Cloud Models May Not Be Secure or Confidential

If this tool is run against a public, consumer-tier cloud model — including any general-availability chat product without an enterprise data-handling agreement — the inputs and outputs **may not be secure or confidential**. Consumer-tier cloud models commonly:

- log prompts and responses on the provider's infrastructure;
- may use prompts and responses to improve or train future models, depending on the product tier and the user's settings;
- may be accessible to provider personnel for safety, abuse-monitoring, or quality-assurance purposes; and
- transmit data across networks and jurisdictions outside the user's control.

For Nevada-licensed lawyers, sending client confidences to such a service can implicate NRPC 1.6 (confidentiality of information), NRPC 1.1 (competence, including technological competence), NRPC 5.3 (responsibilities regarding nonlawyer assistance), and the firm's own outside-counsel guidelines and engagement terms. **The user, not the tool, is responsible for ensuring that any model and deployment used with this tool satisfies the user's confidentiality, privilege, and data-protection obligations.**

---

## Scope and Limitations

**Edition warning.** The December 20, 2026 rebuild includes NRPC amendments through October 31, 2025 and SCR amendments through January 20, 2026. Read the [remote practice supplement](references/remote-practice.md) for the December 3, 2026 changes. Check the [order dates and unresolved issues](BUILD-NOTES.md) before applying either compilation. For current matters check the [Nevada Rules of Professional Conduct](https://www.leg.state.nv.us/courtrules/rpc.html) and [Supreme Court Rules](https://www.leg.state.nv.us/courtrules/scr.html) and subsequent court orders before quoting or applying either compilation. The tool is calibrated to Nevada authority; where Nevada is silent, the tool may reference persuasive authority from other jurisdictions or the ABA Model Rules, but those sources are not binding in Nevada. Multi-jurisdictional questions (e.g., SCR 42 pro hac vice, SCR 49.1(1)(h) in-house eligibility, NRPC 5.5 unauthorized practice, NRPC 8.5 disciplinary jurisdiction) require independent consultation of every jurisdiction's authority.

The tool does not perform redaction, conflict-checking, billing review, trust-account reconciliation, or any other compliance function outside rule-application analysis.

---

## Warranty and Liability

The author and contributors disclaim all warranties, express or implied, including any warranty of merchantability, fitness for a particular purpose, accuracy, or non-infringement. The author and contributors accept no liability for any decision made in reliance on the tool's output. See the LICENSE file for the complete terms.

---

## If You Are Unsure

If you are not sure whether a particular question, fact pattern, or prompt is appropriate to run through this tool, do not run it. Consult counsel.

---

## Version

**v2** — Rebuilt December 20, 2026. The original edition was built May 3, 2026.

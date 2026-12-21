"""Render the five Maryland reference files from the reviewed source notes below.

Usage: python3 -I tools/build_md.py <new references directory>
No network or third-party corpus is needed. Keep source-specific dates and pinpoints
with the notes. A refresh requires a new review of the court orders and errata.
"""
from pathlib import Path
import sys

COURT = 'https://www.mdcourts.gov'
ORDER = COURT + '/sites/default/files/rules/order/'
ATTACH = COURT + '/sites/default/files/rules/supporting/'
MSBA = 'https://www.msba.org/site/site/content/Resources-and-Tools-Content/Ethics-Opinions-and-Hotline.aspx'
INDEX = COURT + '/attygrievance/rules'
RECENT = COURT + '/rules/ruleschanges'
STAMP = f"""Reviewed online December 16, 2026. These are original research notes with selected quotations. Check the [Maryland Judiciary’s orders and errata]({RECENT}) and an authorized edition for the relevant date. The review is selective and does not reconcile every amendment."""

RPC = f"""# Maryland Attorneys’ Rules of Professional Conduct · selected provisions

{STAMP}

The [178th order, pp. 6–7]({ORDER}178troparts1x2x3.pdf#page=6) applies the new conduct rules from July 1, 2016. Use the predecessor for earlier conduct, even if discipline follows later. Check numbering in the [Attorney Grievance Commission index]({INDEX}). The Title 19 numbers control these searches. The parenthetical numbers are a convenience.

## Md. Rule 19-301.6 · Confidentiality of information

Read [2016 attachment, pp. 149–150]({ATTACH}178title19chapters100x300.pdf#page=149) for (a) and (b). The historical starting point is information relating to representation, regardless of its source. Check informed consent, implied authority to do the work, or specific permission. Under (b) assess what the attorney reasonably considers necessary. A permission does not by itself compel disclosure.

| Paragraph in this edition | Facts to verify |
|---|---|
| (b)(1) | Reasonable certainty of death or substantial bodily harm. |
| (b)(2) | Prevention of a client crime or fraud, threatened substantial harm to another’s property or financial interests, reasonable certainty and the use of the attorney’s services to advance it. |
| (b)(3) | Prevention, mitigation or repair of such injury from client crime or fraud using the attorney’s services. Establish that it has occurred or is reasonably certain. |
| (b)(4) | Legal advice on the attorney’s own compliance with the rules, court order or other law. |
| (b)(5) | Precisely which attorney-client controversy, defense or proceeding supports the response and how the client or representation is involved. |
| (b)(6) | Identify the actual rule, order or law requiring compliance, its reach and available protections. |

Check 19-301.9(c) for prior clients and 19-301.18 for prospective clients. [214th order, pp. 326–327]({ORDER}ro214.pdf#page=326), effective July 1, 2023, updates references in Comments [2] and [9]. Recheck the terminology in 19-301.0. This table omits commentary and cannot resolve a privilege dispute.

## Md. Rule 19-301.7 · Current clients

Compare the [2016 text, pp. 156–157]({ATTACH}178title19chapters100x300.pdf#page=156) with the [219th order, pp. 141–143]({ORDER}ro219.pdf#page=141), filed November 28, 2023, applicable from January 1, 2024 and to pending actions where practicable.

1. Under (a), check direct adversity between clients. Independently ask whether a significant risk of material limitation arises from duties to another client, a former client, a third person or the attorney’s own interest.
2. If either applies, require all four (b) conditions. The lawyer must reasonably expect competent, diligent work for each affected client. Representation must be legally permitted. One represented client cannot assert a claim against another represented client in the same litigation or other tribunal proceeding. Finally, (b)(4) requires that “each affected client gives informed consent, confirmed in writing.”
3. **Mid-matter change.** If a merger or realignment creates an unexpected conflict, separately consider amended Comment [5]. It calls for a signed waiver from each conflicted client after the informed-consent step to avoid withdrawal in that setting. Do not generalize this comment to every conflict or assume signatures cure a prohibition. Check tribunal approval, withdrawal, former-client confidences and imputation.

## Md. Rule 19-301.15 · Safekeeping property

Use [223rd order, categories 8–13, pp. 2 and 79–81]({ORDER}ro223cats8to13.pdf#page=79), filed November 13, 2024, and the [Office of Bar Counsel notice]({COURT}/sites/default/files/import/attygrievance/pdfs/rule19_301_15changes.pdf). The order sets **July 1, 2025** for this amendment, including pending actions where practicable. Other changes in the same order have a different date.

- (a)–(b) Identify and segregate client and third-party property. Trace funds and records through Chapter 400. Check 19-408(b) before adding lawyer funds.
- (c) The replacement starts “An attorney shall deposit into a client trust account legal fees and expenses that have been paid in advance”. Withdraw only as the fee is earned or the expense incurred. The previous written-consent alternative was removed. A text extraction of the redline can show both alternatives together. Check the notice before quoting.
- (d) Identify all interested persons and notify promptly. Check entitlements, applicable exceptions, prompt delivery and any accounting request.
- (e) Keep contested interests separate until resolved and promptly distribute undisputed portions. Identify each claimant, including the attorney.

For a flat fee, determine whether the payment is an advance. A label alone does not establish when a fee is earned. For a pre-change agreement spanning July 2025, verify treatment of the particular receipt and withdrawal rather than assuming grandfathering. Continue with [trust accounts](admission-discipline.md).
"""

ACCOUNTS = f"""# Maryland · admission and attorney trust accounts

{STAMP}

## Admission · Chapters 100 and 200

Begin with the [State Board of Law Examiners]({COURT}/ble/baradmissionrules). Identify application route, exam type, exam administration date, outcome and any lapse or reapplication.

- The Board directs certain applicants who passed a Maryland general or out-of-state attorney exam administered before March 1, 2019 to the [2016 materials, pp. 8–65 and 87–106]({ATTACH}178title19chapters100x300.pdf#page=8). Check the continuing-application conditions. A reapplication calls for the rules then current.
- Read the [225th order, pp. 1–2]({ORDER}ro225th.pdf) before using an older rule. Its March 1, 2026 transition turns on having passed a Maryland general or attorney examination administered before that date. Trace the actual route and check the exclusions, including the treatment of proposed 19-210(d).
- For NextGen UBE materials, check 19-209(b). On September 11, 2026 the Board announced a change to Board Rule 1 on fees and repeal of former Board Rule 8 on review of legacy answers. Avoid promising a right of review or quoting the old fee schedule.
- The [orders register]({RECENT}) lists a November 20, 2026 **proposal** for 19-220. The [second amended notice]({COURT}/sites/default/files/rules/reports/rule_19-220.pdf) addresses student practice, supervision and compensation. Written comments on 19-220 are due December 28, 2026 and the court scheduled an open meeting for January 5, 2027. Confirm an actual adoption and effective date before relying on it. For special admission, character, transfer or filing deadlines obtain current rules, Board instructions and forms.

## Client funds · Chapter 400

Check the [Title 10 statutory selections](statutes.md), especially §§ 10-301 through 10-307 and 10-606(b), for independent duties and exceptions. Start with [19-301.15](rpc.md), the [Commission index]({INDEX}) and the [historical Chapter 400 attachment]({ATTACH}178title19chapters400x700.pdf). Identify whose funds they are, why received, whether earned, deposit and disbursement dates and the account type.

| Check | Source and action |
|---|---|
| Account selection | 19-401 through 19-406 and 19-411 through 19-412. Verify applicability, deposit requirement, designation and approved institution. Compare 2016 attachment p. 8 on instruments payable only to the recipient and forwarded directly. |
| Accounting | 19-407, historical pp. 11–14. Reconcile account activity monthly with each matter ledger, permitted lawyer balances and the adjusted bank balance. Check the current retention period and trigger before discarding anything. |
| Lawyer money | 19-408(b) and 19-410. Verify the narrow grounds for depositing lawyer funds and permitted transaction methods. The former consent language in 19-301.15(c) cannot justify bypassing these checks. |
| Interest and compliance | [227th order, pp. 3, 141–148]({ORDER}ro227th.pdf#page=141), applicable from July 1, 2026 and to pending actions where practicable. 19-409(b) allocates net interest to the owner subject to the Maryland Legal Services Corporation Fund exception. The lawyer cannot claim the interest. Under (c) check the Attorney Information System report, active status, shared accounts and designated reporting lawyer. Check current notices and any default or suspension before relying on a filing date. |
| Abandoned funds | The Commission list ends at 19-413. The [223rd order, p. 80]({ORDER}ro223cats8to13.pdf#page=80) points to 19-414. Obtain that rule and governing statutes. Do not infer permission to distribute from a gap in the index. |

This file covers selected changes and checks. It omits the complete admission rules, deposit exceptions, accounting forms, statutes and sanctions. For a complaint or review proceed to [Chapter 700](disciplinary-procedure.md).
"""

PROCEDURE = f"""# Maryland · disciplinary procedure

{STAMP}

## Intake and investigation

The [222nd order, pp. 2–3, 14–20]({ORDER}ro222nd_0.pdf#page=14), filed September 13, 2024, applies the changes to 19-711 from January 1, 2025 and to pending matters where practicable. Avoid importing the October 2024 date for other rules.

- Under (a), Bar Counsel can initiate a complaint. For a communication from another person, check writing, alleged misconduct or incapacity, complainant name and contact information, and facts that would support the allegation if true.
- Under (b), distinguish preliminary inquiry, decline, docketing and investigation. Identify duplicative submissions and whether allegations rely solely on third-party accounts. For a candidate for public office examine (b)(3) for the election, stay and exceptions before stating what can proceed.
- Obtain the actual notice and current (c) before advising on service or response. Check confidentiality, records preservation, representation and any duty to cooperate separately. The [Commission]({COURT}/attygrievance) is a starting point for current procedure.

## Post-hearing proceedings · 19-728

**Two orders print different lists.** Read both versions and the governing case orders before calculating time.

1. [227th order, pp. 3 and 160–161]({ORDER}ro227th.pdf#page=160), February 19, 2026. The amendment applicable from July 1 adds motions to (c), with the language “or any motion”.
2. [228th order, pp. 2 and 54–55]({ORDER}ro228th_0.pdf#page=54), June 4, 2026. The amendment applicable from October 1 addresses paper copies in (d), yet the text printed for (c) omits motions. The [228th erratum]({ATTACH}228therratum.pdf) addresses Rule 4-211. It does not reconcile these versions. Both orders include pending actions where practicable.

Each order prints a 30-day period in (b) measured from service of the Clerk’s notice of the filed record, for exceptions, recommendations and costs. The 15-day response provision in (c) uses service of the filing as the trigger. Do not run both clocks from the hearing. **For a motion, leave applicability unresolved** pending confirmation of the operative text, any correction and docket directions. Flag urgency, verify service and computation rules immediately, and consult Maryland disciplinary counsel. Confirm form under 8-112 and review under 19-740.

The package omits most of Chapter 700, including complete hearing procedure, reciprocal discipline, interim relief, reinstatement and sanctions. Do not derive self-reporting obligations from 19-711 or an opinion index.
"""

OPINIONS = f"""# Maryland · ethics opinion locator

Reviewed online December 16, 2026. The [Maryland State Bar Association ethics opinions and hotline page]({MSBA}) is a research lead. The public index could not be verified entry by entry. Zero individual opinions indexed or bundled. No inference about existence, weight or validity follows.

Search by Maryland rule number and subject, including advance retainers, joint clients and disclosure to respond to a complaint. Record the issuing committee, identifier, date, title, original URL, precise question, provisions considered, scope and any revision, withdrawal or later decision. Check the [amendment history]({RECENT}) separately, especially for fee advice predating July 2025.

Keep state and local bar guidance, hotline communications, disciplinary decisions and judicial ethics separate. Read the original before describing a conclusion. See [availability](opinions-full.md).
"""

FULL = f"""# Maryland State Bar Association · full opinions

December 16, 2026. No opinion texts were obtained for distribution from the Bar. The [State Ethics Commission texts](public-advisories.md) concern historical public-service conflicts and disclosure. Consult the [Maryland State Bar Association]({MSBA}) under its access terms and follow the [verification procedure](opinions-index.md). No permission to redistribute member content has been established. If the original and subsequent status cannot be checked, identify the gap and rely only on verified primary authority.
"""

FILES = {'rpc.md': RPC, 'admission-discipline.md': ACCOUNTS,
         'disciplinary-procedure.md': PROCEDURE, 'opinions-index.md': OPINIONS,
         'opinions-full.md': FULL}


def build(out):
    out.mkdir(parents=True, exist_ok=False)
    for file, text in FILES.items():
        (out / file).write_text(text, encoding='utf-8')


if __name__ == '__main__':
    build(Path(sys.argv[1]))

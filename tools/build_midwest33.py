"""Generate reviewed historical material and factual locators for the December 16 review.

The individual builders call write_opinions(). The identifiers reproduce the public directories
checked in Chrome and the supplied court texts, not presumed complete numeric ranges.
"""
from pathlib import Path
import re

IOWA_SOURCE = 'https://publications.iowa.gov/36929/1/Sixteenth_Biennial_Attorney_General_1926_.pdf#page=52'
IOWA = """# Iowa · Attorney General advisory to a county attorney

**Historical research only.** The [1926 Sixteenth Biennial Report of the Iowa Attorney General](https://publications.iowa.gov/36929/), printed p. 103, contains this answer to an inquiry about a public lawyer acting for private parties. Verify the [scan, PDF page 52, right leaf](SOURCE) before quoting. Transcribed December 16, 2026. Line wraps and quotation marks normalized. The apparent “attorneyss” in the first question and the omissions marked by stars are in the print. The advisory is separate from Iowa State Bar Association opinions. It predates the current rules. Check actual government responsibilities, potential conflicts and the identity of the client under current law.

## Drainage district · County attorney and private clients

DRAINAGE DISTRICT: County attorney may represent the property owner in any litigation growing out of drainage proceedings.

June 18, 1925. County Attorney, Corning, Iowa: We have received your letter of June 12, 1925, asking this department to prepare an opinion upon a question which you have stated as follows:

“I have read the opinion of your office in regard to the employment of attorneyss in drainage matters in Reports of Attorney General for 1919-1920, on page 328, and wish to ask this further question.

“Where the Board of Supervisors have employed counsel other than the County Attorney as counsel for them in a proposed drainage project and all things up to the hearing for claims and damages have been done, is the County Attorney prohibited from appearing for parties directly interested in the drainage project, but who want the channel of the ditch changed, and may he act as their attorney in an appeal from the decision of the Board of Supervisors?”

It is our opinion that the opinion of this department referred to in your letter, which is reported in the Attorney General’s Report for 1919-1920 on page 328, announces correctly the propositions of law upon which your question must be determined. The following quotation therefrom is, in our opinion, absolutely determinative of the question submitted.

“As you suggest in your letter, this is not county work, and there is no reason why the county attorney may not be employed and paid, under all circumstances and proceedings when the Board is authorized to employ attorneys at all. * * * * In my judgment, the drainage district is a separate entity, and when acting for it, the Board is not in any sense representing the county * * *”

We have examined the present drainage statute with care and we find no portion thereof that imposes upon the county attorney any duties with reference to the administration of the law or that requires him to take any official action in relation thereto. The Board is considering the application for the establishment of a drainage district and in passing thereon is the representative of and acts directly for the district, as a separate unit or entity and in no sense represents or acts for the county as a whole.

We are, therefore, of the opinion that a county attorney may represent the property owners in any litigation that may grow out of such proceedings and may appear either before the Board of Supervisors or in the District Court upon appeal in such proceedings. While there is no legal reason for not doing so, we have serious doubts about the propriety or expediency of the county attorney representing any property owners who are involved in litigation over the establishment of a drainage district. However, we are clearly convinced that there is no legal obstacle to prevent the county attorney from doing so.
""".replace('SOURCE', IOWA_SOURCE)

KY_PATH = 'https://kybar.org/Portals/0/Admin/Ethics%20Opinions/'
KY_MISSING = {
    2, 4, 5, 8, 9, 10, 13, 15, 17, 19, 27, 29, 31, 33, 35, 41, 49, 51, 52, 53, 57, 58, 59,
    63, 70, 77, 79, 81, 87, 98, 100, 103, 108, 109, 112, 117, 120, 122, 124, 130, 132, 142,
    144, 149, 156, 162, 164, 169, 170, 184, 185, 192, 197, 209, 218, 226, 228, 234, 240, 252,
    254, 267, 270, 273, 300, 304, 305, 309, 310, 324, 328, 354, 431
}


def kentucky():
    rows = ['''# Kentucky Bar Association · Ethics opinion locators

[Issuer directory](https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions) checked December 16, 2026. The 385 distinct linked E-series identifiers are leads. Unlinked numbers do not establish withdrawal. Check the actual PDF, amendments and later court action. Publication terms remain unresolved. No Bar opinion text is included.

See [judicial review](court-review.md) for E-423 and E-435. For E-458 compare any competing claim to entrusted funds with the current SCR 3.130(1.15). See [the separate rule extract](safekeeping.md) and check the applicable edition. Keep future amendments separate.

| Number | Source |
|---|---|''']
    for n in range(1, 459):
        if n in KY_MISSING:
            continue
        label = f'E-{n:03}'
        name = f'KBA_{label}.pdf'
        if n >= 455:
            version = 'a96G8kBH-UZb9QXwPYYH_w' if n == 458 else '26b8saKGwR2UOr4Xy_25LQ'
            name = f'KBA%20{label}.pdf?ver={version}%3d%3d'
        rows.append(f'| {label} | [Issuer PDF]({KY_PATH}{name}) |')
    return '\n'.join(rows)


def mississippi(rpc):
    found = {}
    rule = None
    for line in rpc.splitlines():
        if line.startswith('## Rule '):
            rule = line[8:].strip()
        if 'MSB Ethics Opinion' in line:
            suffix = ' supplement' if 'Supplement to' in line else ''
            for value in re.findall(r'\d+', line.split('MSB Ethics Opinion')[-1]):
                found.setdefault(value + suffix, []).append(rule)
    if not found or '80 supplement' not in found or None in [n for rows in found.values() for n in rows]:
        raise ValueError('Check Mississippi citations')
    rows = ['''# Mississippi · Bar opinion references in the court rules

[Judiciary PDF](https://www.courts.ms.gov/research/rules/msrulesofcourt/rules_of_professional_conduct.pdf) and [local conduct text](rpc.md). Each row records the rule heading where an MSB number was expressly cited. Distinguish the commentary and historical comparison from the operative text. The list reflects references in the snapshot, checked December 16, 2026. It cannot establish a current result or the completeness of a series.

Verify the underlying opinion, any supplement and later authority through The Mississippi Bar. For Opinion 80 check the court’s [paragraph 32](https://courts.ms.gov/images/OPINIONS/CO9664.PDF#page=20) and search both rule references. The Bar’s publication terms do not establish a right to distribute the opinion texts.

| MSB number | Conduct rule references |
|---|---|''']
    for number in sorted(found, key=lambda x: int(x.split()[0])):
        rows.append(f'| {number} | {", ".join(dict.fromkeys(found[number]))} |')
    return '\n'.join(rows)


def index(code, path):
    if code == 'ia':
        return f"""# Iowa · Lawyer advice sources

| Issuer | Date | Subject | Scope |
|---|---|---|---|
| [Iowa Attorney General]({IOWA_SOURCE}) | June 18, 1925 | County attorney representing private landowners before a board and on appeal | [Full historical answer](opinions-full.md), printed p. 103 |

The 1925 opinion distinguishes statutory permission from concerns over professional propriety. Do not rely on it for modern law. Separate the county, board, district and property owners. Test conflicts and government-lawyer duties under rules 32:1.7, 32:1.9, 32:1.11 and 32:1.13 in [the conduct file](rpc.md). Verify the current Iowa Code, local restrictions, court decisions and whether any conflict is consentable.

## Other issuers

[Iowa State Bar Association](https://www.iowabar.org/?pg=EthicsOpinions) opinions remain external under the [association’s terms](https://www.iowabar.org/?pg=TermsandConditions). Read the original and subsequent treatment. Verify the authority of the pre-July 2005 board separately from current rule 34.7 and the association’s nonbinding advice."""
    if code == 'ky':
        return kentucky()
    if code == 'mo':
        intro = """# Missouri · Formal opinion locators

[Advisory Committee formal directory](https://mo-legal-ethics.org/formal-opinions-search/) checked December 16, 2026. Thirteen distinct links appeared. The absence of 116 does not establish its status. The formal series has distinct treatment under Rule 5.30(a). Verify the operative rule and subsequent decisions, amendments and withdrawals before relying. Keep [informal guidance](https://mo-legal-ethics.org/informal-opinions-search/) separate.

For 125 check the later reference note on trust account rules. For 128 check the 2018 amendment. The separate court-rule check below explains the limited inclusion of binding formal texts.

| Formal number | Publication |
|---|---|"""
        return '\n'.join([intro] + [f'| {n} | [Issuer](https://mo-legal-ethics.org/formal-opinion/{n}/) |'
                                   for n in (128, 127, 126, 125, 124, 123, 122, 121, 120, 119, 118, 117, 115)])
    if code == 'ms':
        return mississippi((path / 'rpc.md').read_text(encoding='utf-8'))
    if code == 'wi':
        return """# Wisconsin · State Bar opinion locators

The [Wisconsin Supreme Court’s Chapter 20](https://www.wicourts.gov/supreme/sc_rules.jsp) notes in [the local copy](rpc.md) provide three leads, checked December 16, 2026. These citations supply no assurance about subsequent history. Obtain the original opinion and check status with the State Bar of Wisconsin. Publication restrictions prevent including the Bar texts here.

| Number as printed | Court rule | Question to investigate |
|---|---|---|
| E-93-4 | SCR 20:1.5 | How does a retainer differ from a fee paid for future work? |
| E-95-4 | SCR 20:1.16 | What rights, if any, permit withholding client papers for nonpayment? |
| E-01-01 | SCR 20:8.3 | How do reporting duties interact with settlement negotiations? |"""
    raise ValueError(code)


def write_opinions(code, folder):
    path = Path(folder)
    additions = {
        'mo': '\n## Public authority supplement\n\nEight formal Advisory Committee texts and 48 unconfirmed discipline and admission rule records. See [selected texts](opinions-full.md) and the [scope and source record](../BUILD-NOTES.md). Check 115 with 127 on paper originals, ownership and electronic copies. For 125 and 128 verify later rule amendments before applying the opinion.',
        'ms': '\n## Public authority supplement\n\nThree Commission rulings, excluding the fact submissions. Check each requestor’s circumstances. See [selected texts](opinions-full.md) and the [scope and source record](../BUILD-NOTES.md). Read the omitted facts in the original and check actual authority over the public contract, the work dates and financial relationships.',
        'wi': '\n## Public authority supplement\n\nTwo public-service rulings on advertising and an of-counsel role, including predecessor guidance. See [selected texts](opinions-full.md) and the [scope and source record](../BUILD-NOTES.md). Compare an official title in a résumé with its use in a firm advertisement. For outside practice, verify updated guidance and client duties.',
    }
    text = index(code, path).strip() + '\n' + additions.get(code, '')
    (path / 'opinions-index.md').write_text(text.strip() + '\n', encoding='utf-8')
    if code == 'ia':
        (path / 'opinions-full.md').write_text(IOWA, encoding='utf-8')

"""Stage public opinions and court rule supplements from reviewed source captures.

python3 -I tools/build_central26.py SOURCE NEW_STAGE
Store the issuer PDFs as wi17, wi10, ms20, ms23 and ms26 with .pdf suffix,
Kansas opinion HTML as ks971.html and ks1153.html, Missouri binding texts as
moNUMBER.html, and Descrybe document-order JSON under the keys in RULES.
Use citation, url, id (version_id), total (total_chunks), chars (char_count)
and chunks (the original ordered chunk_text strings). The Arkansas ruling is
a manual transcription from the two specified pages.
"""
import json
import re
import subprocess
import sys
from hashlib import sha256
from html import unescape
from pathlib import Path


ARKANSAS = """# Arkansas · Legislative conflicts and the lawyer’s firm

[Arkansas Ethics Commission Opinion 91-EC-006](https://www.arkansasethics.com/wp-content/uploads/2020/01/91-EC-006.pdf) expressly adopts the conclusions of two earlier opinions on its first page. The May 1989 opinion in that packet concerns a lawyer’s share of firm profits and a vote affecting a client. The other attachment addresses reporting. Verify both, the current disclosure statute and any later commission action. Independently evaluate loyalty, confidentiality, material limitations and the capacity in which the attorney acts. This is historical statutory ethics advice. The [Arkansas Bar Association leads](advisory-leads.md) are separate.

## Attorney General Opinion 89-E-19 · May 11, 1989

[Packet, PDF pages 7–8](https://www.arkansasethics.com/wp-content/uploads/2020/01/91-EC-006.pdf#page=7) · Official response transcribed December 16, 2026. Letterhead, address, page headers and signature image omitted. Line breaks normalized. The printed quotation starts without a matching closing mark and uses “company” below. Check the original before quoting.

Dear Representative Matthews:

You have requested an opinion under the authority granted in Initiated Act 1 of 1988 which is cited as "The Disclosure Act for Lobbyists and State Officials".

You have asked the following question:

My law firm is retained by Arkansas Blue Cross Blue Shield to represent them in litigation in Washington and Benton County Circuit Courts. I handle a portion of the work and of course, derive a percentage of the profits of my law firm. Do the terms of Initiated Act 1 of 1988 dealing with conflict of interests require me to abstain from voting on any measure directly affecting Blue Cross and Blue Shield?

Section 21-8-803 of Initiated Act 1 of 1988 provides "a member of the General Assembly who is required to take an action in the discharge of his official duties that may affect his financial interest or cause financial benefit or detriment to him, or a business in which he or she is an officer, director, stockholder owning more than ten percent (10%) of the stock of the company, owner, trustee, partner or employee, which is distinguishable from the effects of the action on the public generally or a broad segment of the company shall:

(1) prepare a written statement describing the matter requiring action and stating the potential conflicts;

(2) deliver a copy of the statement to the Secretary of State to be filed with the statement of financial interest. The copy of the statement may be delivered in person by the public official, by mail, or by a person authorized by the public official to deliver the copy.

(3) The obligation to report a potential conflict of interest under this section arises as soon as the member of the General Assembly is aware of the conflict. If the statement of financial interest filed by the member of the General Assembly makes the conflict readily apparent, then no report need be filed.

In my opinion, the specific answer to your question is that you would not be required to abstain from voting on any measure directly affecting Arkansas Blue Cross and Blue Shield. If an enacted measure by the House of Representatives impacted upon Arkansas Blue Cross and Blue Shield in such a manner that would cause either financial benefit or detriment to you, the correct procedure would be to file a written statement describing the matter requiring action and stating the potential conflict with the office of the Secretary of State as outlined above in § 21-8-803 of Initiated Act 1 of 1988. You will note that the filing of this statement is not necessary if the conflict is made apparent by your filing of the required statement of financial interest.

The foregoing opinion, which I hereby approve, was prepared by Deputy Attorney General Bill McLean.

Sincerely,

STEVE CLARK
Attorney General

SC:gks
"""

URLS = {
    "wi17": "https://ethics.wi.gov/Resources/17-01ImproperUseOfOffice.pdf",
    "wi10": "https://ethics.wi.gov/Resources/10_01_OfficialsAndLegalAdvice.pdf",
    "ms20": "https://www.ms.gov/msec/ethics/Opinion/Document/20050.pdf",
    "ms23": "https://www.ms.gov/msec/ethics/Opinion/Document/23027.pdf",
    "ms26": "https://www.ms.gov/msec/ethics/Opinion/Document/26002.pdf"
}

EDITIONS = {
    "ks1153.html": "ba31b93829781445e738a1d62e8b1ca780c8983332a65a47cc338b4c5414e50b",
    "ks971.html": "37de1c2b6ecc620e14d4e5d4259247def028086be5a06ab2f7f4eea84d3895a1",
    "mo115.html": "dda5bd7a8f183e6ae198d4d1098f812a37b825503e6b37d77474baac29699714",
    "mo122.html": "be4eaf58b4d9520e1c1e8ab412bba860369d9142e03b49a3eaf21c3217ba2272",
    "mo123.html": "085b171741c1ffec433859fb04f24db3ef76e9332296acaa53aebf514559708a",
    "mo124.html": "9f5ccceb1d2774a88f35fe0473d31dd576062b13fe8c576feb994f347d54ad48",
    "mo125.html": "b1125e4413699c6383530cecc419d65dbb5c2a64d03619b904ad8afe3e990e05",
    "mo126.html": "66923795b0d909bf65788e826dcc289cfd014c8a6026e48a4988ff45d675ad28",
    "mo127.html": "4206844ff1b37859150ef295c1b6d5ff5a077c24336e994f40509a8b598781d2",
    "mo128.html": "5cabcae0296deabff5ed5e6bdfd456c7d7cef325a6bc0406af28bceec4786f7e",
    "ms20.pdf": "d4fbd6d0d166b5a61e4180ee45527decbdf1df138677ff0bb844e08c43ac5a3a",
    "ms23.pdf": "98f4ced8a924a90e04ed12c3a350b5da31c0db183a2289eb57267c5dd2df0161",
    "ms26.pdf": "32891a796154ef7e65e20bde6fba22733d5e2d4477757b2f397308c8abbf4862",
    "wi10.pdf": "720e62a59437d822198df2f6ae81b450a91a3b853ec47c84a0a10fa160c8309f",
    "wi17.pdf": "bcaefece4adea1caed1e901a55bc07579b878fdfd57dd36d8037a0b52172ad5f"
}

CHECK = """Research copies checked December 16, 2026. Confirm the original, effective law, later orders, revisions and withdrawals before quoting or applying. Use the [conduct rules](rpc.md) to examine professional duties separately. Review the [series index](opinions-index.md) for additional sources."""
RULES = {
    'mo': {'discipline': [f'5.{i:02}' for i in range(1, 32)],
           'admission': [f'8.{i:02}' for i in range(1, 11)] + ['8.105', '8.106'] +
                        [f'8.{i:02}' for i in range(11, 16)]},
    'ky': {'discipline': ['3.160', '3.161', '3.162', '3.370', '3.380'],
           'admission': ['2.010', '2.014', '2.090', '2.110', '2.111', '2.112', '2.113']},
}


def normalize(s):
    s = re.sub(r'[ \t]+', ' ', s.replace('\xa0', ' ').replace('\f', '\n\n'))
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(line.strip() for line in s.splitlines())).strip()


def pdf(src, key):
    return subprocess.check_output(['pdftotext', '-layout', str(src / (key + '.pdf')), '-'], text=True)


def commission(src, code):
    if code == 'ms':
        out = ['# Mississippi · Ethics Commission opinions on public legal work',
               'Read the question, brief answer, legal provisions and analysis together. Section II reproduces submissions and is omitted here. Read the redacted facts in each linked original. Check the scope of representation, power to contract, financial interests and work dates. Check the requestor-specific limits in § 25-4-17(i). Mississippi Bar opinions remain external.', CHECK]
        for key, number, title in [
                ('ms20', '20-050-E', 'Legislator representing a state agency'),
                ('ms23', '23-027-E', 'County special counsel and spouse at the university'),
                ('ms26', '26-002-E', 'Mayor’s former firm and work for the city')]:
            text = pdf(src, key)
            body = text[text.index('ETHICS ADVISORY OPINION NO. ' + number):]
            body = body[:body.index('II. FACTS')].strip() + '\n\n[Section II omitted. Read the original facts.]\n\n' + body[body.index('III. ANALYSIS'):]
            out.extend([f'## {number} · {title}', f'[Commission opinion]({URLS[key]})', normalize(body)])
    else:
        out = ['# Wisconsin · Lawyers in public office',
               'These are two statutory ethics rulings. Compare current SCR 20:7.1 for law firm advertising and examine client conflicts, confidentiality and public duties separately. Check the current Wisconsin Ethics Commission position before using predecessor guidance. State Bar opinions remain external.', CHECK]
        for key, caption in [('wi17', '2017 ETH 01 · Using an official title in firm advertising'),
                             ('wi10', '2010 GAB 01 · Of counsel while serving in the Assembly')]:
            body = pdf(src, key)
            if key == 'wi17':
                body = body[:body.index('From:')]
            out.extend(['## ' + caption, f'[Official opinion]({URLS[key]})' + (' · The email chain after the ruling is excluded.' if key == 'wi17' else ''), normalize(body)])
    return '\n\n'.join(out)


def kansas(src):
    out = ['# Kansas · Local government conflicts and law firms',
           'Historical public ethics only. Distinguish the lawyer from the partnership when identifying the party to a city contract. Check statutory participation, substantial interests and filing obligations separately from disqualification, judicial ethics and professional conduct. Use the dates in the letters. The portal search dates differ. Recipient street addresses and repeating page headers are omitted. KBA opinions remain external.', CHECK]
    for key, n, date, client, title in [
            ('971', '1997-15', 'April 10, 1997', 'Peckham', 'Law partners on the council and as city attorney'),
            ('1153', '2001-03', 'February 15, 2001', 'Smiley', 'Municipal judge and firm performing city work')]:
        s = (src / f'ks{key}.html').read_text()
        s = s[s.index('Dear Mr. ' + client):s.index('By Direction of the Commission')]
        s = re.sub(r'Opinion No. 97-.*?Page 2', '', s, flags=re.S)
        s = re.sub(r'<br>\s*<br>|</p>', '\n\n', s)
        s = unescape(re.sub('<[^>]*>', ' ', s))
        s = normalize(s + 'By Direction of the Commission')
        body = '\n\n'.join(' '.join(p.split()) for p in s.split('\n\n'))
        out.extend([f'## Opinion {n} · {title}', f'[{date}](https://www.kansas.gov/kpdc-opinion/opinion/view/{key})', body])
    return '\n\n'.join(out)


def missouri(src):
    out = ['# Missouri · Selected Supreme Court Advisory Committee formal opinions',
           'Under [Rule 5.30(a)–(b)](disciplinary-procedure.md), formal opinions are binding subject to Supreme Court review. Compare the [current directory](https://mo-legal-ethics.org/formal-opinions-search/) and check whether the court sustained, modified or vacated an opinion. Informal advice has a different effect. Website commentary, subject tags and reference notes are excluded. For 125 review later Rule 4-1.8 and 4-1.15 changes. For 128 verify the amended text and subsequent amendments to Rule 4-1.15(c). Read 127 with 115 and verify file retention obligations.', CHECK]
    for number in [115, 122, 123, 124, 125, 126, 127, 128]:
        s = (src / f'mo{number}.html').read_text().split('et_pb_text_7_tb_body')[1].split('et_pb_text_8_tb_body')[0]
        s = s.split('class="et_pb_text_inner">', 1)[1].rsplit('<div class="et_pb_module', 1)[0]
        s = re.sub(r'<span class="sr-only">[^<]*</span>', '', s)
        s = re.sub(r'<p[^>]*>[^\n]*Reference Note[^\n]*?</p>', '', s, flags=re.I)
        s = re.sub(r'(?i)<br\s*/?>|</(?:p|li|blockquote)>', '\n\n', s)
        s = normalize(unescape(re.sub(r'<[^>]*>', '', s)))
        s = '\n\n'.join(p for p in s.split('\n\n') if 'reference note' not in p.lower())
        if not re.search(f'(?i)formal opinion.*{number}', s) or len(s) < 1200 or 'et_pb' in s:
            raise ValueError(number)
        out.extend([f'## Formal Opinion {number}', f'[Committee publication](https://mo-legal-ethics.org/formal-opinion/{number}/)', s])
    return '\n\n'.join(out)


def rules(src, code, group):
    out = [f'# {dict(ky="Kentucky", mo="Missouri")[code]} · Selected {group} rules',
           '**Unconfirmed Descrybe research copies.** December 16, 2026. Compare the original links, numbering, amendments and effective dates against the court before use. Headings, punctuation and list items may contain extraction errors. Check intervening orders and any separate forms. A gap in this selection does not establish repeal or reservation. The law identifier and source link are research locators.']
    for key in RULES[code][group]:
        d = json.loads((src / f'{code}{key}.json').read_text())
        s = '\n\n'.join(d['chunks'])
        if len(d['chunks']) != d['total'] or not d['citation'].endswith(key):
            raise ValueError(key)
        if not len(''.join(d['chunks'])) <= d['chars'] <= len(s):
            raise ValueError(key)
        s = re.split(r'\n(?:First adopted:|Most recently effective:|Rule family:|Official linked materials:)', s)[0]
        url = d['url'].replace('(', '%28').replace(')', '%29')
        out.extend(['## ' + d['citation'], f'[Source locator]({url}) · Descrybe `{d["id"]}`', normalize(s)])
    return '\n\n'.join(out)


def main(src, stage):
    for name, digest in EDITIONS.items():
        if sha256((src / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Changed source edition: {name}')
    texts = {'ar': ARKANSAS, 'ks': kansas(src), 'ms': commission(src, 'ms'),
             'wi': commission(src, 'wi'), 'mo': missouri(src)}
    stage.mkdir(parents=True, exist_ok=False)
    for code in sorted(set(texts) | set(RULES)):
        folder = stage / ('ethics-check-' + code) / 'references'
        folder.mkdir(parents=True)
        if code in texts:
            (folder / 'opinions-full.md').write_text(texts[code].strip() + '\n')
        for group, name in [('discipline', 'disciplinary-procedure'), ('admission', 'admission-discipline')]:
            if code in RULES:
                (folder / (name + '.md')).write_text(rules(src, code, group) + '\n')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

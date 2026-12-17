"""Oklahoma reference build from pinned local inputs. See the skill's BUILD-NOTES.md.

python3 -I tools/build_ok.py SOURCE_DIRECTORY OUTPUT_REFERENCES
"""
from collections import Counter
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

INDEX = 'https://www.oscn.net/applications/oscn/Index.asp?ftdb=STOKST05&level=1'
DOC = 'https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID='
BAR = 'https://www.okbar.org/'
DATES = f"""[Oklahoma State Courts Network, Title 5]({INDEX}), archived HTML index retrieved December 9, 2026. The linked documents were not collected. A heading or CiteID is a locator, not proof of current text or an effective date."""
SHA = {
    't5.html': 'd80cae821767e8f05bb96a57fecaa9e2ef503b40c8ec65b2d135001e7d8324e8',
    'rules.pdf': '4423d0977094535694f3fed869b58abf18364f3a9d0e515dd3e6321d551808da',
    'trust.pdf': '3a455fb6bd82d4c84644fb6006853c3334f1ea0b80cca3cad04ed7b40aec3c33',
    'maps': 'c783861bd136eec4226a12364cde04d96c9082f6e75549d2d1b7954b86dc4057',
}


def checked(name, data):
    if sha256(data).hexdigest() != SHA[name]:
        raise ValueError(f'{name} changed. Review the edition, links and date warnings before updating.')
    return data


def links(index, appendix, count):
    block = index.split(f'Appendix {appendix} - ', 1)[1].split('<h3', 1)[0]
    entries = re.findall(r'href="DeliverDocument.asp\?CiteID=(\d+)">§ (.*?)</a>', block)
    if len(entries) != count or len(dict(entries)) != count or block.count('<a ') != count:
        raise ValueError(f'Reconcile the court index for {appendix}')
    return '\n'.join(f'- [{unescape(label).strip()}]({DOC}{cid})' for cid, label in entries)


def extract(path, count, *args):
    checked(path.name, path.read_bytes())
    raw = subprocess.check_output(['pdftotext', '-layout', *args, path, '-'], encoding='utf-8')
    pages = raw.rstrip('\f').split('\f')
    if len(pages) != count or '\ufffd' in raw:
        raise ValueError(f'Check PDF text and pagination in {path}')
    return pages


def strip_folio(page, number):
    body, folio = page.rstrip().rsplit('\n', 1)
    if folio.strip() != str(number):
        raise ValueError(f'Check printed page {number}')
    return body.strip()


def admissions(path):
    full = extract(path, 9)
    left = extract(path, 9, '-x', '0', '-y', '0', '-W', '302', '-H', '741')
    right = extract(path, 9, '-x', '302', '-y', '0', '-W', '310', '-H', '741')
    sections = []
    for page, (f, l, r) in enumerate(zip(full, left, right, strict=True), 1):
        # The first four lines of the title span both columns.
        if page == 1:
            header = '\n'.join(f.splitlines()[:4])
            l = header + '\n' + l.split('\n', 4)[4]
            r = r.split('\n', 4)[4]
        joined = l.rstrip() + '\n' + r.strip()
        if page != 1:
            joined = strip_folio(joined, page)
        if Counter(joined.split()) != Counter(strip_folio(f, page).split()):
            raise ValueError(f'Check every column boundary on page {page}')
        sections.extend(line.strip() for line in joined.splitlines())
    text = '\n'.join(sections)
    expected = ('ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE '
                'THIRTEEN FOURTEEN FIFTEEN SIXTEEN').split()
    if re.findall('^RULE ([A-Z]+)$', text, re.M) != expected or '(date)' not in text:
        raise ValueError('Check admission headings and Rule Two §6')
    return re.sub('^RULE ([A-Z]+)$', r'\n## RULE \1\n', text, flags=re.M)


def trust(path):
    body = '\n'.join(strip_folio(p, i) for i, p in enumerate(extract(path, 8), 1))
    # Nested roman (i) appears repeatedly under (h).
    pattern = r'^ *(\(([a-hj-o]|i(?=\) When a lawyer))\) .*)$'
    parts = re.findall(pattern, body, re.M)
    if ''.join(p[1] for p in parts) != 'abcdefghijklmno':
        raise ValueError('Check Rule 1.15 lettered provisions')
    marked = re.sub(pattern, r'\n## Rule 1.15(\2)\n\n\1', body, flags=re.M)
    return '\n'.join(line.strip() for line in marked.splitlines())


def opinion_links(src):
    xml = checked('maps', b''.join((src / f'post-sitemap{i}.xml').read_bytes()
                                   for i in range(1, 11))).decode()
    found = re.findall(r'<loc>https://www\.okbar\.org/ethics-opinion-no-(\d+)(-2)?/</loc>', xml)
    unique = sorted({(int(n), suffix) for n, suffix in found})
    if (len(found) != 341 or len(unique) != 332 or
            {n for n, _ in unique} != set(range(1, 331)) - {210, 289} or
            {n for n, s in unique if s} != {37, 230, 242, 276}):
        raise ValueError('Review OBA duplicates, missing numbers and URL variants')
    return '\n'.join(f'- [{n}{s}]({BAR}ethics-opinion-no-{n}{s}/)' for n, s in unique)


def build(src, out):
    index = checked('t5.html', (src / 't5.html').read_bytes()).decode('latin-1')
    rpc = links(index, '3-A', 59)
    procedure = links(index, '1-A', 98)
    admission = links(index, '5', 17)
    money = trust(src / 'trust.pdf')
    exams = admissions(src / 'rules.pdf')
    opinions = opinion_links(src)
    out.mkdir(parents=True, exist_ok=True)

    def write(name, title, status, body):
        raw = f'# {title}\n\n<!-- MATERIALS STATUS (2026-12-16): {status} -->\n\n{body.strip()}\n'
        (out / (name + '.md')).write_text(re.sub(r'\n{3,}', '\n\n', raw), encoding='utf-8')

    write('rpc', 'Oklahoma Rules of Professional Conduct', 'Rule 1.15 copy and Appendix 3-A locators.', f"""
**Sources.** {DATES} Rule 1.15 below comes from the [Oklahoma Bar Foundation amended version](https://www.okbarfoundation.org/wp-content/uploads/2022/11/Rule-1.15-Amended-Version-.pdf), an eight-page PDF downloaded December 16, 2026. Its [IOLTA page](https://www.okbarfoundation.org/iolta/) identifies the October 10, 2022 amendment and January 1, 2023 implementation. Check the court order, effective date for the issue and subsequent changes before applying the copy. No court comparison, comments or other rule texts are included.

## Research paths

- **Confidentiality.** Consult [1.6]({DOC}479339) for authority to disclose and safeguards. Separate evidentiary privilege from information connected to representation. Check informed consent, implied authority, any specific exception and its limits. The [OBA discussion]({BAR}ethics-professional-responsibility-confidentiality-the-basics/) is commentary.
- **Concurrent conflicts.** Go to [1.7]({DOC}448851) for direct adversity and material limitations. Check whether representation is permissible before addressing consent, then check the form of confirmation for every affected client. See [OBA background]({BAR}ethics-professional-responsibility-concurrent-conflicts-the-basics/). Verify the operative language independently.
- **Funds.** Compare [1.15]({DOC}493000) with the copy below. Distinguish an advance under (c), competing interests under (e) and funds for a specified use under (f). Check (g)–(o) and current [institution eligibility](https://www.okbarfoundation.org/iolta/) separately.

## Title 5, chapter 1, Appendix 3-A

{rpc}

## Foundation copy of Rule 1.15

{money}
""")
    write('admission-discipline', 'Oklahoma admission and related rules', 'Historical May 2025 text. Rule Five changed.', f"""
**Sources.** [Oklahoma Board of Bar Examiners](https://okbbe.com/rules), [nine-page PDF](https://okbbe.com/api/ok/browse-pdf/975) downloaded December 16, 2026, revised May 12, 2025. {DATES}

**Check the later amendment first.** The [Board announcement of November 24, 2026](https://okbbe.com/news) reports a NextGen UBE score of 616 and links to the [Supreme Court order]({DOC}553817). Read that order and the applicable transition provisions before using Rule Five. Do not apply the older exam scale below to NextGen. The archived Rule 5 link and the new order use different CiteIDs. Check both. The compilation retains the literal “(date)” in Rule Two §6. Confirm that cutoff with the Board. Later changes have not been exhaustively checked.

For trust accounts see [Rule 1.15](rpc.md). For disciplinary procedure see the [Appendix 1-A index](disciplinary-procedure.md). OBA governance rules, forms and local practice rules are absent.

## Title 5, chapter 1, Appendix 5

{admission}

## Historical Board PDF

{exams}
""")
    write('disciplinary-procedure', 'Oklahoma Rules Governing Disciplinary Proceedings', 'Appendix 1-A links only.', f"""
**Sources.** {DATES} [Oklahoma Bar Association Office of the General Counsel]({BAR}gc/), web page reviewed December 16, 2026, describes investigation by General Counsel, Commission review and the formal complaint route. Check the actual order, service and procedural stage before identifying a deadline.

Distinguish an investigation (§5.2) from a formal complaint response (§6.4) and emergency interim suspension (§6.2A). Check confidentiality of the investigation separately from confidentiality owed to clients. No procedural text, amended orders or case holdings are included.

## Title 5, chapter 1, Appendix 1-A

{procedure}
""")
    source = f"""**Source.** Oklahoma Bar Association, [sitemap]({BAR}sitemap_index.xml) and ten post sitemaps downloaded December 16, 2026. See the [pre-1979]({BAR}ethics-opinions/) and [post-1979]({BAR}ethics-opinions-post-1979/) collections. Both landing pages displayed unrelated articles during review. Verify each issuing body, date, text, status and applicable rules on the original page."""
    write('opinions-index', 'Oklahoma Bar Association ethics opinion locators', 'Index only. URL numbers are unconfirmed.', f"""
{source}

The maps contained 341 matching entries and 332 distinct URLs under 328 numeric stems. Repeated URLs appear once. Four additional addresses ending in -2 are retained separately. Those suffixes do not establish a revision. No matching stem appeared for 210 or 289. Absence cannot establish withdrawal or nonexistence. The two historical collections cannot be assigned from these URLs alone. Do not count these as verified opinions.

## Page checks on December 16, 2026

Check status and later rule changes separately. Dates below identify the reviewed pages, not current approval.

- The [37]({BAR}ethics-opinion-no-37/) and [37-2]({BAR}ethics-opinion-no-37-2/) pages both give October 28, 1932 and reference earlier No. 27. Both [276]({BAR}ethics-opinion-no-276/) and [276-2]({BAR}ethics-opinion-no-276-2/) give February 22, 1974 and discuss dual professional designations.
- **Identity conflict.** [230]({BAR}ethics-opinion-no-230/) and [230-2]({BAR}ethics-opinion-no-230-2/) cover referral services. The latter gives July 15, 1965. [242]({BAR}ethics-opinion-no-242/) displays a similar referral inquiry, but [242-2]({BAR}ethics-opinion-no-242-2/) concerns service on a church panel and gives June 25, 1966. Verify the original publication before assigning the number or relying on either text.
- [314]({BAR}ethics-opinion-no-314/), December 15, 2000, provides an insurance defense billing and outside auditor research lead. Review confidentiality and concurrent conflicts under the applicable rules.
- [330]({BAR}ethics-opinion-no-330/), July 3, 2013, concerns credit card rewards and Rule 1.7. Separate the rewards question from trust-account compliance.

## Number strings from publisher URLs

{opinions}
""")
    write('opinions-full', 'Oklahoma Bar Association ethics opinion texts', 'No full texts from the OBA.', f"""
{source}

Read the separate [Judicial Ethics Advisory Panel texts](candidate.md) for lawyer candidates and former clients. See the OBA [locator index](opinions-index.md). No permission to redistribute the opinions was established. Do not infer a holding or treat an advisory opinion as a court decision.
""")


if __name__ == '__main__':
    build(*map(Path, sys.argv[1:]))

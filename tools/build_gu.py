"""Build Guam reference files.
Usage: python3 -I tools/build_gu.py <src dir> <out references dir>
<src dir> holds gu_rpc.pdf, gu_disc.pdf, gu_adm.pdf and gu_cle.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess
from pathlib import Path
from hashlib import sha256
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
B = 'https://guamcourts.gov/sites/default/files/'
LIST = 'https://guamcourts.gov/courts-council/supreme-court/rules-procedure'

def pages(p):
    return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout.split('\f')

def strip_pages(pgs, running, first_body_page=1):
    """Remove the per-page running title, the 'COL <date>' footer stamp and the page number. Nothing else."""
    o = []
    for n, pg in enumerate(pgs):
        ls = pg.split('\n')
        while ls and not ls[-1].strip(): ls.pop()
        if ls and re.match(r'^COL [\d/\-]+(\s+[ivxlc\d]+)?\s*$', ls[-1].strip()): ls.pop()
        while ls and not ls[-1].strip(): ls.pop()
        if ls and re.fullmatch(r'\s*([ivxlc]+|\d{1,3})\s*', ls[-1]): ls.pop()
        if n >= first_body_page:
            i = 0
            for want in running:
                while i < len(ls) and not ls[i].strip(): i += 1
                if i < len(ls) and ls[i].strip() == want: ls[i] = ''; i += 1
        o.append('\n'.join(ls))
    return clean_pdftext('\n'.join(o)).split('\n')

def mark(lines, rx, label, stop=None):
    """Put a marker before the last line-start occurrence of each heading (earlier ones are contents lines)."""
    last = {}
    for i, l in enumerate(lines):
        if stop is not None and i >= stop: break
        m = re.match(rx, l)
        if m: last[m.group(1)] = i
    order = [last[k] for k in last]
    assert order == sorted(order), 'headings out of order'
    at = {i: k for k, i in last.items()}
    o = []
    for i, l in enumerate(lines):
        if i in at: o += ['', f'## {label} {at[i]}', '']
        o.append(l)
    return o, list(last)

# ---------- rpc.md
L = strip_pages(pages(f'{src}/gu_rpc.pdf'), ['GUAM RULES OF PROFESSIONAL CONDUCT'])
toc = list(dict.fromkeys(m.group(1) for l in L[:120] for m in [re.match(r'^\s+Rule (\d\.\d+)\.\s', l)] if m))
o, found = mark(L, r'^\s*Rule (\d\.\d+):\s', 'Rule')
o2 = []
for l in o:
    if l.strip() == 'PREAMBLE: A LAWYER’S RESPONSIBILITIES': o2 += ['', '## Preamble', '']
    elif l.strip() == 'SCOPE': o2 += ['', '## Scope', '']
    o2.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)))
assert set(toc) <= set(found) and sorted(set(found) - set(toc)) == ['1.0', '1.18']  # the document's contents list omits these two; the text has them
open(f'{out}/rpc.md', 'w').write(f"""# Guam Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full as published by the Judiciary of Guam ({len(found)} rules, preamble and scope). The published document contains the rules without comments. -->

**Source:** Judiciary of Guam, Supreme Court of Guam, "Guam Rules of Professional Conduct", Compiler of Laws stamp "COL 12/21/2023", {B}Guam_Rules_of_Professional_Conduct.pdf, linked from {LIST}, retrieved {RET}. The document's own source note reads: "Adopted pursuant to Promulgation Order No. PRM 04-002 (Sept. 29, 2003). Rule 1.2(d) amended by Promulgation Order No. PRM 19-001-01 (Nov. 8, 2019)" and "Adopted from the 2002 ABA Model Rules of Professional Conduct." Text extracted with `pdftotext -layout`; page numbers, the per-page running title and the "COL 12/21/2023" stamp removed; `## Rule` markers added. Nothing reworded; typographical slips in the source are kept.

The Scope section refers to "Comments", but the document published by the court contains no comment text. The document's own contents list omits Rule 1.0 (Terminology) and Rule 1.18 (Duties To Prospective Client); both are in the text.

---

""" + '\n'.join(o2) + '\n')

# ---------- disciplinary-procedure.md
L = strip_pages(pages(f'{src}/gu_disc.pdf'), ['GUAM RULES FOR LAWYER DISCIPLINARY', 'ENFORCEMENT AND DISABILITY PROCEEDINGS'])
cut = max(i for i, l in enumerate(L) if l.strip() == 'Appendix 1')
L = L[:cut]
while not L[-1].strip() or set(L[-1].strip()) == {'-'}: L.pop()
toc = list(dict.fromkeys(m.group(1) for l in L[:230] for m in [re.match(r'^\s+Rule\s+(\d+(?:\.\d+)?)\.\s', l)] if m))
o, found = mark(L, r'^\s*Rule\s+(\d+(?:\.\d+)?)\.\s', 'Rule')
print('disc rules', len(found), 'toc', len(toc), 'diff', sorted(set(toc) ^ set(found)))
assert set(toc) == set(found)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings

<!-- MATERIALS STATUS ({RET}): ON FILE, Rules 1 through 34 ({len(found)} rule headings, two of them reserved). Appendix 1 is NOT reproduced (see below). -->

**Source:** Judiciary of Guam, Supreme Court of Guam, "Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings", Compiler of Laws stamp "COL 05222024", {B}GRLDEDP.pdf, linked from {LIST}, retrieved {RET}. The title page reads: "Adopted pursuant to Promulgation Order No. 21-001-01 (Mar. 16, 2021) effective August 1, 2021; Amended by PRM 21-001-02 (May 6, 2024)". Text extracted with `pdftotext -layout`; page numbers, the per-page running title and the "COL 05222024" stamp removed; `## Rule` markers added. Nothing reworded.

**Omitted:** Rule 34 adopts "the ABA Standards for Imposing Lawyer Sanctions, as approved February 1986, and as amended February 1992" and attaches them as Appendix 1. That appendix is an American Bar Association text and is not reproduced here; read it in the court's PDF.

---

""" + '\n'.join(o) + '\n')

# ---------- admission-discipline.md
L = strip_pages(pages(f'{src}/gu_adm.pdf'), ['GUAM RULES GOVERNING ADMISSION', 'TO THE PRACTICE OF LAW'])
cut = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX B TO RULE 3.13')
L = L[:cut]
while not L[-1].strip(): L.pop()
toc = list(dict.fromkeys(m.group(1) for l in L[:140] for m in [re.match(r'^\s+Rule (\d\.\d\d)\s', l)] if m))
o, found = mark(L, r'^Rule (\d\.\d\d)\.\s', 'Rule')
print('adm rules', len(found), 'toc', len(toc), 'diff', sorted(set(toc) ^ set(found)))
assert set(toc) == set(found)
open(f'{out}/admission-discipline.md', 'w').write(f"""# Guam Rules Governing Admission to the Practice of Law

<!-- MATERIALS STATUS ({RET}): ON FILE, Rules 1 through 9 ({len(found)} numbered sub-rules) and Appendix A. Appendices B and C are NOT on file. Historical CLE rule appended. -->

**Source:** Judiciary of Guam, Supreme Court of Guam, "Guam Rules Governing Admission to the Practice of Law", "Updated through Promulgation Order No. 06-007-19 (October 15, 2026)", Compiler of Laws stamp "COL 2026-10-16", {B}GRGAPL_2026-10-16.pdf, linked from {LIST}, retrieved {RET}. Text extracted with `pdftotext -layout`; page numbers, the per-page running title and the "COL 2026-10-16" stamp removed; `## Rule` markers added. Nothing reworded.

**Omitted:** Appendix B to Rule 3.13 (the application form for non-standard test accommodations) and Appendix C to Rule 3.13 (the Guam Bar Examination Accommodations Handbook). Read them in the court's PDF.

**Continuing education.** See the historical CLE rule at the end of this file. Trust-account requirements are in Rule 1.15 of `rpc.md` and Rule 30 of `disciplinary-procedure.md`.

---

""" + '\n'.join(o) + '\n')

# ---------- opinions (pointer files)
open(f'{out}/opinions-index.md', 'w').write(f"""# Guam Ethics Opinions: Status

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. No list of ethics opinions was found on the Judiciary of Guam site (https://guamcourts.gov/) during this build. Rule 5(c) of the Guam Rules for Lawyer Disciplinary Enforcement and Disability Proceedings is headed "Advisory Opinions Prohibited" (see `disciplinary-procedure.md`). The Guam Bar Association site (https://guambar.org/) was not read in this build, so whether it publishes ethics opinions is not confirmed.

Supreme Court of Guam opinions, including lawyer discipline decisions, are published at https://guamcourts.gov/courts-council/supreme-court/opinions . See [Crisostomo](imputation.md) for selected judicial reasoning.

Do not state the number, date or holding of any Guam ethics opinion or discipline decision from memory.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Guam Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`.
""")

# ---------- Scanned attachment to Promulgation Order No. 11-004-01, pp. 2–7.
pdf = Path(src) / 'gu_cle.pdf'
digest = sha256(pdf.read_bytes()).hexdigest()
if digest != '87384d56a3b00e97391fa28174a024c85b73e61e8ae2f4c69001ecc243db9929':
    raise ValueError('Check CLE scans before applying corrections')
raw = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], text=True)
pages = raw.rstrip().split('\f')
assert len(pages) == 7
# Correct visible image/text discrepancies only in this frozen edition.
corrections = {
    '11-004-01;September 26,20111': '11-004-01; September 26, 2011]',
    'Section 1 Purpose.': 'Section 1 - Purpose.',
    'Amointment': 'Appointment',
    '("CLE)': '("CLE")',
    '3 1': '31',
    'one-half (%)': 'one-half (½)',
    'cany forward': 'carry forward',
    'APO3-004': 'AP03-004',
    'Section 4 Reporting': 'Section 4 - Reporting',
    'Creditlcertification': 'Credit/Certification',
    'Section 7 A ~ u r o v e dEducational': 'Section 7 - Approved Educational',
}
guide = f"""
---

# Guam · Mandatory continuing legal education · 2011 attachment

[Supreme Court of Guam, Promulgation Order No. 11-004-01]({B}Rule_re_Mandatory_Continuing_Legal_Education.pdf). PDF retrieved {RET}, attachment checked against page images December 16, 2026. SHA-256 `{digest}`. The cover order dated September 26, 2011 states immediate effect upon filing for the 2011 reporting year. Section 9 describes the original rule. Check later amendments, current certifications, exemptions and orders directly with the court and Guam Bar Association.

Only the attached rule on PDF pp. 2–7 appears below. The order cover, signatures and the certification form referenced in Section 4(b) are outside this transcription. Searchable text comes from the scan’s text layer with selected recognition errors corrected against the images, including ½ in Section 3(a) and the January 31 reporting date. Residual errors are possible. Verify the image before quoting or calculating deadlines.
"""
sections = []
for n, page in enumerate(pages[1:], 2):
    body = '\n'.join(' '.join(line.split()) for line in page.splitlines() if line.strip() != '-').strip()
    for error, corrected in corrections.items():
        body = body.replace(error, corrected)
    sections.extend(re.findall(r'^Section (\d) - ', body, re.M))
    guide += f'\n### CLE · PDF p. {n}\n\n{body}\n'
if sections != list('123456789') or 'one-half (½)' not in guide or 'January 3 1' in guide:
    raise ValueError('Review Guam CLE extraction')
with open(f'{out}/admission-discipline.md', 'a') as f:
    f.write(guide)

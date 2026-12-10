"""Build Iowa reference files from Iowa Court Rules chapter PDFs published by the Iowa Legislature.
Usage: python3 -I tools/build_ia.py <src dir> <out references dir>
<src dir> holds ch31.pdf ch32.pdf ch33.pdf ch34.pdf ch35.pdf ch36.pdf ch37.pdf ch39.pdf ch41.pdf ch45.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
U = 'https://www.legis.iowa.gov/docs/ACO/CourtRulesChapter/{c}.pdf'
LIST = 'https://www.legis.iowa.gov/law/courtRules/courtRulesListings'
MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'

def pdftext(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout

def chapter(c):
    """Return (marked text, title, edition date, body rule numbers, contents rule numbers)."""
    raw = pdftext(f'{src}/ch{c}.pdf').replace('\f', '\n').split('\n')
    dates = collections.Counter(); keep = []; i = 0; second = None
    while i < len(raw):
        l = raw[i]
        if re.search(rf'Ch {c}, p\.[ivx\d]+\s*$', l) or re.match(rf'^\s*Ch {c}, p\.[ivx\d]+\s', l):   # running header
            d = re.search(rf'({MONTHS}) \d{{4}}', l)
            if d: dates[d.group(0)] += 1
            # a long running title wraps onto a second header line (chapter 34); learn it from the first page and drop repeats
            nxt = raw[i + 1].strip() if i + 1 < len(raw) else ''
            if second is None: second = nxt if (nxt and nxt.isupper() and len(nxt) < 40 and not nxt.startswith('CHAPTER')) else ''
            if second and nxt == second: i += 1
            i += 1; continue
        keep.append(l); i += 1
    assert len(dates) == 1, (c, dates)
    edition = list(dates)[0]
    lines = clean_pdftext('\n'.join(keep)).split('\n')
    title = next(re.sub(r'\s+', ' ', lines[j + 1].strip()) + (' ' + re.sub(r'\s+', ' ', lines[j + 2].strip()) if lines[j + 2].strip() and not lines[j + 2].strip().startswith(('Rule', 'PREAMBLE')) and lines[j + 2].strip() != 'GRIEVANCE COMMISSION' else '')
                 for j, l in enumerate(lines) if l.strip() == f'CHAPTER {c}')
    num = rf'{c}[:.][\d.]*\d'
    toc, body, o = [], [], []
    for l in lines:
        t = re.match(rf'^\s*Rules? ({num}(?: to {num})?)\s{{2,}}\S', l)
        b = re.match(rf'^Rules? ({num}(?: to {num})?)\.? (?!—)\S', l)
        if t: toc.append(t.group(1))
        elif b and b.group(1) not in body:
            body.append(b.group(1)); o += ['', f'## Rule {b.group(1)}', '']
        o.append(l)
    return '\n'.join(o).strip('\n') + '\n', title, edition, body, toc

def check(c, body, toc):
    miss = [t for t in toc if t not in body]; extra = [b for b in body if b not in toc]
    print(f'ch {c}: body headings {len(body)}, contents entries {len(toc)}, contents not found {miss}, not in contents {extra}')
    return miss

def src_para(parts):
    rows = '; '.join(f'chapter {c} ("{t}"), running-header date {e}, {U.format(c=c)}' for c, t, e in parts)
    return (f"**Source:** Iowa Court Rules, published by the Iowa Legislature (Legislative Services Agency) at {LIST}: {rows}. Retrieved {RET} by direct download of each chapter PDF. "
            "The running-header date is the date printed at the top of every page of the chapter; it is the date of that chapter's last republication, not an effective date. "
            "Text extracted with `pdftotext -layout`; page headers and page numbers removed; `## Rule` markers added at each rule's heading in the body. Nothing reworded. "
            "The bracketed notes after each rule (\"[Court Order ...]\") are the publication's own history notes.")

# ---------- rpc.md
t, title, ed, body, toc = chapter(32)
miss32 = check(32, body, toc)
reserved = [m for m in miss32]
open(f'{out}/rpc.md', 'w').write(f"""# Iowa Rules of Professional Conduct (Iowa Court Rules, Chapter 32)

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments ({len(body)} rule headings). -->

{src_para([(32, title, ed)])}

Rules are numbered in the form "32:1.7"; the text itself refers to them as "rule 32:1.7". Each rule is followed by its Comment.{(' Contents entries with no heading in the body: ' + ', '.join(reserved) + ' (see the contents list; they are shown there as reserved).') if reserved else ''}

---

""" + t)

# ---------- disciplinary-procedure.md
parts, texts, counts = [], [], []
for c in (34, 35, 36):
    t, title, ed, body, toc = chapter(c); check(c, body, toc)
    parts.append((c, title, ed)); counts.append(len(body))
    texts.append(f'# Chapter {c}: {title}\n\n{t}')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Iowa Attorney Discipline: Iowa Court Rules, Chapters 34, 35 and 36

<!-- MATERIALS STATUS ({RET}): ON FILE in full: chapter 34 ({counts[0]} rule headings), chapter 35 ({counts[1]}), chapter 36 ({counts[2]}). -->

{src_para(parts)}

Chapter 34 holds the administrative and general provisions of the Iowa Supreme Court Grievance Commission and the Iowa Supreme Court Attorney Disciplinary Board. Chapter 35 is the Attorney Disciplinary Board's rules of procedure. Chapter 36 is the Grievance Commission's rules of procedure. Forms printed at the end of chapters 35 and 36 are kept as extracted.

---

""" + '\n---\n\n'.join(texts))

# ---------- admission-discipline.md
parts, texts, counts = [], [], []
for c in (31, 33, 37, 39, 41, 45):
    t, title, ed, body, toc = chapter(c); check(c, body, toc)
    parts.append((c, title, ed)); counts.append((c, len(body)))
    texts.append(f'# Chapter {c}: {title}\n\n{t}')
open(f'{out}/admission-discipline.md', 'w').write(f"""# Iowa Admission, Professionalism Standards, Unauthorized Practice, Client Security, CLE and Trust Account Rules: Iowa Court Rules, Chapters 31, 33, 37, 39, 41 and 45

<!-- MATERIALS STATUS ({RET}): ON FILE in full: {', '.join(f'chapter {c} ({n} rule headings)' for c, n in counts)}. NOT ON FILE: chapters 38, 40, 42, 43, 44 and 49. -->

{src_para(parts)}

Chapter 31 covers admission to the bar, including admission pro hac vice (rule 31.14), house counsel registration (rule 31.16) and related matters. Chapter 33 is the Standards for Professional Conduct. Chapter 37 is the Commission on the Unauthorized Practice of Law. Chapter 39 is the Client Security Commission. Chapter 41 is Continuing Legal Education for Lawyers. Chapter 45 is the Client Trust Account Rules. Forms that the chapter PDFs carry as page images are not reproduced; only their captions appear.

**Not on file:** chapter 38 (Rules of Procedure of the Commission on the Unauthorized Practice of Law), chapter 40 (Regulations of the Client Security Commission), chapter 42 (Regulations of the Commission on Continuing Legal Education), chapters 43 and 44 (Lawyer Trust Account Commission), chapter 49 (Office of Professional Regulation), and the Iowa Code. All chapters are listed at {LIST}.

---

""" + '\n---\n\n'.join(texts))

# ---------- opinions (pointer)
open(f'{out}/opinions-index.md', 'w').write(f"""# Iowa Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The Iowa State Bar Association's page https://www.iowabar.org/?pg=EthicsOpinions (read {RET}) says that "The ISBA Ethics and Practice Guidelines Committee issues advisory opinions on the proper interpretation of the Iowa Rules of Professional Conduct. Legal ethics opinions are advisory only and are not binding upon any member of the ISBA or any attorney licensed to practice in the state of Iowa." The same page states that the Association's advisory opinions and practice guidelines "do not have the force of law and are not binding on the Iowa Supreme Court".

**Why not bundled.** The Association is a bar association, not a court body or state agency. Its Terms and Conditions page (https://www.iowabar.org/?pg=TermsandConditions, read {RET}) includes: "You agree not to reproduce, duplicate, copy, sell, trade, resell, or exploit for any purpose, any portion or information from your use of the Services". Whether that reaches the opinions is unclear, so they were left out.

Do not state the number, date or holding of any Iowa ethics opinion from memory. Tell the user an opinion may exist and must be read at the Association's page above.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Iowa Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Iowa ethics opinion from memory.
""")

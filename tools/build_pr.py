"""Build Puerto Rico reference files. Sources are in Spanish and are kept in Spanish.
Usage: python3 -I tools/build_pr.py <src dir> <out references dir>
<src dir> holds pr_rcp.pdf, pr_er202502.pdf, pr_rts.pdf, pr_junta.pdf, pr_codigo1970.pdf and news_rcp.html (see BUILD-NOTES)."""
import re, sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
B = 'https://poderjudicial.pr'
LIST = B + '/leyes-y-reglamentos-de-la-rama-judicial/'

def pages(p):
    return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout.split('\f')
def squash(s): return re.sub(r'\s+', '', s)

def mark(lines, rx, label, lo=0, hi=None):
    """Marker before the last line-start occurrence of each heading (earlier ones are contents lines)."""
    last = {}
    for i, l in enumerate(lines):
        if i < lo or (hi is not None and i >= hi): continue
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

# ---------- effective date: two statements published by the Poder Judicial
news = html.unescape(re.sub(r'<[^>]+>', '', open(f'{src}/news_rcp.html', errors='replace').read()))
news = re.sub(r'\s+', ' ', news)
NEWS_Q = 'Las nuevas reglas entrarán en vigor el 1 de enero de 2026, fecha en que quedará derogado el Código de Ética Profesional actual, aprobado en 1970.'
assert NEWS_Q in news
# Paragraph on page 6 of Resolución ER-2025-02. The PDF is a scanned image; this paragraph was read from the page image
# and typed by hand. The check below compares its key phrases against the scan's (imperfect) text layer.
ER_Q = ('Las nuevas Reglas de Conducta Profesional entrarán en vigor el 1 de enero de 2026, de manera que la comunidad '
        'jurídica se familiarice con el nuevo cuerpo ético normativo. Consecuentemente, a partir de esta fecha, quedarán derogados '
        'los Cánones de Ética Profesional de 1970. No obstante, los procesos disciplinarios por las violaciones éticas previas a '
        'la vigencia de estas reglas se regirán por los Cánones de Ética Profesional de 1970. Las disposiciones de la Regla '
        '7.2(b)(2) relacionadas con el servicio de referido de abogadas y abogados no entrarán en vigor hasta que este '
        'Tribunal apruebe los criterios para cualificarlo.')
er = squash('\n'.join(pages(f'{src}/pr_er202502.pdf')))
for frag in ['entrarán en vigor el 1 de enero de 2026', 'quedarán derogados', 'previas a la vigencia de estas reglas se regirán por los Cánones',
             'relacionadas con el servicio de referido de abogadas y abogados no entrarán en vigor hasta que este Tribunal apruebe los criterios']:
    assert squash(frag) in er, frag

# ---------- rpc.md
pg = pages(f'{src}/pr_rcp.pdf')
o = []
for p in pg:
    ls = p.split('\n'); i = 0
    while i < len(ls) and not ls[i].strip(): i += 1
    if i < len(ls) and re.fullmatch(r'ReglasdeConductaProfesionaldePuertoRico\|\d+', squash(ls[i])): ls[i] = ''
    o.append('\n'.join(ls))
L = clean_pdftext('\n'.join(o)).split('\n')
toc_end = next(i for i, l in enumerate(L) if l.strip() == 'ALCANCE DE LAS REGLAS')
toc = list(dict.fromkeys(m.group(1) for l in L[:toc_end] for m in [re.match(r'^\s*REGLA (\d\.\d+)\.\s', l)] if m))
o, found = mark(L, r'^\s*REGLA (\d\.\d+)\.\s', 'Regla', lo=toc_end)
o2 = []
for l in o:
    if l.strip() == 'ALCANCE DE LAS REGLAS': o2 += ['', '## Alcance de las Reglas', '']
    o2.append(l)
ncom = sum(1 for l in L if l.strip() == 'COMENTARIOS' or l.strip() == 'COMENTARIO')
print('rpc reglas', len(found), 'toc', len(toc), 'diff', sorted(set(toc) ^ set(found)), 'comentarios headings', ncom)
assert set(toc) == set(found)
open(f'{out}/rpc.md', 'w').write(f"""# Reglas de Conducta Profesional de Puerto Rico

<!-- MATERIALS STATUS ({RET}): ON FILE in full, in Spanish, with the Tribunal Supremo's comentarios and fe de errata ({len(found)} reglas). Not translated. -->

**Source:** Tribunal Supremo de Puerto Rico, "Reglas de Conducta Profesional de Puerto Rico (In Re Reglas de Conducta Profesional de Puerto Rico, Resolución ER-2025-02, aprobada el 17 de junio de 2025)", {B}/Documentos/Supremo/Reglas/Reglas-Conducta-Profesional-Puerto-Rico.pdf, linked from {LIST} and from {B}/reglas-de-conducta-profesional/, retrieved {RET}. This compilation includes a "Fe de errata" correcting typographical errors in the text published with the resolution. Text extracted with `pdftotext -layout`; page numbers and the per-page running title removed; `## Regla` markers added. Nothing reworded and nothing translated.

**In force since January 1, 2026.** Two statements on the Poder Judicial's site, both retrieved {RET}:

- Press release of June 17, 2025, {B}/tribunal-supremo-aprueba-las-nuevas-reglas-de-conducta-profesional-para-la-abogacia-y-la-notaria-en-puerto-rico/ : "{NEWS_Q}"
- Resolución ER-2025-02 (June 17, 2025), page 6, {B}/Documentos/Resolucion/2025/ER-2025-02.pdf : "{ER_Q}" (That PDF is a scanned image. This paragraph was read from the page image and typed by hand for this build; a footnote mark after "1970" is left out. Read the resolution itself before quoting it.)

Whether the Tribunal has since approved the criteria for the lawyer referral service mentioned in the last sentence, and whether any rule has been amended after this compilation, was not confirmed in this build. The court's site also offers an English version ({B}/Documentos/Supremo/Reglas/Rules-of-Professional-Conduct.pdf); it is not bundled.

The Código de Ética Profesional of 1970, which the resolution says continues to govern disciplinary proceedings for conduct before January 1, 2026, is in `codigo-etica-1970.md`.

---

""" + '\n'.join(o2) + '\n')

# ---------- Reglamento del Tribunal Supremo: Reglas 12-13 (admission) and 14-15 (discipline)
R = clean_pdftext('\n'.join(pages(f'{src}/pr_rts.pdf'))).split('\n')
head = {}
for i, l in enumerate(R):
    m = re.match(r'^Regla (\d+)\. [A-ZÁÉÍÓÚ]', l)
    if m and m.group(1) not in head: head[m.group(1)] = i
assert [head[str(n)] for n in range(1, 54)] == sorted(head[str(n)] for n in range(1, 54)) and len(head) == 53
def rts(a, b):
    seg = R[head[str(a)]:head[str(b + 1)]]
    o = []
    for l in seg:
        m = re.match(r'^Regla (\d+)\. [A-ZÁÉÍÓÚ]', l)
        if m and int(m.group(1)) in range(a, b + 1) and R[head[m.group(1)]] == l: o += ['', f'## Regla {m.group(1)} del Reglamento del Tribunal Supremo', '']
        o.append(l)
    return '\n'.join(o).rstrip('\n') + '\n'
RTS_SRC = (f'Tribunal Supremo de Puerto Rico, "Reglamento del Tribunal Supremo de Puerto Rico (2011)", {B}/Documentos/Supremo/Reglas/Reglamento-Tribunal-Supremo.pdf, '
           f'linked from {LIST}, retrieved {RET}. The compilation\'s first page lists the amending resolutions it includes; the latest is "Resolución ER-2023-0001 aprobada el 14 de junio de 2023". '
           'Later amendments were not checked in this build.')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Puerto Rico: Procedimiento disciplinario (Reglamento del Tribunal Supremo, Reglas 14 y 15)

<!-- MATERIALS STATUS ({RET}): ON FILE in Spanish: Regla 14 (Quejas y procedimientos disciplinarios contra abogados, abogadas, notarios y notarias) and Regla 15 (Casos de incapacidad mental de abogados y abogadas) of the Reglamento del Tribunal Supremo. The rest of that Reglamento is not reproduced here (Reglas 12 and 13 are in admission-discipline.md). -->

**Source:** {RTS_SRC} Text extracted with `pdftotext -layout`; page numbers removed; `## Regla` markers added. Footnotes of the compilation that fall on the same pages are kept where they appear. Nothing reworded and nothing translated.

This compilation predates the Reglas de Conducta Profesional that took effect on January 1, 2026, so its text may still refer to the Código or Cánones de Ética Profesional. Resolución ER-2025-02 asks the court's committee to prepare a draft of "Reglas de Procedimiento para Asuntos Disciplinarios"; whether such rules have been adopted was not confirmed in this build.

---

""" + rts(14, 15))

# ---------- admission-discipline.md: Reglas 12-13 RTS + Reglamento de admisión (Junta Examinadora)
pg = pages(f'{src}/pr_junta.pdf')
o = []
for p in pg:
    ls = p.split('\n'); i = 0
    while i < len(ls) and not ls[i].strip(): i += 1
    if i + 1 < len(ls) and re.match(r'^Reglamento para la Admisión de Aspirantes al\s+Página \d+ de \d+\s*$', ls[i].strip()) and ls[i + 1].strip() == 'Ejercicio de la Abogacía y la Notaría':
        ls[i] = ls[i + 1] = ''
    while ls and not ls[-1].strip(): ls.pop()
    if ls and re.fullmatch(r'\s*[ivx]+\s*', ls[-1]): ls.pop()
    o.append('\n'.join(ls))
J = clean_pdftext('\n'.join(o)).split('\n')
jtoc_end = next(i for i, l in enumerate(J) if re.match(r'^Regla 1\.1 - Base jurídica\s*$', l))
jtoc = list(dict.fromkeys(m.group(1) for l in J[:jtoc_end] for m in [re.match(r'^\s+Regla (\d+(?:\.\d+)*) -', l)] if m))
jo, jfound = mark(J, r'^\s*Regla (\d+(?:\.\d+)*) ?[-–](?:\s|$)', 'Regla', lo=jtoc_end)
assert set(jtoc) == set(jfound)
print('junta reglas', len(jfound), 'toc', len(jtoc), 'diff', sorted(set(jtoc) ^ set(jfound)))
open(f'{out}/admission-discipline.md', 'w').write(f"""# Puerto Rico: Admisión al ejercicio de la abogacía y la notaría

<!-- MATERIALS STATUS ({RET}): ON FILE in Spanish: (1) Reglas 12 and 13 of the Reglamento del Tribunal Supremo; (2) the Reglamento para la Admisión de Aspirantes al Ejercicio de la Abogacía y la Notaría, "Revisado a octubre de 2022" ({len(jfound)} regla headings). NOT on file: the Reglamento del Programa de Educación Jurídica Continua, the Ley Notarial and Reglamento Notarial, and any trust-account provisions outside the Reglas de Conducta Profesional. -->

**Sources.**

1. {RTS_SRC}
2. Tribunal Supremo de Puerto Rico, Junta Examinadora de Aspirantes al Ejercicio de la Abogacía y la Notaría, "Reglamento para la Admisión de Aspirantes al Ejercicio de la Abogacía y la Notaría (Revisado a octubre de 2022)", {B}/Documentos/junta/reglamento/REGLAMENTO-JUNTA-ENMENDADO.PDF, linked from {LIST}, retrieved {RET}. Amendments after October 2022 were not checked in this build.

Text extracted with `pdftotext -layout`; page numbers and the per-page running title removed; `##` markers added. Nothing reworded and nothing translated.

The Reglamento del Programa de Educación Jurídica Continua is published at {B}/Documentos/Supremo/PEJC/Reglamento-PEJC.pdf (not bundled).

---

# Parte 1. Reglamento del Tribunal Supremo, Reglas 12 y 13

""" + rts(12, 13) + """
---

# Parte 2. Reglamento para la Admisión de Aspirantes al Ejercicio de la Abogacía y la Notaría

""" + '\n'.join(jo) + '\n')

# ---------- codigo-etica-1970.md
pg = pages(f'{src}/pr_codigo1970.pdf')
o = []
for p in pg:
    ls = p.split('\n'); i = 0
    while i < len(ls) and not ls[i].strip(): i += 1
    if i < len(ls) and ls[i].strip() == 'Cánones de Ética Profesional': ls[i] = ''
    while ls and not ls[-1].strip(): ls.pop()
    if ls and re.fullmatch(r'\s*[ivx]+\s*', ls[-1]): ls.pop()
    o.append('\n'.join(ls))
C = clean_pdftext('\n'.join(o)).split('\n')
ctoc = list(dict.fromkeys(m.group(1) for l in C for m in [re.match(r'^Canon (\d+)\.\s', l)] if m))
co, cfound = mark(C, r'^\s*Canon (\d+)\.\s?-', 'Canon')
print('canones', len(cfound), 'toc', len(ctoc), 'diff', sorted(set(ctoc) ^ set(cfound), key=int))
open(f'{out}/codigo-etica-1970.md', 'w').write(f"""# Puerto Rico: Código de Ética Profesional (1970), según enmendado

<!-- MATERIALS STATUS ({RET}): ON FILE in Spanish ({len(cfound)} cánones). FORMER CODE: superseded on January 1, 2026 by the Reglas de Conducta Profesional de Puerto Rico (see rpc.md). Kept because Resolución ER-2025-02 says disciplinary proceedings for conduct before that date are governed by these Cánones. -->

**Source:** Tribunal Supremo de Puerto Rico, Secretariado de la Conferencia Judicial y Notarial, "Código de Ética Profesional (1970) (Según enmendado)", {B}/Documentos/Leyes-Reglamentos/Codigo-de-Etica-Profesional-de-Puerto-Rico-1970.pdf, linked from {LIST}, retrieved {RET}. The document states that it reflects the law "vigente a diciembre de 2015". Text extracted with `pdftotext -layout`; page numbers and the per-page running title removed; `## Canon` markers added. Nothing reworded and nothing translated.

Do not apply this code to conduct on or after January 1, 2026.

---

""" + '\n'.join(co) + '\n')

# ---------- opinions (pointer files)
open(f'{out}/opinions-index.md', 'w').write(f"""# Puerto Rico Ethics Opinions: Status

<!-- MATERIALS STATUS ({RET}): NO advisory opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. No list of advisory ethics opinions was found on the Poder Judicial site ({B}/) during this build. The Colegio de Abogados y Abogadas de Puerto Rico site (https://www.capr.org/) was not read in this build, so whether it publishes ethics opinions, and on what terms, is not confirmed.

Decisions of the Tribunal Supremo de Puerto Rico, including disciplinary decisions (In re ...), are published at {B}/tribunal-supremo/decisiones-del-tribunal-supremo/. The separate [judicial decision](ethics-ruling.md) contains 2024 TSPR 118 under the former code. Decisions that interpret the Cánones of the 1970 code were decided under the former code; the Reglas de Conducta Profesional have been in force only since January 1, 2026.

Do not state the citation, date or holding of any Puerto Rico decision or opinion from memory.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Puerto Rico Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No advisory opinion text is on file. See `opinions-index.md`.
""")

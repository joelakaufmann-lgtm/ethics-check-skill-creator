"""Read a two-column PDF in reading order (helper for build_id.py and build_hi.py).

`pdftotext -layout` interleaves the two columns of these PDFs and plain `pdftotext` follows
a scrambled tag order, so each page is cut into bands: a line with no gap at the gutter is a
full-width band; between such bands the left column is read before the right column.
Each band is extracted with `pdftotext -layout` cropped to the band. No text is changed.
"""
import csv, collections, subprocess

def zones(pdf):
    """Return {page: [(kind, y0, y1, x0, x1), ...]} in reading order.
    Words are grouped into rows. A row is a column row at position c if c falls in a gap of 7 points
    or more between its words, or the row lies wholly to one side of c. The gutter centre g is the
    middle of the widest run of positions that the most rows agree on; a row that does not agree is
    a full-width line. A page where fewer than half the rows agree, or where more than 15 percent of
    the rows (and at least four) are full-width, is read as a single column."""
    tsv = subprocess.run(['pdftotext', '-tsv', pdf, '-'], capture_output=True, text=True).stdout
    W = collections.defaultdict(list); size = {}
    for r in csv.reader(tsv.split('\n'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if len(r) < 12 or r[0] == 'level': continue
        pg = int(r[1]); x, y, w, h = map(float, r[6:10])
        if r[0] == '1': size[pg] = (w, h)
        elif r[0] == '5': W[pg].append((x, y, w, h))
    out = {}
    for pg in sorted(size):
        pw, ph = size[pg]; ws = sorted(W[pg], key=lambda t: (t[1] + t[3] / 2, t[0]))
        if not ws: out[pg] = []; continue
        rows = []
        for wd in ws:
            mid = wd[1] + wd[3] / 2
            if rows and abs(mid - rows[-1][0]) < 3: rows[-1][1].append(wd)
            else: rows.append([mid, [wd]])
        free = []                                   # per row: intervals with no word, at least 7 points wide
        for mid, r in rows:
            r.sort(); iv = [(0, r[0][0])]
            for u, v in zip(r, r[1:]):
                if v[0] - (u[0] + u[2]) >= 7: iv.append((u[0] + u[2], v[0]))
            iv.append((max(x + w for x, y, w, h in r), pw)); free.append(iv)
        xs = [250 + i * 0.5 for i in range(221)]
        cnt = [sum(1 for iv in free if any(a < c < b for a, b in iv)) for c in xs]
        top = max(cnt); best = (0, 0); i = 0
        while i < len(xs):
            if cnt[i] == top:
                j = i
                while j + 1 < len(xs) and cnt[j + 1] == top: j += 1
                if j - i > best[1] - best[0]: best = (i, j)
                i = j + 1
            else: i += 1
        if top < 0.5 * len(rows):
            out[pg] = [('F', 0, ph, 0, pw)]; continue
        g = (xs[best[0]] + xs[best[1]]) / 2
        wide = sum(1 for iv in free if not any(a < g < b for a, b in iv))
        if wide >= 4 and wide > 0.15 * len(rows):
            out[pg] = [('F', 0, ph, 0, pw)]; continue
        bands = []
        for (mid, r), iv in zip(rows, free):
            if any(a < g < b for a, b in iv): continue
            a, b = min(y for x, y, w, h in r), max(y + h for x, y, w, h in r)
            if bands and a <= bands[-1][1] + 1: bands[-1][1] = max(bands[-1][1], b)
            else: bands.append([a, b])
        z = []; cur = 0.0
        for a, b in bands:
            a -= 1.5; b += 1.5
            if a > cur + 2 and any(cur <= y < a for x, y, w, h in ws):
                z.append(('L', cur, a, 0, g)); z.append(('R', cur, a, g, pw))
            z.append(('F', a, b, 0, pw)); cur = b
        if any(y >= cur for x, y, w, h in ws):
            z.append(('L', cur, ph, 0, g)); z.append(('R', cur, ph, g, pw))
        out[pg] = z
    return out

def crop(pdf, pg, y0, y1, x0, x1):
    a = ['pdftotext', '-layout', '-f', str(pg), '-l', str(pg), '-x', str(int(round(x0))), '-y', str(int(round(y0))),
         '-W', str(int(round(x1 - x0))), '-H', str(int(round(y1 - y0))), pdf, '-']
    return subprocess.run(a, capture_output=True, text=True).stdout.replace('\f', '\n')

def dedent(t):
    ls = t.split('\n'); ind = [len(l) - len(l.lstrip()) for l in ls if l.strip()]
    k = min(ind) if ind else 0
    return '\n'.join(l[k:].rstrip() for l in ls).strip('\n')

def pages(pdf):
    """Return [(page number, text)] with columns in reading order."""
    out = []
    for pg, zs in zones(pdf).items():
        parts = [dedent(crop(pdf, pg, a, b, c, d)) for k, a, b, c, d in zs]
        out.append((pg, '\n'.join(p for p in parts if p.strip())))
    return out

import re, html

def clean_pdftext(t):
    """Light cleanup of `pdftotext -layout` output. Text itself is not reworded or reflowed."""
    t = t.replace('\f', '\n')
    out = []
    for line in t.split('\n'):
        line = line.rstrip()
        if re.fullmatch(r'\s*-?\s*\d{1,4}\s*-?', line):   # bare page number
            continue
        out.append(line)
    t = '\n'.join(out)
    t = re.sub(r'\n{4,}', '\n\n\n', t)
    return t.strip('\n') + '\n'

def norm(s):
    return re.sub(r'[^a-z0-9]+', '', s.lower().replace('’', "'"))

def html_to_text(fragment):
    """Convert an HTML fragment to plain text, preserving paragraph breaks. No rewording."""
    s = re.sub(r'(?is)<(script|style|svg|button|form|nav)\b.*?</\1>', '', fragment)
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|div|h[1-6]|li|tr|blockquote|section|ul|ol|table)>', '\n\n', s)
    s = re.sub(r'(?i)<li[^>]*>', '- ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = '\n'.join(l.strip() for l in s.split('\n'))
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()

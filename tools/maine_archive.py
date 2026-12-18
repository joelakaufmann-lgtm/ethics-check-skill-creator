"""Validate copies of Maine PEC 221 from the public Board website. Prints metadata only.

Usage: python3 -I tools/maine_archive.py SOURCE MAINE_SRC NEW_MARKS_FILE
SOURCE holds the reviewed standalone and combined Board pages. MAINE_SRC
is the input to build_me.py. Compare the resulting file to maine-marks.json.
Save Internet Archive identity replays (timestamp followed by id_) under the
filenames listed below. Browser reader pages rewrite links and will not match.
"""
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import html_to_text


OFFICIAL = "https://www.mebaroverseers.org/attorney_services/opinion.html"
OPINION = OFFICIAL + "?id=2261243"
INDIVIDUAL = "8957d2fa9ebfa097ea2248b43e3ebbf880d75846fb3c407aac646f925a3bc8a3"
BODY = "0d35267c30f661dc4fcca7e5bfa6db57882dddc1dca1283335dff6894e47bb73"
HEADER = "db4638cc631b50eeeeb557a1e84bbaedba714456a77422cbb75db533117ecbc8"
SOURCES = [
    ("combined2020.html", "20201112003625", OFFICIAL, "89af9036734c0cc21f3e6f1433d0333c475d3c660c122e42a408ca4b9b51e7d0", BODY),
    ("20210116212933.html", "20210116212933", OPINION, INDIVIDUAL, BODY),
    ("combined2022.html", "20221011052935", OFFICIAL.replace("www.", ""), "2e69a839a5943ed8da37abca9c84fe500ccfb5cd6c9f392781f34939323e6413", BODY),
    ("20221208033310.html", "20221208033310", OPINION, INDIVIDUAL, BODY),
    ("20240523091453.html", "20240523091453", OPINION, "73f9a74261ae28eb9ca8f75092643640338d76904ed7507f41c6ce29d2f3f8d8", HEADER),
    ("op221.html", "", OPINION, "4cbf798e4444233db5efd2cf3f9542e83ea57ebcf5dee0c2e8dfb151cef52e96", HEADER),
]


def extract(raw):
    start = b"<h1>Opinion #221."
    if raw.count(start) != 1:
        raise ValueError("Expected exactly one heading for #221.")
    article, end, tail = raw[raw.index(start):].partition(b"<hr>")
    if not end or not tail.lstrip().startswith(b"<h2>Enduring Ethics Opinion</h2>"):
        raise ValueError("Check article boundary. Do not truncate at the internal <hr/> before the four footnotes.")
    return article.strip()


def validate(source):
    for name, stamp, site, checksum, article_hash in SOURCES:
        raw = (source / name).read_bytes()
        if sha256(raw).hexdigest() != checksum:
            raise ValueError(f"{name} has changed. Review publisher identity and edition.")
        text = extract(raw)
        if sha256(text).hexdigest() != article_hash:
            raise ValueError(f"{name} article mismatch.")
        notes = re.findall(rb"<sup>(\d+)</sup>", text)
        if notes != ([b"1", b"2", b"3", b"4"] * 2 if article_hash == BODY else []):
            raise ValueError(f"{name} footnotes mismatch.")
        yield dict(filename=name, fetched="2026-12-17", source=site,
                   archive_utc=stamp, raw_url=f"https://web.archive.org/web/{stamp}id_/{site}" if stamp else site,
                   file_bytes=len(raw), sha256=checksum, article_bytes=len(text),
                   article_sha256=article_hash, notes=len(notes)//2)



def sections(raw):
    """Normalize article markup exactly as in the December Board build."""
    try:
        content = raw.decode("utf-8")
    except UnicodeDecodeError:
        content = raw.decode("cp1252", errors="replace")
    result = {}
    for part in content.split("<h1>Opinion #")[1:]:
        n = int(re.match(r"\d+", part)[0])
        if n in result:
            raise ValueError(f"Duplicate opinion {n}")
        text = part.split("</h1>", 1)[1].split("<h2>Enduring Ethics Opinion</h2>", 1)[0]
        text = re.sub(r"(?is)<h2>\s*Issued by the Professional Ethics Commission\s*</h2>", "", text, count=1)
        text = re.sub(r"(?is)<sup>\s*(.*?)\s*</sup>", r"[\1]", text)
        result[n] = html_to_text(re.sub(r"(?i)<hr\s*/?>", "\n\n", text))
    return result


def aligned_marks(text):
    # Index a gap by the number of ASCII letters/digits before it. This avoids
    # reliance on whitespace offsets or repeated phrase matching.
    letters, gaps = [], {}
    for part in re.finditer(r"[A-Za-z0-9]+|[^A-Za-z0-9]+", text):
        if part[0].isascii() and part[0].isalnum():
            letters.extend(part[0])
        else:
            gaps[len(letters)] = part
    return "".join(letters), gaps


def recover(present, first, second):
    key, current = aligned_marks(present)
    a, earlier = aligned_marks(first)
    b, later = aligned_marks(second)
    if key != a or key != b:
        raise ValueError("Changed letters or numbers. Review the entire opinion.")
    fixes = {}
    for position, gap in current.items():
        if gap[0] != "?" or position not in earlier or position not in later:
            continue
        mark = earlier[position][0]
        if mark in {"’", "—", "…"} and later[position][0] == mark:
            fixes[str(gap.start())] = mark
    return fixes


def restore(n, body, patches):
    if str(n) not in patches:
        return body
    digest, fixes = patches[str(n)]
    if sha256(body.encode()).hexdigest() != digest:
        raise ValueError(f"Opinion {n} has changed. Recheck the archived punctuation.")
    chars = list(body)
    for key, mark in fixes.items():
        i = int(key)
        if i < 1 or i >= len(chars)-1 or chars[i] != "?" or mark not in {"’", "—", "…"}:
            raise ValueError(f"Invalid punctuation change at {n}, offset {i}")
        chars[i] = mark
    return "".join(chars)


def build(source, originals):
    list(validate(source))
    earlier, later = [sections((source / f"combined{year}.html").read_bytes()) for year in (2020, 2022)]
    current = {}
    for raw in (originals / "ops").glob("*.html"):
        entry = sections(raw.read_bytes())
        if len(entry) != 1 or current.keys() & entry.keys():
            raise ValueError(f"Check opinion identifier in {raw.name}")
        current.update(entry)
    for corpus, total in [(earlier, 223), (later, 225), (current, 229)]:
        if set(corpus) != set(range(1, total+1)):
            raise ValueError("Unexpected Board opinion series")
    rows = []
    for n in sorted(earlier.keys() - {221}):
        fixes = recover(current[n], earlier[n], later[n])
        if fixes:
            record = [sha256(current[n].encode()).hexdigest(), fixes]
            rows.append(f'  "{n}": ' + json.dumps(record, ensure_ascii=False))
    return "{\n" + ",\n".join(rows) + "\n}\n"


if __name__ == "__main__":
    source, originals, output = map(Path, sys.argv[1:])
    table = build(source, originals)
    with output.open("x", encoding="utf-8") as stream:
        stream.write(table)

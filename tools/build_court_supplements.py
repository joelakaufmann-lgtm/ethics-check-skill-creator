"""Offline Iowa commission rules and future-only Kentucky order extraction.

Run with ia or ky, the source PDF directory, and a staged references directory.
Source filenames match the court and legislature links below.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


IA_BASE = "https://www.legis.iowa.gov/docs/ACO/CR/LINC/"
KY_BASE = "https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/"
PINS = {
    "11-30-2026.chapter.38.pdf": "c5f61d8312f626f34a41dbdefaeec9434d4d965b4342c12623effdd7404391fa",
    "11-30-2026.chapter.40.pdf": "4fd390ae51c5ffd2a47e49ba6afcdce4bb00096b69a5a3bd8c9e9d524f3a2a11",
    "11-30-2026.chapter.42.pdf": "3d99648f5c800b3ee5f2e47864edb5c7b41fdff59401d92b50f3d4409655142b",
    "11-30-2026.chapter.43.pdf": "f36f88b572a1b7cbf0c037d74f27fcaa3b70339811062997a9a17f206bce0d3a",
    "11-30-2026.chapter.44.pdf": "f957670ee8fe194f054eff2e191d0a2627123d9f24052dc7b7258d4df36c55b5",
    "11-30-2026.chapter.49.pdf": "6055d5211a7541a242b071b46a007ddc70f3e1263d146067457e04fdf7434fc6",
    "202642.pdf": "f8426fb94464da7721c7430b5479f0b9b51139de9fd3122386c184df2a576e26",
}
IOWA = {
    38: ("Unauthorized practice procedure", 9),
    40: ("Client Security Commission regulations", 6),
    42: ("Continuing legal education regulations", 11),
    43: ("Lawyer Trust Account Commission", 8),
    44: ("Grant criteria and guidelines", 15),
    49: ("Office of Professional Regulation", 5),
}


def pages(path):
    if sha256(path.read_bytes()).hexdigest() != PINS[path.name]:
        raise ValueError(f"Inspect changed source before rebuilding {path.name}")
    raw = subprocess.check_output(["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"]).decode()
    return [text.strip() for text in raw.rstrip("\f").split("\f")]


def iowa(src):
    parts = [
        "# Iowa Court Rules · Commission regulations and procedure",
        "Iowa Legislature, November 30, 2026 edition, retrieved December 16. "
        "Consult the bracketed rule histories for effective dates. "
        "This supplement omits the image-based grant forms in rule 44.21. "
        "Use the official chapter PDF for the forms and original layout.",
        "Read 38 with 37 for unauthorized practice, 40 with 39 for client security and "
        "42 with 41 for continuing education. Use 43 and 44 for the trust account "
        "commission and grants. For lawyer account duties turn to chapter 45 in "
        "`admission-discipline.md` and rule 32:1.15 in `rpc.md`."
    ]
    for chapter, (title, count) in IOWA.items():
        name = f"11-30-2026.chapter.{chapter}.pdf"
        source = pages(src / name)
        # Page 1 lists the rules. Chapter 44 grant forms begin on PDF page 7.
        body = "\n".join(source[1:6] if chapter == 44 else source[1:])
        pattern = rf"^Rule ({chapter}\.\d+)\s"
        expected = [f"{chapter}.{n}" for n in range(1, count + 1)]
        if re.findall(pattern, source[0], re.M) != expected + (["44.21"] if chapter == 44 else []):
            raise ValueError(f"Review chapter {chapter} contents")
        if re.findall(pattern, body, re.M) != expected:
            raise ValueError(f"Review chapter {chapter} rule headings")
        parts.append(f"## Chapter {chapter} · {title}\n\n[Official PDF]({IA_BASE}{name})")
        for line in body.splitlines():
            match = re.match(pattern, line)
            if match:
                parts.append(f"## Rule {match[1]}")
            if line.strip():
                parts.append(line.rstrip())
        if chapter == 44:
            parts.append(f"[Rule 44.21 · Ten grant forms]({IA_BASE}{name}#page=7)")
    body = "\n".join(f"\n{v}\n" if v.startswith(("##", "[Rule")) else v for v in parts[3:])
    return "\n\n".join(parts[:3]) + "\n" + body.rstrip() + "\n"


def kentucky(src):
    name = "202642.pdf"
    source = pages(src / name)
    if (len(source) != 207 or "effective July 1, 2027" not in " ".join(source[0].split())
            or "SCR 3.06(1.15)" not in source[50] or "23rd day of November 2026" not in source[-1]):
        raise ValueError("Verify order edition, page count, numbering and operative date")
    parts = [
        "# Kentucky · Future amendments only · July 1, 2027",
        f"[Supreme Court of Kentucky Order 2026-42]({KY_BASE}{name}), entered November 23, "
        "2026 and retrieved December 16, 2026. Effective July 1, 2027 until further order. "
        "Never apply these amendments to earlier conduct. For later dates verify intervening "
        "orders and the operative official compilation first. Read these amendments alongside the applicable consolidated edition. Read the PDF for original formatting.",
        "The order begins Title II on page 1, Title III on page 14, Title VII on page 201 and "
        "Title VIII on page 202. Page 51 addresses the future renumbering of the safekeeping "
        "rule. Obtain the pre-amendment rule independently for earlier matters."
    ]
    for n, page in enumerate(source, 1):
        lines = page.splitlines()
        if len(page) < 340 or lines[-1].strip() != str(n):
            raise ValueError(f"Check page {n}")
        parts.append(f"## Order 2026-42 · Effective July 1, 2027 · PDF page {n}\n\n"
                     + "\n".join(line.strip() for line in lines[:-1]).strip())
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code", choices=("ia", "ky"))
    parser.add_argument("source", type=Path)
    parser.add_argument("references", type=Path)
    args = parser.parse_args()
    args.references.mkdir(exist_ok=True, parents=True)
    filename, build = (("commission-regulations.md", iowa) if args.code == "ia"
                       else ("future-order-2027.md", kentucky))
    (args.references / filename).write_text(build(args.source))

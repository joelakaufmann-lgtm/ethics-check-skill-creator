"""Rebuild December 16 supplements offline, keeping December 9 reference files intact.

Run with mi <mi/src> <references-dir> or ri <new-pdfs-dir> <references-dir>.
Use ch8.htm for Michigan. For Rhode Island use Order-2026-06.pdf and the court's
EAP-YYYY-NN.pdf filenames. Recheck dates and hashes when updating the sources.
"""

import argparse
from datetime import datetime
import hashlib
import html
from pathlib import Path
import re
import subprocess


CHAPTER_URL = (
    "https://www.courts.michigan.gov/siteassets/rules-instructions-administrative-orders/"
    "michigan-court-rules/michigan-court-rules-responsive-html5.zip/Michigan_Court_Rules/"
    "Court_Rules_Chapter_8/Court_Rules_Chapter_8.htm"
)
CHAPTER_HASH = "01fb5ad570ebc9e6ff520460748b536e230b95a8399c457769e45a00805a5078"
ORDER_URL = (
    "https://www.courts.ri.gov/Miscellaneous%20Orders/"
    "Supreme-2026-06_In_reAmendments_Article_V_Rule_1_1_Professional_Conduct.pdf"
)
ORDER_HASH = "ad3fe1d1607151e72aa26d2984582d0e03305b8d4e3d86a17fc9576d96941caa"
# Court search results on December 16. Dates here are listing dates.
PANEL = {
    "2026-14": ("2026-12-10", "5ce260e7ba1901989e7ceb007cde2cb3b36f7341e44d3ec18e49e7c75ba010c6"),
    "2026-13": ("2026-12-10", "86968c0b2560a0462bff182a0e767868901f0ee069d065843f74dcd2b5788b2f"),
    "2026-12": ("2026-11-12", "c2697633428e532ade32e0b06258011551a1edf55934f3aedefcb15aa04bd72c"),
    "2026-11": ("2026-10-08", "419de828aa1210f59dab90343e67cc4e7c6cf8f75d3d8667f0da0e84593452a1"),
    "2026-10": ("2026-10-08", "379c6f2619334ebf1802b6a708f9196c096448f8133905544d2a1cb2f47082d6"),
    "2026-09": ("2026-09-10", "3d41684dc2a9d2eab8dae7a146e9ee04f1145ca418648d4f3417e462a84f7500"),
    "2026-08": ("2026-08-13", "0cf7c1dd430f22f98aae3f1b5dc5e96a1898e2676ddcf8d4953a6bbfb747fab2"),
    "2026-07": ("2026-08-13", "62c4965e68049d8f0b3896101c629e5c4d8a858daac65a68a9518941d89b4175"),
    "2026-06": ("2026-07-09", "23e29485a7486a8299c63da911ade6b0770d9005a59c08fbc2a9bbf3efb3cc59"),
    "2026-05": ("2026-06-18", "bebd73f8a9c82ad766f1438a899873bfd3e3b2ca2abefa0c0ad97d26ccdcb52a"),
    "2026-04": ("2026-05-14", "32df880070213089425d47c40e9bbf9d2c2b2d589bf70f8b2bbe0a003b9f7e43"),
    "2026-03": ("2026-04-09", "58811eefcafc03b0e03f8a45b47f9137e3284eb004eece95cf7d1f85c79d25f4"),
    "2026-02": ("2026-03-12", "a3b49834a02c45f38d5ac087107d3a8486d39b6042e6cb3f0fa40c66d3cfbf4f"),
    "2026-01": ("2026-01-08", "25c504e23b1c2e620bb52185649273f394d3aac9fc75b9a4766aea5415b4d3df"),
    "2025-15": ("2025-12-15", "939137fa097d241b9f23d0ccccd5432c09396b32c4f4fdeeb6b91cd1617d2cf8"),
    "2025-14": ("2025-11-13", "67c471d0f93032a2f5ae3477c44148559578a08d195a661eade864216ed2d43f"),
    "2025-13": ("2025-11-13", "a201a0499defc069438b38d1785bb2f8d23515752f7bf81ada2b4a2a56e42cdd"),
    "2025-12": ("2025-10-09", "982a4505a56ddb61b1ef3414d6804aed8d11a6f3e6454cd3688689f5636c0e55"),
    "2025-11": ("2025-10-09", "c55140a62ceae65c28913f633b3fc78f0d65226b73c5e094114d25f01607c936"),
    "2025-10": ("2025-08-14", "17dcceb684ae457028160f6f79cae4f066422ab2ea753b1b0677940d75e7f974"),
    "2025-09": ("2025-07-10", "66007187bdfa3bf450378ef25358e94d7fb982fb18b735ee6407f068a283e936"),
    "2025-08": ("2025-07-10", "2e57787464a8445a627cae21f91e42208128a3a6fdb196e8299310b09dfefd78"),
    "2025-07": ("2025-06-16", "66a0dfe65ff3fc8e1fc0348c7f010bae37e3b670761dbf6108a03012c7d0f58a"),
    "2025-06": ("2025-05-08", "5896345bd44b4f2d7301b4d0301bfa33a80dad4e17f2055aa59d27d376affd84"),
    "2025-05": ("2025-05-08", "b29460cbc31ee6f58a5eb831a05efe6ed232c3a2ff5fe0653e98dcd41b4ccfbd"),
    "2025-04": ("2025-03-13", "25850de32bd6b391382f0c6975443ca11e7d52dc1e13b76e728290944dca6490"),
    "2025-03": ("2025-03-13", "3d8b8e020e5232ae1d74ff4636f3dcff9a4cdb604db9946c070c4d7cef0ccaca"),
    "2025-02": ("2025-02-18", "6862232fe6bcaf1ed54df37e108f0871394e6dd1592a438e430349609f3a4cc0"),
    "2025-01": ("2025-01-09", "26dc3447f765b949f48cedbf5bf37cf3d8f07b44c0eda638c2e29a6186352a2b"),
}


def checked(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Source changed, inspect before rebuilding {path.name}")
    return path


def pdf(path, digest):
    raw = subprocess.check_output(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(checked(path, digest)), "-"]
    ).decode()
    return "\n".join(line.strip() for line in raw.splitlines()).strip()


def michigan(src, dest):
    chapter = checked(src / "ch8.htm", CHAPTER_HASH).read_text()
    body = chapter.split('<div class="FLOW_A"', 1)[1].replace("</p>", "\n")
    text = html.unescape(re.sub(r"<[^>]+>", "", body)).replace("\u200b", "").replace("\xa0", " ")
    rule = text[text.index("Rule 8.126 Temporary Admission"):text.index("Rule 8.127 Foreign Language")]
    rule = re.sub(r"^(\([a-zA-Z0-9]+\))(?=\S)", r"\1 ", rule, flags=re.M)
    lines = "\n\n".join(line.strip() for line in rule.splitlines() if line.strip())
    (dest / "temporary-admission.md").write_text(
        "# Michigan Court Rules · MCR 8.126\n\n"
        f"[Michigan Supreme Court, Chapter 8]({CHAPTER_URL}), retrieved December 9, 2026. "
        "Only Rule 8.126 is reproduced here. Check current amendments and filing instructions "
        "before relying on this edition. Paragraph breaks and spacing normalized.\n\n"
        f"## {lines}\n"
    )


def rhode_island(src, dest):
    order = pdf(src / "Order-2026-06.pdf", ORDER_HASH)
    (dest / "competence-order.md").write_text(
        "# Rhode Island · Technology and competence\n\n"
        f"[Supreme Court order of June 17, 2026 and attachments]({ORDER_URL}), "
        "retrieved December 16, 2026. Read section 1 alongside the older Article V compilation. "
        "Section 2 explains the advisory status of the separate guidelines for lawyers and "
        "judicial officers. Consult the PDF for page layout.\n\n---\n\n" + order + "\n"
    )
    rows, records = [], []
    for number, (listing, digest) in sorted(PANEL.items(), reverse=True):
        name = f"EAP-{number}.pdf"
        url = f"https://www.courts.ri.gov/Opinions/{name}"
        opinion = pdf(src / name, digest)
        match = re.search(r"Panel Op\. (\d{4})-(\d+) Issued (\w+ \d+, 20\d\d)",
                          " ".join(opinion.split()))
        if not match or f"{match[1]}-{int(match[2]):02}" != number:
            raise ValueError(f"Check opinion identity in {name}")
        issued = datetime.strptime(match[3], "%B %d, %Y").date()
        rules = sorted(set(re.findall(r"\b[1-9]\.\d{1,2}\b", opinion)))
        rows.append(f"| [{number}]({url}) | {issued} | {listing} | {', '.join(rules)} |")
        records.append(f"## Panel Opinion {number}\n\n[Official PDF]({url})\n\n{opinion}")
    (dest / "numbered-2025-26.md").write_text(
        "# Rhode Island · Ethics Advisory Panel numbered opinions\n\n"
        "Full text from the Rhode Island Judiciary PDFs, retrieved December 16, 2026. "
        "Use the issue date printed in each opinion. The court search listing differs for "
        "2025-15. Decimal numbers extracted from the text are search hints and may include "
        "citations to other authorities. Check context and page layout in the linked PDF. "
        "For reliance limits and older numbers read `series-review.md`.\n\n"
        "| Number and PDF | Issued | Court listing | Search hints |\n|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n" + "\n\n---\n\n".join(records) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code", choices=("mi", "ri"))
    parser.add_argument("source", type=Path)
    parser.add_argument("references", type=Path)
    args = parser.parse_args()
    args.references.mkdir(exist_ok=True, parents=True)
    (michigan if args.code == "mi" else rhode_island)(args.source, args.references)

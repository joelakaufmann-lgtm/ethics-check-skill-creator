"""Shared court-text extraction for build_la.py and build_tn.py. No network calls."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess

LA = "https://www.lasc.org/Supreme_Court_Rules?p=Rule"
TN = "https://www.tncourts.gov/courts/supreme-court/rules/supreme-court-rules/rule-"
DIGESTS = {
    "xxx.txt": "6174fe99198741c173ee817005711f5b854904298dda9dd979e00d5c6dd3e220",
    "xvii.txt": "ab12fa9d126d3bf43b1c9d4a6fedfa4012dc65151cf5cc124d977cced8d2ac7e",
    "xviii.txt": "a8ce564876eb82b2461d507c011207e3ccab24b71048c383d75a0a3390ec59c4",
    "xix.txt": "01e8735e189baf3361193558bc7c5c39bbeb293225a46110f5a0d34dc5c8284c",
    "appendixA.txt": "f96f50aed66328451478b8afbd04bba8babbeb17b2f4528cc87e9fdc8948deec",
    "appendixB.txt": "8ed0202d6c39d8385ecd575310e2c7d3f2dd96513898bdd4bd920ac21b21d11a",
    "appendixC.txt": "476360a4f5c4701f0e9f590cfc857376b86b76dca3535b409acd9bf2c6951579",
    "appendixD.txt": "1e97b8b2e2d4f298decef6098324c13c8eea9a29f0a73d44068ee0937447413d",
    "appendixE.pdf": "e1076114a36cbd8afb216d26ecc5bf8d38f03a5a016e73101a2be99b62bc9001",
    "r6.txt": "1a7d576b3da3e9945823f5b6f92325cc2b33dd7e56d83a3d053c16750852dc2c",
    "r7.txt": "53bf325eed498885865f1cb1981c5d16aeb8376e90c451ac5eb7c78011085bca",
    "r8.txt": "2e92b7aa5f38896c2dd82c15ad8c0f64d9651c780eca9caab20f60c1948dcbf2",
    "r9.txt": "532e51b9318096a43a3196bb0b638e2651d3ca57efde2ab13a04cb7bfd513801",
    "r19.txt": "6ae0d4bfbb11ae83fa9efb5ef59bfdceea3e3e4e7f263395bd59a7b67bdbf48c",
    "r21.txt": "8703147d4a51a4a992b24bdc48e442c7b082804e8e7c4c36e8113da0a3651461",
    "la_rpc.pdf": "264eb05bad5c5e7c8d454586181c026ec54b7fc1c21e6b0dcad875bf91ee887d",
}


def checked(source):
    if sha256(source.read_bytes()).hexdigest() != DIGESTS[source.name]:
        raise ValueError(f"Unexpected court capture, review source before updating digest: {source}")
    return source


def court_text(path, state):
    if path.suffix == ".pdf":
        source = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], text=True)
        if "OVERDRAFT" not in source.upper():
            raise ValueError("Missing Appendix E")
        return "\n".join(line.rstrip() for line in source.splitlines()).strip()
    raw = path.read_text(encoding="utf-8")
    if state == "tn":
        _, page = raw.split("\nCourt Rules\nSupreme Court\n", 1)
        body, _ = page.split("\nRule Name\n", 1)
    else:
        _, page = re.split(r"(?m)(?=^RULES OF (?:THE )?SUPREME COURT OF LOUISIANA)", raw, maxsplit=1)
        body, _ = page.split("© 2026 - Louisiana Supreme Court", 1)
    return "\n\n".join(" ".join(line.split()) for line in body.splitlines() if line.strip())


def navigation(text, pattern, prefix, expected):
    ids = re.findall(pattern, text, re.M)
    if ids != expected:
        raise ValueError(f"Review {prefix} sequence: {ids}")
    return re.sub(pattern, lambda m: f"### {prefix} {m[1]}\n\n{m[0]}", text, flags=re.M)


def build_court(state, src, out):
    folder = Path(src) / "court-20261216"

    def part(name, title, url, *structure):
        body = court_text(checked(folder / name), state)
        if structure:
            body = navigation(body, *structure)
        return (f"## {title}\n\nSource: {url}\n\n"
                f"SHA-256 of {name}: {DIGESTS[name]}\n\n{body}")

    def write(filename, title, scope, *parts):
        intro = (f"# {title}\n\n<!-- MATERIALS STATUS (2026-12-16): ON FILE. -->\n\n{scope}\n\n"
                 "Court publications retrieved December 16, 2026. Browser text with navigation and footer "
                 "removed, whitespace normalized and headings added. Linked documents and automatic list "
                 "markers may be absent. Check the cited publication, effective dates and intervening orders "
                 "before quoting, calculating deadlines or relying on a provision.")
        Path(out, filename + ".md").write_text("\n\n---\n\n".join([intro, *parts]) + "\n", encoding="utf-8")

    def numbers(n):
        return [str(x) for x in range(1, n+1)]

    section = r"^Section (\d+(?:\.\d+)?)\."
    if state == "la":
        checked(Path(src) / "la_rpc.pdf")
        write("admission-discipline", "Louisiana Supreme Court Rules XVII, XVIII and XXX",
              "Rule XVII covers admission, including § 13 on pro hac vice appearances. The linked Part C form "
              "is separate. Rule XVIII covers enrollment and changes of status. Check § 5 in the original "
              "for list numbering. Rule XXX covers CLE. Check statutes separately.",
              part("xvii.txt", "Rule XVII · Admission", LA + "XVII", r"^SECTION (\d+)\.", "XVII §", numbers(16)),
              part("xviii.txt", "Rule XVIII · Roll of attorneys", LA + "XVIII", section, "XVIII §", numbers(6)),
              part("xxx.txt", "Rule XXX · Continuing legal education", LA + "XXX",
                   r"^RULE (\d+)\.", "XXX rule", numbers(7)))
        ids = sorted(numbers(32) + "10.1 19.1 19.2 19.3 20.1 20.2 25.1".split(), key=float)
        write("disciplinary-procedure", "Louisiana Supreme Court Rule XIX · Lawyer discipline",
              "Read the main rule with the relevant appendix. Appendix E is text from the Court's blank PDF "
              "extracted with pdftotext -layout. For filing, obtain the form from the Court. Never request "
              "account details in chat.",
              part("xix.txt", "Rule XIX · Rules for lawyer disciplinary enforcement", LA + "XIX", section, "XIX §", ids),
              *(part(f"appendix{x}.txt", f"Rule XIX · Appendix {x}", LA + "XIXAppendix" + x) for x in "ABCD"),
              part("appendixE.pdf", "Rule XIX · Appendix E", "https://www.lasc.org/rules/supreme/RuleXIXApp.E.pdf"))
    elif state == "tn":
        articles = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII".split()
        write("admission-discipline", "Tennessee Supreme Court · Admission, licensing, appearances and CLE",
              "Read Rule 6 with Rule 7. For annual registration also consult Rule 9 § 10. "
              "Check Board policies, current forms and fee schedules separately.",
              part("r6.txt", "Rule 6 · Admission", TN + "6-admission-attorneys"),
              part("r7.txt", "Rule 7 · Licensing", TN + "7-licensing-attorneys",
                   r"^ARTICLE ([IVX]+)\.", "Rule 7 article", articles),
              part("r19.txt", "Rule 19 · Pro hac vice", TN + "19-appearance-pro-hac-vice-proceedings"),
              part("r21.txt", "Rule 21 · Mandatory CLE", TN + "21-rule-mandatory-continuing-legal-education",
                   section, "Rule 21 §", numbers(9)))
        rpc = [f"{ch}.{n}" for ch, last in enumerate([18, 4, 9, 4, 7, 5, 6, 5], 1)
               for n in range(0 if ch == 1 else 1, last+1)]
        write("rpc", "Tennessee Rules of Professional Conduct",
              "Official Supreme Court Rule 8, including comments and reserved headings. "
              "The last amendment note shown is November 15, 2022.",
              part("r8.txt", "Rule 8 · Rules of Professional Conduct", TN + "8-rules-professional-conduct",
                   r"^RULE (\d+\.\d+)", "RPC", rpc))
        write("disciplinary-procedure", "Tennessee Supreme Court Rule 9 · Disciplinary enforcement",
              "The history includes the December 4, 2026 amendment. For registration, distinguish "
              "§ 10.11(a) in 2027 from § 10.11(b) in 2028. Read (c) and (d) before advising.",
              part("r9.txt", "Rule 9 · Disciplinary enforcement", TN + "9-disciplinary-enforcement",
                   section, "Rule 9 §", numbers(37)))
    else:
        raise ValueError(state)

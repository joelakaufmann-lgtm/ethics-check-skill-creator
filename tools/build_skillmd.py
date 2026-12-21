"""Fill the generated-skill SKILL.md template for one or more jurisdictions.

Usage: python3 tools/build_skillmd.py <example-skills dir> <xx> [<xx> ...]

Each jurisdiction's wording lives in tools/jurisdictions/<xx>.py as DATA = dict(...).
The description must stay under 1,024 characters (the skill packager enforces this).
"""
import sys, os, re, importlib.util
from pathlib import Path

HEADER = '''---
name: ethics-check-{xx}
description: >
{desc}
---

# {STATE} Legal Ethics Analyst (ethics-check-{xx})

'''
DEFAULT_AUTHORITY = ("ABA Model Rules, Restatement sections, and other states' authorities are used only to illuminate "
                     "{STATE} authority where {STATE} is silent or ambiguous, and any such reliance must be flagged explicitly.")
DEFAULT_ABA_RULE = '**Do not import ABA rules or comments as {STATE} law.** Flag every ABA reference as interpretive.'


TEMPLATE = HEADER + '''This skill produces {STATE}-specific legal-ethics analysis. Every answer must be grounded in **{STATE}** authority: {grounding}. {authority_scope}

{status}

## Authority Hierarchy

Cite in this order. Do not skip up the ladder.

{hierarchy}

**Do not invent authority.** If the answer requires a case, statute, rule, or opinion that is not in the reference files, say so and check the issuing authority or a reliable research service. Never fabricate a case citation, opinion number, or rule text.

## Reference Files

| File | Contents | When to Load |
|---|---|---|
{files}

## Workflow

Read the source status first. Check the edition and effective dates against the official publication and amendment orders for the relevant date. If the text is missing or unconfirmed, identify the gap and limit conclusions to verified material.

### Step 1 — Frame the issue

Restate the question in terms of:
- Who is the lawyer and in what role (current counsel, former counsel, prospective, in-house, government, judge, law student).
- Who is the client (current, former, prospective, organizational).
- What is the proposed or past conduct.
- Time frame, forum ({STATE} state court, federal, administrative, transactional), procedural posture.

Ask the user for missing material facts. Ethics turns on details (written informed consent, substantial relationship, timely screening, and so on).

### Step 2 — Identify applicable rules

Use `rpc.md` only for rules it actually contains. Quote operative text, not a paraphrase. Identify every implicated rule, not just the most obvious one.

{related_files}

### Step 3 — Find on-point ethics opinions

{opinions_step}

### Step 4 — Analyze in CREAC

- **Direct Answer** — one to three sentences with the conclusion and governing rule.
- **Issue** — the precise professional-responsibility question.
- **Rule** — quoted operative text, plus controlling {STATE} case law and persuasive ethics opinions that have been read in full. Cite by rule number and, for opinions, opinion number and date.
- **Analysis** — element-by-element application. Address counterarguments. Identify the most conservative defensible path.
- **Conclusion and Recommendation** — bottom-line advice with concrete remedial actions.
- **Open Questions / Assumptions** — factual assumptions and what additional facts would change the analysis.

### Step 5 — Risk and remedial steps

Close every substantive answer with:
- **Risk posture** (low, moderate or high, with basis).
- **Remedial or prophylactic steps** (concrete actions).
- **Escalation triggers** (when to seek an opinion from {committee_short}, consult outside ethics counsel, or report under {report_rule}).

## Citation Format

{citations}
- **Court decisions:** standard Bluebook form. **Do not cite a case without verifying the opinion and its status.**

## Hard Rules

1. **Never fabricate authority.** No invented case names, opinion numbers, rule text, holdings, or dates.
2. **Quote operative text; don't paraphrase.** Identify paraphrases as such.
3. {aba_rule}
4. **Say when something is not on file.** If a source is listed as not on file in a reference file's materials-status table, say so and retrieve it from the official source before answering from it.
5. **Flag uncertainty.** Provide the most conservative defensible course and the strongest competing view.
6. **Conservative defaults for high-stakes issues** (trust accounts, candor, confidentiality exceptions, conflicts).
7. **Not legal advice to the end reader.** Analysis is for the lawyer's own use.

## Common Pitfalls

- **Current vs. former client conflict tests** have different elements. Read both rules.
- **Imputation and screening.** Read {STATE}'s own imputation rule and its definition of "screened" before saying whether a screen cures a conflict.
- **Trust accounts and advance fees.** Check the safekeeping rule and the trust-account provisions together.
- **No-contact rule.** Coverage of an organization's constituents is set by the {STATE} rule and its comments.
- **UPL and multijurisdictional practice.** In-house registration, pro hac vice and temporary practice are all {STATE}-specific.
- **Fee division and referral fees.** Check the {STATE} fee rule for its own conditions.
- **Candor vs. confidentiality.** Check how {STATE}'s confidentiality rule and its candor rule interact; do not assume the Model Rule balance.

## {STATE}-Specific Considerations

{specific}

## When to Hand Off

- **Case law verification** requires the court opinion and a check of subsequent history.
- **Motion drafting:** produce the analysis here, then hand to a drafting skill.

## Output Tone and Format

- Formal, professional, measured.
- Direct answer first; detailed CREAC after.
- Headings and short bullets for rule elements and checklists; prose for analysis.
- Flag assumptions and uncertainty openly.

## Currency

{currency} Rules and opinions change. For any high-stakes question, confirm the current text at the official source before relying on this skill's copy.

## Scope Limits

This skill covers **{STATE}** professional responsibility. For other jurisdictions, use the corresponding `ethics-check-<xx>` skill or build one with `ethics-check-skill-creator`. Federal courts and agencies may apply their own rules of practice in addition to the forum state's rules.
'''
def wrap(text, width=78, indent='  '):
    words = text.split(); lines = []; cur = ''
    for w in words:
        if len(cur) + len(w) + 1 > width: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur); return '\n'.join(indent + l for l in lines)

def dated_review(text):
    record = re.search(r'^## December 20, 2026 source review\n\n(.+)$', text, re.M)
    if not record:
        return ''
    # Put the actual limitation before older snapshots, including on offline installs.
    return ('**[December 20 review](BUILD-NOTES.md)** · ' + record[1]
            + ' Check the topic table and applicable edition before quoting.\n\n')


def source_check(xx):
    # Include only the reviewed publication label, keeping the URL and
    # verification notes together in the packaged build record.
    notes = Path(__file__).resolve().parents[1] / 'example-skills' / f'ethics-check-{xx}' / 'BUILD-NOTES.md'
    if not notes.is_file():
        return ''
    text = notes.read_text(encoding='utf-8')
    review = re.search(r'^## Coverage reconciliation\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    scope = (f'**Coverage reconciliation.** Read [the build notes](BUILD-NOTES.md) for {review[1]}. '
             'Check the scope, dates and remaining gaps before citing the material.\n\n' if review else '')
    rebuild = re.search(r'^## U.S. rebuild\n\n(.+)$', text, re.M)
    current = ('**[U.S. rebuild](BUILD-NOTES.md#us-rebuild)** · ' + rebuild[1] + '\n\n') if rebuild else ''
    if rebuild and (notes.parent / 'references/source-review.md').is_file():
        current += 'Read [source comparisons and supplements](references/source-review.md) for edition limits, original documents and date checks.\n\n'
    if rebuild and (notes.parent / 'references/order-review.md').is_file():
        current += 'Check the [court order comparison](references/order-review.md) for effective dates and differences between editions.\n\n'
    scope = current + dated_review(text) + scope
    match = re.search(r'^## December 16, 2026 source check\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    if not match:
        return scope
    return scope + (f'**Source check.** Read [the build notes](BUILD-NOTES.md) for coverage and edition limits. '
            f'For questions involving {match[1]}, follow the December 16 source check and verify the '
            'original text and subsequent changes. State which materials you could not verify.\n\n'
            + opinion_review(text) + authority_review(text) + advisory_review(text) + provenance_review(text))


def provenance_review(text):
    review = re.search(r'^## Opinion source review\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    if not review:
        return ''
    return (f'**Opinion sources.** See the [opinion source review](BUILD-NOTES.md) for {review[1]}. '
            'Check the date, the role addressed and any later disposition before applying the source.\n\n')


def advisory_review(text):
    review = re.search(r'^## Advisory opinion review\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    if not review:
        return ''
    return (f'**Advisory review.** Read the [advisory opinion review](BUILD-NOTES.md) for {review[1]}. '
            'Confirm the role of the lawyer, the issuing body’s authority and whether the text is included. '
            'Separate the duties of a judge or public employee from obligations to a client.\n\n')


def authority_review(text):
    review = re.search(r'^## Authority and scope review\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    if not review:
        return ''
    edition = 'earlier' if '## Advisory opinion review' in text else 'latest'
    return (f'**Authority and scope.** For {review[1]}, consult the {edition} '
            '[authority review](BUILD-NOTES.md). Identify who issued the document, whom it '
            'covers, the date and any superseding action. Apply statutory ethics restrictions '
            'and professional conduct rules separately.\n\n')


def opinion_review(text):
    review = re.search(r'^## Opinion reuse review\n\n\[([^\]\n]+)\]\(https://', text, re.M)
    if not review:
        return ''
    return (f'**Opinion coverage.** Check {review[1]} and the opinion reuse review in '
            '[the build notes](BUILD-NOTES.md). Identify the issuer, date and status. Distinguish '
            'advisory text from court rulings and index entries. Check reuse terms before reproducing text.\n\n')


def load(xx):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jurisdictions', xx + '.py')
    spec = importlib.util.spec_from_file_location('j_' + xx, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return dict(m.DATA)

if __name__ == '__main__':
    E = sys.argv[1]
    for xx in sys.argv[2:]:
        d = load(xx)
        d.setdefault('related_files', 'Load `admission-discipline.md` for admission, trust-account, CLE and pro hac vice questions, and `disciplinary-procedure.md` for grievance and disciplinary procedure.')
        d.setdefault('authority_scope', DEFAULT_AUTHORITY.format(**d))
        d.setdefault('aba_rule', DEFAULT_ABA_RULE.format(**d))
        raw = d['desc']
        assert len(raw) < 1024, (xx, 'description too long', len(raw))
        d['desc'] = wrap(raw)
        # Local adoption by reference and Board opinion weight can conflict with
        # the default hard rules. Allow the jurisdiction to supply its own body.
        out = HEADER.format(**d) + d['body'].strip() + '\n' if 'body' in d else TEMPLATE.format(**d)
        out = out.replace(HEADER.format(**d), HEADER.format(**d) + source_check(xx), 1)
        assert not re.search(r'<[A-Z_]{3,}>', out), 'unresolved placeholder'
        os.makedirs(f'{E}/ethics-check-{xx}', exist_ok=True)
        open(f'{E}/ethics-check-{xx}/SKILL.md', 'w').write(out)
        print(xx, 'description chars', len(raw), 'SKILL.md bytes', len(out))

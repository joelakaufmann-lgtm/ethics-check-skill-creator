"""Write draft permission letters for international publishers. Drafts only: nothing is sent."""
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'docs' / 'permission-requests'
REPO = 'https://github.com/joelakaufmann-lgtm/ethics-check-skill-creator'

# file stem, publisher, guide, material, publisher terms
PUBLISHERS = [
    ('hong-kong-bar-association', 'the Hong Kong Bar Association', 'Hong Kong',
     'the Code of Conduct of the Bar of the Hong Kong Special Administrative Region, the Bar’s published circulars and guidance on professional conduct, and the published statements of findings of the Barristers Disciplinary Tribunal, as published at https://www.hkba.org',
     'Your Legal Notice (https://www.hkba.org/content/legal-notice) prohibits permanent storage of website material and its incorporation in other publications without the Bar’s permission.'),
    ('law-society-of-hong-kong', 'The Law Society of Hong Kong', 'Hong Kong',
     'The Hong Kong Solicitors’ Guide to Professional Conduct, the Law Society’s practice directions and circulars on professional conduct, and its published summaries of Solicitors Disciplinary Tribunal findings, as published at https://www.hklawsoc.org.hk',
     'Your Conditions of Use (https://www.hklawsoc.org.hk/en/Conditions-of-Use) restrict reproduction of website material.'),
    ('sra', 'the Solicitors Regulation Authority', 'England and Wales',
     'the SRA Standards and Regulations, including the Principles, the Codes of Conduct and the Accounts Rules, and SRA guidance on professional conduct, as published at https://www.sra.org.uk',
     'Your terms for the Standards and Regulations (https://www.sra.org.uk/sra/how-we-work/privacy-data-information/sra-standards-regulations-terms/) set attribution, notification and maintenance conditions for reuse.'),
    ('bar-standards-board', 'the Bar Standards Board', 'England and Wales',
     'the BSB Handbook, including the Code of Conduct, and BSB guidance on professional conduct',
     'Your website Terms and Conditions limit reuse of website material.'),
    ('law-society-of-singapore', 'The Law Society of Singapore', 'Singapore',
     'the Law Society’s practice directions, guidance notes and ethics guidance for legal practitioners',
     'Your website Terms and Conditions permit only limited personal use of website material.'),
    ('barreau-de-luxembourg', 'the Barreau de Luxembourg', 'Luxembourg',
     'the Règlement intérieur de l’Ordre des avocats du Barreau de Luxembourg, the Bar’s circulars on professional conduct, and its published anonymised disciplinary decisions',
     'Your Conditions générales d’utilisation limit storage and reproduction to individual use.'),
    ('canadian-law-societies', 'the Law Society [of the province or territory]', '[province or territory]',
     'the Society’s Code of Professional Conduct, its Rules, its practice directions and its ethics guidance',
     'The Society’s website terms limit reproduction of its publications. This draft is the common form for the Canadian law societies whose terms limit reuse. Prepare one letter for each Society and name its terms page.'),
]

LETTER = """# Permission request: {publisher}

**Status:** draft, not sent.

**To:** [Name or office responsible for copyright permissions], {publisher}
**From:** [Your name, title, firm, bar number, email, phone]
**Date:** [Date]
**Re:** Request for permission to reproduce {publisher} material in a free, non-commercial research library

Dear [Name]:

I am a lawyer licensed in [your state of licensure] and the maintainer of an open-source project that publishes free legal-ethics research aids for lawyers, one for each jurisdiction. Each aid is a set of instructions and reference files that an AI assistant uses to answer professional-responsibility questions by quoting that jurisdiction’s own rules, instead of answering from memory or from another country’s model rules. The project is at {repo}.

The project is being prepared for the Stanford Computational Law Report special edition on AI agents in law. I believe every AI agent used by a lawyer should be able to reach the rules that govern that lawyer, and should be able to use them to teach lawyers and the public what ethical practice requires. An assistant that cannot read the rules will guess at them.

I am writing to ask for permission to include {material} in the {guide} aid.

I should be direct about the present position. The current edition of the {guide} aid already contains copies of this material, collected from your public website on [date]. {terms} I included the text because the aid is not reliable without it, and I am asking for your permission to continue. If you would prefer that the text be removed, I will remove it and replace it with citations and links to your website.

What I am asking for:

1. Permission to reproduce the text of those materials, verbatim and unedited, in the reference files of the {guide} aid, and to distribute them as part of the project.
2. Permission to update the copy when you publish a new edition and to mark material that has been withdrawn or replaced.

How the material is used:

- **Non-commercial.** The aids are distributed under a licence that prohibits selling them or building them into a paid product. Your text is identified as yours and is outside that licence.
- **Verbatim, with attribution.** Each file names you as the source, gives the address, the edition as printed and the retrieval date, and will carry any copyright notice you specify.
- **Status preserved.** The aid tells the assistant which texts are binding and which are guidance, and to check your website for later changes before relying on a copy.
- **No affiliation implied.** The project states that it is not affiliated with or endorsed by you.
- **Not legal advice.** Each aid carries a disclaimer to that effect.
- **Disciplinary decisions.** Decisions that name individuals are listed by reference only. Their text is not republished.

I would be glad to accept any conditions you consider appropriate, including a specific notice, a link back to the official page for each document, a limit on which documents are included, or removal on request. If someone else handles requests like this, I would appreciate being pointed to them.

Thank you for considering it.

Sincerely,

[Name]
[Title, firm]
[Bar number]
[Email, phone]
"""


def main():
    for stem, publisher, guide, material, terms in PUBLISHERS:
        path = OUT / f'{stem}.md'
        path.write_text(LETTER.format(publisher=publisher, guide=guide, material=material,
                                      terms=terms, repo=REPO), encoding='utf-8')
        print(path)


if __name__ == '__main__':
    sys.exit(main())

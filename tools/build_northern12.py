"""Replay six official opinions from the original public PDFs into a new directory.

python3 -I tools/build_northern12.py SOURCE NEW_STAGE
Use the filenames in SOURCES. Scanned opinions use reviewed transcriptions tied
to the original PDF hashes. No State Bar files or network access are required.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


SOURCES = {
    'ak19.pdf': ('2019-01', 'Practice as a public defender before joining the bench',
        'https://acjc.alaska.gov/docs/WEBav2019-01.pdf',
        '820671c3d0cf0a519194fbd24af915b06054ca0e1f7d8d664293b953ab93f89e'),
    'ak04.pdf': ('2004-01', 'Judicial encouragement of pro bono legal services',
        'https://acjc.alaska.gov/docs/WEBav2004-01.pdf',
        '279e01abfb89385174ba7c14bd32cc0bc31426cbae78f9547fe9f5aa7a4f00f6'),
    'nm1809.pdf': ('18-09', 'Law firm and probate court biographies',
        'https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-18-09.pdf',
        'dbc8364bee58a0701d13c9c7f44fa1cad53fb2e53748f03012c7575cfdb0e01e'),
    'nm1802.pdf': ('18-02', 'Practice, mediation and agency hearings while serving pro tempore',
        'https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-18-02.pdf',
        '3de1d99a1858dd5c080eaae000f599aef1fcbfa54e281bd926e11dc3ff577981'),
    'nm0402.pdf': ('04-02', 'Police clients and an alternate municipal judgeship',
        'https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-04-02.pdf',
        '028a6d843cc2b21c4ba243b2681c1859b6c44ee07515487fb9280da82397d8c5'),
    'sd24.pdf': ('24-01', 'Private practice by a full-time state’s attorney',
        'https://atg.sd.gov/OfficialOpinions/Official%20Opinion%2024-01.pdf',
        'bd8b7bb81f09a35d833a3935492ce96531a89f1ccc98bf2b6efd108d3832ea1b'),
}

TRANSCRIPTS = {
    'nm1809.pdf': (
        """November 16, 2018

[redacted]

RE: AO 18-09

Dear [redacted]

You are unopposed as a candidate for election to serve as Probate Judge for [redacted] County, a part-time position. You will continue your law practice, which includes estate planning and probate, when not serving on the bench. You have asked the Advisory Committee on the Code of Judicial Conduct whether you will be able to identify your status as probate judge on your private law office website. You have also asked whether you can identify your private law practice in your biography to be posted on the probate court website.

The rule of the Code of Judicial Conduct most applicable to your inquiry is Rule 21-103 NMRA, Avoiding abuse of the prestige of judicial office. That rule prohibits judges from abusing “the prestige of judicial office to advance the personal or economic interests of the judge or others. . . .”""",
        """Identifying yourself on your law office website as the probate judge for your county would not constitute an abuse of the prestige of that office. Stating on your law office website that you hold that position, which is public information in any event, provides factual information for potential clients about your background and experience. Moreover, you likely have a First Amendment right to advertise usinghonest commercial speech, under Bates v. State Bar of Arizona, 433 U.S. 350 (1977).

The answer to your second question, as to whether you can identify your estate planning and probate practice on your biography on the court website, is less clear. Describing your law practice on the court’s official website may also be seen as providing useful, factual information to the public. For example, heirs filing probate proceedings may want assurance that their judge will be qualified to preside over probates, as they decide whether to file in probate or district court. Since petitioners may know that probate judges in our state may be elected to that office with no required background in probate, they have a legitimate interest in receiving factual information regarding the judge’s experience and credentials.

On the other hand, the reference to the judge’s private law practice on the official court website may be viewed as suggesting that heirs hire the judge as their private attorney. If so, this reference could at least create the appearance that the judge is using the prestige of judicial office, as well as judicial technological resources, to attract private, paying clients. It might even engender conflicts or confusion under the restriction of Rule 21-310 NMRA, “A part-time judge is not required to comply with Rule 21-310 [prohibiting full-time judges from practicing law] but is prohibited from practicing law in the court on which the judge serves. . . .” Rule 21-310, comm. cmt 2. Thus, a probate judge who takes on a private probate case could not then process it in the judge’s own court, possibly causing confusion for clients. Additionally, using the court website to describe the judge’s private law practice may be interpreted to violate the restrictions of the Governmental Conduct Act, see NMSA (1978), §10-16-3(A), -4 (2011), against taking official action for private benefit.""",
        """To convey valuable information to potential petitioners while avoiding the possibility of violating these rules, the Committee suggests that you limit any statement regarding your private law practice to only the minimum information necessary to convey your background in this field. A simple statement such as, “Judge X has practiced probate law in New Mexico for X years,” would inform potential petitioners that the judge is qualified to conduct the probate, without seeming to invite them to hire the judge as their attorney.

The Committee believes that using the court’s website to identify your private probate practice in greater detail would likely create, at least to some parties, an appearance of impropriety under Rule 21-103. We therefore advise you against identifying your estate planning or probate law practice on the court’s website beyond the limited disclosure of your experience. We do not see a problem identifying yourself as probate judge on your law office website.

James J. Wechsler
Co-chair

Judge Julie J. Vargas did not participate in this opinion.""",
    ),
    'nm1802.pdf': (
        """February 28, 2018

[redacted]

Re: Judicial Advisory Opinion No. 18-02

Dear [redacted]

You are a retired judge. Under an annual professional services agreement, you serve as a judge pro tempore for the court on which you previously served. The Court calls upon you to sit approximately four days per month. You have also been asked to serve as a hearing officer for a state agency and have considered acting as a mediator or arbitrator or engaging in the practice of law. You have asked the Advisory Committee on the Code of Judicial Conduct whether the Code of Judicial Conduct permits you to perform these other tasks for compensation while you are serving as a judge pro tempore.

Although the Code does not specifically address whether you may serve as a hearing officer, it does address the other activities you describe. We will first turn to these activities.

The Code prohibits a full-time judge from (1) serving as a mediator or arbitrator “apart from the judge’s official duties”; and (2) practicing law without the written approval of the Supreme Court. Rule 21-309 NMRA; Rule 21-310 NMRA. The Code, however, expressly exempts from these provisions, “judges serving by contract or appointment on a part-time basis” (judge pro tempore). Rule 21-004(B)(3) NMRA. Under these exceptions, such judges “are not required to comply at""",
        """any time” with Rules 21-309 and 21-310. While Rule 21-004(B)(3) does not limit a judge pro tempore’s ability to act as a mediator or arbitrator, it does restrict a judge pro tempore’s ability to practice law. Under Rule 21-004(B)(3)(b), a judge pro tempore may not practice law in the courts on which the judge serves and may not practice in any proceeding in which, or related to which, the judge has served as a judge. Although this is not formally addressed by the Rule, the Committee believes that the same limitation would apply to a judge pro tempore’s services as a mediator or arbitrator.

Although the Code does not expressly address whether a judge pro tempore may serve as an administrative hearing officer for a state agency, it does address analogous circumstances. The Code prohibits a full-time judge from accepting an appointment to a governmental position except when required by or concerning the law or the administration of justice. Rule 21-304(A) NMRA. It further prohibits a full-time judge from holding another appointed judicial position. Rule 21-311(D). Rule 21-004(B)(3)(a), however, excepts judges pro tempore from complying at any time with Rule 21-304. A judge pro tempore may, therefore, accept an appointment to a governmental position. The Committee perceives the appointment as a hearing officer for a state agency to be a governmental position within Rule 21-304. Moreover, while Rule 21-311(D) prohibits a full-time judge from holding another appointed judicial position, and even assuming that an administrative hearing officer holds a “judicial position,” the prohibition does not apply to a judge pro tempore as defined in Rule 21-004(B)(3).

Thus, the Committee believes that, as a general matter, the Code permits you to act as a hearing officer for a state agency, as a mediator or arbitrator, or as a practicing lawyer, as described above. The Committee cautions that such activities may otherwise be precluded by the Code, depending on the circumstances. In particular, the Committee cautions that, in undertaking any extrajudicial activity that you have described, you must ensure that you do not assume any responsibility or act in a way that (1) “will interfere with the proper performance of” judicial duties; (2) “will lead to frequent disqualification;” (3) “appear to a reasonable person to undermine” your “independence, integrity, or impartiality;” or (4) “appear to a reasonable person to be coercive.” See Rule 21-310 NMRA.

In addition, the Committee refers you for compliance to Rule 21-102 NMRA (requiring a judge to “act at all times in a manner that promotes public confidence""",
        """in the independence, integrity, and impartiality of the judiciary” and “avoid impropriety and the appearance of impropriety); Rule 21-103 NMRA (prohibiting a judge from abusing the prestige of office to advance the judge’s personal or economic interests); Rule 21-201 (requiring a judge to give precedence to the judge’s judicial duties); Rule 21-211 NMRA (requiring disqualification “in any proceeding in which the judge’s impartiality might reasonably be questioned”); and Rule 21-310 NMRA (prohibiting a judge from engaging in extrajudicial activities).

Very truly yours,

James J. Wechsler
Co-Chair

Julie J. Vargas
Co-Chair

cc: Hon. Sandra W. Engel
Hon. Freddie J. Romero
Professor Robert L. Schwartz
Paul L. Biderman, Esq.""",
    ),
    'sd24.pdf': (
        """March 12, 2024

Tracy L. Kelley
Custer County State’s Attorney
420 Mt. Rushmore Rd.
Custer, SD 57730

OFFICIAL OPINION No. 24-01

Re: Official Opinion Concerning the Ability of Full-Time State’s Attorneys to Engage in the Private Practice of Law

Dear State’s Attorney Kelley,

In your capacity as the State’s Attorney for Custer County you have requested an official opinion from the Attorney General’s Office on the following question:

QUESTION:

Does SDCL § 7-16-9 prohibit full-time state’s attorneys from engaging in the private practice of law, outside of their state’s attorney’s position, whether done with or without compensation?

ANSWER:

No. SDCL § 7-16-19 only prohibits a full-time state’s attorney from representing a private party in a civil or criminal proceeding pending in the courts of the State. SDCL § 7-16-9 does not prohibit a full-time state’s attorney from otherwise engaging in the private practice of law.""",
        """FACTS:

State’s attorneys are elected or appointed officials that prosecute and defend, on behalf of the State or county, all civil or criminal actions or proceedings where the state or county is an interested party. State’s attorneys also provide legal opinions and advice to their county commission and other county offices.

Historically, the Custer County state’s attorney has been a part-time position, but was changed to a full-time position prior to the last election. The question has arisen concerning your ability to perform work outside of your duties as a full-time state’s attorney.

IN RE QUESTION:

You have requested an interpretation of the following statutory language:

In any county of over fifty thousand population and any other county where the board of county commissioners so designates, the state's attorney shall be a full-time position and the state's attorney may not be counsel or attorney in any action, civil or criminal, in the courts of this state except when acting on behalf of the county or the State of South Dakota.

SDCL § 7-16-19.

When interpreting a statute to determine its meaning, “the language expressed in the statute is the paramount consideration.” Olson v. Butte County Comm’n, 2019 S.D. 13, ¶ 5, 925 N.W.2d 463, 464 (quoting Goetz v. State, 2001 S.D. 138, ¶ 5, 636 N.W.2d 675, 68). “When the language in a statute is clear, certain and unambiguous, there is no reason for construction.” In re Wintersteen Revocable Trust Agreement, 2018 S.D. 12, 907 N.W.2d 785, 789 (internal citation omitted). When the intent of the statutory language is unclear, “the intent of the legislature is derived from plain, ordinary and popular meaning of the statutory language.” Id.

The plain language of SDCL § 7-16-19 prohibits full-time state’s attorneys from representing anyone, except their county or the State, in a civil or criminal action in the courts of this State. Considering this, it is my opinion that the statute only restricts a full-time state’s attorney from representing private clients in those civil or criminal proceedings that are pending before courts in South Dakota. I find no prohibition in the language of the statute prohibiting a full-time state’s attorney from conducting other private legal work outside the courtroom. Similarly, the language of the statute also does not prohibit a full-time state’s attorney from engaging in civil or criminal practice in federal court.""",
        """If the Legislature intended to limit a full-time state’s attorney’s ability to engage in the private practice of law, it could have included that limitation in the statute. For comparison consider the statutory language limiting the Attorney General’s ability to conduct private legal work. “The attorney general shall serve on a full-time basis and may not actively engage in the private practice of law.” SDCL § 1-11-1.1. The Legislature prohibited the Attorney General from engaging in any private legal practice. In contrast, the Legislature has only prohibited full-time state’s attorneys from representing private legal clients in proceedings before the civil and criminal courts of the State.

I must “assume that statutes mean what they say and that legislators have said what they meant.” Reck v. S.D. Bd. of Pardons & Paroles, 2019 S.D. 42, ¶ 14, 932 N.W.2d 135, 140 (cleaned up). The language of SDCL § 7-16-19 does not prohibit a full-time state’s attorney from providing legal counsel to private clients in matters that are not before the various courts of the State.

CONCLUSION:

I conclude that SDCL § 7-16-19 prohibits a full-time state’s attorney from representing a private party in a civil or criminal matter in the courts of the State. The statute does not prohibit a full-time state’s attorney from otherwise engaging in the private practice of law.

Sincerely,

Marty J. Jackley ATTORNEY GENERAL

MJJ/EEH/SRB/dd""",
    ),
}

HEADERS = {
    'ak': """# Alaska Commission on Judicial Conduct · Formal advisory opinions

The [Commission’s published opinions](https://acjc.alaska.gov/advopinions.html) address judicial service. Under [Rule of Procedure 19(a)–(d)](https://acjc.alaska.gov/docs/ACJCRulesOfProcedure.pdf#page=18), reliance by the requesting judge on a formal opinion is an absolute defense in later Commission discipline on identical facts. Distinguishing facts reduce it to a good-faith defense. Informal verbal advice carries no such protection. Never extend this defense to another judge or to lawyer discipline.

For 2019-01, check AS 22.20.020 as of the assignment. Separate prior representation of a party from work by another lawyer at the agency. The opinion’s interpretation of “law firm” concerns judicial disqualification. Analyze imputation and former clients separately under the lawyer rules. For 2004-01, compare Rule 6.1, the current judicial canons, recruitment of counsel and solicitation of funds. Review the special discussion of the Chief Justice before generalizing.""",

    'nm': """# New Mexico Advisory Committee on the Code of Judicial Conduct

The Supreme Court’s permanent committee answers judges’ questions. These redacted public letters are nonbinding. The New Mexico Supreme Court did not issue, approve or endorse them. The [Judicial Ethics Handbook § 2-700, printed p. 11](https://courteducation.nmcourts.gov/wp-content/uploads/sites/37/2025/06/NM-Ethics-Manual-2025-final-print-version.pdf#page=32) explains that reliance may evidence good faith. It confers no immunity or permission to practice.

Compare a law firm biography with a court biography (18-09), the court and matters served by a judge pro tempore (18-02), and law enforcement clients appearing before a municipal court (04-02). The 2004 numbering is historical. In 18-02 check the printed Rule 21-310 references against the current provisions for practice and extrajudicial activities. Check the current judicial code and the lawyer rules on former adjudicators, conflicts and communications separately.""",

    'sd': """# South Dakota Attorney General · Official opinion

[SDCL 1-11-1(5)](https://sdlegislature.gov/api/Statutes/1-11.html?all=true) assigns the Attorney General advisory and supervisory duties over state’s attorneys. Treat 24-01 as administrative guidance pending judicial or legislative action. [County of Spink v. Heinold Hog Market, Inc., 299 N.W.2d 811, 812 (S.D. 1980)](https://law.justia.com/cases/south-dakota/supreme-court/1980/299-nw2d-811.html) distinguishes that guidance from a judicial decision. Never promise immunity or ethical clearance.

**Printed citation discrepancy.** Page 1 switches between §§ 7-16-9 and 7-16-19. In [SDCL chapter 7-16](https://sdlegislature.gov/api/Statutes/7-16.html?all=true), § 9 addresses public litigation duties. Section 19 contains the full-time provision quoted on page 2 and analyzed through the conclusion. Verify the appointment, party, pending proceeding, forum and applicable law. Assess confidentiality, conflicts, former government service, prosecutorial responsibilities and employer restrictions independently, including for unpaid or federal work. The unusual Goetz pinpoint on page 2 is as printed.""",
}


def source(folder, name):
    path = folder / name
    if sha256(path.read_bytes()).hexdigest() != SOURCES[name][-1]:
        raise ValueError(f'Changed source: {name}')
    if name in TRANSCRIPTS:
        return TRANSCRIPTS[name]
    raw = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode()
    return [re.sub(r'\n{3,}', '\n\n', '\n'.join(line.strip() for line in page.strip().splitlines()))
            for page in raw.split('\f') if page.strip()]


def render(folder, code):
    parts = [HEADERS[code],
             'Research copies checked December 17, 2026. Read the original before quoting and verify '
             'subsequent treatment. The [Bar series](opinions-index.md) remains external. Page labels '
             'and topic descriptions are editorial. Scans are transcribed without letterhead, stamps '
             'or signature images. Public redactions remain in place.', '## Opinion index']
    names = [name for name in SOURCES if name.startswith(code)]
    for name in names:
        label, topic, url, _ = SOURCES[name]
        parts.append(f'- [{label} · {topic}]({url})')
    for name in names:
        label, topic, url, _ = SOURCES[name]
        parts.extend((f'## {label} · {topic}', f'[Original publication]({url})'))
        for page, body in enumerate(source(folder, name), 1):
            parts.append(f'**PDF page {page}**\n\n{body}')
    return '\n\n'.join(parts) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('stage', type=Path)
    args = parser.parse_args()
    outputs = {code: render(args.source, code) for code in HEADERS}
    args.stage.mkdir(parents=True, exist_ok=False)
    for code, body in outputs.items():
        target = args.stage / f'ethics-check-{code}' / 'references' / 'opinions-full.md'
        target.parent.mkdir(parents=True)
        target.write_text(body, encoding='utf-8')


if __name__ == '__main__':
    main()

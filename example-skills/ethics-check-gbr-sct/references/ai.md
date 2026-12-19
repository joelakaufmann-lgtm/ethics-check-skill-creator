# Scotland - artificial intelligence: regulator guidance, court service policy and judicial statements

<!-- MATERIALS STATUS (2026-12-18): bundled verbatim: Law Society of Scotland Guide to Generative AI (October 2024, non-binding guidance), SCTS AI policy (April 2025, organisational policy), two Lord President items (context only, not rules). No binding AI rule or Court of Session AI practice note found; no Faculty of Advocates AI guidance found -->

Status summary: no binding professional rule on AI and no court practice direction on AI were found for Scotland in this run. The Court of Session guidance index (https://scotcourts.gov.uk/rules-and-practice/guidance-from-the-court-of-session/) was checked and lists no AI item. The Faculty of Advocates site (professional standards page, news pages 1-3, site search for "artificial intelligence", and the Guide to Conduct) showed no AI guidance. Whether the Law Society guide has been updated could not be checked because its landing page returned HTTP 403.

## Guide to Generative AI

**Source.** Publisher: Law Society of Scotland. Title: Guide to Generative AI. URL: https://www.lawscot.org.uk/media/pl1lnu5n/ai-guide.pdf. Edition / in-force date as printed: October 2024 (as printed). Status: NON-BINDING regulator / professional body guidance for solicitors (printed as "In association with Wordsmith.ai"). Retrieved: 2026-12-18. Method: automated download; PDF converted with pdftotext -layout; page numbers removed, whitespace normalised. SHA-256 of original: `323e1d4fd9b41552f84b7f8b4ef701e3d7d1cd4583487134750135ce9bc1b218`. Rights: no permission obtained; publisher terms not reviewed for redistribution.

Guide to
Generative
AI
October 2024

In association with

Your expertise,

AI-powered,

Built for Lawyers.
Visit wordsmith.ai to find out more.

Contents

Overview and key issues...... 4                Q7: Do I need to remove                     Q13: What is automation bias
client information from                     and how do I guard against
Q1: What is AI and how does                    documents before using                      it?........................................... 21
it differ from other software/                 generative AI?....................... 14
systems?............................... 5                                                  Q14: What security issues
Q8: Do client engagement                    might arise when using
Q2: How do generative AI                       letters need to be updated to               generative AI?....................... 22
systems like ChatGPT                           deal with generative AI?....... 14
work?..................................... 6
Q9: How does use of generative
Q3: What is prompt engineering                 AI systems impact my
in generative AI, and why does                 insurance cover?. ................. 15
it matter?............................... 7
Q10: Which Practice Rules and
Q4: What are the concerns                      Guidance are relevant to the
when using generative AI                       use of generative AI?............ 16
systems?............................... 8
Q11: What questions do I need
Q5: Do I need client consent                   to ask before purchasing
to use generative AI                           /using generative AI
systems................................. 12    technology?. ......................... 19

Q6: A colleague used                           Q12: How do I assess whether
generative AI to review a                      generative AI outputs are
document – should I be                         useful and appropriate?. ...... 20
concerned?. .......................... 13

Guide to Generative AI | 3

Overview and key issues

The use of AI, and in particular generative AI, has the potential to transform the way legal services are provided.
The purpose of this guide is to provide answers to the key issues concerning the use of generative AI that are
relevant to members of the profession.

In particular, this guide will help members make informed decisions about how to safely incorporate the use of
generative AI products into their legal practice.

The guide also aims to allow members to understand the key issues surrounding the use of generative AI, namely:

• The need for good governance
• The need for care around the use of any confidential, personal or sensitive information
• Why it is necessary to carry out a risk assessment around data protection and information security requirements
in respect of any generative AI system
• Why proper review and oversight of any output of generative AI systems is important, particularly given the risks
of bias, inaccuracy or unfairness in the output
• When it is appropriate to inform a client or seek a client’s consent
• What other risks exist when using generative AI

Guide to Generative AI | 4

Question 1:

What is AI and how does it differ from
other software/systems?

AI itself is an umbrella term which   results that are relevant to all
refers to a suite of technologies     manner of business and personal
capable of performing tasks or        uses, including use by the legal
operations that would otherwise       profession.
require human involvement.
The AI systems that gain the
Common examples of AI-enabled         most attention use machine
technologies include:                 learning models and techniques
• Predictive text and translation     that enable computers to learn
tools                               from and make predictions or
• E-commerce platforms which          decisions based on data, without
analyse customer preferences        being explicitly programmed for a
and behaviour and make              specific task.
recommendations
• Chat-bots used on websites to       Machine learning models “learn”
facilitate communication with       from input data during training
customers                           of the model. The performance
• Certain document management         of generative systems built on
and information retrieval           these models can be improved
systems; and                        after model training e.g. by
• Fraud detection systems used        model re-training, fine-tuning of
in the financial services and       the model on domain-specific
insurance industries                data, through prompt-tuning
or prompt engineering. It is
In the legal profession, there is a   important to note that AI is not
wide range of tools and systems       “conscious” and does not have
that use AI, such as tools for        “agency” as these terms are
contract review and analysis,         generally understood. While
legal research, e-discovery,          the output may seem like it has
compliance monitoring and             been produced by a human, it
handling initial client queries.      is achieved by machine learning
models operating on data. At
Interest in AI is predominantly       their heart, AI systems are
due to the large number of AI-        probability based. As a result, the
enabled products that can be          nature of the output it produces
easily accessed by a wide range       always has some possibility of
of people. This can produce           error.

Guide to Generative AI | 5

Question 2:

How do generative AI systems like
ChatGPT work?

Generative AI usually refers to a     guide will focus on generative AI.    work and the contractual terms
particular form of AI that can be     There are many different              which govern their use.
used to generate new content,         generative AI systems, some           Additionally, generative AI
such as text, images, videos          of which are publicly available       systems can show abilities
and code, based on the input of       (public generative AI), and           beyond the ambit of their original
users. This input is in the form of   others which are part of a closed     training or produce unexpected
“prompts”. These systems work         system, either residing on a firm’s   results. When a generative AI
by utilising the power of Large       own IT system or part of a cloud-     system produces an unexpected
Language Models (machine              based system that is ring-fenced      and incorrect result it is referred
learning models trained on very       to a particular firm (private         to as a ‘hallucination’.
large amounts of text) to give a      generative AI). It is important to
very realistic approximation of       be aware that different systems
content that ordinarily could only    may present different legal
be produced by humans. This           issues, depending on how they

Guide to Generative AI | 6

Question 3:

What is prompt engineering in generative
AI, and why does it matter?

Users interact with generative        but did not clearly express.
AI by entering questions or           ‘Prompt engineering’ refers to
instructions into a user interface.   the art of creating effective
These inputs are known as             prompts – those which clearly
‘prompts’.                            communicate a user’s intentions
so that the system, in turn,
The wording of the prompts            generates the most useful
matters; the system can only          responses. The output of
respond to the question or            generative AI systems can be
instruction that is input, not the    heavily influenced by the content
question or instruction a user        of prompts, which is why prompt
meant to input, or had in mind        engineering is now an area of
focus in its own right.

Guide to Generative AI | 7

Question 4:

What are the concerns when using
generative AI systems?

Among the key concerns and            important that any member of         generative AI output which has
areas to be understood are:           the profession using a generative    “hallucinated” responses, such
AI system reads the terms and        as making up case citations or
• The terms of use of the             understands their implications.      omitting material information in
generative AI systems               For example, certain generative      the output.
• Issues around quality, accuracy     AI systems may reserve the right
and freedom from bias               to use any prompts you provide,      While the output of generative
regarding the output of the         and the answers generated,           AI systems may offer a useful
system                              to further train the system. As      starting point, care, skill and
• Accountability for the use of       a result, you should carefully       knowledge is required to ensure
generative AI systems               consider what information you        that any advice incorporating
• What issues generative AI           include in the prompts, taking       generative AI output is accurate,
poses for client confidentiality,   account of confidentiality, data     does not omit anything material,
information security and data       protection, intellectual property    and applies to the jurisdiction
protection                          and other rights. In addition,       relative to the work undertaken
• The use and ownership of            some generative AI systems           and advice provided for your
intellectual property used and      disclaim all and any warranties      client. Generative AI systems
generated by the generative AI      for the output, so if you were       will base their output on all
systems                             exposed to a claim because           information available to them,
• How to explain the workings         the output was inaccurate,           and in relation to legal questions,
of a generative AI system to        breached intellectual property,      it is not always clear whether the
parties who could be affected       data protection or other rights,     output provided by a generative
by its use                          your rights of redress against the   AI system is appropriate to the
• Issues around sustainability and    system provider may be limited       relevant jurisdiction. Asking
how those fit with a firm’s own     or wholly excluded.                  the generative AI systems if
policies                                                                 the output is applicable to your
jurisdiction still runs into the
Accuracy, bias and                   same issue, which is there is no
Terms of Use of generative AI         hallucination                        way of being sure it is accurate
systems                                                                    without further checking. While it
One of the major challenges
may be safer to ask generative AI
Each generative AI system will        with the use of generative AI
to perform certain tasks indirectly
be governed by its own Terms of       is that there is no certainty
associated with the legal advice,
Use. Some have been designed          that the output is correct.
specifically with the legal market    There have already been
in mind, but many have not. It is     reports of individuals relying on

Guide to Generative AI | 8

Concerns (cont.):
such as summarising information,      trained on data up to a specific     caution is required before any
using generative AI for the core      date. As a result, the output of     such use. The main point is that
legal advice is like relying on an    the system may not take account      while such generative AI systems
unqualified member of staff – the     of the most up to date position      may be useful as a starting point,
output may be very good, or it        in law. You should establish         they cannot replace or minimise
may not be. Ultimately, it requires   whether this is applicable to the    the need for proper oversight by
to be checked by someone              model you are using. This issue      qualified solicitors.
legally qualified.                    can be mitigated to an extent
It should also be noted that the      by using generative AI systems       Firms that incorporate
output of generative AI is only       which have “plugin” access to        generative AI into their services
as good as its training data          sources of information other than    must carefully consider the
and the prompts that are used.        their original training data.        implications of accountability
Generative AI is trained on the       Taking all this into account, in     and liability. The ultimate
basis of the information which is     using generative AI the question     responsibility for providing
provided to it and if a generative    of how you will check the            accurate legal advice rests with
AI systems learning is based          output is crucial. At present,       the solicitors. Irrespective of the
on any inaccurate or outdated         the nature of the errors that        systems used, solicitors should
information, the answers              generative AI could make are         still exercise oversight and verify
provided by it are also likely to     likely to be different from those    the accuracy and suitability of
be inaccurate or outdated. This       that (say) a solicitor would make    the information provided by
feature can also lead to issues       in researching or reviewing a        generative AI systems.
of bias. There have already been      bundle of documents. Therefore
well publicised examples of errors    the methodology you use to           When using generative AI
or bias, such as facial recognition   check the work might need to         systems provided by a vendor
systems which have a much             be different from that which you     with a services contract in
higher error rate for dark-skinned    would usually use – and the skills   place, firms may have more
women than light-skinned men,         required may be even greater –       information about the system
or AI powered systems which           given the lack of experience and     and its data sources and may
exhibit gender bias in supporting     training in properly reviewing       have appropriate liability terms
hiring decisions. If generative       generative AI output. If there       in place. While this may give a
AI has been trained using data        is no way that you can be sure       firm more confidence to use
which contains hidden biases          without doing the work yourself,     such generative AI systems as
or to reflect certain principles or   then you need to factor that into    opposed to the public generative
policies, those will influence the    any evaluation of what benefits      AI systems like ChatGPT,
generative AI output and may          come from the use of generative      whichever system is used,
give rise to output which is not      AI in the first place.               solicitors must recognise that
impartial or objective. Generative                                         they are ultimately accountable
AI systems have developed             Oversight and accountability         for the advice given, and exercise
advanced countermeasures for                                               proper diligence and oversight in
various forms of bias in outputs,     If a firm were to rely on the        using generative AI to assist in
but this remains a risk to be         output of a generative AI system,    their services.
aware of and to guard against.        they would be exposed to
potential claims for the advice      Where firms intend to allow
While most generative AI systems      given or services provided based     clients to directly use generative
will have been trained on vast        on the output of the generative      AI systems (e.g. via the firm’s
amounts of data, many are only        AI system. Therefore, extreme        website) where there is no

Guide to Generative AI | 9

Concerns (cont.):
oversight, it would be prudent for    these points to some extent.           requires appropriate data
firms to explain, prominently, that   Using technical means to “mask”        protection terms to be in place
this is not the provision of legal    the confidential information that      with any vendor and the same
advice and that the firm takes no     is being shared with vendors           checks and restrictions that
responsibility for the output.        may also be necessary as a way         would apply to any disclosure
of addressing many of these            of personal data to a third party.
Client confidentiality, security      concerns.                              Information must also be given
and data protection                                                          to any clients whose personal
When using generative AI to            data is being processed in this
Firms must ensure that they           perform tasks, solicitors must         way to ensure that this type
comply with duties of client          also comply with their data            of processing is transparent
confidentiality and do not            protection obligations. Any            and allows data subjects to
disclose information to any third     personal data which is provided        exercise their rights in relation
parties, including generative AI      to generative AI systems will be       to automated processing of
providers, which would breach         processed to provide an answer.        personal data.
those duties.                         Depending on the system in
For this reason, confidential         question, there is a risk that some    Intellectual property
or client sensitive information       personal data may also be stored
should not be shared with public      and re-used by the generative          Generative AI systems will not
generative AI systems. Any            AI system as training material         discriminate between information
documentation shared should           to enable it to continue to learn      which is protected by intellectual
have such information removed.        and provide solutions for other        property (“IP”) rights (and
users outside your firm. There         therefore cannot be copied or
If a solicitor is considering         is also a risk (known as “model        re-used without permission)
sharing confidential information      inversion”) that the generative        and information which can
with private generative AI            AI system could be attacked in         be re-used. The reason this
systems at a minimum they             an attempt to reverse engineer         is an issue is that data which
should undertake appropriate          or infer sensitive information of      is subject to IP rights may be
checks to satisfy themselves          individuals if their data was used     stored, copied and re-used by
that (a) appropriate terms are        to train the model.                    generative AI systems. Firms
in place with the vendor so that                                             should therefore be aware that
the information inputted will not     While it may be possible to use        providing data which contains IP
be accessible by the vendor or        anonymised data, any time where        to generative AI systems could
used for any other purposes (b)       an individual can be identified        result in infringement of IP rights.
the security arrangements meet        from any data, and particularly        Firms should ascertain how any
appropriate information security      when generative AI is being used       IP provided to generative AI
standards and (c) that the use        to review documents containing         systems will be used, who has
is compliant with the firm’s own      personal data, it is inevitable that   access to it and take steps to
terms of business with clients.       the generative AI systems will be      put in place agreements with
processing personal data.              generative AI providers to protect
In contrast to the terms typically                                           that IP.
offered on free to use generative     Otherwise, the same
AI, paid enterprise options will      considerations apply as with           Separately, generative AI output
tend to have terms that address       use of any personal data, which        may also be based on the

Guide to Generative AI | 10

Concerns (cont.):
unauthorised use of content           Impact on the rule of law           credentials’ of any proposed
which has been used to train                                              provider and consideration
generative AI. It is therefore        The independence of solicitors      should be given to the issues
possible that content which           is essential to the maintenance     raised in the General ethical and
has been generated by a               of the rule of law. Solicitors      sustainability considerations
generative AI system includes         should be careful to ensure         section of the IT Procurement
content protected by IP rights.       that their independence is not      Guide.
There are already multiple legal      compromised by overreliance
cases where rights-owners are         on the output of generative
suing generative AI producers         AI systems. They should also
for misuse of their intellectual      be aware of the systemic
property in training the systems.     implications of use of these
Firms should take steps to clarify    systems: wide-scale use of
what data the generative AI           these systems in the domain of
system has been trained on and        law necessarily increases the
have appropriate agreements           power of providers, including
in place with generative AI           multinationals that already
providers in relation to the          dominate the legal publishing
protection of IP rights.              market.

Explainability                        Sustainability

Understanding and being able          Generative AI uses a large
to explain how a generative           amount of computing power,
AI system arrived at an output        even though this is not
and what data it used is seen         necessarily obvious to the user
as an important safeguard for         who simply sees a response to a
those who may be impacted by          question they have asked pop up
the outputs of such systems.          on their screen with seemingly
While granular details of how         minimal effort.
precisely, for example, Large
Language Models, operate are          Significant computing power is
unlikely to be required, a basic      required both to train the models
understanding of the operations       on which generative AI is based,
of the system should be               and to allow these systems to
obtained. If firms are procuring      carry out their core function of
generative AI systems from third      generating content in response
parties, this information will need   to prompts.
to come from these third parties.
Be aware that clients may be          Any firm which is thinking of
interested in receiving this          using a generative AI system
information depending on the use      may wish to consider the
you are making of the generative      sustainability issues raised.
AI system.                            Those can include the ‘green

Guide to Generative AI | 11

Question 5:

Do I need client consent to use
generative AI systems?

The first consideration is            or sensitive information should       to maintain confidentiality and
whether or not personal data,         not be inputted into any public       the applicable data protection
client confidential or sensitive      generative AI system. If you are      regime.
information relating to the client    unsure about the nature of the      • None of the data you input
would be inputted into any            generative AI system, you should      will be used to train other
generative AI system.                 assume it is a public generative      generative AI models other
AI system.                            than the one which is private to
If not, using generative AI                                                 you. Bear in mind that even the
to assist in the provision of         For private generative AI             suppliers of private generative
legal services, whether this is       systems, personal data,               AI systems might wish to
through automating workflow           client confidential or sensitive      use some of the prompts or
or supporting the provision           information may be used,              responses to train other models
of advice, such as carrying           provided that use of generative
out research, summarising             AI systems is not prevented or      As stated above, you may also
documents or producing draft          restricted by any client specific   wish to consider whether you
materials does not, of itself,        engagement terms, but only          should inform clients that you
require you to inform the client or   where the following conditions      are using their confidential
obtain consent, unless required       are met:                            information with generative AI, to
by your terms of engagement                                               reassure them that appropriate
with the client in question.          • You have confidentiality terms    safeguards are in place. In such
in place with the provider of     case, you should understand
While consent is not required in        the generative AI system, so      the basic operations of such
these circumstances, you may            that the data you input and the   systems and be ready to provide
still wish to ask yourself whether      outputs will only be accessible   answers to clients on the way
the client would expect to know         by you and used for your          their information will be used and
that generative AI has been used,       purpose                           secured.
and consider informing your           • You have satisfied yourself
client accordingly.                     as to the security controls in    In addition, you should check
place, location of data and       whether the terms that govern
Where, however, you do intend           data transfer arrangements if     the use of a private generative
to use personal data, confidential      relevant                          AI system can be changed by
or sensitive information relating     • Any processing of confidential    the provider, and if so, whether
to the client with generative AI        or personal data by these         this will impact your ability to use
systems, further considerations         generative AI systems is          it or change the nature of client
apply.                                  consistent with the terms of      consent you need.
your own privacy policy and/
First and most importantly,             or data protection policy,
personal data, client confidential      complies with your obligation

Guide to Generative AI | 12

Question 6:

A colleague used generative AI to review
a document – should I be concerned?

You should refer to the answers       the client expect generative AI      generative AI may and may not
to What are the concerns when         to be used? If not, should the       be used in the firm (c) guidance
using generative AI systems? and      client be informed?                  on how to use generative
Do I need client consent to use     • Does such use involve a breach       AI safely and appropriately,
generative AI systems?                of confidentiality, rights in        including care regarding the
personal data, intellectual          use of confidential information
In addition to the information        property or other rights of a        and the need to ensure human
contained within those answers,       counterparty to the contract?        oversight of the output (d) the
key issues to be considered         • Has the generative AI output         need to obtain client consent
include:                              been reviewed by a solicitor?        to the use of generative AI
• What reliance will be placed on      where appropriate (e) the need
• Was the system used in              the generative AI output by the      to have completed training
accordance with any firm            firm and/or the client?              and (f) consequences of non-
policies and procedures on                                               compliance.
generative AI, and for the        Clarity for solicitors and staff on
purpose it was intended?          the firm’s approach to the use
• What system was used              of generative AI is likely to be
and what, if any, terms and       helpful in internally regulating use
conditions are in place with      of generative AI, ensuring that
the provider of the generative    standards are consistent and use
AI system? In particular, what    of generative AI by the firm and
is the provider’s position with   its employees complies with the
regard to using any data which    firm’s duties.
is input, or the output of the
system, to train the model and    Consideration should therefore
can this be shared with other     be given to adopting firm-wide
parties?                          policies on the use of generative
• Was any confidential              AI and training of staff to ensure
information and/or personal       that they know if and how
data provided to the generative   generative AI systems can be
AI system and how will that be    used.
used by the system?
• What does the firm letter of      These policies would typically
engagement say about the use      cover (a) an overview of
of generative AI?                 generative AI and the risks of
• Does the client know or would     use (b) the purpose for which

Guide to Generative AI | 13

Question 7:

Do I need to remove client information
from documents before using generative
AI?
As stated in the answer to Do I need client consent to use generative AI systems? client specific information should
not be inputted into public generative AI systems.

However, provided the conditions as set out in the answer to the above referenced question are met, you can use
client specific information in private generative AI systems.

Question 8:
Do client engagement letters need to be
updated to deal with generative AI?

Standard letters of engagement           engagement. See Q10 Which                In any negotiated (or client
at present, frequently state that        Practice Rules and Guidance are          produced) letter of engagement,
the firm may make use of third-          relevant to the use of Generative        the specific terms should be also
party IT vendors and service             AI? for further commentary on            checked – they may impose their
providers. While strictly speaking       client communication generally.          own restrictions on the use of
this may suffice to also cover                                                    generative AI systems without
generative AI systems, firms are         If you start to offer services           consent/notification, or such a
advised to consider updating             providing your client with direct        restriction may be implied by
these to make clear that this also       access to specific generative AI         virtue of the protocols that are
includes the use of generative AI        systems, you should consider             to be followed when advice is
systems.                                 whether new standard terms               produced - for example, the need
are needed. For example, is it           to notify the client if any third
If the use of generative AI              clear who is taking responsibility       party is involved in the delivery of
significantly alters the basis on        for the output and what the              the advice.
which any work was originally            expectations are regarding use
scoped, you should consider              of the data which the system
updating the basis of your               collects and produces?

Guide to Generative AI | 14

Question 9:

How does use of generative AI systems
impact my insurance cover?

As regard’s firms own insurance,       It should be noted that the
you should carry out a review          Master policy will not extend to
of terms to ensure coverage            cover any third-party supplier
is adequate and whether any            of AI systems or services and
additional provisions are required     law firms will want to assess
in your engagement terms or            the liability and insurance cover
your day-to-day practices when         related to the use of any tool
using generative AI systems, to        and undertake appropriate due
ensure coverage is unaffected.         diligence on suppliers.

While generative AI systems            If you have any concerns
are a step-change given the            regarding the insurance position,
ease of use and wide-ranging           you should contact Lockton to
impact (and hence the reason           raise those with them. Lockton’s
for this guide), the Master Policy     contact details can be found
insurers, RSA have confirmed:          at Master Policy - Scottish
Solicitors.
Although Artificial Intelligence
(AI) systems are beginning to          Regarding other insurance
emerge as an acceptable method         policies held by your firm (i.e.
of delivering legal services, their    non Master Policy certificates),
impact on the legal sector is still    you should carry out a review of
unknown and unpredictable.             terms to ensure that coverage
However, as with all other forms       is adequate and whether any
of technical tools and resources,      additional provisions are required
where AI systems are used by           in your engagement terms or
solicitors to carry out work that is   your day-to-day practices when
ordinarily undertaken by the firm,     using generative AI systems, to
provided such usage complies           ensure coverage is unaffected.
with Law Society rules, then the
work will continue to be covered
under the existing terms of the
Master Policy, again, subject to
the terms and conditions of the
policy.

Guide to Generative AI | 15

Question 10:

Which Practice Rules and Guidance are
relevant to the use of generative AI?

B1.3 Independence                     contract playbook, and consider      whether you have outsourced the
whether recent changes in the        work or an aspect of the work to
law mean that certain clauses        the provider of the system (see
Summary:                              should be changed to achieve         also Section E, Division B: The
the desired legal effect and/        Management of Files, Papers and
You must give independent
or allocation of risk. You use or    Information (Outsourcing) below).
advice and have a duty not to
amend the draft in line with your
allow your independence to be
assessment. In this situation your
impaired.
advice is independent of the         B1.6 Confidentiality
outputs or recommendations of
Guidance:                             the system.
Summary:
This means that when you give
You use an AI system to carry out
advice you must not defer to the                                           You must satisfy yourself that
large-scale document review for
outputs or recommendations                                                 your use of the generative AI
your client. You provide advice
of a generative AI system. You                                             system will not compromise client
about the issues flagged by the
must not allow the system                                                  confidentiality.
system but do not carry out
to dictate your advice, the
human review of the entire set of
process by which you reach the
documents. In this situation your
Guidance:
conclusions relevant to your
advice concerning the risks that
advice or the course of action                                             You should:
are flagged may be independent.
you have taken on behalf of your
However, to the extent that
client. Generative AI outputs                                              • Make sure you have a written
you offer advice on the risks
should generally be checked                                                  contract with the provider of
associated with the suite of
and amended as appropriate by                                                the generative AI system
contracts as a whole, your
qualified persons, and any areas                                           • Check that the contract
advice is not independent of the
of greater reliance on machines                                              provides clear assurances
system. You do not know what
specifically identified.                                                     that inputted information will
the system may have missed. In
be treated as confidential and
this situation you should inform
Examples:                             your client about the use of
not used or disclosed to third
parties
the system and make clear the
You use a generative AI system                                             • In many cases the providers
scope of the work that you are
to produce the first draft of a                                              will contract on standard terms.
agreeing to carry out. You should
contract. You check the draft                                                You must check the standard
also consider whether you need
against your client’s instructions,                                          terms including what they say
to obtain your client’s consent
your firm’s bank of styles or                                                about security, confidentiality,
for the use of the system and
ownership of and access to

Guide to Generative AI | 16

Rules and guidance (cont.):
data and satisfy yourself as                                             associated with the predicted
to their suitability for your       B1.10 Competence,                    outcome. If, in giving advice
intended use case                   diligence and appropriate            to the client you defer to the
• If the data input into the                                               output of the system, you are
system includes personal data       skills                               not exercising the level of skill
for which you are the data                                               appropriate to the matter. If you
controller, you will be required    Summary:                             report the output of the system
to comply with data protection                                           to the client, then in the exercise
legislation. Where you are the      You must only act in those           of the appropriate level of skill
data controller and the provider    matters where you are                you must be able to offer an
of the generative AI system is      competent to do so. You must         adequate explanation of how the
the data processor, you will be     only accept instructions where       system works, its capabilities
required to enter into a written    the matter can be carried out        and limitations, including e.g.
data processing agreement           adequately and completely            its reliance on training data, on
with the provider of the            within a reasonable time. You        statistical inferences, its inability
system. As to the suggested         must exercise the level of skill     to engage in legal reasoning or
requirements of data processor      appropriate to the matter.           argumentation, that it does not
agreements, see the guidance                                             possess understanding including
contained in the Cloud              Guidance:                            understanding of text, that it is
Computing Guide. You should                                              incapable of anticipating how law
also consider whether data          These obligations cannot be          might develop, that the accuracy
is being transferred to third       delegated to a generative AI         metrics reported by the system
countries (i.e. those outside the   system. To the extent that you       provider may be unrelated to the
UK and/or European Economic         rely on a generative AI system       task of prediction of outcomes
Area (EEA))                         for the purposes of advice           of cases that are still to be
to a client, the requirements        heard. Any such report must
Example:                              for competence and exercise          be accompanied by your own
of appropriate skills means          independent assessment of the
The use of ‘free to use’ variants     that you must be capable of          prospects of success in a case.
of public Large Language              independently assessing whether
Models such as ChatGPT poses          the outputs of the system are
particular risks as regards           useful and appropriate.              B4 Client Communication
security, confidentiality and data                                         Generally
protection. For example, OpenAI       Example:
informs users that information
input into the ChatGPT interface      You use a generative AI system       Summary:
are, by default, used as training     which claims to predict the
data, may be reviewed by OpenAI       outcome of cases. It is impossible   Your terms of business letter
and disclosed to ‘affiliates,         to know why the system makes         should specify what work is
vendors and service providers,        the prediction it offers, though     being taken on and who is
law enforcement, and parties          the system might be able to          primarily responsible for doing
involved in Transactions.’            indicate e.g. which of several       the work.
Different terms apply to (paid for)   clusters of words used to train
enterprise terms for access to        the system are most relevant to      Guidance:
these systems.                        its predictions, or which words
or series of words are strongly      A distinction may be drawn

Guide to Generative AI | 17

Rules and guidance (cont.):
between using a generative AI                                            professional indemnity insurance
system to carry out aspects of       Section E Division B: The           requirements.
the work and using generative        Management of Files,
AI merely to augment your own                                            Guidance:
analysis. You should consider        Papers and Information
whether you need to obtain your      (Outsourcing)                       If you are outsourcing aspects
client’s consent for the use of                                          of legal process work to the
the system and whether you                                               provider of a generative AI
are outsourcing the work to the      Summary:                            system you should:
provider of the generative AI
system. If you use generative        It is important for members to      • Make sure you have a written
AI only to augment your own          carefully consider the option         contract with the provider of
analysis and work you should         to outsource any part of their        the generative AI system. The
consider informing your client       operational functions or service      contract should set out the full
about use of the system. As a        provision.                            extent of the obligations and
matter of fairness, you should       At this point, it may be helpful      responsibilities of both parties
inform clients about the use         to define two classifications       • Carry out due diligence on the
of a generative AI system            of ‘outsourcing’ - business           generative AI system provider,
in the context of delivery of        processes and legal processes.        including their financial viability
legal services when such use         For example, ‘business process’       and professional indemnity
materially impacts on the cost       outsourcing includes human            cover
of your provision of services to     resources, cashroom and             • Where practicable, advise the
the client. Your fee arrangements    accounting, IT services/support       generative AI system provider
must be fair and reasonable          and ‘legal process’ outsourcing       of your specific regulatory and
(see B1.11: Professional Fees)       includes document production          compliance requirements
and should be transparent (see       and review, legal research,         • Check the terms of your
Section E Division A: Standards      drafting motions and briefs,          professional indemnity
of Service).                         commercial contracts, legal due       insurance and advise your
diligence and litigation support.     insurers
Example:                                                                 • Consider informing your clients
While outsourcing can                 in your terms of business letter
You use a generative AI              provide additional resources
system to carry out large-scale      and expertise, it has to be
document review for your client.     remembered that this does not
You provide advice about the         remove the regulatory obligations
issues flagged by the system but     imposed by the Society on
do not carry out human review of     its members. In addition, the
the entire set of documents. You     management of outsourced
do not know what the system          providers requires specific
may have missed. In this situation   skills and resources, including
you should inform your client        sourcing appropriate providers,
about the use of the system.         contractual arrangements
Your terms of business must          and project management and
make clear the scope of the work     reporting. It is also important
you are agreeing to carry out.       to consider its implications on
service quality provision, client
contractual arrangements and

Guide to Generative AI | 18

Question 11:

What questions do I need to ask
before purchasing/using generative AI
technology?
As well as the general questions        • How does the provider
contained in the Guide to IT              manage/check the quality of
Procurement, the following                the output from its generative
specific questions should also be         AI systems?
asked:                                  • Where are the computers
that run the generative AI
• How does the generative AI              system physically located
system work in practice? How            (remembering that this may
is the data I input and the             be separate to the location
outputs of the system used?             of other servers used by the
• What supporting materials can           same provider), and will I
the provider supply to help me          need to consider data transfer
explain its workings to clients, if     arrangements?
required?
• What terms and conditions
govern the use of the
generative AI system?
Particularly consider
confidentiality, availability,
Intellectual Property rights
implications and data
protection

Guide to Generative AI | 19

Question 12:

How do I assess whether generative AI
outputs are useful and appropriate?

Unless the client has otherwise     How you go about assessing the      particularly with regards what the
agreed, you are responsible         outputs of a generative AI system   system may have missed.
for assessing whether the           will depend on the use case. For    In that case you should inform
outputs of generative AI-           example, if you use a generative    the client about your use of
enabled legal technologies are      AI system for research you might    the system and explain its
useful and appropriate. You         check its outputs by comparing      capabilities and limitations.
should not take the output of a     them with what you know from
generative AI system (whether a     your own experience and from
recommendation, draft, summary,     other resources (books, journals,
review or any other output) at      case law) or systems. It may
face value. Generative AI systems   be more difficult to assess the
are constrained by their training   outputs of a generative AI system
data, may output information that   used for large scale document
is incomplete, inaccurate, out-     review or contract analytics,
of-date or misleading, produce
biased or harmful outputs and
can be vulnerable to adversarial
attacks.

Guide to Generative AI | 20

Question 13:

What is automation bias and how do I
guard against it?

Automation bias refers to the                                             bias, for example, by warning
tendency of humans to place too
Educate yourself                     users that the output is
much reliance on the outputs or                                           generated by a Large Language
One way of guarding against
decisions of automated systems.                                           Model, may be inaccurate and
automation bias and overreliance
This problem is not confined to                                           does not constitute legal advice,
on the outputs of a generative
systems that use generative AI                                            or by prompting users to carry
AI system is to educate yourself
– it is equally relevant for other                                        out independent checks to
about how the system works.
software systems. However,                                                assess whether the output is
Ask the provider for information
the risk of overreliance is                                               useful or meaningful.
about the system, make use of
greater where, as in generative
tutorials about how the system
AI systems, the output of the
system tends to have an air of
works, its capabilities and its      Read the contract
limitations, attend relevant CPD
plausibility.
courses. Continually evaluate the    Do the providers of the
performance of the system.           system offer warranties about
the reliability, accuracy and
Protocols                            completeness of the system’s
outputs? It is very unlikely that
Another may be to put in place       they do because it is impossible
explicit protocols about checking    for providers to ensure that
the outputs of such systems,         generative AI systems behave
especially if these outputs will     in that way. Familiarity with the
inform advice to clients, form       contract terms might go some
part of the content of legal         way to discouraging overreliance.
documents (e.g. contracts,
pleadings) or communications
with other solicitors, Counsel, or
the courts.

System design

Some systems may be designed
to reduce the risk of automation

Guide to Generative AI | 21

Question 14:

What security issues might arise when
using generative AI?

As stated in the answer to             in place to ensure care is taken in
What is prompt engineering in          this regard.
generative AI, and why does            Firms should also be aware
it matter?, ensuring that the          that generative AI systems
generative AI system complies          used by others can make
with your information security         ‘social engineering’ attacks
policy is paramount.                   easier, with very convincing
content generated which may
At a basic level, generative AI        then be used to influence
systems create another potential       you or members of your firm.
route by which attacks may be          Some organisations have seen
made to a firm’s IT systems.           instances of attacks in the
Firms need to ensure they have         form of text messages, social
carried out their due diligence        media posts and convincing
on the provider and the system,        voicemail recordings created
and that their own IT systems          using generative AI purporting to
are connecting to the generative       be from senior personnel asking
AI systems via validated secure        more junior personnel to reset
protocols. In effect, all of the       passwords or send emails.
same security protocols that
firms would deploy when
connecting to any other cloud
vendor should be followed.

As well as the general information
security risks, specific issues that
apply to generative AI systems
include the concept of “injection
attack”, which can arise when
outputs from generative AI
systems are automatically fed
into the other IT systems of the
firm. Firms should have protocols

Guide to Generative AI | 22

Authors
This guide was written by the Generative AI Working Group of the Law
Society of Scotland’s Technology Law and Practice Committee.

The working group will continue to review and update the guide as
necessary and users of the guide should be aware that amendments may
be made in the future.

Please send any feedback to: antonymcfadyen@lawscot.org.uk

Guide to Generative AI | 23

The Law Society of Scotland
Atria One
144 Morrison Street
Edinburgh
EH3 8EX
T:+44(0) 131 226 7411
www.lawscot.org.uk

## Our approach to the development of services using Artificial Intelligence

**Source.** Publisher: Scottish Courts and Tribunals Service. Title: Our approach to the development of services using Artificial Intelligence. URL: https://www.scotcourts.gov.uk/media/xalno3ff/scts-ai-policy.pdf. Edition / in-force date as printed: Published April 2025 (as printed). Status: ORGANISATIONAL POLICY of the court service; not a practice direction and not binding on practitioners. Retrieved: 2026-12-18. Method: automated download; PDF converted with pdftotext -layout; page numbers removed, whitespace normalised. SHA-256 of original: `b03d8fac2dbcde1ac25397b8d4a740f4623407fcddd0f0866ced731d75c2834d`. Rights: no permission obtained; publisher terms not reviewed for redistribution.

SCOTTISH COURTS AND TRIBUNALS SERVICE

OUR APPROACH TO THE DEVELOPMENT OF SERVICES USING ARTIFICIAL
INTELLIGENCE

Overview

The Scottish Courts and Tribunals Service (SCTS) recognises the potential that Artificial
Intelligence (AI) has to transform the way we operate, by enhancing efficiency,
improving services and supporting new ways of working. We are committed to exploring
its potential uses – doing so in ways that will benefit our service users, staff and the
judiciary whilst supporting their rights and freedoms.

This work aligns with our core values of respect, service and excellence and the
strategic priorities set out in our Corporate Plan. It also supports the vision set in the
Scottish Government’s Artificial Intelligence Strategy – that “Scotland will become a
leader in the development and use of trustworthy, ethical and inclusive AI”. We want to
ensure that our use of AI balances effectiveness with ethics. This policy document sets
out the guiding principles and overarching governance we will follow in order to achieve
that goal.

How do we define AI?

The SCTS applies the definition of AI used in the Scottish Government AI strategy,
namely:

Technologies used to allow computers to perform tasks that would otherwise require
human intelligence, such as visual perception, speech recognition, and language
translation.

What is this document for?

The purpose of this policy is to demonstrate the overall approach SCTS takes to the
development and use of AI and to set out how work on AI is governed and managed.
Observance of this policy helps to ensure that the SCTS complies with legal obligations
including the Data Protection Act 2018 and the UK General Data Protection Regulation
(UKGDPR).

We see great potential in using AI – and will focus initially on the potential that advanced
Natural Language Processing (NLP) and Generative AI technologies present to enhance
the efficiency and accuracy of transcription, summarisation, and translation services.
There is real scope for SCTS to improve the services we provide, make efficiencies and
play an important role in developing the use of AI in the Scottish public sector. At this
point in time the SCTS is not using or considering the use of AI in relation to any form of
decision making in Scotland’s courts, devolved tribunals or the Office of the Public
Guardian.

This policy applies to all SCTS employees and those contracted to work for the SCTS. It
applies to the development, deployment, operation and decommissioning of all forms of
AI, whether developed within the SCTS, by a third-party supplier or in collaboration.
Separate guidance on the use of relevant tools will be developed to support this policy
where appropriate.

Principles and Ethics

The SCTS will observe the following 7 guiding principles when making use of AI, to
ensure that use is both ethical and beneficial:

i.       Public Good: we will not use AI systems simply because they are available or
because it is possible to do so. We will use AI where it is of benefit to our service
users, staff or members of the judiciary. We will be able to explain why we are using
it and what those benefits are. Advances in technology will lead to changes in roles,
processes and skills. We will manage those transitions effectively and sensitively,
and in line with our People Policies.

ii.       Safety and Security: we will take all reasonable and practicable steps to ensure that
any AI system we design or use functions in a safe, secure and robust way,
minimising the risk of harm to individuals or society. We will conduct regular security
assessments and update systems to address vulnerabilities. We will establish
protocols for the safe deployment, operation and decommissioning of AI systems.
Measures will also be put in place to detect and mitigate any “hallucinations”
(incorrect or nonsensical outputs) through robust testing, validation and monitoring.
We will identify and assess potential risks, taking appropriate steps to mitigate and
monitor these.

iii.      Transparency and accountability: we will communicate clearly whenever AI is
used and be publicly transparent about the purpose, capabilities, and limitations of
any AI systems we develop or use. We will provide clear information on how systems
have been developed. We will assign accountability for AI systems’ to “human leads”
so it is clear how questions can be asked and to whom.

iv.       Privacy and data protection: any use we make of AI will respect individual privacy
rights and comply with all applicable laws and regulations – including the Data
Protection Act and the UK GDPR. We will implement robust data security measures
to protect sensitive data against unauthorised access and data breaches. We will use
data minimisation techniques and anonymisation where appropriate to safeguard
personal information. We will conduct data protection impact assessments as part of
developing new approaches. We will provide data subjects with clear information
about data collection and use and will maintain transparency about our data
practices. We will maintain data integrity through accurate and reliable data
collection, storage and processing practices. We will be clear on data ownership and
intellectual property rights. Any use of AI which impacts on privacy rights will be
included in our privacy statement.

v.        Equality and Fairness: We will ensure that our use of AI does not unfairly
discriminate. Systems will be designed and implemented to avoid bias,
discrimination or inequality (including in relation to the data sets used to develop

those systems). We will regularly monitor the performance, usage and output of AI
systems to identify any biases and outline any steps required to address
performance. We will consider the diverse needs of all our user groups when
developing and implementing AI systems, ensuring Equality Impact Assessments are
completed as necessary.

vi.       Control and Empowerment: we will ensure that any AI systems we use enhance
rather than replace human decision making. SCTS staff will have control over AI
systems and will have the ability to override them when necessary. We will provide
appropriate training and resources to those interacting with AI systems to ensure
they understand and can work with them effectively. Those using or affected by
systems will be involved in their development, ensuring their interests are served.

vii.      Accountability – we will have appropriate governance in place to demonstrate the
importance we place on our use of AI – considering its wider impacts and effects.
The approval of new systems, ownership of live systems and accountability for their
performance is clear. We will consider the broader impact of AI systems including
their environmental impact, promoting efficient practice whilst encouraging the use of
AI to support sustainability. We will also consider the impact of using AI more
broadly, including public opinion on its use, benefits and risks. We will promote
responsible use to bring benefits to society, which align with our values, behaviours
and strategic priorities.

Governance of AI Initiatives in SCTS

To ensure that our guiding principles are implemented in practice there needs to be
effective governance and oversight. This is provided through a hierarchy of control
which is summarised below.

The SCTS Board – sets the overall strategic direction of the organisation. Exploring
and making effective use of AI is a strategic objective of the SCTS Corporate Plan.
Piloting the potential use of AI in relation to transcription, translation and summarisation
have been identified as initial areas to explore in the SCTS Business Plan.

SCTS Executive Change Board (ECB) – the ECB determines the overall change
programme for SCTS – allocating the available resource to change initiatives in order to
best meet the priorities agreed by the SCTS Board. Resources required to take forward
AI initiatives will be determined and allocated to the AI delivery team – part of the Next
Generation Change Lab. Resources from across the organisation will also be needed to
deliver these initiatives, including information governance support, procurement and
supplier advice, and operational support

Next Generation Change Lab – this lab oversees the development and delivery of
technical digital work in SCTS, including upgrades to core networks, infrastructure and
the development of new tools, including the tools required to support effective utilisation
of AI. The dedicated AI project team are members of the Lab and the Lab is responsible
for ensuring that all AI-based technologies developed for use in the SCTS meet the
expected technical standards, observe the principles set in this document and are
effectively governed and managed. Capabilities and tools will be developed in the lab
and rolled-out to specific business areas with support from the other SCTS change labs
as required.

Training and development

We will ensure that all staff involved in the development or use of AI systems receive
appropriate training, in order that they understand the benefits and implications of AI
technologies. Everyone involved in the development of AI technologies and tools is
responsible for upholding our 7 guiding principles in their work. We will ensure
awareness and understanding of these principles.

We will also provide access to information, resources and training to ensure that our
people are competent to use any AI technology or system deployed within SCTS in
effective and appropriate ways.

Suppliers

Suppliers and third-party partners involved in AI development or deployment will be
required to adhere to our guiding principles and all other relevant policies. Any contracts
developed with suppliers should include clauses that specify ethical AI use and
compliance with relevant laws and standards including data protection and privacy.

Monitoring and review

This policy will be kept under review to ensure it remains relevant and effective in
supporting the ethical and effective use of AI.

Published – April 2025

## Lord President's address to the Royal Faculty of Procurators

**Source.** Publisher: Judiciary of Scotland (judiciary.scot). Title: Lord President's address to the Royal Faculty of Procurators. URL: https://www.judiciary.scot/home/media-information/media-hub-news/2026/06/05/lord-president's-address-to-the-royal-faculty-of-procurators. Edition / in-force date as printed: page dated Jun 5, 2026; speech signed 3 June 2026 (as printed). Status: CONTEXT ONLY: judicial speech, not a rule (the page states that published speeches reflect the individual office holder's personal views). Retrieved: 2026-12-18. Method: automated download; HTML stripped to text; site navigation and footer lines removed. SHA-256 of original: `25a6dfc5844ba391b0d4b32ed3706769ce7db7f4ca2aef0e8f95dd9958c16b6f`. Rights: no permission obtained; publisher terms not reviewed for redistribution.

Lord President's address to the Royal Faculty of Procurators

Read our latest news including judicial speeches, consultations and consultation responses.
Published speeches reflect the individual judicial office holder's personal views, unless otherwise stated.

Lord President's address to the Royal Faculty of Procurators

Jun 5, 2026

The Lord President was recently invited to give a speech at the Royal Faculty of Procurators in Glasgow.

Lord Pentland discussed the topics of change and continuity. This covered the challenges and opportunities presented by Artificial Intelligence.
Speaking to the Royal Faculty of Procurators, he said:
Good evening, everyone and thank you Mr Williamson for that generous introduction. It is a great pleasure to be invited to speak at the Royal Faculty. Change and continuity are themes in my address, and there can be few more powerful examples of continuity in a changing profession and world than the RFPG.
Given the changes we have all successfully adapted to, it is ironic that predictions of doom are frequently heard when there are significant procedural and technological changes in the law. I recall the fears that granting the Sheriff Court jurisdiction over divorce, which happened only a year or so after I called to the bar, could effectively render the junior bar redundant by depriving them of instructions. Thankfully, these predictions turned out to be wide of the mark. I also remember the arguments over the introduction of the first ever Code of Conduct for advocates in 1988, during my term as Clerk of Faculty. Almost forty years later, the resistance at the time from our profession to this sensible measure appears surprising. Perhaps this is why, as a profession, we have a reputation of finding it difficult to adapt to change.
In the current context, the AI revolution poses real challenges with which the profession and the judiciary must grapple. I am confident that it will not, as some of its more overexcited promoters suggest, spell the end of judges and lawyers. The history of the RFPG, whose written records go back to 1668 and which has since then endured through the Glorious Revolution, the Forty-Five, two World Wars, and innumerable seismic social and political changes, suggests that our professions are more durable than that.
I want to explain how the Scottish judiciary is approaching the deployment of AI. For some in the room, particularly those from larger firms, our progress may seem comparatively modest; for others it may appear uncomfortably rapid. Much has been written and said already on this topic. Perhaps some of it even by humans. It is, nevertheless, critical that the Scottish legal profession, and the judiciary, engage fully with these discussions and debates, inform ourselves about what is coming rapidly down the track and what opportunities and risks come with it.
My priority, as head of the Scottish judiciary, is to build and maintain confidence in our system of justice, and in our legal profession, in a rapidly changing world, while safeguarding the rule of law. So far as the operational side of the courts and tribunals is concerned, the Scottish Courts and Tribunals Service is engaging proactively with these technological changes and what these mean for how we carry out our work. What I respectfully ask of the profession is that you approach these matters with an open mind.
In this address, I will:
set out some background on the legislative and regulatory framework around AI;
highlight how AI is starting to influence the work of the courts and judiciary here and across the world;
discuss the benefits and risks that these changes might bring to the judiciary, the legal profession and the importance of regulation; and
reflect on the importance of building trust and confidence in our system of justice and consider how AI may assist us in that endeavour.
Artificial intelligence is rapidly becoming a part of our daily lives. We already see AI-generated submissions in the Inner House. While I hope that the Inner House is not an ivory tower, I know that if we are seeing AI-generated work occasionally in the Court of Session, those who work and practise in the sheriff courts are likely to be seeing it more frequently. My working assumption is that AI is entering the courtroom to stay. All judicial office-holders must be ready, able to understand it and make appropriate use of it. That inevitably means the profession must adapt. To paraphrase a famous saying : “You may not be interested in AI, but AI will soon be interested in you.”
International and domestic legal framework
Before diving into the rise of the robots, I want to mention some important features of the international and domestic legal framework relating to Artificial Intelligence.
The United Kingdom became a signatory to the Council of Europe Framework Convention on Artificial Intelligence and Human Rights, Democracy and the Rule of Law on 5 September 2024. The object and purpose of the Framework Convention is to ensure that activities within the lifecycle of artificial intelligence systems are consistent with human rights, democracy and the rule of law.
The Framework Convention applies to activities undertaken by public authorities, thus capturing the activities of courts and tribunals performing judicial functions. Broadly speaking, the Framework Convention requires states to adopt or maintain measures to ensure that AI systems are:
consistent with obligations to protect human rights;
are not used to undermine the integrity, independence and effectiveness of democratic institutions and processes, including the principle of the separation of powers, respect for judicial independence and access to justice; and
embody the principles of respect for human dignity and individual autonomy, transparency and oversight, accountability and responsibility, equality and non-discrimination, privacy and personal data protection, reliability and safe innovation.
More specific to lawyers, there is also the European Ethical Charter on the use of AI in judicial systems and their environment, adopted by the Council of Europe in December 2018. This Charter calls for the adoption of five key principles when using AI within judicial systems. These are:
respect for fundamental rights;
non-discrimination;
quality and security;
transparency, impartiality and fairness, and
under user control.
The EU Artificial Intelligence Act came into force on 1 August 2024. This legislation categorises AI systems intended for the administration of justice and democratic process as high risk because of “their potentially significant impact on democracy, the rule of law, individual freedoms as well as the right to an effective remedy and to a fair trial.”
Closer to home, the Artificial Intelligence (Regulation) Bill was introduced into the UK Parliament as a Private Member’s Bill. It was sponsored by Lord Holmes of Richmond and first read in the House of Lords on 4 March 2025. In the King’s speech on 13 May, it was announced that the UK Government intend to introduce a Regulation for Growth Bill, that will extend to the whole of the UK, in the next few months. It is proposed that the Bill creates cross-cutting AI sandboxes that would enable responsible testing and adoption of AI-enabled products and services across multiple sectors.
There is also a raft of policy and guidance on AI provided by the UK and Scottish governments, the Faculty of Advocates, the Law Societies in Scotland, England and Wales and Northern Ireland, the Bar Standards Board, the judiciary in England and Wales and SCTS.
In April 2025, SCTS published a policy document: “Our approach to the development of services using Artificial Intelligence”, setting out the guiding principles and overarching governance that the courts and tribunals will follow. Seven principles will guide the use of AI. These are safety and security, transparency, privacy and data protection, equality and fairness, control and empowerment, accountability, and adoption for the public good. The policy also focusses on the key principles of confidentiality and privacy, accountability and accuracy, and security considerations.
AI is a critical research priority for the Judicial Institute (our judicial training body), which on 30 April this year, welcomed the Master of the Rolls, Sir Geoffrey Vos, to give its biennial lecture on the topic of AI and the Judiciary. Sir Geoffrey’s address is available online. It is erudite and stimulating. His message was simple: we, the current generation of lawyers and judges, bear a historic responsibility. We are the ones who are here at the beginning of the AI revolution and it is our duty to future generations to lay the foundations of a fair justice system that will both utilise technology to an extent never seen before and service a population which is conditioned to the immediate outputs and simplicity of AI. I strongly agree.
AI advances at pace
Notwithstanding the valiant attempts to build ethical guardrails for the development and use of AI within the justice system, it is important to recognise that AI is being widely used across the legal profession and in court systems around the world. The UK and Ireland Legal Insights Report 2026, found that 89% of 500 legal professionals surveyed use AI in some capacity, with 70% adopting these tools in the last year.
In the legal profession in Scotland, larger law firms are using AI for traditional tasks, such as legal research and drafting, that would previously have been the remit of junior lawyers. Contracts are now produced using AI. Legal problems are also put through analysis on AI. Faster results are achieved at a lower cost. If AI is deployed to execute tasks which may have once been discharged by junior lawyers, we must ensure these young members of the profession are properly trained and possess the necessary analytical skills to ensure that they are content with the end-product which AI generates.
We are also seeing a marked rise in unrepresented party litigants using AI tools to generate material which is being submitted to the courts. Many party litigants, as those in this room will know, have legitimate legal points to litigate on but lack the means to instruct representation. Replacing their submissions with the often-inaccurate output of ChatGPT risks obscuring those points and makes it more challenging for the courts to dispense justice quickly.
The Oxford Institute of Technology and Justice, a partnership between the University of Oxford's Blavatnik School of Government and the Clooney Foundation for Justice, has created an AI Justice Atlas which tracks how AI has been used in courts and justice systems across the world. This is a fascinating resource. I have picked out several examples of where AI has been used in cases:
There are case recommendation systems that analyse authoritative datasets to identify relevant cases and legal arguments based on a set of facts and which can understand legal terms and reasoning;
There are sentencing systems which analyse, predict or recommend types of sentences that might apply in similar cases and where proposed sentences fall outside variance ranges;
There are case distribution systems that use key datasets to distribute and schedule court business, producing predictive case timelines based on previous cases;
There are systems which look to group similar cases across the court programme as a way of driving efficiency in the court system;
There are systems for generating draft judgments and reports based on judges’ writing styles and judicial records;
There are automated decision-making systems for small claims based on factual summaries provided by the parties which have the legal status of judgments for the purposes of enforcement; and
There is fairly common use of AI for translation and transcription functions.
In its AI Opportunities Action Plan, published on 13 January 2025, the UK Government called on the public sector to “rapidly pilot and scale AI products and services and encourage the private sector to do the same” in order to “drive better experiences and outcomes for citizens and boost productivity.”
As part of its five year Artificial Intelligence strategy, published in March 2026, the Scottish Government also highlighted the vital role which the public sector has in influencing the faster and future adoption of AI across the Scottish economy. It is of the view that “public trust is a factor in AI adoption” and “the responsible use of AI by public services will help to build that trust.”
The advances in AI are not limited to the court system, where perhaps progress is necessarily slower and more cautious. Alternative dispute resolution, where there is an obligation to act, if not judicially, then at least fairly, is already leading the way. In November 2025, the American Arbitration Association launched an AI Arbitrator for certain types of construction dispute. The system uses AI agents to consider the material submitted by the parties, identify the elements of each claim, map evidence to those claims and contextualise this within the legal framework, before checking with parties if they agree with that analysis.
Once the parties agree, the system produces a draft award that is checked by a human arbitrator before being issued. This is not the only example of automated online decision-making, but this trend may have implications for how our future system of justice works.
You can see the attraction. Individuals have access to fast, efficient, predictable decision-making producing certainty for business. This expands access to justice, particularly for individuals and small to medium sized businesses, where the cost of litigation is often expensive. I would remind the sceptics of the rapid uptake of adjudication when it was introduced in 1998; the aspiration embedded in section 108 of the Housing Grants, Construction and Regeneration Act 1996 was for a decision, within 28 days of referral. AI offers the possibility of a decision within 28 seconds.
The producers of these alternative forms of dispute resolution understand that trust, speed, clarity and cost need to be at the heart of their approach to these systems. When one overlays public attitudes towards the justice system and AI onto this landscape, the picture becomes more complex. In March 2024, the Office for National Statistics published a report on Trust in Government which noted that, while the judiciary and court system was one of the more trusted institutions, only 62% of survey respondents had high or moderately high trust in us, with 21% having low or no trust, 13% having a neutral view and 4% reporting that they don’t know how much they trust us.
In its Artificial Intelligence Index Report 2025, Stanford University’s Human Centred Artificial Intelligence noted that “globally, optimism about AI products and services has increased, with the sharpest gains in countries that were previously the most sceptical.” While that Report also highlighted that in 2022, Great Britain, at 38%, was among the countries least likely to view AI as having more benefits than drawbacks, that number had increased in 2025 by 8%. Given the rapid advances which have been made in AI over the last year, confidence in the benefits which it has will no doubt have increased. The perceptions of the traditional institutions of the State, alongside the growing trust in this technology, bring challenges for the courts and tribunals which we cannot ignore.
We now live in an age where generations are defined by their social media usage. Sir Geoffrey reminds us that: “As lawyers and judges, we need to persuade all the generations of the relevance of our justice systems to them and to persuade them of the relevance of the rule of law to them. We will not do that successfully unless we engage with their methods of communication.” I strongly agree. In an age where many people, particularly younger people, no longer rely on traditional channels to obtain information, we must be prepared to think creatively about how to ensure that all sections of the public understand the importance of the independent justice system for them.
So where does this leave us?
It is not beyond contemplation, that a possible future may emerge whereby the vast majority of civil disputes might be resolved between parties in ways that bypass the traditional Courts altogether. Where that alternative system is faster, cheaper to use and its outcomes are easier to understand and predict. A recent report by the Club des Juristes in France, entitled “Intelligence Artificielle et justice civile: perspectives et ambitions”, suggested that compensation for personal injury should be determined by AI. Some of the reparation lawyers in the room may welcome the idea of replacing the Ogden tables and Kemp & Kemp with a robot. Others may not.
To those who say this is infeasible, I say look at the success of the tech companies, such as eBay or Amazon, in offering AI driven online dispute resolution systems. This shows there is a critical need for the Scottish judiciary and courts to engage constructively with these new technologies and consider the risks and benefits that AI has for our service users and us.
Benefits and Risks
Access to justice
Research commissioned by Consumer Scotland found that 48% of 1013 adults it surveyed in Scotland had experienced a legal problem between 2021 to 2023; 37% were not confident they can achieve good outcomes across a range of legal scenarios; and 24% did not consider the justice system in Scotland is accessible. Research carried out by the Legal Services Board in 2020 found that the percentage of the population in England and Wales with a low perception of accessibility was 18%.
Barriers to accessing justice have multiple causes, including the cost of instructing a lawyer, a scarcity of lawyers in some remote areas and spheres of practice, which include criminal defence work and civil legal aid. I need hardly remind the current audience of these challenges, practical difficulties in reaching courts and justice systems that are often ill‑equipped to meet the needs of marginalised people.
AI technology presents, therefore, a sustainable opportunity to provide access to justice more quickly and at a more cost-effective rate. Access to justice, the right to participate effectively in proceedings and equality of arms, are fundamental rights guaranteed under Article 6 of the European Convention of Human Rights. Where the use of AI by party litigants and lawyers serves to promote those rights in a safe and responsible manner, such use ought to be encouraged.
Court Efficiencies
What changes might we see in the courts and tribunals? Over time, I would anticipate that a greater number of routine administrative tasks will become automated. As has been seen in other jurisdictions, technology to predict case durations may help us to allocate resources more effectively.
One of the biggest challenges judges face is making efficient use of the limited time available to us. Anything which may produce efficiencies will be welcomed. Using AI to sort and prioritise cases, draft interlocutors and decrees, or summarise lengthy materials will help judges get to the core issues more quickly. If applied in Scotland, the AI dividend will be that judges’ time will be freed up to concentrate on tasks that require the exercise of good human judgement and sound legal reasoning.
SCTS is committed to exploring the potential use of AI. SCTS’s initial focus has been on establishing proofs of concept using Natural Language Processing and Generative AI technologies to enhance the efficiency and accuracy of transcription, summarising and translation services. This is in addition to using AI to support the submission of online forms in civil actions. These innovations offer real scope to achieve efficiencies and improve court services.
Service Delivery
AI has the potential to support a more seamless user journey through the court system. This can include the wide expansion of digital services and case management functions powered by AI. If it is used to support certain aspects of judicial decision making, AI also has the potential to provide greater predictability around the outcome of a dispute, which may be more cost effective for users.
AI Risks
AI comes with risks, especially when it is used for legal research and advice. Platforms, such as ChatGPT, are well known for their unreliability. Where they provide advice on the law, it is frequently English law that is referred to. In the Scottish case of Jennings v Natwest Group plc in 2025, the Sheriff Appeal Court remarked that submissions generated by ChatGPT have the potential to “complicate and obscure the true analysis of legal issues.” These tools are inclined to tell their users what they want to hear. Three of the cases cited in the appellant’s submissions appeared to be non-existent.
The Right Honourable Lord Reed recently highlighted one of the practical challenges which AI poses to the judiciary, courts and tribunals. When speaking at a Law Society of Scotland event, he said that the courts may have to “fight fire with fire” by deploying AI in response to a “huge increase” in claims being enabled by these technological advancements. He is right. Courts and tribunals do not have infinite resources so we must consider carefully how to respond to an upturn in service demands. While Lord Reed does not think that using AI is problematic for legal research, he emphasised that if it is used to produce work, it requires a bespoke system that can address issues such as confidentiality.
The risk of dependence on AI tools may diminish critical legal analysis. This becomes more pertinent if there is an increase in cases coming before the courts and tribunals. AI should be used as a supplementary tool, not a replacement for sound judicial reasoning. Judges must not outsource their thinking to an algorithm. As the very recent case in the High Court in England, Cork and Another v Smith demonstrates, if legal practitioners do not check what AI produces, not only will they mislead the court, that could culminate in regulatory action being taken, additional costs, reputational damage and a considerable waste of court time.
A further concern is the prohibitive cost of specialised AI legal research tools which may serve to widen the justice gap. While large law firms are likely to have the resources to fund investment into AI technology, smaller firms, which often provide legal aid services or provide advice to local communities, are unlikely to be in a position to adapt as quickly.
Beyond the risks within the judiciary's specific sphere of control, there are wider issues with which the profession must grapple. A recent report published on 18 May by the AI Accountability Lab at Trinity College, Dublin, argues that an unrestrained adoption of AI poses a threat to the rule of law. The Lab argues that "Big AI" captures the public narrative in a way which encourages a lack of regulation and of failing to comply with legal rules. In case you have just asked ChatGPT what “Big AI” is, let me see if I can beat it to the answer. “Big AI” is essentially the umbrella term for central AI systems which are often designed by the tech giants, such as Google or Microsoft. While there are many benefits to the advances in AI technology, it must be designed, and used, in a way which respects the rule of law.
Bias
The AI Guidance for Judicial Office Holders in England and Wales (2025) wisely warns users to “be aware of bias.” There is well-documented evidence that AI tools can replicate, and even exacerbate, human biases. For example, in the United States, the COMPAS system used by the courts to assess the likelihood of reoffending, has been criticised for allegedly perpetuating race and gender bias. Stanford University HAI’s Artificial Intelligence Index Report 2025, which I mentioned earlier, also highlights ongoing bias concerns.
The judiciary are of course familiar with addressing bias. The domestic approach to apparent bias is set out in the leading authority of Porter v Magill: would a fair-minded and informed observer, having considered the facts, conclude that there is a real possibility that the tribunal was biased? As research demonstrates, AI tools can replicate and exacerbate human biases so not everything labelled as “neutral”, truly is. It will be necessary, therefore, for the courts and tribunals to ensure that AI tools are not used to frustrate the administration of justice.
Fundamental rights and freedoms
It has been authoritatively propositioned that the right to an independent and impartial tribunal requires access to a human judge. Some jurisdictions, however, such as Singapore, have adopted Online Dispute Resolution forums, using AI technology to adjudicate on private disputes. How, then, are Convention rights and the need for swift, cost-effective and convenient justice, properly balanced? Where, for example, a human judge identifies an authority which contradicts submissions already made, it is necessary for the court to afford the parties the opportunity to comment on it, where fairness so requires. How might this translate into a purely automated process? Many AI systems are not amenable to review. One cannot easily go into the “black box” of an algorithm and determine whether it was informed by flawed or discriminatory data. The Post Office scandal affords a sobering example of the injustice which can arise where a presumption of reliability is applied, even to far less complex systems than the AI models now in development.
The risks raised by AI are potentially serious, to the extent that they may impinge on the fundamental rights of citizens. As noted by Dame Victoria Sharp in one of the first “AI hallucination” cases (R on the application of Ayinde v Haringey LBC) there are serious implications for the administration of justice if AI is misused by lawyers, with knock-on effects on public confidence in the justice system. Public confidence in the administration of justice is a bedrock requirement for the rule of law. It is for this reason that the English courts have had no hesitation in invoking their Hamid jurisdiction to hold lawyers who mis-use AI tools to account.
A recent example of this is the case of Sabrina Rodney v Gee’z Micro Bar and Pitstop and others. On 23 April 2026, Judge Grimshaw referred two solicitors to the Solicitors Regulation Authority because false AI-generated case citations had been submitted in an appeal which he presided over. He held that the guidance provided by the Court in Ayinde was that judges should take a robust approach when dealing with lawyers who have provided false authorities to the court.
Regulating the use of AI in the legal profession will undoubtedly present challenges for the Law Society, the Faculty of Advocates and others, as technology quickly evolves and becomes more advanced. This comes at a time when there has been increased scrutiny across the profession, consumers of legal services and among politicians about how lawyers in Scotland should be regulated, due to the enactment of the Regulation of Legal Services (Scotland) Act 2025.
Unbeknown to the judiciary, the Bill initially proposed to give the Scottish Ministers powers to regulate lawyers directly and supplant some of the day-to-day regulatory bodies, such as the Law Society of Scotland. The Bill also sought to remove aspects of the Court of Session’s oversight of the legal profession and impose the Scottish Ministers as a co-regulator, alongside the Lord President.
The judiciary was fundamentally, and unanimously, opposed to this attempt to bring the legal profession under political control. Give the serious constitutional concerns the Bill posed to the rule of law, it was necessary for the judiciary to respond publicly to the Parliament’s call for views on the Bill. In the judiciary’s view, the only way to ensure that lawyers could stand up for the individual, against the government of the day, was for the Court of Session, to remain as the ultimate regulator of the legal profession in Scotland.
To address our constitutional concerns, the Bill was rewritten at Stage 2. Significant regulatory powers, that were initially bestowed on Ministers, were transferred to me. In my role as the ultimate regulator of the legal profession, the Act gives me new powers to review the performance of the Law Society, the Faculty of Advocates and other regulators. It will be challenging for the profession that major changes in the regulatory framework will be implemented at the same time as it grapples with the risks and benefits arising from AI.
Given my role, it would be remiss of me not to remind you that while technological advancements will bring many important opportunities for lawyers, it is vital that all members of the profession are familiar with, and follow, the rules, guidance and developments on AI produced by their respective regulatory bodies. All who practise in Scotland must be clear about how the use of AI tools impact, not only on their professional obligations towards their clients, but also to the Court. We have remarkable tools at our fingertips but these must be handled with care.
AI and Open Justice
The judiciary need to consider how we harness the power of AI to support the development of a justice system that is open, fair and accessible and enjoys high levels of public trust. As Sir Geoffrey made clear, we must retain this confidence among the next generation. If we are unable to achieve these goals, there are certainly signals which indicate that the justice system, and more fundamentally our systems for upholding the rule of law, may become vulnerable to significant future disruption from technological change.
It is worth mentioning our approach to Open Justice within the Scottish courts and tribunals. We have taken an approach that adopts a definition of Open Justice, based on the Law Society of Scotland terminology, as the principle that allows the public to understand the workings of the law, through which we build and maintain confidence in the courts, tribunals, judiciary and the rule of law. This principle manifests itself in different ways across common law jurisdictions but there is a consistent theme that:
Justice must be done, and be seen to be done;
The process of justice being done must be made more accessible using a wide variety of tools and methods;
There is a critical role for the media in reporting openly and fairly on justice matters; and
There is an important role for the judiciary and the courts and tribunals around education and engagement – all of which must serve to promote the rule of law, openness and transparency, and thus confidence in the impartiality, fairness and integrity of the justice system.
In Scotland, the work undertaken by the judiciary and SCTS to make justice more trauma-informed, and modernise its approach to equality, diversity and inclusion to reflect the society which it serves, are integral components of Open Justice. This work aims to ensure that the ability to view, access and effectively participate in the justice system is available to all, including those who have experienced trauma, along with minority and minoritised groups.
The aims of the emerging Open Justice Framework are:
To ensure that there is full and appropriate access to the actual workings and decisions of the courts and tribunals to all those who may wish to access proceedings.
To ensure effective engagement with stakeholders to build an understanding, and profile, of the courts and tribunals, including fair and accurate reporting on the decisions.
To build public awareness, support and confidence in the work of SCTS and the judiciary and actively manage the reputation and perception of the judiciary, courts, and tribunals.
To ensure that the way we do things does not directly or indirectly exclude participation in, or understanding of, the justice system and actively promotes inclusion.
If we think of how we can use AI as an enabling tool to advance the objectives of this framework, we start to create a virtuous circle of technological innovation being used with a clear purpose, underpinned by strong and consistent values and ethics. That will foster greater trust and confidence in the courts and tribunals service. Many of the people in this room will have good ideas of how we may be able to use technology to enhance our justice system. Some things it might include in the future could be:
Using AI tools to support court and tribunal users to navigate the system more effectively, particularly party litigants who require additional support;
Giving judicial office-holders access to AI tools and training to free up judicial time;
Using AI to optimise court programming more effectively, reducing journey times and churn in the system;
Thinking about how AI might be used to support effective digital services and online case management.
Digital capability within the Judiciary
We must also consider the opportunities around developing the digital capability of judges. If we understand how these tools may be used to generate benefits, we need to comprehend how they work and what they can and cannot do. This will not only be of use to judges in identifying opportunities to enhance the way they undertake their roles, but it will also be a core future skill. Especially if these technologies become ubiquitous in the interactions between parties, giving rise to the dispute that ends up in the courts. It is a future in which digital fluency may prove as indispensable as legal fluency.
On this point, may I commend the work of the Judicial Institute in leading from the front in developing a course dealing with judging in the digital world – with input from AI and justice scholars from the University of Dundee, along with a series of webinars on AI and legal tech being hosted jointly with the other jurisdictions across the UK. Training in using AI tools that are currently available to the judiciary – chiefly MS Copilot – is also available.
Beyond the use of AI, and in the context of maintaining Open Justice, we should also consider how we, in making judicial decisions and undertaking our judicial responsibilities, can support and enhance the experience of court and tribunal users. We must communicate effectively through our judgments. Both in terms of publishing more of what we decide and the reasons for those decisions, so these are clear and easy to understand. As Lord Sumption has pointed out, when the public is able to see how the courts operate and understand the reasons for decisions, those decisions are generally accepted. Citizens then realise that the judiciary do in fact dispense justice “without fear or favour, affection or ill-will”.
Conclusion
AI has taken the world by storm and continues to have significant impacts on the way society operates. Both for the good and for the bad. What is clear, however, is that AI is not going anywhere. Its impact is not abating any time soon.
AI will be a cardinal theme of my own term of office as Lord President. It is my responsibility to ensure that the judiciary engages effectively with this technology. I hope that Scotland’s legal profession rises to the challenges and seizes the opportunities presented by AI. The history of the RFPG, with its track record of managing and promoting change, gives me every confidence that it will.
The Right Honourable Lord Pentland
Lord President and Lord Justice General
3 June 2026

## Courts and tribunals are facing unprecedented demand - The Lord President

**Source.** Publisher: Judiciary of Scotland (judiciary.scot). Title: Courts and tribunals are facing unprecedented demand - The Lord President. URL: https://www.judiciary.scot/home/media-information/media-hub-news/2026/09/28/courts-and-tribunals-are-facing-unprecedented-demand---the-lord-president. Edition / in-force date as printed: Sep 28, 2026 (as printed). Status: CONTEXT ONLY: news item, not a rule. Retrieved: 2026-12-18. Method: automated download; HTML stripped to text; site navigation and footer lines removed. SHA-256 of original: `10a2a3c8dd7a4571bbfeb25996b716f2c3dc6445c1d2e4c6faeb3850a244ba5d`. Rights: no permission obtained; publisher terms not reviewed for redistribution.

Courts and tribunals are facing unprecedented demand – The Lord President

Read our latest news including judicial speeches, consultations and consultation responses.
Published speeches reflect the individual judicial office holder's personal views, unless otherwise stated.

Courts and tribunals are facing unprecedented demand – The Lord President

Sep 28, 2026

Courts and tribunals will face unprecedented demand in the year ahead, according to Scotland’s most senior judge. At the Opening of the Legal Year ceremony held in Parliament House in Edinburgh on Monday 28 September, Lord Pentland said that the status quo is no longer sustainable, and modernisation of the criminal justice system is no longer optional.

The Lord President also highlighted the need to harness technology, including carefully managing the use of AI, and the importance of maintaining high professional standards to mirror evolving expectations of the legal profession when addressing attendees at the ceremony.

The Lord President added that modernising the criminal justice system to deal with the increasing numbers of domestic abuse and sexual offence cases is essential, if the scourge of violence against women and girls is to be addressed.

Recent figures show that the number of indictments at the High Court is set to reach over 200 per month during this legal year - more than twice as many as two years ago. The new reality facing the High Court is characterised by both a higher volume of cases and greater complexity in those cases.

The Lord President, Lord Pentland said: “The capacity of the system is finite and adaptations of the existing model can only take us so far.

“Without system-wide change, the impact on victims, witnesses, accused, court users and the prison population, will be severe.

“The nature of these new cases means that that impact will be felt most acutely by those subjected to domestic abuse and sexual violence.

“If the scourge of violence against women and girls is to be addressed, modernising the criminal justice system to deal with the increasing numbers of those cases is essential.

“The Sexual Offences Court has the potential to change radically the way in which the justice system addresses violence against women and girls, but it needs to be implemented and resourced properly if it is to achieve its promise in supporting victims in a trauma-informed way.”

The Lord President is confident that with the necessary investment and resourcing from government, consistent with their public service reform ambitions, the challenge of high criminal business volumes can be tackled. Reforms also offer significant benefits in prevention, earlier intervention and improved social outcomes beyond those already available through the resolution of cases in the courts.

Those high criminal business volumes have been partially driven by rapid technological transformation. New technology has improved the quality of evidence available, making more prosecutions possible. In the Lord President’s view, it is also driving other changes and, in many cases, can also be the solution.

In particular, the rapid technological transformation brought by artificial intelligence is impacting many areas of the work of courts and tribunals. However, the Lord President warned that court and parties’ time is being wasted by submissions created by AI referring to legislation or case law which does not exist.

Lord Pentland added: “From a judicial perspective, generative AI assistants will be considered as a tool to support judicial work, not as a substitute for it.

“Decision-making rightly remains solely the work of judges. We need to understand both the capabilities and limitations of what can be achieved by AI.

“The judiciary are expected to be fully informed about the risks and benefits of a particular AI tool prior to its use, and the judiciary will receive appropriate training and support as the integrity of the judiciary is of the utmost importance.

“Generative AI is being used more and more by unrepresented parties and, while it holds considerable promise as a way of facilitating their access to justice, it also introduces considerable risk for those who rely on it uncritically.

“Neither the court nor other parties appreciate their time being wasted with the citation of hallucinated court cases, the assertion of belief as fact or reference to legislation which does not exist.

“All of these have happened in our courts and the bar for contempt of court is perilously close to being met. Work is underway to consider what might be done to avoid that.”

In the final part of his speech the Lord President commented on the Regulation of Legal Services (Scotland) Act 2025 which he describes as a step change. He welcomed the ongoing and valuable work undertaken by the Faculty of Advocates in their recent consultation on the Faculty’s disciplinary rules.

The Lord President said: “A modern set of disciplinary rules is a prerequisite for a growing Bar and will ensure standards and public confidence are upheld.

“I have also launched a public consultation on the meaning of the regulatory objectives. That work is necessary so all those who regulate the legal profession have a common understanding of their scope and application. I encourage everyone to engage with that process.

“While a matter for Ministers, I consider it important that those objectives are not commenced before we have that understanding and that, when they are, the associated enforcement powers are ideally commenced simultaneously so the objectives have the necessary teeth.”

The Opening of the Legal Year ceremony traditionally marked the reopening of the courts following the summer recess.

The courts now sit throughout the year, however the ceremony continues to provide an opportunity to reflect on the progress of the previous legal year and set out the future aims and ambitions of the courts and the justice system.
The Lord President also recognised those who have been recently appointed to the rank and
dignity of King’s Counsel and Honorary King’s Counsel.

The ceremony, which was livestreamed, is available to view on the Scottish Courts and Tribunals Service website
The Lord President's full speech is available to read here

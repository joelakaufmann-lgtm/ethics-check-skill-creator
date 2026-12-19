# France - artificial intelligence: rules, recommendations and guidance for avocats and avocats aux Conseils

<!-- MATERIALS STATUS (2026-12-18): bundled verbatim; French original only. No binding statute, decree or court practice direction specific to AI use by lawyers was found; every item below is non-binding guidance or a recommendation. Not obtained: Cour de cassation charte éthique IA (courdecassation.fr refuses automated access). -->

**Source.** This file assembles 11 official documents, copied verbatim from the converted text of each original (retrieved 2026-12-18). Each section below opens with its own Source paragraph giving publisher, exact title, URL, edition, method, SHA-256 of the original and rights. Rights for every section: no permission obtained; publisher terms not reviewed for redistribution unless the section says otherwise.

## CNB guide pratique « La déontologie et l'intelligence artificielle » (1re édition, avril 2026)

**Source.** Publisher: Conseil national des barreaux (CNB), Commission des règles et usages. Title: GUIDE PRATIQUE - LA DÉONTOLOGIE ET L'INTELLIGENCE ARTIFICIELLE. URL: https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf Edition / in-force date: 1ÈRE ÉDITION - AVRIL 2026. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: 751c6a4d6ba9c11c9d89783f9d591ffbb76116660e7b3078a266029145c6c355. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: non-binding guidance adopted by the CNB (news item of 17 March 2026 below); applies to avocats inscrits à un barreau.

Commission               1ère Édition
des Règles et usages     Avril 2026

LA DÉONTOLOGIE
ET L’INTELLIGENCE
ARTIFICIELLE

SOMMAIRE

GLOSSAIRE........................................................................................................................................... 5

INTRODUCTION ............................................................................................................................ 10

PROTECTION DU SECRET PROFESSIONNEL ET
DES DONNÉES PERSONNELLES ........................................................................................... 14
PROTECTION DU SECRET PROFESSIONNEL
(loi du 31 déc. 1971, art. 66-5 ; RIN, art. 2)....................................................................................... 15
Principe fondamental................................................................................................................................. 15
Données concernées.................................................................................................................................. 15
Recommandations pratiques.................................................................................................................. 15
Pseudonymisation ou anonymisation des données........................................................................ 16
Synthèse des bonnes pratiques............................................................................................................. 18
PROTECTION DES DONNÉES PERSONNELLES (RGPD et RIN, art. 2)...................................... 19
Principes généraux et RGPD................................................................................................................... 19
Principes fondamentaux du RGPD........................................................................................................ 19
Recommandations pratiques..................................................................................................................20
Risques pour la protection des données personnelles..................................................................20
Vigilance et limites......................................................................................................................................20
Synthèse des bonnes pratiques.............................................................................................................20

RESPECT DES PRINCIPES ESSENTIELS (RIN, ART. 1.3) ........................................... 24
LA COMPÉTENCE.........................................................................................................................................24
Se former........................................................................................................................................................25
Comparer les outils proposés par les éditeurs.................................................................................25
LA DILIGENCE ET LA PRUDENCE...........................................................................................................28
La diligence et la prudence .....................................................................................................................28
La prévention du conflit d’intérêts (code de déontologie, art. 7 ; RIN, art. 4)......................30
LA CONSCIENCE ET L’INDÉPENDANCE.............................................................................................30

INFORMATION SUR L’USAGE DE L’IA ............................................................................ 34
L’INFORMATION DES CLIENTS..............................................................................................................34
L’information des clients sur l’usage de l’IA par l’avocat............................................................34
L’information des clients sur leur usage de l’IA ..............................................................................35
L’INFORMATION AU SEIN DU CABINET............................................................................................36
L’INFORMATION DES MAGISTRATS....................................................................................................36
SYNTHÈSE DES BONNES PRATIQUES.................................................................................................36

HONORAIRES (LOI DU 31 DÉC. 1971, ART. 10 ET RIN, ART. 11) ....................... 40

CONCLUSION ................................................................................................................................. 44

ANNEXE .............................................................................................................................................. 48
Liste des bonnes pratiques déontologiques
adoptées par le Conseil consultatif conjoint (CCC).........................................................................48

Cliquez sur cette icône pour revenir directement au sommaire
et naviguer facilement à travers le guide

GLOSSAIRE
Intelligence artificielle (IA) : système informatique capable d’exécuter des tâches en simulant
certaines fonctions cognitives humaines (apprentissage, raisonnement, créativité, etc.).

Intelligence artificielle générative (IAG) : forme d’IA produisant de nouveaux contenus (textes,
images, sons, codes) à partir de données d’apprentissage.

LLM : un grand modèle linguistique (Large Language Model, LLM) est un type de programme
d’intelligence artificielle (IA) capable, entre autres tâches, de reconnaître et de générer du texte.

Les LLM sont entraînés sur de vastes ensembles de données. Ils s’appuient, entre autres,
sur l’apprentissage automatique (Machine Learning, ML).

Fine-tuning : le fine-tuning est une technique utilisée en intelligence artificielle pour spécialiser
un modèle pré-entraîné sur une tâche spécifique, en ajustant certains paramètres d’un modèle
de Machine Learning pré-entraîné, tels que la traduction de langage, l’analyse de sentiments
ou les chatbots intelligents. Contrairement à l’entraînement initial qui nécessite des jeux
de données massifs, le fine-tuning se concentre sur des données plus restreintes et spécialisées.

RAG : la génération augmentée par récupération (Retrieval-Augmented Generation, RAG)
est le processus consistant à optimiser les résultats d’un grand modèle de langage.
Elle fait appel à une base de connaissances fiable, externe aux sources de données
utilisées pour l’entraîner, avant de générer une réponse.

La RAG étend ainsi les capacités déjà puissantes des LLM à des domaines spécifiques
ou à la base de connaissances interne d’une organisation, le tout sans qu’il soit nécessaire
de réentraîner le modèle. Il s’agit d’une approche économique pour améliorer les résultats
du LLM et faire en sorte que ceux-ci restent cohérents, précis et utiles dans de nombreux
contextes.

Pseudonymisation : la pseudonymisation est un traitement de données personnelles réalisé
de manière à ce qu’on ne puisse plus attribuer les données relatives à une personne physique
sans information supplémentaire. En pratique, la pseudonymisation consiste à remplacer
les données directement identifiantes (nom, prénom, etc.) d’un jeu de données par des données
indirectement identifiantes (alias, numéro séquentiel, etc.).

Anonymisation : l’anonymisation est un traitement qui consiste à utiliser un ensemble
de techniques de manière à rendre impossible, en pratique, toute identification de la personne
par quelque moyen que ce soit et de manière irréversible. L’anonymisation ne doit pas être
confondue avec la pseudonymisation.

Randomisation : la randomisation consiste à modifier les attributs dans un jeu de données
de telle sorte qu’ils soient moins précis, tout en conservant la répartition globale.
Cette technique permet de protéger le jeu de données du risque d’inférence.

Exemple : il est possible de permuter les données relatives à la date de naissance des individus
de manière à altérer la véracité des informations contenues dans une base de données.

Généralisation : la généralisation consiste à modifier l’échelle des attributs des jeux de
données, ou leur ordre de grandeur, afin de s’assurer qu’ils soient communs à un ensemble
de personnes. Cette technique permet d’éviter l’individualisation d’un jeu de données.
Elle limite également les possibles corrélations du jeu de données avec d’autres.

Exemple : dans un fichier contenant la date de naissance des personnes, il est possible de
remplacer cette information par la seule année de naissance.

LegalBench : banc d’essai composé de différentes tâches de raisonnement juridique. Chaque tâche
possède un jeu de données associé, constitué de paires entrée-sortie.

Biais algorithmique : distorsion ou discrimination induite par les données ou les algorithmes
sur lesquels se basent les outils d’IA pour fonctionner.

Hallucination : production par une IA d’une information fausse ou trompeuse, due par
exemple à des données d’apprentissage insuffisantes, des hypothèses erronées ou des biais,
mais présentée comme crédible.

Prompt : instruction ou question donnée à un outil d’IA générative pour produire une réponse.

Souveraineté numérique : capacité à assurer le contrôle et la sécurité des données dans
un cadre national ou européen.

INTRODUCTION

INTRODUCTION
L’intelligence artificielle générative (IAG) s’impose aujourd’hui comme un outil incontournable
dans le secteur juridique, offrant aux professionnels du droit des perspectives inédites
en matière d’efficacité, de productivité et de collaboration. Les systèmes d’IA permettent
d’automatiser et d’accélérer de nombreuses tâches : correction et amélioration de textes,
synthèse de documents, rédaction de courriels ou de conclusions, assistance à la gestion
des échanges et à la réflexion stratégique. Ils facilitent également la traduction,
la vulgarisation et la préparation de supports de communication, contribuant ainsi
à une meilleure adaptation des services aux besoins des clients et des équipes.

Cependant, l’intégration de l’IA dans la pratique professionnelle soulève des enjeux majeurs
en matière de déontologie. Les risques identifiés sont multiples : l’IA peut générer des contenus
erronés ou trompeurs (« hallucinations »), reproduire et amplifier des biais présents dans
les données d’entraînement, ou encore compromettre la confidentialité des informations
traitées. La transmission de données sensibles à des outils d’IA expose l’avocat à des risques
de violation du secret professionnel et de la règlementation relative à la protection des données
personnelles (RGPD), ainsi qu’à des incertitudes sur la propriété intellectuelle des contenus
générés.

Dans ce contexte, les règles déontologiques et règlementaires fondamentales s’imposent :

La protection du secret professionnel, qui interdit toute divulgation d’informations
confidentielles relatives aux dossiers ou aux clients, y compris lors de l’utilisation d’outils
Bruno BLANQUER                   d’intelligence artificielle.
La protection des données personnelles, qui impose le respect de la règlementation
relative à la protection des données personnelles (RGPD) et des principes de sécurité,
de confidentialité et de minimisation des données lors de tout traitement impliquant
des personnes physiques.
La compétence, qui exige de l’avocat une maîtrise suffisante des outils numériques
et de leurs limites pour garantir la qualité du service rendu.
La diligence et la prudence, qui imposent une vérification systématique des résultats
produits par l’IA et une utilisation réfléchie de ces technologies.
La conscience et l’indépendance, qui requièrent que l’avocat conserve son libre arbitre,
son esprit critique et son autonomie dans l’analyse et la prise de décision, sans se laisser
influencer par les suggestions de l’IA.
La gestion des conflits d’intérêts, qui suppose une vigilance accrue dans l’utilisation
de l’IA.
L’information des clients, des magistrats et des collaborateurs au sein du cabinet.
La fixation des honoraires, qui doivent rester justes, prévisibles et proportionnés
au service rendu, même lorsque l’IA intervient dans le processus de travail, afin de préserver
la confiance du client et le respect des règles professionnelles.

Face à ces défis, il est essentiel d’adopter une approche responsable et encadrée de l’IA :
privilégier la pseudonymisation et l’anonymisation des données, vérifier systématiquement
les résultats produits, respecter les principes de sécurité et de confidentialité, et former
l’ensemble des membres du cabinet aux bonnes pratiques et aux limites de ces technologies.
L’utilisation de l’IA doit ainsi s’inscrire dans le respect des règles déontologiques,
afin de garantir la protection des intérêts des clients, la fiabilité des prestations et la conformité
aux exigences légales.

Ce document, élaboré par la commission des règles et usages du Conseil national des barreaux
que je remercie vivement, propose un cadre déontologique complet pour accompagner
les avocats dans l’usage des outils d’intelligence artificielle générative.

Conçu comme un guide opérationnel, il présente les risques, les bonnes pratiques,
des recommandations concrètes ainsi que des exemples jurisprudentiels récents.

Cet outil a pour objectif d’aider chaque avocat à intégrer l’IA dans sa pratique de manière
responsable, sécurisée et conforme aux principes essentiels de la profession.

Bruno BLANQUER
Président de la commission des règles et usages
du Conseil national des barreaux (mandat 2024-2026)

PROTECTION
DU SECRET PROFESSIONNEL ET
DES DONNÉES PERSONNELLES
PROTECTION DU SECRET PROFESSIONNEL
(loi du 31 déc. 1971, art. 66-5 ; RIN, art. 2).......................................................................15
PROTECTION DES DONNÉES PERSONNELLES
(RGPD et RIN, art. 2)................................................................................................................. 19

PROTECTION DU SECRET
PROFESSIONNEL ET
DES DONNÉES PERSONNELLES
Dans un système d’IAG, le robot conversationnel est l’interface vers le LLM, modèle de fondation
hébergé dans un cloud. Les utilisateurs y accèdent via internet.

Toute requête envoyée à une IAG entraîne alors la transmission de données à l’entreprise
qui exploite le système d’IAG, laquelle, dans la majorité des cas, est américaine. En effet,
les marchés mondiaux de l’IAG et du cloud sont dominés par des entreprises américaines.

Cette transmission s’accompagne de la conservation et du traitement de ces données
par l’entreprise, les données transmises étant parfois utilisées pour l’amélioration des modèles.
Ce qui caractérise ces modèles est l’opacité du traitement des données.

Les avocats sont soumis à des obligations strictes en matière de confidentialité et de protection
des données, en vertu des règles déontologiques de la profession et de la règlementation
nationale et européenne, telle que le règlement général sur la protection des données (RGPD).

Cette transmission d’informations à un tiers soulève deux difficultés :

la première est relative à la confidentialité des données transmises, ce qui met en jeu
le secret professionnel de l’avocat,
la seconde est relative à la protection des données personnelles (RGPD).

RECOMMANDATION

Lorsque vous formulez une requête, il est important d’avoir en tête que les données
transmises à l’IAG sont susceptibles d’être utilisées par le propriétaire du modèle d’IAG
afin de lui permettre d’améliorer et de développer les performances de son modèle.
Toutefois, il convient de noter que certains outils, dans leurs conditions générales d’utilisation,
offrent la possibilité à l’utilisateur de refuser cette « réutilisation ».
Il est recommandé de privilégier ces IAG.
Néanmoins, en l’absence de garantie offerte par les entreprises qui offrent cette possibilité
(ex. : aucun moyen de vérification n’est offert aux utilisateurs), il convient de rester vigilant,
le risque de violation du secret professionnel ou de non-conformité au RGPD n’étant
pas écarté pour autant.

PROTECTION DU SECRET PROFESSIONNEL
(loi du 31 déc. 1971, art. 66-5 ; RIN, art. 2)
Le secret professionnel, encadré par l’article 66-5 de la loi du 31 décembre 1971 et rappelé
à l’article 2 du Règlement intérieur national (RIN), n’appartient pas à l’avocat ; il en est le garant
et le gardien en tant que confident nécessaire.

Principe fondamental
Il est impératif pour l’avocat de veiller à ne jamais communiquer des données relatives
à ses dossiers ou à ses clients à des intelligences artificielles génératives (IAG).

Données concernées
Ces données comprennent, entre autres, les noms, adresses, numéros de téléphone,
informations financières et/ou stratégiques sur les clients et les membres du cabinet (associés,
collaborateurs, assistants, etc.), ainsi que tout détail spécifique d’un dossier qui pourrait
permettre d’identifier une personne ou une entreprise.

Transmettre ces informations à une IAG expose à des risques de violation de la sécurité
des données, mais également du secret professionnel, et peut exposer l’avocat à des sanctions
disciplinaires et/ou juridiques.

Recommandations pratiques
Afin de respecter son secret professionnel, un avocat ne peut pas renseigner dans sa requête :

le nom de son ou ses clients qu’ils soient une personne physique (cf. RGPD infra),
une personne morale ou toute autre entité (il faut supprimer tout risque de réidentification),
toute information confidentielle confiée par le client à l’avocat (ex. : un secret de fabrication,
une idée brevetable, etc.),
les éléments de stratégie du dossier,
joindre à sa requête tout fichier comportant tout ou partie d’un dossier et contenant
le nom du client ou des informations confidentielles communiquées par lui, ou des éléments
stratégiques propres au dossier,
toute information couverte par le secret professionnel.

RECOMMANDATION

Il est essentiel de parvenir à un équilibre entre la nécessaire mise en contexte et le respect
du secret professionnel.
Nous vous recommandons d’être vigilants dans la formulation de vos requêtes,
dans leur mise en contexte, et de limiter les informations partagées avec l’outil aux seules
données strictement nécessaires pour accomplir la tâche.

Comment utiliser l’IAG dans le respect du secret professionnel ?

En pratique, comment demander à l’IAG de faire une synthèse, de rédiger une partie
des conclusions ou d’une consultation, ou de vérifier l’orthographe et la grammaire d’un texte ?

La solution réside dans la pseudonymisation ou l’anonymisation des données.

Pseudonymisation ou anonymisation des données
Afin d’utiliser des outils d’intelligence artificielle générative tout en protégeant ses données,
il est conseillé à l’avocat de mettre en œuvre une bonne pratique : la pseudonymisation
ou l’anonymisation des données.

La pseudonymisation des données

Définition :

La pseudonymisation est un traitement de données personnelles qui consiste à « remplacer
les données directement identifiantes (noms, prénoms, etc.) d’un jeu de données par
des données indirectement identifiantes »1. Cette pratique, qui ne présente pas de caractère
irréversible (contrairement à l’anonymisation), permet ainsi d’utiliser les données
sans permettre d’identification.

Comment pseudonymiser les données ?

En pratique, pour pseudonymiser les données, il convient de retirer ou de remplacer toutes
les informations personnelles identifiables par des pseudonymes ou des données génériques.
Par exemple, remplacer les noms des clients par des initiales fictives (type X ou Y) ou
une suite complexe de caractères, ou encore modifier les adresses en les remplaçant par
des zones géographiques plus larges (comme une ville ou une région au lieu d’une rue
précise) permet de garantir que les informations transmises ne puissent pas remonter jusqu’à
une personne ou une entité spécifique.

1. Voir en ce sens : CNIL, « L’anonymisation de données personnelles »

ATTENTION

À ce jour, la pseudonymisation ne s’applique pas à toutes les tâches qu’une IAG pourrait
effectuer.
À titre d’exemple, la pseudonymisation ne peut pas s’appliquer à la réalisation, en direct,
d’un compte-rendu d’un rendez-vous avec un client. Si des informations confidentielles
sont échangées au cours de ce rendez-vous, vous transmettrez ces informations
confidentielles à l’IAG qui établira un compte-rendu.
Il convient donc de faire un usage approprié de l’IAG en fonction de vos besoins.
À noter : il existe des outils d’IA développés par des cabinets qui permettent d’effectuer
toutes les tâches dans le respect du secret professionnel : il s’agit de systèmes d’IA
fermés.

L’anonymisation des données

Définition :

L’anonymisation est définie par la CNIL comme « un traitement qui consiste à utiliser
un ensemble de techniques de manière à rendre impossible, en pratique, toute identification
de la personne par quelque moyen que ce soit et de manière irréversible »2.

Autrement dit, il s’agit de transformer les données de manière irréversible pour qu’aucune
personne ou entité ne puisse plus être identifiée ou réidentifiée, que ce soit directement
ou indirectement.

Comment anonymiser tout en préservant au maximum l’utilité du jeu de données ?

Puisque le processus d’anonymisation vise à éliminer toute possibilité de réidentification,
l’exploitation future des données est ainsi limitée à certains types d’utilisation. Ces contraintes
sont à prendre en compte dès le début du projet.

Pour construire un processus d’anonymisation pertinent, il est ainsi conseillé :

d’identifier les informations à conserver selon leur pertinence ;
de supprimer les éléments d’identification directe ainsi que les valeurs rares qui pourraient
permettre une réidentification aisée des personnes (par exemple, la présence de l’âge
des individus peut permettre de réidentifier très facilement les personnes centenaires) ;
de distinguer les informations importantes des informations secondaires ou inutiles
(c’est-à-dire supprimables) ;
de définir la finesse idéale et acceptable pour chaque information conservée.

2. Id., p. 16

Ce prérequis permet de déterminer le procédé d’anonymisation à appliquer, c’est-à-dire
l’enchaînement des techniques d’anonymisation à mettre en place. Celles-ci peuvent être
regroupées en deux familles : la randomisation et la généralisation.

La randomisation consiste à modifier les attributs dans un jeu de données de telle sorte
qu’ils soient moins précis, tout en conservant la répartition globale. Cette technique permet
de protéger le jeu de données du risque d’inférence.

Exemple : il est possible de permuter les données relatives à la date de naissance
des individus de manière à altérer la véracité des informations contenues dans
une base de données.

La généralisation consiste à modifier l’échelle des attributs des jeux de données ou leur ordre
de grandeur, afin de s’assurer qu’ils soient communs à un ensemble de personnes.
Cette technique permet d’éviter l’individualisation d’un jeu de données. Elle limite également
les possibles corrélations du jeu de données avec d’autres.

Exemple : dans un fichier contenant la date de naissance des personnes, il est possible
de remplacer cette information par la seule année de naissance.

POUR EN SAVOIR PLUS SUR LA PSEUDONYMISATION
ET L’ANONYMISATION

« Recherche scientifique (hors santé) : enjeux et avantages de l’anonymisation
et de la pseudonymisation », CNIL, 13 janvier 2022
Jean Mindaa, « Anonymisation et pseudonymisation : deux méthodes, une grande
différence dans le cadre du RGPD ! », Le Village de la Justice, 12 mai 2025

Synthèse des bonnes pratiques
Utiliser avec la plus grande prudence les IAG gratuites qui ne garantissent pas la protection
du secret professionnel.
Ne jamais transmettre d’informations couvertes par le secret professionnel à une IAG.
Pseudonymiser ou anonymiser systématiquement les données avant toute utilisation
d’un outil d’IA générative.
Limiter la mise en contexte à ce qui est strictement nécessaire pour accomplir la tâche.
Être attentif au risque d’identification indirecte par croisement de données.

PROTECTION DES DONNÉES PERSONNELLES
(RGPD et RIN, art. 2)
L’avocat doit veiller au respect du règlement général sur la protection des données (RGPD)
lors de tout traitement de données personnelles. Cela implique la minimisation des données
transmises, la sécurisation des échanges et la garantie des droits des personnes concernées.
L’utilisation de l’IA doit s’accompagner de mesures techniques et organisationnelles pour éviter
toute fuite ou utilisation abusive des données.

Principes généraux et RGPD
L’utilisation de l’intelligence artificielle générative doit être conforme au RGPD, qui impose
des obligations strictes en matière de traitement des données personnelles.

Le 25 mai 2018 est entré en application le RGPD, texte renforçant les droits existants en
matière de protection des données à caractère personnel pour les personnes physiques afin de
garantir que le traitement de leurs données ne génère pas de risques pour les droits et libertés
de ces personnes.

Le RGPD s’applique à tous les cabinets d’avocats, quelle que soit leur taille, leur structure
et leur domaine d’activité, et il ne concerne que les données des personnes physiques,
notamment les données considérées comme sensibles. Il s’applique, entre autres,
pour les personnes dont les données sont traitées par les cabinets d’avocats établis en France
ou dans un autre État membre de l’Union européenne, et ce, quelle que soit la nationalité
des personnes concernées et que le traitement ait lieu ou non au sein de l’Union européenne.

Les données à caractère personnel traitées par les avocats sont principalement celles
de leurs clients, mais les traitements peuvent aussi concerner les collaborateurs libéraux,
les collaborateurs salariés, les salariés du cabinet, les fournisseurs et prestataires du cabinet.

Principes fondamentaux du RGPD
Le traitement de ces données, via des outils d’intelligence artificielle générative, doit respecter
les principes fondamentaux du RGPD :

Finalité du traitement ;
Pseudonymisation, minimisation ;
Conservation limitée ;
Sécurité et confidentialité ;
Droit des personnes physiques concernées.

Recommandations pratiques
Pour la mise en œuvre de la règlementation sur la protection des données dans la formulation
de vos requêtes, nous vous invitons à vous reporter à nos recommandations faites en matière
de secret professionnel.

Risques pour la protection des données personnelles
Pour fonctionner efficacement, l’IAG nécessite des quantités massives de données personnelles.
Cette collecte peut entraîner des risques pour la vie privée des personnes concernées
si les données ne sont pas correctement utilisées et pseudonymisées ou anonymisées
(cf. point sur la pseudonymisation et l’anonymisation). De plus, des risques pour les données
personnelles peuvent également apparaître si l’IAG est la cible de cyberattaques ou en cas
de biais présents dans les données d’entraînement.

Vigilance et limites
Il convient de rester vigilant quant à l’identification rendue possible par le croisement
de plusieurs données, quand bien même ces données auraient déjà été pseudonymisées
ou anonymisées (exemples : montants, noms de projets donnés en interne, façon de rédiger
un contrat, qui peuvent être caractéristiques de l’identification d’un client). Cette pratique
permet ainsi à l’avocat d’utiliser les capacités et bénéfices des outils d’intelligence artificielle
générative, tout en protégeant la confidentialité des clients.

Synthèse des bonnes pratiques
Utiliser avec la plus grande prudence les IAG gratuites qui ne protègent pas les données
personnelles.
Respecter le RGPD pour tout traitement de données personnelles via l’IA.
Pseudonymiser ou anonymiser les données avant toute utilisation d’un outil d’IA générative.
Rester vigilant face aux risques de réidentification, de cyberattaque et de biais.
Respecter les principes de finalité, minimisation, de conservation limitée, de sécurité
et de confidentialité.

RECOMMANDATION

Un cabinet utilise une IA pour analyser des contrats. Avant d’intégrer les documents
dans l’outil, il pseudonymise ou anonymise les parties (noms, adresses, numéros de
téléphone) et s’assure que l’outil respecte les standards du RGPD, notamment en matière
de conservation et de suppression des données.

RESPECT DES PRINCIPES
ESSENTIELS (RIN, ART. 1.3)
LA COMPÉTENCE........................................................................................................................ 24
LA DILIGENCE ET LA PRUDENCE........................................................................................... 28
LA CONSCIENCE ET L’INDÉPENDANCE............................................................................. 30

RESPECT DES PRINCIPES ESSENTIELS
(RIN, ART. 1.3)
Comme dans l’ensemble de son activité professionnelle, l’avocat doit respecter les principes
essentiels listés dans l’article 1.3 du RIN lorsqu’il utilise une IAG.

Parmi ces principes, l’accent doit être mis sur le fait que l’avocat doit faire preuve de compétence,
de diligence et de prudence envers ses clients.

L’avocat doit aussi exercer ses fonctions avec conscience et indépendance.

La formation prend une place essentielle pour maîtriser les outils d’IA.

LA COMPÉTENCE
La compétence impose à l’avocat de maîtriser les outils numériques qu’il utilise, de comprendre
leurs limites et de s’assurer de la qualité du service rendu. L’avocat doit se former régulièrement
aux évolutions technologiques et être capable d’évaluer la pertinence des résultats produits
par l’IAG.

Tout avocat a le devoir de n’accepter que des missions qu’il peut exécuter avec compétence.
Par conséquent, il s’interdit d’utiliser l’IAG pour prodiguer des conseils sur des sujets juridiques
pour lesquels il n’a pas de connaissances ou d’expertise suffisantes et se conforme à toute
autre règle déontologique applicable (Union internationale des avocats).

Les avocats doivent donc toujours procéder à une analyse critique et superviser les résultats
produits par l’IA, et ne jamais utiliser directement les résultats ou s’y fier sans les avoir d’abord
examinés et vérifiés (UIA).

RECOMMANDATION

Avant d’utiliser une IA pour générer des conclusions, l’avocat suit une formation sur
le fonctionnement des modèles de langage et apprend à détecter les erreurs ou les biais
dans les réponses générées, afin de garantir la qualité et la fiabilité du travail fourni
au client.
Il est primordial de se former à interroger l’IA.

Se former
Le CNB s’est associé à Lefebvre Dalloz Compétences pour proposer une plateforme d’e-learning
dédiée aux avocats : SKILIA.

Ce programme gratuit, destiné à toute la profession, propose 12 modules permettant de mettre
à jour ses connaissances en toute flexibilité et en autonomie.

Pour accéder à la plateforme : SKILIA | Lefebvre Dalloz Compétences

Comparer les outils proposés par les éditeurs
Il est préconisé d’avoir recours à des IA juridiques spécifiquement proposées par les legaltechs
et les grands éditeurs juridiques, dont les bases de données sont plus fiables.

Le CNB a ainsi mis à la disposition de la profession une grille d’auto-évaluation permettant
de guider les avocats dans le choix des logiciels juridiques augmentés par une ou plusieurs
couches d’intelligence artificielle générative, selon les fonctionnalités qu’ils proposent
et au regard des règles professionnelles et déontologiques.

À consulter : la grille d’auto-évaluation (1re édition, juin 2025).

Les critères à prendre en considération pour choisir un outil d’IA juridique sont les suivants :

Les fonctionnalités

On peut classer globalement les outils d’intelligence artificielle générative en deux grandes
familles :

les éditeurs juridiques traditionnels et les legaltechs, les systèmes de recherche documentaire,
de recherche avancée ou « augmentée », etc.,
les outils à installer sur le propre contenu du cabinet, les systèmes d’IA de productivité,
les « super assistants », etc.

Ensuite, l’outil devra être choisi pour répondre aux besoins spécifiques de l’avocat :
recherche jurisprudentielle, analyse de contrats, rédaction assistée, etc.

Dans le prolongement, il convient d’identifier les fonctionnalités qui vont à terme être proposées
de manière native par tous les outils, ou presque, telles que les résumés des décisions
de justice, leur traduction en français ou dans une autre langue, ou encore la génération
de mémos juridiques.

Enfin, l’un des critères de choix de l’outil sera sa délimitation ou sa spécialisation aux domaines
d’intervention de l’avocat (droit pénal, droit des affaires, droit international, etc.).

La souveraineté des données

Les éléments à prendre en compte sont, par ordre de priorité :

le lieu d’hébergement des données des clients (France, voire Union européenne),
la nationalité de l’entreprise détenant les serveurs hébergeant les données des clients
(française, voire européenne [au sens du droit communautaire], et excluant toute entreprise
soumise à des dispositions extraterritoriales permettant aux autorités de l’État correspondant
d’accéder aux données stockées sur des serveurs appartenant aux entreprises de sa nationalité,
comme les entreprises américaines en l’état actuel de leur législation),
le lieu d’hébergement des données du grand modèle de langage (LLM) utilisé (France, voire
Union européenne),
la nationalité de l’entreprise détenant les serveurs hébergeant les données du LLM
(mêmes caractéristiques que celles exposées précédemment).

Un prérequis est que l’outil d’IA choisi ne réutilise pas des données à des fins d’entraînement
du ou des grands modèles de langage utilisés et ne transmette aucune donnée à ce ou ces LLM.

Sans surprise, l’ensemble des outils audités affirment tous appliquer ce principe au sein
de leur solution.

Néanmoins, même si un modèle propriétaire indique que les données téléchargées ne seront
pas réutilisées, cette assertion n’est en général ni prouvable ni vérifiable. Un doute peut donc
subsister sur la question.

Il n’est ainsi ni suffisant ni pertinent de ne s’en tenir qu’aux conditions générales d’utilisation
des sociétés éditant les outils d’IA.

Les seules manières d’éliminer les risques liés à la souveraineté, en plus des éléments
mentionnés précédemment, et de garantir l’étanchéité et la confidentialité pour les données
du cabinet « injectées » dans l’outil d’IA sont :

l’anonymisation ou la pseudonymisation préalable des données,
l’installation du LLM sur les propres systèmes d’information du cabinet (par exemple à partir
d’un modèle open source comme Llama ou Mistral AI).

Les outils qui devraient ainsi être privilégiés en priorité sont ceux qui intègrent dans leurs
processus et fonctionnalités l’ensemble des mesures exposées dans cette section.

La confidentialité et la sécurisation des données

Les éléments à prendre en considération sont :
le chiffrement des données des clients, aussi bien en transit (protocoles HTTPS et TLS)
qu’au repos (avec un algorithme de chiffrement suffisant, tel que l’AES-256), avec une détention
et une gestion par le cabinet de la clé de chiffrement,
l’anonymisation ou la pseudonymisation des données des clients,
la non-réutilisation des données des clients pour entraîner un LLM propriétaire (cf. supra)
et le cloisonnement nécessaire pour arriver à cette fin avec l’ajout d’une RAG sécurisée1,

1. RAG sécurisée : cf. définition dans le glossaire, p. 6.

la suppression, l’anonymisation ou la pseudonymisation automatique, voire au bout
d’un temps court défini, des prompts formulés après réponse de l’outil d’IA,
les certifications et labels de la société ainsi que son respect de certains codes
de conduite orientés IA,
l’impossibilité pour les salariés des fournisseurs d’outils d’IA d’accéder aux
données des avocats, ou, à défaut, la mise en place d’habilitations strictes d’accès,
la journalisation, comprenant celle des personnes éventuellement
habilitées à accéder aux données (cf. point précédent),
RECOMMANDATION
les tests de sécurité numérique effectués (très) régulièrement,
Il peut être conseillé aux avocats           les mesures de sécurité physique mises en place, notamment :
de comparer les offres des éditeurs              lorsque les LLM sont hébergés en local dans les sociétés,
d’outils d’IA juri­diques sur ce point,
chez les prestataires, et particulièrement les hébergeurs,
ce qui est pour eux une obligation
au sens de l’article 28.1 du RGPD            toute autre mesure organisationnelle ou technique de sécurité mise en œuvre
(qui prévoit le recours uniquement           qui viendrait renforcer la sécurité de l’ensemble de la solution.
à des sous-traitants présentant des
garanties suffisantes quant à la mise     De manière globale, et même si cet aspect ne concerne pas uniquement la sécurité,
en œuvre de mesures techniques et         le respect de la conformité au RGPD est un bon indicateur pour les avocats de
organisationnelles appropriées).          la prétendue robustesse d’un outil et de sa résistance théorique aux attaques
informatiques.

La fiabilité

Les éléments à prendre en considération sont :

la citation des sources de référence avec un lien permettant de les consulter
en intégralité,
les sources visées doivent être fiables,
la présence d’un système de RAG, pour peu qu’il soit correctement conçu
et sécurisé,
l’adaptation du LLM au droit applicable (ex. : un LLM entrainé en droit du Common
RECOMMANDATION                               Law ne sera pas forcément adapté à une problématique relevant du droit
continental),
Il est recommandé aux pro­fes­               les certificats, labels et codes de conduite respectivement obtenus et suivis
sionnels de tester les outils avant          par les sociétés éditrices d’outils d’IA.
leur utilisation en conditions réelles
et d’évaluer les performances spéci-
fiques des modèles d’IA dans le
domaine juridique, au moyen
d’études comparatives reposant
sur des jeux de données du type
« LegalBench ».

LA DILIGENCE ET LA PRUDENCE

La diligence et la prudence

Vérification systématique des résultats produits par l’IAG

La diligence et la prudence exigent de l’avocat une vérification systématique des résultats
produits par l’IA et une utilisation réfléchie de ces technologies. Il doit relire, contrôler et valider
chaque contenu généré avant de l’utiliser ou de le transmettre à un client ou à une juridiction.

En effet, comme l’a rappelé l’ancienne présidente du CNB, Christiane Féral-Schuhl, lors de la Grande
Rentrée des avocats du 18 octobre 2024, les logiciels intégrant l’IA sont des « outils d’assistance
et pas de substitution » à l’exercice professionnel. Ils doivent seulement « assister » l’avocat.
L’intelligence artificielle peut se tromper et donner de mauvaises informations.

L’avocat ayant recours à des contenus générés par l’intelligence artificielle sans vérification
appropriée prend le risque de produire des éléments erronés, ce qui est de nature à engager
sa responsabilité civile. Il est susceptible de faire l’objet de poursuites disciplinaires.

Le guide du CCBE sur l’utilisation de l’intelligence artificielle générative par les avocats2
rappelle que, dans ce contexte, l’avocat doit également garder à l’esprit d’autres principes
fondamentaux inclus dans la Charte des principes essentiels de l’avocat européen3,
tels que la dignité et l’honneur de la profession d’avocat, la probité et la réputation de l’avocat,
la loyauté à l’égard de son client ou le respect de l’État de droit et la contribution à une bonne
administration de la justice.

Il existe plusieurs cas où le recours à l’IA sans vérification a été mis en exergue par les juridictions
françaises. Parmi les plus récents, nous pouvons citer les décisions suivantes :

Tribunal judiciaire de Périgueux, 18 décembre 2025 (n° 23/00452) : « À titre préliminaire,
le tribunal relève que les références de jurisprudence citées par le requérant, mais non
produites dans ses pièces, ne semblent pas correspondre à des décisions publiées.
Le tribunal invitera donc le requérant et son conseil à vérifier à l’avenir que les références
qu’ils ont pu trouver sur des moteurs de recherche ou à l’aide de l’intelligence artificielle
ne sont pas des “hallucinations”. »
Tribunal administratif d’Orléans, reconduite à la frontière, 29 décembre 2025 (n° 2506461) :
« Il y a lieu de faire remarquer au conseil de M. B… la nécessité de vérifier les décisions
juridictionnelles citées, au demeurant non produites, avant de saisir le juge. En effet,
les décisions “[…]” n’existent pas, soit qu’aucune décision juridictionnelle n’existe avec
le numéro indiqué, soit que les numéros de ces affaires ne correspondant pas aux dates
y accolées. Quant à la décision “CE, 30 décembre 2013, n° 367533”, elle n’est pas relative
à une question de fond relative à une assignation à résidence. Il y a donc lieu d’inviter
le conseil du requérant à vérifier à l’avenir que les références trouvées par quelque moyen
que ce soit ne constituent pas une “hallucination” ou une “confabulation”. »

2. Le guide du CCBE sur l’utilisation de l’intelligence artificielle générative par les avocats, octobre 2025.
3. Charte des principes essentiels de l’avocat européen et code de déontologie des avocats européens

Tribunal administratif de Rennes, 28 janvier 2026 (n° 2506364) : « Aucun des moyens invoqués
n’est assorti des précisions nécessaires permettant au juge d’en apprécier le bien-fondé.
Ainsi, la requête, qui, au demeurant, a manifestement été rédigée à l’aide d’un outil
d’intelligence artificielle générative, doit être rejetée sur le fondement des dispositions
précitées du 7° de l’article R. 222-1 du code de justice administrative. »
CAA Bordeaux, juge des référés, 26 février 2026 (n° 25BX02906) : « Il y a lieu de faire
remarquer au conseil de M. B… la nécessité de vérifier les décisions juridictionnelles citées,
au demeurant non produites, avant de saisir le juge […] “CE, 7 février 2018, n° 409302” et “CE,
11 janvier 2007, Association SOS Racisme” n’existent pas. Il y a donc lieu d’inviter le conseil
du requérant à vérifier à l’avenir que les références trouvées par quelque moyen que
ce soit ne constituent pas une “hallucination” ou une “confabulation”. »

Autres décisions de juridictions étrangères :

Décision de la cour suprême de la Colombie-Britannique du 26 février 2024 : une avocate
en Colombie-Britannique a été condamnée à payer les frais de la partie adverse pour avoir
cité deux affaires inexistantes générées par l’intelligence artificielle dans une requête
déposée au tribunal.
Décision de la cour suprême de New York du 1er octobre 20254 : la cour explique que
le problème ne vient pas de l’utilisation de l’IA. Le problème survient lorsque les avocats
renoncent à leur responsabilité de garantir l’exactitude de leurs déclarations factuelles
et juridiques devant la cour, même si celles-ci proviennent de l’IA.
Décision de la cour d’appel de l’Utah du 29 mai 2025 : « Dans le cas présent, les avocats
du requérant ont manqué à leurs responsabilités de contrôle en tant que membres
du barreau de l’État de l’Utah lorsqu’ils ont déposé une requête contenant un faux précédent
généré par ChatGPT ».
Décision du juge fédéral de Los Angeles de mai 2025 : ce juge avait infligé une amende
de 31 000 dollars à deux cabinets d’avocats pour une requête qui contenait neuf erreurs
de jurisprudence en dix pages, qualifiant l’opération de « débâcle collective ».

RECOMMANDATION

Après avoir obtenu une synthèse d’un jugement via une IA, comparez le texte généré
avec la décision officielle pour vous assurer qu’aucune erreur ou interprétation erronée
n’a été introduite, évitant ainsi tout risque de mauvaise information.

Respect des droits de propriété intellectuelle

L’avocat utilisateur d’une IAG doit respecter les règles en matière de propriété intellectuelle.
Il s’assure notamment que les conditions générales d’utilisation de l’IAG ne permettent pas
à son fournisseur de s’approprier ou de réutiliser les éléments communiqués dans le cadre
d’une cession de droits. En effet, sur nombre de ces éléments, l’avocat utilisateur ne détient
pas lui-même ces droits (conclusions adverses, contrats, articles de doctrine non rédigés par
l’avocat utilisateur, etc.).

4. Ader v. Ader, Supreme Court of New York, New York County, Decided October 1, 2025, Index No. 653917/2024.

La prévention du conflit d’intérêts
(code de déontologie, art. 7 ; RIN, art. 4)
L’article 7, alinéa 3, du décret n° 2023-552 du 30 juin 2023 portant code de déontologie des avocats
dispose que l’avocat ne peut accepter l’affaire d’un nouveau client si le secret des informations
données par un ancien client risque d’être violé ou si la connaissance, par l’avocat, des affaires
de l’ancien client est susceptible de favoriser le nouveau client.

L’utilisation de l’IA doit être encadrée pour éviter toute situation de conflit d’intérêts.
L’avocat doit s’assurer que les données transmises à l’outil ne risquent pas d’être réutilisées
dans le cadre d’autres dossiers.

L’utilisation de l’IA générative peut créer des risques pour le respect des obligations
en matière de conflits d’intérêts, étant donné que les systèmes d’intelligence artificielle
peuvent être formés ou avoir accès à des informations confidentielles provenant de plusieurs
cabinets d’avocats et de clients, ce qui peut entraîner un partage involontaire d’informations ou
des conflits d’intérêts.

LA CONSCIENCE ET L’INDÉPENDANCE
L’IA, en reproduisant les biais du corpus sur lequel elle a été entrainée et en tendant
à conforter les attentes de l’utilisateur, est susceptible de dégrader la qualité
de la réponse donnée et de priver l’avocat de l’indépendance intellectuelle
dont il ne doit jamais se départir.

Les avocats qui s’appuient sur de tels outils sans esprit critique risquent
d’intérioriser ces biais, ce qui pourrait influencer leur conduite et nuire à leur devoir
de fournir des conseils avisés.

Un autre risque qui se pose dans ce contexte est la dépendance excessive à l’égard
RECOMMANDATION
des résultats, qui peut conduire à une « complaisance vis-à-vis de l’automatisation »
et à la substitution de la décision humaine par des conclusions automatisées.
Lorsqu’une IAG propose une straté-
gie de défense, l’avocat analyse                    Ce risque est amplifié lorsque le contrôle de la qualité et la vérification de l’exactitude
la suggestion, la confronte à son                   des résultats sont insuffisants et que l’analyse juridique indépendante effectuée
expérience et à la jurisprudence, et                par l’avocat l’est également.
ne retient la proposition que si elle
est conforme à ses convictions et                   Cela peut aussi conduire à une dépendance à l’égard des (rares) fournisseurs
à l’intérêt du client.                              d’outils d’intelligence artificielle de qualité et de leurs avis juridiques5.

Les avocats doivent rester pleinement responsables du travail effectué pour leurs clients
et conserver leur libre arbitre, leur esprit critique et leur autonomie dans l’analyse
et la prise de décision.

L’IAG ne doit jamais se substituer à l’avocat qui reste responsable des choix et
des conseils qu’il prodigue.

5. Le guide du CCBE sur l’utilisation de l’intelligence artificielle générative par les avocats, octobre 2025

INFORMATION
SUR L’USAGE DE L’IA
L’INFORMATION DES CLIENTS ............................................................................................ 34
L’INFORMATION AU SEIN DU CABINET............................................................................ 36
L’INFORMATION DES MAGISTRATS ................................................................................... 36
SYNTHÈSE DES BONNES PRATIQUES................................................................................. 36

INFORMATION SUR L’USAGE DE L’IA
Une transparence totale pourrait être de nature à limiter l’indépendance technique de
l’avocat, qui doit rester souverain dans le choix des moyens qu’il met en œuvre pour réaliser
sa prestation.

L’INFORMATION DES CLIENTS

L’information des clients sur l’usage de l’IA par l’avocat
La question de la transparence dans l’usage de l’IA par l’avocat doit être guidée par la relation
de confiance avec le client1.

Certains estiment que l’utilisation d’outils d’IA par les avocats est comparable à l’utilisation
des bases de données et de jurisprudence, et qu’il n’est donc pas nécessaire pour les avocats
d’en informer systématiquement leurs clients.

D’autres pensent que le principe de loyauté implique d’informer le client sur les moyens utilisés
pour atteindre les objectifs fixés2.

C’est à l’avocat de décider s’il informe son client de l’utilisation d’outils d’IA pour traiter un dossier,
en fonction du contexte, de la nature du dossier et des attentes du client. Parfois, la relation
commandera de partager l’information, d’autres fois elle rendra ce partage inutile.

Il est toutefois pertinent d’informer le client lorsque celui-ci interroge l’avocat sur ses pratiques
de travail, ou lorsque les données du client sont utilisées pour entraîner un système d’IA interne
au cabinet : dans ce cas, le consentement du client doit être obtenu.

Par ailleurs, lorsque des robots conversationnels3 sont utilisés par un avocat pour répondre
directement à des questions générales posées par des clients actuels ou potentiels, il convient
d’indiquer clairement qu’il s’agit d’un système d’IA et non d’un être humain.

Enfin, il est important de souligner que l’information donnée au client ne limite pas la
responsabilité de l’avocat.

1. Hélène Laudic-Baron, Vice-présidente du CNB, « Les enjeux du recours à l’IA à l’égard du respect des règles déontologiques de la profession
d’avocat », L’Observateur de Bruxelles, 2024/3, n° 137.
2. Christiane Féral-Schuhl, ancienne Présidente du CNB, lors de la Grande Rentrée des avocats du 18 octobre 2024 : « La transparence est
un principe fondamental de l’éthique professionnelle du barreau ; il n’est pas question pour l’avocat d’utiliser l’IA sans que cela soit fait
en toute transparence à l’égard des clients et à l’égard de ses collègues. »
Union internationale des avocats (UIA) : « L’avocat maintient une communication transparente avec ses clients, en les informant de l’utilisation
qu’il fait des systèmes d’IA, des finalités de cette utilisation et des précautions prises. En tout état de cause, l’avocat veille à ce que la stratégie
de chaque dossier qu’il prend en charge pour son client et sa mise en œuvre soient déterminées et réalisées par lui-même et non par l’IA,
étant entendu que le jugement professionnel ne peut être délégué à l’IA. En outre, si les informations et les dossiers du client doivent être
utilisés pour entraîner un système d’IA, le client doit en être informé et son consentement doit être obtenu. »
3. Le terme robot conversationnel (en anglais, chatbot ou plus rarement chatterbot) désigne plus particulièrement un agent conversation-
nel simple conçu pour automatiser un ensemble relativement restreint de tâches répétitives, par exemple afin d’assurer la première ligne
d’un service à la clientèle.

La Cour de justice de l’Union européenne, dans son arrêt du 15 janvier 2015 (affaire C-537/13),
a jugé abusive la clause limitative de responsabilité de l’avocat à l’égard d’un client
consommateur.

RECOMMANDATION

L’avocat pourrait intégrer dans sa convention d’honoraires une clause rédigée en ces termes :
« Pour le traitement du dossier, l’Avocat peut utiliser, de manière ponctuelle et encadrée,
des outils d’intelligence artificielle, notamment pour l’assister dans la recherche juridique,
l’analyse de documents ou la préparation de projets d’actes.
Le Client est informé que ces outils n’interviennent qu’à titre d’assistance technique.
Ils ne remplacent en aucun cas l’analyse, le raisonnement et le jugement professionnels
de l’Avocat, qui restent exclusivement humains. L’Avocat conserve l’entière maîtrise
et la responsabilité de l’ensemble des travaux réalisés.
L’Avocat veille à utiliser ces outils dans le respect du secret professionnel, des règles
déontologiques de la profession d’avocat et de la règlementation applicable en matière
de protection des données personnelles. Aucune information confidentielle ou sensible
ne sera transmise à un outil ne présentant pas des garanties suffisantes de
confidentialité. »

L’information des clients sur leur usage de l’IA
Il est recommandé à l’avocat d’informer le client sur les risques qu’il y aurait à ce qu’il soumette
à un outil d’intelligence artificielle les documents, analyses, consultations ou travaux élaborés
par l’avocat. Ces productions sont soumises au secret professionnel qui risquerait d’être
compromis par l’utilisation d’une IA qui n’en garantirait pas le respect.

D’autre part, la non-anonymisation de ces productions serait susceptible d’exposer le client
à des poursuites en responsabilité civile ou pénale engagées par les personnes citées
si ces productions étaient utilisées par l’IA.

Enfin, l’usage d’outils d’IA pour interpréter ou compléter les travaux de l’avocat est susceptible
d’introduire des erreurs ou des interprétations inexactes qui pourraient être préjudiciables
au dossier.

L’INFORMATION AU SEIN DU CABINET
La transparence dans l’utilisation de l’IAG s’applique également à l’intérieur du cabinet : entre
associés, entre associés et collaborateurs, et aussi avec le personnel du cabinet en veillant
« à communiquer clairement à l’ensemble de ses membres les modalités et les finalités
de l’utilisation des outils d’IAG, notamment au regard de leurs risques inhérents et de leurs
risques en matière de confidentialité. [...] Autrement dit, cette communication doit permettre
à chacun des membres du cabinet de savoir quand et comment les outils d’IAG peuvent être
utilisés au sein du cabinet et comprendre les implications de leur utilisation. »4

Il est recommandé de mettre en place une charte d’usage de l’IA, de communiquer les bonnes
pratiques à l’ensemble des collaborateurs et de documenter les processus liés à l’utilisation
de ces technologies.

L’INFORMATION DES MAGISTRATS
L’avocat ayant nécessairement vérifié, relu et corrigé les réponses générées par l’IAG,
les documents qu’il adresse à la juridiction doivent être de la même qualité que s’il n’y avait
pas eu de recours à l’IAG.

Dans ces conditions, aucune information spécifique n’a à être donnée à la juridiction,
aucune règle n’imposant à l’avocat d’indiquer quels sont les moyens humains, technologiques
ou documentaires qu’il a utilisés pour l’élaboration de son dossier.

SYNTHÈSE DES BONNES PRATIQUES
Quel que soit le degré d’information du client pour l’usage de l’IA, l’avocat doit toujours
protéger les données du client.
Lorsque le client interroge l’avocat sur ses pratiques de travail, ce dernier doit l’informer
de l’usage d’une IAG.
Lorsqu’ils utilisent des robots conversationnels pour répondre à des questions générales
posées par des clients actuels ou potentiels, les avocats doivent indiquer clairement
qu’il s’agit d’un système d’IA.
En interne, le cabinet met en place une charte d’usage de l’IA, communique les bonnes
pratiques à l’ensemble des collaborateurs et documente les processus liés à l’utilisation
de ces technologies.

4. David Lévy, avocat au barreau de Paris, chargé d’enseignement à l’Université Paris Dauphine-PSL : « Avocats : utiliser déontologiquement
les outils d’intelligence artificielle générative », Livre blanc Septeo, décembre 2024.

HONORAIRES
(LOI DU 31 DÉC. 1971,
ART. 10 ET RIN, ART. 11)

HONORAIRES (LOI DU 31 DÉC. 1971,
ART. 10 ET RIN, ART. 11)
L’article 10, alinéa 4, de la loi du 31 décembre 1971 dispose que les honoraires tiennent compte,
selon les usages, de la situation de fortune du client, de la difficulté de l’affaire, des frais exposés
par l’avocat, de sa notoriété et des diligences de celui-ci.

L’article 11 du RIN ajoute que la rémunération de l’avocat est fonction, notamment,
de chacun des éléments suivants, conformément aux usages :
le temps consacré à l’affaire,
le travail de recherche,
la nature et la difficulté de l’affaire,
l’importance des intérêts en cause,
l’incidence des frais et charges du cabinet auquel il appartient,
sa notoriété, ses titres, son ancienneté, son expérience et la spécialisation dont il est titulaire,
les avantages et le résultat obtenus au profit du client par son travail, ainsi que le service
rendu à celui-ci,
la situation de fortune du client.

L’utilisation de l’IA peut impacter le montant des honoraires dans le sens de la réduction
ou de l’augmentation : « La réduction des honoraires en raison du gain de temps permis par
l’IA et l’augmentation des honoraires en raison des coûts associés à son utilisation. »1

Les honoraires doivent être établis de manière équilibrée et transparente, en tenant compte du
temps gagné grâce à l’IA, des coûts de création, de formation et d’utilisation de la technologie,
ainsi que de la responsabilité de l’avocat pour le contenu généré par l’IA.

La convention d’honoraires, qui reste obligatoire, joue un rôle central pour permettre à l’avocat
et au client de s’accorder sur les pratiques et conditions de facturation.

La Charte des principes essentiels de l’avocat européen et le code de déontologie des avocats
européens précisent que les honoraires doivent rester justes, prévisibles et proportionnés
au service rendu, même lorsque l’IA intervient dans le processus de travail, afin de préserver
la confiance du client et le respect des règles professionnelles2.

L’American Bar Association précise que la règle exigeant des honoraires raisonnables s’applique
également à l’utilisation de l’IA.

L’Union internationale des avocats (UIA) recommande que les avocats déterminent
les honoraires de manière équilibrée et transparente vis-à-vis du client, en tenant compte
du gain de temps permis par l’IA, des coûts liés à sa création, à son entraînement et à son
utilisation, et du fait que l’avocat porte la responsabilité du contenu généré par l’IA ou avec
l’aide de l’IA3.

1. Hélène Laudic-Baron, Vice-présidente du CNB, « Les enjeux du recours à l’IA à l’égard du respect des règles déontologiques de la profession
d’avocat », L’Observateur de Bruxelles, 2024/3, n° 137.
2. Charte des principes essentiels de l’avocat européen et code de déontologie des avocats européens.
3. Union internationale des avocats, Directives sur l’utilisation des systèmes d’intelligence artificielle par les avocats, Congrès de Paris,
30 octobre 2024 [en anglais].

CONCLUSION

CONCLUSION
L’IA, bien encadrée, augmente la capacité des avocats à délivrer un service efficace et pertinent.
Mais elle n’exonère jamais l’avocat de ses devoirs déontologiques : secret, RGPD, compétence,
diligence, prudence, indépendance, absence de conflit d’intérêts, transparence et honoraires
raisonnables.

Comme le rappelle Hélène Laudic-Baron, Vice-présidente et responsable du groupe de travail
IA du CNB : « La déontologie et la responsabilité restent des atouts concurrentiels inégalables.
Ainsi, l’avocat augmenté par les outils d’IA reste le seul interlocuteur de confiance tant dans
le conseil que dans l’accompagnement juridique. »

Pour aller plus loin, les sources citées dans le rapport :

Guide de bonnes pratiques dans l’utilisation des systèmes d’intelligence artificielle
générative, CNB, 1re édition, septembre 2024.
Le guide du CCBE sur l’utilisation de l’intelligence artificielle générative par les avocats,
octobre 2025.
Grille d’auto-évaluation permettant de guider les avocats dans le choix des logiciels
juridiques augmentés par une ou plusieurs couches d’intelligence artificielle générative,
CNB, 1re édition, juin 2025.
David Lévy, avocat au barreau de Paris, chargé d’enseignement à l’Université Paris
Dauphine-PSL : « Avocats : utiliser déontologiquement les outils d’intelligence artificielle
générative », Livre blanc Septeo, décembre 2024.
Hélène Laudic-Baron, Vice-présidente du CNB, « Les enjeux du recours à l’IA à l’égard du
respect des règles déontologiques de la profession d’avocat », L’Observateur de Bruxelles,
2024/3, n° 137.
Christiane Féral-Schuhl, intervention lors de la Grande Rentrée des avocats du 18 octobre 2024.
Union internationale des avocats, Directives sur l’utilisation des systèmes d’intelligence
artificielle par les avocats, Congrès de Paris, 30 octobre 2024 [en anglais].
Barreau de Paris : Livre blanc sur l’IA
Guide du Conseil consultatif conjoint de déontologie de la relation magistrat-avocat (CCC).

ANNEXE
Liste des bonnes pratiques déontologiques
adoptées par le Conseil consultatif conjoint
de déontologie de la relation magistrat-avocat (CCC)................................................. 48

ANNEXE

LISTE DES BONNES PRATIQUES DÉONTOLOGIQUES
ADOPTÉES PAR LE CONSEIL CONSULTATIF
CONJOINT DE DÉONTOLOGIE DE LA RELATION
MAGISTRAT-AVOCAT (CCC)

1. Comprendre le fonctionnement des différents outils d’IAG, leur niveau de sécurité ; connaître
le cadre juridique applicable (obligations en matière de respect de la vie privée, de la propriété
intellectuelle et des droits d’auteur) ; se former spécifiquement à la déontologie en matière
de recours à l’IA générative pour mieux appréhender les risques de biais, les limites et
les usages éthiques de ces outils.
2. Le recours à l’IAG ne doit pas se substituer à l’expertise humaine ; tout usage de l’IAG
sans aucune relecture critique doit être exclu.
3. Vérifier l’exactitude des informations recueillies.
4. Exclure l’introduction de toute donnée personnelle ou confidentielle dans un outil non
sécurisé ; plus généralement, se renseigner sur la souveraineté des outils utilisés.
5. Informer les justiciables des risques juridiques et éthiques concernant l’introduction
de données personnelles ou de documents couverts par le secret dans un outil d’IAG
non souverain et libre d’accès.
6. Utiliser les outils d’IAG de manière raisonnée et maîtrisée afin de limiter leur empreinte
environnementale.
7. Favoriser des échanges réguliers entre les juridictions et les barreaux pour assurer
une compréhension partagée des outils utilisés.

REMERCIEMENTS
Le Conseil national des barreaux remercie vivement toutes les personnes ayant contribué à
ce guide :

Les membres élus de la commission des règles et usages :
Bruno BLANQUER, Président
Frédérique MOREL, vice-présidente
Juliette SCHWEBLIN, vice-présidente
Hélène LAUDIC-BARON
Sophie ANDRIEU
Agnès BLOISE
Audrey CHEMOULI
Brice COTTERET
Valentine GUIRIATO
Guillaume ISOUARD
Simon LAMBERT
David LEVY
Yanick LOUIS-HODEBAR
Karine THIEBAULT
Alexis WERL
Thierry TROIN
Frédéric NAQUET

Les experts de la commission des règles et usages :
Laurence JUNOD-FANGET
Dominique PIAU
Jean-François BRUN
Thomas CHARAT
Dominique de GINESTET
Frédéric KIEFFER
Joël MORET-BAILLY
Karine RIVOALLAN
Delphine PUJOS
Jean-Charles NEGREVERGNE
Jean VILLACEQUE

Les salariés du Conseil national des barreaux :
Géraldine CAVAILLE
Laurence DUPONT
Guillaume LHUILLIER

LE CONSEIL NATIONAL DES BARREAUX
EST À VOTRE ÉCOUTE

Par téléphone au 01 53 30 85 60
de 8 h 30 à 19 h 00
Par courrier électronique :
cnb@cnb.avocat.fr

Sur les réseaux sociaux

Au siège
180 boulevard Haussmann - 75008 Paris

## Collège de déontologie des avocats au Conseil d'État et à la Cour de cassation: recommandation n° 2026-01 relative à l'intelligence artificielle (2 avril 2026)

**Source.** Publisher: Collège de déontologie auprès de l'Ordre des avocats au Conseil d'État et à la Cour de cassation. Title: Recommandations du collège de déontologie des avocats au Conseil d'Etat et à la Cour de cassation du 2 avril 2026 relative à l'Intelligence artificielle, N°2026-01. URL: https://www.ordre-avocats-cassation.fr/sites/default/files/Recommandation%20n%C2%B02026-01%20-%20L'intelligence%20artificielle.pdf Edition / in-force date: 2 avril 2026. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: 60056cc96b11a5e22b35d554914fd5da7a8ea7903533fd041af8a61ff4a0d656. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: non-binding recommendation of the collège de déontologie; applies to avocats au Conseil d'État et à la Cour de cassation.

Recommandations du collège de déontologie des avocats au Conseil d’Etat et à la
Cour de cassation du 2 avril 2026 relative à l’Intelligence artificielle

N°2026-01

Vu l’ordonnance n° 2022-544 du 13 avril 2022 relative à la déontologie et à la discipline
des officiers ministériels et notamment son article 3,
Vu le décret n° 2022-545 du 13 avril 2022 relatif aux collèges de déontologie des
officiers ministériels et notamment son article 2,
Vu l’article 57 du règlement professionnel des avocats au Conseil d’Etat et à la Cour de
cassation,
Le collège de déontologie, après en avoir délibéré, émet les recommandations suivantes.

L'intelligence artificielle générative (IAG) connaît une rapide et forte croissance
d’usage, notamment dans le secteur juridique.
L’avocat aux Conseils doit donc veiller à confronter chaque cas d’usage de
l'intelligence artificielle générative à ses obligations déontologiques, qui, si elles ne
comportent à ce jour aucune obligation propre à ces usages, ont néanmoins
naturellement vocation, par leur généralité, à les couvrir. Ces règles déontologiques
s’appliquent à cet égard en sus des dispositions spécifiques issues notamment du
Règlement européen sur l'intelligence artificielle (AI Act) et du Règlement général sur
la protection des données (RGPD).
La présente recommandation, qui s’appuie notamment sur les travaux déjà
réalisés par les autres professions juridiques, par le Conseil consultatif conjoint de
déontologie de la relation Magistrats-Avocats, ainsi que ceux réalisés par un groupe de
travail dédié au sein de l’Ordre, a pour objet d’accompagner les avocats aux Conseils
dans cette démarche, en signalant les principaux points de vigilance en la matière et en
formulant quelques recommandations de bonnes pratiques.
L’ensemble des usages possibles de l’IA soulève de nombreuses questions
déontologiques.

Pour reprendre les titres du code de déontologie des avocats aux Conseils,
l’usage de l’intelligence artificielle peut notamment exercer une influence sur le respect,
par l’avocat aux Conseils, des règles relatives au secret professionnel, à l’indépendance
et à l’exigence de qualité, ainsi qu’aux relations avec les juridictions et aux relations
avec les clients et leurs représentants.
Compte tenu du caractère à la fois nouveau et évolutif de la matière, cette
recommandation constitue une première approche d’ordre général qui sera appelée à être
révisée régulièrement pour tenir compte des retours d’expériences tant des juridictions
que des cabinets d’avocats aux Conseils.

IA ET SECRET PROFESSIONNEL

-   Confidentialité

S’agissant du secret professionnel, les règles applicables en matière de
déontologie des AAC sont fixées par les articles 12 et suivants du code de déontologie.
Le développement de l’IAG soulève aujourd’hui des questions quant à l’application de
ces règles.
Les atteintes à la confidentialité des données peuvent résulter d’une potentielle
réutilisation de données transmises par l’auteur de la requête au fournisseur de l’IAG.
Le Collège estime qu’il y a lieu de préciser la portée de l’obligation de secret
professionnel en matière d’utilisation de l’IA.
Le Collège estime que ne méconnaît pas le secret professionnel le fait d’utiliser
l’IA pour obtenir des réponses ou des éléments de réponses à des questions juridiques
posées, abstraitement, dans un dossier.
Concrètement, ne méconnait pas le secret professionnel le fait de demander à
l’IA l’état de la jurisprudence ou une argumentation sur un point juridique donné, ou le
fait de lui demander de rédiger des développements sur une telle question, posée
abstraitement.
En revanche, des données non anonymisées ne sauraient être transmises à une
IA ouverte, c’est-à-dire celle dans laquelle un espace ne serait pas exclusivement dédié
au cabinet, dans la mesure où le risque de réutilisation et de divulgation de ces données
serait très important.
Plus largement, un avocat aux Conseils qui, dans le cadre de l’utilisation d’une
intelligence artificielle, fournirait des renseignements non publics qui permettraient
d’identifier son client ou le dossier correspondant méconnaîtrait le secret professionnel.
L’avocat aux Conseils, qui doit veiller à avoir de l’IAG un usage proportionné
à l’objectif recherché, doit donc, le cas échéant, avoir recours aux techniques de
pseudonymisation et d’anonymisation, ce qui est par ailleurs de nature à prévenir les
risques de conflits d’intérêts qui pourraient naître d’une réutilisation de données contre
les intérêts du justiciable et à l’insu de celui-ci.

Le Collège de déontologie considère que, sauf système d’IAG « fermé », c’est-à-
dire celui au sein duquel un espace est exclusivement dédié au cabinet, l’AAC qui
utilise une IA ne peut lui fournir ou lui transmettre des éléments non anonymisés
(nom des clients ou toute information permettant de les identifier, éléments de
procédure non anonymisés, etc.)

-   Recommandations générales

Le Collège estime par ailleurs opportun de formuler des recommandations
générales qui suivent à l’attention des avocats aux Conseils.

Le Collège de déontologie préconise en outre les mesures suivantes :
• Evaluer les outils d’IA générative afin d’opter pour des solutions d’IAG
offrant une protection avancée des données et du secret professionnel :
-   avant de choisir un outil d’IAG, vérifier minutieusement sa conformité
aux standards de confidentialité et de sécurité des données ;
-   examiner les conditions d’utilisation pour comprendre la gestion des
données fournies à l’outil ;
-   vérifier qu’il respecte le règlement sur l’intelligence artificielle (RIA)
et le règlement sur la protection des données (RGPD).

• Alerter les collaborateurs et salariés du cabinet sur les risques liés à
l’usage des IAGs quant à la confidentialité et la protection des données.

IA INDEPENDANCE ET EXIGENCE DE QUALITE

1°) Les dispositions du code de déontologie, qui sont relatives à l’exigence de
qualité de l’avocat aux Conseils, imposent à celui-ci de maintenir le niveau requis par
la nature de ses missions et de ne pas accepter un dossier s’il ne peut y apporter les
diligences nécessaires à la défense des intérêts qui lui sont confiés (articles 38 et 39).
L’avocat aux Conseils est maître de la procédure qu’il conduit. Il est libre de
choisir, dans l'intérêt de son client et sous sa responsabilité, les moyens susceptibles
d'être soumis à la juridiction. Son indépendance exclut qu'il puisse faire l'objet de
mesures de contrôle ou d'injonctions dans l'accomplissement de sa mission (article 31
du code de déontologie).
Le Collège de déontologie considère qu’une obligation d’utiliser l’IA ne saurait
être imposée à l’avocat aux Conseils, dans la mesure où il demeure et doit demeurer
maître de la rédaction des moyens qu’il met en œuvre.
En revanche, lorsqu’il fait le choix d’utiliser l’IA, l’avocat aux Conseils doit
non seulement maîtriser l’outil lui-même, mais également les enjeux et conséquences
de son utilisation, en particulier pour la confidentialité et pour la fiabilité des résultats.
En d’autres termes, l’exigence de qualité impose à l’avocat aux Conseils qui utilise une
IAG de s’assurer qu’elle remplit les conditions permettant de garantir le respect des
obligations déontologiques des AAC, et notamment le secret professionnel.
Il est donc opportun de former les avocats aux Conseils à l’IA, tant pendant leur
parcours au sein de l’IFRAC que dans le cadre de la formation continue. Il en est de
même pour les collaborateurs et assistants des avocats aux Conseils.

Le Collège de déontologie considère que :
• L’avocat aux Conseils doit se former ainsi que former ses collaborateurs
à comprendre, utiliser et maîtriser les IA afin d’en faire un usage
permettant d’obtenir le meilleur résultat possible dans le respect de ses
obligations déontologiques et professionnelles ;
• Des formations à l’IA au bénéfice des avocats aux Conseils, tant pendant
l’IFRAC que dans le cadre de la formation continue, des collaborateurs
des avocats aux Conseils et de leurs assistants, pourraient utilement être
mises en place.

2°) Les dispositions du code de déontologie, qui sont relatives à l’exigence de
qualité de l’avocat aux Conseils, imposent à l’avocat aux Conseils, s’il utilise l’IA, de
toujours en vérifier et en contrôler les résultats afin de maintenir la qualité de ses
prestations et éviter les inconvénients qu’elles peuvent présenter (biais algorithmiques,
manque d’actualisation des données, « hallucinations », inadaptation à la mission
spécifique de l’avocat aux Conseils).

Il doit également s’assurer que l’usage de l’IA n’est pas, en particulier, de nature
à compromettre les intérêts du client.

Le Collège de déontologie est d’avis que, tenu d’une exigence de qualité, l’avocat
aux Conseils qui utilise l’IA et autorise ses collaborateurs à utiliser l’IA doit
toujours vérifier et contrôler les résultats obtenus.
Maître de l’argumentation soulevée, l’avocat aux Conseils doit conserver, en
toute occurrence et sous sa responsabilité, la maîtrise de la rédaction de ses
écritures.

3°) Aucune raison ne justifie que le recours à l’IA décharge, d’une quelconque
manière, l’avocat aux Conseils de ses obligations déontologiques et de sa responsabilité
professionnelle à l’égard de ses clients et des juridictions devant lesquelles il les
représente.
Il y a donc lieu de retenir qu’en cas d’usage de l’IA, l’avocat aux Conseils
engage sa responsabilité de la même manière, qu’il ait ou non eu recours à l’IA dans
l’accomplissement de sa mission.

Le Collège de déontologie est d’avis que l’avocat aux Conseils engage sa
responsabilité de la même manière, qu’il ait ou non eu recours à l’IA dans
l’accomplissement de sa mission.

IA ET RELATIONS AVEC LES JURIDICTIONS

La qualité des relations avec les juridictions revêt, pour les avocats au Conseil
d’Etat et à la Cour de cassation, officiers ministériels qui constituent le barreau
spécialisé près ces cours suprêmes, une importance fondamentale.
L’article 21 du code de déontologie rappelle ainsi que « le respect dû aux cours
suprêmes et à toutes les juridictions s'exprime, pour l'avocat au Conseil d'Etat et à la
Cour de cassation, par des exigences de diligence, de courtoisie, de délicatesse, de
modération et de loyauté. »
L’article 22 du même code consacre une obligation de modération de l’avocat
aux Conseils dans ses expressions écrite et orale, et, dans son article 23, limite les
possibilités de transmettre des pièces issues d’un dossier pénal, y compris à son client.
Ces articles renforcent les règles qui pèsent sur l’avocat aux Conseils qui utilise
l’IA, notamment en matière de qualité.
Si une obligation générale d’information des magistrats sur l’utilisation de
l’IAG n’est, à l’heure actuelle, pas envisagée, le Conseil consultatif conjoint de la
relation magistrats-avocats préconise de façon générale de « favoriser des échanges
réguliers entre les juridictions et les barreaux pour assurer une compréhension
partagée des outils utilisés. »1
Le Collège de déontologie, en considération de ce que les avocats aux Conseils,
les membres du Conseil d’Etat et ceux de la Cour de cassation ont en commun et mettent
en œuvre une technique spécifique, encourage une réflexion sur ce que pourraient être
des lignes directrices communes.
Lorsqu’il use de l’intelligence artificielle, l’avocat aux Conseils, tenu d’une
exigence de qualité, doit contrôler étroitement la qualité du travail ainsi effectué.
L’avocat aux Conseils, qui demeure seul responsable de ses mémoires, répond de cet
usage comme de tous les moyens mis en œuvre aux fins d’accomplir sa mission.
Le Collège de déontologie considère que cette obligation est rendue d’autant
plus impérieuse par l’obligation de loyauté à laquelle l’avocat aux Conseils est tenu à
l’égard des juridictions devant lesquelles il représente les justiciables.

1 La Charte d’utilisation de l’intelligence artificielle au sein de la juridiction administrative (https://www.conseil-etat.fr/qui-

sommes-nous/deontologie/charte-d-utilisation-de-l-intelligence-artificielle-au-sein-de-la-juridiction-administrative) et le
rapport      «       Préparer      la      Cour      de     cassation       de      demain       »,      publiés     en     2025
(https://www.courdecassation.fr/files/files/Publications/IA%20-%20Rapport%202025/Rapport_IA_2025_Web.pdf)                     ne
comprennent pas de développements spécifiques en ce sens ; V. aussi : le rapport du CNB adopté lors de l’assemblée générale
des 12 et 13 mars 2026 : « L’avocat ayant nécessairement vérifié, relu et corrigé les réponses générées par l’IAG, les documents
qu’il adresse à la juridiction doivent être de la même qualité que s’il n’y avait pas eu de recours à l’IAG. Dans ces conditions,
aucune information spécifique n’a à être donnée à la juridiction, aucune règle n’imposant à l’avocat d’indiquer quels sont les
moyens humains, technologiques ou documentaires qu’il a utilisés pour l’élaboration de son dossier. »

Le Collège de déontologie est d’avis que l’exigence de vérifier et contrôler les
résultats obtenus à l’aide de l’IA qui pèse sur l’avocat aux Conseils, tenu d’une
exigence de qualité, est rendue d’autant plus impérieuse par la loyauté qu’il doit
aux juridictions devant lesquelles il représente les justiciables.
Le Collège de déontologie encourage par ailleurs des échanges réguliers entre
l’Ordre des avocats aux Conseils, d’une part, le Conseil d’Etat et la Cour de
cassation, d’autre part, et ce, afin notamment d’assurer une compréhension
partagée des outils utilisés, d’identifier les évolutions souhaitables des règles
déontologiques et professionnelles et, le cas échéant, d’envisager, dans la mesure
du possible, des lignes directrices communes.

IA ET RELATIONS AVEC LES CLIENTS ET LEURS REPRESENTANTS

Une grande partie des règles déontologiques s’appliquant aux avocats aux
Conseils a vocation à régir, notamment, les relations avec les clients ou les
correspondants. L’avocat aux Conseils doit faire preuve « à l’égard de ses clients de
compétence, de dévouement, de diligence et de prudence » (article 24 du code de
déontologie). Des manquements à l’exigence de qualité, au secret professionnel, à la
prévention des conflits d’intérêts ou à l’indépendance peuvent être considérés comme
des manquements aux obligations consacrées par l’article 24 précité.
Le titre VI du code de déontologie définit un certain nombre de règles
spécifiques applicables aux relations des AAC avec leurs clients et leurs représentants.
En particulier, l’article 31 du code de déontologie prévoit que « l’avocat au
Conseil d’État et à la Cour de cassation demeure en toutes circonstances
personnellement responsable des procédures qu’il conduit, des écritures qu’il produit
et des observations orales qu’il présente à la barre. Il est libre de choisir, dans l’intérêt
de son client, les moyens susceptibles d’être soumis à la juridiction saisie, sous réserve
d’aviser ce client s’il estime ne pas devoir présenter un moyen expressément demandé
par celui-ci. »
En matière d’utilisation de l’IAG, ces différentes règles peuvent revêtir une
portée particulière.
En ce qu’elle peut conduire à traiter un grand nombre de données personnelles,
l’IA est susceptible de méconnaître le RGPD.
L’utilisation de l’IA pour effectuer une recherche juridique ou générer des
développements abstraits, n’impliquant la transmission d’aucune donnée factuelle
relative au dossier traité, ne semble pas relever de la protection des données
personnelles. A l’inverse, la transmission à une IA de données personnelles issues du
dossier justifie l’application du RGPD et de ses principes.
Ainsi par exemple, le principe de minimisation implique que les données
utilisées soient sélectionnées et « nettoyées » afin que ne soient utilisées que les données
personnelles utiles. Les exigences relatives à la durée de conservation des données
personnelles par les outils d’IA doivent également être respectées, notamment en cas
d’usage d’IA n’effaçant pas immédiatement les données transmises.
La CNIL recommande ainsi que « Lorsque des données personnelles servent à
l’entraînement d’un modèle d’IA et sont potentiellement mémorisées par celui-ci, les
personnes concernées doivent être informées. »2

2         https://www.cnil.fr/fr/ia-et-rgpd-la-cnil-publie-ses-nouvelles-recommandations-pour-accompagner-une-innovation-
responsable#:~:text=Lorsque%20des%20donn%C3%A9es%20personnelles%20servent,personnes%20et%20des%20contrain
tes%20op%C3%A9rationnelles.

Le Collège de déontologie est d’avis que les avocats aux Conseils qui
utiliseraient des IA conservant tout ou partie des données personnelles transmises
doivent donc – lorsque cette pratique est autorisée – préalablement en informer leurs
clients.

Le Collège de déontologie est d’avis que les règles issues du RGPD s’appliquent
en cas de transmission, par un avocat aux Conseils utilisant l’IA, de données
personnelles relatives à un dossier. Notamment, les AAC doivent :
-   informer leur client de l’utilisation des données ;
-   s’assurer que la politique de conservation des données de l’IA utilisée
permet de respecter le RGPD.

PRINCIPE D’ACTUALISATION REGULIERE

En matière d’IA, les technologies et les systèmes évoluent rapidement. Le
Collège de déontologie estime qu’il serait opportun qu’il soit amené à se prononcer
régulièrement sur les aspects déontologiques des évolutions technologiques à venir.

Au regard de l’évolution rapide des technologies et des systèmes d’IA, le Collège
de déontologie considère qu’il serait opportun qu’il soit saisi régulièrement des
problématiques déontologiques posées par les usages présents et à venir de l’IA
dans l’exercice, par l’avocat aux Conseils, de ses missions, afin d’être en mesure
d’actualiser, en temps utile, les présentes recommandations.

## CNB guide pratique « Utilisation des systèmes d'intelligence artificielle générative » (1re édition, septembre 2024)

**Source.** Publisher: Conseil national des barreaux (CNB). Title: Utilisation des systèmes d'intelligence artificielle générative (Groupe de travail Intelligence Artificielle). URL: https://cnb.avocat.fr/medias/cnb-guidepratique-utilisation-systemes-iag-2024-68f7b1d86e4570.98487114.pdf Edition / in-force date: 1ère Édition Septembre 2024. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: 65d75ff4851b8e85329480f4ab2e4bdc22e1de68f15e538e183f1f6d8b092797. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: non-binding guidance.

Groupe de travail                1ère Édition
Intelligence Artificielle   Septembre 2024

UTILISATION DES SYSTÈMES
D’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE

SOMMAIRE

INTRODUCTION ................................................................................................................... 4

COMPRENDRE L’INTELLIGENCE ARTIFICIELLE GÉNÉRATIVE (IAG) .............. 8
Les conceptions de l’IA.............................................................................................................. 8
L’architecture de l’intelligence artificielle générative (IAG)........................................ 11

LES CAS D’USAGE
ET LES RISQUES DE L’INTELLIGENCE ARTIFICIELLE GÉNÉRATIVE .............. 18
Des exemples de cas d’usage................................................................................................ 18
Les risques de l’IAG.................................................................................................................. 19

UTILISER L’INTELLIGENCE ARTIFICIELLE GÉNÉRATIVE
DANS LE CADRE DE SON ACTIVITÉ PROFESSIONNELLE................................. 26
Formuler une requête.............................................................................................................. 27
Évaluer, améliorer et utiliser le résultat généré.............................................................. 33
Se former à l’utilisation de l’IAG......................................................................................... 35

RÉFÉRENCES ....................................................................................................................... 38

Cliquez sur cette icône pour revenir directement au sommaire
et naviguer facilement à travers le guide

INTRODUCTION
L’article 3-1) du règlement européen no 2024/1689 du 13 juin 2024 sur l’intelligence artificielle
définit l’intelligence artificielle générative (IAG) comme :

« système d’intelligence artificielle» (système d’IA), « […] un système automatisé
qui est conçu pour fonctionner à différents niveaux d’autonomie et peut faire preuve
d’une capacité d’adaptation après son déploiement, et qui, pour des objectifs explicites
ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de générer des sorties
telles que des prédictions, du contenu, des recommandations ou des décisions qui
peuvent influencer les environnements physiques ou virtuels »

Dans son rapport intitulé « IA : Notre ambition pour la France1 », remis au président de
la République le 13 mars 2024, la commission de l’intelligence artificielle, présidée par
Philippe Aghion et Anne Bouverot, remarquait que : « […] ce qui est nouveau avec l’IA
générative, c’est que certains métiers de la connaissance, de la stratégie et de la créativité
(médecins, enseignants, avocats, journalistes, artistes…), autrefois perçus comme
des creusets de l’intelligence humaine, pourraient être concernés par une réduction du nombre
total d’emplois ».

Aux termes de son analyse, ce rapport estime que ce ne sont pas les métiers qui vont disparaître,
mais certaines tâches accomplies par les professionnels2.

Une étude de Goldman Sachs vient conforter cette analyse en montrant que l’IA générative
pourrait automatiser en moyenne 25 % des tâches, tous secteurs d’activité confondus
aux États-Unis. Cette part moyenne varie selon les domaines d’activité. Dans les métiers du droit,
le taux d’automatisation pourrait atteindre 44 %. Par ailleurs, l’étude montre que près de 60 %
des emplois juridiques sont susceptibles d’être complétés par l’IAG.

Ce rapport et cette étude annoncent de profondes transformations du métier d’avocat dans
les années à venir.

En effet, l’IAG constitue une avancée considérable de l’IA dans le domaine de la linguistique
et ouvre des possibilités qu’il est encore difficile de mesurer. Grâce à cette nouvelle technologie,
l’accomplissement de certaines tâches par une machine devient possible et, avec elle, des
gains de productivité (exemple : la gestion et la rédaction de courriers, de mails, la rédaction
de posts sur les réseaux sociaux, de newsletters, de blogs, la rédaction de parties
de conclusions ou de consultations, de contrats, la rédaction de clauses, la réalisation de
synthèses, la recherche, l’aide à la réflexion et la recherche de nouvelles idées, etc.).

Il apparait essentiel que les avocats s’approprient ces nouveaux outils et se familiarisent
avec eux afin de mesurer ce qu’ils peuvent leur apporter pour, in fine, les déployer dans
leur cabinet et les intégrer à leur process métier.

L’IAG présentant des bénéfices et des risques, il convient d’encadrer l’utilisation de
ces systèmes par des recommandations et des bonnes pratiques. Tel est l’objectif de ce guide.

1. AGHION (Ph.), BOUVEROT (A.) & alii, « IA : Notre ambition pour la France », rapport remis au président de la République, mars 2024, p. 43.
2. Rapport précité, p. 41 et s.

Ce guide pratique, structuré en trois parties principales, a pour but d’aider les avocats
à se familiariser avec l’intelligence artificielle générative (IAG) afin qu’ils comprennent et
intègrent cette technologie dans leur pratique professionnelle.

Ce guide débute par une explication détaillée de l’intelligence artificielle générative et vise
à éclairer les avocats sur sa conception et son fonctionnement.

Ensuite, ce guide abordera des exemples d’utilisation possibles de l’intelligence artificielle
générative et les risques associés à celle-ci. Ces éléments aideront les avocats
à prendre la mesure de ce à quoi l’IAG peut être utilisée et à mettre en lumière les défis
auxquels cette technologie les confronte.

Enfin, il s’agira dans la dernière partie de ce guide de proposer aux avocats de bonnes pratiques
et des règles de vigilance afin de leur permettre d’utiliser, pour leur pratique professionnelle,
les possibilités offertes par ces outils de manière responsable et éclairée.

COMPRENDRE L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE (IAG)
Les conceptions de l’IA.............................................................................................................. 8
L’architecture de l’intelligence
artificielle générative (IAG).................................................................................................... 11

COMPRENDRE L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE (IAG)
L’IA générative (IAG) constitue un tournant majeur dans l’histoire de l’IA.
Pour bien comprendre son architecture et les risques qu’elle induit, il est nécessaire,
au préalable, de présenter les deux conceptions de l’IA telles qu’elles résultent de l’histoire.

LES CONCEPTIONS DE L’IA
L’histoire de l’IA, qui remonte aux années 1940-1950, montre deux conceptions différentes de l’IA.

Une conception symbolique : l’homme apprend à la machine (entre 1960 et 1990).

Elle repose sur un raisonnement hypothético-déductif (et rationaliste) : « si… alors ».
L’IA suppose un jeu d’instructions programmées à l’avance par l’homme pour donner naissance
aux systèmes experts conçus pour réaliser une tâche spécifique.

Exemple : c’est ainsi que fonctionne la grande majorité des correcteurs orthographiques
que nous connaissons aujourd’hui dans les logiciels de traitement de texte, l’homme
ayant appris à la machine, au moyen d’un jeu d’instructions (système expert),
les règles grammaticales (la difficulté étant de déterminer ce qu’est une faute et comment
les classer en fautes d’orthographe, de grammaire, de style, etc.).

Une conception connexionniste ou statistique : la machine apprend toute seule (1990 à
nos jours).

Elle repose sur des réseaux de neurones artificiels, les liens entre les neurones, au travers
de leurs différentes couches, permettant à une machine d’apprendre toute seule à effectuer
certaines tâches (exemple : reconnaître un chat d’un chien sur une image). C’est ce que
l’on appelle « l’apprentissage automatique » ou « l’apprentissage machine » ou deep learning.

Exemple : la détection des visages et des objets de votre appareil photo numérique ou
de votre smartphone, la traduction, la reconnaissance vocale utilisée par les différents
assistants numériques, sans oublier les systèmes d’IAG dont nous réservons l’étude.

ARTIFICIAL NEURAL NETWORKS

Input Layer                     Hidden Layer             Output Layer

Dans le schéma ci-dessus, l’architecture du réseau de neurones est composée de :
une couche d’entrée de 2 neurones (Input Layer)
deux couches cachées de 4 neurones chacune (Hidden Layer)
une couche de résultat composée d’un neurone (Output Layer)

Un réseau de neurones imite le cerveau humain : les données fournies en entrée (Input Layer)
traversent plusieurs couches de « neurones » (Hidden Layer) avant de fournir un résultat
(Output Layer), dans notre exemple distinguer un chien d’un chat.

Dans un premier temps, il est nécessaire d’entraîner la machine.

Durant cette première phase, la machine apprend à identifier des liens statistiques
(c’est-à-dire des similarités) entre les données par un entraînement sur un large jeu de données,
les données d’apprentissage. C’est un apprentissage statistique.

Plus précisément, chaque neurone contient des paramètres qui permettent à la machine
de détecter, au moyen de calculs statistiques, des motifs récurrents (liens statistiques) dans
les données d’entraînement.

Lorsque ces données d’entraînement sont étiquetées, la machine connaît le résultat attendu :
par exemple, pour qu’une machine distingue un chien d’un chat, elle est entraînée sur
des données contenant une étiquette précisant qu’il s’agit de la photo d’un chien ou d’un chat.
Ainsi, la machine peut, au moyen d’un mécanisme de rétropropagation de l’erreur, corriger
elle-même les paramètres des neurones en cas d’erreur. Ce type d’apprentissage est dit
« supervisé » .

Pour apprendre et obtenir de bons résultats, la machine est entraînée sur de très nombreux
exemples (des milliers, voire des millions d’images), ce qui suppose deux choses :
des données produites en grand nombre, ce qui a été rendu possible avec la numérisation
de nos sociétés ;
de la puissance de calcul, soutenue notamment par l’émergence du cloud.

Dans certains cas, l’humain perfectionne l’apprentissage machine au moyen d’un système qui
ressemble beaucoup au système de récompense : si la réponse est correcte, la récompense
est octroyée, sinon, la récompense est retardée. C’est ce que l’on appelle « l’apprentissage
par renforcement ».

Dans un second temps, la machine applique ce qu’elle a appris lors de la phase d’entrainement
à des données nouvelles pour effectuer une tâche.

Il est à noter que plus un réseau est profond, c’est-à-dire plus il contient de couches cachées
(Hidden Layer), plus la machine est capable d’abstraire, c’est-à-dire de reconnaître, avec
une probabilité très élevée (97 ou 98 %), les caractéristiques d’un chien et d’un chat sur de
nouvelles données qui sont, par définition, distinctes des données d’entraînement.

EN RÉSUMÉ

À la différence de l’IA symbolique dans laquelle l’homme apprend à la machine, dans
l’IA à réseaux de neurones (connexionniste), la machine apprend toute seule à partir
d’exemples selon une logique inductive. Ainsi, l’intervention humaine se limite à s’assurer
de la qualité de l’apprentissage par la machine et que la tâche attendue est bien effectuée.
C’est ainsi que fonctionne l’IAG.

L’ARCHITECTURE DE L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE (IAG)
L’IAG est une variété d’IA qui repose sur des réseaux de neurones et
l’apprentissage machine.

Alors que l’IA est devenue très performante notamment dans le traitement
des images (exemple : la détection des visages, d’animaux ou d’objets),
l’IAG permet de faire des progrès considérables dans le domaine linguistique.

À la différence d’une IA entrainée pour distinguer un chien d’un chat, l’IAG est
capable de générer du contenu (texte, image, son, vidéo) en réponse à la requête
d’un utilisateur. Tous ces progrès ont été rendus possibles grâce à une nouvelle
architecture d’IA, c’est-à-dire un nouveau modèle d’apprentissage.

Une nouvelle architecture d’IA

Ce qui caractérise l’IAG est son modèle d’apprentissage, le « grand
modèle de langage » ou Large Language Model (LLM). Ce type de modèle
est aussi appelé « modèle de fondation » ou « modèle à usage général »
en raison de la grande variété de ses cas d’usage.

L’IAG a vu le jour grâce à une avancée technologique importante :
les trans­for­m eurs, découverts par une équipe de chercheurs de Google
en 20171.
À SAVOIR
C e s t ra n s f o r m e u r s p r é s e n t e n t l ’ a v a n t a g e d e s ’ a f f ra n c h i r d e
ChatGPT 3.5, développé par OpenAI,                 l’appren­­tissage supervisé qui repose sur l’utilisation de données
a été entraîné sur 45 pétabytes, soit              étiquetées (l’étiquetage des données étant réalisé manuellement,
45 millions de gigabytes de textes                 les jeux de données étiquetées sont moins nombreux, car très couteux).
ayant pour source notamment la                     Avec les transformeurs, il est possible d’entraîner la machine avec
base de données WebText (extraits                  des données non étiquetées qui sont disponibles en bien plus grand nombre.
de pages Web), Wikipedia, des livres               Cet entraînement dit « non supervisé » permet de faire apprendre à la machine
et publications scientifiques2. Pour               les structures de phrases pour faire émerger des modèles linguistiques.
donner un ordre de grandeur, la                    Ensuite, ce premier apprentissage est affiné au moyen d’une phase
capacité de stockage de votre                      d’entraînement supervisée, à l’aide de données étiquetées et d’une phase
ordinateur dépasse rarement                        d’apprentissage par renforcement, reposant sur un système de récompenses
quelques térabytes, soit quelques                  pour toutes les réponses correctes.
milliers de gigabytes.        2

1. A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. Gomez, Ł. Kaiser, & I. Polosukhin, “Attention is all you need”, 2017
2. Comment a été formé ChatGPT ? - ChatGPT info (chatgpt-info.fr)

Une architecture fondée sur l’attention

La grande avancée des transformeurs est « l’attention » (ou self-attention) selon laquelle
le sens d’un mot n’est compris que dans son contexte. Les transformeurs sont capables
de mettre l’attention sur le mot le plus pertinent d’une phrase en fonction des mots qui le
précèdent. Ils sont alors en mesure de comprendre que le même mot peut avoir un sens
différent selon la structure de la phrase que ce soit dans une phrase simple, mais également,
c’est une avancée importante, dans une phrase complexe :
Exemples de phrase simple : le vol du magasin a été rapporté à la police / le vol d’avion
a subi un retard
Exemples de phrase complexe : le chien a dévoré l’os, car il était affamé / le chien
a dévoré l’os, car il était délicieux
Ainsi, l’IAG apprend les mots en prenant en compte l’importance relative des mots dans leur
contexte, et ce, sur des milliards d’exemples. Elle apprend la structure des phrases pour établir
un modèle statistique capable de prédire le mot suivant. C’est ainsi que l’IAG est en mesure de
produire un contenu nouveau (texte, image, son, vidéo) distinct de ses données d’apprentissage.

L’ARCHITECTURE TRANSFORMEUR3

Output Probabilities

Softmax

Linear

Add & Norm

Feed
Forward

Add & Norm                          Add & Norm
Nx
Feed                          Multi-Head
Forward                          Attention

Add & Norm                          Add & Norm

Multi-Head                             Masked
Attention                           Multi-Head
Attention

Positional                                                                          Positional
+                                  +
Encoding                                                                            Encoding

Input                               Output
Embedding                            Embedding

Inputs                     Output (shifted right)

3. Extrait de l’article, « Attention is all you need », Vaswani & alii, 2017

Une architecture capable de prédire le mot suivant pour générer du contenu

L’IAG produit (en sortie) un texte nouveau qui, tout en étant similaire avec les données
d’apprentissage (en entrée), n’est pas identique : la création de l’IAG est le résultat du modèle
statistique né de son apprentissage.

L’IAG est un système de prédiction du mot suivant : le mot suivant est le mot le plus probable.

0     La France est un grand

Probabilité

1       La     France        est           un         grand                      pays        0,4
centre       0,05
2       La     France        est           un         grand                      foyer       0,15
acteur       0,25
leader       0,15
3       La     France        est           un         grand         pays           ...

4       La     France        est           un         grand         pays          de          la    mode

Extrait du rapport « IA : Notre ambition pour la France » précité

Si l’IAG ressemble au système de prédiction du mot suivant de votre smartphone lorsque vous
tapez un message, elle est infiniment plus perfectionnée, car elle est capable de comprendre
l’importance des mots dans une phrase.

Techniquement, le transformeur utilisé par l’IAG fonctionne selon un procédé de décomposition –
recomposition :

ENCODAGE
le transformeur décompose les phrases d’un texte
ÉTAPE 1                   en tokens
pour simplifier, admettons qu’un token correspond
à chaque mot dans une phrase

DÉCODAGE
les tokens sont ensuite recomposés
ÉTAPE 2                   par le décodeur qui génère un texte nouveau
le modèle identifie, après analyse des tokens,
les différentes probabilités de tokens suivants
et choisit le token le plus probable

Certaines applications, comme Copilot de Microsoft ou encore ChatGPT d’OpenAI, permettent
à l’utilisateur de paramétrer, dans une certaine limite, le niveau de probabilité du modèle dans
la génération du texte :
plus créatif : le système retient, dans le choix du mot suivant, des probabilités plus faibles
pour avoir de plus grandes chances de créer des idées nouvelles ;
plus précis : le système retient la probabilité la plus grande dans le choix du mot suivant,
pour une pertinence accrue ;
équilibré : le système est paramétré pour parvenir à un équilibre entre création et précision.

Il convient de ne pas confondre les tokens qui intéressent la manière dont la phrase est
décomposée numériquement, selon sa structure pour être lisible et traitée par le modèle,
des paramètres du réseau de neurones qui intéressent la manière dont le modèle a appris
à générer du contenu (texte, image, son, vidéo).

Enfin, précisons que l’IAG est par essence un système multimodal pouvant transformer
des tokens en texte, en image, en son ou en vidéo.

EN RÉSUMÉ

L’IAG se caractérise par les traits suivants, qu’il convient de toujours garder à l’esprit
lorsque vous l’utilisez :
l’IAG n’est pas une source fiable d’information : l’IAG n’est pas une encyclopédie
ni un moteur de recherche, mais un système permettant de générer du contenu sans
aucune assurance de sa fiabilité ;
l’IAG ne comprend pas la signification des mots, des images et des sons qu’elle
génère :
l’IAG, parce qu’elle est capable de générer du texte, donne l’impression qu’elle
comprend le sens du texte qu’elle génère. Cette impression est trompeuse,
et il faut prendre garde à ne pas humaniser la machine ;
c’est l’humain qui donne une signification au résultat généré par l’IAG.
Ainsi, la signification du résultat généré par l’IAG, qu’il s’agisse d’un texte,
d’une image ou d’un son, est de la responsabilité de l’humain ;
seul l’humain possède du bon sens pour apprécier les résultats générés, l’IAG
en est totalement dépourvue.
l’IAG peut générer des réponses erronées que l’on appelle des « hallucinations » :
il convient donc de toujours vérifier la véracité du contenu (texte, image, son) généré
par une IAG.

LES CAS D’USAGE
ET LES RISQUES
DE L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE
Des exemples de cas d’usage ............................................................................................... 18
Les risques de l’IAG ................................................................................................................. 19

LES CAS D’USAGE
ET LES RISQUES DE L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE
L’IAG présente des bénéfices en termes d’efficacité et de productivité. C’est la question des cas
d’usage de l’IAG. La technologie étant récente, nous donnerons des exemples de cas d’usage,
sans prétendre à l’exhaustivité. L’IAG présente également des risques dont il faut avoir conscience
lorsque vous l’utilisez. Ces risques sont connus, pour l’essentiel, il s’agit des biais et des hallucinations.

DES EXEMPLES DE CAS D’USAGE
L’IAG est fondée sur un modèle de fondation (exemple : ChatGPT, Gemini, Claude, Mistral, etc.),
c’est-à-dire un modèle à usage général qui se caractérise par une absence de spécialisation.

L’IAG étant récente, il est nécessaire de se familiariser avec elle pour déterminer les cas
d’usage adaptés à vos besoins.

Exemple des différents cas d’usage de l’IAG :

vérifier l’orthographe, la grammaire et le style d’un texte, et proposer des améliorations ;
comparer des textes pour mettre en exergue leurs points communs et différences
(exemples : contrat, clause, conclusion, etc.) ;
rédiger des comptes-rendus de réunion ou d’appels téléphoniques ;
mettre en exergue les actions à mener à l’issue d’une réunion ;
faire des synthèses ;
faire des présentations sous forme de diapositives ;
aider à la gestion et à la rédaction de mails (exemples : adoucir le ton d’un message,
résumer une conversation particulièrement longue, prioriser des mails, etc.) ;
aider au travail en équipe sur un projet (exemple : résumé tous les matins des courriels
des membres d’une équipe, etc.) ;
traduire des textes en différentes langues ;
faire ou aider dans des recherches ;
rédiger des contenus de communication (exemples : newsletters ou sites internet,
posts sur des réseaux sociaux, etc.) ;
rédiger des brouillons de mails ou modèles de mails, lettres ou modèles de lettres, etc. ;
rédiger des brouillons de parties de conclusions ou de consultations, contrats ou clauses, etc. ;
aider à la réflexion et à l’organisation du travail pour rédiger un business plan ;
aider à la réflexion et à trouver de nouvelles idées ;

créer des images (exemples : communication du cabinet, Legal Design, etc.) ;
créer des vidéos (exemples : communication du cabinet, Legal Design, etc.) ;
aider à dépasser l’angoisse de la page blanche.

POINT D’ATTENTION

Le cas de la recherche par une IAG
Attention à ne pas prendre l’IAG pour ce qu’elle n’est pas : un moteur de recherche.
En effet, les IAG, lorsqu’elles ne sont pas intégrées à des moteurs de recherche, n’ont pas
nécessairement accès à des informations à jour. Certaines d’entre elles sont bloquées
en 2022 ou 2023.

Le cas de la création d’images et de vidéos
Dans ce cas, nous vous recommandons d’utiliser une IAG spécialisée dans la génération
d’images ou de vidéos et de vérifier si cette IAG impose des commandes spéciales
pour utiliser son système de requête.

LES RISQUES DE L’IAG
L’intelligence artificielle générative présente des avantages significatifs pour les avocats,
mais elle comporte également des risques qu’il est crucial de bien comprendre pour
les maitriser. Plusieurs types de risques peuvent être identifiés.

Les risques « d’imperfection »

Ce risque d’imperfection ne se décèle pas nécessairement à la seule lecture du texte généré.

En effet, les textes générés sont en apparence vraisemblables, cohérents donc véridiques ‒ l’IA
générative est, par ailleurs, assertive ‒ ce qui contribue à créer de la confiance dans l’esprit
de l’utilisateur, alors qu’ils sont faux, soit que l’IAG ait inventé un fait, soit qu’elle ait déformé
la compréhension d’un fait existant.

Le risque réside dans le décalage entre la vraisemblance de ce qui est généré et sa véracité.

Une étude parue dans le magazine Science Advances a révélé que les fausses informations
sont plus facilement crues lorsqu’elles sont rédigées par des modèles d’IAG1. Le recours
à ces outils a pu jouer en défaveur de certains avocats qui ont plaidé des jurisprudences
« hallucinées » par des IAG. Ainsi, un avocat de New York a cité dans son mémoire, dans
une affaire de responsabilité pour blessure contre une compagnie aérienne, 17 décisions de
justice qui n’existaient pas : l’avocat avait fait une mauvaise utilisation de ChatGPT en l’utilisant
comme moteur de recherche (ce qu’il n’est pas) et en ne vérifiant pas le résultat produit.

Ces risques sont les biais et les hallucinations de l’IAG.

1. « AI model GPT-3 (dis)informs us better than humans », Science Advances, 28 juin 2023.

Les biais peuvent être distingués en deux catégories :

Les biais de conception
Les biais de conception sont ceux qui sont intégrés directement dans le modèle statistique
de l’IAG lors de son entrainement.

Ces biais apparaissent lorsque les données sur lesquelles l’IAG est entrainée sont
susceptibles de contenir des stéréotypes culturels ou des discriminations de genre et envers
les minorités. Ces biais sont le reflet d’un problème de représentativité de la base de données
sur laquelle l’IAG est entrainée.

Le Future of Privacy Forum, un think tank, a identifié quatre principaux types de préjudices,
ou conséquences non intentionnelles, que les biais d’IAG peuvent causer2 :
– perte d’opportunité : exemple : discrimination à l’embauche de certains groupes
(cas : un algorithme avait tendance à écarter les femmes des entretiens d’embauche) ;
– perte économique : exemple : un Afro-Américain a vu sa limite de crédit considérablement
réduite, passant de 10 800 $ à 3 800 $, car il avait pour habitude de faire du shopping
dans des endroits où la clientèle avait statistiquement de mauvais antécédents en matière
de remboursement de crédit ;
– préjudice social : exemple : le fil d’actualité Facebook propose les contenus que
nous sommes les plus susceptibles de voir, et de lire des idées qui confirment
nos propres croyances sur le monde, qu’elles soient biaisées ou non ;
– perte de liberté : exemple : certains États des États-Unis, qui autorisent l’utilisation
d’un algorithme prédictif de récidive, sont susceptibles de conduire à des décisions de
justice prononcées en partie sur des critères d’origine sociale ou ethnique.

À ces préjudices, s’ajoutent au niveau macro la perte de souveraineté et d’influence
(du droit continental, par exemple), pouvant résulter des biais culturels.

Ces biais, intégrés dès l’entrainement, peuvent ensuite influer sur les réponses générées
par l’IAG, introduisant des erreurs et des risques d’amplification et d’aggravation
des discriminations.

Les biais cognitifs personnels de l’utilisateur
Les biais cognitifs personnels de l’utilisateur constituent également un risque.

Nous attirons votre attention de nouveau sur le fait que l’IAG n’est pas un moteur de recherche.
En effet, les IAG, lorsqu’elles ne sont pas intégrées à des moteurs de recherche, n’ont pas
nécessairement accès à des informations à jour. Certaines d’entre elles sont bloquées
en 2022 et 2023.

Le biais consiste pour l’utilisateur à formuler une requête selon ses propres préjugés/attentes.
Par exemple, si l’avocat formule une question en laissant supposer une certaine culpabilité/
innocence, l’outil pourrait fournir une réponse qui renforce cette supposition plutôt que de
produire un résultat objectif. L’autre risque dans l’utilisation des IAG réside dans la paresse
intellectuelle, de ne pas chercher plus loin que le résultat généré.

Pour limiter les risques liés aux biais induits par les utilisateurs, il est important pour l’avocat
de se former et de former les membres de son cabinet à l’art de la requête (cf. infra partie
Utilisation de la requête et la formation).

2. Les biais de l’IA : quels leviers pour les maîtriser ?

Les hallucinations des IAG représentent également un risque notable pour les utilisateurs
de ces systèmes.

En pratique, les hallucinations sont des résultats erronés ou des faits imaginaires et qui n’ont
aucun fondement dans les données d’entrainement. C’est le système probabiliste de prédiction
du mot suivant qui explique ces hallucinations, et que l’IAG pourrait inventer, par exemple,
des citations ou encore des jurisprudences.

Exemple
Nous avons posé à une IAG (grand public à usage gratuit) la question suivante :
« Quels sont les critères de requalification d’un contrat de collaboration libérale en
contrat de travail ? ». Puis, nous lui avons demandé des jurisprudences pour préciser
notre demande. Nous avons vérifié l’existence et le contenu de ces jurisprudences par
leur numéro, leur date et leur contenu.

Parmi les jurisprudences citées, on peut mentionner l’arrêt Cass. soc., 28 nov. 2018,
n° 17-20.079 avec le résumé suivant fait par l’IAG :

« Dans cette affaire, la Cour de cassation a requalifié le contrat d’un médecin
collaborateur libéral en contrat de travail. La Cour a constaté que le médecin
était soumis à des contraintes horaires strictes imposées par la clinique, et devait
respecter des protocoles médicaux définis par celle-ci, et que son activité était
intégrée dans le service organisé par l’établissement. Ces éléments étaient suffisants
pour caractériser un lien de subordination. »

Si cet arrêt existe bel et bien (la date et la référence de l’arrêt sont correctes),
le résumé de l’affaire est erroné : dans cette affaire, il s’agissait d’une requalification
en contrat de travail d’un coursier travaillant pour une plateforme de livraison de repas
à domicile. Il est, par ailleurs, possible que les IAG génèrent leurs propres références
(exemple : inventer un arrêt).

Au cours de l’année 2023, et encore en 2024, plusieurs avocats (américains et canadiens)
ont d’ailleurs été condamnés après avoir cité des jurisprudences inexistantes dans
leurs affaires.

D’autres risques peuvent également être énoncés

Des risques liés à une utilisation malveillante, tels que la création de contenu permettant
à une personne malveillante de réaliser du phishing, des cyberattaques ou de créer
toute forme de contenu illicite ;
Des risques liés à la révélation d’informations confidentielles présentes dans les données
d’entrainement ;
Des risques systémiques, tels que la diffusion de fausses informations qui, diffusées
en masse, peuvent constituer un danger pour la démocratie (exemples : création de fausses
déclarations en période électorale, création d’articles de désinformation pour manipuler
l’opinion publique, etc.) ;
Des risques de confidentialité liés à la réutilisation des données transmises par
le propriétaire du modèle d’IAG : lorsque l’utilisateur transmet des données à une IAG,
il existe un risque de réutilisation de ces données par le propriétaire du modèle d’IAG,
appelant de la part de l’utilisateur de ces modèles à une particulière vigilance lors de
la formulation de leur requête, aux fins de veiller au respect de protection des données
personnelles et du secret professionnel, et plus généralement à la confidentialité
des données transmises ;
Des risques pour la protection des données personnelles : pour fonctionner efficacement,
l’IAG nécessite des quantités massives de données personnelles. Cette collecte peut
entrainer des risques pour la vie privée des personnes concernées si les données ne
sont pas correctement utilisées et pseudonymisées (cf. point sur la pseudonymisation).
De plus, des risques pour les données personnelles peuvent également apparaitre si l’IAG
est la cible de cyberattaques (cf. supra) ou en cas de biais présents dans les données
d’entrainement (cf. supra) ;
Des risques pour la protection des droits d’auteur : l’IAG permet de générer des contenus
complexes, tels que des textes, des photos, des vidéos, des musiques, souvent en s’appuyant
sur des œuvres existantes protégées. Cette utilisation soulève des questions importantes
en matière de droits d’auteur, telles que des questions relatives à la violation des droits
d’auteur, car l’IAG peut utiliser des œuvres protégées sans autorisation, entrainant
notamment des risques de contrefaçon ou de reproduction, ou soulève encore des questions
relatives à la paternité des œuvres créées par l’IAG. L’origine des données d’entraînement
utilisées manque de transparence, ce qui entraine des difficultés, notamment en matière
de droit d’auteur.

EN RÉSUMÉ

L’IAG présente des cas d’usage intéressants que les cabinets d’avocats découvriront
au gré de leur familiarisation avec ce nouvel outil ;
Mais elle présente également des risques qu’il faut garder à l’esprit :
l’IAG n’est pas une encyclopédie et n’est pas non plus un moteur de recherche ;
elle peut produire des contenus vraisemblables, en apparence véridiques,
mais qui sont en réalité faux : ce sont les hallucinations ;
elle comporte des biais de conception dont il faut avoir conscience (exemple : risque
de discriminations, notamment à l’embauche) et des biais cognitifs de
l’utilisateur (exemple : risque de paresse intellectuelle) ;
elle présente un risque de perte de confidentialité, car toutes les données
des requêtes sont réutilisées par le propriétaire de l’IAG pour entraîner son
modèle et que lorsqu’il affirme que ce n’est pas le cas, rien de ne permet de
s’en assurer.
Aussi, nous vous recommandons de privilégier les systèmes entraînés sur des données
certifiées et officielles, dont la liste est connue, afin de limiter les risques de biais,
d’hallucination et de violation des droits d’auteur3.

3. CEPEJ, L’utilisation de l’intelligence artificielle (IA) générative par les professionnels de la justice dans un contexte professionnel, Note d’in-
formation préparée par le Groupe de travail de la CEPEJ sur la cyberjustice et l’intelligence artificielle, 12 févr. 2024

UTILISER L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE
DANS LE CADRE DE SON
ACTIVITÉ PROFESSIONNELLE
Formuler une requête.............................................................................................................. 27
Évaluer, améliorer et utiliser le résultat généré.............................................................. 33
Se former à l’utilisation de l’IAG......................................................................................... 35

UTILISER L’INTELLIGENCE
ARTIFICIELLE GÉNÉRATIVE
DANS LE CADRE DE SON ACTIVITÉ
PROFESSIONNELLE
L’intelligence artificielle générative bouleverse le secteur juridique, ouvrant des perspectives
d’innovation qui pourraient modifier en profondeur la pratique du droit et l’exercice de
la profession. En termes d’usage, nous concentrerons nos développements sur les IAG capables de
générer du texte, cas d’usage intéressant en premier lieu la profession d’avocat.

Pour les avocats, l’utilisation d’un système d’IAG nécessite une vigilance
accrue afin de s’assurer de son efficacité et de sa pertinence, dans le respect
des exigences légales et professionnelles, telles que la protection des données
personnelles et le secret professionnel.

La première des règles qui s’impose à l’avocat est celle de garantir
en toutes circonstances le respect du secret professionnel : l’avocat ne doit
jamais communiquer des données couvertes par le secret professionnel
à des intelligences artificielles génératives, sous peine de sanctions (cf. infra).

L’objectif de ce premier guide est de proposer de bonnes pratiques et des règles
de vigilance dans l’utilisation de ce nouvel outil, dans la formulation des requêtes
et dans l’exploitation de leurs résultats.

RECOMMANDATION                             Précision terminologique : l’IAG est un modèle d’apprentissage qui suppose, pour
GÉNÉRALE                                   son utilisation, une application, la plus fréquente étant le robot conversationnel ou
chatbot. Dans la suite de ce guide, cette application sera désignée pour ce qu’elle
est pour un cabinet d’avocat : un outil.
Veillez toujours à utiliser le bon
outil pour le bon usage :
Vous cherchez une information
précise ? Utilisez un moteur de
recherche
Vous souhaitez générer un texte,
obtenir un résumé, une tra­-
duction, etc. ? Utilisez une IAG

FORMULER UNE REQUÊTE
À l’heure actuelle, la principale application de l’IAG est un agent conversationnel avec lequel
l’utilisateur interagit au moyen du texte ou de la voix. Elle repose sur un système de requête
(ou prompt).

Pour les utilisateurs, l’enjeu est de manier « l’art du prompt (requête) » (Prompt Engineering)
afin d’obtenir des résultats satisfaisants. En effet, une requête mal formulée augmente
le risque de résultats ambigus, non pertinents ou absurdes, mais aussi le risque d’hallucinations.
Une requête bien formulée peut également donner ces résultats.

N’oubliez pas qu’une requête est une instruction donnée à une machine, et que votre rôle,
en tant qu’utilisateur, est de créer les conditions de fonctionnement optimal du système d’IAG
que vous utilisez en organisant et en priorisant les éléments essentiels de votre requête.

Après des recommandations générales dans l’utilisation du système de requête,
nous présenterons des recommandations spécifiques à la profession d’avocat.

Recommandations générales

Voici quelques recommandations générales pour la formulation de vos requêtes :

Définissez vos objectifs, c’est-à-dire le résultat attendu en fonction des caractéristiques
du système d’IAG que vous utilisez et du résultat que vous attendez :
ce n’est pas la même chose de générer du texte qu’une image ou une vidéo. Par exemple,
Midjourney, qui transforme du texte en image, suppose que l’on commence toute requête
par « /imagine » ;
maîtriser les capacités et les limites des modèles de langage pour les exploiter
au maximum : les systèmes peuvent donner des résultats différents, car ils n’ont pas été
entraînés avec les mêmes données d’apprentissage, le même apprentissage supervisé
ou par renforcement ou ont des architectures différentes :
– par exemple, générer un contenu de communication ou un modèle de mail peut être fait
avec une IAG généraliste (entraînée sur des données non juridiques) ;
– mais pour générer un contenu juridique, nous vous recommandons d’utiliser une IAG
spécialisée et entraînée sur des données juridiques afin que l’apprentissage se fasse sur
des ensembles de données diversifiés et représentatifs, garantissant ainsi une couverture
complète et équilibrée des sujets juridiques.

Soyez clair et concis :
allez droit au but en commençant par un verbe ou un terme clair pour décrire
la tâche à accomplir (exemples : « explique », « compare », « résume »,« justifie »,
« recherche », etc.) ;
plus le texte de la requête est long et les notions complexes, plus vous augmenterez
le risque d’avoir une réponse de piètre qualité ;
gardez à l’esprit que les systèmes d’IAG gèrent mal les notions contradictoires
dans une même requête ;
si votre requête est complexe et qu’elle ne peut pas être simplifiée, vous pouvez utiliser
la ponctuation pour la clarifier.

Soyez précis lorsque :
lorsque vous demandez une synthèse, précisez le ou les points essentiels que la synthèse
doit couvrir ;
lorsque vous demandez la génération de texte, il est recommandé de préciser des thèmes,
des mots-clés ou des détails pertinents ;
lorsque vous posez une question, il est recommandé d’être le plus précis possible :
Exemple
« Quelles sont les méthodes les plus efficaces pour réduire les émissions de carbone
et atténuer le changement climatique, et comment ces stratégies ont-elles été mises
en œuvre dans différentes parties du monde ? »

Incluez le contexte dans la requête :
la mise en contexte est une mise en situation de l’IAG ;
si vous demandez le résumé d’un article, renseigner l’auteur, le titre de l’article,
la date de publication peut aider à améliorer les performances ;
précisez la qualité du requêteur (exemple : si le besoin est d’écrire un brouillon de mail
contenant du vocabulaire juridique, il faudra alors préciser dans la requête que l’auteur
est avocat) ;
précisez des éléments d’historique (exemple : si vous demandez à être aidé pour
un business plan, précisez les éléments déjà réalisés).

Précisez le format du texte généré en résultat :
si vous souhaitez des bullet points, précisez-le ;
un texte court de quelques phrases ;
un texte sans mots techniques pour une meilleure vulgarisation ;
un texte au style formel ou plus décontracté.

Arbitrez entre le niveau de créativité et de liberté du modèle :
si vous cherchez de nouvelles idées, donner au modèle plus de créativité ;
l’équilibre entre les contraintes (une requête trop contrainte ne produit pas de résultat
satisfaisant) et la liberté : pour trouver cet équilibre, il est recommandé de :
– commencer par des requêtes plus générales qui seront affinées par itérations
successives,
– encourager d’autres interprétations d’un même fait, ce qui donne de la liberté à l’IAG,
par exemple en reformulant la requête.

Il est à noter que la première compétence créée par l’apparition de l’IAG est celle de
« Prompt Engineer », compétence en plein essor, c’est-à-dire la capacité à concevoir et créer
des requêtes pour conduire l’IAG à effectuer, le plus efficacement possible, une tâche spécifique.
Cela exige une combinaison de compétences techniques, créatives, et une bonne compréhension
des systèmes d’IAG.

Ici est posé un élément cardinal de la plus-value de l’avocat. Il est indispensable que
les avocats se forment pour devenir les meilleurs « Prompt Engineer ». Il est probable
que des outils d’IAG intègrent à l’avenir des aides aux prompts, comme des raccourcis
des prompts les plus utilisés. En tout état de cause, l’avocat devra maîtriser l’art du prompt

pour évaluer si ces raccourcis sont pertinents pour son besoin.

Recommandations spécifiques à la profession d’avocat

Dans un système d’IAG, le robot conversationnel est l’interface vers le LLM,
modèle de fondation hébergé dans un cloud. Les utilisateurs y accèdent via
internet.

Toute requête envoyée à une IAG entraîne alors la transmission de données
à l’entreprise qui exploite le système d’IAG, qui, dans la majorité des cas, est
américaine. En effet, les marchés mondiaux de l’IAG et du cloud sont dominés
par des entreprises américaines.

Cette transmission s’accompagne de la conservation et du traitement de
ces données par l’entreprise, les données transmises étant parfois utilisées
À SAVOIR                                   pour l’amélioration des modèles.

Ce qui caractérise ces modèles est l’opacité du traitement des données.
Lorsque vous formulez une requête,
il est important d’avoir en tête que       Les avocats sont soumis à des obligations strictes en matière de confidentialité et
les données transmises à l’IAG sont        de protection des données, en vertu des règles déontologiques de la profession
susceptibles d’être utilisées par le       et de la réglementation nationale et européenne, telles que le règlement général
propriétaire du modèle d’IAG afin          sur la protection des données ou RGPD.
de lui permettre d’améliorer et de
développer les performances de             Cette transmission d’informations à un tiers soulève deux difficultés :
son modèle.
la première est relative à la confidentialité des données transmises, ce qui met
Toutefois, il convient de noter que           en jeu le secret professionnel de l’avocat,
certains outils offrent la possibilité
à l’utilisateur de refuser cette              la seconde est relative à la protection des données personnelles (RGPD).
« réutilisation ».
En tout état de cause, en l’absence
de garantie offerte par les
entreprises qui offrent cette
possibilité (exemple : aucun moyen
de vérification n’est offert aux
utilisateurs), il convient de rester
vigilant, le risque de violation du
secret professionnel ou de non-
conformité au RGPD n’étant pas
évincé pour autant.

Le secret professionnel

Il est impératif pour l’avocat de veiller à ne jamais communiquer des données
rela­tives à ses dossiers ou à ses clients à des intelligences artificielles
génératives.

Ces données comprennent, entre autres, les nom, adresse, numéro(s) de
téléphone, informations financières et/ou stratégiques sur les clients et
les membres du cabinet (associés, collaborateurs, assistants, etc.), ainsi que tout
détail spécifique d’un dossier qui pourrait permettre d’identifier une personne
ou une entreprise.
À RETENIR
Transmettre ces informations à une IAG expose à des risques de violation de
Il est essentiel de parvenir à                la confidentialité, de la sécurité des données, mais également du secret
un équilibre entre la néces­saire             professionnel, et peuvent exposer l’avocat à des sanctions professionnelles et/
mise en contexte et le respect                ou juridiques.
du secret professionnel.
Afin de respecter son secret professionnel, un avocat ne peut pas renseigner
Nous l’avons vu, pour obtenir                 dans sa requête :
les résultats les plus efficaces de
l’IAG, il est important de préciser              le nom de son ou ses clients, qu’il(s) soi(en)t une personne physique
dans sa requête une mise en                      (cf. RGPD infra), une personne morale ou tout autre entité ;
contexte.                                        toute information confidentielle confiée par le client à l’avocat (exemples :
Nous attirons votre attention sur                dans une affaire pénale, un secret de fabrication, une idée brevetable, etc.) ;
le risque d’identification indirecte             les éléments de stratégie du dossier ;
de vos clients qui serait rendue
joindre à sa requête tout fichier comportant tout ou partie d’un dossier et
possible par votre mise en contexte.
contenant ­le nom du client ou des informations confidentielles communiquées
Nous vous recommandons d’être                    par lui ou des éléments stratégiques propres au dossier – toute information
vigilant dans la formulation de                  couverte par le secret professionnel.
vos requêtes et dans leur mise
en contexte et de limiter les
informations partagées avec l’outil
aux seules données strictement
nécessaires pour accomplir la
tâche.

Comment utiliser l’IAG dans le respect du secret
professionnel ?

En pratique, comment demander à l’IAG de faire une synthèse, de rédiger
une partie des conclusions ou d’une consultation de faire vérifier l’orthographe
et la grammaire d’un texte ?

Afin d’utiliser des outils d’intelligence artificielle générative tout en protégeant
ses données, il est conseillé à l’avocat de mettre en œuvre une bonne pratique :
la pseudonymisation des données.

La pseudonymisation est un traitement de données personnelles qui consiste
à « remplacer les données directement identifiantes (nom, prénom, etc.) d’un jeu
de données par des données indirectement identifiantes 1 ». Cette pratique,
qui ne présente pas de caractère irréversible (contrairement à l’anonymisation),
permet ainsi d’utiliser les données sans accorder d’identification.

En pratique, pour pseudonymiser les données, il convient de retirer ou
de remplacer toutes les informations personnelles identifiables par
des pseudonymes ou des données génériques. Par exemple, remplacer
les noms des clients par des initiales fictives (type X ou Y) ou
une suite complexe de caractères, ou encore modifier les adresses en
les remplaçant par des zones géographiques plus larges (comme une ville/
région au lieu d’une rue précise) permet de garantir que les informations
transmises ne permettent pas de remonter jusqu’à une personne ou une entité
spécifique.

Il convient de rester vigilant à l’identification rendue possible par
le croisement de plusieurs données, quand bien même ces données auraient
déjà été pseudonymisées (exemples : montants, noms de projets donnés
en interne, façon de rédiger un contrat qui peuvent être caractéristiques
de l’identification d’un client).

Cette pratique permet ainsi à l’avocat d’utiliser les capacités et bénéfices des
outils d’intelligence artificielle générative tout en protégeant la confidentialité
des clients.
COMMENT
À noter : Cette technique se distingue de l’anonymisation définie par
PSEUDONYMISER                                la CNIL comme « un traitement qui consiste à utiliser un ensemble
VOS DONNÉES ?                                de techniques de manière à rendre impossible, en pratique, toute identification
de la personne par quelque moyen que ce soit et de manière irréversible2 ».
Une page du site de la CNIL est              Autrement dit, il s’agit de transformer les données de manière irréversible pour
consacrée à ce sujet :                       qu’aucune personne ou entité ne puisse plus être identifiée ou réidentifiée, que
ce soit directement ou indirectement.
Recherche scientifique
(hors santé) : enjeux et avantages
de l’anonymisation et
de la pseudonymisation | CNIL

1. L’anonymisation de données personnelles
2. L’anonymisation de données personnelles

ATTENTION

À ce jour, la pseudonymisation ne s’applique pas à toutes les tâches qu’une IAG pourrait
effectuer.

À titre d’exemple, la pseudonymisation ne peut pas s’appliquer à la réalisation, en direct,
d’un compte-rendu d’un rendez-vous avec un client. Si des informations confidentielles sont
échangées au cours de ce rendez-vous, vous transmettrez ces informations confidentielles à
l’IAG qui établira un compte-rendu.

Il convient donc de faire un usage approprié de l’IAG.

La protection des données personnelles (RGPD)

L’utilisation de l’intelligence artificielle générative doit être conforme au Règlement général
sur la protection des données (RGPD), qui impose des obligations strictes en matière de
traitement des données personnelles.

Le 25 mai 2018 entrait en application le RGPD, texte renforçant les droits existants en matière
de protection des données à caractère personnel pour les personnes physiques afin de garantir
que le traitement de leurs données ne génère pas de risques excessifs pour les droits et
libertés de ces personnes.

Le RGPD s’applique à tous les cabinets d’avocats, quels que soit leur taille, leur structure
et leur domaine d’activité, et il ne concerne que les données des personnes physiques,
notamment les données considérées comme sensibles. Il s’applique entre autres pour
les personnes dont les données sont traitées par les cabinets d’avocats établis en France ou dans
un autre État membre de l’Union européenne, et ce, quelle que soit la nationalité des personnes
concernées et que le traitement ait lieu ou non au sein de l’Union européenne. Les données
à caractère personnel traitées par les avocats sont principalement celles de leurs clients,
mais les traitements peuvent aussi concerner les collaborateurs libéraux, les collaborateurs
salariés, les salariés du cabinet, les fournisseurs et prestataires du cabinet.

Le traitement de ces données, via des outils d’intelligence artificielle générative, doit respecter
les principes fondamentaux du RGPD :

finalité du traitement ;
minimisation ;
conservation limitée ;
sécurité et confidentialité ;
droit des personnes physiques concernées.

Pour la mise en œuvre de la réglementation sur la protection des données dans la formulation
de vos requêtes, nous vous invitons à vous reporter à nos recommandations faites en matière
de secret professionnel.

ÉVALUER, AMÉLIORER ET UTILISER
LE RÉSULTAT GÉNÉRÉ

Recommandations générales

Évaluer de manière rigoureuse le résultat pour détecter des erreurs ou hallucinations,
sous peine d’un engagement de responsabilité :
évaluer le résultat, c’est tout d’abord identifier les hallucinations, c’est-à-dire les erreurs :
vous devenez un vérificateur et un validateur du résultat généré par l’IAG ;
il est important de prendre du recul et de conserver son esprit critique, car le contenu
généré par la machine peut être erroné et pour autant apparaître parfaitement
vraisemblable :
– c’est ainsi qu’un avocat de New York a cité dans son mémoire, dans une affaire de
responsabilité pour blessure contre une compagnie aérienne, 17 décisions de justice
qui n’existaient pas ;
– dans une autre affaire, ChatGPT avait « halluciné » le sens d’une décision de justice
en déclarant coupable une personne qui ne l’était pas (affaire Mark Walters c/ OpenIA)3 ;
nous vous recommandons d’utiliser des systèmes d’IAG qui renseignent leurs sources
afin de toutes les vérifier (attention, cela ne protège pas des hallucinations) ;
nous vous rappelons que les systèmes d’IAG ne sont pas des moteurs de recherche et
n’ont pas nécessairement été entraînés sur de l’information récente (exemple : certaines
IAG fonctionnent avec des données de 2022-2023) ;
les conditions des différents services prévoient des exclusions de responsabilité,
par exemple :
– Copilot (version grand public gratuite), art. 6 : « […] Les Services en ligne sont proposés
à des fins de divertissement. Ils ne sont pas exempts d’erreurs, peuvent ne pas
fonctionner comme prévu et peuvent générer des informations incorrectes. Vous ne
devez pas vous fier aux Services en ligne et vous ne devez pas utiliser les Services
en ligne pour obtenir des conseils de quelque nature que ce soit. Vous assumez
les risques liés à l’utilisation des Services en ligne. » ;
– ChatGPT (version grand public gratuite) : « Compte tenu de la nature probabiliste du
machine learning, l’utilisation de nos Services peut, dans certaines situations, donner
lieu à des Données de Sortie qui ne reflètent pas fidèlement des personnes, des lieux
ou des faits réels. ».

Améliorer le résultat au moyen d’itérations :
afin d’améliorer la qualité de la réponse, l’itération est indispensable : par rapprochements
successifs, vous parviendrez au résultat souhaité ;
plus vous pratiquez, plus vous vous familiarisez avec le système que vous utilisez
et plus vous serez performant.

3. OpenAI poursuivi pour les hallucinations de ChatGPT - Le Monde Informatique

Recommandation spécifique à la profession

la transparence dans l’utilisation de l’IAG à l’intérieur du cabinet (charte
informatique) : entre associés, entre associés et collaborateurs, et aussi avec
le personnel du cabinet. Il nous apparaît que l’utilisation de l’intelligence
artificielle générative au sein du cabinet devrait se faire en toute transparence.
Au sein du cabinet, il est important pour l’avocat de veiller à communiquer clairement
à l’ensemble de ses membres les modalités et les finalités de l’utilisation des outils
d’IAG, notamment au regard de leurs risques inhérents et de leurs risques en matière
de confidentialité. Cela comprend la formation des collaborateurs sur les capacités
et les limites de l’IAG (cf. infra), ainsi que l’information sur les pratiques
de sécurité et de confidentialité à respecter dans cette utilisation. Autrement dit,
cette communication doit permettre à chacun des membres du cabinet
de savoir quand et comment les outils d’IAG peuvent être utilisés au sein du cabinet
et comprendre les implications de leur utilisation ;
En pratique, ces informations peuvent être communiquées au sein d’une charte
informa­tique ou un guide d’utilisation interne, et lors de sessions de formations dédiées ;
Vis-à-vis à des clients, les commissions compétentes du CNB se prononceront
prochainement sur l’impact de l’IA sur les règles de déontologie, la relation client
et la communication.

SE FORMER À L’UTILISATION DE L’IAG

Compte tenu de l’impact de l’intelligence artificielle dans notre société, il est indispensable pour
l’avocat de se former et de former l’ensemble des membres de son cabinet à l’utilisation des outils
d’IAG.
Cette formation, en ce qu’elle permet de comprendre et d’exploiter pleinement les capacités
de ces outils et de savoir en apprécier les limites, présente plusieurs avantages stratégiques :

dans un premier temps, la formation peut permettre à l’avocat, et plus généralement
au cabinet, de gagner en productivité. En effet, la maitrise des outils d’IAG peut
permettre à l’avocat d’optimiser les pratiques en transformant des tâches chronophages
(exemples : recherche juridique, analyse de document, synthèse, etc.) en un processus
plus rapide et plus efficace ;
dans un second temps, la formation permet à l’avocat de renforcer sa capacité à utiliser
et évaluer ces outils de manière éclairée et responsable. Une formation au « prompt
engineering » ou formation similaire apparait indispensable en ce qu’elle permet
à l’avocat d’être en mesure de formuler des requêtes plus claires et plus pertinentes,
améliorant ainsi la qualité des réponses produites par l’outil et optimisant l’utilité de
ces outils pour le cabinet4. Dans une autre mesure, cette formation offre également à l’avocat
une connaissance approfondie des fonctionnalités et des limites de l’outil, lui permettant
ainsi de garder un esprit critique vis-à-vis du résultat fourni (cf. supra), d’identifier
les éventuels biais/hallucinations de la machine, et de s’assurer de la fiabilité
des informations obtenues (rôle de vérificateur/validateur de l’avocat vis-à-vis du résultat
fourni par l’outil).

Enfin, il est important de rappeler que tous les membres du cabinet doivent être formés
à l’utilisation de ces outils. En effet, chaque membre doit être capable de comprendre quand
et comment utiliser l’IAG dans la réalisation de ses tâches, et ce, dans le strict respect
de ses obligations (professionnelles, déontologiques, légales).

4. Prompt Engineer : tout savoir sur ce nouveau métier de l’IA (datascientest.com)

RÉFÉRENCES

RÉFÉRENCES
« IA : Notre ambition pour la France », Rapport de la commission de l’intelligence
artificielle, présidée par Ph. AGHION et A. BOUVEROT, remis au président de la République,
le 13 mars 2024
Le rapport IA : notre ambition pour la France | BercyNumérique (finances.gouv.fr)

Recommandations de sécurité pour un système d’IA générative – Guide ANSSI, 29 avril 2024 :
https://cyber.gouv.fr/publications/recommandations-de-securite-pour-un-systeme-dia-
generative

Guide pratique « Les avocats et le règlement général sur la protection des données (RGPD),
2nd édition, mai 2023 :
https://encyclopedie.avocat.fr/GEIDEFile/CNB_20230524_guide-RGPD-2023[A-K].
pdf?Archive=131511395979&File=Telechargez%5Fle%5Fguide%5Fpratique%5Fici&
verif=480312480316473152476325470029450537481530469028488827482498

Report and Recommendations of the New York State Bar Association Task Force
on Artificial Intelligence, New York State Bar Association (NYSBA), Task Force sur
l’intelligence artificielle, 6 avr. 2024

CEPEJ, L’utilisation de l’intelligence artificielle (IA) générative par les professionnels
de la justice dans un contexte professionnel, Note d’information préparée par le Groupe de
travail de la CEPEJ sur la cyberjustice et l’intelligence artificielle, 12 févr. 2024

Encyclopédie

Intelligence artificielle générative, Wikipédia
Intelligence artificielle générative — Wikipédia (wikipedia.org)

GPT-3, Wikipédia
GPT-3 — Wikipédia (wikipedia.org)

Transformeur génératif pré-entraîné, Wikipédia
Transformeur génératif pré-entraîné — Wikipédia (wikipedia.org)

Ingénierie de prompt, Wikipédia
Ingénierie de prompt — Wikipédia (wikipedia.org)

Intelligence artificielle : le cadre juridique européen en 6 questions, Vie publique
Intelligence artificielle : le cadre juridique européen en 6 questions | vie-publique.fr

Articles

« Enquête « Les employeurs face à l’Intelligence Artificielle » : plus d’un tiers
des établissements de 10 salariés et plus utilisent l’Intelligence Artificielle (IA) », France Travail
Enquête « les employeurs face à l’Intelligence Artificielle » : plus d’un tiers des établissements
de 10 salariés et plus utilisent l’Intelligence Artificielle (IA) - France Travail | francetravail.org

« ChatGPT ou la percée des modèles d’IA conversationnels », Pôle d’expertise de
la régulation numérique du Gouvernement, Avril 2023, #6
ChatGPT ou la percée des modèles d’IA conversationnels (peren.gouv.fr)

« IA générative : les dix bonnes pratiques pour rédiger ses prompts », LeMagIT
IA générative : les dix bonnes pratiques pour rédiger ses prompts | LeMagIT

« Prompt : Qu’est-ce que c’est ? Comment les utiliser ? », Datascientest
Prompt : Qu’est-ce que c’est ? Comment les utiliser ? (datascientest.com)

« Prompt Engineer : tout savoir sur ce nouveau métier de l’IA », Datascientest
https://datascientest.com/prompt-engineer-tout-savoir (datascientest.com)

« Fiche métier : Prompt engineer », L’Étudiant
Prompt engineer - Découvrez la fiche métier (études, salaire, missions, qualités requises...)
- L’Étudiant (letudiant.fr)

« Les avocats confrontés aux hallucinations des agents conversationnels », Blogs LexisNexis
Les avocats confrontés aux hallucinations des agents conversationnels (lexisnexis.com)

« Après avoir diffusé une fausse information concernant un animateur radio américain,
ChatGPT donne du fil à retordre à l’entreprise qui en est à l’origine, OpenAI. Ce dernier est visé
par une plainte pour diffamation », Le Monde informatique
OpenAI poursuivi pour les hallucinations de ChatGPT - Le Monde Informatique

« Generative AI exists because of the transformer », The Financial Times
Generative AI exists because of the transformer

« One month with Microsoft’s AI vision of the future : Copilot Pro », The Verge, 21 févr. 2024

« On a testé… Copilot Pro, l’IA destinée à la suite bureautique Microsoft 365 », Le Monde,
26 févr. 2024

« AI model GPT-3 (dis)informs us better than humans », Science Advances, 28 juin 2023

Conférences et e-learning

« Il était une fois ChatGPT : brève histoire d’une IA régressive », par Hugues Bersini,
Académie royale de Bruxelles, mars 2024
https://youtu.be/VTRDr1FKCys?feature=shared

CNRS, formation FIDLE, IA et réseaux de neurones, Concepts et bases
https://youtu.be/aJHB9TazdgAg?feature=shared

L’apprentissage par réseaux de neurones profonds, Stéphane Mallat, Cours du Collège
de France, 2018-2019
https://youtu.be/WYZp2IZFLcE?si=ylhdQihl9LcFiGSb

Liste des personnes ayant contribué à l’élaboration du guide

Membres du groupe de travail IA du Conseil national des barreaux :

Sous la responsabilité d’Hélène Laudic-Baron, vice-présidente du CNB :

Hélène Laudic-Baron
Alain Cockenpot
Mouad Aounil
Alexandre Coratella
Jérôme Gavaudan
Agathe Gilmas
Guillaume Isouard
Philippe Baron
François Girault

Permanents du Conseil national des barreaux :

Axelle Deshaires, Juriste numérique au pôle Écosystème de la profession,
Direction juridique du CNB
Johan Espinasse, Juriste numérique au pôle Écosystème de la profession,
Direction juridique du CNB
Olivier Ziegler, Responsable du pôle Écosystème de la profession,
Direction juridique du CNB
Géraldine Cavaillé, Directrice générale adjointe, Directrice juridique du CNB

LE CONSEIL NATIONAL DES BARREAUX
EST À VOTRE ÉCOUTE

Par téléphone au 01 53 30 85 60
de 8 h 30 à 19 h 00
Par courrier électronique :
cnb@cnb.avocat.fr

Sur les réseaux sociaux

Au siège
180 boulevard Haussmann - 75008 Paris

## CNB « Grille de lecture » - synthèse des consultations (outils d'IA), 1re édition juin 2025

**Source.** Publisher: Conseil national des barreaux (CNB). Title: Grille de lecture - Synthèse des consultations effectuées par le groupe de travail sur l'intelligence artificielle. URL: https://cnb.avocat.fr/medias/cnb-grille-lecture-intelligence-aartificielle-2025-68f775b81ba5b2.65545272.pdf Edition / in-force date: 1re Édition Juin 2025 V.1.2. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: ef748bf075e7220c201801135b86019d167e94831373ef482e80b57b630b6038. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: non-binding guidance (tool-selection grid).

Groupe de travail                     1re Édition
Intelligence Artificielle             Juin 2025
V.1.2

GRILLE DE LECTURE
SYNTHÈSE DES CONSULTATIONS
EFFECTUÉES PAR LE GROUPE DE TRAVAIL
SUR L’INTELLIGENCE ARTIFICIELLE

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

SOMMAIRE

Propos liminaires…………………………………………………………………………………………………………………… 3
Glossaire…………………………………………………………………………………………………….. 4
Enjeux liés à l’utilisation de l’intelligence artificielle
Pour la profession d’avocat………………………………………………………………………. 7
Critère à prendre en considération
dans une perspective de choix d’un outil d’IA juridique………………………. 10
Comparatif des solutions d’IA juridiques auditées
(à jour du 17 mars 2025) ………………………………………………………………………………………….. 13

Synthèse
(sous couvert d’évolution et en fonction des éléments déclarés,
trouvés et/ou transmis par les sociétés) ………………………………………………………………… 25

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

PROPOS LIMINAIRES
Le présent document a pour objectifs de :
 rappeler les problématiques et enjeux que pose l’utilisation de l’intelligence artificielle générative (IAG) par
la profession d’avocat et qui ont été discutés durant les auditions organisées par le groupe de travail sur
l’intelligence artificielle,
 tracer des lignes directrices concernant le choix de ce type d’outil en prenant en compte les fonctionnalités
proposées, les conditions de souveraineté des données, la confidentialité et la sécurisation des données
des cabinets ainsi que la fiabilité dont ces outils doivent faire preuve dans les réponses qu’ils apportent.
 exposer les différentes caractéristiques des outils d’intelligence artificielle (IA) juridiques audités par le
Conseil national des barreaux. Certains sont déjà bien connus des avocats et professionnels du droit et mis
au service des cabinets afin d’évaluer leurs forces et leurs faiblesses.

Un groupe de travail transversal « Intelligence artificielle » (GT-IA) a été créé au sein du Conseil national des
barreaux (CNB) en 2024.
Ce groupe de travail coordonne les travaux des commissions du Conseil national des barreaux sur les sujets
de l’IA.
Le groupe de travail a organisé des consultations dès le mois d’avril 2024 qui ont permis de rencontrer :
 des consœurs et confrères avocats, des magistrats et des universitaires engagés sur le sujet de l’IA
générative appliquée au milieu du droit,
 des entreprises clés du secteur juridique proposant des solutions à destination des professionnels du droit
et principalement des avocats (Septeo, Lefebvre Dalloz, Lexbase, LexisNexis, Doctrine…),
 des start-ups disruptives dans le secteur (Ordalie, Jimini, Juri’Predis…),
 une grande entreprise de la tech éditant un système d’intelligence artificielle grand public (Microsoft),
 une société spécialisée dans le conseil aux entreprises en matière de transformation digitale, incluant des
services facilités par l’IAG (Niji).

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

GLOSSAIRE

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

GLOSSAIRE
LLM : un grand modèle linguistique (Large Language Model, LLM) est un type de programme d’intelligence                               RAG sécurisée : comme évoqué précédemment, l’un des inconvénients du recours à un système de génération
artificielle (IA) capable, entre autres tâches, de reconnaître et de générer du texte.                                               augmentée de récupération (RAG) est la sécurité et la confidentialité des données. Ainsi, il est essentiel de mettre
en place des mesures techniques, physiques et plus particulièrement :
Les LLM sont entraînés sur de vastes ensembles de données. Ils s’appuient entre autres sur l’apprentissage
automatique (Machine Learning, ML).                                                                                                   des mesures techniques
Fine-tuning : le fine-tuning est une technique utilisée en intelligence artificielle pour spécialiser un modèle pré-                    chiffrement : des données en transit et au repos ainsi que le chiffrement des serveurs, des disques et des flux
entraîné sur une tâche spécifique en ajustant certains paramètres d’un modèle de Machine Learning pré-entraîné                           (TLS/SSL, HTTPS, SFTP),
tels que la traduction de langage, l’analyse de sentiment ou les chatbots intelligents. Contrairement à
l’entraînement initial qui nécessite des jeux de données massifs, le fine-tuning se concentre sur des données plus                      pseudonymisation et anonymisation des données personnelles,
restreintes et spécialisées.                                                                                                            journalisation et traçabilité des accès et des actions effectuées sur les données,
RAG : la génération augmentée de récupération (Retrieval Augmented Generation, RAG) est le processus                                    gestion des droits d’accès avec une politique de mots de passe complexes et une authentification multifactorielle,
consistant à optimiser le résultat d’un grand modèle de langage. Elle fait appel à une base de connaissances                            outils de lutte contre les attaques : utilisation de pares-feux, antivirus et systèmes de détection d’intrusion pour
fiable, externe aux sources de données utilisées pour l’entraîner, avant de générer une réponse.                                         protéger les infrastructures,
La RAG étend ainsi les capacités déjà puissantes des LLM à des domaines spécifiques ou à la base de
connaissances interne d’une organisation, le tout sans qu’il soit nécessaire de réentraîner le modèle. Il s’agit                      des mesures organisationnelles :
d’une approche économique pour améliorer les résultats du LLM et que ceux-ci restent cohérents, précis et utiles                        élaboration de politiques, notamment de sécurité de l’information basée sur des normes ISO 27001 et ISO 27002,
dans de nombreux contextes.                                                                                                              ainsi que de gestion des droits relatifs à la protection des données (« droits RGPD ») des personnes,
Avantages                                                            Inconvénients                                                      analyse des risques, passant notamment par les analyses d’impact sur la protection des données (PIA) pour
identifier et gérer les risques liés aux données personnelles,
La RAG améliore les systèmes d’IA en intégrant                        La mise en œuvre de la RAG peut être plus complexe.               sensibilisation et formation des membres de l’organisation aux bonnes pratiques de sécurité et de protection des
des connaissances externes, fournissant des résultats                 Il nécessite une intégration fluide entre les systèmes             données,
plus précis et contextuellement pertinents.                           de récupération et de génération.
 des mesures physiques :
La RAG réduit les coûts et les risques liés à la confi-               L’utilisation de données externes peut poser des risques
dentialité car elle n’exige pas de réentraînement                     en matière de sécurité et de confidentialité, c’est pourquoi      protection des locaux par accès sécurisés à l’aide d’alarmes, de détecteurs de mouvement, de systèmes anti-
des modèles avec des données sensibles contrairement                  la RAG doit être nécessairement sécurisée.                         intrusion, de portes et armoires fermées à clé voire de vidéosurveillance si cela est pertinent,
au fine-tuning.                                                                                                                         archivage intermédiaire réel, à savoir des espaces physiques ou numériques d’archives cloisonnés avec un accès
La qualité des résultats générés dépend fortement de
limité à quelques personnes dûment habilitées.
la qualité et de la pertinence des données récupérées.

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

LES INTERACTIONS ET COMPARAISONS                                                                                                                  UTIILISATEUR
ENTRE LLM, RAG ET FINE-TUNING
REQUÊTE
Le fine-tuning et la RAG (Retrieval Augmented Generation) sont deux
approches complémentaires qui visent à améliorer les performances
d’un modèle de langage (LLM), selon les besoins de spécialisation,
de réactivité ou de confidentialité.                                                                                                                       LLM – MODÈLE DE LANGAGE

La RAG peut être une alternative ou un complément                   Modèle d’intelligence artificielle entraîné sur de vastes ensembles de textes et
au fine-tuning lorsqu’on ne souhaite                         données, capable de comprendre, générer ou résumer le langage humain.
pas ou ne peut pas modifier le modèle.
(ex. : pour des raisons de coût, de confidentialité
ou de réactivité).

RAG
FINE-TUNING
Génération augmentée de récupération

Amélioration d’un LLM en intégrant                                      Personnalisation du LLM sur un jeu de données spécifiques
des connaissances externes issues                                            (classification, chatbot, traduction...), nécessitant
de sources fiables                                                  un ré-entraînement partiel ou complet du modèle.

RAG SÉCURISÉE                                            LLM fine-tuné comme base
Données                                                                                                              dans un système RAG,
pour qu’il soit à la fois
externes                                   Version renforcée de la RAG intégrant des filtres                         spécialisé et connecté
récupérées                                     de sécurité pour garantir la confidentialité                        à une base de connaissances
et la fiabilité des données utilisées.                                     externe.

RÉPONSES/                                      RÉPONSES/                                  RÉPONSES/                       RÉPONSES/
CONTENUS                                       CONTENUS                                   CONTENUS                        CONTENUS

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

ENJEUX LIÉS À L’UTILISATION
DE L’INTELLIGENCE ARTIFICIELLE
POUR LA PROFESSION D’AVOCAT

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

ENJEUX LIÉS À L’UTILISATION DE
L’INTELLIGENCE ARTIFICIELLE
POUR LA PROFESSION D’AVOCAT
La capacité de l’intelligence artificielle générative à produire, entre autres,             en matière de propriété intellectuelle : les textes et contenus générés        en matière de protection des données (à caractère personnel ou non) :
du texte, des clauses contractuelles, des résumés de jurisprudence, des                       par l’IA peuvent violer des droits d’auteur existants ou poser des             les outils d’IA présentent un risque de divulgation de données
analyses juridiques, des brouillons de rédaction d’actes juridiques, etc.,                    questions sur la titularité des œuvres produites.                              confidentielles et stratégiques pour le cabinet, mais également des
présente des implications profondes pour la profession d’avocat (et pour                                                                                                     données personnelles des clients, et notamment des « catégories
les professionnels du droit de manière générale).                                           en matière d’automatisation des tâches et ses conséquences : l’IA               particulières de données » ou données sensibles. Ainsi, l’utilisation de
générative permet de gagner énormément de temps en automatisant                ces outils soulève régulièrement des questions sur la conformité
Plusieurs problématiques et défis se posent ainsi aux cabinets qui ont eu                     un certain nombre de tâches chronophages, voire rébarbatives,                  effective à la législation de l’Union européenne, et notamment le
ou souhaitent avoir recours à cette technologie :                                             généralement à faible valeur ajoutée (comme la recherche                       respect du Règlement général sur la protection des données (RGPD).
 en matière de qualité et de fiabilité des données générées : les outils                     jurisprudentielle ou la recherche de documents).
 liés à une perte de compétence des avocats : comme bon nombre
d’IA peuvent intégrer dans leurs réponses les fameux « biais » et                           Cette situation est susceptible d’induire un besoin moindre en                 d’études le soulignent déjà, le recours systématique, ou à tout le moins
« hallucinations » qui, dans le cas notamment d’analyses juridiques ou                      personnel peu qualifié ou avec un niveau plutôt junior, mais nécessite         généralisé, à des outils d’IA fait peser le risque pour le professionnel
de recherches de jurisprudence, pourraient entraîner des litiges ou des                     une expertise toujours élevée de vérification et d’adaptation des              d’affaiblir ses aptitudes intellectuelles et cognitives, notamment
sanctions pour faute professionnelle si elles étaient d’aventure reprises                   résultats fournis par les outils d’IA. Certaines tâches pourraient même,       concernant le raisonnement juridique, par perte d’habitude de faire ses
sans vérification.                                                                          comme la rédaction standardisée ou la recherche, se voir être                  propres recherches, de rédiger par lui-même et de faire preuve d’esprit
En outre, certaines IA génératives entraînées sur des données                               complètement externalisées à un outil d’IAG, ce qui entraînerait une           critique.
générales ont tendance à produire des réponses non adaptées à des                           redéfinition totale des rôles et des responsabilités au sein d’un cabinet.
Cette baisse des compétences et de la capacité d’analyse, à force de se
cas spécifiques et trop sommaires.                                                        en matière de formation professionnelle : il est naturellement conseillé        « reposer » sur la machine, aura également comme conséquence
aux avocats de se former à l’utilisation des outils d’IA, notamment afin       mécanique de faire « stagner » le niveau des outils d’IA car le jeu de
Enfin, l’utilisation d’outils d’IA juridique ayant recours à de grands                                                                                                     données sur lequel ils se baseront à l’avenir reposera sur des corpus
modèles de langage (LLM) d’origine américaine (GPT, Claude, etc.)                           de leur apprendre à formuler les meilleurs prompts possibles. En
contrepartie, cela va nécessairement entrainer à terme des                     déjà eux-mêmes générés par des IA, peu uniformisés et moins
pourra multiplier les « biais » (et éventuellement des                                                                                                                     originaux, avec « un peu moins de génie » généré par les
« hallucinations ») de droit anglo-saxon, à défaut de réponses fiables                      investissements financiers pour le cabinet et un temps non négligeable
alloué à ces questions. .                                                      professionnels du droit.
basées sur un système romano-civiliste.

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

 liés à une dévaluation de l’image du travail des avocats : une automatisation accrue et une utilisation                 liés à l’utilisation à deux vitesses par la profession des outils d’IA : s’il semble incontestable que l’IAG soit
banalisée des outils d’IA au sein des cabinets pourraient amener leurs clients à douter de la réelle valeur             une véritable source d’opportunités pour les avocats, sa généralisation risque de créer une fracture de plus
ajoutée des réponses et conseils fournis par les avocats et entraîner de fait une dépréciation de l’image de la         en plus grande entre ceux qui vont maîtriser les outils et qui pourront les utiliser – notamment en fonction
profession, par la possibilité de survenance d’au moins trois situations :                                              du coût et de la formation – et ceux qui ne voudront ou ne pourront pas opérer de transition vers ce type
d’outils.
 une uniformisation des « productions » juridiques par l’utilisation des mêmes outils (par exemple la
génération automatique de contrats basés sur les mêmes modèles) au détriment de l’inventivité et de
l’innovation,
 liés aux destructions d’emploi : même si les résultats des outils d’IA sont toujours basés sur des modèles
probabilistes, et bien que ces outils ne « raisonnent » pas, la question de la valeur ajoutée d’un assistant
 une remise en question des tarifs pratiqués voire une baisse potentielle mécanique de ces tarifs ;                    juridique, d’un apprenant (stagiaire, alternant) ou d’un profil junior pourrait se poser face à la puissance et à
 à l’inverse, une stabilité, voire une augmentation de ces tarifs du fait du coût d’utilisation des outils d’IA        la rapidité des réponses générées.
pesant sur les cabinets, répercuté sur les bénéficiaires.

NOTA
Sur le sujet du coût, l’accès à l’IA sera vécu différemment en fonction de la taille
du cabinet, des tarifs relativement élevés pouvant exclure d’office les petits
cabinets.

 liés à la dépendance aux outils d’IA : l’abandon plus ou moins marqué du savoir-faire humain et/ou la place
trop importante laissée à la technologie dans l’élaboration des tâches juridiques présente(nt) le risque pour
le cabinet de :
 s’exposer mathématiquement à des failles de sécurité plus nombreuses et parfois spécifiques
(cyberattaques, vol ou atteinte à la confidentialité des données, pannes, violation du droit d’auteur ou du
droit de la propriété intellectuelle, etc.), par le fait de ne faire appel systématiquement qu’à des outils
informatiques interconnectés et qui ne seraient pas sécurisés,
 diminuer potentiellement son autonomie stratégique face à de grandes entreprises technologiques
(OpenAI, Anthropic, Amazon, Microsoft, etc.), le lieu d’hébergement des LLM et la nationalité de la société
détenant les serveurs hébergeant les données, notamment si elle est américaine, pouvant limiter la
souveraineté des données et poser un problème supplémentaire en matière de respect du RGPD (cf.
supra).

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

CRITÈRES À PRENDRE EN CONSIDÉRATION
DANS UNE PERSPECTIVE
DE CHOIX D’UN OUTIL D’IA JURIDIQUE

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

CRITÈRES À PRENDRE EN CONSIDÉRATION
DANS UNE PERSPECTIVE
DE CHOIX D’UN OUTIL D’IA JURIDIQUE
FONCTIONNALITÉS                                                                             SOUVERAINETÉ DES DONNÉES

On peut classer globalement les outils d’intelligence artificielle générative              Les éléments à prendre en compte sont par ordre de priorité :                 Néanmoins, même si un modèle propriétaire indique que les données
en deux grandes familles :                                                                                                                                               téléchargées ne seront pas réutilisées, cette assertion n’est en général ni
1. le lieu d’hébergement des données des clients (France, voire Union
prouvable ni vérifiable. Un doute légitime peut donc subsister sur la
 les éditeurs juridiques traditionnels et legaltechs, les systèmes de                        européenne),
question.
recherche documentaire, de recherche avancée ou « augmentée », etc.,
2. la nationalité de l’entreprise détenant les serveurs hébergeant les
 les outils à pluguer sur le propre contenu du cabinet, les systèmes d’IA                                                                                               Il n’est ainsi ni suffisant ni finalement pertinent de ne s’en tenir qu’aux
données des clients (française, voire européenne [au sens du droit
de productivité, les « super assistants », etc.                                                                                                                        conditions générales d’utilisation des sociétés éditant les outils d’IA.
communautaire], et excluant toute entreprise qui dispose dans son
Ensuite, l’outil devra être choisi pour répondre aux besoins spécifiques de                   droit national de dispositions extraterritoriales permettant aux           La seule manière d’éliminer les risques liés à la souveraineté, en plus des
l’avocat : recherche jurisprudentielle, analyse de contrats, rédaction                        autorités de l’état correspondant de réquisitionner des données            éléments mentionnés précédemment, et de garantir l’étanchéité et la
assistée, etc.                                                                                stockées sur des serveurs appartenant aux entreprises de sa                confidentialité pour les données du cabinet « injectées » dans l’outil d’IA
nationalité, comme les entreprises américaines en l’état actuel de leur    sont :
Dans le prolongement, il convient d’identifier les fonctionnalités qui vont à
législation),
terme être proposées de manière native par tous les outils, ou presque,                                                                                                   l’anonymisation totale préalable des données,
telles que les résumés des décisions de justice, leur traduction si                        3. le lieu d’hébergement des données du grand modèle de langage (LLM)          l’installation en local du LLM sur les propres instances du cabinet (par
étrangères ou encore la génération de mémos juridiques.                                       utilisé (France, voire Union européenne),                                    exemple à partir d’un modèle open source comme Llama ou Mistral AI).
À l’inverse, une piste intéressante serait de privilégier et sélectionner des              4. la nationalité de l’entreprise détenant les serveurs hébergeant les        Les outils qui devraient ainsi être privilégiés en priorité sont ceux qui
outils qui proposent des fonctionnalités rares, même si d’ailleurs elles ne                   données du LLM (même caractéristique qu’exposé précédemment au             intègrent dans leurs process et fonctionnalités l’ensemble des mesures
seraient encore à un instant T qu'à l'état balbutiant.                                        point n° 2).                                                               exposées dans cette section.
Enfin, l’un des critères de choix de l’outil sera sa délimitation ou sa                    Un prérequis est que l’outil d’IA choisi ne réutilise pas des données à des
spécialisation au(x) droit(s) couvert(s) par l’avocat (droit pénal, droit des              fins d’entraînement du ou des grand(s) modèle(s) de langage utilisé(s) et
affaires, droit international…).                                                           ne transmette aucune donnée à ce ou ces LLM. Sans surprise, l’ensemble
des outils audités affirment tous appliquer ce principe au sein de leur
solution.

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

CONFIDENTIALITÉ ET SÉCURISATION DES DONNÉES                                                                           FIABILITÉ
Les éléments à prendre en considération sont :                                                                         Les éléments à prendre en considération sont :
 le chiffrement des données des clients, aussi bien en transit (protocoles HTTPS et TLS) qu’au repos (avec un          la présence obligatoire de sources ponctuant tous les contenus générés par l’outil, avec un lien direct pointant
algorithme de chiffrement suffisant, tel que l’AES-256), avec une détention et une gestion par le cabinet de la        vers une entité extérieure hébergeant par exemple la décision de justice visée,
clé de chiffrement,                                                                                                   la source visée doit être indiscutable et de confiance,
 l’anonymisation des données des clients,                                                                              la présence d’un système de RAG (Retrieval Augmented Generation) pour peu qu’il soit correctement bâti et
 la non-réutilisation des données des clients pour entraîner un LLM propriétaire (cf. supra) et le                      sécurisé,
cloisonnement nécessaire pour arriver à cette fin avec le rajout d’une RAG sécurisée,                                 l’origine du LLM utilisé et ce, s’il n’était pas français ou européen, afin d’éviter les biais de Common Law et
 la suppression ou l’anonymisation automatique, voire au bout d’un temps court défini, des prompts formulés             privilégier ceux de droit continental,
après réponse de l’outil d’IA,                                                                                        les certificats, labels et codes de conduite respectivement obtenus et suivis par les sociétés éditrices d’outils
 les certifications et labels de la société ainsi que son respect de certains codes de conduite orientés IA,            d’IA.
 l’impossibilité pour les salariés des outils d’IA d’accéder aux données des avocats, ou à défaut des
Il est recommandé aux professionnels de tester les outils avant utilisation en conditions réelles et d'évaluer les
habilitations strictes d’accès,
performances spécifiques des modèles d'IA dans le domaine juridique, sous forme de benchmarks spécifiques à
 la journalisation comprenant celle des personnes éventuellement habilitées à accéder aux données (cf. point          l’aide de jeux de données du type « LegalBench ».
précédent),
 les tests de sécurité numérique effectués (très) régulièrement,
 les mesures de sécurité physique mises en place, notamment :
 lorsque les LLM sont hébergés en local dans les sociétés,
 chez les prestataires, et particulièrement les hébergeurs,
 tout autre mesure organisationnelle ou technique de sécurité mise en œuvre qui viendrait renforcer la
sécurité de l’ensemble de la solution.

De manière globale, et même si cet aspect ne concerne pas uniquement la sécurité, le respect de la conformité
au RGPD est un bon indicateur pour les avocats concernant la prétendue robustesse d’un outil et sa résistance
théorique aux attaques informatiques.
Il peut être donc conseillé aux avocats de challenger les éditeurs d’outils d’IA juridiques par ce biais, ce qui est
d’ailleurs pour ces premiers une obligation au sens de l’article 28.1 du RGPD (qui prévoit le recours uniquement
à des sous-traitants présentant des garanties suffisantes quant à la mise en œuvre de mesures techniques et
organisationnelles appropriées).

LIEU D’HÉBERGEMENT                                             RÉUTILISATION/COMMUNICATION                                     MESURES
DES DONNÉES                                                    DES DONNÉES                                                     DE SÉCURITÉ

DOCTRINE
 Allemagne, Francfort – hébergement AWS.                    Pas de réutilisation des données par le LLM.                  Les questions posées à l’IA sont réalisées sous le compte
 Pas de transfert à OpenAI aux États-Unis.                     de Doctrine, de sorte qu’on ne peut pas savoir quelle
FONCTIONNALITÉS                                                                              Engagement de non-réentrainement                              recherche le client a effectué. Toutes les données sont
CAS D’USAGE                                                                                   des modèles sur les données utilisateurs.                     supprimées. Il n’y a donc aucun transfert à OpenAI. De la
 Le chatbot : assistant                                                                                                                                          pseudonymisation des requêtes au chiffrement des
conversationnel classique pour                                                                                                                                  données, Doctrine détient la clé de chiffrement.
faciliter la recherche juridique,
 La « Doctrine Flow » qui permet
d’automatiser la gestion
administrative du contentieux
et la rédaction de documents,
 Le module « Detect » qui permet
d’analyser un grand nombre de
documents très rapidement                                                  DÉPLOIEMENT                                                                SPÉCIFICITÉS OUTIL/SOCIÉTÉ
pour une meilleure compréhension
du dossier,
 Le module « Tableau »
qui permet de générer un tableau           COÛT                                        ACCOMPAGNEMENT                                   LABELS/CERTIFICATIONS/                          REMARQUES/
de jurisprudence avec des                                                              À LA PRISE EN MAIN                               CODES DE CONDUITE                               OBSERVATIONS
colonnes personnalisées.

 Doctrine Pro : 2 094 € HT par an.          Formations,                                    Code de conduite sur l’IA générative,         Doctrine est accompagné par la
LLM
UTILISÉ(S)
 Doctrine Flow : 1 392 € HT par an.         Tutoriels,                                     Code de conduite de la legaltech              CNIL pour la conformité au RGPD
 Support client dédié.                           sur l’IA juridique,                           notamment en matière d’IA
 GPT4-o (OpenAI)                     Tarifs dégressifs en fonction du nombre                                                      Certification ISO 27001,                      générative. L’Autorité nationale de
Hébergé sur Microsoft Azure         de licences prises.                                                                          Membre du Hub IA de Bpifrance.                protection des données personnelles
a déjà contrôlé Doctrine, de 2020 à
2022, avec une absence de sanction
à la clé.

LIEU D’HÉBERGEMENT                                         RÉUTILISATION/COMMUNICATION                                       MESURES
DES DONNÉES                                                DES DONNÉES                                                       DE SÉCURITÉ
GENIA-L
(LEFEFEBVRE DALLOZ)                    France,                                                  GenIA-L ne s’entraîne pas avec les données personnelles          GenIA-L a plusieurs mesures de sécurité pour éviter les
Assistant recherche                   hébergement Microsoft Azure.                             de ses clients, mais exclusivement à partir de la base           fuites et les abus de données : en respectant les normes
documentaire de Lefebvre Dalloz.                                 RGPD et en protégeant les données des clients.
& production                                                                                L’IA traite les questions sans besoin de données liées à
La solution privilégie la confidentialité des utilisateurs et
des clients spécifiques. Les données personnelles restent
la sécurité des données.
FONCTIONNALITÉS                                                                             confidentielles sauf si le client les fournit expressément
CAS D’USAGE                                                                                 au moyen de la fonction de feedback dans l’interface.            En clair, tout est fait « by design » afin qu’aucune donnée
Cette solution n’utilise donc pas des données issues de          client ne soit exposée aux SI d’OpenAI et que rien ne soit
 Synthèse de réponse à une
l’interaction avec l’utilisateur pour améliorer ses réponses     jamais stocké (stateless ou Zero Data Retention).
question posée basée sur les fonds
Lefebvre Dalloz,                                                                                ou pour s’entraîner davantage.
 Synthèse de documents,
 Tableau de cas pratiques,
explication juridique permettant
d’analyser les bases légales et
arguments en lien avec la question
posée,
DÉPLOIEMENT                                                                 SPÉCIFICITÉS OUTIL/SOCIÉTÉ
 Explication en langage non-expert
(adaptée à des non-juristes),
 Tableau de conclusions,
 Arguments de doctrine                       COÛT                                        ACCOMPAGNEMENT                                    LABELS/CERTIFICATIONS/                           REMARQUES/
administrative « pour et contre »,                                                      À LA PRISE EN MAIN                                CODES DE CONDUITE                                OBSERVATIONS
 Analyse de documents,
 Questions alternatives.
 250 € HT par mois                           Formations,                                   Certification ISO 27001 en cours.              Lefebvre Dalloz surveille l’évolution du
(ne comprend pas l’accès au fonds           Accompagnement personnalisé,                                                                  LLM Mistral, en remplacement d’Open
LLM                                documentaire Dalloz) pour                   Support technique.                                                                            AI, car la société souhaite renforcer la
UTILISÉ(S)                         une équipe inférieure à 50 juristes                                                                                                        souveraineté de sa solution. Solution
 GPT4-o (OpenAI)                                                                                                                                                                   utilisée par le Barreau de Paris et
Hébergé sur Microsoft Azure                                                                                                                                                       offerte aux avocats pendant un an.
(France)

LIEU D’HÉBERGEMENT                                            RÉUTILISATION/COMMUNICATION                                 MESURES
DES DONNÉES                                                   DES DONNÉES                                                 DE SÉCURITÉ

JIMINI (ODYSAI)                            France,                                                    Les données d’un client ne sont jamais partagées avec         Chiffrement 256 bits des données au repos
Copilot d’IA pour les                         hébergements Scaleway [ISO 27001, 27017,                   d’autres ni avec un tiers.                                     et en transit.
27018, 9001 et HDS].                                                                                                     Sécurité physique des données avec formation
professionnels du droit                                                                                   Les données de recherche peuvent être prises, de
des employés, accès sécurisé aux locaux
manière sécurisée, à partir de la base de données
et surveillance 24h/24.
FONCTIONNALITÉS                                                                                     documentaire du cabinet.
 Contrôle d’accès basé sur le principe du moindre
CAS D’USAGE
privilège.
 Analyse sourcée dans de grandes                                                                                                                                       Tests réguliers pour identifier et corriger d’éventuelles
bases documentaires des cabinets,                                                                                                                                      vulnérabilités.
 Audits et grilles d’analyse de volumes
importants de documents en conseil
et contentieux,
 Assistant rédactionnel « Draft »
(réalisation de premières versions de                                             DÉPLOIEMENT                                                                   SPÉCIFICITÉS OUTIL/SOCIÉTÉ
contrats, conclusions, mémos, …),
 Correction orthographique, de mise en
page et des références croisées avec
surbrillance des modifications                    COÛT                                         ACCOMPAGNEMENT                                   LABELS/CERTIFICATIONS/                        REMARQUES/
 Traductions juridiques assistées par IA,                                                       À LA PRISE EN MAIN                               CODES DE CONDUITE                             OBSERVATIONS
 Recherche juridique croisée avec les
décisions en open data et les bases
internes du cabinet,                        Licence à 150 € par mois et par             Formation et accompagnement                    Certification ISO 27001.                   L’outil utilise principalement des
 Publipostage intelligent via des             utilisateur. Dégressif en fonction           ad hoc lors de la prise en main,                                                           données open source fiables
trames évolutives.                           du nombre de licences souscrites             en présentiel ou en ligne,                                                                 (Légifrance, Cour de cassation, etc.)
et de la taille du cabinet.                 Accompagnement technique                                                                   ainsi que les données internes des
LLM
UTILISÉ(S)
et service client en continu,                                                              cabinets (valorisation et exploitation de
 Ressources d'aide en ligne,                                                                données souvent non structurées et mal
 Combinaison de modèles                                                                    formations à l'IA juridique.                                                               utilisées). En partenariat avec Gide
propriétaires et open source                                                                                                                                                         depuis mars 2025. La fonction « Draft »
(start-up membre du Mistralship
peut directement interagir avec Word et
de Mistral (Mistral AI)
Hébergé chez Microsoft Azure                                                                                                                                                         y être intégrée.
(France et Suède)

LIEU D’HÉBERGEMENT                                            RÉUTILISATION/COMMUNICATION                                MESURES
DES DONNÉES                                                   DES DONNÉES                                                DE SÉCURITÉ

JURI’PREDIS                        Pays-Bas et Allemagne,                                     L’apprentissage du LLM à partir des requêtes des clients   Les données au repos chez l’hébergeur sont chiffrées,
Outil d’aide à la décision                hébergement DigitalOcean (acteur américain)                est désactivé.                                             mais nous ne savons pas qui détient les clés de
certifié DPF jusqu’au 14 mars 2026.                                                                                   chiffrement

FONCTIONNALITÉS
CAS D’USAGE
 Moteur de recherche
jurisprudentielle,
 Commentaire de décisions,
 détection automatique
des références juridiques
dans des documents,
DÉPLOIEMENT                                                                    SPÉCIFICITÉS OUTIL/SOCIÉTÉ
 Veilles sur l’actualité juridique
spécialisée,
 Accès aux informations légales,
COÛT                                             ACCOMPAGNEMENT                               LABELS/CERTIFICATIONS/                      REMARQUES/
financières et contentieuses des
entreprises,                                                                                À LA PRISE EN MAIN                           CODES DE CONDUITE                           OBSERVATIONS
 Publication de formalités légales.

 45 € HT par mois pour un compte                NC                                         NC                                       Juri’Predis n’a pour le moment pas
LLM                                individuel (engagement de 12 mois).                                                                                                  développé sa propre IA générative.
UTILISÉ(S)                        100 € HT par mois pour des comptes                                                                                                   L’entreprise indique avoir fait le choix
 Mistral (Mistral AI)
multiples de cabinet (engagement                                                                                                     de développer ses solutions en lien et
Hébergé sur Microsoft Azure            de 12 mois).                                                                                                                         en conformité avec le cadre
déontologique, notamment par des
mécanismes de pseudonymisation des
données. Juri’Predis a mis en place une
RAG permettant d’obtenir des réponses
plus précises, plus contextuelles et plus
récentes selon les données fournies.
L’outil propose, au final, une aide à la
décision.

LIEU D’HÉBERGEMENT                                         RÉUTILISATION/                                             MESURES
DES DONNÉES                                                COMMUNICATION DES                                          DE SÉCURITÉ
DONNÉES
 France,                                                  Aucune interaction ni requête effectuée avec l’outil       Base de données versée dans une RAG :
Gravelines – hébergement OVH [ISO 27001 et HDS].         n’est conservée ni accessible par d'autres systèmes         aucune recherche vers l’extérieur,
ou par des tiers.                                          Recherches sécurisées et chiffrées avant transfert vers
JUS AI ASSISTANT                                                                                                                                         leurs serveurs (protocole HTTPS-TLS 1.2 et algorithme de
Jus Mundi a appliqué la « Zero Retention Policy » :
(JUS MUNDI)                                                                                les données, transmises vers les serveurs Azure et
chiffrement AES-256),
 Serveurs sécurisés et conformes aux standards
retournées ensuite, seront supprimées
internationaux de sécurité des données personnelles
immédiatement. Ainsi, il n’y aura pas de possibilité,
FONCTIONNALITÉS                                                                                                                                      (hébergement OVH),
CAS D’USAGE
même avec le Cloud Act, de revenir dessus et de
 Identifiants de connexion bénéficiant d’un très haut degré
savoir ce qu’il s’est passé.
 Recherche juridique, conception                                                                                                                          de sécurisation : mots de passe hachés (cryptage par
de mémos de recherche,                                                                                                                                   empreinte irréversible sans possibilité de décryptage).
 Interaction avec une affaire
particulière,
 Système de questions/réponses                                       DÉPLOIEMENT                                                SPÉCIFICITÉS OUTIL/SOCIÉTÉ
(sourcées),
 Rédaction d’arguments
juridiques,
 Analyse de documents,                    COÛT                           ACCOMPAGNEMENT                          LABELS/CERTIFICATIONS/                        REMARQUES/
 Traduction juridique.                                                   À LA PRISE EN MAIN                      CODES DE CONDUITE                             OBSERVATIONS

LLM                            Entre 1 500 € et 3 000 €      Tutoriels,                           Certification ISO 27001.                    À la base spécialisée dans le droit international et dans
UTILISÉ(S)                      par an en fonction            Support client.                                                                   l’arbitrage, la solution évolue et intègre aujourd’hui le droit du
du package retenu.                                                                                               sport et le droit maritime. à venir : le droit social, les droits de
 GPT4-o (OpenAI)                                                                                                                                      l’Homme, la protection de l’environnement, le droit fiscal, etc.
Version fine-tunée
Par l’utilisation de GPT-4, c’est le droit anglo-saxon qui ressort
Hébergé sur Microsoft Azure
naturellement le plus, et Jus Mundi a une compréhension plus
fine des concepts anglo-saxons. Jus Mundi investit également
pour entraîner leur LLM sur du droit continental avec une vraie
représentation du droit civil.
L’enjeu est que les outils de la plateforme puissent passer d’un
concept civiliste à un concept anglo-saxon sans problème
majeur

LIEU D’HÉBERGEMENT                                            RÉUTILISATION/                                       MESURES
DES DONNÉES                                                   COMMUNICATION DES                                    DE SÉCURITÉ
DONNÉES
LAMYLINE (LAMY LIAISONS)                       France                                                     Environnement dédié et sécurisé où l’ensemble des      Cloud privé réservé et sécurisé,
Plateforme juridique d’IA native                                                                            prompts posés est cloisonné, de sorte que les          Chiffrement en AES 256 bits de toutes les données,
données des utilisateurs ne se répercutent pas dans    Conformité du matériel de cryptographie à la norme
FONCTIONNALITÉS                                                                                       ChatGPT.                                                FIPS 140-2.
CAS D’USAGE
L’environnement du chatbot juridique est lui aussi
 Assistant IA conversationnelle et illimité,                                                                    sécurisé et n’interroge pas le web.
 Assistant IA+ dédié à la jurisprudence,
 Analyse IA des documents éditoriaux et du
document de l’utilisateur (discussion avec le
document, identification des points clés,
résumé et traduction),
 Création IA de mémos juridiques sur la base
des documents Lamyline + documents de                                               DÉPLOIEMENT                                                       SPÉCIFICITÉS OUTIL/SOCIÉTÉ
l’utilisateur (disponible en septembre 2025)
 Création et amélioration de documents
juridiques de l’utilisateur (contrat, droit des
sociétés, etc.) fonction disponible en                   COÛT                           ACCOMPAGNEMENT                                  LABELS/CERTIFICATION/                   REMARQUES/
septembre 2025.                                                                         À LA PRISE EN MAIN                              CODES DE CONDUITE                       OBSERVATIONS
 Toutes les fonctionnalités Lamyline New :
recherche classique, veille, modèle d’actes,       Le recours à la plateforme    Formations, support client.                  NC                                     Lamy Liaisons a intégré nativement l’IA et n’a pas fait le
fiches pratiques, synthèses, calculateurs,
Lamyline coûte 1 700 € par    Conférences d’actualités et formations                                               choix de créer une solution IA séparée comme peuvent le
etc.), dont toute la doctrine, la documentation
officielle (jurisprudence, doctrine                 an, les prix étant             dédiées à l’IA directement intégrées au                                              faire les concurrents GenIA-L ou Lexis+AI par exemple
administrative, revues Lamy, etc.)                  dégressifs en fonction du      sein de la plateforme.                                                               (API LLM).
volume de comptes.                                                                                                  Lamy Liaisons travaille aujourd’hui avec des UX/UI
LLM                                                                                                                                                            designers afin de comprendre comment réfléchit et
UTILISÉ(S)                                                                                                                                                     s’exprime chaque professionnel du droit utilisateur du
 GPT4-o (OpenAI)                                                                                                                                                         système d’intelligence artificielle. Ils analysent
Hébergé sur Microsoft Azure                                                                                                                                             l’ensemble des contenus avec l’idée in fine d’améliorer
l’expérience utilisateur.
 RAG combinant LLM et les contenus                                                                                                                                       Les fonctionnalités IA Lamyline peuvent être directement
propriétaires Lamy Liaisons et toute la
intégrées dans Microsoft 365.
documentation officielle pour fournir des
réponses précises et fiables.                                                                                                                                           Les données d’entreprise Pappers sont elles-aussi
directement intégrées à la plateforme.

LIEU D’HÉBERGEMENT                                           RÉUTILISATION/                                              MESURES
DES DONNÉES                                                  COMMUNICATION DES                                           DE SÉCURITÉ
DONNÉES
LEGORA                             Union européenne (Microsoft Azure),                        La plateforme ne réutilise jamais les données des           Approche « Zero Trust »,
Plateforme d’IAG à destination               Union européenne (AWS).                                    avocats pour entraînement.                                  Cloisonnement des environnements de manière étanche,
des professionnels du droit,                                                                                                                                        Chiffrement des données en transit (TLS 1.2 ou 1.3) et au
Il existe même une exemption pour la revue humaine
notamment les avocats                                                                                sur l’infrastructure Microsoft.
repos (AES-256 certifié FIPS 140-2),
 La plateforme offre au client la possibilité de gérer ses
Legora partage exclusivement les données avec ses            propres clés de chiffrement.
FONCTIONNALITÉS                                                                                  sous-traitants (Azure, AWS, Cloudflare, DeepL) dans
CAS D’USAGE
le but d’héberger et traiter les données strictement
 Analyse de documents en masse,                                                                          nécessaires. Ces prestataires sont soumis à des
 Recherche d’éléments factuels sur un                                                                    accords de confidentialité et de traitement des
très grand volume de données,                                                                           données.
 Analyse de contrats, de pièces, de
stratégies et chat avec sourcing précis,
 Plateforme multilingue, traduction
illimitée,
 Implémentation directe dans Word,                                               DÉPLOIEMENT                                                                    SPÉCIFICITÉS OUTIL/SOCIÉTÉ
 Assistant de rédaction de conclusions
sur la base d’un modèle cabinet,
 Résumé de jurisprudence,
 Recherches juridiques.
COÛT                                         ACCOMPAGNEMENT                                    LABELS/CERTIFICATION/                          REMARQUES/
À LA PRISE EN MAIN                                CODES DE CONDUITE                              OBSERVATIONS
LLM
UTILISÉ(S)                          Licence nominative standard à partir de      Accompagnement personnalisé lors de             Certifications ISO 27001:2022 et SOC 2         Les données ne sont pas transférées
3 000 € HT par an. Les prix sont fortement   l’intégration incluant des sessions de          Type II.                                       hors de l’Union européenne. La
 GPT4-o (OpenAI)                            dégressifs et des tarifs « cabinet » sont    formation en ligne, des démonstrations et                                                      plateforme se déclare conforme au
Hébergé sur Microsoft Azure,
proposés sur demande (les tarifs sont        un support technique continu. Un guide                                                         RGPD.
 Claude Sonnet 4 (Anthropic)                établis en fonction du nombre                détaillé est également fourni pour une                                                         Elle met un point d’honneur à ne pas
Hébergé chez Amazon Bedrock,               d’utilisateurs et/ou du volume de données    prise en main rapide. Legora accompagne                                                        toucher aux données du cabinet.
 L’éditeur teste actuellement               traitées).                                   ses clients sur place dans leurs bureaux                                                       La plateforme ne pratique pas le fine-
certains modèles open source.                                                           français sur tout le territoire.                                                               tuning.
Création de workflows sur-mesure,
permettant d'enchaîner plusieurs tâches
y compris celles effectuées par des
agents autonomes.

LIEU D’HÉBERGEMENT                                             RÉUTILISATION/                                               MESURES
DES DONNÉES                                                    COMMUNICATION DES                                            DE SÉCURITÉ
DONNÉES
 France,                                                     Impossibilité de réutilisation des données par des            Protocoles de sécurité « maison » et robustes mis en place
hébergements, local chez Lexbase à Paris 16e                tiers avec des modèles de langage open source                  dans le data center local ou les clouds utilisés,
et externalisé chez AWS Paris.                              hébergés dans le data center situé dans les locaux            Souveraineté de l’IA générative par l’installation des
LEXBASE INTELLIGENCE &                                                                                   de Lexbase et sur AWS Paris.                                   algorithmes de Lexbase sur les propres serveurs des
JP INTELLIGENCE (LEXBASE)                                                                                                                                                clients,
Aucune donnée n’est communiquée à des tiers, à
 Anonymisation des prompts tant que la solution n’est pas
Chatbot d’IA générative et outils                                                                          l’exception du prompt saisi par l’utilisateur ainsi que
totalement internalisée,
de recherche jurisprudentielle                                                                            les paragraphes pertinents des sources
 Serveurs et clusters sont redondés,
sélectionnées et envoyées au LLM Mistral
et d’IA générative                                                                                  (internalisation en cours).
 Mises en place de load balancers pour la charge
et de firewalls pour les intrusions,
Les données des utilisateurs ne sont pas réutilisées          Installation de connexions via SSO ou via des MFA
FONCTIONNALITÉS
CAS D’USAGE                                                                                        pour entraîner les modèles.                                    (Multi-Factor Authentification).

 Recherche juridique et
documentaire,
DÉPLOIEMENT                                                                        SPÉCIFICITÉS OUTIL/SOCIÉTÉ
 Résumé de décisions,
 chatbot de questions/réponses
en droit,
 Identification de décisions de justice          COÛT                                         ACCOMPAGNEMENT                                    LABELS/CERTIFICATION/                           REMARQUES/
avec une grande précision factuelle                                                          À LA PRISE EN MAIN                                CODES DE CONDUITE                               OBSERVATIONS
 Réponses sourcées sur un sujet
 L’IA n’existe que dans le pack             Formations et conférences en présentiel et       Code de conduite de la legaltech sur l’IA      Lexbase met au cœur de son ouvrage le
à 1 395 € HT par an pour un individuel.    à distance ou hybrides pour sensibiliser à        juridique,                                     concept de sécurité juridique et, à ce titre,
LLM
 Pour un cabinet de + de 100 avocats,       l’utilisation de l’IA et son application au      Charte éthique de l’IA,                        lie dans la plupart des cas ses résultats
UTILISÉ(S)
avec autant de connexions, le prix du      droit. Aide à l’hébergement des données          Charte des données personnelles                proposés aux sources du droit en
 LLM open source (confidentiels)            pack contenu doctrinal + IA est compris    directement chez les clients et non sur des       (Lexbase),                                     vigueur. Le syllogisme est respecté. Les
Hébergés dans les locaux de                entre 12 000 et 25 000 € HT selon le       clouds propriétaires. Hotline pour les           Descriptif technique des solutions             sources sont intègres, fiables et
Lexbase et sur AWS (France)                nombre d’avocats                           clients aux heures ouvrées.                       (Lexbase),                                     accessibles intégralement.
+ agentique
 Le pack contenu doctrinal + IA                                                              Charte de la CEPEJ,                            Elles sont constituées des ouvrages, des
 Mistral (Mistral AI) pour une partie       en illimité est de 105 € TTC par an par                                                     Certification iso 27001 AWS et Azure.          revues, des décisions de justice et des
du conversationnel                         avocat si l’ordre le souscrit pour tous                                                                                                     textes de lois.
Hébergé chez Microsoft Azure               ses avocats (offre mutualisée ordinale).                                                                                                    L’actionnaire majoritaire est un avocat en
(Europe).                                                                                                                                                                              exercice et un membre du directoire est
un avocat omis.

RÉUTILISATION/
LIEU D’HÉBERGEMENT
COMMUNICATION                              MESURES DE SÉCURITÉ
DES DONNÉES
DES DONNÉES
   France et Union européenne,              Lexis+AI n’utilise pas les données des      Toutes les données fournies par      Les données sont transmises en            Autres mesures :
Paris et Francfort (Microsoft),          clients pour ajuster ou former ses LLM.     les clients sont chiffrées           toute sécurité grâce au chiffrement       – centre d’opérations et de sécurité, 24h/24 et
Paris et Dublin (AWS)                    Les utilisateurs peuvent supprimer à        pendant leur transfert via des       TLS 1.2, norme du secteur, et               7j/7 pour surveiller les systèmes et les
tout moment l’historique des prompts.       protocoles de transfert              permettent un chiffrement de 2048           applications afin de détecter et de contenir
LEXIS+AI                                                             Les partenaires ne peuvent pas              sécurisés utilisant les normes       bits. LexisNexis utilise une autorité       rapidement les événements malveillants
entraîner les modèles personnalisés à       de chiffrement du secteur : le       de certification de confiance qui           potentiels,
(LEXISNEXIS)                                                            partir des données. En outre, la solution   chiffrement au repos utilise         délivre un certificat numérique TLS       – tous les problèmes liés à la production sont
Assistant IA adossé au fonds                                                   utilise des fournisseurs tiers de           l’algorithme AES-256 et              pour informer les utilisateurs de la        suivis dans un système de tickets avec une
technologie approuvés par des               s’applique également aux copies      sécurité du service. Les clés               analyse des causes profondes (ACR),
documentaire Lexis+                                                         processus d’examen de sécurité. Tous        principales et de sauvegarde. La     cryptographiques sont gérées de           – requêtes, prompts et conversations attachés
les modèles déployés par LexisNexis         rotation des clés est                manière centralisée selon une               aux documents supprimés au bout de 90
FONCTIONNALITÉS                                                          utilisent des connexions dédiées,           automatique. Seuls les               méthodologie standard du secteur            jours,
CAS D’USAGE                                                              cryptées et authentifiées qui respectent    propriétaires opérationnels pré-     afin de garantir la mise en place de      – documents cryptés, chiffrés et supprimés
des normes de sécurité élevées. Toutes      identifiés ou les processus          processus de génération, de                 après 10 minutes d’inactivité ; aucun
 Recherche conversationnelle,                                                les données sont cryptées et restent        autorisés ont accès aux clés de      distribution, de stockage,                  document n’est conservé in fine.
 Assistant rédactionnel,                                                     sous le contrôle de LexisNexis à tout       chiffrement via un coffre-fort       d’archivage, de récupération et de
 Résumé et synthèse                                                          moment.                                     sécurisé.                            destruction. L’accès aux clés
de jurisprudence (fiches),                                                                                                                                   cryptographiques est réservé au
 Résumé automatique                                                                                                                                           personnel autorisé.
et comparatif des documents,
 Résumé de décisions.
DÉPLOIEMENT                                                                                SPÉCIFICITÉS OUTIL/SOCIÉTÉ
LLM
UTILISÉ(S)
COÛT                                                  ACCOMPAGNEMENT                                       LABELS/CERTIFICATION/                                     REMARQUES/
 GPT4-o (OpenAI)
À LA PRISE EN MAIN                                   CODES DE CONDUITE                                         OBSERVATIONS
Hébergé sur Microsoft Azure
(France).
Entre 5 000 et 6 000 € pour tous les services            Formations,                                      Certifications AWS de conformité aux normes                Le LLM Mistral AI est en phase de test chez
 Claude 3 Sonnet (Anthropic)    (500 € par an pour la base LexisNexis + IAG).            Webinaires,                                      ISO/IEC :                                                  LexisNexis, la société souhaitant éviter les
Hébergé chez Amazon Bedrock    L’accès à la base de données seule sans IA sera                                                             ISO 9001:2015.          ISO/IEC 27018:2019              biais de Common Law et revenir à un modèle
 Support client.
(France)                       de 3 000 € par an (260 € par mois).                                                                         ISO/IEC 27017:2015  ISO/IEC 27701:2019                  de droit continental.
 ISO/IEC 20000-          ISO 22301:2019                  Pour augmenter la fiabilité des réponses, la
 Infrastructure de Lexis+AI
1:2018                 ISO/IEC 27001:2022              société a mis en place une RAG afin d’éviter les
Hébergée sur Microsoft Azure
hallucinations et les inventions, notamment de
et Amazon AWS
Certifications SOC 2 Type II et SOC 3 Type II : Audit      jurisprudence.
LexisNexis réalisé entre le 1er février 2024 et le 31
janvier 2025

LIEU D’HÉBERGEMENT                                             RÉUTILISATION/                                                 MESURES
DES DONNÉES                                                    COMMUNICATION DES                                              DE SÉCURITÉ
DONNÉES
NOTAE AI                     Allemagne (Hetzner).                                         Aucune donnée n’est transmise à l’éditeur du LLM              Authentification sécurisée via Clerk,
Outil d’aide                  France (OVH).                                                 (fine-tuning).                                                Création d’une BDD séparée pour chaque profession/partenaire
et accès à un environnement propre (exemple : cnb.notae.ai),
à la décision                Possibilité de se fixer sur OVH uniquement.
 Aucune conservation des données input/output
 Chiffrement des données en transit entre l’utilisateur,
des partenaires.
les serveurs et les bases de données (protocole TLS 1.3),
FONCTIONNALITÉS                                                                                L’éditeur du modèle n’a accès à aucune donnée,                Suppression automatique des données et documents sur les
CAS D’USAGE                                                                                     ni requête du client.                                          serveurs suite à l’action de l’utilisateur,
 Audits externes réguliers : dernier en date novembre 2024,
 Retranscriptions et comptes-
 Tests d’intrusion réguliers (aucune vulnérabilité à risque
rendus automatiques à partir
d'enregistrements audio,
détectée).
 Synthèses basées sur des notes
audio,
 Assistant rédactionnel
(pré-rédaction de rapports
d’audit, de synthèses de dossier,
DÉPLOIEMENT                                                                   SPÉCIFICITÉS OUTIL/SOCIÉTÉ
d’assignation, de mises
en demeure, etc. et mise en
forme automatique) à des fins
d’aide à la décision.                      COÛT                                          ACCOMPAGNEMENT                                  LABELS/CERTIFICATION/                               REMARQUES/
À LA PRISE EN MAIN                              CODES DE CONDUITE                                   OBSERVATIONS
LLM
UTILISÉ(S)                      99 € HT par mois (offre annuelle à 990 € HT    Démo en visio,                               Certification ISO 27001 (en cours                 Possibilité de s’adapter aux attentes et de
 Claude 3 Sonnet (Anthropic)         par an). Offres dégressives sur mesure.        Tutoriel vidéo/articles,                      – audit d’ici la fin du 1er semestre 2025).       passer par des modèles de Mistral ou
Hébergé par Google Cloud Vertex     Frais en plus pour de nouvelles                Accompagnement en phase de test                                                                 autres si souhaité. Contrat de « zero data
AI en Belgique (possibilité         fonctionnalités à venir.                        offert,                                                                                         rétention » (une fois la conversion faite,
de passer par AWS                                                                  Personnalisation/création/itération                                                             suppression automatique des données
pour un hébergement en France).                                                     sur les règles de rédaction comprises                                                           audio/texte chez Gladia).
dans l’abonnement,                                                                              à noter : suppression automatique de l’audio
 Sous-traitant « Gladia » pour
de leurs serveurs dès que la conversion
l’enregistrement des sessions                                                      Disponibilité via chat/téléphone
Données hébergées en France                                                                                                                                                         texte est réalisée pour limiter les sources
(formateur assigné).
(OVH).                                                                                                                                                                              de données. Retranscription écrite
uniquement. La technologie « speech-to-
text » permet de séparer les voix et de
distinguer ainsi les intervenants. Peut se
plugger aux Teams des clients.

RÉUTILISATION/
LIEU D’HÉBERGEMENT
COMMUNI-CATION DES                                      MESURES DE SÉCURITÉ
DES DONNÉES
DONNÉES
   France exclusivement,               Aucune transmission de données à des tiers. L’outil       Effacement effectif et définitif des documents sur décision de suppression du client,
ORDALIE                           hébergement Scaleway [ISO 27001,    « Legal OS » permet de connecter les archives du          Aucune copie ou sauvegarde des fichiers après leur suppression, ni par Ordalie ni par
Outil d’aide à la décision                27017, 27018, 9001 et HDS] et       cabinet de manière sécurisée. En cas d’import de           ses partenaires qui pourraient être impliqués dans le traitement des documents,
Azure.                              leurs propres sources, les environnements sont            Chiffrement systématique de chaque fichier temporairement stocké
cloisonnés pour éviter tout partage ou                     sur les serveurs avec l’algorithme AES-256,
FONCTIONNALITÉS                                                         entraînement sur les documents utilisateurs.              Connexions sécurisées en HTTPS,
CAS D’USAGE                                                             Ordalie n’entraîne pas ses modèles d’IA sur les           Aucun salarié non autorisé ne peut avoir accès aux fichiers,
données de ses utilisateurs mais sur des données          Tous les serveurs sont journalisés.
 Recherche simple ou approfondie
en open data.
d’informations,
 Recherche documentaire dans
des sources externes (françaises
et européennes), dans le web
ou dans les documents internes                                             DÉPLOIEMENT                                                            SPÉCIFICITÉS OUTIL/SOCIÉTÉ
de l’utilisateur
 Workflows : chaînes d’agents IA
entraînés et spécialisés sur des
cas d’usage spécifiques :                                                      ACCOMPAGNEMENT                                 LABELS/CERTIFICATION/                               REMARQUES/
rédaction, analyse multi-
COÛT
documents, chronologie d’un
À LA PRISE EN MAIN                             CODES DE CONDUITE                                   OBSERVATIONS
dossier, préparation d’audiences,
comparaison de contrats et           Offre Standard/Individuelle       Présentiel ou à distance,                    Certification SOC 2 en cours (Type I ou II        Modèles d’IA développés spécialement par Ordalie et entrainés
compilation de commentaires.          à 57€ HT par mois et par          Tutoriels et documentation en ligne,          à confirmer),                                     exclusivement sur du droit français. Certains modèles sont publiés en
utilisateur                       Documentation écrite dédiée.                 Code de conduite de la legaltech sur l’IA         open source. Les seuls LLM non open source sont utilisés uniquement à
LLM                               Offre Vault/Organisation à                                                       juridique.                                        la toute fin d’un process, soit pour rédiger un document complet ou la
UTILISÉ(S)                        partir de 115€ HT par mois et                                                                                                      réponse finale. Les espaces entre chaque utilisateur/cabinets sont
par utilisateur.                                                                                                                   cloisonnés sur le serveur d'Ordalie. Nous proposons aussi des serveurs
 Mistral (Mistral AI)
dédiés en fonction des besoins du client. Les seuls développeurs
Hébergé chez Microsoft Azure
salariés à temps plein d’Ordalie travaillant sur les fonctionnalités liées à
(France)
la mise en ligne de documents peuvent accéder aux fichiers dont le
 GPT4-o (OpenAI)                                                                                                                                                          traitement a abouti à une erreur, uniquement à des fins de correction.
Hébergé sur Microsoft Azure                                                                                                                                              Les cabinets peuvent notifier à Ordalie leur refus qu’il soit procédé à la
(France)                                                                                                                                                                 correction d’erreurs et/ou leur demander de supprimer les fichiers
concernés. Dans tous les cas, l’utilisation du fichier est strictement
limitée à ces salarisés autorisés et à la correction. Les copies des
fichiers créées à des fins de correction sont irrémédiablement détruites
24 heures après la survenance de l’erreur. En partenariat avec le
Barreau de Paris.

RÉUTILISATION/
LIEU D’HÉBERGEMENT DES DONNÉES                                                                                            MESURES DE SÉCURITÉ
COMMUNICATION DES DONNÉES

 France,                                            L’outil n’utilise pas les données pour s’entraîner davantage.         Analyse du code par des outils de SCA et de DAST,
SEPTEO BRAIN (SEPTEO)                      hébergeur français.                                Septeo a mis en place la RAG combinant les forces des modèles         Tests de surface externes continus par l’équipe Red Team
d’intelligence artificielle (IA) basés sur l’extraction et sur la      Septeo,
FONCTIONNALITÉS                                                                            génération. L’IA RAG fournit des résultats précis qui tirent le       Tests d’intrusion au minimum annuels par l’équipe Red Team
CAS D’USAGE                                                                                meilleur parti des connaissances préexistantes et peut                 Septeo,
également traiter et consolider ces connaissances pour créer          Sensibilisations spécifiques des développeurs.
 Recherches en langage naturel pour
étayer une base documentaire,                                                                  des réponses, des instructions ou des explications uniques.
 Extraction de données qualifiées,                                                              Celles-ci sont adaptées au contexte et rédigées dans un langage
 Relève automatique d’informations                                                              proche de celui des humains.
dans les documents, y compris par
océrisation,
 Création de dossiers par importation
automatique, potentiellement des
données des comptes-rendus, échanges,
enregistrements, rendez-vous à venir,
etc., des avocats utilisant Teams,
 Analyse jurisprudentielle qui irait                                               DÉPLOIEMENT                                                                      SPÉCIFICITÉS OUTIL/SOCIÉTÉ
interroger des données échangées
via le RPVA et qui sont renseignées
dans la plateforme,                                                                                                                                                                             REMARQUES/
COÛT                                        ACCOMPAGNEMENT                                   LABELS/CERTIFICATION/
 Contrôle, correction et classement
automatiques de la donnée/d’un fichier,                                                       À LA PRISE EN MAIN                               CODES DE CONDUITE                                OBSERVATIONS
 Identification de notions juridiques,
contextualisation et renvoi vers           60 € par mois (+500 € pour l’installation    Formations,                                   Certification ISO 27001.                       Septeo prétend être en avance sur ses
Legifrance,                                 dans une entité.                             Accompagnement personnalisé,                                                                  concurrents concernant le chantier de la
 Questions/réponses,                                                                      Support technique.                                                                            contextualisation et du raisonnement
 Génération de résumés                                                                                                                                                                   « comme un avocat » en étant capable
 Génération de contenus et de clauses,
 Tableaux comparatifs et synthèse de
de lui faire des suggestions et lui
plusieurs documents.                                                                                                                                                                    proposer des choix au sein de ses
dossiers.
LLM
UTILISÉ(S)
 LLM open source,
dont Mistral (Mistral AI)
Hébergé chez Microsoft Azure

RÉUTILISATION/ COMMUNICATION
LIEU D’HÉBERGEMENT DES DONNÉES                                                                                                                 MESURES DE SÉCURITÉ
DES DONNÉES

 En local, directement sur la machine de l'utilisateur.               Aucune réutilisation possible de la part de Cedie, toutes les données      Installation de la solution exclusivement On-Device
CEDIE                                                                                                sont hébergées localement sur la machine de l'utilisateur. Cedie            entièrement hors-ligne ; de ce fait, il n'est pas obligatoire de
Application bureau traitant                                                                                    n'accède à aucune donnée.                                                   disposer d’une connexion Internet pour interagir avec les
données via l’outil.
localement les données

FONCTIONNALITÉS
CAS D’USAGE
   Organisation, extraction,
recherches, résumé de
documents.
DÉPLOIEMENT                                                                                 SPÉCIFICITÉS OUTIL/SOCIÉTÉ
LLM
UTILISÉ(S)
   Small Language Models (SLMs)                                                                     ACCOMPAGNEMENT                                         LABELS/CERTIFICATION/                                 REMARQUES/
exécutés localement sur le poste
COÛT
utilisateur.
À LA PRISE EN MAIN                                     CODES DE CONDUITE                                     OBSERVATIONS

 Tarifs non disponibles à présent, l’outil             Formations,                                         N/C                                                   Cedie est la seule application sur le marché
étant encore en version de test avec un               Tutoriels,                                                                                                 qui permet d'exécuter des modèles d'IA
nombre d'utilisateurs restreint.                      Support client dédié.                                                                                      localement, sans aucun risque de violation du
secret professionnel. Toutes les données des
utilisateurs restent stockées sur leurs
machines.

RÉUTILISATION/ COMMUNICATION
LIEU D’HÉBERGEMENT DES DONNÉES                                                                                                          MESURES DE SÉCURITÉ
DES DONNÉES

 France et Allemagne (OVH).                                    Predictice déclare n’utiliser aucun contenu traité pour entraîner les      Authentification des utilisateurs via un mot de passe,
PREDICTICE                                                                                     modèles et de fonctionner via un RAG sécurisé, pour un respect strict      Accords de confidentialité auprès du personnel,
annoncé du secret professionnel et de la confidentialité des données       L'ensemble des actions réalisées sur les serveurs et sur le
utilisateurs.                                                               code source de Predictice est contrôlé,
   Chiffrement des données en transit via le protocole TLS 1.2, et
FONCTIONNALITÉS                                                                                                                                                              la transmission de chaque donnée utilisateur est chiffrée de
CAS D’USAGE                                                                                                                                                                  bout-en-bout par le protocole HTTPS,
   Sauvegardes quotidiennes des données et réplication des
   Recherche et analyse de
données dans plusieurs datacenters,
l’information juridique
   Toutes les politiques de sécurité et de gestion des données
(jurisprudence, textes de loi,
chez Predictice sont centralisées dans leur « Trust Center » :
actualité),
https://trust.predictice.com. (l’accès peut être demandé).
   Accès aux données légales et
financières des entreprises,
   Assistant : outil
conversationnel,
   Fonctionnalités d’analyse, de                                                 DÉPLOIEMENT                                                                           SPÉCIFICITÉS OUTIL/SOCIÉTÉ
comparaison, de traduction et
de résumé de documents.

COÛT                                           ACCOMPAGNEMENT                                        LABELS/CERTIFICATION/                                REMARQUES/
LLM
UTILISÉ(S)                                                                              À LA PRISE EN MAIN                                    CODES DE CONDUITE                                    OBSERVATIONS
GPT4-o (OpenAI)
Hébergé sur Microsoft Azure             Abonnements dépendant du nombre               Formations,                                            Certifications ISO 27001 et de mise en              Procédures de conservation et de
(Union européenne)                       d’utilisateur au sein de la structure.        Ateliers pratiques,                                     conformité SOC 2 Type 2 en cours.                    suppression des données conformes aux
 Support client réactif.                                Certifications ISO27001, SOC 2 Type II,              meilleures pratiques,
Claude 3 Sonnet (Anthropic), Hébergé                                                                                                            ISO27018, EU-US Privacy Shield Framework,           Données clients supprimées à la fin de la
aux États-Unis                                                                                                                                  Gold CSA STAR, PCI DSS Certification pour            relation contractuelle,
le système d’authentification utilisé par           Accords de confidentialité signés par tous
Predictice.                                          les collaborateurs et prestataires.

RÉUTILISATION/ COMMUNICATION
LIEU D’HÉBERGEMENT DES DONNÉES                                                                                                                   MESURES DE SÉCURITÉ
DES DONNÉES

 Google Cloud Platform (France et Belgique).                       Aucune réutilisation et aucun accès des données par un tiers. Les           Chiffrement AES256 de toutes les données au repos,
HAIKU                                                                                           données restent sur le sol européen. Le client reste l'unique                chiffrement HTTPS-TLS 1.3 en transit,
IA juridique                                                                                      propriétaire de ses données et des données qu'il produit avec Haiku.        Authentification via OAuth 2.0,
Aucun LLM ne sauvegarde ou ne réutilise les données, les données            contrôle d'accès sur principe du moindre privilège (ex : les
qui y transitent sont éphémères.                                             employés de Haiku n'ont accès à aucune donnée appartenant
aux clients),
FONCTIONNALITÉS                                                                                                                                                                  Rotation régulière des clés de sécurité,
CAS D’USAGE                                                                                                                                                                      Clé de chiffrement possédée par Haiku mais possibilité
prochaine de laisser le client être seul propriétaire de sa clé.
   Recherche juridique en langage
naturel sur les données internes
du cabinet et bases
jurisprudentielles/légales,
   Analyse mono et multi-
documentaire : synthèse, analyse
de risques, délais, chronologie,                                                DÉPLOIEMENT                                                                             SPÉCIFICITÉS OUTIL/SOCIÉTÉ
identification des
acteurs/sources,
   Rédaction libre & Capacité à
générer des documents de plus
COÛT                                              ACCOMPAGNEMENT                                         LABELS/CERTIFICATION/                                  REMARQUES/
de 30 pages, en reprenant le
style d’écriture d’un document                                                               À LA PRISE EN MAIN                                     CODES DE CONDUITE                                      OBSERVATIONS
fourni en modèle,
   Extraction massive                    À partir de 95 €/mois/utilisateur + 6 € par      Formation individuelle et/ou collective incluse       Certification ISO 27001 en cours. Code de             Haiku a noué des partenariats officiels avec
d’informations                         tranche de 10 Go pour la connexion à une          dans l’abonnement.                                     conduite sur l'IA générative.                          les principaux éditeurs de GED, notamment
sur plusieurs centaines de             GED.                                             Tutoriels & support client dédié.                                                                             Secib (Septeo) et Xelya (Diapaz).
documents.                                                                                                                                                                                            Grâce à ces partenariats, Haiku est en
mesure de se connecter à la GED du client,
LLM                                                                                                                                                                                                  sans configuration complexe, et de valoriser
UTILISÉ(S)                                                                                                                                                                                           la base documentaire d'un cabinet en
 Combinaison de LLMs open source                                                                                                                                                                          quelques jours.
et propriétaires.
Hébergés chez Microsoft Azure
(France et Suède), Google Cloud
Platform (France et Belgique).

Grille de lecture – Synthèse des consultations effectuées par le groupe de travail sur l’intelligence artificielle

SYNTHÈSE
(sous couvert d’évolution et en fonction des éléments déclarés, trouvés et/ou transmis par les sociétés)

France                            Oui, détention souveraine de la clé

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
France, Allemagne

Doctrine

SOCIÉTÉ HÉBERGEANT LE LLM                                                              CONFIDENTIALITÉ                               PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                            DES DONNÉES                                                            Pseudonymisation
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                        DONNÉES DES CLIENTS
LES DONNÉES                                                                                        DE LA SOCIÉTÉ ACCESSIBLES
Américaine (AWS)                                                                                Aucun accès possible des salariés

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                           MESURES DIVERSES SUPPLÉMENTAIRES
Pseudonymisation des requêtes. Chiffrement des données
« Zero data retention » (ZDR)
et détention par Doctrine de la clé de chiffrement

France                           N/C probablement oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
France

Lefebvre Dalloz

SOCIÉTÉ HÉBERGEANT LE LLM                                                            CONFIDENTIALITÉ                           PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                           DES DONNÉES                                                       N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                   DONNÉES DES CLIENTS
LES DONNÉES                                                                                   DE LA SOCIÉTÉ ACCESSIBLES
Américaine (Microsoft)                                                                          N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                         MESURES DIVERSES SUPPLÉMENTAIRES
« Zero data retention »
Sécurité déclarée comme robuste

France, Suède                          oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
France

Jimini

SOCIÉTÉ HÉBERGEANT LE LLM                                                               CONFIDENTIALITÉ                             PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Française (Mistral) et américaine (Microsoft)                           DES DONNÉES                                                        Pseudonymisation
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                     DONNÉES DES CLIENTS
LES DONNÉES                                                                                     DE LA SOCIÉTÉ ACCESSIBLES
Française (Scaleway)                                                                             Aucun accès possible des salariés

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                              MESURES DIVERSES SUPPLÉMENTAIRES
Pas de réutilisation des données par le LLM déclarée par Jimini
Formation régulière des employés, surveillance des accès,
Chiffrement des données, mais sans précision de qui détient la clé de chiffrement
tests réguliers pour identifier et corriger d’éventuelles vulnérabilités

France                               oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
oui
Pays-Bas, Allemagne

Juri’Predis

SOCIÉTÉ HÉBERGEANT LE LLM                                                                    CONFIDENTIALITÉ                           PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                             DES DONNÉES                                                           Pseudonymisation
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                          DONNÉES DES CLIENTS
LES DONNÉES                                                                                          DE LA SOCIÉTÉ ACCESSIBLES
Américaine (Digital Ocean)                                                                                Aucun accès possible

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                                   MESURES DIVERSES SUPPLÉMENTAIRES
Pas de réutilisation des données par le LLM déclarée par Juri’Predis
Déclaration de conformité au RGPD sur les aspects de sécurité
RAG sécurisée
Pseudonymisation des données
Chiffrement des données, mais sans précision de qui détient la clé de chiffrement

France                             oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
oui
France

Jus Mundi

SOCIÉTÉ HÉBERGEANT LE LLM                                                                 CONFIDENTIALITÉ                          PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                            DES DONNÉES                                                        Anonymisation
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                      DONNÉES DES CLIENTS
LES DONNÉES                                                                                      DE LA SOCIÉTÉ ACCESSIBLES
Française (OVH)                                                                              Salariés habilités pour ce qu’ils ont à en connaître

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                                MESURES DIVERSES SUPPLÉMENTAIRES
RAG sécurisée
Données randomisées ou supprimées après utilisation, mots de passe hachés
« Zero data retention » : la donnée retournée à Jus Mundi après requête vers
Azure est immédiatement supprimée (aucun risque FISA)

France                          Oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Oui
France

Lamy Liaisons

SOCIÉTÉ HÉBERGEANT LE LLM                                                            CONFIDENTIALITÉ                          PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                           DES DONNÉES                                                    N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                  DONNÉES DES CLIENTS
LES DONNÉES                                                                                  DE LA SOCIÉTÉ ACCESSIBLES
N/C                                                                         Salariés habilités ayant besoin d'en connaître

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                           MESURES DIVERSES SUPPLÉMENTAIRES
RAG et environnement dédiés et sécurisés dans lequel l’ensemble des prompts est cloisonné
Environnement dédié, conformité du matériel de cryptographie
de sorte que les données ne se répercutent pas dans ChatGPT

France                          Oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
Union européenne

Legora

SOCIÉTÉ HÉBERGEANT LE LLM                                                               CONFIDENTIALITÉ                    PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaines (Microsoft, AWS et Amazon Bedrock)                               DES DONNÉES                                               N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                 DONNÉES DES CLIENTS
LES DONNÉES                                                                                 DE LA SOCIÉTÉ ACCESSIBLES
Américaines (Microsoft et AWS)                                                                         N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                              MESURES DIVERSES SUPPLÉMENTAIRES
« Zero Trust »
Pas de fine-tuning
Chiffrement des données avec possibilité de maîtrise de la clé de chiffrement

France                            N/C, probablement

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
France

Lexbase

SOCIÉTÉ HÉBERGEANT LE LLM                                                              CONFIDENTIALITÉ                            PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft) et en local chez Lexbase                          DES DONNÉES                                                        Anonymisation
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                     DONNÉES DES CLIENTS
LES DONNÉES                                                                                     DE LA SOCIÉTÉ ACCESSIBLES
Américaine (AWS) et en local chez Lexbase                                                                             N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                             MESURES DIVERSES SUPPLÉMENTAIRES
Anonymisation des données
Serveurs et clusters sont redondés, firewalls pour lutter contre les intrusions,
Hébergement partiel en local des LLM et des données
connexions SSO ou MFA

France                              Oui, détention souveraine de la clé

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Oui
France, Allemagne, Dublin

LexisNexis

SOCIÉTÉ HÉBERGEANT LE LLM                                                                   CONFIDENTIALITÉ                               PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaines (Microsoft, AWS et Amazon Bedrock)                               DES DONNÉES                                                              Non, mais suppression au bout de quelques minutes / jours
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                           DONNÉES DES CLIENTS
LES DONNÉES                                                                                           DE LA SOCIÉTÉ ACCESSIBLES
Américaines (Microsoft et AWS)                                                                                   N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                                  MESURES DIVERSES SUPPLÉMENTAIRES
Pas de réutilisation des données déclarée par LexisNexis
Points finaux privés, surveillance 24/7, tests de pénétration par des tiers
Chiffrement des données, mais sans précision de qui détient la clé de chiffrement

France                         Oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Non
France, Allemagne

Notae

SOCIÉTÉ HÉBERGEANT LE LLM                                                             CONFIDENTIALITÉ                            PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Google)                             DES DONNÉES                                                      N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                    DONNÉES DES CLIENTS
LES DONNÉES                                                                                    DE LA SOCIÉTÉ ACCESSIBLES
Française (OVH) et allemande (Hetzner)                                                                            N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                          MESURES DIVERSES SUPPLÉMENTAIRES
« Zero data retention » : la donnée retournée à Notae après requête
Audits externes, tests d’intrusion réguliers
vers Google est immédiatement supprimée (aucun risque FISA)

France                           Oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Non
France

Ordalie

SOCIÉTÉ HÉBERGEANT LE LLM                                                                CONFIDENTIALITÉ                         PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft) et en local chez Ordalie                           DES DONNÉES                                                     N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                    DONNÉES DES CLIENTS
LES DONNÉES                                                                                    DE LA SOCIÉTÉ ACCESSIBLES
Française (Scaleway) et américaine (Azure)                                                                            Aucun accès possible des salariés

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                               MESURES DIVERSES SUPPLÉMENTAIRES
Pas de réutilisation des données déclarée par Ordalie
Journalisation des serveurs
Chiffrement des données, mais sans précision de qui détient la clé de chiffrement

France                          N/C, probablement oui

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Oui
France

Septeo

SOCIÉTÉ HÉBERGEANT LE LLM                                                                 CONFIDENTIALITÉ                            PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaine (Microsoft)                             DES DONNÉES                                                       N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                      DONNÉES DES CLIENTS
LES DONNÉES                                                                                      DE LA SOCIÉTÉ ACCESSIBLES
Française (N/C)                                                                             N/C

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                              MESURES DIVERSES SUPPLÉMENTAIRES
RAG sécurisée : pas de réutilisation des données des clients par le LLM
Analyse du code et sensibilisation des développeurs, tests de surface et d’intrusion

En local sur la machine de l’utilisateur                        N/A

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
En local sur la machine de l’utilisateur

Cedie

SOCIÉTÉ HÉBERGEANT LE LLM                                                                 CONFIDENTIALITÉ                            PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
N/A                               DES DONNÉES                                                      N/A
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                       DONNÉES DES CLIENTS
LES DONNÉES                                                                                       DE LA SOCIÉTÉ ACCESSIBLES
N/A                                                                             N/A

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                               MESURES DIVERSES SUPPLÉMENTAIRES
Aucune réutilisation possible de la part de Cedie, toutes les données sont hébergées
Installation exclusivement On-Device, formations et tutoriels,
localement sur la machine de l'utilisateur.
tarifs à venir (outil encore en phase de test).

Union Européenne et États-Unis                               Oui, en transit (et probablement au repos)

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
Oui
France et Allemagne

Predictice

SOCIÉTÉ HÉBERGEANT LE LLM                                                                  CONFIDENTIALITÉ                            PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaines                             DES DONNÉES                                                           N/C (peut-être précisé dans le « Trust Center »)
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                         DONNÉES DES CLIENTS
LES DONNÉES                                                                                         DE LA SOCIÉTÉ ACCESSIBLES
Française                                                                                Salariés habilités ayant besoin d’en connaître

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                               MESURES DIVERSES SUPPLÉMENTAIRES
Aucune réutilisation déclarée par Predictice, les données sont annoncées
Certifications ISO et Soc Type en cours
comme n’étant pas réutilisées pour entraîner les LLM.

Union Européenne                           Oui, en transit et au repos

LIEU D’HÉBERGEMENT
RAG SÉCURISÉE
DES DONNÉES
N/C
France, Belgique et Suède

Haiku

SOCIÉTÉ HÉBERGEANT LE LLM                                                                CONFIDENTIALITÉ                                PSEUDONYMISATION / ANONYMISATION
SOUVERAINETÉ
ET SÉCURISATION
Américaines                              DES DONNÉES                                                          N/C
DES DONNÉES

SOCIÉTÉ HÉBERGEANT                                                                                          DONNÉES DES CLIENTS
LES DONNÉES                                                                                          DE LA SOCIÉTÉ ACCESSIBLES
Américaine                                                                                 Les salariés n’ont accès à aucune donnée des clients

RÉUTILISATION DES DONNÉES DES CLIENTS PAR LE LLM                                              MESURES DIVERSES SUPPLÉMENTAIRES
Aucune réutilisation déclarée par Haiku, les données sont annoncées comme
Certifications ISO en cours, partenariats avec des GED
n’étant pas réutilisées pour entraîner les LLM.

LE CONSEIL NATIONAL DES BARREAUX
EST À VOTRE ÉCOUTE

Par téléphone au 01 53 30 85 60
de 8 h 30 à 19 h 00
Par courrier électronique :
cnb@cnb.avocat.fr

Sur les réseaux sociaux

Au siège
180 boulevard Haussmann - 75008 Paris

## CNB news item: le CNB adopte un guide sur la déontologie et l'intelligence artificielle (17 mars 2026)

**Source.** Publisher: Conseil national des barreaux (CNB). Title: Le CNB adopte un guide sur la déontologie et l’Intelligence artificielle - CNB. URL: https://cnb.avocat.fr/actualite/le-cnb-adopte-un-guide-sur-la-deontologie-et-l-intelligence-artificielle Edition / in-force date: 17 mars 2026. Retrieved: 2026-12-18. Method: automated download; converted by HTML tag stripping; site navigation, cookie notices and contact blocks removed. SHA-256 of original: 59efb7e7a952766308c458c5b55dc1ce18a400da942c06482c647bab23a6457e. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: news item (non-binding).

17 mars 2026
Le CNB adopte un guide sur la déontologie et l’Intelligence artificielle
Ce document propose un cadre déontologique complet pour accompagner les avocats dans l’usage des outils d’intelligence artificielle générative.

Ce guide vise à identifier les opportunités offertes par ces technologies tout en rappelant les exigences fondamentales de la profession : protection du secret professionnel, respect du RGPD, compétence, prudence, indépendance, information et fixation équilibrée des honoraires.
Conçu comme un guide opérationnel, il présente les risques, les bonnes pratiques, des recommandations concrètes ainsi que des exemples jurisprudentiels récents.
Cet outil a pour objectif d’aider chaque avocat à intégrer l’IA dans sa pratique de manière responsable, sécurisée et conforme aux principes essentiels de la profession.

À télécharger
Télécharger le guide

## CNB page « Mettre l'IA générative au service de la pratique de l'avocat »

**Source.** Publisher: Conseil national des barreaux (CNB). Title: Mettre l’IA générative au service de la pratique de l’avocat - CNB. URL: https://cnb.avocat.fr/mettre-l-ia-generative-au-service-de-la-pratique-de-l-avocat Edition / in-force date: not stated. Retrieved: 2026-12-18. Method: automated download; converted by HTML tag stripping; site navigation, cookie notices and contact blocks removed. SHA-256 of original: 7575abf107ddc85ab625a6104183df54548d78487f57dde57e4a6ffe2276408c. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: explanatory web page (non-binding).

Mettre l’IA générative au service de la pratique de l’avocat
L’IA n’est plus à considérer comme une perspective lointaine mais comme une réalité déjà à l’œuvre dans le paysage professionnel des avocats. L’usage de l’intelligence artificielle générative se multiplie et tend à transformer les pratiques quotidiennes. Cette évolution ne se traduit pas seulement par un gain de productivité : elle interroge plus profondément le rôle de l’avocat dans un environnement où l’accès à l’information n’a jamais été aussi simple.

Loin d’être une simple question technologique, l’intelligence artificielle constitue un véritable sujet stratégique pour l’avenir de la profession d’avocat, appelant à la fois vigilance, formation et capacité d’adaptation.

L’enjeu n’est pas plus de savoir s’il faut l’intégrer à l’activité de l’avocat mais davantage de garantir l’intégration de ses outils de manière maîtrisée, tout en garantissant le respect des principes fondamentaux qui fondent la profession d’avocat : déontologie, confidentialité et responsabilité.

Appréhender l’impact

Pour comprendre la rupture technologique de l’IA générative, la CNB a lancé une étude inédite en adoptant un double regard : celui des avocats eux-mêmes et celui de leurs interlocuteurs – principalement leurs clients, qu’ils soient particuliers, entreprises ou acteurs du secteur public.

Consulter les enseignements de cette enquête
Accompagner l’adoption de l’IA générative

Le CNB a conduit des travaux ayant pour but d’aider les avocats à se familiariser avec l’intelligence artificielle générative, afin qu’ils comprennent et intègrent cette technologie dans leur pratique professionnelle.

Il en résulte un guide pratique permettant aux avocats de mieux appréhender les usages possibles de l’intelligence artificielle générative, ainsi que les défis qu’elle soulève.

Ce guide propose également des bonnes pratiques et des règles de vigilance afin de permettre une utilisation éclairée, responsable et sécurisée de ces outils dans le cadre de son exercice professionnel.

Télécharger le guide pratique
Le CNB a ensuite mis à disposition de la profession une grille d’auto-évaluation permettant de guider les avocats dans le choix des logiciels juridiques augmentés par une ou plusieurs couche(s) d’intelligence artificielle générative, en fonction des fonctionnalités qu’ils proposent et au regard des règles professionnelles et déontologiques.

À cet effet, le guide compare les outils proposés par les éditeurs et attire l’attention de la profession sur les points de vigilance concernant notamment la souveraineté, la confidentialité et la sécurisation des données des cabinets, ainsi que la possible réutilisation des données des clients des avocats par les grands modèles de langage d’IA, et ce afin d’évaluer les forces et faiblesses de ces outils.

Télécharger la grille d’analyse
Fixer un cadre déontologique

Le CNB a œuvré à l’élaboration d’un guide pratique opérationnel, présentant les risques, les bonnes pratiques, des recommandations concrètes ainsi que des exemples jurisprudentiels récents en matière d’IA générative.

Cet outil a pour objectif d’aider chaque avocat à intégrer l’IA dans sa pratique de manière responsable, sécurisée et conforme aux principes essentiels de la profession.

Document réservé aux avocat
Télécharger le guide pratique

## CNB news item: le CNB accompagne toujours plus la profession dans l'utilisation de l'IA générative (18 juin 2025)

**Source.** Publisher: Conseil national des barreaux (CNB). Title: Le CNB accompagne toujours plus la profession dans l'utilisation de l'IA générative - CNB. URL: https://cnb.avocat.fr/actualite/le-cnb-accompagne-toujours-plus-la-profession-dans-l-utilisation-de-l-ia-generative Edition / in-force date: 18 juin 2025. Retrieved: 2026-12-18. Method: automated download; converted by HTML tag stripping; site navigation, cookie notices and contact blocks removed. SHA-256 of original: 7866d2f8ef4ed34efb4d48173f6f4761941d7532431e1764eb58c329176f17bb. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: news item (non-binding).

18 juin 2025
Le CNB accompagne toujours plus la profession dans l'utilisation de l'IA générative
L'assemblée générale du 13 juin a été l'occasion de revenir sur les actions menées par le groupe de travail Intelligence artificielle depuis mars 2024. Un point d'étape qui a également permis de présenter le nouveau guide de choix des outils d'IA juridiques, disponible pour toute la profession.

Dès le début de la mandature 2024-2026, le Conseil national des barreaux a pris la mesure des bouleversements que l'intelligence artificielle entraîne pour la profession d'avocat. L'assemblée générale du 13 juin 2025 a permis de présenter les travaux menés par l'institution sur ce sujet.

Le plan d'action du CNB, arrêté dès mars 2024, fixe des priorités à court et moyen termes, en s'appuyant sur la collaboration de l'ensemble des commissions du CNB et sur la création d'un groupe de travail dédié à l'IA.

La grande consultation menée auprès des avocats a confirmé l'urgence de traiter ces enjeux. Le message est clair : l'IA est un sujet prioritaire pour la profession.
Les actions menées par le GT IA
Le groupe de travail a déjà mené plusieurs actions significatives :

Edition de deux guides pratiquesUn guide sur l'usage de l'IA générative par les avocats,  proposant des conseils et bonnes pratiques pour une utilisation responsable et éclairée,
Un second guide,  disponible dès à présent, issu d'auditions d'acteurs du marché, proposant une grille d'analyse pour choisir des outils d'IA selon des critères essentiels : souveraineté et sécurité des données, fonctionnalités, conformité éthique, coût.

Lancement d'une série d'enquêtes avec ViaVoice, commandé à l'Observatoire de la profession, pour mieux appréhender les attentes de clients particuliers professionnels de l'utilisation de l'IA par les avocats et de mieux savoir où se positionnent aujourd'hui les avocats sur ces questions.

Les travaux menés par les commissions
En parallèle, les commissions ont été pleinement mobilisées sur le sujet IA :
La commission Formation : en partenariat avec Lefebvre Dalloz, elle a lancé un parcours de formation en ligne gratuit sur la plateforme Skilia,  accessible jusqu'en 2027, pour accompagner les avocats et élèves-avocats dans leur appropriation de l'IA. À l'heure actuelle, la plateforme compte déjà 10 000 inscrits en seulement 2 mois de lancement.
La commission Accès au droit : elle s'est pensée sur l'impact de l'intelligence artificielle générative sur l'accès au droit et son intégration dans le secteur juridique.
La commission Règles et usages : elle a travaillé sur la question de l'application des principes de loyauté et de transparence ainsi que sur la question de la responsabilité de l'avocat.
La commission Exercice du droit : elle a engagé une réflexion sur la définition de la consultation juridique à l'ère de l'IA.

Une présence institutionnelle renforcée
Le CNB a également multiplié les échanges institutionnels. Il a été entendu par le Sénat, a dialogué avec la Chancellerie, le Conseil d'Etat et la Cour de cassation. L'institution a aussi pris part à de nombreux événements, en France et en Europe.

Ce premier bilan témoigne d'une mobilisation forte et structurée. Le CNB entend poursuivre ses travaux pour accompagner la profession dans cette transformation technologique.

## Barreau de Paris: le Conseil de l'Ordre adopte une charte d'usage de l'intelligence artificielle

**Source.** Publisher: Ordre des avocats au barreau de Paris. Title: Vers un barreau souverain : le Conseil de l'Ordre adopte une charte d'usage de l'intelligence artificielle | Barreau de Paris. URL: https://www.avocatparis.org/actualites/charte-intelligence-artificielle-barreau-paris Edition / in-force date: Mis à jour le 23 juillet 2026. Retrieved: 2026-12-18. Method: automated download; converted by HTML tag stripping; site navigation, cookie notices and contact blocks removed. SHA-256 of original: e7b7d0a9d991e536a2437fec87af12be9ba8996d38576a7c56915ef5c2897299. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: Paris bar news page; the page states the charter is not mandatory (« Dépourvu de caractère obligatoire »).

Vers un barreau souverain : le Conseil de l'Ordre adopte une charte d'usage de l'intelligence artificielle

Mis à jour le

23 juillet 2026

Avec l'adoption d'une charte d'utilisation de l'intelligence artificielle destinée aux cabinets parisiens, le barreau de Paris franchit une nouvelle étape de sa stratégie de souveraineté numérique.
Adoptée en mai dernier, cette stratégie numérique, intitulée « Vers un barreau souverain » constitue la première feuille de route de cette nature portée par un barreau français. Elle repose sur cinq piliers - souveraineté, sécurité, équité, durabilité et exemplarité - avec une ambition claire : permettre aux avocats de s’approprier les innovations technologiques sans renoncer aux principes essentiels de la profession.
Le 21 juillet dernier, le Conseil de l’Ordre a adopté le deuxième volet de cette stratégie en adoptant une charte d’utilisation de l’intelligence artificielle à destination des cabinets d’avocats parisiens.
Rédigée par des membres du Conseil de l’Ordre dans une double exigence, à la fois technique et déontologique, cette charte propose un cadre éthique destiné à accompagner les cabinets dans leurs usages de l’intelligence artificielle. Elle n’a pas vocation à être contraignante mais à offrir un référentiel de bonnes pratiques que chaque cabinet pourra librement adapter à son organisation et à son niveau de maturité numérique.
Encadrer sans contraindre
Dépourvu de caractère obligatoire, ce texte est donc laissé à l’appréciation de chaque cabinet, qui demeure libre de s’en inspirer, totalement ou partiellement. La charte s’adresse prioritairement aux avocats et peut, selon les besoins de chaque structure, être étendu aux collaborateurs salariés et aux stagiaires.
Elle rappelle plusieurs principes essentiels :
- le secret professionnel demeure une limite absolue dans l’utilisation de l'intelligence artificielle ;
- aucune donnée confidentielle ne peut être transmise sans garanties suffisantes ;
- le contrôle humain doit être exercé à chaque étape ;
- le recours à l’intelligence artificielle ne décharge pas l’avocat de sa responsabilité sur les travaux qu’il produit.
La charte invite également les cabinets à porter une attention particulière au choix de leurs outils numériques, à la protection des données qu'ils traitent et à l'évolution des conditions d'hébergement ou de gouvernance des solutions utilisées, afin de préserver leur autonomie dans un environnement technologique en constante évolution.
En adoptant cette charte, le barreau de Paris réaffirme son rôle de tiers de confiance auprès de la profession.
La souveraineté numérique n'est pas le refus de l'innovation. Elle est la capacité de choisir ses outils, de protéger ses données et de conserver la maîtrise de ses décisions.
Cette charte constitue la première traduction concrète de cette ambition. Dès la rentrée, le barreau de Paris poursuivra cette démarche avec de nouveaux dispositifs d'accompagnement et de formation destinés à permettre à chaque cabinet de s'approprier l'intelligence artificielle dans un cadre sécurisé, responsable et conforme aux exigences de la profession.

## Barreau de Paris: modèle de charte relative à l'usage de l'intelligence artificielle

**Source.** Publisher: Ordre des avocats au barreau de Paris. Title: Charte relative à l'usage de l'Intelligence Artificielle à destination des membres avocats de la structure. URL: https://www.avocatparis.org/sites/bdp/files/2026-07/Mod%C3%A8le%20charte%20IA.docx Edition / in-force date: not stated (Paris page says adopted 21 July 2026). Retrieved: 2026-12-18. Method: automated download of the .docx; converted to plain text; whitespace normalised. SHA-256 of original: 4fcf6543cb5b76ef085df55f949236877e7440ec9381f7eee04f8bd86b25942b. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: model charter for firms; non-binding per the Paris bar page.

Charte relative à l’usage de l’Intelligence Artificielle à destination des membres avocats de la structure

PRÉAMBULE

L’intelligence artificielle (IA) constitue une avancée technologique majeure, capable d'améliorer la productivité et la qualité des services juridiques. Utilisée de façon appropriée, l’IA permet aux professionnels du droit de se concentrer sur leur plus-value intellectuelle et humaine.

Toutefois, l’IA, en particulier l’intelligence artificielle générative (IAG) ou l’IA agentique, soulève des enjeux essentiels en termes de secret professionnel, de conformité aux obligations déontologiques et de protection des données personnelles. La présente Charte vise à encadrer son usage pour une pratique responsable, sécurisée et conforme à la réglementation par les membres avocats de la structure.

Les règles définies dans la présente Charte ont pour objectif de permettre aux Utilisateurs d’un SIA, de maintenir un niveau approprié de sécurité, de confidentialité et de conformité.

ARTICLE 1. Objet

La présente charte fixe (ci-après la Charte IA) le cadre d’utilisation autorisé des Systèmes d’Intelligence Artificielle (SIA) et en particulier des outils d’IA générative, au sein du cabinet par les membres avocats de la structure.

Elle vise à assurer un usage conforme aux exigences professionnelles, déontologiques et légales.

Cette Charte repose sur les principes essentiels régissant la profession d’avocat et s’articule, notamment, avec les dispositions du Règlement Intérieur National (RIN), du Règlement Intérieur du Barreau de Paris (RIBP), du Règlement Général sur la Protection des Données (RGPD) et du Règlement Européen sur l’intelligence artificielle (RIA).

ARTICLE 2. Définitions

•	Charte des Utilisateurs du SIA : désigne la présente Charte d'utilisation du Système d’Intelligence Artificielle (SIA) du cabinet.

•	Données à caractère personnel : toute information se rapportant à une personne physique identifiée ou identifiable (article 4.1 RGPD).

•	Données sensibles : données relevant des catégories particulières définies à l’article 9 du RGPD (origine raciale ou ethnique, opinions politiques, convictions religieuses, etc.).

•	Données confidentielles : toutes informations couvertes par le secret professionnel, la confidentialité des échanges entre avocats, le secret des affaires, le secret de l’instruction ou tout autre secret protégé par la loi.

•	Intelligence artificielle (IA) : ensemble des techniques qui permettent à une machine de simuler l'intelligence humaine en autonomie (apprentissage, prédiction, décision, perception.

•	IA agentique : systèmes capables de poursuivre un objectif de manière autonome, en planifiant et en exécutant plusieurs étapes successives sans intervention humaine à chaque étape.

•	Intelligence Artificielle Générative (IAG) : systèmes capables de générer des contenus originaux (textes, images, sons, etc.) à partir d’instructions et d’algorithmes d’apprentissage.

•	Système d’Intelligence Artificielle (SIA) : un système automatisé conçu pour fonctionner à différents niveaux d’autonomie, qui peut faire preuve d’une capacité d’adaptation après son déploiement, et déduit, pour des objectifs explicites ou implicites et à partir des entrées qu’il reçoit, la manière de générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer les environnements physiques ou virtuels. Il est capable d'atteindre un objectif précis avec une supervision limitée.

•	Utilisateurs : tous membres de la structure exerçant la profession d’avocat habilités à utiliser un SIA dans le cadre professionnel, conformément à cette charte.

•	Workflow : flux de travail ou encore flux opérationnel, est la représentation d'une suite de tâches ou d'opérations effectuées par une personne, un groupe de personnes, un organisme, etc.

ARTICLE 3. Champ d’application

La Charte s’applique à l’ensemble des Systèmes d’Intelligence Artificielle (SIA), quels que soient leur mode de développement, leur origine ou leur hébergement (solutions en ligne, en cloud, sur site, outils intégrés ou développés en interne, etc.) dès lors que les SIA sont utilisés dans le cadre de l’activité professionnelle d’avocat.

ARTICLE 4. Accès et autorisation

L’utilisation de tout SIA est subordonnée à :
•	L’adhésion expresse, préalable, écrite et individuelle des Utilisateurs aux dispositions de la présente Charte. Aucun accès ne saurait être autorisé sans cette acceptation formelle.
•	La réalisation d’une formation adaptée telle que définie par la présente Charte.

[Pour les outils autorisés et/ou développés par le cabinet] Les Utilisateurs s’identifient au moyen de leurs identifiants professionnels, permettant ainsi d’assurer la sécurité, la traçabilité et le contrôle des accès.

Toute utilisation non autorisée, détournée ou non conforme des SIA est prohibée.

[L’accès aux outils d’IA est encadré par les règles que le cabinet souhaite fixer, plusieurs hypothèses sont donc possibles]

[Hypothèse 1 : Usage restreint aux outils validés ou développés par le cabinet] L’accès est réservé/limité aux seuls outils développés ou expressément validés par le cabinet. Ces outils doivent avoir fait l’objet d’un audit préalable portant sur la sécurité, la confidentialité, la conformité au RGPD et aux règles déontologiques de la profession d’avocat.
Les Utilisateurs s’engagent à utiliser exclusivement ces outils.

[Hypothèse 2 : Usage autorisé des outils accessibles en ligne avec encadrement renforcé]
L’accès à des SIA non développés ou validés par le cabinet est autorisé sous réserve du respect des conditions cumulatives suivantes :
•	Validation/autorisation préalable de l’outil par un référent désigné [référent à déterminer par le cabinet] ou de garanties suffisantes (sécurité, non-réutilisation, hébergement conforme au RGPD)
•	absence d’introduction de données confidentielles ou sensibles,
•	vérification humaine systématique des résultats.

[Hypothèse 3 : Accès conditionné à une autorisation spécifique]

L’accès aux SIA est accordé au cas par cas, sur demande motivée, par décision expresse d’un référent désigné [ex : associé référent, responsable conformité comité IA]. L’autorisation ne peut être délivrée qu’après analyse préalable des risques juridiques, techniques et déontologiques.

La validation ou l'autorisation accordée à un SIA au titre de la présente Charte n'est jamais acquise de manière définitive. Elle fait l'objet d'un réexamen périodique [périodicité à définir par le cabinet, a minima annuelle], ainsi que d'un réexamen immédiat dès la survenance de l'un des événements suivants :

(i) toute modification du contrôle, de l'actionnariat ou de la structure capitalistique de l'éditeur, du sous-traitant ou de l'hébergeur de l'outil (cession, fusion, acquisition, prise de participation), susceptible d'entraîner son assujettissement à une législation extraterritoriale d'accès aux données alors même que cet assujettissement n'existait pas au jour de la validation initiale ;
(ii) toute évolution des conditions d'utilisation, de la politique de traitement des données, du lieu d'hébergement ou du recours à des sous-traitants ultérieurs, de nature à remettre en cause la conformité de l'outil aux exigences de sécurité, de confidentialité et de conformité au RGPD ayant fondé sa validation initiale ;
(iii) toute évolution réglementaire ou déontologique rendant les garanties initialement retenues insuffisantes au regard des exigences de la présente Charte.

Le référent [à adapter selon l'organisation du cabinet] est chargé de ce réexamen. Il peut, à tout moment et sans délai, suspendre ou retirer l'autorisation d'un outil précédemment validé. Cette décision est portée sans délai à la connaissance des Utilisateurs, qui s'engagent à cesser immédiatement toute utilisation de l'outil concerné dès notification, sans préjudice de la vérification de la licéité des traitements déjà effectués antérieurement à la suspension.

ARTICLE 5. Principes généraux d’utilisation

L’utilisation des SIA, en particulier des outils d’IA Générative ou Agentique doit impérativement s’inscrire dans le cadre des principes déontologiques qui régissent la profession d’avocat.

•	Respect des principes déontologiques

Un système d'intelligence artificielle (SIA) peut adapter sa réponse en fonction du profil de l'Utilisateur et du contenu qui lui est soumis. Les Utilisateurs doivent rester vigilants car la fluidité et la cohérence apparente d'un contenu généré ne garantissent en rien sa fiabilité

Les Utilisateurs demeurent les seuls garants de l'exactitude, de la licéité et de la pertinence des contenus produits.

Les Utilisateurs s’interdisent de soumettre à un SIA toute donnée ou information soumise au secret professionnel, au secret des affaires, au secret de l’instruction ou à une obligation de confidentialité, sauf si l’outil utilisé a été préalablement validé conformément à l’article 4 de la présente charte.

Les Utilisateurs veillent à faire preuve de diligence, de loyauté et de prudence dans l’usage des SIA, et sont notamment tenus de :
•	vérifier systématiquement l’exactitude, la pertinence et la licéité des contenus générés par l’outil,
•	exercer un contrôle humain systématique,
•	ne jamais substituer le raisonnement automatisé à leur propre jugement professionnel,
•	apprécier les risques juridiques, déontologiques et techniques liés à chaque utilisation.

L’utilisation de l’IA peut entraîner des risques d’erreur, d’information trompeuse et de Discrimination dont les raisons peuvent provenir des données d’entrée, des prompts, de l’algorithme lui-même, qui peut présenter des failles de conception.

Les Utilisateurs doivent demeurer vigilants, une réponse erronée pouvant se présenter sous une forme rédactionnelle assurée et cohérente ne permettant pas, à la seule lecture, de la distinguer d'une réponse exacte.

ARTICLE 6. Cas d’usage autorisés et interdits

[Ajouter des exemples ou restrictions propres à votre structure]

La liste des usages autorisés et interdits ci-dessous n’est pas exhaustive. Elle peut être complétée par des instructions internes du cabinet.

•	Cas d’usages prohibés / interdits
Il est notamment interdit aux Utilisateurs :
•	de saisir, téléverser, transmettre ou exposer dans un SIA externe au cabinet ou non conforme toute information protégée par le secret professionnel, le secret des affaires, le secret de l’instruction ou toute donnée confidentielle ou sensible ;
•	d’utiliser un SIA pour automatiser des analyses juridiques engageant la responsabilité du cabinet sans contrôle humain effectif ;
•	de recourir à un outil d’IA dont les conditions générales d’utilisation, les mécanismes de collecte ou d’exploitation des données ne sont pas compatibles avec les exigences du RGPD, du RIN ou de la présente charte ou d’utiliser un SIA non autorisé par le cabinet dans les conditions prévues à l’article 4.

•	Cas d’usages autorisés [à compléter]

Sous réserve du strict respect des obligations exposées dans la présente charte, les usages suivants sont autorisés :
•	Recherche documentaire et organisation de l’information ;
•	Assistance à la rédaction de documents et génération d’ébauches ou de propositions rédactionnelles, sous réserve d’une révision intégrale par un avocat ;
•	Traduction de documents avec vérification humaine systématique ;
•	Veille juridique automatisée, à condition que les sources soient fiables et que les résultats soient analysés de manière critique et humaine ;
•	Préparation de supports pédagogiques et de formation ;
•	Assistance à la structuration de tâches internes (workflow, cowork, comptes-rendus, synthèses)
•	Production de contenus audio et vidéo à vocation informative ou pédagogique sans exposition de données des clients.

ARTICLE 7. Formation et sensibilisation

Le cabinet s’engage à ce qu’une formation régulière et actualisée sur l’utilisation des Systèmes d’Intelligence Artificielle, en particulier les outils d’IAG, soit dispensée à l’ensemble des Utilisateurs.

Cette formation comprend notamment et sans que cela ne soit exhaustif :
•	une sensibilisation aux principes techniques de fonctionnement des outils utilisés et à la technique de la rédaction du prompt ;
•	une information sur les risques juridiques, déontologiques et techniques ;
•	une information sur les exigences du RGPD, les obligations de confidentialité, les limites fonctionnelles et les biais algorithmiques.

Tous les membres du cabinet sont tenus de participer activement aux formations proposées, de se tenir informés de l’évolution des textes applicables et des outils mis à disposition et d’adopter une posture de vigilance et de discernement dans leurs pratiques.

Ils sont également tenus de se former régulièrement aux fonctionnalités, limites et risques juridiques associés aux SIA qu’ils sont amenés à utiliser. Le cabinet peut organiser, à cette fin, des sessions de formation ou inviter les Utilisateurs à suivre des sessions de formation externes et sensibilisation obligatoire.

Toute difficulté rencontrée dans l’utilisation des SIA doit être signalée sans délai.

[Un référent ou comité de suivi peut être désigné pour assurer un accompagnement opérationnel et un contrôle des usages au sein du cabinet.]

Point de contact désigné : [insérer le nom, la fonction et les coordonnées du référent].

Les Utilisateurs sont tenus de se former régulièrement aux fonctionnalités, limites et risques juridiques associés aux SIA qu’ils sont amenés à utiliser. Le cabinet peut organiser, à cette fin, des sessions de formation ou inviter les Utilisateurs à suivre des sessions de formation externes et sensibilisation obligatoire. Il peut également rendre obligatoire la lecture de guides internes.
ARTICLE 8. Propriété intellectuelle

L’usage des Systèmes d’Intelligence Artificielle au sein du cabinet ne dispense en aucun cas du respect des droits fondamentaux et dispositions en vigueur, en particulier en matière de propriété intellectuelle et de protection des données à caractère personnel.

Les Utilisateurs veillent à vérifier dans leur utilisation d’un SIA que les droits d’usage, de reproduction ou de diffusion des contenus générés sont acquis ou libres de droits, avant toute exploitation externe.

Hypothèse 1 : Droits de propriété intellectuelle des clients, notamment en cas de saisie ou de transmission de documents, contenus ou stratégies protégées dans un SIA non validé ;

Hypothèse 2 : Droit de propriété intellectuelle des tiers, dans l’hypothèse où les contenus générés par un outil d’IA incluraient des éléments soumis à droit d’auteur (textes, visuels, bases de données, logiciels, etc.).

ARTICLE 9. Protection des données personnelles

L’utilisation d’un SIA doit être conforme aux dispositions du RGPD et de la loi Informatique et Libertés. Les Utilisateurs veillent notamment :
•	à respecter les principes de licéité, loyauté, minimisation, limitation des finalités et sécurité (art. 5 RGPD) ;
•	à ne pas téléverser de données personnelles dans un outil d’IA non validé ou non sécurisé ;

En cas de doute sur la conformité d’un SIA les Utilisateurs en informent le Délégué à la protection des données, s’il existe, ou le Référent RGPD du cabinet.

ARTICLE 10. Sécurité des systèmes d’informations [à adapter en fonction de la charte de sécurité déjà mise en place au sein de la structure]

Le recours à un SIA doit s’inscrire dans un environnement technique respectant les exigences de sécurité applicables au sein du cabinet. À ce titre :

Tout outil utilisé doit présenter des garanties suffisantes en matière de sécurité informatique (double authentification, chiffrement, journalisation, politique de mots de passe, etc.) ;
•	Les Utilisateurs s’abstiennent d’utiliser des outils ou plateformes non reconnus, non protégés ou accessibles sur des terminaux non sécurisés ;
•	Les mises à jour et les correctifs de sécurité des outils utilisés doivent être installés sans délai ;
•	Toute faille, suspicion de compromission ou incident de sécurité doit être signalé sans délai au référent informatique ou au responsable désigné par le cabinet.

Les Utilisateurs sont tenus de respecter les politiques internes de sécurité du système d’information, les règles de gestion des accès, ainsi que toute charte informatique complémentaire applicable.

ARTICLE 11. Audit

Le cabinet se laisse la possibilité de mettre en place un dispositif de suivi ou d’audit interne afin d’évaluer la conformité des usages des SIA et de garantir la traçabilité des interventions faites via les outils de SIA dans le cadre des fonctions exercées au sein du cabinet.

ARTICLE 12. Contrôle et responsabilité

L'utilisation d'outils d'intelligence artificielle par les avocats, collaborateurs et associés du Cabinet ne modifie en rien les règles de responsabilité professionnelle qui leur sont habituellement applicables.

En particulier :

1. Responsabilité personnelle de l'utilisateur
L'avocat, collaborateur ou associé demeure seul responsable du contenu final qu'il produit, transmet ou utilise dans le cadre de son activité professionnelle, y compris lorsque ce contenu a été généré, en tout ou partie, à l'aide d'un SIA. Le recours à un SIA ne constitue ni une cause d'exonération, ni une atténuation de responsabilité.

2. Devoir de vérification et de contrôle
Il appartient à chaque utilisateur de vérifier, avant toute utilisation, diffusion ou transmission à un tiers (client, juridiction, partie adverse), l'exactitude, la pertinence et la fiabilité de tout contenu généré par un SIA. Comme indiqué précédemment, la fluidité rédactionnelle ou la cohérence apparente d'une réponse produite par un SIA ne saurait en aucun cas dispenser l'utilisateur de son obligation de contrôle et d'analyse critique.

3. Respect des obligations déontologiques
L'usage d'un SIA s'exerce dans le strict respect des principes essentiels de la profession, notamment le secret professionnel, la confidentialité, la compétence, la diligence et l'indépendance. Aucun contenu couvert par le secret professionnel ne peut être soumis à un SIA sans garanties appropriées de confidentialité et de sécurité des données.

4. Absence de délégation de la mission
Le recours à un SIA constitue un outil d'assistance et ne saurait en aucun cas se substituer au jugement professionnel, à l'analyse juridique ou à la décision de l'avocat, seul habilité à engager sa responsabilité et celle du Cabinet à l'égard du client.

5. Application des règles de droit commun
En cas de manquement, d'erreur ou de préjudice résultant de l'utilisation d'un SIA, les règles de responsabilité civile professionnelle de droit commun ainsi que les règles déontologiques applicables à la profession d'avocat trouvent à s'appliquer dans les conditions habituelles, sans distinction liée au caractère automatisé du contenu produit.

ARTICLE 13. Articulations avec les autres normes internes

La Charte ayant valeur contractuelle, en cas de contradiction avec un document interne (charte informatique, politique de confidentialité, règlement intérieur), les dispositions spécifiques à l’usage des SIA et de l’IA générative prévaudront.

Les membres du cabinet sont invités à se référer à cette charte pour tout usage des SIA et à solliciter, en cas de doute, l’avis de la direction et/ou du référent IA [à préciser].

La présente charte est mise à disposition dans un espace sécurisé, accessible à tout moment aux membres du cabinet [préciser l’emplacement].

ARTICLE 14. Révision et entrée en vigueur de la charte

La présente charte s’applique à toute utilisation des SIA dans le cadre de l’activité professionnelle du cabinet.

Elle pourra faire l’objet de mises à jour périodiques, notamment en cas d’évolution technologique ou de déploiement de nouveaux outils, de modification législative ou réglementaire ou encore de retour d’expérience sur les pratiques internes.

Toute révision substantielle fera l’objet d’une communication formelle et nécessitera une nouvelle signature tel que prévu à l’article 16 de la présente charte.

ARTICLE 16. Signature

La signature de cette charte par les membres avocats de la structure conditionne l’autorisation d’accès et d’utilisation des outils d’intelligence artificielle dans le cadre professionnel.

Un exemplaire signé de la charte sera archivé dans le dossier des membres avocats de la structure.

Les Parties acceptent de signer la Charte électroniquement par l’intermédiaire d’un système de signature électronique, garantissant la sécurité et l’intégrité des copies numériques de la Convention, conformément aux lois et règlements relatifs à la signature électronique.

Pour les besoins de la signature électronique :
[A compléter] déclare et garantit avoir tous pouvoirs pour procéder à la signature électronique de la Convention et utiliser l’adresse email : [à compléter]
[A compléter] déclare et garantit avoir tous pouvoirs pour procéder à la signature électronique de la Convention et utiliser l’adresse email : [à compléter]

En conséquence l'exigence d'un exemplaire original par Partie n'est pas requise comme preuve des engagements et obligations de chaque Partie à la Charte.

La remise de copies de la Charte constitue une preuve suffisante et irréfutable des engagements et obligations de chaque Partie.

Fait à [Lieu], le [Date]

Pour le [nom du cabinet].		       		Pour l’Utilisateur

[Nom et qualité du signataire]			            [Nom et signature]

## Barreau de Paris: Livre blanc sur l'intelligence artificielle (octobre 2025)

**Source.** Publisher: Ordre des avocats au barreau de Paris. Title: Livre blanc sur l'Intelligence Artificielle - Un an d'innovation au Barreau de Paris (#9). URL: https://www.avocatparis.org/sites/bdp/files/2025-11/Livre%20Blanc%20de%20l%27IA.pdf Edition / in-force date: Octobre 2025. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: f1c1fc4c7fd1869aa84d3cf21c553f1a6dc315d88304b1f49b42107eaf202119. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: white paper (non-binding).

\#9

Livre blanc
sur l’Intelligence
Artificielle
UN AN D’INNOVATION
AU BARREAU DE PARIS

OCTOBRE 2025

\#9                         #9

Livre blanc
sur l’Intelligence
Artificielle
UN AN D’INNOVATION
AU BARREAU DE PARIS

livre blanc sur l’intelligence artificielle
SOMMAI RE                                                                                                un an d’innovation au barreau de paris

ÉDITO DU BÂTONNIER .  .  .  .  .  .  .  .  .  .  .  .  .  6                        ANNEXE 1 :
L’IA AU BARREAU DE PARIS                                                           GUIDE DU BARREAU DE PARIS
EN QUELQUES CHIFFRES ET                                                            SUR L’UTILISATION DE L’INTELLIGENCE
QUELQUES DATES .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  8                   ARTIFICIELLE AU SEIN D’UN CABINET
D’AVOCAT . .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 23
Des partenariats négociés pour les avocats
inscrits au barreau de Paris .  .  .  .  .  .  .  .  .  .  .  8                   DÉFINITIONS .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 26
Les éditeurs juridiques et legaltechs :
RESPECT DES OBLIGATIONS
des outils IA pour faciliter la recherche .  .  8
DÉONTOLOGIQUES .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27
Les logiciels de gestion et legaltechs :
CONFIDENTIALITÉ ET SECRET
l’IA pour alléger l’administratif
PROFESSIONNEL.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27
et valoriser l’expertise.  .  .  .  .  .  .  .  .  .  .  .  . 10
SECRET DE L’INSTRUCTION .  .  .  .  .  .  .  . 27
Un exemple parisien remarqué
qui crée des émules.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 11               DILIGENCE, LOYAUTÉ ET PRUDENCE. 27
Former et sensibiliser les avocats                                                 FORMATION ET DEVOIR
parisiens aux enjeux de l’IA.  .  .  .  .  .  .  .  .  .  . 12                     DE COMPÉTENCE .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27
IA & DROIT : ÉTAT DES LIEUX .  .  .  .  .  .  .  . 13                              RESPECT DE RÉGLEMENTATIONS
Une règlementation européenne                                                     SPÉCIFIQUES.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  28
contraignante en matière d’IA.  .  .  .  .  .  .  .  . 13                           LA PROTECTION DES DONNÉES
La réglementation européenne                                                     PERSONNELLES.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  28
contraignante : l’ « AI Act » .  .  .  .  .  .  .  .  . 13                       LA PROPRIÉTE INTELLECTUELLE.  .  .  . 28
Charte éthique européenne d’utilisation                                        REQUIS TECHNIQUES PRÉALABLES
de l’intelligence artificielle dans les systèmes                               ET POINTS D’ATTENTION.  .  .  .  .  .  .  .  .  .  30
judiciaires et leur environnement du
REQUIS TECHNIQUES PRÉALABLES.  .  30
4 décembre 2018.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 15
POINTS D’ATTENTION.  .  .  .  .  .  .  .  .  .  .  . 31
Une réglementation française
en développement.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 15              ANNEXE 2 :
L’avocat inscrit au barreau de Paris                                              CHECK LISTE DES POINTS À VÉRIFIER
face à l’IA .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 16   AUPRÈS DU FOURNISSEUR DU SIA . .  .  . 32
Guide de bonnes pratiques de l’IA,                                             ANNEXE 3 :
voté par le Conseil de l’Ordre.  .  .  .  .  .  .  . 16                        COMMENT BIEN PROMPTER . .  .  .  .  .  .  . 36
IA & déontologie : points de vigilance .  . 17
ANNEXE 4 :
Les bons réflexes en matière de                                                IA ET DÉONTOLOGIE :                                                        5
sécurité et protection des données .  .  .  . 19                               L’ESSENTIEL EN 5 POINTS .  .  .  .  .  .  .  .  .  . 37

ÉD I TO D U                                   « Et moi, comment je fais ? » Voilà la question          GenIA-L gratuitement et de manière illimitée         Aucune IA, aussi performante soit-elle, ne rem-
BÂTON N I E R                                 que l’on m’a posée en pleine campagne pour               pendant un an. Une première étape historique !       placera l’avocat, mais pour rester compétitifs,
le bâtonnat. Face à des cabinets déjà équipés                                                                 nous devons tous prendre le train en marche.
Mais nous ne nous sommes pas arrêtés là : Doc-
d’outils d’intelligence artificielle – qu’ils avaient,                                                        Apprendre dès aujourd’hui à s’en servir n’est
trine, Pappers Justice, Lexis Nexis, Jimini, Or-
pour certains, eux-mêmes créés – comment un                                                                   plus une option : c’est une nécessité !
dalie ainsi que Cedie. Autant de partenariats qui
petit cabinet pouvait-il rester compétitif ? Seul, à
donnent aujourd’hui accès à des outils adaptés       Ne croyons pas que la révolution qu’elle a amor-
deux, ou dans une structure de taille moyenne ?
à chaque structure, pour la recherche juridique      cée s’arrêtera là. Elle est peut-être plus grande
En 2023, les effets de la fracture numérique IA
comme pour la gestion de cabinet, et que nous        encore que celles que nous avons connues, par
étaient déjà palpables. Il n’était plus question
vous présentons en détail dans les pages qui         son ampleur et ses effets. Une chose est sûre :
de subir. Il fallait agir. Alors c’est ce que nous
suivent. Des outils sélectionnés avec soin par       elle ne fait que commencer, et c’est maintenant
avons fait pour que chacun y ait accès.
la Commission numérique pour leur fiabilité et       que nous devons y aller.
L’IA n’est plus une abstraction ou le rêve de            leur conformité déontologique.
Alors allons-y ! Ne nous laissons pas distancer.
quelques ingénieurs chevronnés : c’est une
Pour marquer le premier anniversaire de cette        Apprenons à l’utiliser, à la maîtriser, à la faire
réalité concrète qui transforme déjà notre
stratégie, nous publions ce livre blanc, qui vous    nôtre. Car ce n’est pas seulement l’efficacité de
quotidien, dans tous les secteurs, y compris
propose des conseils pratiques pour utiliser l’IA    nos cabinets qui est en jeu. C’est également
au sein de nos barreaux. Elle allège les
en toute sécurité, avec des cas concrets de déon-    l’avenir de toute la profession.
tâches répétitives et chronophages, accélère
tologie et de RGPD, ainsi que des bons réflexes
la recherche juridique, et nous permet de
à adopter.
concentrer notre énergie et notre temps sur                                                                                                PIERRE HOFFMAN
ce qui compte vraiment : l’accompagnement                Un an plus tard, non seulement les retours                                          Bâtonnier de Paris
humain de nos clients. C’est pour cela que j’en          sont positifs, mais nous constatons aussi que
ai fait la priorité de mon mandat.                       d’autres barreaux et juridictions, en France
et en Europe, nous emboîtent le pas. Ils font
Le 15 octobre 2024, il y un an, nous avons lancé
le même choix que nous, et il est simple : ne
une stratégie ambitieuse de démocratisation
pas refuser l’IA – car elle est déjà là – mais
de l’IA au sein des cabinets de notre barreau, à
l’accompagner, l’intégrer dans nos pratiques, en
commencer par les avocats exerçant seuls ou à
apprenant à l’utiliser au mieux. Car grâce à elle,
deux. Grâce à notre partenariat avec Lefebvre-
nous pouvons nous concentrer sur l’essentiel :
Dalloz, nous avons pu proposer à 14 000 avocats
l’humain, le relationnel, l’accompagnement de
un accès gratuit à l’outil de recherche juridique
nos clients.

L’I A AU BA R R EAU                                                       L’objectif ? Permettre à l’ensemble de ses avo-       ​Doctrine                                             dans la recherche jurisprudentielle. Cette offre
DE PAR I S E N Q U E LQ U ES                                              cats de bénéficier d’outils d’intelligence artifi-     Le barreau de Paris a également conclu un            était valable jusqu’au 18 septembre 2025.
cielle à la fois performants, éthiques et adaptés      partenariat avec Doctrine, donnant accès,            Cette base de données exhaustive, régulière-
CH I F F R ES ET Q U E LQ U ES
aux exigences de la profession d’avocat.               pour les avocats exerçant seul ou à deux, à la       ment mise à jour, couvre la jurisprudence fran-
DATES                                                                                                                            plateforme d’IA juridique de Doctrine et aux         çaise et européenne (CJUE, CEDH), ainsi que
DES PARTENARIATS NÉGOCIÉS POUR LES                                        Les éditeurs juridiques et legaltechs :                solutions d’IA générative existantes au jour du      les décisions d’autorités administratives (CNIL,
AVOCATS INSCRITS AU BARREAU DE PARIS                                      des outils IA pour faciliter la recherche              partenariat (chatbot juridique, chatbot entre-       INPI, AMF, etc.). L’outil IA PappersCheck per-
« L’IA ne va pas remplacer l’avocat. Mais les                                                                                    prises, résumé de décisions, etc.) à un tarif pré-   met en outre de détecter incohérences et er-
avocats qui utilisent l’IA remplaceront ceux qui                          GenIA-L for Search – Lefebvre Dalloz                   férentiel, valable jusqu’au 31 décembre 2025.        reurs dans les documents, garantissant ainsi
n’utilisent pas l’IA », soulignait Xavier Niel lors                       Premier partenariat IA du barreau de Paris, lan-       Cette IA juridique s’appuie sur le legal graph,      une qualité rédactionnelle optimisée.
de la conférence sur l’IA en mai 2024. Cela a éga-                        cé le 15 octobre 2024, GenIA-L for Search est          une technologie propriétaire qui centralise          Enfin un module d’analyse permet d’extraire la
lement été rappelé par l’ancien ministre et avocat                        une solution de recherche juridique conçue par         toute l’information juridique disponible et a été    jurisprudence directement depuis les fichiers
Matthias Fekl, lors de la troisième édition de la                         Lefebvre Dalloz. Elle est mise à disposition gra-      entrainée sur plus de 80 millions de documents       Word ou PDF.
journée du droit dans le réseau diplomatique(1).                          tuitement pour les avocats parisiens exerçant          (décisions de justice des juridictions françaises
Le bâtonnier de l’Ordre a souhaité faciliter l’ac-                        seuls ou à deux, jusqu’au 31 décembre 2025.            et européennes, textes législatifs et réglemen-      Cedie
cès à l’IA aux avocats inscrits au barreau de Pa-                         Un tarif préférentiel pour l’année 2026 a égale-       taires français et européens, liens vers des com-    Cedie est une solution technologique destinée
ris, en particulier ceux exerçant dans des petites                        ment été négocié pour les souscriptions faites         mentaires accessibles sur le web, mais aussi         à accompagner les acteurs de la procédure pé-
structures. A cette fin, plusieurs partenariats                           avant le 30 septembre 2025.                            conventions collectives, conventions fiscales,       nale à optimiser le traitement et l’analyse des
ont été mis en œuvre.                                                     Grâce à un traitement en langage courant, Ge-          BOFiP, documents parlementaires, informa-            dossiers d’enquête et d’instruction tout en as-
Démocratiser l’usage de l’IA, tout en garan-                              nIA-L offre une lecture fluide et naturelle des        tions légales, etc).                                 surant une confidentialité absolue : la solution
tissant un haut niveau de sécurité, de confi-                             résultats. Pour chaque question posée, plusieurs       D’un point de vue éthique, Doctrine a adopté un      s’utilisant sous forme d’application locale, sans
dentialité et de conformité déontologique.                                types de réponses sont générés : une synthèse          code de bonne conduite de l’IA générative, béné-     wifi, sans cloud, sans serveurs externes.
Dans un contexte de transformation profonde                               rapide, des cas d’usage, des points de vigilance,      ficie de l’accompagnement renforcé de la CNIL        Tous les avocats inscrits au barreau de Paris,
et accélérée de notre société par l’intelligence                          et des questions associées pour approfondir la re-     dans le développement de ses fonctionnalités         quelle que soit la structure dans laquelle ils
artificielle, le barreau de Paris a fait le choix de                      cherche. Parce que le recours à l’IA est une source    d’IA générative et est en cours de certification     exercent, peuvent bénéficier du partenariat Ce-
l’action. C’est dans cet esprit qu’en un an, sept                         d’opportunités mais aussi de responsabilités, l’ac-    ISO 27001, afin de garantir la plus haute confi-     die X barreau de Paris.
partenariats ont été noués avec des éditeurs                              cès à GenIA-L est complété par des séances gra-        dentialité et sécurité des données des avocats.      Cette offre négociée jusqu’au 31 décembre 2025
juridiques et des legaltechs proposant tant des                           tuites de formation en ligne, afin d’assurer une                                                            par le barreau de Paris permet aux avocats de
solutions de recherche intégrant de l’IA généra-                          appropriation raisonnée et maîtrisée de l’outil.      Pappers Justice                                       bénéficier de 3 mois d’essai gratuit puis d’un ta-
tive que des solutions de gestion.                                        GenIA-L est hébergé exclusivement en Europe           Destinée aux 34 000 avocats parisiens, le bar-        rif préférentiel pendant les neuf mois suivants
et est conforme au RGPD et à l’AI Act. Les don-       reau a négocié une offre préférentielle d’accès       celle-ci.
8   (1) Le droit comme levier d’attractivité économique à l’international :                                                                                                                                                                       9
lancement de la troisième édition de la Journée du droit dans le          nées sont chiffrées et ne sont pas utilisées pour     à la plateforme Pappers Justice, spécialisée          Cedie est, à ce jour, la seule solution de gestion
réseau diplomatique, 25 août 2025.                                        entraîner les modèles.

documentaire intelligente entièrement hors-          Ordalie                                                Ces partenariats illustrent l’engagement du bar-      et de connaître les premiers résultats de cette
ligne, ce qui permet une confidentialité totale      Pensée pour les cabinets de moins de 50 col-           reau de Paris pour un accès équitable et respon-      démarche.
des documents.                                       laborateurs, Ordalie est une IA générative ju-         sable à l’intelligence artificielle. En soutenant     A titre d’exemple, le barreau de Paris a été au-
ridique capable d’automatiser jusqu’à 80 % des         des outils concrets, sûrs et utiles, le barreau       ditionné deux fois par les rapporteurs de la
Les logiciels de gestion et legaltechs :             tâches répétitives, comme l’extraction d’informa-      souhaite permettre à chaque avocat, quelle que        mission d’information du Sénat relative à l’in-
l’IA pour alléger l’administratif                    tions, la vérification de contrats ou la préparation   soit la taille de sa structure, de s’approprier les   telligence artificielle générative et les métiers
et valoriser l’expertise                             de documents. L’offre négociée par le barreau          nouveaux leviers numériques de la profession          du droit. L’expérience parisienne a été saluée
prévoit une réduction de 25 % sur les formules         - sans compromis sur l’éthique ni sur la qualité      dans le rapport publié(2) en décembre 2024 :
Jarvis Legal                                         Pro et Vault, jusqu’au 31 décembre 2025.               du service rendu au justiciable.                      « Nous saluons l’initiative du barreau de Pa-
Outil de gestion conçu spécifiquement pour les       Les données sont hébergées en France, sans                                                                   ris, qui fournit aux petits cabinets un accès à
avocats, Jarvis Legal est une solution innovante     aucun réentraînement des modèles sur les do-           UN EXEMPLE PARISIEN REMARQUÉ                          l’outil d’intelligence artificielle générative de
proposée par Lexis Nexis.                            cuments traités.                                       QUI CRÉE DES ÉMULES                                   Lefebvre Dalloz. Une généralisation de cette
Le partenariat avec le barreau de Paris permet                                                              La politique inédite et ambitieuse menée par          démarche nous semble opportune pour aider
aux avocats exerçant seuls ou à deux, de béné-       Jimini                                                 le barreau de Paris en matière d’intelligence         les professionnels à réussir leur adaptation
ficier gratuitement de cette solution pendant        Cette plateforme d’IA générative est proposée          artificielle est très regardée par les décideurs      au déploiement de cette technologie. ». Ce
un an, pour toute souscription faite avant le 31     avec 3 mois d’accès gratuit aux cabinets de            publics. Sa parole est sollicitée et attendue afin    constat a donné lieu à la recommandation n°5
décembre 2025.                                       1 à 20 avocats. Elle permet notamment l’au-            de comprendre comment le barreau s’y est pris         du rapport : « Favoriser l’accès des plus petites
Doté de l’assistant IA « Toni », il permet une au-   tomatisation des recherches et analyses juri-                                                                structures aux outils d’intelligence artificielle
tomatisation intelligente des tâches répétitives,    diques, la génération de consultations, la cor-                                                              générative en mutualisant, au sein de chaque
libérant ainsi du temps pour la stratégie et la      rection automatisée de documents, et propose                                                                 Ordre, le coût de ces abonnements ».
relation client.                                     un assistant juridique francophone formé au                                                                  Au sein de l’exécutif, la démarche du barreau
Au-delà de la gestion administrative, Jarvis         droit continental.                                                                                           de Paris en matière d’intelligence artificielle
s’inscrit dans une dynamique d’accompagne-           Jimini garantit une confidentialité totale : un                                                              est également jugée à sa juste valeur. Ainsi, la
ment numérique durable.                              hébergement en France et un cloisonnement                                                                    Direction générale des entreprises a plusieurs
Les serveurs de Jarvis sont hébergés dans plu-       strict des données entre cabinets. L’outil est                                                               fois sollicité le barreau de Paris pour présenter
sieurs centres de données tous situés en France      personnalisable selon les besoins du cabinet,                                                                son plan IA afin que les acteurs institution-
et protégés 24h/24. Jarvis garantit une parfaite     pour une IA au service de chaque avocat, dans                                                                nels du même ordre puissent se saisir de ses
conformité au RGPD et des contrôles réguliers        le respect des règles déontologiques.                                                                        bonnes pratiques et qu’il soit reproductible
sont effectués par leur DPO.                                                                                                                                      dans d’autres secteurs.
Par ailleurs, le bâtonnier de Paris a été nom-
mé « ambassadeur de l’IA » par le ministère de
(2) https://www.senat.fr/rap/r24-216/r24-216.html

l’Économie, des Finances et de la Souveraineté         veau réunissant experts et professionnels du         IA & DROI T :                                                              dans certains contextes, injustifié ou dispropor-
industrielle et numérique, en raison du rôle pré-      droit, dont celle de mai 2024 avec Xavier Niel       ÉTAT DES L I EUX                                                           tionné ;
curseur du barreau de Paris sur ces questions et       qui a rassemblé plusieurs centaines d’avocats ;                                                                                 - La reconnaissance des émotions sur le lieu de
UNE RÈGLEMENTATION EUROPÉENNE
son implication sur ces sujets.                        séances gratuites de prise en main des outils                                                                                   travail et les établissements d’enseignement
CONTRAIGNANTE EN MATIÈRE D’IA
Enfin, l’exemple parisien a également créé             partenaires (GenIA-L, Doctrine, Jarvis et Jimi-                                                                                 (sauf pour des raisons médicales ou de sécuri-
des émules au sein des autres barreaux fran-           ni) ; webinaires sur les aspects déontologiques ;                                                                               té) ;
La réglementation européenne
çais. Le barreau de Paris a été sollicité par de       ateliers de sensibilisation aux risques cyber et à                                                                              - Les systèmes d’identification biométrique à
contraignante : l’« AI Act »
nombreux barreaux en France, mais également            la protection des données…                                                                                                      distance en temps réel dans des espaces acces-
en Europe, afin de connaître les modalités des         Cette politique de formation poursuit un                                                                                        sibles au public à des fins répressives (sauf pour
Le règlement (UE) 2024/1689 du Parlement
partenariats et ainsi reproduire et adapter aux        double objectif : permettre à chaque avocat                                                                                     des raisons de sécurité : recherche de victimes
européen et du Conseil du 13 juin 2024 sur
particularités locales cette initiative. Ainsi,        de s’approprier ces nouveaux outils en toute                                                                                    de la criminalité ; prévention d’une menace
l’intelligence artificielle(3), dit aussi « AI Act »
après Paris, les barreaux de Marseille, Dijon,         sécurité, tout en garantissant le respect des                                                                                   spécifique, substantielle et imminente pour la
est à ce jour le seul texte contraignant en ma-
Bordeaux ou encore Lyon se sont lancés dans            principes déontologiques fondamentaux de                                                                                        vie ou la sécurité des personnes ou prévention
tière d’IA. Il établit un classement des systèmes
des partenariats permettant de mettre à dispo-         notre profession.                                                                                                               d’une attaque terroriste ; recherche d’auteurs
d’IA par niveau de risque. Sont ainsi interdits
sition des outils d’intelligence artificielle pour                                                                                                                                     des infractions pénales les plus graves).
l’usage des systèmes d’IA dits à « risque inac-
leurs avocats. Et d’autres suivront !
ceptable » :
S’agissant des autres types d’IA :
- Les systèmes d’IA ayant recours à des tech-
FORMER ET SENSIBILISER LES AVOCATS                                                                                                                                                     - Les systèmes d’IA à haut risque sont soumis à
niques de manipulation du comportement hu-
PARISIENS AUX ENJEUX DE L’IA                                                                                                                                                           des exigences strictes de conformité ;
main pour contourner le libre arbitre ;
Face au grand bouleversement provoqué par                                                                                                                                              - Les systèmes d’IA à risque limité sont enca-
- Les systèmes d’IA exploitant les éventuelles
l’IA, le barreau de Paris a choisi d’accompagner                                                                                                                                       drés par des obligations de transparence ;
vulnérabilités d’un individu (dues à l’âge ou au
ses avocats plutôt que de subir cette révolution                                                                                                                                       - Les systèmes d’IA à risque minimal ou nul
handicap) pour altérer substantiellement son
technologique.                                                                                                                                                                         pour lesquels aucune obligation spécifique
comportement et de manière à causer un préju-
La démarche proactive de l’Ordre s’est traduite                                                                                                                                        n’est imposée.
dice physique ou psychologique ;
par un programme complet de formation et de                                                                                                                                            Un Bureau européen de l’IA (ou « European Ar-
- Les systèmes d’IA destinés à évaluer ou à éta-
sensibilisation, piloté notamment par la Com-                                                                                                                                          tificial Intelligence Office » ou “AI Office”) a été
blir un classement de la fiabilité de personnes
mission numérique du barreau de Paris, en                                                                                                                                              mis en place, chargé de contrôler et appliquer
en fonction de leur comportement social ou de
collaboration avec les autres commissions ordi-                                                                                                                                        les exigences issues du règlement concernant
caractéristiques personnelles et pouvant entraî-
nales. L’objectif : démystifier l’IA et en présenter                                                                                                                                   les systèmes d’IA à usage général dans les 27
ner un traitement préjudiciable de personnes,
les opportunités concrètes pour la profession.                                                                                                                                         États membres. Les citoyens peuvent quant à
Dès le début de l’année 2024, une stratégie am-                                                             (3) Règlement (UE) 2024/1689 du 13 juin 2024 établissant des règles        eux déposer des plaintes concernant les sys-
12                                                                                                               harmonisées concernant l’intelligence artificielle : https://eur-lex.eu-                                                           13
bitieuse a été lancée : conférences de haut ni-                                                             ropa.eu/eli/reg/2024/1689/oj?locale=fr
tèmes d’IA.

L’IA représente un avantage pour les avocats         Publié au Journal officiel le 12 juillet 2024, le ca-   Charte éthique européenne d’utilisation                                UNE RÉGLEMENTATION FRANÇAISE
à plusieurs égards. L’encadrement de son uti-        lendrier d’application de l’AI Act est le suivant :     de l’intelligence artificielle dans                                    EN DÉVELOPPEMENT
lisation par l’AI Act leur permet d’utiliser ces                                                             les systèmes judiciaires et leur                                       Même si la France ne s’est pas encore dotée de
nouveaux outils de manière sécurisée, pour :                                                                 environnement du 4 décembre 2018                                       textes contraignants en matière d’IA, il existe
- Gagner du temps dans les recherches juri-                                                                                                                                         plusieurs pistes et initiatives en la matière :
1er août 2024         Entrée en vigueur
diques et la rédaction ;                                                    de l’AI Act                      La Charte éthique européenne d’utilisation                             - Un rapport de Cédric VILLANI (mathéma-
- Automatiser certaines tâches, notamment ad-                                                                de l’intelligence artificielle dans les systèmes                       ticien et ancien député) : « Donner un sens à
ministratives ;                                                                                              judiciaires et leur environnement(4), en date                          l’intelligence artificielle : pour une stratégie na-
- Prévoir certaines décisions (machine learning).                                                            du 4 décembre 2018, adoptée par la Commis-                             tionale et européenne », 28 mars 2018(5)
L’utilisation de l’IA présente toutefois des li-     2 février 2025         Interdictions relatives          sion européenne pour l’efficacité de la justice                        - Une étude du Conseil d’Etat, à la demande
mites et comporte des risques non négligeables,                             aux systèmes d’IA                (CEPEJ) du Conseil de l’Europe, concentre plu-                         du Premier ministre : « Intelligence artificielle
notamment en matière de confidentialité et de                               présentant des risques           sieurs principes essentiels :                                          et action publique : construire la confiance, ser-
respect des principes déontologiques. Par ail-                              inacceptables                       - Respect des droits fondamentaux ;                                 vir la performance », réalisée en 2022(6). L’étude
leurs, le fait de déléguer certaines tâches à une                                                               - Non-discrimination ;                                              promeut la construction d’outils algorithmiques
IA présente le risque d’une perte de savoir-faire       2 août 2025         Application des règles              - Qualité et sécurité des algorithmes                               comme facteur de progrès de la performance
de l’avocat. Le machine learning, enfin, ne sup-                            pour les modèles d’IA               - Transparence, neutralité et intégrité intellec-                  publique, sous réserve de trois conditions es-
prime pas l’aléa juridique et pourrait pousser les                          à usage général                        tuelle ;                                                         sentielles : la vigilance dans le déploiement de
clients de l’avocat à engager des procédures de-                                                                - Maitrise humaine des décisions                                    ces outils, la capacité de la France à se doter des
Nomination des autorités
vant le bâtonnier pour défaut de compétence de                                                               Bien que dénués de force contraignante, les                            ressources et de la gouvernance adaptée à cette
compétentes au niveau des
l’avocat en cas de rejet de leur demande.                                                                    principes énoncés par la Charte constituent                            ambition, et la capacité à créer la confiance pu-
Etats membres (en France,
ces autorités sont la CNIL,      un point de référence concret pour les pro-                            blique.
la DGCCRF et l’ARCOM)            fessionnels de la justice, les institutions et                         - Un rapport du Sénat : « L’IA générative et
les acteurs de la vie politique confrontés à                           les métiers du droit : agir plutôt que subir »
l’intelligence artificielle.                                           (décembre 2024)(7), qui met en lumière les trans-
formations induites par l’intégration croissante
2 août 2026          Toutes les dispositions                                                                                 de l’IA générative dans les pratiques des avo-
de l’AI Act deviennent
applicables                                                                                             (5) Rapport, 28 mars 2018, C. VILLANI : https://www.vie-pu-
blique.fr/rapport/37225-donner-un-sens-lintelligence-artifi-
cielle-pour-une-strategie-nation
(6) Etude, 31 mars 2022, Conseil d’Etat : https://www.conseil-etat.fr/
publications-colloques/etudes/etudes-a-la-demande-du-gouverne-
ment/intelligence-artificielle-et-action-publique-construire-la-confia
(4) CEPEJ, Charte éthique européenne d’utilisation de l’intelligence
14                                                                                                                                                                                       nce-servir-la-performance                                                15
artificielle dans les systèmes judiciaires et leur environnement,
(7) Rapport, 18 déc. 2024, Sénat : https://www.senat.fr/rap/r24-216/
4 déc. 2018 : https://rm.coe.int/charte-ethique-fr-pour-publication-
r24-216_mono.html
4-decembre-2018/16808f699b

cats, mais également des notaires, commis-                                  L’AVOCAT DU BARREAU                                    IA & déontologie : points de vigilance                                   en matière pénale, en s’abstenant de communi-
saires de justice, juristes et conseillers en pro-                          DE PARIS FACE À L’IA                                                                                                            quer, sauf pour l’exercice des droits de la défense,
priété industrielle ;                                                                                                              L’utilisation de l’IA dans l’exercice de la profession                   des renseignements extraits du dossier, ou de pu-
- Un rapport de la Cour de cassation : « Cour                               Le Guide de bonnes pratiques de l’IA,                  d’avocat doit respecter les principes essentiels de                      blier des documents, pièces ou lettres intéressant
de cassation et IA, préparer la Cour de demain »                            voté par le Conseil de l’Ordre                         la profession d’avocat. Voici une série de trois                         une enquête ou une information en cours ».
(avril 2025)(8), qui identifie les cas d’usage pos-                         Cf. Annexe p. 23                                       questions récurrentes auxquelles sont confron-
sibles de l’intelligence artificielle (IA) à la Cour,                                                                              tées les commissions ordinales de l’Ordre :                               L’utilisation d’un SIA à des fins d’analyse ou de
et en mesure les impacts sur l’office du juge et le                                                                                                                                                          traitement d’un dossier pénal en cours ne saurait
POURQUOI UN GUIDE                                                                                                        justifier la saisie ou la transmission d’informa-
respect des droits humains ;                                                    DE BONNES PRATIQUES DE L’IA                        Peut-on téléverser des documents contenant                                tions couvertes par ce secret.
- Un rapport du ministère de la Justice : « L’IA                                   AU BARREAU DE PARIS ?                           les données confidentielles et personnelles
Interroger un outil d’IA pour améliorer la rédac-
au service de la justice : stratégie et solutions                              Devant les interrogations déontologiques iné-       des clients dans un système d’intelligence                                tion d’écritures en y insérant des éléments pré-
opérationnelles » (juin 2025)(9).                                            dites soulevées par l’utilisation des outils d’in-    artificielle ?                                                            cis issus d’un litige en cours (noms des parties,
telligence artificielle, le Conseil de l’Ordre a      L’utilisation d’un système d’intelligence arti-                           stratégie de défense, pièces annexées, extrait du
souhaité adopter un guide de bonnes pratiques                                                                                   dossier pénal…) expose l’avocat à une violation
spécifiquement dédié à l’utilisation de l’IA au       ficielle pour traiter des documents contenant                             du secret professionnel et/ou de l’instruction au-
sein des cabinets d’avocats. Premier cadre déon-      des données confidentielles et personnelles des                           quel il est soumis.
tologique de cette ampleur élaboré par un bar-        clients soulève plusieurs questions.
reau français, ce document vise à apporter des                                                                                  L’avocat ne doit jamais communiquer des don-
Le secret professionnel de l’avocat est d’ordre pu-                       nées personnelles, confidentielles ou relevant
conseils et des recommandations opérationnels
pour une pratique maîtrisée et responsable de         blic. Il est général, absolu et illimité dans le temps                    d’un secret protégé qui permettraient d’identifier
ces clients ou des tiers cités dans ces dossiers.
ces nouveaux outils.                                  (article 2.1 du RIN). Il couvre toutes les matières,
Structuré autour de quatre axes - définitions,      que ce soit en conseil ou en défense, et quel qu’en
respect des obligations déontologiques, respect       soit le support (matériel ou immatériel [papier, té-                     Cependant en étant prudent et afin de respecter
des réglementations spécifiques, requis tech-         lécopie, voie électronique…]) (art. 2.2 du RIN).                         les secrets protégés auxquels il est tenu, l’avocat
niques préalables et points d’attention -, ce guide
rappelle nos principes fondamentaux quant à           Lors de l’utilisation d’un SIA(10), l’avocat et l’en-                    peut avoir recours à l’anonymisation, ou bien
notre usage de l’IA : préservation du secret pro-     semble des membres de son cabinet doivent                                pseudonymisation et/ou créer une version abs-
fessionnel, maintien du jugement critique de          veiller à préserver ce secret professionnel.                             traite du cas. Les informations personnelles des
l’avocat, vérification systématique des résultats
Conformément à l’article 2 bis du RIN, « l’avocat                        clients permettant de les identifier doivent être
produits, et nécessité de se former continuelle-
ment. Complété par des annexes, le document           respecte le secret de l’enquête et de l’instruction                      remplacées par des données génériques.
constitue un socle minimum de recommanda-             (10) SIA : système basé sur une machine qui est conçu pour               Il peut également utiliser un outil déployé loca-
tions que chaque cabinet peut adapter à ses spé-      fonctionner avec différents niveaux d’autonomie et qui peut faire        lement, sans transmission externe des données
(8) Rapport, avril 2025, Cour de cassation : https://www.courde-             cificités.                                            preuve d’adaptabilité après son déploiement, et qui, pour des
cassation.fr/publications/autre-publication-de-la-cour/ia-prepa-                                                                   objectifs explicites ou implicites, déduit, à partir des données qu’il   à des serveurs tiers, ou opter pour une solution
rer-la-cour-de-cassation-de-demain-cour-de/presentation-du-rap-                Ce guide a vocation à être régulièrement actua-     reçoit, comment générer des résultats tels que des prédictions,          (souvent payante) garantissant la non-conser-
16   port-par-la-presidente-zientara                                              lisé pour tenir compte de l’évolution rapide des      du contenu, des recommandations ou des décisions qui peuvent                                                                     17
(9) Rapport, ministère de la Justice : https://www.justice.gouv.fr/sites/    technologies et de la réglementation.                 influencer des environnements physiques ou virtuels (article 3(1),       vation des données et leur non-utilisation à des
default/files/2025-06/rapport_ia_au_service_de_la_justice_0.pdf                                                                    Règlement IA de l’UE).                                                   fins d’entraînement.

La responsabilité civile professionnelle d’un        Les avocats pourraient être tentés d’insérer dans      travail ou un outil d’assistance complémentaire.       Les bons réflexes en matière de sécurité
avocat peut-elle être mise en cause en raison        leurs conventions d’honoraires des clauses limi-       Ils ne sauraient en aucun cas se substituer à          et protection des données
d’une erreur imputable au système d’intelli-         tatives de responsabilité liées aux problèmes de       l’appréciation professionnelle de l’avocat ni fon-
gence artificielle ?                                 sécurité des données, au secret professionnel          der une stratégie juridique sans autre examen          S’agissant de la transmission d’informations
et aux erreurs produites par l’intelligence arti-      approfondi, l’avocat devant toujours conserver         les bons réflexes de l ’ avocat
La responsabilité civile professionnelle
ficielle. Toutefois, la validité juridique de telles   son indépendance.                                      · Limiter les données transmises au strict néces-
d’un avocat peut être engagée du fait des
clauses demeure incertaine.                            - Exactitude et biais. Les contenus produits              saire ;
informations erronées des systèmes d’in-
telligence artificielle.                                                                                   par un outil d’IA peuvent être erronés (« hal-         · Anonymiser et pseudonymiser les données ;
Lors de l’utilisation d’une IA générative,             lucinations »), inexacts, incomplets, biaisés,         · Lorsque l’anonymisation et la pseudonymisa-
Les systèmes d’intelligence artificielle sont par-   quels sont les principaux points de vigilance          trompeurs, ou inadaptés au droit français                tion ne sont pas envisageables, préférer des
fois défaillants et peuvent produire des conte-      à prendre en compte ?                                  (risque accru pour les outils souvent entraînés          outils garantissant :
nus vraisemblables mais qui sont en réalité          Si l’avocat doit impérativement veiller à la pré-      sur la Common law et ne connaissant pas les                 - la suppression automatique des données ;
faux, dénommés « les hallucinations ».               servation du secret professionnel, il doit égale-      particularités du droit continental). L’avocat              - leur non-utilisation à des fins d’entraînement ;
L’article 1.3 du RIN précise qu’à l’égard de ses     ment veiller au respect d’autres principes rap-        doit examiner attentivement le contenu pro-            · Privilégier les outils, souvent payants, garan-
clients, l’avocat doit faire preuve de compétence,   pelés ci-dessous.                                      duit, afin d’en vérifier l’exactitude, la fiabilité,      tissant que les données ne sont pas utilisées
de dévouement, de diligence et de prudence.          - Principe de transparence algorithmique :             la lisibilité, l’exhaustivité, la conformité légale       à des fins autres que celles pour lesquelles
En vertu du principe de prudence, l’avocat qui       L’avocat privilégie les outils reposant sur des al-    et réglementaire, et pour identifier tout autre           elles ont été fournies, et qui offrent une pos-
a recours à un système d’intelligence artificielle   gorithmes explicables, audités et documentés,          contenu potentiellement problématique. A                  sibilité claire de suppression des données et
devra nécessairement vérifier la fiabilité des ré-   dont le fonctionnement, limitant les biais, est        défaut, il pourrait voir sa responsabilité civile         qui respectent également la propriété intel-
sultats obtenus.                                     transparent (notamment open source ou testé            professionnelle engagée et sa réputation enta-            lectuelle ;
Dans le cas où l’avocat utiliserait des infor-       en boîte blanche).                                     chée. L’avocat ne doit jamais se départir de son       ·P rivilégier l’utilisation d’outils ayant des
mations erronées tirées d’un système d’in-           - Obligation de supervision humaine : L’avo-           indépendance et de son jugement quant à l’op-             données d’entrée puisées dans un fonds ju-
telligence artificielle, sa responsabilité civile    cat demeure pleinement responsable des pres-           portunité d’utiliser le contenu généré par l’IA,          ridique (outil souvent payant). Les outils,
professionnelle pourrait être engagée. Si l’assu-    tations rendues à son client, y compris en cas de      et ce dans chaque cas spécifique.                         souvent gratuits, puisant les données d’en-
rance est en mesure de démontrer que l’avocat        recours à un SIA. Il lui incombe de vérifier sys-                                                                trées dans des sources gratuites, telles que
n’a pas procédé aux vérifications desdites in-       tématiquement les résultats générés, de les            L’avocat reste responsable du produit                     des blogs ou billets d’humeurs, reposent sur
formations, elle pourrait refuser de prendre en      analyser de manière critique et, le cas échéant,       du travail généré avec l’aide de l’IA.                    des données peu fiables pouvant conduire à
charge le sinistre.                                  de les compléter ou de corriger les erreurs ou                                                                   des hallucinations ;
Des avocats ont d’ores et déjà été condamnés         hallucinations, et ce pour garantir l’exactitude et                                                           · Vérifier la durée de conservation des données.
aux Etats-Unis et au Canada en raison de cita-       la pertinence des résultats produits par l’IA. Les
tion de jurisprudences inexistantes et créées        contenus produits, pour tout ou partie, par un
artificiellement par l’IA.                           SIA doivent être considérés comme une base de

Comment s’assurer que l’outil applique la                (les données du cabinet ne doivent pas sortir de           · Vérifier que l’outil proposé indique, dans la        thentification forte ou MFA et un compte in-
règlementation continentale ?                            l’environnement, point qui doit être vérifié par              politique de confidentialité, la liste de ses        dividuel doit être requis pour l’accès à la plate-
L’outil doit être adapté à un usage en droit fran-       un technicien) ;                                              sous-traitants (hébergeurs, déployeurs…), leur       forme.
çais, et non basé sur la common law.                   · Vérifier que le SIA tiers offre des garanties                pays d’hébergement ainsi que la conformité
les bons réflexes de l ’ avocat                           contractuelles notamment en s’engageant à                    RGPD desdits pays ;                                 Quelles sont les précautions à prendre en
· Préférer les outils développés dans un cadre           assurer :                                                 · Vérifier que l’outil mette à disposition des uti-   matière de propriété intellectuelle ?
juridique français et dont les données d’entrai-         - La sécurité des données d’entrée et de sortie ;         lisateurs de la documentation supplémentaire,       les bons réflexes de l ’ avocat
nement sont basées sur le corpus législatif, ré-         - L’absence de réutilisation des données ou               comme une notice d’information, une charte          · Rester vigilant quant :
glementaire ou jurisprudentiel français.                    d’entraînement du modèle à partir desdites              éthique, un code de conduite ou encore une               - à la reproduction ou la réutilisation
données ;                                               analyse d’impact sur la protection des don-                 d’œuvres protégées ;
Quelles sont les précautions à prendre pour                 - La suppression immédiate des données après              nées. Ces éléments sont un gage de maturité              - aux incertitudes liées aux droits attachés
s’assurer de la conformité de l’outil aux                      le traitement ou à l’issue des résultats obtenus ;      en termes de conformité et de sécurité ;                    aux contenus générés ;
règles de protection des données ?                          - L’hébergement dans l’espace économique               · S’assurer que la solution fournit les supports      · S’assurer que les créations de ses clients qu’il
Pour évaluer un SIA, il est essentiel de se                    européen ou dans un pays déclaré adéquat                de formation et la documentation nécessaires           s’agisse de brevets, œuvres littéraires ou
concentrer sur certains critères fondamentaux                  en vertu de l’article 45 du RGPD ;                      à une prise en main efficace.                          artistiques ou d’autres créations protégées ne
qui garantissent la conformité légale, la sécuri-           - L’engagement contractuel de confidentiali-                                                                     soient pas utilisées ou partagées sans consen-
té des données et la protection des droits des                 té pris par le prestataire ;                         Comment vérifier la sécurité du SIA ?                     tement explicite ;
utilisateurs.                                               -L e cloisonnement des traitements (tech-              les bons réflexes de l ’ avocat                        · S’assurer que lesdites données demeurent la
La saisie, le téléversement, la copie, la trans-               niquement isolés des traitements d’autres            Face à un SIA externe et non développé en in-             propriété exclusive du client.
mission d’éléments couverts par le secret pro-                 utilisateurs).                                       terne :
fessionnel dans un SIA doivent en permanence                                                                        · Privilégier un outil ayant obtenu des certifica-     L’automatisation du raisonnement et la rapidité
s’effectuer dans le respect des obligations déon-      Quelles sont les précautions à prendre pour                     tions reconnues, telles que « SOC2 type II »,        des résultats peuvent entraîner un relâchement
dans la réflexion critique. L’avocat reste l’expert,
tologiques de l’avocat.                                s’assurer que l’outil est conforme aux règles                   « ISO 27001, » « HDS », « SecNumCloud ». La          en vérifiant, nuançant et validant les informa-
les bons réflexes de l ’ avocat                        de protection des données ?                                     présence de certifications est un gage de sé-        tions produites.
· Vérifier que le SIA est développé et hébergé en     les bons réflexes de l ’ avocat                                 curité, les auditeurs certificateurs étant indé-     En toutes circonstances, l’IA doit rester un outil
interne par le cabinet, dans un environnement       · Demander au prestataire extérieur la trans-                  pendants ;                                           d’assistance et non un substitut au raisonne-
sécurisé, sans possibilité d’accès par des tiers       mission de ses CGU ainsi que sa politique de              · Le chiffrement des échanges (en HTTPS au             ment juridique.
extérieurs ;                                           confidentialité. Ces documents doivent être à                minimum) doit être mis en place. Un dispo-
J’ai un doute sur la protection et sécurité des
· Vérifier que le SIA tiers est utilisé dans un en-      jour et compréhensibles.                                     sitif empêchant l’empoisonnement de don-
données, qui dois-je contacter ?
vironnement sécurisé, isolé, étanche, cloisonné,         - Lire en priorité les sections relatives aux             nées (data poisoning : l’injection des données
Le RSSI de l’Ordre : rssi@avocatparis.org
garantissant l’absence de toute interaction ou              données personnelles, à la responsabilité et            malveillantes pendant l’entraînement) ;
20                                                                                                                                                                              La DPO de l’Ordre : dpo@avocatparis.org                  21
interconnexion non maîtrisée avec l’extérieur               aux droits des utilisateurs.                         · L’accès au SIA doit être protégé par une au-

un an d’innovation au barreau de paris

IA & D ÉO N TOLOG I E POUR L ES AVOCATS
L’ ES S E N T I E L EN 5 POI NTS

ANNEXE 1 :
GUI DE DU BARREAU DE
PARI S SUR L’ UTI L I SATI ON
DE L’ I NTEL L I GENCE
ARTI F I CI EL L E AU S EI N
D’ UN CABI NET D’AVOCAT
Préambule
Le barreau de Paris, sous le bâtonnat de Pierre
Hoffman et Vanessa Bousardo, s’est saisi du
sujet de l’Intelligence Artificielle (IA), qui re-
présente aujourd’hui un levier puissant d’op-
timisation de la productivité dans les cabinets
d’avocats.
L’IA s’impose désormais comme un outil incon-
tournable dans l’écosystème juridique : automa-
tisation de tâches, rédaction assistée ou encore
recherche juridique optimisée.
Ces outils, qui modifient profondément les
pratiques professionnelles dans le secteur ju-
ridique, permettent aux avocats d’améliorer
leur productivité tout en se concentrant exclu-
sivement sur leur valeur ajoutée dans leur do-
maine de compétence : réflexion stratégique,
conseil, défense.

livre blanc sur l’intelligence artificielle
SOMMAI RE                                                                                    un an d’innovation au barreau de paris

Cependant, leur usage soulève des risques ma-            règles déontologiques et règlementaires               1. DÉFINITIONS.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 26      3.1. LA PROTECTION
DES DONNÉES
jeurs :                                                  (points 2 et 3) qui doivent être respectées par
2. RESPECT DES OBLIGATIONS                                                   PERSONNELLES.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  28
- en matière de déontologie (secret profession-         l’ensemble des avocats du barreau de Paris                DÉONTOLOGIQUES.  .  .  .  .  .  .  .  .  .  .  .  . 27
nel, devoir de prudence, de diligence, de trans-      quant à l’utilisation d’un Système d’Intelli-                                                                                 3.2. LA PROPRIÉTÉ
parence, d’indépendance, etc.),                       gence Artificielle (ci-après « SIA »), à charge       2.1. CONFIDENTIALITÉ ET SECRET                                               INTELLECTUELLE .  .  .  .  .  .  .  .  .  .  .  .  .  29
PROFESSIONNEL.  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27
- liés à la confidentialité (secret des affaires, se-   pour chacun d’eux de s’assurer de leur respect
4. REQUIS TECHNIQUES
cret de l’instruction et de l’enquête, etc.),         par le personnel professionnel, les membres           2.2. SECRET DE L’INSTRUCTION.  .  .  .  .  .  . 27
PRÉALABLES ET POINTS
- de protection de données personnelles (règles         de leur cabinet (stagiaires, collaborateurs, sa-      2.3. DILIGENCE, LOYAUTÉ                                                    D’ATTENTION.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .    30
RGPD),                                                lariés, etc. ) ainsi que par les prestataires exté-         ET PRUDENCE.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27
4.1. REQUIS TECHNIQUES
- de sécurité informatique (vulnérabilité face          rieurs auxquels ils pourraient faire appel, étant     2.4. FORMATION ET                                                            PRÉALABLES.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  30
aux cyberattaques),                                   souligné qu’ils engagent leur responsabilité à              DEVOIR DE COMPÉTENCE.  .  .  .  .  .  .  . 27
- de fiabilité (biais algorithmiques, erreurs, hal-     ce titre.                                                                                                                     4.2. POINTS D’ATTENTION.  .  .  .  .  .  .  .  .  .  . 31
lucinations, etc.).                                                                                         3. RESPECT DE RÉGLEMENTATIONS
Il convient également de rappeler que l’avocat            SPÉCIFIQUES.  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 28
Ces risques sont d’autant plus importants qu’ils         doit, en toutes circonstances, respecter l’en-
peuvent résulter de la divulgation volontaire            semble des règles déontologiques régissant la
ou involontaire d’informations couvertes par             profession.
le secret professionnel, avec une vigilance
accrue à avoir lorsque l’outil est accessible li-        Ces lignes directrices constituent un socle mi-
brement et que les conditions d’utilisation ou           nimum de recommandations, chaque cabinet
les politiques de confidentialité prévoient la           pouvant les compléter, notamment via l’adop-
conservation, l’analyse ou la réutilisation des          tion d’une charte interne.
données saisies à des fins d’amélioration du
service, voire d’entraînement du modèle.
Il est important de rappeler que les nouvelles
technologies ont vocation à venir en appui de
l’expertise humaine, sans s’y substituer.
Ainsi, l’objectif de ce guide n’est nullement de
proscrire l’usage des nouvelles technologies et
en particulier de l’IA, mais d’accompagner les
professionnels dans une pratique maîtrisée.
Ces lignes directrices visent à rappeler les

1. DÉFINITIONS                                       ticle « Comment déployer une IA générative ?         sur la base desquelles le système produit les         SECRET DE L’INSTRUCTION
La CNIL apporte de premières précisions », 18        données de sortie.                                    Conformément à l’article 2 bis du RIN, « l’avocat
Système d’intelligence artificielle : système        juillet 2024).                                                                                             respecte le secret de l’enquête et de l’instruction
basé sur une machine qui est conçu pour                                                                   Données de sortie : données produites par un          en matière pénale, en s’abstenant de communi-
fonctionner avec différents niveaux d’autonomie      Biais : distorsion dans les résultats, issue des     système d’IA pour un Utilisateur.                     quer, sauf pour l’exercice des droits de la défense,
et qui peut faire preuve d’adaptabilité après son    données d’entraînement communiquées de                                                                     des renseignements extraits du dossier, ou de pu-
déploiement, et qui, pour des objectifs explicites   façon partielle ou inadaptées. Le résultat ne        SaaS : (Software as a service) est un service de      blier des documents, pièces ou lettres intéressant
ou implicites, déduit, à partir des données          reflète ainsi pas fidèlement la réalité, affectant   cloud computing dans lequel le fournisseur            une enquête ou une information en cours.
qu’il reçoit, comment générer des résultats          ainsi la précision et l’objectivité de ses prédic-   offre une solution logicielle, accessible depuis      Il ne peut transmettre de copies de pièces ou
tels que des prédictions, du contenu, des            tions ou décisions.                                  Internet, en tant que service. Le client n’a pas      actes du dossier de la procédure à son client ou
recommandations ou des décisions qui peuvent                                                              à gérer l’infrastructure sous-jacente, installer ou   à des tiers que dans les conditions prévues à l’ar-
influencer des environnements physiques ou           Hallucinations : résultats erronés ou inventés       mettre à jour l’application.                          ticle 114 du Code de procédure pénale. »
virtuels (article 3(1), Règlement IA de l’UE).       générés par l’outil d’IA.
L’utilisation d’un SIA à des fins d’analyse ou de
Intelligence artificielle : ensemble des             Discrimination : toute distinction opérée entre      2. RESPECT DES OBLIGATIONS                            traitement d’un dossier pénal en cours ne sau-
techniques permettant à une machine de               des personnes physiques ou morales basée sur         DÉONTOLOGIQUES                                        rait justifier la saisie ou la transmission d’infor-
simuler l’intelligence humaine, notamment            des caractéristiques protégées par la loi ou des                                                           mations couvertes par ce secret.
pour apprendre, prédire, prendre des décisions       critères arbitraires tel que défini par le Code      CONFIDENTIALITÉ ET SECRET PROFES-
et percevoir le monde environnant. Dans le           pénal et résultant de l’utilisation des systèmes     SIONNEL                                                Exemple :
cas d’un système informatique, l’intelligence        d’intelligence artificielle.                         Le secret professionnel de l’avocat est d’ordre        Interroger un outil d’IA pour améliorer la rédac-
tion d’écritures en y insérant des éléments pré-
artificielle est appliquée à des données                                                                  public. Il est général, absolu et illimité dans le     cis issus d’un litige en cours (noms des parties,
numériques.                                          Données ouvertes (Open data) : données               temps (article 2.1 du RIN). Il couvre toutes les       stratégie de défense, pièces annexées, extrait du
numériques auxquelles les usagers peuvent            matières, que ce soit en conseil ou en défense, et     dossier pénal…) expose l’avocat à une violation
IA générative : désigne les systèmes capables        accéder librement.                                   quel qu’en soit le support (matériel ou immaté-        du secret professionnel et/ou de l’instruction au-
quel il est soumis.
de créer des contenus (texte, code informatique,                                                          riel [papier, télécopie, voie électronique…]) (art.
images, musique, audio, vidéos, etc.). Lorsqu’ils    Données à caractère personnel : toute                2.2 du RIN).                                           Solutions possibles :
- Anonymiser, pseudonymiser et/ou créer une
permettent de réaliser un large éventail de          information se rapportant à une personne             Lors de l’utilisation d’un SIA, l’avocat et l’en-      version abstraite du cas,
tâches, ces systèmes peuvent être qualifiés          physique identifiée ou identifiable (article 4.1     semble des membres de son cabinet doivent              - Utiliser un outil déployé localement, sans
de systèmes d’IA à usage général. C’est par          RGPD).                                               veiller à préserver ce secret professionnel.           transmission externe des données à des serveurs
tiers,
exemple le cas des systèmes intégrant des                                                                                                                        - ou opter pour une solution (souvent payante)
grands modèles de langage (en anglais « large        Données d’entrée : données fournies à un sys-                                                               garantissant la non-conservation des données
26                                                                                                                                                                    et leur non-utilisation à des fins d’entraînement.     27
language models » ou LLM). (Site CNIL ar-            tème d’IA ou directement acquises par celui-ci,

DILIGENCE, LOYAUTÉ ET PRUDENCE                           - Garder un esprit critique par rapport aux ré-         conduire ou autres pièces d’identité…), identi-         LA PROPRIÉTÉ INTELLECTUELLE
Conformément à l’article 1.3 du RIN., l’avo-             ponses données,                                         tés, numéros officiels (sécurité sociale ou élé-        L’avocat utilise des outils d’intelligence artifi-
cat est tenu, en toutes circonstances, de faire          - S’abstenir de tout usage d’une IA susceptible         ments d’identification équivalents), adresses           cielle afin de générer des contenus, une atten-
preuve à l’égard de ses clients de compétence,           d’altérer l’authenticité des preuves.                   personnelles, numéros et coordonnées ban-               tion particulière doit être portée aux risques
de dévouement, de diligence et de prudence                                                                       caires, informations médicales, informations            juridiques liés à l’exploitation de ces contenus
dans l’exercice de sa mission.                           FORMATION ET DEVOIR DE COMPETENCE                       relatives à l’orientation sexuelle ou religieuse,       en matière de propriété intellectuelle, et ce tant
L’utilisation d’un SIA contribue au devoir de            L’avocat a une obligation de formation conti-           antécédents judiciaires, ou toute donnée proté-         pour ses propres créations que pour celles de
compétence de l’avocat, dès lors qu’il s’accom-          nue (art. 14-2 de la Loi n°71-1130 du 31 décembre       gée par le RGPD.                                        ses clients.
pagne d’un contrôle critique des éléments de             1971).
réponse obtenus.                                         Ainsi, l’avocat doit se former, déontologique-          D’une manière générale, l’avocat limite la quan-         Recommandations :
L’avocat doit être vigilant quant :
Ainsi, l’avocat et les membres de son cabinet            ment et professionnellement, et rester informé,         tité d’informations fournies à un SIA tiers ac-          - à la reproduction ou la réutilisation d’œuvres
doivent :                                                dans le cadre de sa formation continue, à l’évo-        cessible par Saas dans le cadre des requêtes             protégées,
- Vérifier la fiabilité et la sécurité de l’outil uti-   lution du fonctionnement et des finalités de l’in-      qu’il émet, en n’utilisant que des données géné-         - aux incertitudes liées aux droits attachés aux
lisé et des réponses apportées (attention aux            telligence artificielle en général et de son SIA        rales ne contenant pas de données spécifiques.           contenus générés.
risques d’hallucinations notamment),                     en particulier.                                                                                                  L’avocat :
- s’assure que les créations de ses clients, qu’il
- Vérifier sur l’outil d’IA utilisé qu’il soit à jour    Il doit également veiller à la formation des            Ainsi, l’avocat veille à :
s’agisse de brevets, œuvres littéraires ou artis-
des dernières évolutions législatives, jurispru-         membres de son cabinet (collaborateurs, assis-          - Limiter les données transmises au strict néces-       tiques ou d’autres créations protégées ne soient
dentielles, doctrinales,                                 tant(e) juridique, stagiaire, juriste, secrétaire ju-      saire ;                                               pas utilisées ou partagées sans consentement
ridique etc.) quant à l’utilisation d’un SIA sur le     - Anonymiser et pseudonymiser les données ;             explicite,
- veille à ce que ces données restent la propriété
L’automatisation du raisonnement et la rapidité         plan technique et déontologique.                        - Lorsque l’anonymisation ou la pseudonymisa-           exclusive du client.
des résultats peuvent entraîner un relâchement                                                                     tion n’est pas possible, préférer des outils ga-
dans la réflexion et l’analyse critique.
rantissant :
L’avocat doit rester l’expert et le garant de la
rigueur juridique, en vérifiant, nuançant et va-        3. RESPECT DE RÉGLEMENTATIONS                                - la suppression automatique des données ;
lidant les informations produites par des outils        SPÉCIFIQUES                                                  - leur non-utilisation à des fins d’entraîne-
d’IA et les références communiquées par cet ou-                                                                         ment ;
til (doctrine citée, jurisprudences…).
LA PROTECTION DES DONNEES PERSON-                       - Vérifier la durée de conservation des données.
Recommandations :                                       NELLES
Privilégier l’utilisation d’outils ayant des don-                                                                Recommandations :
nées d’entrée puisées dans un fonds juridique           L’avocat ne doit pas téléverser ou communiquer
Privilégier les outils, souvent payants, garantis-
(outil souvent payant). Les outils, souvent gra-        à un SIA des données à caractère personnel               sant que les données ne sont pas utilisées à des
tuits, puisant les données d’entrées dans des           et/ ou bien sensibles (« Données à caractère             fins autres que celles pour lesquelles elles ont été
sources gratuites, telles que des blogs ou billets                                                               fournies, et qui offrent une possibilité claire de
d’humeurs, reposent sur des données peu fiables         personnel ») : informations contenues dans
28                                                                                                                     suppression des données.                                                                                       29
pouvant conduire à des hallucinations.                  des documents officiels (passeport, permis de

4. REQUIS TECHNIQUES PRÉALABLES                         (iii) Le SIA tiers doit également offrir des ga-        POINTS D’ATTENTION                                    Common law et ne connaissant pas les particu-
ET POINTS D’ATTENTION                                          ranties contractuelles notamment en s’en-         • Principe de transparence algorithmique :            larités du droit continental).
gageant à assurer :                               L’avocat privilégie les outils reposant sur des al-   L’avocat doit examiner attentivement le conte-
REQUIS TECHNIQUES PRÉALABLES                                                                                     gorithmes explicables, audités et documentés,         nu produit, afin d’en vérifier l’exactitude, la fia-
Pour évaluer un outil d’intelligence artificielle, il   · La sécurité des données d’entrée et de sortie ;       dont le fonctionnement, limitant les biais, est       bilité, la lisibilité, l’exhaustivité, la conformité
est essentiel de se concentrer sur certains critères    ·L ’absence de réutilisation des données ou             transparent (notamment open source ou testé           légale et réglementaire, et pour identifier tout
fondamentaux qui garantissent la conformité lé-            d’entraînement du modèle à partir desdites            en boîte blanche).                                    autre contenu potentiellement problématique,
gale, la sécurité des données et la protection des         données ;                                                                                                   à défaut, il pourrait voir sa responsabilité enga-
droits des utilisateurs. Afin d’accompagner cette       · La suppression immédiate des données après            • Obligation de supervision humaine : L’avo-          gée et sa réputation entachée.
démarche d’évaluation, il est recommandé de se             le traitement ou à l’issue des résultats obtenus ;    cat demeure pleinement responsable des pres-
référer à une check-list plus complète annexée          · L’hébergement dans l’espace économique eu-            tations rendues à son client, y compris en cas        L’avocat ne doit jamais se départir de son indé-
au présent guide (annexe n° 2).                            ropéen ou dans un pays déclaré adéquat en             de recours à un SIA. Il lui incombe de vérifier       pendance et de son jugement quant à l’opportu-
La saisie, le téléversement, la copie, la transmis-        vertu de l’article 45 du RGPD ;                       systématiquement les résultats générés, de            nité d’utiliser le contenu généré par l’IA, et ce
sion ou l’exposition d’éléments couverts par le         · L’engagement contractuel de confidentialité           les analyser de manière critique et, le cas           dans chaque cas spécifique.
secret professionnel dans un SIA doit en per-              pris par le prestataire ;                             échéant, de les compléter ou de corriger les
manence s’effectuer dans le respect des obliga-         · Le cloisonnement des traitements (technique-          erreurs ou hallucinations, et ce pour garantir        L’avocat reste responsable du produit du tra-
tions déontologiques de l’avocat.                          ment isolés des traitements d’autres utilisateurs).   l’exactitude et la pertinence des résultats pro-      vail généré avec l’aide de l’IA.
duits par l’IA.
Il est par conséquent recommandé de s’assurer                                                                    Les contenus produits, pour tout ou partie, par
L’automatisation du raisonnement et la rapidi-
que :                                                                                                            un SIA doivent être considérés comme une               té des résultats peuvent entraîner un relâche-
L’avocat veille, avant d’utiliser un SIA, à véri-
fier ces garanties notamment en examinant les           base de travail ou un outil d’assistance com-          ment dans la réflexion critique. L’avocat reste
(i) Le SIA est développé et hébergé en interne          Conditions Générales d’Utilisation (« CGU »),           plémentaire. Ils ne sauraient en aucun cas se          l’expert, en vérifiant, nuançant et validant les
les politiques de confidentialité du prestataire                                                               informations produites.
par le cabinet, dans un environnement sé-                                                                   substituer à l’appréciation professionnelle de
ainsi que, le cas échéant, les notices d’informa-
curisé, sans possibilité d’accès par des tiers      tions, les chartes éthiques ou les codes de bonne
l’avocat ni fonder une stratégie juridique sans        En toutes circonstances, l’IA doit rester un
extérieurs ;                                        conduite en matière d’IA.                               autre examen approfondi, l’avocat devant tou-          outil d’assistance et non un substitut au rai-
sonnement juridique.
> consulter la check-list interactive afin d’éva-
jours conserver son indépendance.
(ii) Le SIA tiers est utilisé dans un environne-        luer votre fournisseur SIA <
ment sécurisé, isolé, étanche, cloisonné,                                                                  • Exactitude et biais. Les contenus produits
garantissant l’absence de toute interaction                                                                par un outil d’IA peuvent être erronés (« hallu-
ou interconnexion non maîtrisée avec l’exté-                                                               cinations »), inexacts, incomplets, biaisés, trom-
rieur (les données du cabinet ne doivent pas                                                               peurs, ou inadaptés au droit français (risque
sortir de l’environnement, point qui doit être                                                             accru pour les outils souvent entraînés sur la
vérifié par un technicien) ;

AN N EXE 2 :
Che c k l is te de s p o i n ts à vé r i f ier
auprè s d u four n is seur du S IA*

CRITÈRES D’ÉVALUATION                                      QUESTION                                                                         EXPLICATION
1. INFO R MATI O NS G É N ÉRAL ES ET G O UV E RN AN C E

CGU et politique de                                        L’outil dispose-t-il de CGU à jour et compréhensibles ? L’outil dispose-t-il     Lire en priorité les sections relatives aux données personnelles, à la responsabilité et aux droits des utilisateurs.
confidentialité disponibles                                d’une politique de confidentialité à jour et compréhensible ?
Documentations supplémentaires                             L’outil met-il à la disposition des utilisateurs une notice d’information, une   Les documents supplémentaires peuvent être : une notice d’information, une charte éthique, un code de conduite ou
charte éthique, un code de conduite ou encore une analyse d’impact sur la        encore une analyse d’impact sur la protection des données. Ceux-ci sont un bon indicateur de maturité éthique de l’outil.
protection des données ?
Formation et documentation                                 L’utilisateur peut-il demander des informations quant à la formation             Demander des informations sur la formation et la documentation fournies pour faciliter l’adoption et l’utilisation de
et documentation fournies pour faciliter l’adoption et l’utilisation des         leurs services.
services ?
Liste des sous-traitants                                   L’outil fournit-il la liste des sous-traitants (hébergeurs, déployeurs…) ?       Les sous-traitants sont les partenaires potentiels de votre fournisseur IA. Vérifier leur pays d’hébergement et leur
conformité RGPD.
Utilisation en droit français                              L’outil est-il adapté à un usage en droit français (non basé sur la common       Vérifier que l’outil est adapté à un usage en droit français, c’est-à-dire non basé sur la common law. Préférer les outils
law) ?                                                                           développés pour ou validés dans le cadre du droit continental.

2 . D O NNÉES T R AI TÉ ES

Y a-t-il un stockage des prompts                           Les questions posées sont-elles conservées ?                                     Le prompt est la question que vous posez à l’IA. Ce critère permet d’évaluer si le système d’IA conserve l’historique de
vos prompts pour une réutilisation ultérieure ou à des fins publicitaires.
Stockage des réponses                                      Les réponses générées sont-elles conservées ?                                    Les réponses sont vos conversations avec l’IA.
Stockage des fichiers téléversés                           Les fichiers sont-ils enregistrés ?                                              Les fichiers téléversés sont les pièces jointes que vos fournissez à l’IA.
Stockage des métadonnées                                   IP, localisation, date, navigateur, etc. sont-ils collectés ?                    Les métadonnées sont toutes les informations non visibles de vos données et qui permettent de les identifier
(ex: adresse IP, date/ heure de connexion, …).

* Téléchargez et enregistrez la check list interactive pour pouvoir l’utiliser.

CRITÈRES D’ÉVALUATION                         QUESTION                                                                         EXPLICATION
3.P R OTECT IO N DES D O N N É ES P ERS O N N E LL ES - CON F I D E NT I A L I T É D ES D ONN É ES -
CONFOR MI TÉ À LA P RO P RIÉTÉ IN TE LL ECTU E L L E

Réutilisation des données                     Les données sont-elles utilisées pour l’entraînement ou autre finalité ?         Les données peuvent être réutilisés par l’outil pour s’entrainer ou pour une autre finalité.
Droit d’opposition à la réutilisation         L’utilisateur peut-il s’opposer ? Est-ce simple (via un bouton sur la plate-     Le droit d’opposition doit exister et doit être simple à activer.
forme ou plus complexe) ?
Utilisation des cookies / traceurs            L’outil utilise-t-il des traceurs tiers ?                                        Les traceurs tiers sont des cookies qui récupèrent vos données pour une personne tierce.
Configuration des cookies                     L’utilisateur est-il en mesure de ne conserver que les cookies obligatoires ?    Les cookies doivent pouvoir être bloqués et/ou choisis.
Respect de la propriété intellectuelle        L’outil utilise-t-il des données d’entrée protégées par la propriété intellec-   Le fournisseur s’engage contractuellement à respecter le droit de la propriété intellectuelle des données utilisées.
tuelle et l’éditeur de l’outil s’est-il assuré du respect de ces droits ?

4. SÉCUR ITÉ DES D O N N ÉES

Transmission possible des                     Les données peuvent-elles être transmises à des autorités judiciaires ou         Vérifier si des lois locales (comme le Cloud Act aux USA) permettent un accès aux données par des autorités étrangères.
données aux autorités                         administratives d’un pays tiers ?
Certifications obtenues en matière            L’éditeur ou le prestataire dispose-t-il de certifications reconnues ? (SOC2     Vérifier si l’outil a obtenu une certification reconnu en matière de sécurité des systèmes.
de sécurité des systèmes                      type II, ISO 27001, HDS, SecNumCloud…)
Chiffrement                                   Les échanges sont-ils chiffrés (HTTPS au minimum) ?                              Le chiffrement permet de garantir l’intégrité des données. Vérifier si l’outil dipose d’un moyen de chiffrement des
données.
Empoisonnement de données                     Les dispositifs empêchant l’injection des données malveillantes pendant          L’outil doit avoir un système empêchant l’introduction de données corrompues.
(data poisoning)                              l’entraînement sont -ils prévus ?
Authentification/ compte individuel           L’accès est-il protégé par une authentification forte ou MFA ?                   L’authentification permet à l’outil de s’assurer de la légitimité de l’utilisateur qui se connecte.
Identification du Délégué à la                Les coordonnées du DPO sont-elles mentionnées sur le site ou sur les docu-       Le DPO est le responsable de la conformité en lien aux données.
Protection des Données (DPO)                  ments transmis à l’utilisateur ?
Accord SLA                                    Des SLA clairs et détaillant les temps de disponibilité, les délais de           Les accords SLA sont les dispositions contractuelles qui déterminent les exigences de sécurité entre le fournisseur et
réponse et les pénalités en cas de non-respect sont-ils mis en évidence ?        le client. Vérifier s’il est possible de signer un SLA.
Support technique                             Qu’en est-il de la qualité et la disponibilité du support technique, y compris   Vérifier si un support technique existe et s’il répond dans des délais brefs.
les options de support 24/7 et les délais de réponse ?
Conformité RGAA                               Audit en utilisant l’outil ARA. Axen Lighthouse, web developper                  La conformité RGAA est l’accessibilité à l’outil par la personne souffrant d’un handicap.
PAS (Plan Assurance Securité)                 Le PAS décrit tous les moyens mis en œuvre par le prestataire pour pro-          Le PAS permet de préciser comment le fournisseur se conforme aux exigences de cybersécurité.
téger son système et vos données. https://www.haas-avocats.com/actua-
lite-juridique/pourquoi-rediger-plan-dassurance-securite/

AN N EXE 3 :                      ANNEXE 4 :
Com me n t b i e n p ro mp te r   I A et déo nto lo gie : l’essent iel en 5 po int s

\#9

## Cour de cassation et intelligence artificielle: préparer la Cour de demain (rapport, avril 2025)

**Source.** Publisher: Cour de cassation (report published on vie-publique.fr by DILA). Title: Cour de cassation et intelligence artificielle - Préparer la Cour de cassation de demain. URL: https://www.vie-publique.fr/files/rapport/pdf/298467.pdf Edition / in-force date: Avril 2025. Retrieved: 2026-12-18. Method: automated download; converted with pdftotext -layout; page numbers and repeated running headers/footers removed, whitespace normalised. SHA-256 of original: 9fd6fbc74e1f9970729137531ece8b2c48bdb9d67aea82cabd08b5e07880ab70. Language: French (original). Rights: no permission obtained; publisher terms not reviewed for redistribution. Status: court working-group report on the court's own use of AI (not a rule for lawyers).

RAPPORT
Préparer la Cour de cassation de demain
Cour de cassation et intelligence artificielle

IA

Avril 2025

SYNTHESE
Par lettre de mission en date du 29 mai 2024, le premier président et le procureur général
ont institué un groupe de travail interne à la Cour de cassation chargé à la fois d’identifier
les cas d’usage possibles de l’intelligence artificielle (IA) à la Cour et de conduire une
réflexion sur les interrogations que ces usages pouvaient susciter, au regard de l’office du
juge et du respect des droits humains.

1 La méthodologie du groupe : l’association étroite de juristes
et de scientifiques
Le groupe de travail, composé de représentants de la première présidence, du parquet
général, de chacune des chambres de la Cour et du Service de documentation des études
et du rapport (SDER) ainsi que du greffe, a procédé, dans un premier temps, à un
recensement très large des besoins en IA, en interrogeant l’ensemble des magistrats de
la Cour ainsi que des personnels de greffe. Dans un second temps, il s’est attelé à une
analyse de chacun de ces cas d’usage.
Pour mener à bien cette étude, le groupe de travail a auditionné une vingtaine de
personnes, représentants du ministère de la justice, de l’Ecole nationale de la
magistrature (ENM), des professions judiciaires, de la Commission européenne pour
l’efficacité de la justice (CEPEJ) ainsi que des experts en matière d’IA dans le champ de
la justice, scientifiques ou juristes, universitaires, éditeurs juridiques et issus des
legaltechs. Il a aussi échangé, avec les autres hautes cours nationales (Conseil
constitutionnel et Conseil d’Etat) et avec la cour d’appel de Paris, sur leur
appréhension de l’IA et a dressé, avec l’aide du Service des relations internationales de
la Cour, un panorama des usages de l’IA dans les juridictions étrangères, notamment
dans les cours suprêmes.
Il s’est aussi appuyé très largement sur l’expérience existante de la Cour de cassation
en matière d’IA et sur l’expertise des ingénieurs du laboratoire d’innovation du
SDER, membres du groupe de travail, qui ont apporté leur éclairage technique sur les cas
d’usage recensés. Il faut souligner, à cet égard, que la Cour de cassation occupe une
position unique au sein de l’institution judiciaire car elle a pu constituer une équipe
interne de data science, dédiée aux travaux d’IA. Dans le cadre du projet d’open data des
décisions de justice, la Cour de cassation a conçu dès 2019 un logiciel d’anonymisation
reposant sur de l’IA. En 2020, la Cour a mis en place un outil d’aide à l’orientation des
mémoires ampliatifs vers les différentes chambres civiles de la Cour qui a
considérablement amélioré l’organisation du service. La Cour a également développé un
projet ambitieux d’aide à la recherche de divergences de jurisprudence, ayant donné des
résultats intéressants en matière de recherche de similarité entre des décisions, de résumé
automatisé de décisions et de classification des décisions par mots clés.
Pour ses travaux, le groupe a entendu appréhender largement la notion d’IA sans se limiter
à l’examen des potentialités de la seule IA générative. Il s’est aussi référé à des

technologies plus anciennes telles que des systèmes experts ou l’apprentissage
automatique ainsi qu’à la combinaison de différents types d’IA.
Tout en exprimant un intérêt pour les services d’IA existant sur le marché, à usage général
ou pour les besoins des juristes, le groupe de travail s’est concentré sur l’examen de cas
d’usage pouvant être développés par la Cour de cassation pour répondre à ses besoins
propres. Il ressort en effet de l’expérience de la Cour que le développement interne
d’outils offre des facilités d’agilité dans la gestion des projets, d’interconnexion des
profils techniques et métier, et des coûts bien moins importants que le recours à des
prestataires. Cela permet également d’assurer une meilleure maîtrise des données et, dès
lors, de mieux garantir la fiabilité et la transparence des algorithmes. Cette approche
simplifie également la maîtrise de l’hébergement des systèmes d’IA (SIA), sur des
serveurs propres de la Cour de cassation ou un cloud sécurisé.

2 L’identification des critères d’évaluation des cas d’usage
Les travaux du groupe l’ont conduit à définir des critères d’évaluation des cas d’usage,
de nature à favoriser la comparaison de leurs intérêts et limites.
Ces critères sont, en premier lieu, des critères éthiques, juridiques et fonctionnels.
Les critères éthiques identifiés relèvent de la conciliation du SIA avec les droits
fondamentaux, et de questions relatives au développement durable, tenant plus
particulièrement à la frugalité des algorithmes, c’est-à-dire à la proportionnalité de la
puissance de calcul et donc de l’énergie déployée pour répondre à une problématique.

Les critères juridiques reflètent les contraintes du cadre juridique devant être respecté
pour la mise en œuvre d’un SIA. De toute évidence, un soin particulier doit être apporté
au respect du règlement sur l’intelligence artificielle (RIA), avec la question,
essentielle, de savoir si un système d’intelligence artificielle (SIA) destiné à être mis en
œuvre relève ou non d’un SIA à haut risque. A l’étude, il apparaît que même si les SIA
destinés à être utilisés par les autorités judiciaires sont en principe à haut risque, les
exceptions sont nombreuses et relativement larges, de telle sorte qu’il est probable que la
plupart des cas d’usage envisagés dans le domaine de la justice ne relèvera pas de cette
catégorie.

De même, le respect du règlement général sur la protection des données (RGPD) doit
faire l’objet d’une vigilance particulière, dès lors notamment que le SIA requiert le
traitement de catégories particulières de données à caractère personnel au sens de
l’article 9 du RGPD (données de santé notamment), ce qui sera très fréquent pour les
données de justice.

Les critères fonctionnels correspondent à l’intérêt pour les métiers au sein de la Cour, et
potentiellement, plus généralement, de l’institution judiciaire de mettre en place un
système d’IA. Cet intérêt peut résulter de la perspective soit d’un gain de qualité, soit
d’un gain d’efficacité, qu’il convient d’évaluer précisément.
En second lieu, parallèlement aux critères éthiques, juridiques et fonctionnels, le groupe
de travail a identifié des critères techniques et économiques. Les critères techniques visent
à évaluer, dans l’ensemble, la faisabilité du projet, sous deux angles. Le premier est celui

de la disponibilité de la donnée. En effet, la plupart des projets d’IA repose sur
l’exploitation de jeux de données et il est nécessaire, d’une part, de s’assurer que cette
donnée est bien disponible, le cas échéant avec l’accord d’une tierce partie, d’autre part,
d’évaluer si la donnée est utilisable telle quelle ou si elle nécessite des travaux de
transformation ou d’annotation. Le second est celui de la faisabilité selon l’état de l’art
en matière d’IA.
Les critères économiques permettent d’évaluer le coût d’ensemble d’un projet, en
distinguant les ressources humaines (ressources en science de la donnée, ressources
métier, autres ressources de développement), le coût de la puissance de calcul pouvant
être nécessaire pour l’entraînement de modèles algorithmiques et le coût d’exploitation.
Il est à noter que cette méthodologie d’évaluation pourrait servir de référence aux
juridictions qui s’inscriraient dans une démarche similaire et souhaiteraient à leur tour
développer et expérimenter des programmes d’IA pour leurs besoins spécifiques.

3 Le recensement des cas d’usage
Le groupe de travail a envisagé cinq catégories de cas d’usage répondant à des besoins
distincts. Même si ces cas d’usage font l’objet de déclinaisons particulières pour la Cour
de cassation, ils paraissent applicables à l’ensemble des juridictions.
En premier lieu, le groupe de travail a envisagé le recours à une IA pour structurer et
enrichir les documents transmis, par exemple en repérant les références normatives ou
jurisprudentielles citées dans des mémoires. Il a aussi identifié des cas d’usage
spécifiques au greffe.
En second lieu, il a mis en exergue trois grandes familles de cas d’usage. Il s’agit d’abord
des cas d’usage relatifs à l’exploitation des écritures des parties. Ces cas d’usage
permettraient à la Cour d’améliorer son système d’orientation des pourvois, de mieux
repérer les connexités matérielles ou intellectuelles entre les pourvois, de faciliter la
première analyse du dossier (par exemple pour évaluer la complexité), ou encore de
faciliter la compréhension du litige en en cartographiant les éléments clés.
Il s’agit ensuite des cas d’usage relatifs à la recherche et à l’exploitation des bases de
données documentaires qui sont très nombreux et répondent, pour une part, aux besoins
propres de la Cour. Pour une autre part, ces cas d’usage s’inscrivent dans le
développement de sa mission de diffusion de la jurisprudence auprès des juridictions du
fond (dans la continuité des bases de données Jurica et Jurinet accessibles aux magistrats)
et auprès du grand public (dans la continuité de la base de données Judilibre regroupant
l’ensemble des décisions disponibles en open data). Il pourrait s’agir, notamment,
d’améliorer la recherche dans ces bases de données par l’implémentation d’outils d’IA de
génération augmentée de récupération (RAG) ou d’outils conversationnels. Des
fonctionnalités de rapprochements de jurisprudence, et éventuellement d’aide à la
recherche de divergences, ou encore d’analyse automatisée de la jurisprudence, peuvent
également être envisagées.
Il s’agit enfin des cas d’usage relatifs à l’aide à la rédaction. Il peut s’agir de cas d’usage
assez simples, d’uniformisation de la rédaction ou encore de respect des normes de saisie,

comme de cas d’usage plus complexes, tels qu’un outil reposant sur la recherche de
rapprochements avec des affaires similaires précédemment jugées, ou encore un outil
d’aide au traitement de litiges sériels. Il est évident que les outils d’aide à la rédaction
posent d’autant plus de questions éthiques qu’ils sont susceptibles d’avoir un impact sur
la décision.
A cet égard, il convient de noter qu’aucun besoin d’aide à la décision n’a été identifié au
sein de la Cour de cassation. Cela tient, notamment, à la forte spécialisation des magistrats
de la Cour, en ce qui concerne tant les matières qu’ils traitent que la technique de
cassation. Tout autant, le principe même de la mise en œuvre d’outils d’aide à la décision
poserait des questions éthiques et juridiques majeures à la Cour, juridiction de dernier
recours sur l’application et l’interprétation du droit, probablement de manière plus aigüe
encore que pour des usages dans des juridictions du fond.
Le groupe de travail a identifié, par ailleurs, d’autres cas d’usage, comme des applications
de traduction et d’interprétariat, ou encore de transcription de la parole, qu’il n’a pas
approfondis, considérant qu’ils n’étaient pas spécifiques à la Cour de cassation et
relèveraient plus naturellement d’un développement par le ministère de la justice pour
être utilisés par l’ensemble des juridictions et par l’administration.
Le groupe de travail a également souligné que nombre de besoins exprimés relevaient en
réalité plus des applicatifs métiers de traitement de la procédure que d’applications d’IA.

4 Les pistes dégagées par le groupe de travail pour la poursuite
des projets d’IA à la Cour de cassation
Chacun des cas d’usage recensés a été évalué de manière à la fois littérale et chiffrée,
évaluation. Cette évaluation a permis au groupe de travail de dégager des pistes de
développement de l’IA en mettant en relation, d’une part, les efforts requis pour mettre
en œuvre des projets, d’autre part, le retour sur investissement attendu, tels qu’ils peuvent
être évalués à ce jour.
Il apparaît, d’abord, que certains cas d’usage relativement simples et ne posant pas de
difficulté juridique ou éthique sont en mesure d’offrir des gains fonctionnels
importants, sans nécessiter d’investissements lourds. Il s’agit, par exemple, de cas
d’usage transversaux de structuration et d’enrichissement des documents, qui pourraient
bénéficier à de nombreux autres cas d’usage, qu’ils soient relatifs à l’exploitation des
écritures des parties, à l’aide à la recherche et l’exploitation des bases de données
documentaires ou encore à l’aide à la rédaction.
Ensuite, certains cas d’usage, plus complexes quant aux critères d’analyse
juridiques, éthiques ou techniques, nécessitent un investissement plus lourd qui
apparaît pleinement justifié au regard des résultats attendus de manière établie par
la littérature scientifique et l’état de l’art. Il s’agit, notamment, en ce qui concerne
l’exploitation des écritures des parties, des cas d’usage de recherche de connexité
matérielle et intellectuelle entre mémoires ampliatifs, ainsi que des cas d’usage de
détection des précédents et rapprochements de jurisprudence dans l’analyse de ces
mémoires. Il s’agit également des cas d’usage relatifs à l’exploitation des bases de

données documentaires, dont la recherche d’éléments jurisprudentiels utiles aux travaux
de l’observatoire des litiges judiciaires (questions de droit nouvelles, divergences entre
décisions du fond, litiges sériels, questions d’intérêt sociétal).
Enfin, certains projets, en particulier relatifs à l’aide à la rédaction, présenteraient un fort
intérêt, notamment en ce qui concerne le traitement des litiges sériels mais revêtent une
complexité particulière, liée notamment à des enjeux éthiques, juridiques et
techniques majeurs.

5 La mise en exergue de principes directeurs pour développer
une IA judiciaire
Les réflexions menées au sein du groupe de travail ont permis de prendre la mesure des
enjeux du développement de l’IA, au sein de la Cour, comme pour l’ensemble de
l’institution judiciaire.
Bien que la réflexion du groupe de travail ait été centrée sur les cas d’usage pour les
besoins propres de la Cour, plusieurs de ceux dont il a été préconisé le développement
intéressent l’ensemble des juridictions. Ainsi, l’usage des SIA documentaires de
recherche dans les bases de données interne et externe, comme les SIA d’analyse de
données jurisprudentielles massives ont vocation à être accessibles aux magistrats des
juridictions du fond. De même, les cas d’usage d’aide à la rédaction pourraient aboutir à
la création de technologies utilisables ensuite pour l’élaboration d’outils adaptés aux
besoins des juridictions du fond.
Le groupe de travail a été convaincu des potentialités qu’offre d’ores et déjà l’IA,
potentialités qui devraient être décuplées à l’avenir tant les progrès sont rapides.
Le développement de l’IA constitue ainsi une opportunité à saisir, non seulement pour
gagner en efficacité, à l’heure où l’institution est confrontée à une crise de moyens sans
précédent, puisque l’IA est en capacité de réaliser en quelques secondes des tâches
chronophages et sans réelle valeur ajoutée quand elles sont assurées par l’humain, mais
encore pour gagner en qualité. Ce gain de qualité est particulièrement évident, par
exemple, s’il s’agit de repérer, dans une grande masse de données, des questions
nouvelles et/ou sérielles ou de détecter des divergences de jurisprudence. De telles
recherches, qui ne sont pas réalisables raisonnablement sans l’assistance de l’IA,
permettraient notamment aux juridictions de rationaliser et de mieux coordonner le
traitement des contentieux émergents et d’enrichir le débat juridique et le dialogue des
juges.
Cependant, le groupe de travail estime que l’engagement dans la voie de l’IA est
conditionné à la réalisation de prérequis sur les plans de la technique, de l’éthique et
de la gouvernance.
En premier lieu et sur le plan technique, le groupe de travail souligne l’interaction très
forte qui existe entre les projets d’IA et le bénéfice d’un système d’information solide,
fiable, centré sur les besoins des utilisateurs et prenant en considération des objectifs
de bonne structuration et conservation des données utiles. Par ailleurs, la question de
l’hébergement des services et de la puissance de calcul doit répondre à des impératifs de

souveraineté. La maîtrise directe de l’hébergement, soit sur les serveurs de la Cour de
cassation, soit sur des clouds obéissant à des exigences de sécurité et de territorialité pour
s’inscrire dans le droit applicable à l’Union européenne, permet de garantir
l’indépendance des juridictions dans leur fonctionnement, la sécurité des données et la
transparence de leur utilisation.
En deuxième lieu, le groupe de travail entend insister sur la primauté des principes
directeurs éthiques.
En effet, le respect du RGPD et du RIA, pour essentiel qu’il soit, et bien qu’il contribue
à protéger les droits fondamentaux, ne suffit pas à garantir un usage de l’IA vertueux, qui
préserve la plénitude de l’office du juge et ne vienne pas amoindrir ou fragiliser les
équilibres fondamentaux du procès équitable. Le groupe de travail insiste sur la nécessité,
en complément des impératifs de conformité juridique, de prendre ainsi en considération
des principes éthiques relevant de l’impact sur la fonction de juger, de l’impact sur les
droits fondamentaux, comme de la transparence, de l’éthique et de la frugalité des
algorithmes.
A cet égard, le groupe de travail considère que la Charte éthique européenne
d’utilisation de l’intelligence artificielle dans les systèmes judiciaires de la CEPEJ,
adoptée en décembre 2018, demeure un document de référence ayant conservé toute
son actualité malgré les évolutions techniques majeures intervenues depuis. Le groupe de
travail a pris en compte les cinq principes dégagés par la charte de respect des droits
fondamentaux, de non-discrimination, de qualité et sécurité des algorithmes, de
transparence et d’explicabilité ainsi que de maîtrise humaine des décisions. Ce
dernier principe est essentiel pour conserver intact l’office du juge. Sa mise en œuvre
impose de toujours conserver une intervention humaine dans les différentes étapes du
processus décisionnel, depuis l’analyse du dossier jusqu’à la rédaction de la décision, le
recours à l’IA n’intervenant que pour apporter une aide ponctuelle et toujours à la
demande et sous le contrôle du magistrat. Les critères éthiques, qui s’appuient sur les
droits humains comme sur des considérations épistémologiques, déontologiques ou
sociales, constituent, selon le groupe de travail, des principes directeurs ou cardinaux,
qui précédent et priment les autres critères fonctionnels, juridiques, techniques et
économiques. Ils doivent dicter le choix des outils d’IA à retenir, mais aussi accompagner
leur développement et guider les juges dans leur utilisation, ce qui pose la question de la
gouvernance des IA judiciaires.
S’agissant, en troisième lieu, de la gouvernance, le groupe de travail a entendu donner
quelques repères dont la portée dépasse la Cour.
D’abord, il estime que la méthodologie proposée pour évaluer les cas d’usage de l’IA a
vocation non seulement à s’appliquer ex ante, pour éclairer les choix et déterminer les
programmes d’IA à lancer, mais encore devrait être appliquée de manière continue tout
au long du cycle de vie d’un projet, jusqu’à la décision, le cas échéant, de l’abandonner.
Afin de mettre en œuvre cette méthode d’évaluation « de bout en bout », le groupe de
travail a proposé l’instauration d’un comité de suivi du développement des SIA à la
Cour, en charge de cette évaluation, composé notamment de magistrats et de scientifiques
du laboratoire d’innovation du SDER, ainsi que des autres services de la Cour.

Ensuite, l’effectivité de la mise en œuvre des usages éthiques de l’IA est suspendue à la
nécessité pour les utilisateurs, magistrats, fonctionnaires et membres du greffe, d’une
acculturation aux enjeux de l’IA. Cette acculturation passe nécessairement par une
démarche de formation des professionnels. De même, elle suppose d’élaborer un guide
des bonnes pratiques, un référentiel interne ou une « charte éthique », à l’instar de
celles mises en place par de nombreuses juridictions étrangères.
Enfin, il conviendrait que l’autorité de surveillance compétente pour les juridictions, qui
sera prochainement désignée pour l’application du règlement IA, joue pleinement son
rôle. En complément, la question de la création, à l’échelle de l’institution, d’un comité
consultatif d’éthique pour les SIA judiciaires se posera, comme celle de la place que devra
y tenir la Cour de cassation. A cet égard, le groupe de travail souligne l’importance de
garantir l’indépendance de ce comité, dans la mesure où il serait notamment consulté sur
l’impact sur les droits humains des SIA utilisés par les magistrats dans le cadre de leur
activité juridictionnelle.
Pour conclure, ni technophile ni technophobe, le groupe de travail a identifié plusieurs
grands axes de développement de l’IA au sein de la Cour, pour son usage propre ou au
bénéfice de l’ensemble des magistrats, voire de la communauté des juristes, de manière
réaliste et prudente, dans le souci d’utiliser l’IA au mieux de ses potentialités, tout en la
laissant à sa juste place, afin de préserver la plénitude de l’office du juge dans un Etat de
droit et de garantir la confiance et la maîtrise humaine.
A l’avenir, le rôle de la Cour dans le développement des SIA judiciaires, si les moyens
lui en sont donnés, pourrait s’avérer majeur, compte tenu de l’expertise technique qu’elle
a acquise et de ses missions propres, tenant à l’interprétation et l’harmonisation du droit
comme à la diffusion de la jurisprudence de l’ensemble des juridictions.

PRÉPARER LA COUR DE
CASSATION DE DEMAIN –
COUR DE CASSATION ET
INTELLIGENCE ARTIFICIELLE

SOMMAIRE

SYNTHESE ...................................................................................................................................... 1

SOMMAIRE ................................................................................................................................. 10

PRÉSENTATION DU GROUPE DE TRAVAIL .................................................................................. 14

LETTRE DE MISSION....................................................................................................................... 14
COMPOSITION DU GROUPE DE TRAVAIL .......................................................................................... 15
Présidente du groupe de travail ......................................................................................... 15
Rapporteurs ........................................................................................................................... 15
Représentants de la première présidence ........................................................................ 15
Représentants du parquet général près la Cour de cassation ....................................... 15
Représentants des chambres de la Cour de cassation ................................................... 15
Représentants du greffe....................................................................................................... 15
Laboratoire d’innovation du SDER ...................................................................................... 16
METHODOLOGIE RETENUE PAR LE GROUPE DE TRAVAIL ...................................................................... 16

INTRODUCTION .......................................................................................................................... 18

LES EVOLUTIONS HISTORIQUES DE L’INTELLIGENCE ARTIFICIELLE ........................................................... 18
DEFINITION DE L’IA RETENUE PAR LE GROUPE DE TRAVAIL .................................................................. 20
CHOIX DES CAS D’USAGE ETUDIES : LE DEVELOPPEMENT D’OUTILS INTERNES POUR LES BESOINS DE LA COUR
DE CASSATION ............................................................................................................................ 20

PRINCIPES DIRECTEURS DE LA MISE EN ŒUVRE DE SIA A LA COUR DE CASSATION ................................. 23

PARTIE 1 CONTEXTE DE LA MISE EN ŒUVRE DE L’IA POUR LES BESOINS DE L’ACTIVITÉ
JUDICIAIRE ................................................................................................................................. 26

CHAPITRE 1 – PRESENTATION DE L’IA A LA COUR DE CASSATION ...................................................... 27
Section 1 – Mise en place en 2019 d’un outil de pseudonymisation des décisions
de justice ........................................................................................................................... 28
Section 2 – Mise en place en 2020 d’un outil d’orientation automatique des
mémoires ampliatifs : une IA frugale s’appuyant sur des données de qualité ........ 29
Section 3 – Le projet « Divergences » ............................................................................ 30
Section 4 – Une expertise reconnue aux niveaux national et international ............. 31
CHAPITRE 2 – PRESENTATION D’OUTILS ET DE PROJETS JUDICIAIRES BASES SUR L’IA AU NIVEAU NATIONAL OU
INTERNATIONAL........................................................................................................................... 33

Section 1 – Au niveau national ....................................................................................... 33
Section 2 – Au niveau international ............................................................................... 35
§ 1 – Gestion du flux juridictionnel............................................................................................ 35
§ 2 – Retranscription et interprétariat ...................................................................................... 36
§ 3 – Accès à la justice et information du justiciable ............................................................. 37
§ 4 – Analyse de dossiers et enrichissement des données de procédure ........................... 37

§ 5 – Aide à la rédaction des décisions .................................................................................. 37
§ 6– Rédaction de chartes éthiques et d’encadrement des usages de l’IA ...................... 38

PARTIE 2 PRESENTATION DES CRITERES D’EXAMEN ................................................................. 42

CHAPITRE 1 – PRESENTATION DES CRITERES D’EVALUATION FONCTIONNELS, ETHIQUES ET JURIDIQUES....... 43
Section 1 – Critères éthiques ........................................................................................... 43
§ 1 – Conciliation du système d’IA étudié avec les droits fondamentaux .......................... 43
§ 2 – Développement durable : frugalité des systèmes d’intelligence artificielle .............. 45
Section 2 – Critères juridiques ......................................................................................... 47
§ 1 – Mise en conformité des SIA à la règlementation IA ...................................................... 47
§ 2 – Mise en conformité avec la règlementation sur les données personnelles ............... 50
Section 3 – Critères fonctionnels .................................................................................... 52
§ 1 – Gain de qualité ................................................................................................................. 52
§ 2 – Gain d’efficacité .............................................................................................................. 53
CHAPITRE 2 – PRESENTATION DES CRITERES D’EVALUATION TECHNIQUES ET ECONOMIQUES .................... 54
Section 1 – Critères techniques ...................................................................................... 55
§ 1 – Disponibilité de la donnée ............................................................................................... 55
§ 2 – Preuve de faisabilité ......................................................................................................... 57
Section 2 – Critères économiques ................................................................................. 58
§ 1 – Temps de ressources en science de la donnée ............................................................ 58
§ 2 – Temps de ressources métiers ........................................................................................... 59
§ 3 – Autres ressources de développement ........................................................................... 60
§ 4 – Puissance et temps de calcul pour l’entraînement des modèles ............................... 62
§ 5 – Coût d’exploitation .......................................................................................................... 63

PARTIE 3 PRÉSENTATION ET EVALUATION DES CAS D’USAGE IDENTIFIÉS ............................... 65

CHAPITRE 1 – CAS D’USAGE TRANSVERSAUX : STRUCTURATION ET ENRICHISSEMENT DES DOCUMENTS...... 66
CHAPITRE 2- L’EXPLOITATION DES ECRITURES DES PARTIES ................................................................. 68
Section 1 – Traitement des pourvois par le SDER .......................................................... 68
§ 1 – Orientation des mémoires ampliatifs .............................................................................. 68
§ 2 – Pré-signalement automatique des pourvois .................................................................. 70
Section 2 - Détection de connexité matérielle et intellectuelle ................................ 71
§ 1 – Connexité matérielle ........................................................................................................ 71
§ 2 – Connexité intellectuelle ................................................................................................... 72
Section 3 – Première analyse du dossier par les chambres ....................................... 73
§ 1 – Détection des critères de complexité ............................................................................ 73
§ 2 – Estimation du temps de traitement ................................................................................. 74
§ 3 – Détection des précédents et rapprochements de jurisprudence au sein des
décisions rendues par la Cour de cassation .......................................................................... 75
Section 4 - Cartographie du litige .................................................................................. 76
CHAPITRE 3 – AIDE A LA RECHERCHE ET EXPLOITATION DES BASES DE DONNEES DOCUMENTAIRES ........... 78
Section 1 – Exploitation de bases de données pour un usage interne ..................... 78
§ 1 – Création d’un moteur de recherche sémantique ......................................................... 80
§ 2 – RAG (Retrieval Augmented Generation) ....................................................................... 81
§ 3 – Outil conversationnel ....................................................................................................... 81
Section 2 Exploitation des bases de données pour un usage public ........................ 83
§ 1 – Création d’un moteur de recherche sémantique ......................................................... 84
§ 2 – RAG .................................................................................................................................... 84
§ 3 – Outil conversationnel ....................................................................................................... 85

Section 3 Exploitation des travaux parlementaires ..................................................... 85
Section 4 – Veilles automatiques ................................................................................... 87
§ 1 – Veille automatique européenne s’appuyant sur la jurisprudence de la Cour
européenne des droits de l’Homme (CEDH) et la Cour de justice de l’Union Européenne
(CJUE).......................................................................................................................................... 87
§ 2 – Veille doctrinale avec synthèses et chaînage de la jurisprudence de la Cour ........ 88
§ 3 – Veille médiatique.............................................................................................................. 89
Section 5 – Identification des rapprochements ou divergences de jurisprudence 90
§ 1 – Rapprochements jurisprudentiels ou divergences en droit interne et européen ...... 91
§ 2 – Identification de rapprochements ou divergences de jurisprudence entre les
juridictions du fond .................................................................................................................... 91
§ 3 – Identification de rapprochements ou de divergences entre les décisions des
juridictions du fond et la jurisprudence de la Cour de cassation ........................................ 92
§ 4 – Identification de rapprochements ou divergences de jurisprudence au sein de la
Cour de cassation ..................................................................................................................... 93
Section 6 – Analyse de la jurisprudence du fond afin de déterminer des tendances
et positions dominantes sur des questions précises .................................................... 93
§ 1 – Tendances et positions dominantes au sein des juridictions du fond dans les
contentieux chiffrés ................................................................................................................... 93
§ 2 – Identification de questions nouvelles ou de litiges sériels – soutien aux missions de
l’observatoire des litiges judiciaires ......................................................................................... 95
§ 3 – Outil général d’analyse de la jurisprudence du fond, notamment massive .............. 97
CHAPITRE 4 - AIDE A LA REDACTION ............................................................................................. 99
Section 1 – Aide à la rédaction des rapports, avis et décisions ................................ 99
Section 2 – Outil d’aide à la rédaction pour les litiges sériels .................................. 100
Section 3 – Uniformisation et vérification de la rédaction (formulaires et guides de
rédaction, normes de saisie, orthographe, syntaxe, qualité de la langue,
complétude) ................................................................................................................... 101
§ 1 – Intégration des formulaires et guides de rédaction .................................................... 101
§ 2 – Vérification automatique des normes de saisie .......................................................... 103
§ 3 - Harmonisation des styles rédactionnels ....................................................................... 104
§ 4 – Vérification des oublis de moyens, de la cohérence des textes visés et des moyens
................................................................................................................................................... 105
Section 4 – Génération automatique de résumés ..................................................... 105
§ 1 – Proposition de résumés automatiques pour la rédaction des travaux préparatoires et
mise en valeur des faits, de la procédure, des moyens, de l’article 700 du code de
procédure civile et des avis ................................................................................................... 106
§ 2 – Publication : proposition de résumé ou de sommaires pour publication au Bulletin ou
à la Lettre de chambre, résumés de vulgarisation en vue d’une diffusion pour le grand
public ........................................................................................................................................ 107
Section 5 - Amélioration du titrage .............................................................................. 108
CHAPITRE 5 – CAS D’USAGE DU GREFFE ....................................................................................... 110
Section 1 – Aide à la rédaction d’ordonnances de désistement ............................ 110
Section 2 – Aide à l’établissement par le greffe des certificats de non-pourvoi ... 111

CONCLUSION ........................................................................................................................... 113

ANNEXES .................................................................................................................................. 117

ANNEXE 1 : LES LARGES MODELES DE LANGAGE : UNE REVOLUTION DANS L’INTELLIGENCE
ARTIFICIELLE .............................................................................................................................. 117

I.          COMPRENDRE LES MODELES DE LANGAGE .......................................................................... 117
II.         LES ACTEURS MAJEURS ET LEURS INNOVATIONS .................................................................... 117
III.        IMPLICATIONS POUR LA PRATIQUE JURIDIQUE ....................................................................... 118
IV.         APPLICATION AUX CAS D’USAGE DE LA COUR ..................................................................... 119
V.          PANORAMA DES PRINCIPAUX MODELES DE LANGAGE .......................................................... 120
A.      Les Modèles Commerciaux Propriétaires ........................................................... 120
B.      Les Modèles Open Source de Nouvelle Génération ........................................ 120
C.      Les modèles spécialisés en langues européennes et en français .................. 122

ANNEXE 2 : ETUDES DU SERVICE DES RELATIONS INTERNATIONALES................................... 125

ANNEXE 3 : LISTE DES AUDITIONS ........................................................................................... 146

CONSEIL D’ÉTAT ................................................................................................................... 146
CONSEIL CONSTITUTIONNEL ............................................................................................... 146
ÉCOLE NATIONALE DE LA MAGISTRATURE ........................................................................ 146
JURIDICTIONS DE L’ORDRE JUDICIAIRE.............................................................................. 146
LEGALTECH ET EDITEURS JURIDIQUES ................................................................................. 147
MINISTERE DE LA JUSTICE .................................................................................................... 147
ORDRE DES AVOCATS AU CONSEIL D’ETAT ET A LA COUR DE CASSATION ................... 148
PRESIDENCE DE LA REPUBLIQUE ......................................................................................... 148
THINK TANK........................................................................................................................... 148
UNIVERSITAIRES .................................................................................................................... 148

ANNEXE 4 : GLOSSAIRE ........................................................................................................... 149

PRÉSENTATION DU GROUPE DE TRAVAIL
Lettre de mission

Composition du groupe de travail
Présidente du groupe de travail

-   Mme Sandrine Zientara, présidente de chambre, directrice du service de
documentation, des études et du rapport de la Cour de cassation (SDER).

Rapporteurs

-   M. Edouard Rottier, conseiller référendaire, adjoint à la directrice du SDER,
chef du pôle du numérique et de la diffusion de la jurisprudence.
-   M. Matthieu Allain, auditeur, chef du bureau du droit du numérique et de la
protection des données.

Avec l’assistance de Mme Emma Palombi, Mme Maïlys Prats, M. Marcus
Woodcock, assistants de justice, et de Mme Inès Haber, M. Giacomo Modolo
et M. Galaad Tuzio, stagiaires.

Représentants de la première présidence

-   M. Edouard de Leiris, conseiller, chargé de mission du premier président.
-   Mme Clémence Bourillon, auditrice, cheffe du service des relations
internationales.

Représentants du parquet général près la Cour de cassation

-   Mme Sonya Djemni-Wagner, avocate générale à la chambre criminelle,
chargée de mission relations internationales et institutionnelles, recherche et
universités et environnement numérique.
-   M. Hugues Adida-Canac, avocat général, 2ème chambre civile.
-   M. Samuel Aparisi, avocat général référendaire, 1ère chambre civile.

Représentants des chambres de la Cour de cassation

-   Mme Charlotte de Cabarrus, conseillère référendaire, 1ère chambre civile.
-   M. Pascal Montfort, conseiller référendaire, 2ème chambre civile.
-   M. Axel-Nicolas Choquet, conseiller référendaire, 3ème chambre civile.
-   Mme Laure Comte, conseillère référendaire, chambre commerciale.
-   Mme Marie-Pierre Lanoue, conseillère référendaire, chambre sociale.
-   M. Olivier Violeau, conseiller référendaire, chambre criminelle.

Représentants du greffe

-   Mme Caroline Savier, directrice de greffe de la Cour de cassation.

-   Mme Fouzia Adeli, cheffe de service du greffe des chambres civiles.

Laboratoire d’innovation du SDER

-   M. Amaury Fouret, data scientist.
-   M. Paul Déchorgnat, data engineer.

Méthodologie retenue par le groupe de travail

La composition du groupe de travail traduit l’ambition d’une réflexion pluridisciplinaire
et transversale sur les usages de l’intelligence artificielle à la Cour de cassation en
s’appuyant sur l’expérience du SDER en matière d’intelligence artificielle et en
réunissant des représentants de la première présidence, du parquet général, des chambres
et du greffe de la Cour de cassation.

Le groupe de travail a visé à donner une portée particulièrement concrète à ses travaux en
se fixant pour objectif principal de dresser un inventaire le plus exhaustif possible, selon
l’état de l’art actuel, des cas d’usage pouvant présenter un intérêt pour la Cour de
cassation. Ces cas d’usage ont été évalués suivant des critères fonctionnels, éthiques,
juridiques, techniques et économiques. Cette évaluation permettra de mesurer l’intérêt de
leur développement et de leur mise en œuvre.

Les membres du groupe de travail, pour éclairer leur réflexion, ont échangé dès le début
de leurs travaux sur les caractéristiques techniques de l’intelligence artificielle, à partir de
présentations effectuées par les data scientists du laboratoire d’innovation du SDER.

Les différents membres de la mission ont ensuite pu faire remonter au groupe de travail
une liste de cas d’usage identifiés par les chambres ou services auxquels ils étaient
rattachés. Ces cas d’usage ont été portés à la discussion des membres de la mission.

Le groupe de travail a également souhaité nourrir ses réflexions d’un large spectre
d’auditions. Il a entendu, parfois en groupe restreint, une vingtaine de personnes,
représentants du ministère de la justice, de l’Ecole nationale de la magistrature (ENM),
des professions judiciaires, de la Commission européenne pour l’efficacité de la justice
(CEPEJ) ainsi que des experts en matière d’IA dans le champ de la justice, scientifiques
ou juristes, universitaires, éditeurs juridiques et issus des legaltechs. Il a aussi échangé,
avec les autres hautes cours nationales (Conseil constitutionnel et Conseil d’Etat) et avec
la cour d’appel de Paris.

Le groupe de travail a, en outre, pu bénéficier de l’expertise du service des relations
internationales de la Cour, qui a réalisé une étude sur les usages de l’IA dans les
juridictions étrangères, en particulier les cours suprêmes.

L’ensemble de ces auditions et travaux a notamment permis aux membres du groupe
d’avoir une vision nationale et internationale de l’état de l’art et des possibilités offertes
par les différentes technologies d’IA en matière de justice, tant par les acteurs publics que

les acteurs privés. Elles ont également permis d’affiner la liste des cas d’usage et les
critères retenus pour leur examen.

INTRODUCTION

Les évolutions historiques de l’intelligence artificielle

L’intelligence artificielle (IA), en tant que domaine scientifique, regroupe l’ensemble des
sciences, théories et techniques ayant pour but la conception et le développement de
machines capables de reproduire les capacités cognitives d’un être humain.

Le terme « intelligence artificielle » a été introduit en 1956 lors de la conférence de
Dartmouth, considérée comme l’acte fondateur de ce domaine. Les premières recherches
se sont concentrées sur l’IA symbolique, une approche qui vise à reproduire le
raisonnement humain en manipulant des symboles et en appliquant des règles logiques
prédéfinies. Cette méthode a notamment donné lieu à la création de systèmes experts
capables de résoudre des problèmes spécifiques en suivant des ensembles de règles
établies par des experts métier notamment via des arbres de décision. Les limites de cette
approche sont cependant apparues rapidement, dès les années 1960, les systèmes
d’intelligence artificielle (SIA) n’étant pas en capacité de s’adapter à des situations
imprévues ou de faire face à des tâches nécessitant une phase d’apprentissage à partir de
données.

La révolution numérique des années 1990, la puissance de calcul et les masses de données
qui s’y associent ont favorisé l’émergence d’une nouvelle approche fondée sur
l’apprentissage automatique et posent les prémices des SIA modernes. Cette approche,
qui n’est plus fondée sur la définition de règles par l’humain mais sur l’apprentissage
automatique par la machine à partir d’un ensemble de données, s’est particulièrement
développée dans les années 2010 avec la disponibilité plus large de données en masse et
de la puissance de calcul nécessaire.

Ces deux approches, par règles et par apprentissage, ne sont pas exclusives, et des
systèmes dits hybrides offrent notamment aux systèmes experts un second souffle au
contact de l’apprentissage automatique. Il s’agit, en combinant les technologies, de
proposer des applications performantes exploitant le meilleur des deux mondes.

Dans le paysage contemporain de l’IA, on distingue ainsi plusieurs catégories de systèmes
aux caractéristiques et applications distinctes.

L’IA générative, qui relève de l’apprentissage automatique et dont le déploiement massif
au cours des années 2020 constitue la dernière révolution de l’usage de l’IA, se démarque
par sa capacité à créer de nouveaux contenus, qu’il s’agisse de textes ou d’images. Cette
technologie s’appuie sur des modèles sophistiqués, tels que les grands modèles de langue
(LLM) entraînés sur d’immenses corpus de données. Ces systèmes fonctionnent selon
une approche statistique : ils ne comprennent pas intrinsèquement le sens des
informations traitées, mais déterminent les séquences les plus probables en réponse aux
requêtes des utilisateurs, appelées « prompts ». A la différence des systèmes experts, le

risque d’inexactitudes, de réponses erronées, ou « hallucinations » dans le langage
courant, est donc nécessairement accru.

L’IA classificatoire ou prédictive représente un autre pan majeur du domaine.
S’appuyant également sur l’apprentissage automatique, ces systèmes se spécialisent dans
la catégorisation d’entités, de faits ou d’événements selon des typologies prédéfinies.
Leur capacité à « prédire » repose sur l’analyse statistique des données historiques pour
déterminer les probabilités d’occurrence d’événements futurs, ouvrant ainsi de
nombreuses perspectives d’application dans des domaines variés.

Le développement et le déploiement de ces systèmes d’IA nécessitent des ressources
computationnelles significatives. Les modèles les plus sophistiqués requièrent des
infrastructures spécialisées, équipées de processeurs adaptés tels que les GPU (unités de
traitement graphique), capables de traiter en parallèle d’importants volumes de calculs.
Néanmoins, il existe aujourd’hui une grande variété de modèles plus légers ou
« frugaux », accessibles sur des infrastructures plus modestes, démocratisant ainsi l’usage
de ces technologies.

Il convient de noter que les systèmes d’IA par apprentissage automatique se distinguent
fondamentalement des algorithmes déterministes traditionnels de l’IA symbolique. Alors
que ces derniers produisent invariablement le même résultat pour une entrée donnée,
suivant un cheminement prédéfini et parfaitement reproductible, les systèmes d’IA
modernes intègrent une dimension probabiliste et adaptative qui leur confère à la fois leur
puissance et leur spécificité. Cette caractéristique, si elle ouvre de nouvelles possibilités,
implique également une attention particulière dans leur mise en œuvre et leur utilisation.

Il est essentiel de distinguer deux phases fondamentales dans le cycle de vie des
systèmes d’intelligence artificielle par apprentissage : la phase d’apprentissage et la
phase d’inférence. La phase d’apprentissage peut elle-même se décomposer en deux
approches distinctes, à savoir l’entraînement initial (ou « from scratch »), extrêmement
gourmand en ressources, et l’affinement (ou « fine-tuning »), qui consiste à adapter un
modèle pré-entraîné à des données spécifiques. Si l’entraînement initial des grands
modèles requiert des infrastructures massives mobilisant des milliers de GPU sur
plusieurs semaines ou mois, l’affinement peut être réalisé avec des ressources plus
modestes, accessibles à des institutions comme la Cour de cassation disposant de GPU
dédiés. Cette approche par affinement permet d’adapter précisément des modèles
existants aux spécificités du langage juridique et aux particularités des données judiciaires
françaises, sans nécessiter les investissements colossaux de l’entraînement initial. La
phase d’inférence, qui correspond à l’utilisation du modèle une fois affiné pour produire
des réponses ou des prédictions, nécessite encore moins de ressources. Cette distinction
est déterminante dans l’appropriation de ces technologies par les institutions judiciaires :
en privilégiant l’affinement de modèles pré-entraînés, il devient possible de développer
des solutions d’IA adaptées aux besoins spécifiques de la justice, tout en maintenant une
maîtrise des coûts et des ressources computationnelles.

Définition de l’IA retenue par le groupe de travail

Le groupe de travail retient pour ses travaux la notion d’intelligence artificielle dans son
acception la plus large, englobant l’ensemble des technologies exposées ci-dessus. Cette
approche holistique vise à appréhender de manière exhaustive les enjeux, les opportunités
et les défis que présente l’intégration de ces systèmes dans nos environnements
professionnels et sociétaux, sans se limiter aux enjeux spécifiques des évolutions les plus
récentes de l’IA, telles que les perspectives ouvertes par l’usage de l’IA générative.

Dès les premiers échanges, il est toutefois apparu au groupe de travail la nécessité de bien
distinguer ce qui relève de l’IA et ce qui relève de projets informatiques classiques ou
d’outils bureautiques, dont certaines fonctionnalités peuvent également reposer sur des
règles déterministes simples. Ainsi, le groupe de travail a constaté que plusieurs besoins
remontés initialement auprès de ses membres relevaient non pas d’usage de l’IA, mais
plutôt d’améliorations des outils informatiques et bureautiques mis à disposition.

La définition de l’IA retenue par le groupe de travail est à rapprocher de celle adoptée par
le règlement européen sur l’intelligence artificielle du 12 juillet 2024 (règlement IA)1.

L’article 3 de ce règlement définit le système d’intelligence artificielle (SIA) comme «
un système automatisé qui est conçu pour fonctionner à différents niveaux d’autonomie
et peut faire preuve d’une capacité d’adaptation après son déploiement, et qui, pour des
objectifs explicites ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de
générer des sorties telles que des prédictions, du contenu, des recommandations ou des
décisions qui peuvent influencer les environnements physiques ou virtuels ».

Les contours de la notion de SIA au sens du règlement IA sont précisés par le considérant
12 du règlement et par des lignes directrices de la Commission européenne sur la
définition des systèmes d’IA2. Ils visent à couvrir un spectre large d’utilisations de l’IA,
tout en excluant des systèmes fondés sur une programmation informatique basique ne
présentant aucune autonomie dans leur fonctionnement.

Choix des cas d’usage étudiés : le développement
d’outils internes pour les besoins de la Cour de
cassation
Le groupe de travail a pu observer avec grand intérêt, au travers notamment de
démonstrations et d’auditions, les développements récents des outils d’IA existant sur le

1
Règlement (UE) 2024/1689 du Parlement européen et du Conseil du 13 juin 2024 établissant des règles
harmonisées concernant l’intelligence artificielle
2
Lignes directrices de la Commission sur la définition des systèmes d’IA établie par le règlement IA,
approuvées par la Commission le 6 février 2025 mais non encore formellement adoptées au 28 février 2025

marché, qu’il s’agisse d’outils d’IA généraliste ou d’outils offerts aux juristes par les
acteurs privés de l’édition juridique et de la legaltech.

Il est apparu toutefois au groupe de travail qu’il ne lui appartenait pas de se prononcer sur
les mérites comparés de ces différents services. D’une part, une telle comparaison
supposerait de mettre en œuvre un processus de test approfondi de ces produits par des
juristes de la Cour et sur une durée de quelques jours, ce que la mission n’a pas été en
mesure de faire. D’autre part, ces produits se développent et évoluent très rapidement et
sont, en ce qui concerne les services offerts aux juristes, le plus souvent adossés à des
fonds documentaires et éditoriaux propres qu’ils viennent valoriser, ou sont fondés sur
une approche originale visant à répondre aux besoins des juristes et en particulier des
avocats3.

Le groupe de travail note toutefois que la Cour de cassation, en tant que juridiction
suprême de l’ordre judiciaire, devrait en principe pouvoir souscrire à tous les
abonnements des éditeurs afin de bénéficier d’outils d’IA utiles à l’exploitation des fonds
doctrinaux de référence et d’avoir un accès à une documentation exhaustive, qui ne soit
pas inférieure à celle dont disposent certains cabinets d’avocats.

Par ailleurs, le groupe de travail relève que l’utilisation des outils offerts sur le marché
doit s’analyser différemment, selon que cette utilisation implique ou non la transmission
d’informations couvertes par le secret professionnel ou la protection des données
personnelles. Dans cette dernière hypothèse, une analyse approfondie serait nécessaire
afin de s’assurer que le traitement de ces données réponde aux exigences de sécurité et de
conformité juridique, ce qui pourrait nécessiter une mise en œuvre de ces services sur des
serveurs contrôlés par l’autorité judiciaire. En l’absence d’une telle analyse, il est
nécessaire d’exclure toute transmission d’informations, quelles qu’elles soient, provenant
de pièces de procédure.

Il apparaît également que ces services, s’ils peuvent répondre à de larges spectres de
besoins, ne sauraient couvrir tous ceux qui sont spécifiques à l’institution judiciaire. Dans
ce contexte, le groupe de travail a concentré ses travaux sur les SIA qui pourraient être
développés par la Cour de cassation, seule ou avec des partenaires, afin de répondre à des
besoins spécifiques à la Cour de cassation ou communs aux partenaires.

La Cour de cassation a l’avantage, à cet égard, de disposer d’une équipe interne de data
science et d’une expérience réussie en matière de développement interne de projets d’IA.

Elle bénéficie en outre d’une direction des systèmes d’information, qui est un atout
majeur, seul à même de permettre d’intégrer de façon coordonnée et harmonieuse des
SIA dans le système d’information juridictionnel de la Cour.

3
Me Kami Haeri, président de la commission « Impact de l’intelligence artificielle sur les professions du
Droit » du club des juristes, a ainsi pu témoigner lors de son audition de l’engagement croissant des cabinets
d’avocats avec les outils d'IA pour effectuer principalement des tâches mécaniques telles que le
référencement l’analyse forensique ou la traduction.

Il ressort notamment de cette expérience que le développement interne d’outils offre des
facilités d’agilité dans la gestion des projets, d’intercompréhension des profils techniques
et métier, et des coûts bien moins importants que le recours à des prestataires.Cette
approche simplifie également la maîtrise de l’hébergement des SIA, sur des serveurs
propres de la Cour de cassation ou un cloud sécurisé.

Les besoins spécifiques de la Cour de cassation ressortissent à l’ensemble de ses missions,
qu’elles relèvent de sa place institutionnelle au sommet des juridictions de l’ordre
judiciaire, de l’activité juridictionnelle des chambres et du parquet général ou encore de
son rôle de diffusion et de valorisation de la jurisprudence, notamment dans le cadre du
projet d’open data des décisions de justice.

Le groupe de travail s’est concentré sur les outils de traitement automatisé du langage
naturel (TAL) qui correspondent à ses besoins spécifiques. Le groupe de travail a ainsi
exclu de son champ d’étude des SIA pouvant présenter un grand intérêt pour l’ensemble
des juridictions et dont la mise à disposition paraîtrait plutôt relever du ministère de la
justice, tels que des outils de transcription (outils dits « speech-to-text ») ou des outils de
traduction et d’interprétariat. Le groupe de travail relève, à cet égard, que le ministère de
la justice a d’ores et déjà identifié de tels besoins et entend y répondre.

Sur cette base, le groupe de travail a identifié trois grandes familles de cas d’usage, portant
sur l’exploitation des écritures des parties, l’aide à la recherche et à la documentation
ainsi que l’aide à la rédaction. Parallèlement à ces familles de cas d’usage, le groupe de
travail a identifié des cas d’usage transversaux pouvant bénéficier à de nombreux projets,
et un cas d’usage spécifique aux missions du greffe (voir infra, partie 3, présentation et
évaluation des cas d’usage identifiés).

Le groupe de travail a exclu d’analyser de manière approfondie des cas d’usage qui
relèveraient de l’aide à la décision, en l’absence de besoin identifié par les magistrats des
chambres. Il est apparu que les magistrats de la Cour de cassation, experts dans les
matières qu’ils traitent et dans la technique de cassation, ne sont pas en recherche d’aide
à la prise de décision.

Principes directeurs de la mise en œuvre de SIA à la
Cour de cassation

Le groupe de travail a identifié des critères, éthiques, juridiques, fonctionnels, techniques
et économiques, qui sont présentés dans la deuxième partie du rapport et à l’aune desquels
il a examiné chacun des cas d’usage retenus aux termes de l’expression des besoins.

Certains de ces critères non seulement ont été utilisés par le groupe comme outils
d’évaluation des cas d’usage, mais encore constituent des prérequis indispensables au
développement des SIA.

Ainsi, le choix de développer des cas d’usage suppose d’identifier clairement des gains
fonctionnels, qu’ils relèvent d’un gain de qualité ou d’un gain d’efficacité dans les
missions de la Cour de cassation. L’intérêt de l’utilisation de l’IA pour atteindre ces gains
fonctionnels doit en outre être apprécié à l’aune des autres moyens éventuellement
susceptibles d’être mobilisés pour atteindre les mêmes objectifs.

En outre, il importe de souligner la nécessité, pour les membres de la Cour de cassation,
de bénéficier d’outils numériques adaptés à leurs besoins, alors que l’application Nomos
et le logiciel d’éditique qui lui est associé (Corel Wordperfect) sont anciens et qu’un
projet de refonte (Nomos 2) est actuellement en cours de mise en œuvre par la Cour de
cassation.

Le groupe de travail constate la nécessité d’une bonne articulation entre les outils
informatiques, bureautiques et les systèmes d’intelligence artificielle, dans la mesure où
une informatique et une gestion des données de qualité sont essentielles au succès de
projets d’intelligence artificielle, qui ont généralement vocation à se nourrir des bases de
données existantes et à s’intégrer aux applications informatiques métier (ou, si une
intégration est impossible ou difficile à mettre en œuvre, à être implantées de manière
complémentaire dans les systèmes informatiques). Il apparaît ainsi essentiel que les
projets informatiques ou les choix applicatifs effectués prennent en considération les
opportunités ou limitations qu’ils pourraient apporter à des projets d’intelligence
artificielle.

De même, le développement et la mise en œuvre de cas d’usage de l’IA doit répondre à
des principes directeurs juridiques. En particulier, il conviendra de s’assurer que les cas
d’usage peuvent répondre aux exigences du règlement IA et du RGPD4 et d’évaluer la
charge induite par la nécessité de conformité à ces instruments. Toutefois, les SIA
judiciaires dont relèveraient les cas d’usage retenus par le groupe de travail demeurent
autorisés et leur éventuelle classification au sein des SIA à haut risque impliquerait alors

4
Règlement (UE) 2016/679 du Parlement européen et du Conseil du 27 avril 2016 relatif à la protection
des personnes physiques à l'égard du traitement des données à caractère personnel et à la libre circulation
de ces données, et abrogeant la directive 95/46/CE (règlement général sur la protection des données)

simplement certaines exigences notamment de contrôle, de fiabilité, de transparence ou
de sécurité (voir infra, partie 2, chapitre 1, section 2).

Le respect de ce cadre juridique, pour essentiel qu’il soit, et bien qu’il contribue à protéger
les droits fondamentaux, ne suffit donc pas à garantir un usage de l’IA vertueux, qui
préserve la plénitude de l’office du juge et ne vienne pas amoindrir ou fragiliser les
équilibres fondamentaux du procès équitable. Le groupe de travail insiste sur la nécessité,
en complément des impératifs de conformité juridique, de prendre ainsi en considération
des principes éthiques relevant de l’impact sur la fonction de juger, de l’impact sur les
droits fondamentaux, comme de la transparence, de l’éthique et de la frugalité des
algorithmes.

A cet égard, le groupe de travail considère que la Charte éthique européenne d’utilisation
de l’intelligence artificielle dans les systèmes judiciaires, adoptée en décembre 2018,
demeure un document de référence ayant conservé toute son actualité malgré les
évolutions techniques majeures intervenues depuis.

D’une manière générale, le groupe de travail estime que le développement de l’usage de
l’IA doit s’accompagner d’une réflexion critique constante sur ses limites et ses risques,
spécialement au sein d’une cour suprême. En effet, dans l’exercice de son office normatif,
la Cour de cassation ne peut aborder le raisonnement juridique comme un pur syllogisme,
un calcul objectif et prévisible. Elle est souvent amenée, dans un esprit d’ouverture, à
développer des approches interdisciplinaires, conséquentialistes et contextuelles pour
prendre en compte les évolutions notamment sociales, sociétales, économiques,
environnementales ou technologiques. Le risque d’appauvrissement du raisonnement
juridique, comme celui de voir se figer la jurisprudence, les solutions produites par l’IA
reposant, par hypothèse, sur l’analyse des décisions déjà rendues, doit être précisément
mesuré. De même, des analyses épistémologiques et éthiques sur l’identification des
tâches qui, par nature, ne devraient et ne pourraient pas être modélisables par une IA,
comme par exemple la mise en balance des valeurs, mériteraient d’être engagées.
Le groupe de travail relève aussi que la question, technique, de l’hébergement des services
et de la puissance de calcul, répond directement à des impératifs juridiques et éthiques et
notamment de souveraineté. La maîtrise directe de l’hébergement, soit sur les serveurs de
la Cour de cassation, sur des clouds répondant à des exigences de sécurité et de
territorialité pour s’inscrire dans le droit applicable à l’Union européenne, permet de
garantir l’indépendance des juridictions dans leur fonctionnement, la sécurité des données
et la transparence de leur utilisation.
Par ailleurs, les objectifs poursuivis par ces prérequis et l’effectivité de leur mise en œuvre
est suspendue à la nécessité pour les utilisateurs, magistrats, fonctionnaires et membres
du greffe d’une acculturation aux enjeux de l’IA éthiques, techniques, juridiques,
épistémologiques et anthropologiques. Cette acculturation passe nécessairement par une
démarche de formation des professionnels, dont ils sont au demeurant demandeurs.

De même, elle suppose d’élaborer un guide des bonnes pratiques, un référentiel interne
ou une « charte éthique », à l’instar de celles mises en place par de nombreuses

juridictions étrangères5, notamment pour sensibiliser les utilisateurs au respect des règles
de sécurité et de protection des données personnelles, limiter les biais pour conserver la
maitrise humaine de l’outil, ou encore se conformer efficacement aux exigences de
vérifications ou de transparence. Le groupe de travail préconise donc l’adoption d’un tel
document pour l’usage de l’IA au sein de la Cour.

5
Voir sur ce point Chapitre 2 – Section 2 – Paragraphe 6 : Rédaction de chartes éthiques et d’encadrement
des usages de l’intelligence artificielle

PARTIE 1
CONTEXTE DE LA MISE EN ŒUVRE DE L’IA POUR
LES BESOINS DE L’ACTIVITÉ JUDICIAIRE

Chapitre 1 – Présentation de l’IA à la Cour de
cassation
L’IA représente une opportunité et une nécessité pour l’institution judiciaire, confrontée
qualitativement à une complexité croissante des contentieux et quantitativement à une
masse de données inédite résultant notamment de la mise en œuvre de l’open data6.

Le volume des décisions actuellement diffusées par la Cour de cassation sur son site
internet Judilibre dépasse à ce jour le million de décisions de justice rendues par la Cour
de cassation, l’ensemble des cours d’appel et une partie des tribunaux judiciaires.

Cette masse de données considérable ne constitue cependant que l’annonce d’un
changement radical d’échelle à l’horizon de décembre 2025, date à laquelle l’ensemble
des décisions publiques transmises par les tribunaux judiciaires en matière civile, sociale
et commerciale, les conseils de prud’hommes et les tribunaux de commerce alimenteront
la base de données Judilibre à raison de près d’un million de décisions par an selon les
projections actuelles. Suivra ensuite le déploiement de l’open data des décisions
définitives rendues par les juridictions de jugement de première instance et d’appel en
matière pénale.

Cet horizon immédiat achève de projeter la Cour de cassation, comme l’ensemble des
acteurs judiciaires, dans la sphère des données de masse auxquelles il apparait
objectivement impossible de faire face humainement.

Le recours à l’IA comme moyen de collecte, de traitement et de publication de ces
données a donc constitué une nécessité pour la Cour. Elle constitue également une
opportunité dans l’exercice de sa fonction « traditionnelle » de régulation et
d’harmonisation de la jurisprudence sur le territoire.

Pour ce faire, la Cour de cassation peut s’appuyer sur les ressources internes et le savoir-
faire technique qu’elle a pu développer depuis 2019 au sein de son laboratoire
d’innovation, service composé actuellement de 10 profils techniques (développeurs,
devops, data scientists…) et rattaché au SDER.

Trois algorithmes ont ainsi été développés ces dernières années en interne, parfois en
partenariat avec des institutions publiques, afin de faire face à des besoins identifiés par
la Cour de cassation.

6
Le décret n° 2020-797 du 29 juin 2020 prévoit en effet, pour la mise à disposition du public des décisions
des juridictions judiciaires que « la Cour de cassation est responsable de la mise à la disposition du public,
sous forme électronique, des décisions de justice rendues par les juridictions judiciaires, dans les
conditions définies à l'article L. 111-13 ainsi qu'au présent chapitre et à l'article R. 433-3. Les décisions
sont mises à la disposition du public dans un délai de six mois à compter de leur mise à disposition au
greffe de la juridiction. »

Sur ces trois modèles d’IA développés par la Cour, deux sont actuellement en production,
tandis que les recherches exploratoires sur le dernier projet se poursuivent.

Section 1 – Mise en place en 2019                                              d’un       outil      de
pseudonymisation des décisions de justice

Il incombe à la Cour de cassation, lors du processus de publication des décisions
judiciaires en open data, d’assurer techniquement la pseudonymisation des décisions.
Concrètement, cela implique d’occulter dans le texte de la décision certains éléments de
nature à permettre la réidentification des personnes concernées, tels que des noms et
prénoms, adresses, plaques d’immatriculation, numéro de cadastre, coordonnées
électroniques, etc.

Pour faire face à ce défi technique, la Cour de cassation a investi significativement dans
l’expertise en data science en pourvoyant au recrutement de deux data scientists. En
complément de cette expertise humaine, la Cour de cassation a aussi acquis des
équipements informatiques disposant d’une puissance de traitement suffisante grâce
notamment à l’inclusion de processeurs graphiques GPU. Ces travaux ont pu être réalisés
grâce à la participation de la Cour de cassation à la 3ème promotion du programme
« Entrepreneur(e)s d’intérêt général » (EIG3) animé par Etalab7. Ils ont donné lieu à une
publication scientifique par les data scientists du projet8.

La Cour de cassation a ainsi mis au point un outil d’IA de traitement du langage naturel
reposant sur deux algorithmes utilisant des procédés d’apprentissage automatique
(machine learning). Le premier algorithme de reconnaissance des entités nommées
(named entity recognition ou NER) permet d’identifier les éléments à occulter dans la
décision. Pour la construction et la mise à jour de cet algorithme, la Cour de cassation
s’est appuyée sur une équipe d’annotateurs, chargée de relire et d’annoter une partie des
décisions publiées9. Le second modèle d’IA générative a, lui, permis de modéliser le
langage des décisions de justice françaises en s’appuyant pour cela sur une base de près
de deux millions d’arrêts de la Cour de cassation et de différentes cours d’appel afin
d’augmenter les performances du premier algorithme. En 2020 et 2021, une nouvelle
participation de la Cour de cassation au programme « Entrepreneurs d’Intérêt Général »
(EIG4) a permis de développer une nouvelle interface d’annotation très ergonomique
(logiciel LABEL) permettant une meilleure maîtrise du processus complet de
pseudonymisation et une amélioration des conditions d’annotation des décisions10.

7
Voir la présentation du projet sur le site numerique.gouv.fr
8
May I Check Again? — A simple but efficient way to generate and use contextual dictionaries for Named
Entity Recognition. Application to French Legal Texts
9
Le rôle de cette équipe d’annotateurs, actuellement composée de 20 personnes, a fait l’objet d’une étude
sociologique de Mme Camille Girard-Chanudet exposée dans sa thèse : « La justice algorithmique en
chantier. Sociologie du travail et des infrastructures de l'Intelligence Artificielle ».
Voir la présentation du projet sur le site numerique.gouv.fr

L’algorithme de pseudonymisation, très performant, a fait l’objet d’améliorations
continues. Un modèle plus robuste, dont l’exploitation repose sur un processeur
graphique, a été mis en service au cours de l’année 2024. Cet algorithme, comme son
prédécesseur, est régulièrement réentraîné pour en améliorer les performances.

Ce nouveau modèle a été enrichi d’un second algorithme d’IA dit de fiabilité, qui permet
d’identifier de manière automatique certaines décisions pour lesquelles une relecture
humaine sera jugée nécessaire en raison d’un doute sur le résultat de la pseudonymisation
automatique.

Section 2 – Mise en place en 2020 d’un outil d’orientation
automatique des mémoires ampliatifs : une IA frugale
s’appuyant sur des données de qualité

La création en 2004 d’un nouveau système informatique (Nomos) a permis à la Cour de
cassation de de se montrer pionnière dans le processus de dématérialisation du traitement
des affaires. La Cour reçoit, en matière civile, des mémoires ampliatifs transmis par les
cabinets d’avocats aux Conseils sous forme de fichiers PDF. Une grande partie de
l’activité juridictionnelle repose sur une gestion électronique des documents (GED),
accessible depuis un bureau virtuel.

Jusqu’en 2020, pour les matières civile, sociale et commerciale, ces mémoires ampliatifs
étaient analysés par des juristes et magistrats du SDER, puis orientés vers les chambres
compétentes à l’aide d’une liste de codes matières. Le SDER est en effet composé de
bureaux dits « miroirs » des chambres de la Cour, chacun placé sous la direction de
magistrats auditeurs, et spécialisés dans les contentieux de leur chambre de rattachement.

Un roulement des bureaux était ainsi organisé afin d’assurer une permanence
d’orientation des mémoires ampliatifs qui étaient transmis à la Cour sans pré-tri. A raison
de 30 à 50 codes matières différents par chambre, ce travail d’analyse nécessitait par
conséquent, pour l’orientateur du SDER, de maitriser près de 200 codes différents
couvrant l’intégralité du spectre contentieux des chambres civiles, commerciale et sociale
de la Cour de cassation selon des règles de priorité parfois complexes. C’est dans ce
contexte qu’un projet de création d’un algorithme de reconnaissance et de tri des
mémoires ampliatifs civils en vue d’assurer leur orientation vers les chambres
compétentes, a émergé en 2020.

Cet outil d’analyse et de traitement du langage a été développé en interne par un data
scientist en collaboration avec les magistrats du SDER sur une période de deux mois, puis
intégré au système Nomos au terme d’un an de travaux. La disproportion du temps de
conception de l’outil rapporté à celui de son intégration dans un système préexistant
nécessite de penser l’infrastructure du système informatique, la structuration des données
qu’il renferme et l’ensemble des applicatifs métiers, sous l’angle nouveau de leur capacité
à accueillir des modèles d’IA développés en interne.

L’algorithme d’orientation s’appuie, pour son entraînement, d’une part sur le caractère
structuré des mémoires ampliatifs qui permet d’identifier des zones d’intérêt dans le texte
(zonage), d’autre part sur le stock de mémoires ampliatifs déjà orientées (affaires
terminées).

Ce projet a en effet pu s’appuyer sur des données d’excellente qualité et structurées selon
des normes précises de rédaction, en l’espèce les mémoires ampliatifs. Cette précision
rédactionnelle a également été enrichie de plusieurs dizaines de milliers d’analyses
humaines réalisées par les orientateurs sur une période de 15 ans à la date du projet. Ces
conditions ont formé un contexte idéal pour l’ajustement (fine tuning) et l’apprentissage
automatique (machine learning) du modèle d’IA.

Une fois en production, l’algorithme a pu également être amélioré de manière régulière
en confrontant ses résultats à l’analyse des agents et magistrats orientateurs selon un
processus d’apprentissage supervisé.

Avec un taux de succès de plus de 90 %, cet outil a considérablement simplifié et allégé
la tâche du SDER en matière d’orientation.

Désormais, chaque bureau miroir de chambre est destinataire d’une liste de mémoires
ampliatifs pré-orientés et dont l’analyse reposera essentiellement sur un nombre réduit
des codes de la nomenclature des affaires orientées. Le modèle d’IA a ainsi permis
d’accélérer grandement le processus d’orientation vers les chambres de la Cour et de
gagner en précision dans l’orientation des mémoires ampliatifs vers les sections
compétentes au sein des chambres.

Cette expérience est riche d’enseignements. La capacité de la Cour de cassation à
conduire à bien ce projet résulte en effet d’une combinaison de facteurs métiers et
techniques.

Pour le portage du projet, ces facteurs relèvent ainsi de la capacité du métier à identifier
au sein des services les tâches chronophages mettant en œuvre de vastes jeux de données
et à cadrer précisément le besoin. Pour la mise en œuvre technique, la possibilité de
s’appuyer sur d’importants jeux de données structurées et annotées par des experts métier
est apparue décisive.

De même, le temps d’intégration du SIA à un environnement préexistant est un critère
important et potentiellement limitant. Il doit en conséquence être chiffré en amont et
précisément.

Section 3 – Le projet « Divergences »

Le projet « Divergences » a été conçu dans la dynamique qui s’est attachée à la réussite
du projet pseudonymisation. La Cour de cassation a, en effet, remporté en juillet 2019 un
appel à projets animé par Etalab qui lui a permis de bénéficier de l’intervention d’une

équipe de chercheurs de l’Institut national de recherche en sciences et technologies du
numérique (INRIA) au soutien de ses propres équipes11.

Le projet « Divergences » ambitionnait d’aider à détecter au sein des arrêts de la Cour
cassation les éventuelles divergences d’interprétation existant entre chambres ou sections.
Cet objectif a nécessité l’exploration de différentes architectures d’IA et méthodologies
d’analyse des arrêts et a conduit incidemment au développement de deux algorithmes
d’IA permettant, pour l’un, le titrage automatique des arrêts avec un taux de réussite de
75 %, et pour l’autre, le rapprochement automatique de décisions de la Cour de cassation
en s’appuyant sur les chaines de titrage générées avec un taux de réussite de 35 % sur une
base de plus de 79 000 arrêts publiés et plus de 850 000 arrêts diffusés. Les travaux
effectués avec l’INRIA ont donné lieu à la publication d’un article scientifique12.

Le code source de l’algorithme a été transmis au laboratoire d’innovation à l’expiration
de la mission de l’INRIA et repris en interne par les data scientists et magistrats du SDER
qui continuent de l’améliorer afin de permettre notamment la rédaction automatique de
sommaires selon un système d’IA (SIA) générative.

Sur ce point, les résultats récents ont témoigné de bonnes performances du modèle pour
la génération de sommaires à partir de la motivation des arrêts rendus par la Cour de
cassation et le rapprochement de ces mêmes arrêts, publiés et diffusés, entre eux. En l’état,
le modèle développé représente donc une opportunité d’enrichissement du fond existant
de près de 800 000 décisions diffusées par la Cour. Le modèle affiche cependant de
meilleures performances sur les arrêts récents et intégrant une motivation enrichie.

Si le projet « Divergences » en lui-même reste ainsi au stade de développement, ses
résultats intermédiaires, eux, apparaissent immédiatement mobilisables pour les besoins
des magistrats et fonctionnaires de la Cour dans leurs activités de recherche.

L’appréhension des arrêts d’appel puis des décisions de première instance par
l’algorithme constitue la suite logique de ce projet qui permettrait ainsi à la Cour de
cassation d’affiner sa connaissance de la jurisprudence du fond.

Section 4 – Une expertise reconnue aux niveaux national et
international

L’expertise humaine de la Cour de cassation est reconnue au niveau national comme
international, ce qui lui permet d’intégrer des projets innovants en partenariat avec des
institutions publiques partenaires telles que le Sorbonne Center for Artificial Intelligence

11
Voir la présentation du projet sur le site modernisation.gouv.fr
12
Complex Labelling and Similarity Prediction in Legal Texts: Automatic Analysis of France's Court of
Cassation Rulings

(SCAI), dont le projet PostGenAI@Paris ouvre des perspectives particulièrement
prometteuses.

Ce projet, qui rassemble de nombreux partenaires institutionnels et industriels, constitue
en effet l’un des neuf cluster IA nationaux visant à créer un pôle d’excellence
international dédié à l’IA post-générative. Il s’appuie pour ce faire sur une dotation de 35
millions d’euros sur cinq ans, annoncée par le président de la République en mai 2024.

Des membres du SDER interviennent régulièrement à l’invitation d’acteurs
internationaux et en particulier européens afin de présenter les projets d’IA de la Cour de
cassation et de participer à des projets de coopération sur ce thème13.

13
Par exemple : atelier du Conseil de l’Europe sur le résumé automatique de décisions de justice les 15 et
16 mai 2023 à la Cour suprême de Chypre ; Hackathon du Conseil de l’Europe des 18-19 novembre 2023
à Paris ; conférence cyberjustice organisée par l’IERDJ en partenariat avec le Conseil de l’Europe et le
laboratoire de cyberjustice de Montréal le 24 novembre 2023 au Conseil de l’Europe ; séminaire entre la
Cour suprême de Singapour et la Cour de cassation du 31 janvier 2024 sur « les nouvelles technologies et
l’intelligence artificielle : sujets de justice et objets de justice » ; 16e session de formation des magistrats
francophones de l’AA-HJF le 6 novembre 2024 à Porto-Novo (Bénin) ; Hackathon du Conseil de l’Europe
« Digital Future of Justice 2.0 » les 16-17 novembre 2024 à Bologne (Italie) ; webinaire de l’Unesco du 21
novembre 2024 : « AI in the courts: Exploring practical applications and transformative use cases in the
judicial system ».

Chapitre 2 – Présentation d’outils et de projets
judiciaires basés sur l’IA au niveau national ou
international
Section 1 – Au niveau national

Il y a lieu de constater que l’intégration de SIA au service des institutions et
administrations françaises est aujourd’hui un sujet de société.

La conception d’une IA publique ou IA générale à finalités de valorisation des données
publiques mais également d’accroissement des performances des administrations est un
enjeu dont l’importance a été soulignée par le président de la République lors du sommet
pour l’action sur l’IA qui s’est tenu les 10 et 11 février 2025.

Cette prise de conscience demeure cependant récente à l’échelle des réflexions qui ont pu
être conduites sur l’IA.

L’ambition du rapport Villani, en mars 2018, de « Donner un sens à l’intelligence
artificielle : pour une stratégie nationale et européenne »14 n’a en effet pas connu de
traduction immédiate au sein de l’institution judiciaire ni suscité de réelles réflexions sur
la place de ces technologies au sein du processus judiciaire.

Il a fallu attendre l’année 2022 pour que les potentialités de l’IA frappent les consciences
des acteurs du monde judiciaire au travers du phénomène mondial ChatGPT, révélé en
novembre 2022 et dont le lancement suit de peu la publication d’une étude d’ampleur
publiée en août 2022 par le Conseil d’Etat15.

Le rapport remis au président de la République en mars 2024 par la Commission de
l’intelligence artificielle complète cette réflexion et formule 25 propositions afin de faire
de la France un acteur majeur de la révolution technologique qu’offre l’IA.

Au sein des cours suprêmes et parmi les acteurs juridiques institutionnels du droit, cette
ambition prend forme au travers de différents axes d’exploration de l’intelligence
artificielle qui supposent en premier lieu de définir des stratégies internes, une feuille
de route de développement des SIA.

14
Rapport de la mission parlementaire confiée à Monsieur Cédric Villani le 8 septembre 201 et remis au
président de la République le 28 mars 2018.
15
Cette étude « Intelligence artificielle et action publique : construire la confiance, servir la
performance », réalisée à la demande du premier ministre, promeut la construction d’outils algorithmiques
comme facteur de progrès de la performance publique sous réserve de trois conditions essentielles : la
vigilance dans le déploiement de ces outils, la capacité de la France à se doter des ressources et de la
gouvernance adaptée à cette ambition et la capacité à créer la confiance publique.

Le Conseil constitutionnel a ainsi adopté un schéma stratégique d’IA le 28 novembre
2024, visant à aborder de manière vigilante l’utilisation potentielle de solutions d’IA. De
même, le Conseil d’État a formé un groupe de travail qui a mis en évidence les risques et
enjeux éthiques associés à l’utilisation de l’IA, mais également les opportunités
d’amélioration qualitative du travail des juges.

Le ministère de la justice, quant à lui, travaille à établir un cadre pour accompagner le
développement d’outils algorithmiques dans les juridictions. Cette initiative vise à
sensibiliser les agents aux contraintes juridiques de l’utilisation des IA « grand public »
dans l’exercice de leurs fonctions, démontrant une préoccupation pour l’encadrement
éthique et légal de ces technologies.

Ces feuilles de route ont permis de définir plusieurs cas d’usage à développer, parmi
lesquels l’analyse du contentieux électoral et l’amélioration de la gestion administrative
au Conseil constitutionnel, l’aide à la recherche juridique et l’amélioration de
l’accessibilité de la justice administrative aux requérants grâce à des Chatbots pour le
Conseil d’État. Ce dernier explore également les potentialités de l’IA en tant qu’outil
d’aide à la rédaction pour des tâches précises et supervisées par l’humain ou encore de
préanalyse, au stade de l’instruction, de certaines demandes non-contentieuses.

Au sein du ministère de la justice, les récents travaux ont permis de définir des familles
de cas d’usage16 et quatre types d’applications qui pourraient être développés à court
terme. Le speech-to-text, l’interprétariat, la génération de résumé de documents et l’aide
à la recherche font ainsi partie des cas d’usages envisagés par le secrétariat général du
ministère de la justice, comme a pu le confirmer Mme Audrey Farrugia, cheffe du service
de l’expertise et de la modernisation, lors de son audition.

Au sein des juridictions du fond, la cour d’appel de Paris a récemment lancé une
expérimentation, en partenariat avec la DINUM, des outils développés par les services de
l’État, tels que l’API Albert, afin d’optimiser le traitement des contentieux de masse et
faciliter le travail des magistrats et greffes.

Ces transformations doivent s’appuyer sur la formation et la sensibilisation des
professionnels du droit et en premier lieu des magistrats, notamment lors de leur
formation initiale et continue17..Ce constat est partagé par le Conseil constitutionnel qui
a mis en place une démarche interne de sensibilisation et de formation, mais également
par le ministère de la justice et le Conseil d’Etat, au travers de chartes éthiques en cours
d’élaboration.

16
Développer l’intelligence artificielle (IA) pour la Justice : entre innovation et sécurisation, 6 février 2025.
Quatre familles de cas d'usage ont été identifiées par le ministère de la Justice : la retranscription
automatique ou « speech to text », l’interprétariat, le résumé de document ou synthèse documentaire et
l’aide à la recherche juridique.
17
L'École nationale de la magistrature a ainsi enrichi sa formation et propose désormais un cycle annuel du
numérique et une formation spécifique sur les usages de l'IA à partir de 2025.

L’introduction des SIA nécessite également un suivi attentif de l’évolution de l’état de
l’art et des conséquences de ces technologies émergentes. L’École nationale de la
magistrature, en partenariat avec l’université de Grenoble18, a ainsi pu développer une
réflexion sur l’influence de la preuve algorithmique dans le processus décisionnel du
magistrat et prévoit de dédier une équipe de recherche à l’analyse de l’évolution des SIA.

Section 2 – Au niveau international

Sur le plan international, plusieurs Etats ont d’ores et déjà recours à l’IA dans le domaine
juridictionnel, et de nombreuses initiatives sont en cours de développement. Ces projets
relèvent de plusieurs usages, allant de l’aide à l’analyse des dossiers à la rédaction même
des décisions. Il apparait cependant que ces derniers cas d’usage restent minoritaires et
que les systèmes déployés s’appliquent davantage aux tâches périphériques à la rédaction
de la décision.

Les exemples suivants19, bien que non exhaustifs, permettent d’illustrer diverses
initiatives à travers le monde.

§ 1 – Gestion du flux juridictionnel

La gestion des flux entrants, que ce soit au travers de fonctions de triage automatique, à
l’instar de ce qui a pu être mis en place à la Cour de cassation, ou d’une meilleure
exploitation des données entrantes, constitue un des champs les plus exploités de l’IA
pour l’activité judiciaire.

En Italie, le projet Aut Dedere, Aut Judicare exploite de manière automatisée les données
issues des productions judiciaires, notamment les mandats d’arrêt, ainsi que les demandes
d’extraditions et de transferts, afin de fournir des statistiques en matière de coopération
judiciaire pénale.20 A l’instar des juridictions italiennes, le ministère de la justice
finlandais a développé Robot Process Automation, un outil permettant de relier les
paiements relatifs aux sanctions pénales aux jugements correspondants, facilitant leur
gestion et le suivi des défauts de paiement.21

Des systèmes d’IA sont également mis en place dans plusieurs pays pour filtrer et
prioriser les affaires. Au Brésil, le système VICTOR, utilisé depuis 2017 par la Cour
suprême, identifie les affaires présentant une « répercussion générale » pour mieux filtrer
les recours extraordinaires. Un système supplémentaire ATHOS permet d’analyser les

18
Voir notamment l’article de Géraldine Vial, Prise en main d'un outil d'intelligence artificielle par des
auditeurs de justice : l'office du juge sous l'influence des algorithmes – Géraldine Vial – D. 2022. 1928
19
Voir annexe 2 études du service des relations internationales de la Cour de cassation
20
Centre de recherches et de diffusion juridiques du Conseil d’Etat, Service de recherches juridiques,
Cellule de droit comparé, « Note de droit comparé sur l’utilisation de l’intelligence artificielle au sein des
juridictions », 7 mai 2024
Ibid.

contentieux récurrents afin d’identifier la jurisprudence applicable ou examiner la
recevabilité des recours.22

L’identification et l’aide au traitement de contentieux sériels a également été appréhendée
par la cour d’appel de Stuttgart, qui s’est pour cela appuyée sur le logiciel OLGA
(OberLandesGerichtAssistent : assistant du tribunal régional supérieur) pour le
traitement des affaires liées au Dieselgate, ce afin d’identifier et grouper des affaires
semblables. Cet outil combine traitement du langage naturel et apprentissage automatique
pour numériser les jugements et mémoires de première instance, facilitant ainsi
l’affectation des dossiers en appel selon des critères thématiques.23 Il s’agit cependant
d’une initiative locale et non nationale.

L’implication de l’IA au stade de la répartition et de l’orientation des dossiers peut
également avoir pour objet d’assurer le respect des droits fondamentaux et de garantir
notamment l’impartialité du tribunal. Ainsi, en Pologne, un système d’attribution
aléatoire des dossiers a été mis en place afin de prévenir toute ingérence dans la répartition
des contentieux auprès des juges, notamment afin d’éloigner des risques de conflit
d’intérêt ou de tentative corruption24.

§ 2 – Retranscription et interprétariat

Du fait des capacités de l’IA à appréhender de nombreux langages, qui correspond à une
des caractéristiques d’entrainement de la plupart des LLM (multilinguistiques), la
traduction et l’interprétariat constituent également des cas d’usage évidents de l’IA pour
l’activité juridictionnelle. La transcription figure également en bonne place eu égard aux
nombreux modèles privés et open source appliqués à ce cas d’usage.

Ainsi, en Estonie, le système Salme enregistre les audiences et intègre un logiciel de
reconnaissance vocale permettant d’automatiser la rédaction des procès-verbaux. Des
outils similaires sont en cours de développement en Croatie et en Estonie pour automatiser
la prise de notes durant les audiences.

La traduction constitue un autre champ d’application majeur. En Chine, la cour primaire
de Hunchun a mis en place le modèle i-法院 (I-Court), qui permet la transcription et la
traduction en temps réel des interventions des parties ainsi que des documents soumis par
les avocats. Ce système est particulièrement utile dans cette ville frontalière de la Russie
et de la Corée du Nord, où les affaires multilingues sont fréquentes. En Inde, le système
SUVAS (Supreme Court Vidhik Anuvaad Software) traduit automatiquement les
documents judiciaires entre l’anglais et les langues locales, facilitant ainsi l’accès à la

22
Service des relations internationales de la Cour de cassation, « Utilisation de l’intelligence artificielle au
sein de la Justice Brésilienne », 2024
23
Centre de recherches et de diffusion juridiques du Conseil d’Etat, Service de recherches juridiques,
Cellule de droit comparé, « Note de droit comparé sur l’utilisation de l’intelligence artificielle au sein des
juridictions », 7 mai 2024 préc.
24
Commission européenne pour l’efficacité de la justice (CEPEJ), Centre de ressources sur la cyberjustice
et l'IA, 2024

justice dans un pays où l’anglais n’est véritablement parlé que par une minorité de la
population.25

§ 3 – Accès à la justice et information du justiciable
En Suède, l’Agence nationale des tribunaux (Domstolsverket) a lancé un projet de chatbot
destiné à répondre aux questions des justiciables et à permettre le suivi de l’état
d’avancement de leurs dossiers sans solliciter directement les greffes des tribunaux26.

La Suède développe également un outil de traduction automatique des arrêts de la Cour
suprême afin de faciliter leur accès dans d’autres langues, notamment l’anglais. Celui-ci
vise à faciliter l’accès aux décisions judiciaires suédoises à l’international, tout en
participant aux efforts de convergence et d’harmonisation du droit européen.27
§ 4 – Analyse de dossiers et enrichissement des données de procédure

L’IA est également mise au service des juges afin d’améliorer la lisibilité de la procédure
et de faciliter l’analyse des dossiers.

Il apparait ainsi qu’en Allemagne, des juridictions de Rhénanie-du-Nord-Westphalie et
de Basse-Saxe utilisent des systèmes capables de générer une chronologie des litiges et
de lier automatiquement les textes aux dispositions juridiques pertinentes. La Cour
suprême autrichienne a également mis en place un outil permettant d’afficher toutes les
citations contenues au sein d’un texte et d’établir des liens vers leurs références
respectives.28

Plusieurs juridictions ont développé des systèmes semblables en Chine. La Haute Cour
de Pékin a conçu Ruì fǎguān (Juge Ruì), un programme capable de fournir précisément
la jurisprudence et les textes juridiques applicables à un litige. La Haute Cour de Shanghai
a, quant à elle, mis en place le système 206, conçu pour détecter les vices de procédure,
analyser les preuves fournies à chaque étape d’un procès et signaler d’éventuelles
incohérences.

§ 5 – Aide à la rédaction des décisions

Certains Etats expérimentent l’utilisation de l’IA pour la rédaction – partielle ou totale –
des décisions judiciaires.

25
Service des relations internationales de la Cour de cassation, « L’utilisation de l'Intelligence Artificielle
et des nouvelles technologies par le système judiciaire en Inde », 2024. En Annexe
26
Commission européenne pour l’efficacité de la justice (CEPEJ), Centre de ressources sur la cyberjustice
et l'IA, 2024
27
Ibid.
28
Centre de recherches et de diffusion juridiques du Conseil d’Etat, Service de recherches juridiques,
Cellule de droit comparé, « Note de droit comparé sur l’utilisation de l’intelligence artificielle au sein des
juridictions », 7 mai 2024

En Basse-Saxe, le système FT Cam est utilisé depuis plusieurs années pour pré-rédiger
certaines décisions. Celui-ci aide notamment à la rédaction d’ordonnances de première
instance en matière familiale et au calcul automatique des montants de pensions
alimentaires. Le système FRAUKE (FRAnkfurts Urteil Konfigurator Elektronisch)
permet de traiter plus rapidement les contentieux de masse liés aux plaintes de passagers
aériens ayant trait aux retards ou annulations de vols. Celui-ci permet de générer des
propositions de rédaction de jugements, ainsi que des références jurisprudentielles, afin
de traiter plus efficacement des litiges substantiellement similaires.

En Estonie, l’IA est utilisée pour générer des décisions judiciaires dans les procédures
accélérées en commandement de payer, bien que cette utilisation soit limitée aux affaires
portant sur des montants inférieurs à 8 000 euros. Plusieurs chatbots ont également été
développés en ce sens à Singapour afin d’accompagner les justiciables dans certaines
procédures. Divorce AIDE, par exemple, aide à estimer la répartition des biens lors d’un
divorce. Un autre chatbot, fondé sur l’IA générative, est actuellement testé au tribunal
des petites créances afin de fournir des conseils juridiques simplifiés aux citoyens.29

Enfin, en Argentine, le parquet de Buenos Aires utilise Prometea, un système d’IA
entraîné sur 2 400 jugements et 1 400 avis juridiques, permettant d’accélérer le traitement
des affaires en proposant des décisions automatisées dans des litiges sociaux, notamment
en matière d’attribution de logements ou d’aides publiques. Cet outil a été adopté en
Colombie sous le nom de PretorIA, où il serait capable d’analyser en cinq secondes 2 700
décisions de tutela soumises à la Cour constitutionnelle, avec un taux de succès de 95%
sur 13 critères d’examen. Outre la génération de décisions, certains outils visent à
uniformiser et améliorer la qualité des documents juridiques. Prometea joue également
un rôle de correcteur automatique, permettant d’éliminer 99 %30 des erreurs
typographiques dans les décisions judiciaires.31

§ 6– Rédaction de chartes éthiques et d’encadrement des usages de l’IA
En complément des différents SIA déployés à titre expérimental ou mis en production, de
nombreux Etats ont entendu encadrer l’usage de l’IA dans le domaine juridictionnel en
mettant en place des chartes éthiques ou d’encadrement de ses usages.
Si les pays de Common Law ont globalement opté pour une approche de régulation souple
et non contraignante de l’IA via des chartes éthiques, certains pays de l’Union

29
Service des relations internationales de la Cour de cassation, « L’utilisation de l'intelligence artificielle
dans le système judiciaire en Argentine », 2024
30
Ce taux de succès repose sur l’analyse du directeur du directeur du laboratoire de l’innovation de la
faculté de droit de Buenos Aires. Entrevista a Juan Gustavo Corvalán: "Prometea es el primer sistema de
inteligencia artificial diseñado y desarrollado por el Ministerio Público Fiscal de la Ciudad Autónoma de
Buenos Aires" - The Technolawgist Aucune publication scientifique attestant de ces performances n’a
cependant été identifiée.
31
Service des relations internationales de la Cour de cassation, « L’Utilisation de l'Intelligence Artificielle
et des nouvelles technologies par le système judiciaire en Colombie », 2024

Européenne ont en revanche entendu se doter de textes contraignants à valeur législative
pour encadrer l’usage de l’IA dans la justice.
Si ces chartes éthiques prennent des formes variées et émanent de multiples institutions,
l’esprit qui les anime et les principes déclinés sont relativement similaires et
correspondent aux grands principes de prudence et de maîtrise de la technologie.
L’AI Guidance for Judicial Office Holders énumère ainsi 7 principes clés repris en tout
ou partie par la Charte de la Cour suprême du Delaware sur l’utilisation par le personnel
de l’IA générative32 :
1.       Comprendre l’IA et ses applications
2.       Respecter la confidentialité et la vie privée
3.       Garantir la responsabilité et l’exactitude
4.       Être conscient des biais
5.       Assurer la sécurité
6.       Assumer ses responsabilités
7.       Être conscient que les utilisateurs des cours et tribunaux peuvent utiliser des outils
d’IA

Les chartes adoptées aux États-Unis, Royaume-Uni et Australie33 mettent ainsi l’accent
sur la responsabilité des utilisateurs et rappellent ces derniers à leurs obligations de
confidentialité, de prudence et de vérification des contenus générés. Elles prévoient
également certaines restrictions à l’usage de l’IA, comme l’interdiction de déléguer la
prise de décision à l’IA ou son utilisation pour certains documents juridiques spécifiques.

32
La Charte de la Cour suprême du Delaware sur l’utilisation par le personnel de l’IA générative prévoit
cinq principes clés applicables aux fonctionnaires pour l’utilisation de l’IA :

1.       L'utilisateur autorisé reste responsable. Toute utilisation des résultats du GenAI est en fin de
compte la responsabilité de l'utilisateur autorisé. Les utilisateurs autorisés sont responsables de l'exactitude
de tous les produits de travail et doivent faire preuve de prudence lorsqu'ils s'appuient sur les résultats de
GenAI.
2.       Utilisation informée. Les utilisateurs autorisés ne devraient pas utiliser le GenAI approuvé sans
avoir une connaissance et une compréhension pratiques des outils. Les utilisateurs autorisés devraient être
formés aux capacités techniques et aux limites des GenAI approuvés avant de les utiliser.
3.        Prise de décision. Les utilisateurs autorisés ne peuvent pas déléguer leur fonction de prise de
décision à l'IA approuvée.
4.       Conformité avec les lois et les politiques du pouvoir judiciaire. L'utilisation des GenAI doit être
conforme à toutes les lois applicables et aux politiques du pouvoir judiciaire.
5.        IA générative non approuvée. Les utilisateurs autorisés ne peuvent pas introduire d'informations
non publiques dans des GenAI non approuvés. Les GenAI non approuvés ne peuvent pas être utilisées sur
les ressources technologiques de l'État.
33
Voir notamment le Guide de bonnes pratiques sur l’IA générative de la Cour suprême de Nouvelle-Galles
du Sud applicable aux procédures à compter du 3 février 2025

Au sein de l’Union Européenne, l’Italie, l’Espagne et l’Allemagne se sont en revanche
dotés de supports législatifs nationaux pour encadrer l’usage de l’IA dans la justice.

En Italie, un projet de loi non définitif a ainsi été diffusé au printemps 202434 par le
gouvernement. Il ambitionne ainsi de restreindre l’utilisation de l’IA à des fins de support,
telles que l’organisation et la simplification du travail judiciaire ou encore la recherche
jurisprudentielle et doctrinale. Le projet de loi précise par ailleurs que la décision sur
l’interprétation de la loi, l’appréciation des faits et des preuves, ainsi que l’adoption de
toute mesure restent exclusivement du ressort du magistrat.

En Espagne, la Carta de Derechos Digitales (Charte des droits numériques), élaboré par
le ministère des Affaires Économiques et de la Transformation Numérique d’Espagne et
approuvée par le gouvernement espagnol le 14 juillet 2021, édicte un ensemble de droits
pour protéger les intérêts et les libertés des citoyens dans l’environnement numérique.

Elle s’articule avec le décret-loi royal du 19 décembre 2023 portant approbation de
mesures urgentes pour l’exécution du plan de redressement, de transformation et de
résilience, dont le préambule prévoit que l’usage de l’IA dans le « domaine de
l’administration de la justice » aura un « caractère instrumental de support et de soutien
de l’activité juridictionnelle, dans le plein respect des garanties procédurales et
constitutionnelles », sous le contrôle et au service de l’humain.

Le décret-loi poursuit en identifiant aux articles 56 et 57, au sein du service public de la
justice, trois catégories d’activités ou d’actions pour lesquelles est prévu un usage plus
ou moins poussé des outils d’IA’. Sont ainsi distinguées les actions automatisées35, les
actions dites « proactives »36 et les actions assistées37.

34
Communiqué de presse du Conseil des ministres n° 78, 23 avril 2024
35
Ainsi les actions automatisées pourront concerner « les actes simples de procédure ou de décisions
simples qui ne nécessitent pas d'interprétation juridique. Il s’agit, entre autres, de : a) La numérotation ou
la pagination des dossiers ; b) La transmission des dossiers aux archives lorsque les conditions
procédurales sont réunies ; c) La production de copies et de certificats ; d) La création de livres ; e) La
vérification des représentants » ; f) La déclaration du caractère définitif d’une décision (…) ». »
36
Aux termes de l’alinéa 3 de l’article 56 les actions proactives sont « les actions automatisées, auto-initiées
par les systèmes d'information sans intervention humaine, qui exploitent, dans un but spécifique, des
informations incorporées dans un dossier ou dans une procédure d'une administration publique, pour
générer des avertissements ou des effets directs (…), dans le même dossier ou dans d'autres dossiers, de la
même administration publique ou d'une autre administration publique, en se conformant, dans tous les cas,
à la loi ».
37
Les actions assistées : Conformément aux dispositions de l’article 57, « une action assistée est une action
pour laquelle le système d'information de l'administration de la justice génère un projet total ou partiel de
document complexe fondé sur des données, qui peut être produit par des algorithmes, et qui peut constituer
la base ou le support d'une décision judiciaire ou procédurale. 2. En aucun cas, le projet de document ainsi
généré ne constitue en lui-même une décision judiciaire ou procédurale, sans validation par l'autorité
compétente.

En Allemagne, la Loi fondamentale prévoit que seules les personnes physiques peuvent
exercer le pouvoir judiciaire. L’IA ne peut être utilisée que pour assister les juges, sans
jamais se substituer à eux.

PARTIE 2
PRESENTATION DES CRITERES D’EXAMEN

Afin d’évaluer la pertinence des cas d’usage identifiés par la mission IA, le groupe de
travail a retenu deux séries de critères d’évaluation fondées sur des approches
fonctionnelles, éthiques et juridiques, d’une part, et technique et économique, d’autre
part.

Chapitre 1 – Présentation des critères d’évaluation
fonctionnels, éthiques et juridiques

Section 1 – Critères éthiques

§ 1 – Conciliation du système d’IA étudié avec les droits fondamentaux

L’intégration de systèmes d’IA au sein de la Cour de cassation ne peut se faire sans prise
en compte de leur impact sur les droits fondamentaux.

L’intensité de cet impact devra s’apprécier en fonction de son influence sur l’acte de juger
lui-même et de sa proximité avec l’acte décisionnel susceptible de produire des effets sur
les utilisateurs du service public, les justiciables. Par exemple, une assistance à la
recherche documentaire ne saurait ainsi poser les mêmes questions éthiques qu’une
assistance à la rédaction et a fortiori qu’une aide à la décision.

Cette logique intègre notamment l’économie des dispositions du règlement IA et procède
également de la Charte éthique européenne d’utilisation de l’intelligence artificielle dans
les systèmes judiciaires38, adoptée par la CEPEJ, en décembre 2018. Le groupe de travail
relève que cette charte demeure un instrument de référence d’actualité, malgré les
évolutions techniques intervenues depuis son adoption.

La Charte énumère ainsi cinq principes repris dans la Convention-cadre du Conseil de
l’Europe :

- principe de respect des droits fondamentaux : assurer une conception et une mise en
œuvre des outils et des services d’IA qui soient compatibles avec les droits fondamentaux,
notamment la Convention de sauvegarde des droits de l’Homme et des libertés
fondamentales39 ;

38
Charte éthique européenne d’utilisation de l’intelligence artificielle dans les systèmes judiciaires -
Commission européenne pour l’efficacité de la justice (CEPEJ)
39
Il s’agit ici d’étudier l’interférence avec des droits fondamentaux spécifiquement protégés par des
instruments juridiques tels que la convention européenne de sauvegarde des droits de l’hommes, la charte
des droits fondamentaux de l’Union européenne ou encore la Constitution. L’Institut des études et de la
recherche sur le droit et la justice (IERDJ) identifie ainsi dans son étude d’impact du numérique sur la
Justice, volume 1, septembre 2024, des risques manifestement d’atteinte aux droits fondamentaux et
notamment à l’article 6 de la Convention de sauvegarde des droits de l’Homme et des libertés
fondamentales mais également des usages potentiels de l’IA permettant de contribuer à renforcer l'accès à
la justice et à la connaissance ou encore d’accentuer la transparence des motivations des décisions de justice.

- principe de non-discrimination : prévenir spécifiquement la création ou le renforcement
de discriminations entre individus ou groupes d’individus ;

- principe de qualité et sécurité : en ce qui concerne le traitement des décisions
juridictionnelles et des données judiciaires, utiliser des sources certifiées et des données
intangibles avec des modèles conçus d’une manière multidisciplinaire, dans un
environnement technologique sécurisé ;

- principe de transparence, neutralité et intégrité intellectuelle : rendre accessibles et
compréhensibles les méthodologies de traitement des données, autorisant les audits
externes40 ;

- principe de maîtrise par l’utilisateur : bannir une approche prescriptive et permettre à
l’usager d’être un acteur éclairé et maître de ses choix.

Ces principes sont au cœur de la notion même de transparence ou d’explicabilité des
résultats algorithmiques41, définis à l’article 8 de la convention cadre du 5 septembre 2024
et explicités dans son rapport explicatif 42.

Cette même convention souligne également la nécessité de tenir compte du risque de biais
volontaire ou involontaire des SIA pouvant être à l’origine de discriminations en raison
de la nature des données utilisées, notamment, ou encore au regard de la plus grande
confiance que les humains pourraient accorder « aux machines et aux artefacts
technologiques ou dans des situations où ils sélectionnent des informations qui
confirment leurs propres opinions »43. Ce danger inhérent au biais de confirmation a par
ailleurs été souligné par le professeur Etienne Vergès lors de son audition par la mission
IA.

La maitrise humaine de la décision est aussi apparue au groupe de travail comme un
principe essentiel pour préserver intact l’office du juge. Sa mise en œuvre impose
notamment de toujours conserver une intervention humaine dans les différentes étapes du

40
Pour une approche comparée des principes de transparence dans les différentes chartes voir notamment
les ouvrages de Yannick Meneceur : « L’intelligence artificielle en procès », Bruylant, 2019 et « IA
générative et professionnels du droit », Lexis Nexis, 2024.
41
Sur la notion de transparence, voir notamment l’article de M. Clément Henin et Daniel Le Métayer,
doctorant et directeur de recherche au sein de l’équipe Inria Privatics : « Fournir des explications du
fonctionnement des algorithmes compréhensibles par des profanes », 6 janvier 2021
Par ailleurs, selon Yannick Meneceur, le principe de transparence ne saurait se restreindre à la
communication du seul code informatique. Sont aussi essentielles la documentation de conception, une
explication des arbitrages réalisés par les concepteurs dans le langage commun et la traçabilité de
l’exécution du code informatique. Ainsi le principe de transparence renverrait de manière générale à l’étude
d’impact sur les droits de l’Homme proposée par le commissaire aux droits de l’homme du Conseil de
l’Europe qui a pour objet d’ « évaluer les éventuels effets des système d’IA sur les droits de l’homme en
tenant compte de la nature, du contexte, de la portée et de l’objectif du système » (« Décoder l’intelligence
artificielle : 10 mesures pour protéger les droits de l’Homme, mai 2019 », p. 205-206)
42
Rapport explicatif de la Convention-cadre du Conseil de l'Europe sur l'intelligence artificielle et les droits
de l’homme, la démocratie et l’État de droit
Commentaire de l’article 10 au sein du rapport explicatif de la Convention-Cadre précité

processus décisionnel44, depuis l’analyse du dossier jusqu’à la rédaction de la décision, le
recours à l’IA n’intervenant que pour apporter une aide ponctuelle et toujours à la
demande et sous contrôle du juge.

Les lignes directrices en cours d’élaboration par l’UNESCO pour l’utilisation dans les
systèmes d’IA dans les cours et tribunaux constituent également une source de référence
pour un déploiement éthique de l’IA au sein des systèmes de justice45.

Par ailleurs, le Conseil de l’Europe a développé une approche structurée pour réaliser des
évaluations des risques et de l'impact des systèmes d’IA46. Cette méthodologie
HUDERIA est spécialement conçue pour protéger et promouvoir les droits humains, la
démocratie et l'État de droit.

Il importe de prendre en compte l’ensemble de ces facteurs de risque et d’évaluer les
mesures à prendre pour atténuer les risques et impacts négatifs. La confrontation des cas
d’usages retenus à ces critères éthiques pourrait être déclinée en s’appuyant sur les
questions suivantes : le SIA envisagé est-il susceptible d’affecter les droits fondamentaux
des justiciables ? La transparence et l’explicabilité des algorithmes sont-elles assurées ?
Des mécanismes de contrôle et d’évaluation doivent-ils être mis en place pour garantir le
respect des droits fondamentaux ?

Note             Signification

0                Le SIA présente une interaction très forte avec les droits fondamentaux

1                Le SIA présente une interaction significative avec les droits fondamentaux

2                Le SIA présente une interaction faible avec les droits fondamentaux

3                Le SIA ne présente aucune interaction avec les droits fondamentaux

§ 2 – Développement durable : frugalité des systèmes d’intelligence
artificielle

L’appréciation de l’impact écologique du SIA à développer pour répondre au cas d’usage
examiné doit tenir compte de l’impact environnemental de la conception, du

44
Voir IA générative et décision du juge, E. Legrand et M. Popa-Fabre, impact du numérique sur la justice,
vo 2, oct. 2024, IERDJ
45
Document pour consultation publique: Lignes directrices de l'UNESCO pour l'utilisation des systèmes
d'IA dans les cours et tribunaux - UNESCO Bibliothèque Numérique
46
Voir l’outil HUDERIA d’analyse de l’impact des systèmes d’IA sur les droits fondamentaux : HUDERIA
: Nouvel outil pour évaluer l'impact des systèmes d'IA sur les droits humains - Portal

développement et de l’utilisation de ce SIA, en termes de consommation d’énergie et
d’utilisation des ressources47.

L’analyse de ce critère impliquera donc d’examiner notamment l’efficacité énergétique
des algorithmes utilisés, la possibilité ou non de s’appuyer sur une IA frugale, la quantité
de données nécessaires à l’entraînement des modèles algorithmiques, ainsi que le volume
et la fréquence des données traitées en production48. Il importera donc de mettre en
balance les bénéfices attendus de l’IA et les coûts environnementaux induits49.

La possible utilisation d’IA frugale pour atteindre les objectifs définis par les cas d’usage
constituera ainsi un indicateur positif de soutenabilité environnementale du projet50.
Certains cas d’usage nécessiteront toutefois de s’appuyer sur des modèles à l’état de l’art
et plus énergivores, ce qui induira un coût énergétique et environnemental plus important.

Ce critère peut donc être décliné, à l’état de l’art, en répondant aux questions suivantes :
le cas d’usage identifié nécessite-t-il de recourir à un LLM ou une technologie d’IA
énergivore ? Quelle sera la quantité de données utilisées pour l’entraînement ? Sur quelle
quantité de données le modèle a-t-il vocation à s’appuyer en production ? A quel volume
de requêtes/d’utilisateurs le modèle devra-t-il faire face ?

Note              Signification

0                 Le SIA repose sur des algorithmes extrêmement gourmands en ressources
et/ou une quantité de données d’entrainement excessive

1                 Le SIA utilise des algorithmes relativement gourmands en ressources et/ou
une quantité de données d’entrainement importante

2                 Le SIA peut reposer sur des modèles relativement frugaux et une quantité de
données raisonnable

3                 Le SIA fonctionne de manière optimale en s’appuyant sur une IA frugale et
requiert une quantité raisonnable de données d’entrainement.

47
Des réflexions ont déjà été engagées par les pouvoirs publics sur ce sujet au travers notamment du
référentiel général pour l’IA frugale publié en juin 2024 par l’AFNOR et le ministère de la transition
écologique
48
Voir The Shift Project, Synthèse de l’audition du 12 octobre 2017 par la Mission Villani – IA, «
Intelligence Artificielle, Numérique et Environnement » 5 novembre 2017 (Le Shift auditionné par la
Mission Villani sur l’Intelligence artificielle – The Shift Project).
49
V. Étude du Conseil d'État, Intelligence artificielle et action publique : construire la confiance, servir la
performance, adoptée en assemblée générale plénière le 31 mars 2022, p. 127.

Section 2 – Critères juridiques

§ 1 – Mise en conformité des SIA à la règlementation IA

Ce critère tient compte du poids des obligations qui pèseront sur la Cour de cassation en
tant que fournisseur d’IA51.

Le système de classification par risque du règlement (UE) 2024/1689 du 13 juin 2024
module en effet la rigueur et l’étendue de ces obligations en fonction de la catégorie à
laquelle appartient le SIA étudié52. Le règlement IA distingue en effet trois grandes
catégories de SIA : les IA prohibées, les IA à haut risque et les IA à risque limité53. A
défaut d’intégrer l’une de ces trois catégories, les SIA développés intègrent une catégorie
résiduelle pouvant se soumettre volontairement aux obligations prévues par le règlement.

L’économie générale du règlement IA peut ainsi être résumée schématiquement de la
manière suivante :

51
Lors de son audition du 19 décembre 2024, M. Samir Merabet a indiqué que le règlement sur
l’intelligence artificielle permet d’avoir une bonne visibilité sur l’état du droit actuel et à venir en matière
de développement de systèmes d’IA. Il souligne toutefois que le texte du RIA est très général et n’est pas
pensé pour l’implémentation de SIA dans le domaine de la justice.
52
V. Y. Meneceur, Intelligence artificielle – Garantir les droits humains, la démocratie et l’Etat de droit
à l’ère de l’intelligence artificielle – Les ambitions croisées du règlement sur l’« IA » de l’UE et de la
convention-cadre du Conseil de l’Europe, La Semaine juridique – Edition Générale, n°6, 10 février 2025,
doctr. 201.
53
Les SIA, à risques limités, soumis à une obligation de transparence sont énumérés par l’article 50 du
règlement IA. Cette obligation de transparence a principalement pour objet d’informer le public utilisateur
direct ou indirect du SIA du recours à l’IA dans la génération de contenus ou le traitement de données.

Par principe, les SIA ayant vocation à être utilisés pour l’administration de la justice
appartiennent à la catégorie des IA à haut risque selon les termes du considérant 61 du
règlement IA55 et de son article 6 § 2 (par renvoi à l’annexe III).

Aux termes de l’annexe III, §8 - a, sont réputés SIA à haut risque, « les systèmes d’IA
destinés à être utilisés par les autorités judiciaires ou en leur nom, pour les aider à
rechercher et à interpréter les faits ou la loi, et à appliquer la loi à un ensemble concret
de faits, ou à être utilisés de manière similaire lors du règlement extrajudiciaire d’un
litige. »

Toutefois, et par exception, l’article 6 § 3 précise que « par dérogation au paragraphe 2,
un système d’IA visé à l’annexe III n’est pas considéré comme étant à haut risque
lorsqu’il ne présente pas de risque important de préjudice pour la santé, la sécurité ou
les droits fondamentaux des personnes physiques, y compris en n’ayant pas d’incidence
significative sur le résultat de la prise de décision. »

54
Schéma extrait de l’étude de Yannick Meneceur magistrat, maître de conférences associé à l'université
de Strasbourg et responsable d'études et de recherches associé à l'IERDJ – « Garantir les droits humains,
la démocratie et l'État de droit à l'ère de l'intelligence artificielle - Les ambitions croisées du règlement
sur l'« IA » de l'UE et de la convention-cadre du Conseil de l'Europe »- La Semaine Juridique Edition
Générale n° 6, 10 février 2025
55
Considérant 61 : « Certains systèmes d’IA destinés à être utilisés pour l’administration de la justice et
les processus démocratiques devraient être classés comme étant à haut risque, compte tenu de leur
incidence potentiellement significative sur la démocratie, l’état de droit, les libertés individuelles ainsi que
le droit à un recours effectif et à accéder à un tribunal impartial. En particulier, pour faire face aux
risques de biais, d’erreurs et d’opacité, il convient de classer comme étant à haut risque les systèmes d’IA
destinés à être utilisés par une autorité judiciaire ou pour le compte de celle-ci pour aider les autorités
judiciaires à rechercher et à interpréter les faits et la loi, et à appliquer la loi à un ensemble concret de
faits. »

Tel est le cas lorsque « Le système d’IA est destiné à accomplir une tâche procédurale
étroite » ou est « destiné à améliorer le résultat d’une activité humaine préalablement
réalisée », « à détecter les constantes en matière de prise de décision ou les écarts par
rapport aux constantes habituelles antérieures et n’est pas destiné à se substituer à
l’évaluation humaine préalablement réalisée, ni à influencer celle-ci, sans examen
humain approprié » ou encore à « exécuter une tâche préparatoire en vue d’une
évaluation pertinente aux fins des cas d’utilisation visés à l’annexe III. »

A titre d’exemple, le considérant 61 du préambule donne une illustration concrète des
dérogations visées à l’article 6 § 3 en précisant que « la classification des systèmes d’IA
comme étant à haut risque ne devrait cependant pas s’étendre aux systèmes d’IA destinés
à être utilisés pour des activités administratives purement accessoires qui n’ont aucune
incidence sur l’administration réelle de la justice dans des cas individuels, telles que
l’anonymisation ou la pseudonymisation de décisions judiciaires, de documents ou de
données, la communication entre membres du personnel ou les tâches administratives .»

Ainsi, les SIA ne présentant pas de risque d’atteinte aux droits fondamentaux des
personnes physiques, sans incidence significative sur le résultat de la prise de décision ou
destinés par exemple à l’accomplissement de tâches procédurales étroites pourront être
soumis à des obligations de transparence et de documentation restreintes56.

A l’inverse, l’appartenance des SIA envisagés à la catégorie des IA à haut risque
supposera que la Cour de cassation, en qualité de fournisseur d’IA, justifie du respect
d’obligations de conformité et de gestion des risques, d’information et de transparence à
l’égard des usagers ou encore d’enregistrement auprès des autorités nationales
compétentes57.

Il semblerait donc, suivant une première analyse, que des outils de jurimétrie ou d’aide à
la rédaction par de l’IA générative par exemple relèveraient des SIA à haut risque. A
l’inverse, d’autres types d’outils, comme la transcription de voix vers du texte, la
traduction et l’interprétation, la pseudonymisation de textes, le résumé de texte, hors
pièces de procédure, ou l’orientation automatisée de courriers électroniques ne paraissent
pas relever des dispositions les plus contraignantes du règlement IA. Les moteurs de
recherche juridique paraissent aussi à exclure du champ des prévisions, dès lors qu’ils se
limitent à présenter la liste de divers textes correspondant à des critères abstraits. Ces
analyses provisoires devront être revues en tout état de cause à la lumière des lignes

56
Voir Commission européenne pour l’efficacité de la justice (CEPEJ), Charte éthique européenne
d’utilisation de l’intelligence artificielle dans les systèmes judiciaires et leur environnement, adoptée lors
de la 31e réunion plénière de la CEPEJ (Strasbourg, 3-4 décembre 2018), Conseil de l’Europe, février 2019,
p. 26-27.
57
V. Étude du Conseil d'État à la demande du Premier ministre, Intelligence artificielle et action publique
: construire la confiance, servir la performance, adoptée en assemblée générale plénière le 31 mars 2022,
p. 200.

directrices qui seront publiées par la commission européenne au plus tard le 2 février
202658.

Cette analyse conduit d’ores-et-déjà à constater que le périmètre des IA à haut risque
pourrait s’avérer assez limité compte tenu des exceptions prévues par le règlement.

Selon que les systèmes d’IA entrent ou non dans la catégorie des IA à haut risque, le poids
des obligations à respecter et du formalisme auquel devra se soumettre la Cour n’est pas
neutre et pèsera sur les ressources humaines mobilisées pour le développement, la mise
en production comme le suivi des SIA59.

Ce critère peut donc être décliné en s’appuyant sur les questions suivantes : le SIA
envisagé est-il susceptible d’être qualifié d’IA à haut risque ? D’IA à usage général ? A
risque minime ?

Note             Signification

0                Le SIA entre dans la catégorie des exceptions prévues aux IA prohibées

1                Le SIA entre dans la catégorie des IA à haut risque et pourrait avoir une
influence majeure sur le processus décisionnel

2                Le SIA entre dans la catégorie des IA à haut risque

3                Le SIA entre dans la catégorie des IA à risque minime hors champs du
règlement IA

§ 2 – Mise en conformité avec la règlementation sur les données
personnelles

En ce qui concerne le RGPD, le groupe de travail rappelle qu’il est applicable à tout
traitement de données à caractère personnel. Les données issues d’une procédure
judiciaire sont en principe des données personnelles, sauf à avoir été anonymisées au sens
du RGPD, ce qui suppose qu’elles ne se rapportent plus à une personne identifiée ou
identifiable. A cet égard, il est important de souligner que le simple fait d’occulter les
éléments les plus directement identifiants (noms, prénoms, adresses…) d’un document

58
Article 6§5 du règlement IA, après consultation du Comité européen de l’intelligence artificielle (ci-après
dénommé «Comité IA»), et au plus tard le 2 février 2026, la Commission fournit des lignes directrices
précisant la mise en œuvre pratique du présent article, conformément à l’article 96, assorties d’une liste
exhaustive d’exemples pratiques de cas d’utilisation de systèmes d’IA qui sont à haut risque et de cas
d’utilisation qui ne le sont pas.
V. Étude du Conseil d'État, préc., p. 186.

ne constitue pas une anonymisation de ce document mais une simple pseudonymisation
qui n’a pas pour effet de rendre inapplicable le RGPD. C’est la raison pour laquelle,
comme évoqué supra, un soin particulier doit être apporté à ne transmettre aucune
information contenant des données personnelles à un tiers sans s’assurer de la conformité
du traitement de données par ce tiers, ce qui peut supposer notamment l’établissement
d’une convention de sous-traitance au sens du RGPD et un haut niveau de sécurité des
systèmes d’information.

De manière générale, l’utilisation de données personnelles, à l’exception des données
contenues dans les décisions mises en open data et dont l’utilisation est autorisée par les
dispositions de la loi n° 78-17 du 6 janvier 1978 (loi informatique et libertés), aura un
impact fort sur la complexité de conformité associée à un projet d’IA, en particulier en ce
qui concerne l’hébergement des données.

Ce critère évalue l’impact de la mise en place des SIA étudiés sur les obligations relatives
à la protection des données personnelles qui incomberont à la Cour de cassation, en tant
que responsable de traitement et potentiellement fournisseur d’IA. Il ne s’agit pas ici
d’aborder la question de la conformité de ces SIA à la réglementation applicable en
matière de protection des données, qui constitue un prérequis, mais de définir
l’importance des mécanismes à mettre en place en interne pour assurer cette conformité60.

Le RGPD et la loi informatique et libertés modifiée imposent des exigences spécifiques
en matière de collecte, de traitement, de conservation et de sécurité des données
personnelles dont l’essence a déjà pu être évoquée précédemment. L’utilisation de
systèmes d’IA, en particulier ceux s’appuyant sur des volumes importants de données,
peut dès lors soulever des questions complexes en matière de protection des données61.

Ainsi, les SIA traitant des données personnelles de manière limitée, avec des mesures de
minimisation et de pseudonymisation efficaces, et sans impact significatif sur les droits
et libertés des personnes concernées, pourraient être soumis à des obligations allégées. Il
s’agit notamment des projets s’appuyant sur des données ouvertes et peu sensibles
(travaux parlementaires, textes législatifs)62.

A l’inverse, les SIA traitant des données sensibles potentiellement intègres sont soumis à
des processus de contrôle et de suivi rigoureux et nécessiteront parfois la réalisation
d’analyses d’impact sur la protection des données (AIPD)63.

Le niveau d’effort requis pour assurer la conformité avec la réglementation en matière de
protection des données personnelles aura un impact direct sur les ressources humaines,

60
Commission européenne pour l’efficacité de la justice (CEPEJ), Charte éthique européenne d’utilisation
de l’intelligence artificielle dans les systèmes judiciaires et leur environnement, adoptée lors de la 31e
réunion plénière de la CEPEJ (Strasbourg, 3-4 décembre 2018), Conseil de l’Europe, février 2019, p. 60.
61
V. Étude du Conseil d'État à la demande du Premier ministre, Intelligence artificielle et action publique
: construire la confiance, servir la performance, adoptée en assemblée générale plénière le 31 mars 2022,
p. 169

financières et techniques à mobiliser pour le développement, le déploiement et la
maintenance des SIA.

Ce critère peut donc être décliné en s’appuyant sur les questions suivantes : le SIA traite-
t-il des données personnelles ? Si oui, quelles sont les catégories de données concernées
et leur niveau de sensibilité ? Quelles sont les mesures à mettre en place pour garantir le
respect des principes du RGPD (minimisation, limitation des finalités, transparence,
sécurité...) ? Une AIPD est-elle nécessaire ?

Note             Signification

0                Il existe un risque majeur de non-conformité au RGPD

1                Le SIA traite des données personnelles sensibles non disponibles en open data

2                Le SIA traite des données personnelles sensibles contenues dans les décisions
de justice publiées en open data

3                Le SIA ne traite pas de données personnelles sensibles

Section 3 – Critères fonctionnels

§ 1 – Gain de qualité

Le gain de qualité attendu d’un système d’IA doit être évalué à l’aune du travail
préexistant de l’humain assisté des outils de recherche actuellement déployés au sein de
la Cour de cassation64.

La prise en compte de la pertinence d’un cas d’usage au travers de ce prisme qualitatif
supposera donc de mettre en relation la qualité actuelle des travaux effectués par les
magistrats, juristes et fonctionnaires de la Cour de cassation avec les résultats susceptibles
d’être générés par l’IA.

La capacité de l’IA à accomplir une tâche qui n’était pas exécutable humainement, en
raison du volume des données en présence par exemple, constitue nécessairement une
amélioration qualitative. Il en va de même de la capacité de la Cour de cassation à détecter
des contentieux et à organiser des audiences thématiques.

64
Lors de son audition le 14 novembre 2024, Me Kami Haeri a souligné que l’intelligence artificielle doit
être abordée comme un outil de performance par les structures qui l’incorporent.

A l’inverse, la génération de contenus sériels standardisés ou de qualité moyenne
permettant au magistrat, juriste ou membre du greffe de disposer d’une première version
de travail ne peut être regardée en soi comme améliorant la qualité des productions en
présence mais plutôt l’efficacité d’un processus préexistant65.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : la mise en place du SIA correspond-elle à une
activité humaine préexistante ? Si oui, les résultats attendus sont-ils plus pertinents que
ceux fournis par les outils actuels ? Plus exhaustifs ?

Note             Signification

0                L’utilisation du SIA n’aura pas d’impact sur la qualité des travaux

1                L’utilisation du SIA améliorera légèrement la qualité des travaux

2                L’utilisation du SIA améliorera significativement la qualité des travaux

3                L’utilisation du SIA améliorera fortement la qualité des travaux

§ 2 – Gain d’efficacité

Le gain d’efficacité apporté par un système d’IA au sein de la Cour de cassation doit être
évalué en considérant le temps et les ressources actuellement nécessaires aux magistrats,
juristes et fonctionnaires pour accomplir leurs tâches, en utilisant les outils à leur
disposition66.

L’analyse de ce gain d’efficacité impliquera donc de comparer les processus de travail
existants, incluant les délais et les ressources mobilisées, avec les améliorations
potentielles offertes par l’IA en termes de rapidité d’exécution, d’automatisation des
tâches répétitives ou de réduction des coûts67.

La capacité de l’IA à traiter un volume important de dossiers ou à effectuer des recherches
documentaires complexes en un temps considérablement réduit constitue une

65
V. Rapport d'information de Mmes Marie-Pierre de La Gontrie et M. Christophe-André Frassa, fait au
nom de la commission des lois, L'intelligence artificielle et les professions du droit, Sénat, 18 décembre
2024, p. 36.
66
Ibid.
67
Lors de l’audition des membres de la Cour d’appel de Paris concernant leurs travaux sur l’intelligence
artificielle du 17 décembre 2024, M. Nicolas Dupont-Frugier a indiqué que le temps de rédaction actuel
des décisions de justice par les magistrats est une difficulté quotidienne qui paraissait insolvable avant
l’avènement des systèmes d’IA.

amélioration d’efficacité manifeste. La qualité de la donnée générée sera en revanche
probablement plus faible compte tenu de la complexité des tâches à effectuer.

À l’inverse, la simple automatisation de tâches administratives ou la génération de
documents standardisés qui se substituent à des systèmes préexistants de trames, bien
qu’utiles, ne représentent pas nécessairement un gain d’efficacité significatif si elles
n’entraînent pas une réduction substantielle du temps de travail des personnels ou une
optimisation des ressources.

Ce critère peut donc être décliné en s’appuyant sur les questions suivantes : l’IA permet-
elle de réaliser plus rapidement les tâches existantes ? Permet-elle de traiter un volume
de dossiers plus important avec les mêmes ressources ? Automatise-t-elle des tâches
répétitives, libérant ainsi du temps pour des activités à plus forte valeur ajoutée ?68

Note            Signification

0               Le SIA ne génère aucun gain de temps

1               Le SIA génère un gain de temps faible

2               Le SIA génère un gain de temps significatif

3               Le SIA génère un gain de temps très important

Chapitre 2 – Présentation des critères d’évaluation
techniques et économiques

L’analyse des critères techniques retenus par le groupe de travail s’appuie en partie sur
l’expérience acquise par la Cour de cassation pour la mise en production des systèmes
d’IA conçus par le laboratoire innovation du SDER à savoir la préorientation automatique
et la pseudonymisation des décisions de justice.

Elle distingue les critères purement techniques en lien avec la faisabilité scientifique du
projet, des critères économiques relatifs au coût d’entrainement, de déploiement, de mise
en production et d’entretien des SIA.

Le développement et la mise en œuvre de projets d’IA, en particulier fondé sur de
l’apprentissage automatique, reposent sur la mobilisation des ressources suivantes :

68
V. Gouvernement, Rapport de la commission de l’intelligence artificielle, IA : notre ambition pour la
France, mars 2024, p. 81

-       Des experts métiers en mesure d’orienter la conception et la réalisation du
produit ;
-       Des experts techniques en mesure d’en assurer la mise en œuvre, en particulier
des data scientists ;
-       Des données à exploiter et le cas échéant des annotateurs pour préparer la donnée
afin d’entraîner un algorithme d’apprentissage automatique ;
-       De la puissance de calcul, nécessaire aux phases d’entraînement des algorithmes
d’apprentissage automatique, ainsi qu’aux phases dites d’inférence pour leur exploitation.

La Cour de cassation dispose d’ores et déjà d’une équipe composée de deux data
scientists et de puissance de calcul, installée sur ses serveurs et dédiée aux applications
d’intelligence artificielle.

Toutefois, les équipes internes telles qu’elles sont actuellement constituées pourraient
nécessiter des renforts pour la mise en œuvre de nouveaux projets.

De même, de la puissance de calcul supplémentaire serait nécessaire, en particulier pour
la mise en œuvre de projets qui reposeraient sur de larges modèles de langage (voir
Annexe 1 : présentation des larges modèles de langage).

La puissance de calcul nécessaire au développement et au déploiement des projets peut
être obtenue en souscrivant des services d’informatique en nuage (cloud computing), avec
des contraintes supplémentaires, notamment de coût, si des données protégées doivent y
être exploitées. Elle peut également être déployée sur les serveurs de la Cour de cassation,
ce qui paraît, en l’état, la solution la plus économique permettant de répondre à l’ensemble
des obligations de conformité pour le traitement de données protégées. La puissance de
calcul nécessaire à des phases d’entraînement peut également être recherchée dans le
cadre de partenariats avec des laboratoires de recherche.

A cet égard, il convient de préciser que la Cour de cassation est partenaire du Sorbonne
Cluster for Artificial Intelligence et que ce partenariat peut ouvrir des possibilités d’accès
à une forte puissance de calcul ainsi qu’apporter des ressources en data science. D’autres
partenariats avec des universités publiques comme avec des acteurs institutionnels, voire
avec d’autres professions du droit, pourraient être également envisagés.

Section 1 – Critères techniques

§ 1 – Disponibilité de la donnée

La question de la disponibilité de la donnée apparait primordiale. Les outils d’IA reposant
sur de l’apprentissage automatique (machine learning) nécessitent de grandes quantités
de données, idéalement de bonne qualité69.

Pour illustration, l’algorithme de pseudonymisation des décisions de justice a été entraîné
sur 200 000 décisions de justice pour qu’il assimile le langage juridique français utilisé
dans les décisions de justice. Il a ensuite été entraîné sur une dizaine de milliers de
décisions annotées, c’est-à-dire dans lesquelles avaient été identifiées des entités d’intérêt
(personnes physiques, personnes morales, adresses, etc.)

Il est donc important d’avoir accès techniquement (c’est-à-dire d’être en mesure
d’accéder aux données) et légalement (avoir le droit d’utiliser ces données) à de larges
quantités de données70.

La donnée n’est toutefois pas forcément disponible sous une forme exploitable. Il faut
parfois l’extraire (des mémoires ampliatifs au format PDF dans le cadre de la
préorientation par exemple), la filtrer, la transformer, l’agréger.

Enfin, il est souvent nécessaire d’annoter la donnée pour qu’elle puisse être utilisée pour
une tâche spécifique. Cette annotation peut être réalisée par IA (en combinant un
ensemble de règles issues des processus métier). Elle peut également nécessiter un travail
d’annotation humain dédié souvent très long ou encore s’appuyer sur des données déjà
enrichies lorsque l’IA a notamment vocation à remplacer ou assister l’humain dans une
tâche (le traitement des mémoires ampliatifs et leur attribution aux différentes chambres
est ainsi effectué par le SDER depuis près de 20 ans).

Le point central associé au critère de disponibilité de la donnée est donc de savoir avec
quelle facilité il est possible d’accéder à une donnée de qualité utilisable pour entraîner
un algorithme de machine learning.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : la donnée existe-t-elle ? Faut-il des autorisations
pour y accéder et l’utiliser ? Faut-il la retravailler/la filtrer/l’agréger ? Faut-il l’annoter ?
Si oui, a-t-on besoin d’annotateurs experts ?

Note             Signification

0                La donnée ne serait disponible qu’avec l’accord d’une tierce partie.

69
Lors de l’audition des membres de la CEPEJ du 18 décembre 2024, M. Matthieu Quiniou a insisté sur
l’importance de disposer d’une base de données de qualité et bien structurée afin de travailler sur des
systèmes d’intelligence artificielle analytiques ou génératifs.
70
Lors de l’audition des membres du parquet général de la Cour d’appel de Paris concernant leurs travaux
sur l’intelligence artificielle du 17 décembre 2024, M. Nicolas Dupont-Frugier a donné l’exemple de la
qualité insuffisante de la numérisation des procès-verbaux qui empêche la production de synthèses, ce pour
illustrer les conséquences potentielles d’une mauvaise disponibilité de la donnée.

1                La donnée est disponible et nécessite d’importants travaux de
transformation/d’annotation.

2                La donnée est disponible et nécessite des travaux de
transformation/d’annotation.

3                La donnée est utilisable telle quelle.

§ 2 – Preuve de faisabilité

Pour estimer la faisabilité d’un projet d’apprentissage automatique, il est important de
connaitre l’état des recherches engagées sur ce même sujet ou des sujets similaires par
d’autres institutions, administrations, laboratoires de recherche ou acteurs privés71.

Le milieu de l’IA et de l’apprentissage automatique est en effet un milieu relativement
ouvert, sur lequel différents acteurs communiquent régulièrement. De nombreux modèles
pré-entrainés ou non sont rendus disponibles chaque jour, améliorant les performances de
l’état de l’art sur des tâches spécifiques avec des jeux de données de référence.

En conséquence, la production scientifique et industrielle autour d’une problématique
apparait comme un bon indicateur de faisabilité d’un projet d’apprentissage automatique.
En d’autres termes, si peu de chercheurs ou d’entreprises se sont penchés sur un sujet et
ont proposé des solutions, cela nécessitera plus de ressources et de temps de
développement72.

Ainsi, l’algorithme de pseudonymisation des décisions de justice est un algorithme de
reconnaissance d’entités nommées fondé actuellement sur des modèles de langages
entraînés par l’INRIA et affinés par la Cour. L’algorithme de préorientation est lui fondé
sur un algorithme de classification assez classique (TF-IDF73). Ces deux tâches relèvent
de problématiques très connues de la recherche en intelligence artificielle (citées
respectivement 1 600 et 6 000 fois sur Google Scholar en janvier 2025).

Il paraît donc important d’estimer la faisabilité d’un projet d’apprentissage automatique
en identifiant s’il existe des productions scientifiques en attestant. Une autre preuve de
faisabilité serait aussi la mise en place de dispositifs similaires dans des institutions
publiques ou privées.

71
Lors de son audition du 11 décembre 2024, M. Thomas Lyon-Caen a indiqué que la qualité des systèmes
d’intelligence artificielle est souvent corrélée à la taille du marché dans lequel ils s’inscrivent.
72
Lors de son audition du 8 janvier 2025, M. Arno Amabile a précisé que le développement de systèmes
d’intelligence artificielle spécialisés doit passer par la mise à disposition des innovateurs de modèles sur
lesquels ils pourront itérer, créer leur propre produit, ce à un coût moindre.
73
Le TF-IDF (de l'anglais term frequency-inverse document frequency) est une méthode de pondération
souvent utilisée en recherche d'information et en particulier dans la fouille de textes.

De plus, une large production scientifique et industrielle sur une problématique donnée
assure plus fortement de trouver des briques déjà existantes et dont le code informatique
et les modèles sont accessibles publiquement, ce qui accélérerait le développement d’un
projet. C’est aussi la garantie de l’existence d’une communauté d’acteurs qui peuvent être
des ressources pour le projet.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : existe-t-il des solutions connues ? Dans le milieu
public, privé, dans des documents de recherche ? Est-ce une problématique identifiée ?
Existe-t-il des solutions ouvertes ?

Note            Signification

0               Le problème ou une variante n’est pas résolu dans la littérature scientifique.

1               La littérature scientifique montre la difficulté de réaliser ce genre de projet.

2               Il existe des solutions ouvertes et de nombreux articles prouvant la faisabilité
du projet.

3               Il s’agit d’une problématique techniquement simple.

Section 2 – Critères économiques

§ 1 – Temps de ressources en science de la donnée

Le temps de développement désigne ici le temps de travail nécessaire aux data scientists
dans le cadre d’un projet d’apprentissage automatique/IA. Plus le projet sera complexe,
plus il risque d’impliquer un temps de développement long.

Le travail des data scientists peut ainsi être segmenté de la manière suivante :

1. Cadrage du projet
2. Acquisition de la donnée
3. Transformation de la donnée
4. Analyse de solutions existantes (« benchmark »)
5. Adaptation des solutions (ré-entraînement, adaptation des modèles) ou
développement d’un modèle ad hoc (« from scratch »)
6. Évaluation des solutions trouvées
7. Mise en place d’une interface ou d’un processus automatique de traitement

8. Suivi de l’outil et amélioration/adaptation si nécessaire

Ces étapes ne sont cependant pas strictement séquentielles, elles peuvent être
parallélisables ou nécessiter un processus itératif.

Comme explicité au travers des deux premiers critères, les étapes de transformation de la
donnée et d’adaptation de solutions existantes peuvent être chronophages. Les étapes de
veille et d’auto-formation sont aussi non négligeables dans le processus.

A titre d’exemple, la solution de pseudonymisation des décisions de justice a nécessité
10 mois de travail de deux data scientists, de l’analyse des modèles adéquats, à la mise
en production du moteur en passant par l’exploitation des données annotées et non
annotées. Aujourd’hui, un ré-entraînement du modèle peut nécessiter jusqu’à un mois de
travail.

La question du temps de développement est un des principaux facteurs de limitation des
projets.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : la donnée nécessite-t-elle beaucoup de
transformations ? Est-il possible d’utiliser des briques déjà existantes ? Faut-il ré-
entraîner le modèle ? Si oui, peut-on se contenter de l’affiner ? Une formation des équipes
internes sera-t-elle nécessaire ?

Note          Signification

0             Le projet nécessiterait de faire appel à un nombre conséquent de data
scientists pendant une très longue période de temps.

1             Le projet peut être réalisé par deux data scientists en deux ans.

2             Le projet peut être réalisé par deux data scientists en moins d’un an.

3             Le projet peut être réalisé par deux data scientists en moins de six mois.

§ 2 – Temps de ressources métiers

Comme indiqué à l’occasion de l’examen du critère précédent, le temps de
développement technique d’un projet d’IA inclut des étapes de cadrage du projet, de
transformation des données et d’évaluation des solutions trouvées. Si les data scientists
sont impliqués dans ces étapes, ils répondent à des problématiques métier dont les
magistrats, greffiers et autres personnels de la Cour ont seuls la maîtrise. Les experts
« métiers » possèdent en effet un savoir juridique et pratique dont ne disposent pas les
experts techniques.

L’implication du métier dans le projet, à presque chaque étape de celui-ci, est donc
primordiale pour ne pas s’éloigner des problématiques qu’essaie de résoudre la solution
mise en place. C’est pourquoi le critère de disponibilité de la donnée évoqué
précédemment tient notamment compte de la possibilité d’avoir recours à une annotation
manuelle de celle-ci par les experts « métiers » qui, étant les destinataires finaux des outils
développés, sont par ailleurs les mieux à même d’évaluer la pertinence et performance de
la solution proposée.

Dans le cadre de la préorientation automatique, ce sont les experts « métiers » qui ont
indiqué aux data scientists quelles parties du mémoire ampliatif étaient pertinentes pour
la préorientation, évitant de prendre en compte tout le document et allégeant ainsi
l’architecture du modèle. Pour l’algorithme de pseudonymisation, ce sont des agents de
la cellule d’anonymisation qui ont annoté les décisions de justice.

L’absence d’implication suffisante du métier est régulièrement citée lors de conférences
spécialisées en IA comme une cause d’échec des projets d’apprentissage automatique ou
d’IA. Un tel projet ne peut se faire sans l’implication du métier qui doit l’irriguer en
permanence et qui peut aussi être impliqué sur des tâches chronophages d’annotation ou
d’évaluation des solutions.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : de quel niveau d’implication a-t-on besoin de la part
du métier ? A-t-on besoin simplement d’implication ponctuelle ? A-t-on besoin d’une
longue phase d’annotation/d’évaluation des solutions proposées ?

Note          Signification

0             Le projet nécessiterait une charge sur le personnel incompatible avec le
fonctionnement de la Cour.

1             Le projet nécessite une équipe de personnels de la Cour dédiée pendant une
grande partie de leur temps.

2             Le projet nécessite un ou deux personnels de la Cour à temps plein ou pendant
une grande partie de leur temps.

3             Le projet nécessite l’intervention ponctuelle de personnels de la Cour.

§ 3 – Autres ressources de développement

La Cour de cassation possède actuellement de nombreuses ressources internes pour
assurer le développement des projets d’IA.

Outre le temps et les compétences des data scientists et experts « métiers », il est
cependant nécessaire de prendre en compte la nécessité de recourir à d’autres ressources
techniques.

Certaines de ses ressources sont également disponibles à la Cour. Le laboratoire
d’innovation compte en effet des développeurs front/back (parties visibles et non visibles
des systèmes informatiques) ou ingénieurs Devops (en charge de mettre à disposition les
ressources matérielles (hardware) aux applications (software). Toutefois, lorsqu’un outil
propose une interface à des utilisateurs, il est important de se reposer sur des designers
UI (User Interface : interface utilisateurs) et/ou UX (User Experience : expérience
utilisateurs) qui permettront de donner un outil ergonomique, utilisable et répondant bien
aux besoins des utilisateurs finaux.

Lors du développement du logiciel de relecture des décisions pseudonymisées LABEL,
un soutien UX/UI designer a été sollicité afin d’adapter l’interface aux besoins des agents
annotateurs. Par ailleurs, la pseudonymisation des décisions de justice est entièrement
soutenue par le travail des ingénieurs Devops du laboratoire innovation.

La Cour de cassation bénéficie en outre de sa propre direction des systèmes
d’information, ce qui constitue une opportunité, dès lors que l’intégration de SIA touche
au système d’information de la Cour lui-même, ce qui implique une mobilisation de cette
direction (spécification des besoins, développement des interfaces, intégration des
traitements de l’IA aux applications, infrastructure hébergeant les modèles, homologation
de sécurité, etc.) Une coordination des différentes équipes est par conséquent une
condition essentielle au succès de l’implantation de SIA à la Cour.

Il y a lieu également de prendre en compte les particularités liées à la sécurisation du
réseau informatique de la Cour et du ministère de la justice. Eu égard à la sensibilité des
données traitées à l’occasion de certains cas d’usage, la question de l’hébergement de
l’infrastructure en tout ou partie sur un cloud SecNumCloud, indépendamment du coût
associé à un tel hébergement, pourra nécessiter le recours à des partenaires extérieurs à la
Cour.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : a-t-on besoin de faire intervenir des ressources
externes ? Développeurs ? Ingénieurs Devops ? Designer UX ? Designer UI ? Ingénieurs
réseaux du ministère ? Consultant clouds ?

Note           Signification

0              Le projet nécessite l’intervention de très nombreuses ressources externes à la
Cour

1              Le projet nécessite l’intervention de ressources internes et externes à la Cour.

2              Le projet nécessite une intervention de ressources internes à la Cour

3              Le projet ne nécessite pas ou peu de ressources techniques (hors data science)

§ 4 – Puissance et temps de calcul pour l’entraînement des modèles

Les modèles d’IA les plus volumineux, reposant sur des LLM à plusieurs centaines de
milliards de paramètres, sont aujourd’hui très consommateurs de ressources, notamment
de calcul. Ces ressources sont un facteur limitant des projets d’IA.

Entraîner ou ré-entraîner un modèle d’IA nécessite de très nombreux calculs, en général
assez simples et parallélisables, mais qui s’appuient tout de même des architectures
reposant sur des GPU (Graphical Processing Unit : cartes graphiques).

L’algorithme de pseudonymisation fonctionne actuellement en exploitation sur une carte
graphique A40. Il prend ainsi 4 secondes pour chaque décision. A titre de comparaison,
sur un ordinateur personnel doté d’un CPU (Central Processing Unit), autrement dit unité
centrale de traitement, l’opération nécessite 50 minutes.

Certains modèles de langage sont si volumineux qu’ils ne peuvent être chargés sur des
architectures comme celle utilisée en ce moment à la Cour, encore moins entraînés ou ré-
entraînés. Si certaines tâches peuvent être traitées avec des modèles de taille moyenne à
petite, d’autres nécessitent, pour être à l’état de l’art, des modèles plus grands et donc
difficilement traitables dans l’état actuel des ressources de la Cour.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : quelles sont les tailles des modèles communément
utilisés pour répondre à cette tâche ? Combien de temps est nécessaire pour ré-entraîner
le modèle ? Peut-on le faire avec les ressources actuelles ?

Note            Signification

0               Le projet nécessite une puissance de calcul inaccessible.

1               Le projet nécessite une puissance de calcul accessible par un investissement
important dans des ressources matérielles ou l’accès l’extérieur à une forte
puissance de calcul (partenariat, cloud).

2               Le projet nécessite une puissance de calcul importante mais pouvant être
déployée sur l’environnement actuel de la Cour de cassation.

3               Le projet ne nécessite ni temps de calcul important, ni ressources
additionnelles.

§ 5 – Coût d’exploitation

Le coût d’exploitation associé à un système d’IA correspond aux frais de maintenance et
d’hébergement des modèle développés.

Comme vu au point précédent, les modèles d’IA nécessitent des architectures spécifiques
pour être entraînés. Ils nécessitent aussi une architecture ad hoc lors de la phase
d’exploitation (phase d’inférence), c’est-à-dire après la mise en production du modèle.
Cette architecture dépend de plusieurs facteurs : la taille du modèle, la fréquence
d’utilisation, la taille des données à traiter, les exigences de temps de réponse…74.

Ainsi, la conception d’un agent conversationnel accessible par l’ensemble des personnels
de la Cour nécessite qu’il soit en mesure de calculer très rapidement des réponses et
éventuellement de supporter une charge importante d’utilisateurs en même temps.

Au contraire, si l’on doit calculer les rapprochements (matériels et/ou intellectuels) entre
des pourvois incidents arrivés pendant la journée et les pourvois déjà déposés, ce calcul
peut être fait une fois, par exemple la nuit, ce qui permet de se détacher partiellement des
contraintes de temps en journée. Le modèle d’IA et sa potentielle interface nécessitent
aussi d’être maintenus en conditions opérationnelles et surveillés. Cela nécessite du temps
de travail des personnels techniques.

Enfin, l’algorithme doit être surveillé et ses performances mesurées. Si l’algorithme est
entraîné sur des données à un moment donné, il n’est pas rare que ces données évoluent
avec le temps. Pour ne pas affecter les performances de l’algorithme, il est important de
ré-entraîner régulièrement le modèle.

L’algorithme de pseudonymisation des décisions de justice est ainsi ré-entraîné
régulièrement pour prendre en compte les évolutions des sujets traités dans les décisions
et les nouvelles sources de données comme les tribunaux de commerce. En l’occurrence,
l’évolution de la rédaction des décisions de la Cour ainsi que l’intégration de nouvelles
sources de données affectent la performance de l’algorithme. Une campagne de ré-
entraînement prend un mois d’annotation et de calculs.

La question du coût et du temps de maintien en conditions opérationnelles n’est pas à
négliger car elle peut impliquer des besoins humains importants À cet égard, lors de leur
audition, les représentants de la CEPEJ ont mis en exergue la nécessité pour les
institutions publiques, notamment la Cour de cassation, de disposer de clouds souverains
pour l’hébergement de données et la mise à disposition de puissance de calcul à distance.

74
Lors de son audition du 8 janvier 2025, M. Arno Amabile a attiré l’attention sur le coût important associé
aux SIA génératifs qui s’appuient notamment sur les derniers modèles et sur la nécessité d’une réflexion
préalable sur la faisabilité des projets au regard de ces coûts.

Ce critère peut donc être décliné en s’appuyant sur une série de questions qui
détermineront la « note » à associer : combien coûte l’hébergement de la solution
choisie ? Quelles sont les exigences en termes de disponibilité ? Combien de temps faut-
il passer à maintenir l’outil ? A quelle fréquence faut-il ré-entraîner le modèle ?

Note        Signification

0           L’exploitation implique une charge très lourde en matériel et/ou personnel.

1           L’exploitation implique la prise en compte d’une charge lourde en matériel et/ou
personnel.

2           L’exploitation implique la prise en compte d’une charge supplémentaire limitée
en matériel et/ou personnel.

3           L’exploitation n’implique pas de charge matérielle et/ou personnelle
supplémentaire.

PARTIE 3
PRÉSENTATION ET EVALUATION DES CAS D’USAGE
IDENTIFIÉS

Le groupe de travail a identifié, au cours de ses travaux, trois grandes familles de cas
d’usage visant à l’exploitation ou l’analyse des écritures des parties, la recherche dans les
bases de données internes ou publiques de jurisprudence et de doctrine et l’aide à la
rédaction.

Ces familles reflètent le cycle de vie d’une affaire devant la Cour de cassation depuis le
dépôt du mémoire ampliatif jusqu’à la rédaction de la décision mettant fin à l’instance,
en passant par les travaux de recherches et de rédaction des travaux préparatoires qui
permettront d’éclairer les débats devant les chambres.

Il est cependant apparu au cours des travaux que certains cas d’usage identifiés ne
s’apparentaient pas spécifiquement à une de ces familles mais constituaient un socle
exploitable pour l’ensemble des projets abordés ou du moins un paramètre facilitant leur
développement. Ces cas d’usage dits « transversaux » seront donc abordés à titre
liminaire.

Par ailleurs, les cas d’usage propres à l’activité du greffe, qui présentent des spécificités,
seront évoqués séparément.

Chapitre 1 – Cas d’usage transversaux : structuration
et enrichissement des documents

Il s’agit, selon les cas, de définir la structure des documents en identifiant leurs différentes
parties, et de repérer les références aux textes législatifs ou réglementaires, à la
jurisprudence (judiciaire ou administrative, nationale ou internationale), à des articles ou
ouvrages de doctrine, et idéalement de les relier (par lien hypertexte) à la source à laquelle
il est fait référence ou d’intégrer directement le contenu de cette source lorsqu’elle est
disponible.

Ce cas d’usage peut s’appliquer à tout document (rapport, avis, décision, mémoire) et
pourrait être notamment un préalable à une meilleure exploitation des écritures, de la
jurisprudence contenue en base de données ainsi qu’à une aide à la rédaction des rapports
et avis, et subséquemment des décisions. Des applications pourraient être notamment
mises en service pour améliorer le moteur de recherche Judilibre, qui donne un accès
gratuit à l’ensemble de la jurisprudence mise à disposition en open data.

A titre d’illustration, le travail d’orientation des pourvois vers les chambres et leurs
sections réalisé par le SDER, comme celui d’orientation vers les différents circuits
procéduraux effectué au sein des chambres par les conseillers orientateurs, s’appuie sur
les écritures des parties et nécessite de prendre connaissance des textes normatifs cités au
soutien des moyens des parties.

Cette action impose souvent d’interroger le site Légifrance, ce qui, pris isolément, ne
représente pas une opération particulièrement complexe ni chronophage. Toutefois, la
charge de travail induite, et mécanique, doit être appréciée à l’aune des 13 500 affaires
dont est saisie annuellement la Cour de cassation à raison, a minima, en matière civile,
d’un mémoire ampliatif et d’un mémoire en défense, sauf rares cas, par affaire, et le plus
souvent de plusieurs références par mémoire.

➢ Evaluation du cas d’usage :

L’enrichissement des documents utilisés et générés par la Cour de cassation représenterait
un gain de qualité substantiel en ce qu’il permettrait d’en faciliter l’exploitation et la
lecture. La recherche de références jurisprudentielles ou textuelles par les membres de la
Cour de cassation constitue par ailleurs un exercice indispensable et chronophage, comme
cela a pu être rappelé précédemment.

En outre, ce travail d’identification des textes est de nature à simplifier la lecture des
travaux préparatoires, rapports et avis, et à en valoriser le contenu auprès des utilisateurs
internes ou externes à la Cour. Il est de nature à générer un gain de temps pour les
magistrats des chambres qui doit s’apprécier à l’aune du nombre de textes cités au sein
de ces travaux.

Pour autant, en ce qui concerne la référence aux textes normatifs, il convient de noter que
l’outil renverrait vers la version en vigueur qui ne sera pas nécessairement la version
applicable au litige. Il appartiendra à l’utilisateur de naviguer vers les différentes versions
applicables dans le temps.

Sur le plan éthique, l’enrichissement étant réalisé à partir d’un contenu fini et en utilisant
des références de jurisprudence ou de textes publiés, ce cas d’usage n’est pas de nature à
affecter les droits fondamentaux des justiciables et le cas d’usage reposerait sur une IA
frugale et un lot délimité de données d’entraînement. Compte tenu cependant de la
présence de nombreuses données personnelles au sein des documents à enrichir (rapports
et avis ou mémoires des parties), une attention particulière devra être accordée au respect
du RGPD dans le cadre de ce traitement.

Il s’agit enfin d’une problématique technique simple pouvant être mise en œuvre à moyen
terme (un an) par deux data scientists en s’appuyant sur les ressources de la Cour. La
complexité de ce projet dépendra cependant de l’étendue du périmètre des
enrichissements et de la variété des bases de données à interroger ou à intégrer.

Conciliation avec les droits fondamentaux                      3
Critères Ethiques
Développement durable : frugalité des algorithmes              3
Mise en conformité règlementation IA                           3
Critères Juridiques
Mise en conformité règlementation données personnelles         1
Critères Fonctionnels   Gain de qualité                                                3
Gain d'efficacité                                              3
Critères Techniques     Disponibilité de la donnée                                     2
Preuve de faisabilité technique                                3
Critères Economiques     Ressources en data science                                     2
Ressources métier                                              2
Autres ressources (Designer, Devops)                           2
Puissance et temps de calcul (entrainement)                    3
Coût d'exploitation                                            3

Chapitre 2- L’exploitation des écritures des parties

L’orientation et le traitement des pourvois entrant à la Cour de cassation repose sur un
travail intellectuel de première analyse du mémoire ampliatif et d’identification des
questions de droit posées.

Il se décompose ainsi en plusieurs phases d’identification des matières juridiques
concernées via une grille de « codes », de détection du caractère récurrent ou au contraire
nouveau de la question de droit, ainsi que d’une première analyse de la jurisprudence en
présence.

L’objectif des différentes phases de triage est aussi d’identifier matériellement la chambre
compétente, de définir la complexité, à première vue du dossier, afin de répartir la charge
de travail des conseillers rapporteurs, de proposer une formation de jugement adaptée aux
difficultés posées par le dossier et enfin de privilégier une organisation thématique des
audiences. Au sein de cette phase, l’exploitation des écritures des parties revêt une place
importante.

L’ensemble de ces objectifs constitue un terrain favorable à l’usage de l’IA et donne lieu
à des cas d’usage développés et évalués ci-dessous.

Pour la mise en œuvre de ces critères d’évaluation, le groupe de travail relève que les cas
d’usage de cette section nécessitent de s’appuyer sur les écritures intègres des parties, ce
qui crée nécessairement un facteur de risque au regard de la règlementation sur la
protection des données personnelles.

Par ailleurs, la plupart des cas d’usage envisagés n’est, a priori, pas susceptible d’affecter
le processus décisionnel, ce qui constitue un facteur facilitant le respect de la
règlementation sur l’IA.

Section 1 – Traitement des pourvois par le SDER

§ 1 – Orientation des mémoires ampliatifs

En matière civile, les pourvois font l’objet d’une orientation vers les chambres de la Cour
de cassation par le SDER dont les équipes de juristes, sous la direction de magistrats,
auditeurs, analysent les mémoires ampliatifs et renseignent les codes matières
correspondants.

Cette opération repose sur une nomenclature des affaires orientées (NAO) qui compte, à
l’instar de la nomenclature des affaires civiles (NAC) pour les juridictions du fond, plus
de 900 codes différents se rattachant à la nature des affaires. Chaque code est rattaché à
une section de chambre.

Cette orientation humaine est assistée par un algorithme de préorientation qui a déjà été
présenté dans le cadre de ce rapport. Elle représente malgré tout un temps de travail non-

négligeable estimée entre 25 et 40 % des équivalents temps plein travaillé des 12 juristes
présents au sein des bureaux miroirs des chambres civiles, commerciale et sociale.

Ce travail est contrôlé et enrichi au sein des chambres par les conseillers orientateurs.

En matière pénale, la question d’un choix d’orientation vers une chambre ne se pose pas.
Les dossiers sont orientés vers les différentes sections au terme d’une analyse humaine
reposant sur la nature des affaires.

L’amélioration du dispositif existant, afin de permettre l’orientation automatique des
pourvois, sans contrôle humain ou avec un contrôle humain allégé, vers les différentes
sections des chambres, pourrait constituer une opportunité.

➢ Evaluation du cas d’usage :

L’orientation réalisée actuellement par l’algorithme de préorientation est fiable à 90 %.
Cette analyse est contrôlée par les membres des bureaux de chambre du SDER qui
corrigent les erreurs marginales commises par le modèle et affectent aux pourvois, à cette
occasion, un code « Nomenclature des Affaires Orientées » (NAO).

Compte tenu du temps de travail précédemment évoqué des juristes des bureaux miroirs
des chambres civiles, commerciale et sociale que représente l’orientation humaine des
pourvois, l’automatisation totale de ce processus représenterait un gain substantiel de
productivité.

Si ce cas d’usage repose sur une technologie identifiée et frugale, il apparait cependant
qu’il se heurte à un obstacle technique en l’absence de données annotées en nombre
suffisant. La granularité de la NAO impose en effet de disposer de nouveaux jeux de
données, ce qui nécessiterait de mobiliser de manière importante des personnels de la
Cour pour entrainer le modèle en temps réel.

Conciliation avec les droits fondamentaux                    3
Critères Ethiques
Développement durable : frugalité des algorithmes            3
Mise en conformité règlementation IA                         3
Critères Juridiques
Mise en conformité règlementation données personnelles       1
Critères Fonctionnels   Gain de qualité                                              0
Gain d'efficacité                                            2
Critères Techniques     Disponibilité de la donnée                                   1
Preuve de faisabilité technique                              3
Critères Economiques     Ressources en data science                                   3
Ressources métier                                            0
Autres ressources (Designer, Devops)                         3

Puissance et temps de calcul (entrainement)              3
Coût d'exploitation                                      3

§ 2 – Pré-signalement automatique des pourvois

Le pré-signalement correspond à une opération réalisée par le SDER lors de la phase
d’orientation des mémoires ampliatifs vers les chambres.

Il s’appuie sur les consignes adressées par les chambres aux bureaux miroirs du SDER et
a pour objectif d’identifier les affaires répondant à certaines questions de droit qu’elles
posent. Les signalements sont adressés chaque mois. Cette opération est réalisée
humainement.

➢ Evaluation du cas d’usage :

Le pré-signalement des pourvois reposent sur une analyse humaine fine difficilement
reproductible par un SIA.

Par ailleurs, la variété de ces critères et leur évolution dans le temps supposerait de
recourir à un grand modèle de langage, coûteux et énergivore, ainsi que de mobiliser des
ressources techniques et métiers conséquentes.

La mission IA identifie par conséquent un risque majeur de dégradation de la qualité des
signalements s’ils devaient être réalisés par un SIA.

Critères Ethiques     Conciliation avec les droits fondamentaux                    3
Développement durable : frugalité des algorithmes            1
Mise en conformité règlementation IA                         3
Critères Juridiques
Mise en conformité règlementation données personnelles       1
Critères Fonctionnels   Gain de qualité                                              0
Gain d'efficacité                                            1
Critères Techniques     Disponibilité de la donnée                                   1
Preuve de faisabilité technique                              1
Critères Economiques     Ressources en data science                                   2
Ressources métier                                            1
Autres ressources (Designer, Devops)                         2
Puissance et temps de calcul (entrainement)                  1
Coût d'exploitation                                          1

Section 2 - Détection de connexité matérielle et intellectuelle

La recherche de connexité matérielle (identité de parties ou de décision attaquée) ou
intellectuelle (identité de la question de droit posée) au sein des mémoires ampliatifs
pendants devant la Cour de cassation est essentielle à la bonne administration de la justice.
Elle permet, en cas de connexité matérielle, la jonction d’affaire pour les instruire
ensemble, favorise, notamment pour les connexités intellectuelles, la tenue d’audiences
thématiques et permet de prévenir d’éventuelles divergences de jurisprudence.

L’état des applicatifs internes de la Cour de cassation et la qualité de données transmises
ne permettent toutefois pas une détection optimale de ces connexités qui relèvent par
ailleurs d’un travail essentiellement humain.

L’exploitation par IA des mémoires ampliatifs, éventuellement couplées à une
exploitation des décisions attaquées, permettrait ainsi d’affiner la connaissance de la Cour
des pourvois en cours d’examen. La détection des connexités est particulièrement
importante en ce qui concerne les litiges sériels.

Il n’est pas identifié d’impact négatif sur les droits fondamentaux lié à une assistance de
ces recherches de connexité par un SIA. En outre, le gain de qualité apparaît majeur.

§ 1 – Connexité matérielle

➢ Evaluation du cas d’usage :

La détection des connexités matérielles existant entre les pourvois pendants devant la
Cour constitue un cas d’usage simple en ce qu’il s’appuie sur des métadonnées de qualité
et des règles aisément définissables (identité des deux parties, identité de décision
attaquée…).

Il constitue ainsi un projet achevable à court terme, sous réserve de son intégration au
système d’information de la Cour de cassation.

Conciliation avec les droits fondamentaux                       3
Critères Ethiques
Développement durable : frugalité des algorithmes               3
Mise en conformité règlementation IA                            3
Critères Juridiques
Mise en conformité règlementation données personnelles          1
Gain de qualité                                                 3
Critères Fonctionnels
Gain d'efficacité                                               3
Disponibilité de la donnée                                      3
Critères Techniques
Preuve de faisabilité technique                                 3
Critères Economiques    Ressources en data science                                      3

Ressources métier                                        3
Autres ressources (Designer, Devops)                     2
Puissance et temps de calcul (entrainement)              3
Coût d'exploitation                                      3

§ 2 – Connexité intellectuelle

➢ Evaluation du cas d’usage :

La recherche de connexité intellectuelle revêt une importance essentielle pour la Cour de
cassation en ce qu’elle contribue à une meilleure vision des affaires pendantes et à une
meilleure instruction des affaires et organisation des audiences. Cette opération repose
aujourd’hui essentiellement sur l’expertise des conseillers en chambres ou des
orientateurs du SDER en l’absence d’outils internes de recherche suffisamment
performants.

Il s’agit cependant d’un projet complexe qui nécessiterait un investissement métier
significatif mais pourrait s’appuyer sur des technologies relativement frugales, ce qui
permettrait de réduire le coût d’exploitation d’un tel SIA.

Conciliation avec les droits fondamentaux                3
Critères Ethiques
Développement durable : frugalité des algorithmes        2
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   1
Gain de qualité                                          3
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          1
Ressources en data science                               2
Ressources métier                                        1
Critères Economiques    Autres ressources (Designer, Devops)                     3
Puissance et temps de calcul (entrainement)              2
Coût d'exploitation                                      2

Section 3 – Première analyse du dossier par les chambres

Une première analyse du dossier est réalisée par les magistrats des chambres afin de
recenser notamment les moyens et branches des mémoires. Cette opération pourrait
relever d’un applicatif métier n’ayant pas recours à l’intelligence artificielle grâce à
l’utilisation de données structurées. D’autres aspects de cette première analyse pourraient
néanmoins bénéficier d’un recours à l’IA.

§ 1 – Détection des critères de complexité

Sept critères de complexité d’un dossier peuvent être au stade d’une première analyse du
dossier dans la chambre qui en est attributaire :

-   Question de droit nouvelle pour la Cour ;
-   Application de sources de droit variées (droit de l’Union européenne, droit
international) ;
-   Mise en balance complexe de droits fondamentaux (application de règles de
droit national ou de droit européen) ;
-   Existence d’une jurisprudence divergente ;
-   Pourvoi posant une ou des questions susceptibles de relever de plusieurs
chambres de la Cour ;
-   Question de droit complexe mettant en exergue une articulation nécessaire
entre le juge judiciaire et le juge administratif ;
-   Pourvoi comportant plusieurs questions juridiques distinctes ne relevant pas
toutes nécessairement de la section du conseiller.

Ces critères sont appréciés le cas échéant à l’aide des indications pouvant être données
par les avocats aux Conseils et par les magistrats de la chambre. Une assistance de
technologies d’IA pour l’identification de ces critères, pris ensemble ou chacun
isolément, peut être envisagée. Certains de ces items sont à rapprocher de la détection de
questions de droit nouvelles ou des contentieux émergents envisagés infra dans la section
portant sur l’aide à la recherche et l’exploitation des bases de données.

➢ Evaluation du cas d’usage :

Les critères examinés par les chambres pour évaluer la complexité des dossiers qui leur
sont soumis recoupent en réalité de nombreux cas d’usage qui seront envisagés infra.

Il en va ainsi de l’identification des questions nouvelles, des rapprochements de
jurisprudence interne ou internationale ou encore de la reconnaissance des références de
textes ou de jurisprudence citées. Si l’examen de ces critères dans les mémoires ampliatifs
présente des spécificités, il est proche de la recherche de ces éléments dans les décisions
du fond.

La difficulté du cas d’usage d’évaluation de la complexité des dossiers reflète ainsi celle
qui s’attache à l’ensemble des sous-cas qui le composent. La poursuite d’une évaluation
automatique de la complexité des pourvois parait donc être envisagée comme un objectif

complémentaire pouvant être atteint à l’issue d’autres projets. Elle pourrait ainsi se
concevoir à long terme suivant l’avancée d’autres cas d’usage.

Conciliation avec les droits fondamentaux                   2
Critères Ethiques
Développement durable : frugalité des algorithmes           1
Mise en conformité règlementation IA                        3
Critères Juridiques
Mise en conformité règlementation données personnelles      1
Gain de qualité                                             2
Critères Fonctionnels
Gain d'efficacité                                           1
Disponibilité de la donnée                                  1
Critères Techniques
Preuve de faisabilité technique                             1
Ressources en data science                                  1
Ressources métier                                           1
Critères Economiques    Autres ressources (Designer, Devops)                        2
Puissance et temps de calcul (entrainement)                 1
Coût d'exploitation                                         2

§ 2 – Estimation du temps de traitement

Une estimation du temps prévisible que représentera le traitement des affaires distribuées
entre les magistrats est utile.

➢ Evaluation du cas d’usage :

Il ressort de l’analyse de ce cas d’usage que la grande variété des critères retenus pour
évaluer le temps nécessaire au traitement des dossiers est difficilement objectivable et
pondérable par un SIA, et nécessiterait en toute hypothèse un entraînement significatif
par référence au temps effectivement consacré aux dossiers et, en conséquence, un temps
significatif consacré à celui-ci par des magistrats chargés de procéder à de telles
estimations.

Cette charge et l’incertitude du résultat pouvant être atteint est par ailleurs à rapporter à
la faible valeur ajoutée qui résulterait d’une estimation automatique du temps de
traitement des pourvois.

Conciliation avec les droits fondamentaux                   3
Critères Ethiques
Développement durable : frugalité des algorithmes           2

Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            1
Gain de qualité                                                   0
Critères Fonctionnels
Gain d'efficacité                                                 0
Disponibilité de la donnée                                        2
Critères Techniques
Preuve de faisabilité technique                                   1
Ressources en data science                                        1
Ressources métier                                                 1
Critères Economiques     Autres ressources (Designer, Devops)                              3
Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               2

§ 3 – Détection des précédents et rapprochements de jurisprudence au
sein des décisions rendues par la Cour de cassation

Une recherche de jurisprudence est effectuée afin de déterminer s’il existe ou non une
position arrêtée de la Cour de cassation sur la question de droit posée.

En l’état d’une position constante et non équivoque sur la question de droit qui lui est
soumise, le dossier sera orienté vers des formations réduites (formation restreinte ou
formation simple).

Ce travail de recherche est effectué sur la base de données Jurinet, interne à la Cour qui
recense plus de 900 000 décisions rendues par la Cour de cassation ainsi que les travaux
préparatoires y afférant.

Une solution d’IA peut être envisagée afin d’aider à la recherche de précédents et
rapprochements de jurisprudence.

➢ Evaluation du cas d’usage :

Ce cas d’usage s’inscrit dans la continuité du projet « Divergences »75 dont les résultats
intermédiaires ont mis en évidence la faisabilité technique.

La poursuite d’une recherche à moyen terme permettrait ainsi d’améliorer les
performances actuelles du SIA développé à partir d’un modèle de langage moyen.

Voir Partie 1 Chapitre 1 Section 3 pour une description plus complète de ce projet

Il conviendra cependant d’être vigilant afin de garantir que l’orientation vers une
formation réduite demeure, de manière effective, un choix strictement humain.

Conciliation avec les droits fondamentaux                    2
Critères Ethiques
Développement durable : frugalité des algorithmes            2
Mise en conformité règlementation IA                         3
Critères Juridiques
Mise en conformité règlementation données personnelles       1
Gain de qualité                                              2
Critères Fonctionnels
Gain d'efficacité                                            3
Disponibilité de la donnée                                   2
Critères Techniques
Preuve de faisabilité technique                              2
Ressources en data science                                   2
Ressources métier                                            2
Critères Economiques    Autres ressources (Designer, Devops)                         3
Puissance et temps de calcul (entrainement)                  2
Coût d'exploitation                                          2

Section 4 - Cartographie du litige

La cartographie du litige vise notamment à dresser une chronologie de la procédure au
fond jusqu’au pourvoi devant la Cour de cassation et à identifier et classifier les parties
au litige en matérialisant visuellement les relations entre elles (assuré, assureur, sous-
traitant, délégataire, intervenant volontaire, etc.). Elle vise également à relier entre elles
les affaires présentant une connexité.

Ce travail d’analyse et de synthèse s’appuie actuellement sur les écritures des parties et
pourrait être amélioré par l’utilisation d’outils d’IA.

➢ Evaluation du cas d’usage :

L’utilisation de l’IA en tant qu’outil d’aide à la cartographie des litiges constituerait
manifestement un gain d’efficacité pour les magistrats, y compris du fond.

Cependant, ce cas d’usage présente dans l’ensemble une certaine complexité, dans la
mesure où il reposerait sur l’exploitation combinée des métadonnées de la Cour de
cassation ainsi que sur l’exploitation du texte des écritures des parties et des décisions
rendues en première instance ou en appel. La capacité du SIA à avoir une juste
compréhension de l’articulation des parties entre elles, sans pour autant déployer des
ressources trop coûteuses, est un point d’incertitude fort.

Conciliation avec les droits fondamentaux                         3
Critères Ethiques
Développement durable : frugalité des algorithmes                 2
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            1
Gain de qualité                                                   0
Critères Fonctionnels
Gain d'efficacité                                                 2
Disponibilité de la donnée                                        2
Critères Techniques
Preuve de faisabilité technique                                   1
Ressources en data science                                        2
Ressources métier                                                 2
Critères Economiques    Autres ressources (Designer, Devops)                              3
Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               2

Chapitre 3 – Aide à la recherche et exploitation des
bases de données documentaires

Les travaux de recherche conduits par les conseillers et avocats généraux pour
l’instruction des dossiers qui leur sont confiés s’appuient en premier lieu sur les bases de
données jurisprudentielles internes ou externes à la Cour et les bases doctrinales des
éditeurs juridiques.

Les outils d’IA pourraient améliorer les capacités de recherche et d’exploitation des bases
de données documentaires.

Section 1 – Exploitation de bases de données pour un usage
interne

Le SDER tient deux bases de données en application de l’article R. 433-3 du code de
l’organisation judiciaire76 :

-    la première rassemblant « les décisions et avis de la Cour de cassation et des
juridictions ou commissions juridictionnelles placées auprès d’elle, publiés ou
non publiés aux bulletins mensuels mentionnés à l’article R. 433-4, ainsi que les
décisions présentant un intérêt particulier rendues par les autres juridictions de
l’ordre judiciaire » (Jurinet),
-    la seconde devant rassembler « les décisions des premier et second degrés rendues
par les juridictions de l’ordre judiciaire » (Jurica).

La base Jurinet contient un ensemble de données constituées notamment de plus de
956 000 décisions de justice. La très grande majorité de ces décisions est issue des arrêts
rendus par la Cour de cassation mais la base intègre également une sélection de décisions
de cours d’appel et dans une moindre mesure de décisions de première instance.

La base Jurica contient 2 807 000 décisions rendues par les cours d’appel en matière
civile, sociale et commerciale, à l’exclusion de la matière pénale. Cette base recense
l’intégralité des décisions rendues depuis 2008 et une sélection de décisions antérieures.

Les bases Jurica et Jurinet sont actuellement accessibles par deux moteurs de recherche
distincts. Il résulte de cette partition de la donnée que la consultation, par les magistrats
et juristes de la Cour de cassation mais également des juridictions du fond, de l’état de la

76
Dans sa version en vigueur depuis le 1er juillet 2020 suite à sa modification par l’article 4 du décret n° 2020-797 du
29 juin 2020. La base JURINET a été créée par décret n°2005-13 du 7 janvier 2005. La base JURICA a ensuite été
créée par le décret n° 2008-522 du 2 juin 2008 et son périmètre portait initialement, jusqu’à la modification de l’article
R. 433-3 du code de l’organisation judicaire par le décret du 29 juin 2020, sur « l’ensemble des arrêts rendus par les
cours d’appel et décisions juridictionnelles prises par les premiers présidents de ces cours ou leurs délégués ».

jurisprudence se rattachant à une question de droit précise, peut requérir d’interroger deux
moteurs de recherche différents, trois s’ils souhaitent connaître l’état de la jurisprudence
de première instance via le portail Judilibre.

Il apparaîtrait donc pertinent de regrouper la consultation de ces trois bases au sein d’un
moteur de recherche unique.

Il pourrait également être pertinent d’adjoindre à ces bases de données, directement ou
par renvoi, les fonds documentaires de la Cour ainsi que d’autres bases de données
publiques de législation, réglementation et de jurisprudence, telles que les bases de
données Légifrance tenues par la Direction de l’information légale et administrative
(DILA), les bases de données de jurisprudence administrative tenues par le Conseil
d’Etat, les décisions du Conseil constitutionnel ou encore la jurisprudence de la Cour de
justice de l’Union européenne et de la Cour européenne des droits de l’homme. Cela
permettrait notamment de disposer d’un chaînage complet des décisions permettant
directement de consulter, par exemple, une décision de la Cour de justice de l’Union
européenne rendue sur question préjudicielle d’une juridiction de l’ordre judiciaire.

L’exploitation de l’ensemble de ces bases par un outil d’IA permettrait ainsi de mettre
ces données en relation et d’améliorer l’exploitation de la jurisprudence du fond ainsi que
des travaux préparatoires, en lien avec la législation et la réglementation. En cela, elle
constitue un gain significatif de qualité en fournissant aux magistrats de la Cour, ou des
juridictions du fond, des références de jurisprudence plus pertinentes et faciliterait
l’exploitation des travaux préparatoires antérieurs.

Cette exploitation peut prendre plusieurs formes cumulatives ou alternatives selon les
technologies mobilisées qui permettront de moduler la saisie en entrée, la présentation
des résultats en sortie et la base interrogée. Dans un contexte d’open data et dans le
respect de notre système de droit continental, il apparait essentiel de hiérarchiser les
résultats, notamment en prenant en considération le niveau de juridiction, la formation de
jugement et le niveau de publication des arrêts de la Cour de cassation.

➢ Evaluation globale du cas d’usage :

La mise en œuvre de ce projet peut cependant prendre trois dimensions qui présentent
une complexité croissante.

La création d’un moteur de recherche sémantique, de faible complexité mais également
d’intérêt moindre doit en effet être envisagée par comparaison à un système de RAG
(Retrieval Augmented Generation), plus complexe et couteux mais également plus
flexible et riche de potentiel pour les utilisateurs.

Quant à la création d’un outil conversationnel qui assurerait une entrée en langage naturel
et une sortie de même nature, en ce qu’elle nécessiterait un grand modèle de langage à
l’état de l’art, elle ajoute, par rapport au RAG, un aléa supplémentaire et accroît le coût
d’exploitation associé.

Ces cas d’usage ont en commun de pouvoir s’appuyer sur des données intègres, ce qui
aura un impact sur le respect du RGPD, et sur des données de qualité qui nécessiteront
néanmoins une annotation humaine.

Par ailleurs, quelles que soient ses modalités, un tel outil n’est pas dénué d’impact sur les
droits fondamentaux dans la mesure où les résultats de la recherche peuvent avoir une
influence sur la décision finale.

§ 1 – Création d’un moteur de recherche sémantique

Les moteurs de recherche tels qu’ils existent actuellement pour Jurica, Jurinet et Judilibre
s’appuient sur une interface permettant de combiner champs de métadonnées et champs
libres accessibles à la saisie des utilisateurs par mots clés ou expressions combinant ou
non des opérateurs booléens. Les résultats en « sortie » (output) sont triés
hiérarchiquement, par ordre de pertinence ou chronologique ou en combinant ces deux
paramètres.

Il peut être envisagé d’améliorer le fonctionnement de ce type de moteurs de recherche
en y embarquant des modèles de langage permettant de mieux appréhender le contexte
des mots clés ou expressions saisies et intégrant une proximité lexicale si l’utilisateur le
souhaite.

Le gain d’efficacité qui se traduit par un gain de temps pour les magistrats de chambre
induit par ce moteur de recherche tient à la capacité de l’outil à réaliser une recherche
unique au sein des trois bases de données internes et des bases de données publiques
susceptibles d’y être associées. Le temps d’exploitation des résultats fournis par cet outil
est cependant de nature à diminuer le gain d’efficacité du système par rapport à une
technologie de type RAG.

Conciliation avec les droits fondamentaux                   2
Critères Ethiques
Développement durable : frugalité des algorithmes           3
Mise en conformité règlementation IA                        3
Critères Juridiques
Mise en conformité règlementation données personnelles      1
Gain de qualité                                             1
Critères Fonctionnels
Gain d'efficacité                                           2
Disponibilité de la donnée                                  2
Critères Techniques
Preuve de faisabilité technique                             3
Ressources en data science                                  3

Critères Economiques    Ressources métier                                           2
Autres ressources (Designer, Devops)                        1

Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               2

§ 2 – RAG (Retrieval Augmented Generation)

L’implémentation d’un RAG au sein du système de recherche documentaire permettrait
de jouer sur les résultats en sortie, qui seraient présentés sous une forme littérale
s’appuyant sur une IA générative, à la différence des résultats par liste présentés par les
moteurs de recherche classiques.

La limitation de la génération au contexte contenu au sein des bases sans possibilité pour
le LLM de se détacher de ces données est un facteur de limitation des erreurs ou
hallucinations qui sont fréquemment associées à ces modèles.

L’utilisation de ce type d’outil supposerait cependant de sourcer précisément chaque
citation générée par le SIA. Par ailleurs, un réglage de la « température » du modèle
pourrait être prévu afin de diminuer la variabilité des réponses générées en réponse à une
même requête.

Conciliation avec les droits fondamentaux                         2
Critères Ethiques
Développement durable : frugalité des algorithmes                 2
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            1
Gain de qualité                                                   3
Critères Fonctionnels
Gain d'efficacité                                                 3
Disponibilité de la donnée                                        2
Critères Techniques
Preuve de faisabilité technique                                   2
Ressources en data science                                        2
Ressources métier                                                 2
Critères Economiques    Autres ressources (Designer, Devops)                              1
Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               1

§ 3 – Outil conversationnel

Les membres de la mission s’accordent à reconnaître le potentiel qui pourrait être associé
à des requêtes saisies en langage naturel.

Ce paramètre qui viendrait s’agréger au système de RAG « jouerait » ainsi sur le format
de la donnée d’entrée comme le RAG « jouait » sur celle de sortie.

L’intérêt de ce modèle conversationnel, dont les caractéristiques pourraient être proches
des modèles grand public qui ont été diffusées depuis la fin de l’année 202277, réside dans
la souplesse de saisie des termes de la recherche et la facilité d’appréhension de l’outil.

Les faiblesses relevées de ce même type de SIA sont en revanche généralement liées à la
faiblesse des algorithmes de recherche qui tient pour les modèles grand public à son
caractère généraliste. Il est permis d’espérer que le conditionnement de l’algorithme en
RAG et son affinage sur des données juridiques permettraient de dépasser cette limite.

Compte tenu des risques liés à la génération de contenus, il est par ailleurs envisageable
de prévoir que la donnée en sortie se limite à présenter des listes de résultats, c’est-à-dire
à renvoyer vers du contenu existant. Ces résultats devront prendre en compte la
hiérarchisation de la jurisprudence.

L’utilisation d’une couche d’IA générative en sortie n’est pas neutre en tout état de cause
sur la pertinence des résultats qui seront générés ni sur la puissance de calcul à mobiliser.

Conciliation avec les droits fondamentaux                 2
Critères Ethiques
Développement durable : frugalité des algorithmes         1
Mise en conformité règlementation IA                      3
Critères Juridiques
Mise en conformité règlementation données personnelles    1
Gain de qualité                                           3
Critères Fonctionnels
Gain d'efficacité                                         3
Disponibilité de la donnée                                2
Critères Techniques
Preuve de faisabilité technique                           1
Ressources en data science                                1
Ressources métier                                         1
Critères Economiques       Autres ressources (Designer, Devops)                      1
Puissance et temps de calcul (entrainement)               1
Coût d'exploitation                                       1

77 Tel que Claude, ChatGPT, Perplexity, DeepSeek,

Section 2 Exploitation des bases de données pour un usage
public

Les options présentées ci-dessus pour les outils internes d’exploitation des bases de
données sont également applicables aux outils pouvant être mis à disposition du public
par la Cour de cassation dans le cadre de sa mission de diffusion de la jurisprudence, dans
la continuité du moteur de recherche Judilibre accessible sur le site internet de la Cour.

Ce moteur de recherche pourrait ainsi évoluer pour intégrer d’autres bases de données
publiques (Légifrance, autres juridictions…).

Les outils d’IA présentés ci-dessus (recherche sémantique, RAG, outils conversationnels)
pourraient également être déployés dans les mêmes conditions pour un usage public.

Le groupe de travail constate, en ce qui concerne ces outils publics, que les différentes
institutions responsables de ces bases de données travaillent actuellement de manière
isolée à la mise en valeur de leurs fonds sans mise en relation de ces bases ni mutualisation
des moyens déployés.

Ces travaux répondent cependant à un objectif commun de transparence et d’accessibilité
du droit.

L’intégration de ces bases au sein d’un outil public commun, de manière similaire à ce
qui a pu être effectuée par des acteurs privés, permettrait d’améliorer l’accès au droit et à
la jurisprudence.

Bien que cet outil puisse être développé par la Cour de cassation seule, s’agissant de bases
publiques, un partenariat dans le cadre de consortiums au niveau national (par exemple
avec le Conseil d’Etat, la DILA, le Conseil constitutionnel) ou au niveau européen serait
certainement préférable.

Ces consortiums nationaux ou européens pourraient ainsi avoir pour ambition de créer
des modèles ou outils communs accessibles à tous et permettant l’exploitation des bases
de données publiques en s’appuyant entre autres sur la richesse des métadonnées dont ils
disposent et les compétences des acteurs internes.

➢ Evaluation globale du cas d’usage :

L’évaluation de la faisabilité de ce cas d’usage et du gain d’efficacité attendue est
quasiment identique à la précédente en ce qu’elle reposerait sur les mêmes modalités et
les mêmes technologies.

Toutefois, l’accessibilité des outils développés à des utilisateurs externes à la Cour de
cassation, même limités aux professionnels du droit, augmente d’autant le coût
d’exploitation des SIA en production.

La puissance de calcul ou l’entretien d’un modèle sollicité par plusieurs milliers ou
millions de personnes n’est en effet en rien comparable au coût d’exploitation de ces
mêmes outils limités aux usages internes de la Cour de cassation.

S’agissant du RGPD, les risques sont limités compte tenu de l’utilisation de bases
publiques essentiellement pseudonymisées.

§ 1 – Création d’un moteur de recherche sémantique

Conciliation avec les droits fondamentaux                2
Critères Ethiques
Développement durable : frugalité des algorithmes        3
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   2
Gain de qualité                                          1
Critères Fonctionnels
Gain d'efficacité                                        2
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          3
Ressources en data science                               3
Ressources métier                                        2
Critères Economiques    Autres ressources (Designer, Devops)                     1
Puissance et temps de calcul (entrainement)              2
Coût d'exploitation                                      2

§ 2 – RAG

Conciliation avec les droits fondamentaux                2
Critères Ethiques
Développement durable : frugalité des algorithmes        2
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   2
Gain de qualité                                          3
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          2
Critères Economiques    Ressources en data science                               2

Ressources métier                                                 2
Autres ressources (Designer, Devops)                              1
Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               0

§ 3 – Outil conversationnel

Conciliation avec les droits fondamentaux                         2
Critères Ethiques
Développement durable : frugalité des algorithmes                 1
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            2
Gain de qualité                                                   3
Critères Fonctionnels
Gain d'efficacité                                                 3
Disponibilité de la donnée                                        2
Critères Techniques
Preuve de faisabilité technique                                   1
Ressources en data science                                        1
Ressources métier                                                 1
Critères Economiques    Autres ressources (Designer, Devops)                              1
Puissance et temps de calcul (entrainement)                       1
Coût d'exploitation                                               0

Section 3 Exploitation des travaux parlementaires

La recherche de l’intention du législateur par le magistrat dans l’interprétation des textes
représente une charge de travail importante. Ce travail est rendu fastidieux et
chronophage par la multiplicité des documents à analyser (exposés des motifs des textes
ou des amendements, études d’impact, rapports, débats en commission des lois ou en
séance…) et nécessite souvent d’identifier une phrase unique au sein d’un long compte-
rendu de débats en séance ou en commission. La spécificité de ces documents et de ce
type de recherches ne permet pas, selon le groupe de travail, d’intégrer leur exploitation
au sein des outils de recherche documentaire présentés ci-dessus.

L’initiative et la création d’un tel outil relèvent plus naturellement des missions du
Parlement dans le cadre de la diffusion de leurs travaux. Sa réalisation serait, de surcroit,
plus performante puisqu’il dispose de fonds propres et de métadonnées.

Toutefois, une association de la Cour de cassation, du Conseil constitutionnel et du
Conseil d’Etat, qui ont également relevé l’intérêt de ce cas d’usage, constituerait un atout
compte tenu de leur expertise juridique et technique.

Les outils de recherche sur les travaux parlementaires, de manière identique aux outils
portant sur l’exploitation des bases de données à usage interne ou public, pourraient
reposer sur un moteur de recherche sémantique, des RAG ou des modèles
conversationnels.

L’évaluation proposée ci-dessous s’appuie sur le postulat d’un accès de la Cour aux bases
de données du parlement.

➢ Evaluation du cas d’usage :

L’exploitation des travaux parlementaires par un SIA présente un grand intérêt en termes
de gain d’efficacité pour les magistrats et juristes, cette opération étant particulièrement
chronophage.

Le projet pourrait en outre s’appuyer à la fois sur des données libres et de qualité obéissant
à des règles de classification précises.

Le seul point de vigilance tient donc au coût d’exploitation du modèle selon le champ des
utilisateurs envisagés.

Conciliation avec les droits fondamentaux                    3
Critères Ethiques
Développement durable : frugalité des algorithmes            2
Mise en conformité règlementation IA                         3
Critères Juridiques
Mise en conformité règlementation données personnelles       3
Gain de qualité                                              2
Critères Fonctionnels
Gain d'efficacité                                            3
Disponibilité de la donnée                                   2
Critères Techniques
Preuve de faisabilité technique                              2
Ressources en data science                                   2
Ressources métier                                            2
Critères Economiques    Autres ressources (Designer, Devops)                         1
Puissance et temps de calcul (entrainement)                  2
Coût d'exploitation                                          1

Section 4 – Veilles automatiques

Les services supports des chambres au sein de la Cour de cassation réalisent de manière
périodique des veilles de jurisprudence, veilles doctrinales et autres veilles médiatiques.

Il en va ainsi du service des relations internationales (SRI), des différents bureaux du
SDER et du service de la communication de la première présidence.

Ces veilles sont activement consultées par les conseillers et avocats généraux et sont des
outils précieux qui peuvent être réutilisés à l’occasion des travaux préparatoires.

§ 1 – Veille automatique européenne s’appuyant sur la jurisprudence de
la Cour européenne des droits de l’homme (CEDH) et la Cour de justice
de l’Union européenne (CJUE)

Le SDER et le SRI maintiennent une veille intellectuelle de l’actualité jurisprudentielle
et législative européenne. Ces veilles sont notamment réalisées à partir des sites internet
de la CEDH et de la CJUE.

Une extraction automatique des contenus pertinents par un SIA et une mise en forme par
IA générative avant transmission aux membres de la Cour de cassation permettrait ainsi
d’automatiser ces veilles.

➢ Evaluation du cas d’usage :

L’intérêt de ce cas d’usage et les gains de qualité ou d’efficacité pouvant résulter de la
mise en place d’un SIA sont à apprécier par rapport aux nombreux outils de qualité
préexistants et disponibles sur les sites Curia et Hudoc.

En outre, si la faisabilité technique d’un tel projet ne semble pas revêtir une particulière
complexité, la réalisation de celui-ci sera cependant intégralement subordonnée à
l’autorisation des juridictions européennes d’accéder de manière automatisée à leurs
bases de données.

Conciliation avec les droits fondamentaux                       3
Critères Ethiques
Développement durable : frugalité des algorithmes               2
Mise en conformité règlementation IA                            3
Critères Juridiques
Mise en conformité règlementation données personnelles          1
Gain de qualité                                                 1
Critères Fonctionnels
Gain d'efficacité                                               1
Disponibilité de la donnée                                      0
Critères Techniques
Preuve de faisabilité technique                                 2

Ressources en data science                                2
Ressources métier                                         2
Critères Economiques   Autres ressources (Designer, Devops)                      2
Puissance et temps de calcul (entrainement)               2
Coût d'exploitation                                       2

§ 2 – Veille doctrinale avec synthèses et chaînage de la jurisprudence de
la Cour

L’éclatement des sources doctrinales au sein des différents sites des éditeurs juridiques
représente une charge de travail considérable pour les conseillers, avocats généraux et
membres du SDER dans leurs travaux de recherche et la réalisation des veilles doctrinales
qui permettent de compiler par chambre les études et commentaires d’arrêts.

La diversité des moteurs de recherche de chaque site, des classifications opérées par
chaque éditeur et des identifiants à renseigner sur chaque site contribue au manque
d’ergonomie du système actuel.

La création d’un outil de recherche centralisé reposant sur l’IA constituerait donc un
véritable gain de temps. Cet outil de recherche, qui pourrait reposer sur les technologies
visées ci-dessus au paragraphe 1er (recherche par mots-clés sémantique, RAG et outil
conversationnel), pourrait permettre d’identifier les références doctrinales au sein des
différentes bases, à l’image de ce que propose aujourd’hui le site « Le Doctrinal », mais
permettrait également d’en récupérer directement les contenus et d’exploiter les
métadonnées associées à ces documents.

➢ Evaluation du cas d’usage :

L’intérêt qualitatif et quantitatif attaché à la réalisation de veilles doctrinales
automatiques apparait évident et constituerait de surcroît un enrichissement précieux des
bases de données jurisprudentielles.

Ce cas d’usage est cependant subordonné à la possibilité pour la Cour d’accéder
directement de manière automatisée aux fonds documentaires des éditeurs.

Par ailleurs, outre cette condition nécessaire et préalable, l’analyse technique du cas
d’usage met en évidence une certaine complexité du projet et de la détermination de son
coût d’exploitation, qui est liée à l’interrogation quotidienne ou du moins périodique de
vastes fonds documentaires par un SIA reposant sur un grand modèle de langage.

Conciliation avec les droits fondamentaux                 3
Critères Ethiques
Développement durable : frugalité des algorithmes         2

Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            3
Gain de qualité                                                   3
Critères Fonctionnels
Gain d'efficacité                                                 3
Disponibilité de la donnée                                        0
Critères Techniques
Preuve de faisabilité technique                                   1
Ressources en data science                                        1
Ressources métier                                                 2
Critères Economiques    Autres ressources (Designer, Devops)                              1
Puissance et temps de calcul (entrainement)                       1
Coût d'exploitation                                               0

§ 3 – Veille médiatique

Les veilles médiatiques réalisées quotidiennement par le service de communication de la
Cour et de manière périodique par les services supports de la Cour de cassation
constituent un élément d’information de la perception de l’activité judiciaire dans la
société et des sujets qui y sont associés.

Ces veilles sont actuellement réalisées humainement en s’appuyant sur les sites des
principaux médias et pourraient être extraites à la source et mises en forme par un SIA.

➢ Evaluation du cas d’usage :

La réalisation de veilles médiatiques automatiques pose les mêmes questions de
disponibilité de la donnée que les veilles doctrinales.

En outre, l’intérêt associé à ce projet est moindre en l’état de solutions commerciales
généralistes appropriées aux objectifs poursuivis.

Il n’apparait donc pas intéressant, financièrement comme techniquement, de concevoir
un modèle spécifique interne.

Conciliation avec les droits fondamentaux                         3
Critères Ethiques
Développement durable : frugalité des algorithmes                 1
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            1
Critères Fonctionnels   Gain de qualité                                                   1

Gain d'efficacité                                          1
Disponibilité de la donnée                                 0
Critères Techniques
Preuve de faisabilité technique                            1
Ressources en data science                                 1
Ressources métier                                          2
Critères Economiques   Autres ressources (Designer, Devops)                       2
Puissance et temps de calcul (entrainement)                1
Coût d'exploitation                                        1

Section 5 – Identification des rapprochements ou divergences
de jurisprudence

La recherche de précédents constitue une phase incontournable des travaux préparatoires
du conseiller et de l’avocat général saisis d’un pourvoi. Elle définit l’état de
l’interprétation d’un texte ou d’un principe normatif à travers le temps et contribue à la
cohérence et à la sécurité juridique qui s’attachent à la jurisprudence de la Cour de
cassation.

Ce mode de travail n’est cependant pas propre à l’activité juridictionnelle de la Cour mais
correspond à tout travail d’étude et de recherche du magistrat ou juriste saisi d’une
question de droit.

Au sein de la Cour de cassation, la recherche de précédents ou de rapprochements de
jurisprudence mobilise fortement les services du SDER dans la rédaction d’études,
panoramas de jurisprudence et autres notes à destination des juridictions du fond ou des
magistrats de la Cour de cassation ainsi que pour l’enrichissement des arrêts publiés au
Bulletin. Ces mentions, accessibles au grand public, contribuent à la lisibilité d’une
jurisprudence dans le temps et peuvent mentionner expressément la continuité ou la
rupture d’un fil jurisprudentiel, dans le cas d’un revirement (voir également, en ce qui
concerne les rapprochements avec les arrêts de la Cour de cassation, le paragraphe 3 de
section).

La Cour possède déjà une expertise mobilisable dans la génération automatique de
rapprochements de décisions de la Cour de cassation, comme cela a été rappelé au sein
de la Section 3 du Chapitre 1er de la deuxième partie (« Le projet Divergences »), à
laquelle il y a lieu de renvoyer pour de plus amples développements.

Les cas d’usage reposant sur cette technologie pourraient être étendus à différents champs
mais obéissent à une logique commune : l’identification par IA de la portée juridique des
décisions qui lui sont soumises, l’extraction des éléments composant la question de droit
et la recherche au sein d’un corpus d’éléments similaires. Les résultats seraient alors

proposés à l’utilisateur sous forme d’une liste de décisions assorties ou non de résumés
ou chaines de mots clés générés par IA.

Le travail à fournir pour franchir chacune des étapes précitées dépendra de la qualité et
de l’homogénéité rédactionnelle des décisions comparées.

Il peut d’ores et déjà être intéressant d’envisager les rapprochements suivants.

§ 1 – Rapprochements jurisprudentiels ou divergences en droit interne et
européen

➢ Evaluation du cas d’usage :

Ce cas d’usage présente les mêmes difficultés techniques que celles liées à la création de
veilles automatiques européennes.

L’autorisation d’accès automatisé à la donnée européenne constitue en effet la condition
nécessaire à la poursuite de ce projet qui pourrait s’appuyer sur les ressources de la Cour.

Conciliation avec les droits fondamentaux                         3
Critères Ethiques
Développement durable : frugalité des algorithmes                 1
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            1
Gain de qualité                                                   3
Critères Fonctionnels
Gain d'efficacité                                                 3
Disponibilité de la donnée                                        0
Critères Techniques
Preuve de faisabilité technique                                   2
Ressources en data science                                        2
Ressources métier                                                 2
Critères Economiques    Autres ressources (Designer, Devops)                              2
Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               2

§ 2 – Identification de rapprochements ou divergences de jurisprudence
entre les juridictions du fond

Conciliation avec les droits fondamentaux                         3
Critères Ethiques
Développement durable : frugalité des algorithmes                 1

Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   2
Gain de qualité                                          2
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          1
Ressources en data science                               1
Ressources métier                                        1
Critères Economiques    Autres ressources (Designer, Devops)                     2
Puissance et temps de calcul (entrainement)              2
Coût d'exploitation                                      2

§ 3 – Identification de rapprochements ou de divergences entre les
décisions des juridictions du fond et la jurisprudence de la Cour de
cassation

➢ Evaluation des cas d’usage § 2 – 3 :

L’hétérogénéité de mise en forme des décisions des juridictions du fond et des contentieux
qu’elles connaissent constitue la principale difficulté technique de ces deux projets qui
supposeront en conséquent un fort investissement du métier et des ressources humaines
en data science pour l’entrainement et la mise en production d’un modèle de langage à
l’état de l’art.

Conciliation avec les droits fondamentaux                3
Critères Ethiques
Développement durable : frugalité des algorithmes        1
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   2
Gain de qualité                                          2
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          1
Ressources en data science                               1

Critères Economiques    Ressources métier                                        1
Autres ressources (Designer, Devops)                     2

Puissance et temps de calcul (entrainement)                       2
Coût d'exploitation                                               2

§ 4 – Identification de rapprochements ou divergences de jurisprudence
au sein de la Cour de cassation

➢ Evaluation du cas d’usage :

Les difficultés relevées dans les précédents cas d’usages sont ici en partie lissées par la
mise en forme homogène des décisions de la Cour de cassation et l’expérience acquise
par ses équipes dans le cadre du projet « Divergences ».

Le cas d’usage d’identification de rapprochements ou divergences de jurisprudence au
sein de la Cour de cassation apparait ainsi réalisable à moyen ou court terme grâce à un
investissement raisonnable des équipes métiers et techniques dans la poursuite du projet.

Conciliation avec les droits fondamentaux                         3
Critères Ethiques
Développement durable : frugalité des algorithmes                 1
Mise en conformité règlementation IA                              3
Critères Juridiques
Mise en conformité règlementation données personnelles            2
Gain de qualité                                                   3
Critères Fonctionnels
Gain d'efficacité                                                 3
Disponibilité de la donnée                                        3
Critères Techniques
Preuve de faisabilité technique                                   2
Ressources en data science                                        2
Ressources métier                                                 2
Critères Economiques    Autres ressources (Designer, Devops)                              2
Puissance et temps de calcul (entrainement)                       3
Coût d'exploitation                                               3

Section 6 – Analyse de la jurisprudence du fond afin de
déterminer des tendances et positions dominantes sur des
questions précises
§ 1 – Tendances et positions dominantes au sein des juridictions du fond
dans les contentieux chiffrés

Les conséquences attachées à la publication massive des décisions de première et seconde
instance ont fait l’objet d’une analyse approfondie dans le rapport de la Cour de cassation
sur la diffusion des données décisionnelles et la jurisprudence78.

La disponibilité de ces décisions représente une opportunité intéressante pour la Cour de
cassation d’accroitre sa connaissance et d’affiner son analyse de la jurisprudence du fond
en particulier sur les contentieux sur lesquels elle peut adapter l’intensité de son contrôle.

Cette exploitation de milliers de décisions, qui ne peut raisonnablement reposer sur une
analyse humaine, est rendue possible par l’utilisation d’outils algorithmiques.

De plus, certains éditeurs juridiques proposent des outils d’analyse appliqués aux
contentieux chiffrés tels que la réparation des préjudices corporels, les assurances
dommages-ouvrages ou le calcul de prestations compensatoires. Ces outils, qui favorisent
certes les modes alternatifs de règlement des litiges, participent néanmoins d’un risque
ou d’une tendance à la barémisation de ces contentieux et questionnent la valeur de ces
preuves algorithmiques, ainsi que les effets de ces preuves sur la conviction du juge79.

Il serait utile que la Cour de cassation puisse se doter d’une expertise objective, impartiale
et neutre sur ces questions, pour elle-même comme pour les juridictions du fond.

➢ Evaluation du cas d’usage :

La très grande variété des contentieux combinée à l’hétérogénéité des décisions des
juridictions du fond nécessiterait pour ce projet de dédier un ou plusieurs experts
juridiques à temps complet afin d’annoter de manière intensive un grand nombre de
décisions.

L’évaluation automatisée des contentieux chiffrés générée par cet outil est de nature à
favoriser les modes alternatifs de règlement des litiges mais également à influer sur la
décision du juge. En conséquence, une vigilance particulière doit être mise en œuvre pour
s’assurer que le juge conserve de manière effective toute latitude pour, le cas échéant,
faire le choix de s’écarter de ces barèmes.

Conciliation avec les droits fondamentaux                                 1
Critères Ethiques
Développement durable : frugalité des algorithmes                         1
Critères Juridiques     Mise en conformité règlementation IA                                      3

78
L. Cadiet, C. Chainais et J.-M. Sommer (dir.), S. Jobert et E. Jond-Necand (rapp.), La diffusion des
données décisionnelles et la jurisprudence, Rapport remis à la première présidente de la Cour de cassation
et au procureur général près la Cour de cassation - juin 2022, disponible en ligne sur le site de la Cour
79
Etienne Vergès et Geraldine Vial, Le juge face à la boîte noire : l'intelligence artificielle au tribunal ; La
modélisation des décisions de justice à partir des faits ; Justice prédictive - Comment l'IA imite les
raisonnements des juges à partir d'une grille de critères, Recueil Dalloz 2022 p.1920, s.

Mise en conformité règlementation données personnelles                 2
Gain de qualité                                                        2
Critères Fonctionnels
Gain d'efficacité                                                      0
Disponibilité de la donnée                                             1
Critères Techniques
Preuve de faisabilité technique                                        1
Ressources en data science                                             1
Ressources métier                                                      0
Critères Economiques    Autres ressources (Designer, Devops)                                   1
Puissance et temps de calcul (entrainement)                            2
Coût d'exploitation                                                    2

§ 2 – Identification de questions nouvelles ou de litiges sériels – soutien aux
missions de l’observatoire des litiges judiciaires

La détection des questions de droit nouvelles ou des contentieux émergents participe des
missions dévolues à l’observatoire des litiges lancé par la Cour de cassation en juin 2022
suite à une recommandation du rapport « Cour de cassation 2030 »80.

Le rapport relevait ainsi « qu’au sein de l’ordre judiciaire, le grand nombre des
juridictions du fond et la multitude des affaires qu’elles traitent ne permettent pas
facilement le repérage des évolutions qui s’y développent ainsi que les dossiers justifiant
une attention particulière. Pourtant, une telle vision permettrait de se doter d’une
capacité d’anticipation partagée entre la Cour de cassation et les cours d’appel,
notamment pour rapprocher certains dossiers dispersés dans différentes juridictions mais
posant un problème similaire, afin de mettre en œuvre des processus consistant à se
concentrer provisoirement sur des dossiers pilotes puis, une fois dégagée une orientation
satisfaisante, de traiter efficacement tous ceux relevant de la même problématique.

De même, il serait ainsi possible de connaître très rapidement l’urgence particulière
marquant certains dossiers, afin de leur réserver un traitement adapté en première
instance, en appel puis devant la Cour de cassation. »

L’identification, en amont et au sein d’une très large masse de données, des contentieux
émergents dépasse donc les seuls besoins internes de la Cour de cassation et relève d’un
enjeu de bonne administration de la justice, le SIA envisagé pouvant bénéficier aux
juridictions du fond. En effet, l’exploration de ce champ de recherche permettrait

80
Pour aller plus loin, le rapport de la commission de réflexion sur la cour de cassation 2030 est disponible
sur le site internet de la Cour

également à la Cour de se saisir des questions émergentes afin de prévenir les éventuelles
divergences de jurisprudence qui pourraient naitre au sein des juridictions du fond.

A ce jour, l’observatoire des litiges s’appuie sur les ressources juridiques du SDER et sur
son réseau de référents au sein des cours d’appel. Ce traitement humain des décisions ne
peut évidemment qu’être parcellaire compte tenu de la charge de travail induite par cette
tâche qui s’ajoute à leurs autres activités.

L’entrainement d’un SIA s’appuyant sur les décisions diffusées en open data des
juridictions du fond mais également sur les bases internes de la Cour de cassation pourrait
ainsi représenter une assistance précieuse dans la tâche d’indentification des questions
nouvelles.

➢ Evaluation du cas d’usage :

Le gain de qualité ou d’efficacité associé à la création d’un SIA en capacité d’identifier
des questions nouvelles ou de litiges sériels au sein des juridictions du fond est
significatif.

Il s’agit d’un projet d’envergure mais qui peut s’appuyer sur les connaissances acquises
par la Cour en matière de rapprochements automatiques à l’occasion du projet
« Divergences ».

Il supposera toutefois un fort investissement des équipes de data science comme du
métier.

Conciliation avec les droits fondamentaux                  3
Critères Ethiques
Développement durable : frugalité des algorithmes          1
Mise en conformité règlementation IA                       3
Critères Juridiques
Mise en conformité règlementation données personnelles     2
Gain de qualité                                            3
Critères Fonctionnels
Gain d'efficacité                                          3
Disponibilité de la donnée                                 2
Critères Techniques
Preuve de faisabilité technique                            2
Ressources en data science                                 1
Ressources métier                                          1
Critères Economiques    Autres ressources (Designer, Devops)                       2
Puissance et temps de calcul (entrainement)                2
Coût d'exploitation                                        2

§ 3 – Outil général d’analyse de la jurisprudence du fond, notamment
massive

En complément des deux cas d’usage évoqués précédemment et dans ce même contexte
d’augmentation du volume des décisions judiciaires accessibles en open data, il pourrait
être envisagé de concevoir un outil d’assistance du magistrat à l’identification des
solutions juridiques ou des critères retenus dans les décisions des juridictions du fond.
Cette opération relève en effet des missions de l’observatoire des litiges judiciaires et
contribue à accroitre la lisibilité de la jurisprudence du fond par la Cour de cassation.

Par ailleurs, et dans le cadre de son activité juridictionnelle, la Cour de cassation est saisie
de contentieux de masse impliquant parfois plusieurs centaines de décisions des
juridictions de première instance et d’appel dont l’exploitation humaine se révèle
particulièrement chronophage.

L’identification par IA des critères retenus par les juridictions du fond au soutien de leur
motivation ou tout simplement de la solution retenue dans leur dispositif pourrait ainsi
permettre une première exploitation d’un jeu important de données. Cette exploitation
serait de nature à favoriser le dialogue des juges, horizontal et vertical puisque chacunque
juge pourra élaborer son raisonnement en connaissance des positions des autres sur une
même question nouvelle.

Ce cas d’usage suppose toutefois de s’appuyer sur un modèle d’IA général puissant et
polyvalent compte tenu de la diversité des contentieux susceptibles de se présenter et de
l’impossibilité de développer des modèles dédiés affinés sur l’ensemble de ces matières.

Deux options techniques pourraient donc être envisagées. La première pourrait reposer
sur un modèle commercial en ligne alimenté par des jeux de données publiques extraits
de Judilibre. La seconde supposerait d’héberger localement un grand modèle général afin
de pouvoir notamment l’affiner sur du contenu juridique.

➢ Evaluation du cas d’usage :

L’analyse d’une grande masse de décisions du fond, de nature variée, suppose de reposer
sur un grand modèle de langage, polyvalent mais présentant également un fort coût
d’exploitation même si son usage devait rester limité au sein de la Cour de cassation.

Ce cas d’usage présenterait toutefois un fort gain fonctionnel et faciliterait l’exploitation
de vastes jeux de données jurisprudentielles.

Conciliation avec les droits fondamentaux                      2
Critères Ethiques
Développement durable : frugalité des algorithmes              1
Mise en conformité règlementation IA                           2
Critères Juridiques
Mise en conformité règlementation données personnelles         3
Critères Fonctionnels   Gain de qualité                                                3

Gain d'efficacité                             3
Disponibilité de la donnée                    2
Critères Techniques
Preuve de faisabilité technique               1
Ressources en data science                    2
Ressources métier                             2
Critères Economiques   Autres ressources (Designer, Devops)          3
Puissance et temps de calcul (entrainement)   1
Coût d'exploitation                           1

Chapitre 4 - Aide à la rédaction

La mission IA a identifié quatre types d’usages différents de l’intelligence artificielle pour
l’assistance à la rédaction des membres de la Cour de cassation.

Ces cas d’usage reposent en premier lieu sur la capacité de l’IA à générer des résumés ou
à identifier au sein des écritures des parties les éléments nécessaires aux travaux
préparatoires des conseillers rapporteurs et avocats généraux.

Section 1 – Aide à la rédaction des rapports, avis et décisions

L’assistance à la rédaction ne peut avoir pour effet d’amoindrir le contrôle humain de la
rédaction des décisions rendues par la Cour de cassation.

Elle peut en revanche accompagner le processus d’écriture en permettant à l’utilisateur
d’identifier et d’intégrer plus rapidement des éléments provenant d’affaires traitées
précédemment par la Cour de cassation. Il pourrait s’agir concrètement d’analyser la
similarité avec des affaires précédentes pour identifier des blocs de rédaction pertinents
dans les précédents rapports, avis et décisions de la Cour de cassation. Cet outil d’aide à
la rédaction s’appuierait ainsi sur des techniques proches ou identiques à celles utilisées
pour l’aide à la recherche documentaire.

Ces étapes de rédaction sont actuellement réalisées manuellement par les avocats
généraux et conseillers rapporteurs. La création d’un SIA permettrait ainsi d’accroitre
leur efficacité et de faciliter l’exhaustivité de la recherche documentaire.

La compréhension retenue par la mission IA d’un SIA d’assistance à la rédaction est donc
avant tout celle d’une assistance au rassemblement de la documentation pertinente,
intégrée à l’outil de rédaction, et non une génération automatisée globale et de qualité
incertaine.

➢ Evaluation du cas d’usage :

Le gain fonctionnel attendu d’une assistance à la rédaction des magistrats par un SIA est
significatif. Ce résultat peut être atteint grâce à l’adaptation de grands modèles de langage,
performants mais nécessairement plus coûteux, qui permettront d’identifier des
similarités entre les affaires pendantes et les décisions rendues antérieurement par la Cour
de cassation.

Il s’agit donc de la prolongation logique de plusieurs cas d’usage développés au sein de
l’aide à la recherche documentaire. Une particulière attention devra cependant être
apportée à l’impact de ce SIA sur le plan éthique et juridique, afin notamment de garantir
la maîtrise humaine. Pour cela, comme pour l’entrainement du modèle, un investissement
significatif du métier et des équipes techniques sera requis.

Conciliation avec les droits fondamentaux                   1
Critères Ethiques
Développement durable : frugalité des algorithmes           1
Mise en conformité règlementation IA                        1
Critères Juridiques
Mise en conformité règlementation données personnelles      1
Gain de qualité                                             1
Critères Fonctionnels
Gain d'efficacité                                           3
Disponibilité de la donnée                                  2
Critères Techniques
Preuve de faisabilité technique                             2
Ressources en data science                                  1
Ressources métier                                           1
Critères Economiques    Autres ressources (Designer, Devops)                        2
Puissance et temps de calcul (entrainement)                 1
Coût d'exploitation                                         1

Section 2 – Outil d’aide à la rédaction pour les litiges sériels

La Cour de cassation est régulièrement saisie de séries de dossiers présentant des
connexités matérielles ou intellectuelles. La bonne administration de la justice justifie que
ces affaires soient appréhendées globalement par les chambres compétentes.

Pratiquement, cela suppose, pour le conseiller et l’avocat général saisis du dossier,
d’exploiter de multiples jeux d’écritures parfois strictement identiques à une ou deux
phrases près et mettant en jeux quelques dizaines jusqu’à quelques centaines de parties.

Une analyse par IA de ces écritures afin de déterminer les prétentions communes et parties
en présence, mais également les divergences, notamment dans la rédaction des moyens,
pourrait à ce titre se révéler précieuse.

➢ Evaluation du cas d’usage :

En dépit d’un intérêt certain pour la Cour de cassation, qui est saisie, chaque année,
d’environ 650 séries, la grande variété des contentieux actuels et futurs interroge la
capacité technique d’un SIA à effectuer une comparaison, qui dépasserait le seul stade
formel, des mémoires ampliatifs.

La comparaison formelle des moyens, des arrêts attaqués, la génération de motivations
identiques en réponse aux questions identifiées comme identiques sont techniquement
envisageables dans les séries présentées comme homogènes.

Dans d’autres séries cependant, lorsque les mémoires présentent entre eux une connexité
intellectuelle, ou même factuelle, mais se rattachent à des décisions différentes, mettant
en cause des parties pas toutes identiques et avec des mémoires produits par des avocats
différents, l’exploitation par un SIA se révèle plus compliquée. Dans ces cas, la création
d’un outil ad hoc permettrait de surmonter la difficulté à l’instar de ce qui a pu être réalisé
dans le cadre du Dieselgate en Allemagne.

Le recours à un SIA général s’appuyant sur un vaste LLM pour traiter une hétérogénéité
de séries ne semble donc pas couvrir entièrement les besoins de la Cour même s’il
permettrait d’appréhender les séries les plus évidentes. Un des leviers utilisables pour
compenser cette faiblesse pourrait être la mobilisation à plein temps d’experts juridiques
au sein de la Cour de cassation.

Les gains associés sont toutefois très significatifs car le traitement des séries est très
chronophage et les risques d’erreurs matérielles réels.

Conciliation avec les droits fondamentaux                        2
Critères Ethiques
Développement durable : frugalité des algorithmes                1
Mise en conformité règlementation IA                             1
Critères Juridiques
Mise en conformité règlementation données personnelles           1
Gain de qualité                                                  3
Critères Fonctionnels
Gain d'efficacité                                                3
Disponibilité de la donnée                                       2
Critères Techniques
Preuve de faisabilité technique                                  1
Ressources en data science                                       1
Ressources métier                                                2
Critères Economiques    Autres ressources (Designer, Devops)                             2
Puissance et temps de calcul (entrainement)                      1
Coût d'exploitation                                              1

Section 3 – Uniformisation et vérification de la rédaction
(formulaires et guides de rédaction, normes de saisie,
orthographe, syntaxe, qualité de la langue, complétude)

§ 1 – Intégration des formulaires et guides de rédaction

Les recommandations des formulaires et guides pour la rédaction des décisions et travaux
préparatoires pourraient faire l’objet d’applications d’IA pour être intégrées en tant
qu’outil d’aide à la rédaction.

Par exemple, le guide actualisé des règles relatives à la structure et à la rédaction des
arrêts en matière civile détaille au travers d’un document d’une cinquantaine de pages les
usages observés pour la rédaction des arrêts civils ainsi que l’ordre de présentation des
différents moyens et l’articulation des réponses apportées.

➢ Evaluation du cas d’usage :

Le projet peut s’appuyer sur une documentation précise et exhaustive interne à la Cour
de cassation. La très grande technicité associée à la procédure de cassation et à
l’articulation des différentes règles présentes dans les guides de rédaction supposerait
cependant un investissement soutenu d’un magistrat, conseiller ou avocat général,
familier de cette technique en lien constant avec une équipe de data science.

Pour sa mise en œuvre, le recours à une IA générative s’appuyant sur un LLM déployé
au niveau de la Cour est de nature à entrainer un coût d’exploitation modéré mais réel.

Compte tenu de la proximité du SIA envisagé avec le processus décisionnel (génération
de blocs de la décision et risques de biais d’automatisation), il existe un impact faible
mais résiduel sur les droits fondamentaux.

De même, l’intégration dans le SIA de blocs intègres, extraits des mémoires ampliatifs
ou du corps du projet de décision, impose de veiller au respect du RGPD sauf à ce que
les magistrats de la Cour interagissent via des « prompts » abstraits avec le SIA.

Conciliation avec les droits fondamentaux                2
Critères Ethiques
Développement durable : frugalité des algorithmes        2
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   1
Gain de qualité                                          2
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               2
Critères Techniques
Preuve de faisabilité technique                          2
Ressources en data science                               1
Ressources métier                                        1
Critères Economiques    Autres ressources (Designer, Devops)                     2
Puissance et temps de calcul (entrainement)              2
Coût d'exploitation                                      2

§ 2 – Vérification automatique des normes de saisie

Les normes de saisie en vigueur à la Cour de cassation sont exposées dans un document
qui comprend les usages à respecter, notamment pour se référer à des textes de loi, de
réglementation, de la jurisprudence et de la doctrine, ainsi que des règles d’écriture et de
présentation.

Le groupe de travail constate que le respect de ces normes de saisie, établies en 2012,
participe à une logique d’harmonisation de la forme qui facilite l’exploitation automatisée
des documents par intelligence artificielle. Il pourrait à cet égard être envisagé, à
l’occasion de la mise à jour de ces normes de saisie, qu’il soit proposé aux juridictions du
fond de les suivre également, afin de faciliter la valorisation de la jurisprudence dans le
cadre du projet d’open data des décisions de justice.

Le respect de ces normes de saisie entraîne actuellement une charge de travail non
négligeable pour les magistrats et le greffe de la Cour de cassation, alors même que leur
documentation précise les prédispose tout particulièrement à l’usage de l’IA.

Cette vérification pourrait inclure celle du contenu des textes ou arrêts auxquels il est fait
référence d’où leur impact sur la protection des données personnelles.

➢ Evaluation du cas d’usage :

La mission IA a pu identifier l’existence de solutions techniques commerciales proches
du cas d’usage, ce qui constitue un bon indice de faisabilité technique du projet, sous
réserve d’un investissement raisonnable du métier afin de permettre la retranscription
technique des normes de saisie juridiques définies par la Cour de cassation.

Conciliation avec les droits fondamentaux                        3
Critères Ethiques
Développement durable : frugalité des algorithmes                2
Mise en conformité règlementation IA                             3
Critères Juridiques
Mise en conformité règlementation données personnelles           1
Gain de qualité                                                  3
Critères Fonctionnels
Gain d'efficacité                                                3
Disponibilité de la donnée                                       2
Critères Techniques
Preuve de faisabilité technique                                  3
Ressources en data science                                       2

Critères Economiques    Ressources métier                                                2
Autres ressources (Designer, Devops)                             2

Puissance et temps de calcul (entrainement)               3
Coût d'exploitation                                       2

§ 3 - Harmonisation des styles rédactionnels

D’autres SIA pourraient également être envisagés en s’appuyant sur la reconnaissance
des styles rédactionnels de façon à permettre au rapporteur d’adopter plus facilement les
spécificités stylistiques propres à sa section ou à sa chambre.

➢ Evaluation du cas d’usage :

La complexité du projet est liée à la diversité des styles rédactionnels en vigueur au sein
des différentes chambres de la Cour de cassation ou encore des sections qui les
composent.

Il supposerait en conséquence de s’appuyer sur un gros modèle de langage, polyvalent
mais dont l’affinage serait difficilement envisageable sur des contenus juridiques en
raison de sa dimension.

Les résultats associés à ce cas d’usage demeurent donc incertains et nécessiteraient en
tout état de cause un très fort investissement humain, métier et technique.

Conciliation avec les droits fondamentaux                 2
Critères Ethiques
Développement durable : frugalité des algorithmes         1
Mise en conformité règlementation IA                      2
Critères Juridiques
Mise en conformité règlementation données personnelles    1
Gain de qualité                                           2
Critères Fonctionnels
Gain d'efficacité                                         3
Disponibilité de la donnée                                2
Critères Techniques
Preuve de faisabilité technique                           1
Ressources en data science                                1
Ressources métier                                         1
Critères Economiques    Autres ressources (Designer, Devops)                      2
Puissance et temps de calcul (entrainement)               1
Coût d'exploitation                                       2

§ 4 – Vérification des oublis de moyens, de la cohérence des textes visés
et des moyens

La vérification par le magistrat de l’exhaustivité des moyens repris au sein de ses projets
de décisions ainsi que de ses travaux préparatoires est un travail nécessaire et
chronophage qui pourrait être assisté par IA.

➢ Evaluation du cas d’usage :

La mission IA constate la grande sensibilité de ce cas d’usage en raison de sa proximité
immédiate avec la fonction juridictionnelle des magistrats de la Cour et du risque
d’impact sur la décision qui résulterait d’une erreur d’analyse du SIA mis en place. Ainsi,
le signalement par le SIA d’un oubli de moyen conduira le magistrat à effectuer une
vérification au sein des mémoires. A l’inverse, l’absence de signalement, justifié ou
erroné, tendra à conforter le magistrat dans l’idée qu’il n’y a pas eu d’omission de moyen
ce qui est une illustration d’un biais d’automatisation.

Il s’agit par ailleurs d’un cas d’usage complexe et coûteux sur le plan technique au regard
des technologies à mobiliser qui s’appuieraient sur des LLM à l’état de l’art afin
d’appréhender la variété des contentieux et des documents traités.

Conciliation avec les droits fondamentaux                        1
Critères Ethiques
Développement durable : frugalité des algorithmes                1
Mise en conformité règlementation IA                             1
Critères Juridiques
Mise en conformité règlementation données personnelles           1
Gain de qualité                                                  3
Critères Fonctionnels
Gain d'efficacité                                                2
Disponibilité de la donnée                                       2
Critères Techniques
Preuve de faisabilité technique                                  1
Ressources en data science                                       1
Ressources métier                                                1
Critères Economiques    Autres ressources (Designer, Devops)                             2
Puissance et temps de calcul (entrainement)                      1
Coût d'exploitation                                              2

Section 4 – Génération automatique de résumés

§ 1 – Proposition de résumés automatiques pour la rédaction des travaux
préparatoires et mise en valeur des faits, de la procédure, des moyens,
de l’article 700 du code de procédure civile et des avis

L’analyse des écritures des parties nécessite un travail minutieux des conseillers et
avocats généraux au stade des travaux préparatoires.

La mission IA a ainsi retenu que s’il ne pouvait en aucun cas être envisagé de procéder à
une lecture parcellaire de ces écritures, la génération de résumés des faits constants et
pertinents dans les décisions attaquées et des moyens soulevés par les parties pouvait,
dans certaines hypothèses, être de nature à faciliter la première approche des magistrats
lors de ce travail d’analyse.

Le groupe de travail a toutefois souligné les limites de cette technologie. La génération
de résumés pourrait en effet aboutir à une analyse parcellaire des documents sans prise
en compte du contexte dans lequel s’inscrivent les éléments extraits par l’IA et compilés
et pouvant même donner lieu à des contresens. Dans ces éventualités, le travail de
vérification de l’utilisateur pourrait s’avérer plus long que la lecture initiale qu’il aurait
pu faire des écritures analysées.

Les auditions conduites par la mission IA ont confirmé l’existence de ces réserves
techniques et permis d’imaginer des cas d’usage alternatifs aux limites inhérentes à la
génération de résumés.

Ainsi, il pourrait être envisagé d’associer ou de substituer à la génération de résumés un
SIA qui mettrait en évidence au sein des corpus juridiques et des écritures les passages
qui apparaissent pertinents sous la forme de surlignages.

Cette solution technologique permettrait ainsi de garantir un niveau élevé de contrôle
humain sur les résultats du SIA à partir des premiers éléments identifiés et mis en
évidence dans le texte.

Il peut également être envisagé de ne résumer par IA que les éléments pertinents
préalablement sélectionnés à la lecture par le magistrat81.

➢ Evaluation du cas d’usage :

La génération de résumés automatiques s’appuyant sur une exploitation des écritures des
parties parait devoir être abordée avec beaucoup de prudence au regard des enjeux
juridiques et éthiques qui s’y attachent.

81
Voir IA générative et décision du juge,E. Legrand et M. Popa-Fabre, impact du numérique sur la justice,
vo 2, oct. 2024, IERDJ

Par ailleurs, le manque de fiabilité de l’IA et la dégradation de la qualité qui en découlerait
compte tenu des technologies existantes au jour du rapport conduisent le groupe de travail
à écarter ce cas d’usage en l’état.

La solution alternative identifiée par le groupe de travail et reposant sur une sélection par
le conseiller des éléments à synthétiser ou une mise en valeur dans le corps du texte des
éléments recherchés semble en revanche poser de moindres difficultés d’ordre éthique
comme technique.

Conciliation avec les droits fondamentaux                        1
Critères Ethiques
Développement durable : frugalité des algorithmes                1
Mise en conformité règlementation IA                             1
Critères Juridiques
Mise en conformité règlementation données personnelles           1
Gain de qualité                                                  0
Critères Fonctionnels
Gain d'efficacité                                                2
Disponibilité de la donnée                                       2
Critères Techniques
Preuve de faisabilité technique                                  1
Ressources en data science                                       2
Ressources métier                                                1
Critères Economiques    Autres ressources (Designer, Devops)                             2
Puissance et temps de calcul (entrainement)                      2
Coût d'exploitation                                              2

§ 2 – Publication : proposition de résumé ou de sommaires pour
publication au Bulletin ou à la Lettre de chambre, résumés de
vulgarisation en vue d’une diffusion pour le grand public

En complément du cas d’usage précédent la génération de résumés extraits à partir de la
Lettre des décisions de justice à des fins de vulgarisation ou d’enrichissement pourrait
être également appréhendée.

➢ Evaluation du cas d’usage :

L’analyse du précédent cas d’usage est reproductible ici. Bien que la sensibilité du SIA
soit moindre ici compte tenu de son application postérieurement au prononcé de la
décision, le manque de précision et de fiabilité des systèmes d’IA générative conduit à
exclure ce projet de génération automatique de résumés.

Conciliation avec les droits fondamentaux                    3
Critères Ethiques
Développement durable : frugalité des algorithmes            1
Mise en conformité règlementation IA                         3
Critères Juridiques
Mise en conformité règlementation données personnelles       2
Gain de qualité                                              0
Critères Fonctionnels
Gain d'efficacité                                            1
Disponibilité de la donnée                                   2
Critères Techniques
Preuve de faisabilité technique                              2
Ressources en data science                                   2
Ressources métier                                            1
Critères Economiques    Autres ressources (Designer, Devops)                         2
Puissance et temps de calcul (entrainement)                  2
Coût d'exploitation                                          2

Section 5 - Amélioration du titrage

Le titrage constitue un enrichissement des décisions publiées par la Cour de cassation au
bulletin ou au rapport annuel. Cette opération, réalisée manuellement par des juristes du
SDER, permet d’associer une chaine de mots-clés, ou maillons, à un « sommaire » rédigé
par le conseiller rapporteur, qui met en exergue la portée juridique de la décision publiée.

Cette opération chronophage est précieuse en ce qu’elle permet une meilleure
classification des décisions publiées au sein des bases Jurinet et Judilibre et une mise en
relation des décisions présentant les mêmes titrages entre elles.

➢ Evaluation du cas d’usage :

Les résultats intermédiaires du projet Divergences ont mis en évidence la capacité du
SDER à développer à très court terme une interface de titrage semi-automatique des
décisions publiées au bulletin ou au rapport. Cette technologie s’appuie sur de petits
modèles de langage, peu énergivores grâce à la qualité des données qui ont pu être
exploitées lors de son entrainement.

Cette fonctionnalité constituerait un gain de temps pour les agents du SDER ainsi qu’un
gain potentiel de qualité en ce qu’elle permettrait d’optimiser la réutilisation des maillons
de titrage préexistant et ainsi d’améliorer la classification des décisions au sein de la base
Jurinet. Elle pourrait également être utilisée par les chambres dans la constitution des
feuilletons internes.

Une phase de test, idéalement en double aveugle, devrait toutefois être prévue afin de
vérifier que la qualité des titrages générés automatiquement ou semi-automatiquement
n’est pas inférieure à la qualité actuelle des titrages créés humainement.

Conciliation avec les droits fondamentaux                        3
Critères Ethiques
Développement durable : frugalité des algorithmes                3
Mise en conformité règlementation IA                             3
Critères Juridiques
Mise en conformité règlementation données personnelles           3
Gain de qualité                                                  2
Critères Fonctionnels
Gain d'efficacité                                                2
Disponibilité de la donnée                                       3
Critères Techniques
Preuve de faisabilité technique                                  3
Ressources en data science                                       3
Ressources métier                                                2
Critères Economiques    Autres ressources (Designer, Devops)                             3
Puissance et temps de calcul (entrainement)                      3
Coût d'exploitation                                              3

Chapitre 5 – Cas d’usage du greffe
Section 1 – Aide à la rédaction d’ordonnances de désistement
Le demandeur qui a introduit un pourvoi en cassation peut se désister de son pourvoi et
mettre fin à l’affaire en cours.

Le greffe de la Cour prépare en moyenne 2 000 décisions de désistement par an.

Ce travail préparatoire suppose pour le greffier d’identifier le contexte procédural du
pourvoi à l’occasion duquel est présentée une requête en désistement. Si les désistements
dans des pourvois avec un seul demandeur ne posent guère de difficultés, les vérifications
à opérer sont nécessairement plus longues lorsqu’il y a plusieurs demandeurs et/ou
défendeurs au pourvoi.

En cas de complexité procédurale, le greffier sollicite les instructions préalables du
président puis procède à la formalisation de la décision de désistement.

La préparation de ces décisions de désistement mobilise ainsi fortement le greffe de la
Cour.

Par conséquent, la possibilité d’une assistance de l’IA sur cette tâche allègerait la charge
de travail des greffiers. En outre, les délais de traitement des pourvois en seraient
nécessairement réduits.

➢ Evaluation du cas d’usage :

La mise en œuvre de ce cas d’usage relève d’un système expert élaboré. S’il n’apparait
donc pas complexe techniquement, ni coûteux en ce qu’il ne repose pas sur une IA
générative de dernière génération, sa mise en œuvre supposera cependant un
investissement considérable d’un expert métier afin de retranscrire en système expert
l’articulation de l’ensemble des règles juridiques applicables.

Conciliation avec les droits fondamentaux                  2
Critères Ethiques
Développement durable : frugalité des algorithmes          2
Mise en conformité règlementation IA                       1
Critères Juridiques
Mise en conformité règlementation données personnelles     2
Gain de qualité                                            1
Critères Fonctionnels
Gain d'efficacité                                          3
Disponibilité de la donnée                                 2
Critères Techniques
Preuve de faisabilité technique                            1
Critères Economiques    Ressources en data science                                 2

Ressources métier                                                1
Autres ressources (Designer, Devops)                             2
Puissance et temps de calcul (entrainement)                      2
Coût d'exploitation                                              2

Section 2 – Aide à l’établissement par le greffe des certificats
de non-pourvoi
Le certificat de non-pourvoi (CNP), délivré en matière civile par le greffe de la Cour de
cassation, atteste qu’au jour de sa délivrance il n’y a pas de pourvoi formé ni de demande
d’aide juridictionnelle enregistrée en vue de former un tel pourvoi.

Concrètement, le greffe est ainsi saisi, majoritairement par voie électronique, de
demandes de CNP à raison de 20 à 30 demandes quotidiennes. Ces demandes ne sont
assujetties à aucun formalisme légal.

La tâche de rédaction des CNP s’appuie en grande partie sur des trames mais suppose que
le courrier de saisine contienne la copie de la décision attaquée et de sa signification. Or,
il apparait que de nombreux mails incomplets sont adressés au greffe, ce qui suscite une
correspondance entre le greffe et les demandeurs.

Un SIA à même d’analyser les pièces jointes adressées électroniquement à la Cour et de
générer des relances types en cas d’insuffisance des pièces produites permettrait ainsi
d’alléger considérablement la charge de travail associée à cette activité du greffe.

Un cas d’usage similaire a été identifié par le Conseil d’Etat pour la délivrance de
certificats de non-recours.

Par ailleurs, la détection par ce même SIA de termes du courrier permettant
manifestement de réorienter le justiciable vers une autre autorité compétente permettrait
également d’accélérer le processus (identification des termes « tribunal administratif » ou
« cour administrative d’appel » par exemple). Il apparait en effet que de nombreux
courriers sont à tort adressés à la Cour de cassation.

➢ Evaluation du cas d’usage :

La mise en place d’un SIA permettrait ici de remédier à une communication par courriel
sans utiliser le formulaire dédié disponible sur le site de la Cour de cassation.

L’analyse des pièces produites en pièces jointes, qui supposerait un procédé de computer
vision, apparaît démesurément coûteuse et incertaine quant à la qualité des documents
produits.

Conciliation avec les droits fondamentaux                3
Critères Ethiques
Développement durable : frugalité des algorithmes        0
Mise en conformité règlementation IA                     3
Critères Juridiques
Mise en conformité règlementation données personnelles   1
Gain de qualité                                          0
Critères Fonctionnels
Gain d'efficacité                                        3
Disponibilité de la donnée                               1
Critères Techniques
Preuve de faisabilité technique                          1
Ressources en data science                               1
Ressources métier                                        2
Critères Economiques    Autres ressources (Designer, Devops)                     2
Puissance et temps de calcul (entrainement)              1
Coût d'exploitation                                      1

CONCLUSION

A l’issue de ses travaux, le groupe a pu identifier des pistes susceptibles d’être priorisées
pour le développement de l’IA à la Cour de cassation.

En premier lieu, certains cas d’usage relativement simples et ne posant pas de
difficulté juridique ou éthique apparaissent en mesure d’offrir des gains
fonctionnels intéressants, sans nécessiter d’investissements lourds.

Il s’agit en particulier du cas d’usage transversal de structuration et d’enrichissement des
documents82, qui pourrait bénéficier à de nombreux autres cas d’usage, qu’ils soient
relatifs à l’exploitation des écritures des parties83, à l’aide à la recherche et l’exploitation
des bases de données documentaires84 ou encore à l’aide à la rédaction85.

Ces cas d’usage trouveraient un complément et un prolongement très utiles dans un outil
d’aide à la vérification des règles d’écritures et des normes de saisie en vigueur à la Cour
de cassation86.

Il peut également s’agir du cas d’usage de moteur de recherche sémantique dans les bases
de données documentaires, s’il était préféré ne pas développer d’emblée des RAG ou
outils conversationnels de recherche qui répondent aux mêmes finalités.

Dans le cas où tout ou partie de ces projets seraient retenus, ils pourraient faire l’objet de
développements internes à intégrer au plan de charge des équipes en place.

En deuxième lieu, certains cas d’usage, plus complexes quant aux critères d’analyse
juridiques, éthiques ou techniques, nécessitent un investissement plus lourd, mais
qui apparaît pleinement justifié par les résultats attendus de manière établie par la
littérature scientifique et l’état de l’art.

Il s’agit, en ce qui concerne l’exploitation des écritures des parties, des cas d’usage de
recherche de connexité matérielle et intellectuelle87 ainsi que des cas d’usage de détection
des précédents et rapprochements de jurisprudence dans l’analyse des mémoires
ampliatifs88.

Il s’agit également des cas d’usage relatifs à l’exploitation des bases de données
documentaires : les RAG ou outils conversationnels de recherche dans les bases de

82
Chapitre 1 – Cas d’usage transversaux : structuration et enrichissement des documents
83
Chapitre 2 – L’exploitation des écritures des parties
84
Chapitre 3 – Aide à la recherche et exploitation des bases de données documentaires
85
Chapitre 4 – Aide à la rédaction
86
Chapitre 4, section 3, §1 et §2
87
Chapitre 2, section 2 – Détection de connexité matérielle et intellectuelle
88
Chapitre 2, section 3, paragraphe 3 – détection des précédents et rapprochements de jurisprudence au
sein des décisions rendues par la Cour de cassation

données à usage interne et externe89 ou encore les cas d’usage d’aide aux rapprochements
de jurisprudence, divergences internes à la Cour de cassation, voire éventuellement
divergences entre la jurisprudence de la Cour de cassation et des décisions des juridictions
du fond90.

De même la recherche dans les bases de données de jurisprudence d’éléments utiles aux
travaux de l’observatoire des litiges judiciaires (questions de droit nouvelles, divergences
entre décisions du fond, litiges sériels, questions d’intérêt sociétal), quoique présentant
une certaine complexité sémantique, constitue une piste très intéressante.

Pour ces cas d’usage, la voie d’action privilégiée reposerait essentiellement sur les
ressources internes de la Cour de cassation, qui devraient être renforcées, en particulier
en ce qui concerne les ressources nécessaires à la conduite de projet, mais parfois avec
l’apport nécessaire de ressources externes.

En outre, le développement de certains cas d’usage pourrait reposer sur des partenariats
lorsque les objectifs peuvent être partagées avec d’autres acteurs.

A cet à égard, la collaboration d’ordre scientifique et technique sur ces cas d’usage
pourrait s’inscrire dans le cadre du partenariat de la Cour de cassation avec Sorbonne
Cluster for Artificial Intelligence (SCAI) ou encore dans celui envisagé avec d’autres
partenaires institutionnels et universitaires sur l’exploitation de la jurisprudence.

Des partenariats avec d’autres acteurs institutionnels seraient de nature à permettre
d’élargir les projets susceptibles d’être envisagés. Ainsi en irait-il de l’outil de recherche
documentaire pour l’exploitation des travaux parlementaires91.

Il serait, de façon plus générale, très opportun d’envisager des partenariats avec le Conseil
d’Etat, dont les missions juridictionnelles et de diffusion de la jurisprudence sont très
proches de celles de la Cour de cassation. Des échanges peuvent également se poursuivre
avec d’autres professions du droit pour identifier d’éventuelles synergies.

En troisième lieu, le groupe de travail souligne l’intérêt de cas d’usage présentant à
ce stade des problématiques éthiques, juridiques et techniques réelles mais qui sont
très prometteurs.

Il s’agit du cas d’usage d’aide à la rédaction reposant essentiellement sur l’analyse des
affaires précédentes92. Ce cas d’usage pourrait offrir un gain très important de qualité et
d’efficacité dans l’exploitation, par la Cour de cassation, de sa propre jurisprudence de la
manière la plus adaptée à une affaire nouvelle. Toutefois, cela ne peut passer que par une
réflexion juridique et éthique approfondie ainsi que par une participation directe aux
avancées scientifiques de l’état de l’art.

89
Chapitre 3, sections 1 et 2
90
Chapitre 3, section 5
91
Chapitre 3, section 3
Chapitre 4, section 1

Ce projet paraît particulièrement important pour permettre à la Cour de cassation de se
doter d’outils performants, dans une approche comparable à ce qui est proposé par des
acteurs privés à d’autres professions du droit, tout en garantissant sa conformité aux
principes juridiques et éthiques applicables, notamment par sa fiabilité et sa transparence.

Un tel projet ne peut être mené seul et sans investissement conjoint. Il répond à des
problématiques communes à d’autres hautes juridictions de cassation en Europe. Il
paraîtrait particulièrement adapté au groupe de travail de mener le développement de ce
cas d’usage dans le cadre de la réponse à un appel à projets de l’Union européenne.

De même, le cas d’usage portant sur l’aide à la rédaction des litiges sériels, s’il présente
une certaine technicité, représenterait un gain d’efficacité et de qualité pour la Cour.

Le groupe de travail considère que les autres cas d’usage étudiés, s’ils ne sont pas dénués
d’intérêt, sont moins prioritaires à ce jour compte tenu, le plus souvent, de la charge
importante qu’ils peuvent représenter sans garantie de résultats satisfaisants ou pour un
gain fonctionnel moins important. Cela ne signifie pas pour autant qu’ils ne pourraient
pas être développés avec profit, à l’avenir, au regard de l’évolution de certains critères,
qu’il s’agisse, notamment, de la disponibilité de la donnée ou de l’état de l’art.

Le groupe de travail souligne aussi particulièrement l’interaction très forte qui
existe entre les projets d’IA et le bénéfice d’un système d’information solide, fiable,
centré sur les besoins des utilisateurs et prenant en considération des objectifs de
bonne structuration et conservation des données utiles. De surcroît, de nombreux
projets, pour lesquels un apport de l’IA a pu être envisagé, doivent reposer en réalité sur
une amélioration des applicatifs métiers déployés à la Cour de cassation sans recours à
l’IA.

Bien que la réflexion du groupe de travail ait été centrée sur les cas d’usage pour les
besoins propres de la Cour, plusieurs de ceux dont il a été préconisé le développement
pourraient intéresser l’ensemble des juridictions. Ainsi l’usage des SIA documentaires de
recherche dans les bases de données interne et externe, comme les SIA d’analyse de
données jurisprudentielles massives ont vocation à être accessibles aux magistrats des
juridictions du fond. De même les cas d’usage d’aide à la rédaction de travaux à la Cour
de cassation pourraient peut-être aboutir à la création de technologies susceptibles de
contribuer à l’élaboration d’outils adaptés aux besoins des juridictions du fond.

Par ailleurs, la méthodologie d’évaluation des cas d’usage suivie par le groupe de
travail parait pouvoir être également utilisée par les juridictions qui s’inscriraient
dans une démarche similaire et souhaiteraient par exemple à leur tour, comme certaines
l’ont déjà fait avec l’aide de la DINUM, développer et expérimenter des programmes
d’IA pour leurs besoins spécifiques.

A cet égard, le groupe de travail relève que la démarche éthique doit primer, en
complément de la conformité juridique aux règles directement applicables en matière de
protection des données et d’intelligence artificielle, afin de garantir l’utilisation d’une IA
vertueuse, pleinement respectueuse des droits fondamentaux, de l’équilibre de la
procédure et de l’office du juge. C’est à cette condition, essentielle, que l’intelligence

artificielle, dont le groupe de travail apprécie tout le potentiel au service de la justice,
pourra véritablement renforcer la capacité du juge à remplir son office dans un état de
droit.

Il paraît par ailleurs important de rappeler que chaque utilisateur de système
d’intelligence artificielle doit veiller à l’utiliser de manière conforme au droit et à
l’éthique, ce qui peut nécessiter une obligation de formation et une vigilance permanente
qui peut s’inscrire dans le cadre d’une charte ou d’obligations déontologiques.

En outre, le groupe de travail considère que l’analyse éthique des cas d’usage de l’IA,
effectuée dans le présent rapport au stade d’une première réflexion sur les outils à
développer, devrait se poursuivre de manière continue tout au long du cycle de vie d’un
projet, jusqu’à la décision, le cas échéant, de l’abandonner. La mise en œuvre de cette
méthode d’évaluation « de bout en bout » pose aussi la question de la gouvernance
du développement de l’IA judiciaire.

Le groupe de travail propose ainsi l’instauration d’un comité de suivi du développement
des SIA à la Cour composé notamment de magistrats et de scientifiques du laboratoire
d’innovation du SDER ainsi que des autres services de la Cour. Un des objets de ce comité
pourrait être d’évaluer les projets déployés, le cas échéant au cours de phases
expérimentales, au regard de l’ensemble des critères mis en avant par le groupe de travail,
notamment celui de l’impact des SIA sur les droits humains. Il pourrait, à cet effet, dans
le cadre de ces travaux, faire appel à des chercheurs en droit, en data science ou en
sociologie.

Il conviendra aussi que la spécificité de l’activité juridictionnelle soit prise en compte
dans le cadre du contrôle de la mise en œuvre du règlement IA par les autorités nationales
compétentes. En complément, la question de la création, à l’échelle de l’institution, d’un
comité consultatif d’éthique pour les SIA judiciaires, se posera, ainsi que la place que
devra y tenir la Cour de cassation. Dans la mesure où ce comité serait notamment consulté
sur l’impact sur les droits humains des SIA utilisées par les magistrats dans le cadre de
leur activité juridictionnelle, son indépendance doit être assurée.

ANNEXES

ANNEXE 1 : LES LARGES MODELES DE LANGAGE :
UNE REVOLUTION DANS L’INTELLIGENCE
ARTIFICIELLE

L’intelligence artificielle connaît actuellement une révolution majeure grâce à
l’émergence des modèles de langage, communément appelés LLM (Large Language
Models). Ces systèmes sophistiqués transforment profondément notre manière d’interagir
avec les technologies numériques, ouvrant des perspectives inédites dans de nombreux
domaines, y compris celui du droit. Cette présentation vise à éclairer les professionnels
du droit sur la nature de ces technologies, leurs créateurs et leurs implications potentielles
pour la pratique juridique.

I. Comprendre les Modèles de Langage

Les modèles de langage représentent l’aboutissement de décennies de recherche en
intelligence artificielle. Ces systèmes complexes, qualifiés de "large" en raison de leur
taille considérable, sont capables de comprendre et de générer du langage naturel avec
une sophistication sans précédent. Leur fonctionnement repose sur l’analyse de vastes
corpus de textes, englobant la littérature mondiale, les publications scientifiques, et une
multitude de documents techniques et professionnels.

L’architecture qui sous-tend ces modèles, baptisée "Transformer", constitue une
innovation majeure introduite par Google en 2017. Cette avancée technique permet aux
systèmes de saisir les subtilités du langage en analysant simultanément les relations entre
différents éléments d’un texte, quelle que soit leur position dans la séquence. Cette
capacité leur confère une compréhension contextuelle remarquable, proche de celle d’un
lecteur humain.

Un aspect particulièrement fascinant de ces modèles réside dans leur apprentissage non
supervisé. Contrairement aux systèmes traditionnels qui nécessitent une intervention
humaine constante pour leur apprentissage, les LLM développent leur compréhension de
manière autonome en prédisant les éléments manquants ou suivants dans une séquence
de texte. Cette approche leur permet d’acquérir une connaissance générale
extraordinairement vaste et nuancée.

II. Les Acteurs Majeurs et leurs Innovations

Le paysage des modèles de langage est dominé par plusieurs acteurs majeurs, chacun
apportant sa vision et ses innovations spécifiques. OpenAI, entreprise californienne

fondée en 2015, s’est imposée comme un leader incontesté avec son modèle GPT-4.
Initialement créée comme une organisation à but non lucratif, OpenAI a évolué vers un
modèle commercial tout en maintenant une mission éthique forte. Son partenariat
stratégique avec Microsoft, matérialisé par un investissement de plusieurs milliards de
dollars, lui a permis de développer des applications révolutionnaires comme ChatGPT.

Sur la scène européenne, Mistral AI émerge comme un acteur prometteur. Cette entreprise
française, fondée en 2023 par d’anciens chercheurs de DeepMind et Meta, adopte une
approche novatrice centrée sur l’efficience et l’open source. Leurs modèles, notamment
Mistral 7B et Mixtral 8x7B, démontrent qu’il est possible d’atteindre des performances
remarquables avec des architectures plus compactes et économes en ressources.

Hugging Face, entreprise fondée en 2016, s’est imposée comme une infrastructure
centrale dans l’écosystème de l’IA en créant la plus grande plateforme de partage de
modèles open source au monde. Initialement focalisée sur le traitement du langage
naturel, l’entreprise franco-américaine a développé une communauté dynamique de plus
d’un million de développeurs et chercheurs. Sa plateforme héberge désormais des
dizaines de milliers de modèles et ensembles de données, facilitant ainsi l’accès et le
déploiement des innovations en IA. À travers ses outils de développement et sa
bibliothèque Transformers, devenue une référence dans le domaine, Hugging Face joue
un rôle crucial dans la démocratisation des modèles de langage et promeut activement
une approche ouverte et collaborative de l’intelligence artificielle.

En Asie, Alibaba se distingue par le développement de sa série Qwen. Ces modèles, fruit
des efforts d’Alibaba Cloud, s’inscrivent dans la stratégie chinoise d’indépendance
technologique. Leur particularité réside dans leur excellence en traitement multilingue,
notamment pour la langue chinoise, et leurs capacités multimodales avancées qui leur
permettent de traiter aussi bien le texte que les images.

III.Implications pour la Pratique Juridique

L’intégration des modèles de langage dans le domaine juridique ouvre des perspectives
prometteuses tout en soulevant des questions importantes. Dans le domaine de l’analyse
documentaire, ces systèmes permettent d’examiner rapidement des volumes
considérables de documentation juridique, identifiant automatiquement les précédents
pertinents et extrayant les informations essentielles des contrats et textes de loi. Cette
capacité transforme la recherche juridique, permettant aux professionnels de se
concentrer sur les aspects stratégiques de leur travail.

L’assistance à la rédaction constitue un autre domaine d’application majeur. Les LLM
peuvent suggérer des formulations juridiques appropriées, vérifier la cohérence des
arguments, et faciliter la standardisation des documents. Cette assistance permet
d’optimiser le temps consacré aux tâches rédactionnelles tout en maintenant un haut
niveau de qualité et de précision.

Cependant, l’utilisation de ces technologies dans le contexte juridique nécessite une
approche prudente et réfléchie. La question de la fiabilité demeure centrale : les modèles

de langage, malgré leur sophistication, peuvent parfois générer des "hallucinations" ou
des erreurs. La supervision humaine reste donc indispensable, particulièrement dans un
domaine où la précision et l’exactitude sont cruciales.

La protection des données constitue un autre enjeu majeur. L’utilisation de ces
technologies doit s’accompagner de mesures strictes garantissant la confidentialité des
informations sensibles et la conformité avec les réglementations en vigueur, notamment
le RGPD. Les professionnels du droit doivent donc développer des protocoles adaptés
pour intégrer ces outils tout en préservant leurs obligations déontologiques.

IV.        Application aux cas d’usage de la Cour

Le développement et la mise en production des différents cas d’usage identifiés au sein
de la Cour de cassation nécessitent une étude précise des différents modèles de langage
disponibles au grand public afin d’optimiser les performances et les coûts d’exploitation.
Plusieurs critères doivent être pris en compte dans le choix du ou des modèles qui seront
utilisés :
• Une bonne maîtrise du français, ce qui implique un modèle entraîné uniquement
sur la langue française ou un modèle multilingue avec une part significative de
données d’entrainement en français ;
•   La taille du modèle qui va définir notre capacité à entraîner puis utiliser le modèle
sur différentes architectures (ordinateurs personnels, ressources GPUs internes à
la Cour, super-calculateur, …) ;
•   Une compréhension approfondie du raisonnement juridique et de la terminologie
spécialisée. Cela nécessite que le pré-entraînement du modèle inclut un corpus
juridique francophone conséquent. Il est cependant plus probable qu’il soit
nécessaire d’effectuer un affinement du modèle choisi sur nos données
spécifiques ;
•   Une taille de contexte suffisante pour traiter des documents juridiques qui peuvent
être longs.
Outre ces critères déterminants pour proposer des applications qualitatives et
fonctionnelles, d’autres aspects doivent être pris en compte, notamment dans des soucis
d’éthique :

•   La licence d’exploitation du modèle, il faut privilégier les licences ouvertes
(Apache 2.0, MIT) ou permissives ;
•   L’origine des données d’entraînement afin de respecter la conformité aux droits
d’auteurs, au règlement RGPD et au règlement IA. Dans le cadre du raisonnement
juridique, il peut être judicieux d’éviter d’utiliser un modèle entrainé uniquement
sur des données juridiques provenant de pays pratiquant la common law ;

•   L’auteur du modèle de langage, de nombreux acteurs développent des LLMs, que
ce soit des multinationales étrangères, des acteurs privés français ou bien des
laboratoires de recherche publique.
Dans ce cadre, un état des lieux non exhaustif présentant différents modèles
potentiellement adaptés est proposé ci-dessous. Il convient de mentionner que le
développement de LLMs est un secteur très actif ce qui rend l’analyse des différentes
publications de modèles de langage difficile à suivre.

V. Panorama des Principaux Modèles de Langage

Dans le paysage actuel des modèles de langage, nous pouvons distinguer trois grandes
catégories d’acteurs : les modèles commerciaux propriétaires, les modèles open source,
et les modèles spécialisés pour le français. Voici une analyse détaillée de ces différentes
solutions.

A. Les Modèles Commerciaux Propriétaires

GPT-4o (OpenAI)
Accessible uniquement via API, ce modèle généraliste se distingue par ses capacités
exceptionnelles en compréhension contextuelle et en génération de contenu.
Particulièrement performant en français, il est largement utilisé par les éditeurs juridiques
et les legal techs dans leurs applications RAG. Cependant, son utilisation nécessite un
accord commercial avec OpenAI et présente des coûts d’utilisation significatifs. Sa taille
exacte n’est pas publique, mais elle est estimée à plus de 1 000 milliards de paramètres.

Claude 3.5 Sonnet (Anthropic)
Dernier né de la famille Claude, ce modèle se distingue par sa capacité à traiter des
contextes très longs (jusqu’à 200 000 tokens) et sa fiabilité accrue. Ses performances en
français sont excellentes, et il est particulièrement adapté aux tâches nécessitant un
raisonnement rigoureux. Comme GPT-4, il n’est accessible que via API et nécessite un
accord commercial.

B. Les Modèles Open Source de Nouvelle Génération

La famille Mistral (Mistral AI)
L’entreprise française Mistral AI a développé des modèles remarquables par leur
efficience. Certains sont accessibles uniquement via une API payante, comme Mistral
Large, mais d’autres sont disponibles gratuitement et libre d’utilisation :
• Mistral 7B
o 7 milliards de paramètres ;

o Modèle ouvert disponible pour la communauté sous licence d’utilisation
Apache 2.0 (licence permissive qui permet une utilisation libre, y compris
à des fins commerciales, sans restriction majeure) ;
o Ce modèle multilingue (entrainé sur 5% de données en français) a été
conçu pour surpasser les modèles de taille similaire, et même des modèles
plus grands, dans diverses tâches, y compris le codage et le raisonnement.
Il est optimisé pour des performances élevées tout en maintenant une
efficacité computationnelle.
•   Mixtral 8x7B
o Architecture de 45 milliards de paramètres, avec seulement 12,9 milliards
de paramètres actifs grâce à une architecture de type « Mixture of
Experts » (MoE) ;
o Modèle ouvert disponible pour la communauté sous licence d’utilisation
Apache 2.0 ;
o Mixtral 8x7B est conçu pour surpasser des modèles plus grands sur la
plupart des benchmarks, tout en offrant une inférence plus rapide. Il
dispose d’une fenêtre de contexte de 32 000 tokens et offre des capacités
multilingues.
•   Mistral Small 3
o 24 milliards de paramètres ;
o Modèle ouvert disponible pour la communauté sous licence d’utilisation
Apache 2.0 ;
o Lancé le 30 janvier 2025, Mistral Small 3 est le dernier modèle ouvert de
la famille Mistral et atteste de gains de performances significatifs par
rapports aux précédents.

La famille Qwen2.5 (Alibaba)
Disponible en plusieurs tailles (de 0.5B à 72B paramètres), ce modèle multilingue se
distingue par sa polyvalence. La version 72B offre des performances proches de GPT-4
sur certaines tâches. Sa licence Apache 2.0 et son support multilingue en font une option
intéressante, bien que ses performances en français soient moins documentées que celles
des autres modèles.

La famille OLMo 2 (Allen AI)
La famille OLMo comprend des modèles de 7 milliards (7B) et 13 milliards (13B) de
paramètres. Ces modèles sont entièrement open source et disponibles pour la
communauté. Ils sont distribués sous la licence Apache 2.0. Les données d’entraînement
ainsi que le code source utilisés pour ces modèles sont ouverts et accessibles, permettant
aux chercheurs de facilement reproduire les résultats ainsi que d’examiner et d’utiliser les
ensembles de données pour leurs propres travaux.

C. Les modèles spécialisés en langues européennes et en
français

Modèle Lucie (OpenLLM France)
Lucie-7B est un modèle de 7 milliards de paramètres. Le modèle est disponible en open
source pour la communauté. Il est distribué sous la licence Apache 2.0, offrant des libertés
d’utilisation étendues. Les données d’entraînement ainsi que le code source utilisés pour
ces modèles sont ouverts et accessibles.

Modèle CroissantLLM (CentraleSupélec & des startups françaises)
CroissantLLM est un modèle de 1,3 milliard de paramètres, disponible en open source
pour la communauté. Il est distribué sous la licence Apache 2.0. Les ensembles de
données utilisés pour l’entraînement, incluant des sources en français et en anglais, sont
disponibles publiquement ainsi que le code source complet pour la formation et
l’évaluation du modèle, favorisant la transparence et la collaboration.

Modèle EuroLLM-9B (UTTER - Unified Transcription and Translation for
Extended Reality, financé par Horizon Europe, le programme-cadre de recherche
et d’innovation de l’Union européenne)
EuroLLM est un modèle de 9 milliards de paramètres disponible en open source. Il est
distribué sous la licence Apache 2.0. Les informations sur la disponibilité des données
d’entraînement et le code source ne sont pas fournies.

Modèle Pharia-1-LLM-7B-control (Aleph Alpha)
Pharia est un modèle de 7 milliards de paramètres disponible en open source. Il est
distribué sous la licence Open Aleph, permettant une utilisation à des fins de recherche
non commerciale et éducative. Les données d’entraînement ne sont pas disponibles
directement mais une description très détaillée de l’obtention et du traitement de celles-
ci est disponible. Il est également mentionné que les données sont conformes aux
règlements européens et nationaux, notamment pour le respect des droits d’auteur et de
la vie privée.

Modèle ARIA 7B
Aria est un modèle à 7 milliards de paramètres disponible en open source. Il est distribué
sous la licence Llama 2, permettant une utilisation commerciale conformément aux
termes de cette licence. Le modèle a été entraîné sur un ensemble de données de haute
qualité en français, mais la disponibilité publique de ces données n’est pas précisée.

Modè   Paramè    Performances         Disponi Code/Don         Provena
le     tres                           bilité en nées/Lice      nce
français nce
Mistr     7,3B       Surpasse Llama 2 13B Oui (5% /Apache 2.0               Privé
al 7B                et Llama 1 34B sur des                                 (Mistral AI)
plusieurs benchmarks. données
Excellente

performance en code multilin
et raisonnement.    gues).
Mistr 24B       Performances élevées      Oui      /Apache 2.0         Privé
al   3          en compréhension de       (données                     (Mistral AI)
24B             texte et en génération    multilin
de contenu.               gues).
Llama 8B        Performances              Oui (5% /Llama    3.1 Privé (Meta)
-3 8B           exceptionnelles     en    des      Community
compréhension        et   données License
génération de langage,    multilin
code, et raisonnement.    gues)
OLM      13B    Surpasse      Llama-2 Non            /Apache 2.0       Public (AI2)
o 13B           13B et Qwen 2.5 7B spécifié
sur          plusieurs
benchmarks, avec une
consommation
énergétique réduite.
Qwen     7B     Performances solides      Oui        /Apache 2.0       Privé
2.5 7B          en génération de texte    (support                     (Alibaba)
et en raisonnement,       multilin
avec    un     support    gue)
multilingue étendu.
Qwen     72B    Performances        de    Oui        /Apache 2.0       Privé
2.5             pointe              en    (support                     (Alibaba)
32B             compréhension       de    multilin
langage      et     en    gue)
génération de code,
avec    un      support
multilingue.
DeepS    671B   Performances              Oui        /MIT              Privé
eek-            impressionnantes en       (support                     (DeepSeek
V3              raisonnement              multilin                     AI)
complexe, mais avec       gue)
des problèmes de
répétition signalés.
Open     7B     Performances solides      Oui       /Apache 2.0        Public
LLM-            en français, optimisé     (spéciali                    (OpenLLM
Franc           pour      les  tâches     sé     en                    France)
e               linguistiques             français)
Lucie           spécifiques        au     .
7B              français.

EuroL 9B             Performances             Oui       /Apache 2.0   Public (Utter
LM                   équilibrées         en   (spéciali               Project)
9B                   multilingue, avec une    sé     en
attention particulière   langues
aux           langues    europée
européennes.             nnes).
Aleph     7B         Performances solides Non           /Open Aleph Privé (Aleph
-                    en génération de texte spécifié    License      Alpha)
Alpha                et en contrôle de                  (utilisation
Phari                sortie.                            non
a 7B                                                    commerciale)
Farad     7B         Performances           Non         / Llama 2 Privé
aylab                compétitives       en spécifié     Community    (Faraday
ARIA                 génération de texte et             License      Lab)
7B                   en compréhension de                (utilisation
langage.                           commerciale)
Croiss    1.3B       Performances solides     Oui       /MIT          Public
ant                  en français, optimisé    (spéciali
LLM                  pour      les  tâches    sé     en
Base                 linguistiques            français)
spécifiques        au    .
français.

ANNEXE 2 : ETUDES DU SERVICE DES RELATIONS
INTERNATIONALES

SERVICE DES RELATIONS INTERNATIONALES

L’utilisation de l’intelligence artificielle dans le système judiciaire en Argentine93

Contexte et objectifs

Avec le développement de l’outil Prometea, l’Argentine a été pionnière dans l’utilisation de
l’intelligence artificielle (IA) par le système judiciaire. Cet outil a été développé par le
Laboratoire de l’Innovation et de l’Intelligence Artificielle de la faculté de droit de l’Université
de Buenos Aires en collaboration avec le bureau du parquet de Buenos Aires, et il est utilisé
judiciairement depuis octobre 2017. Son objectif principal est d’accélérer les processus
bureaucratiques et décisionnels dans les affaires judiciaires en fournissant des solutions
automatisées à des litiges de différentes natures. Le système repose sur une base de données
juridiques volumineuse et utilise des algorithmes pour proposer, par similarité, des solutions
à des litiges.

Prometea a été adapté et déployé dans d’autres pays, notamment sous le nom de PretorIA
en Colombie, démontrant l’efficacité prometteuse de cette technologie dans diverses
juridictions.

Fonctionnalités et efficacité

Prometea a été entraîné sur 2400 jugements et 1400 avis juridiques préalables du parquet.
L’outil fonctionne de la manière suivante. Dès qu’un dossier arrive dans le bureau d’un
procureur, ce dernier charge son numéro dans l’outil. Par suite, Prometea recherche le

93
CORVALAN Juan G., LE FEVRE CERVINI Enzo Maria, “Prometea experience. Using AI to optimize
public institutions”, CERIDAP, 2020, Fascicolo 2/2020; Explora Latam, “Prometea”.

numéro de dossier et l’associe à un autre dossier. Il lit ensuite les décisions de première et de
deuxième instance du système judiciaire de la ville et analyse en tout plus de 300 000
documents. Grâce à la recherche et la détection de certains mots-clés prédéfinis, Prometea
génère un modèle d’avis sur la manière dont l’affaire devrait être résolue. Le document est
ensuite vérifié par l’huissier de justice compétent qui peut l’éditer, le télécharger et l’imprimer.

Prometea propose des solutions automatisées pour les litiges touchant par exemple à
l’attribution de logements ou d’aides sociales, ou encore aux accidents de la route. À titre
d’illustration, concernant ces derniers cas, Prometea a été notamment utilisé par la Cour de
Morón (province de Buenos Aires) afin de déterminer les liens de causalité dans les accidents
de la route, démontrant ainsi la flexibilité de l’outil dans le traitement de différentes catégories
de litiges judiciaires.

En somme, son taux de réussite est très élevé car l’outil est capable de proposer, en vingt
secondes, une solution correcte dans 96 % des cas. Cela signifie que la solution proposée
correspond à celle qui avait été donnée dans des cas passés substantiellement identiques.

L’efficacité de Prometea réside non seulement dans sa rapidité d’exécution, mais aussi dans
sa capacité à générer automatiquement le projet de décision correspondant, réduisant de
99 % les erreurs de typographie.

De plus, ce système d’IA a été considéré comme un modèle pour d’autres pays d’Amérique
latine, tels que la Colombie, où il a été adapté sous le nom de PretorIA. Ce dernier a été
déployé à la Cour constitutionnelle colombienne pour analyser plus rapidement les décisions
quotidiennes de tutela (réclamations constitutionnelles), ce qui permet d’analyser 2700
décisions par jour en cinq secondes, alors que cela prend 202 jours de travail en manuel.

Statistiques et impact
Les résultats de l’outil Prometea sont particulièrement impressionnants :
•   96% de taux de succès pour les solutions proposées dans des affaires similaires.
•   99% de réduction des erreurs de typographie dans les projets de décisions générés.
•   Gain de temps significatif : là où la production de documents nécessitait deux heures et
quarante minutes auparavant, Prometea réduit ce temps à environ seize minutes.
•   Il permet de rédiger 1000 sentences judiciaires relatives au droit au logement en seulement
45 jours, alors qu’il faudrait 174 jours manuellement.
•   La rectification de 6000 dossiers administratifs a été faite en 2 mois avec Prometea quand la
procédure normale prenait 8 mois.

L’outil est devenu un atout stratégique pour le système judiciaire argentin, réduisant
considérablement les délais de traitement des affaires tout en maintenant un haut niveau de
précision.

L’Argentine, à travers Prometea, s’est positionnée à l’avant-garde de l’utilisation de
l’intelligence artificielle dans la justice en Amérique Latine. Ce système offre un soutien
significatif dans la gestion des affaires judiciaires, en particulier pour les litiges de masse et
les questions sociales, tout en garantissant des décisions rapides et fiables. Son succès a
conduit à des adaptations dans d’autres pays, renforçant ainsi dans la région l’idée que l’IA
peut devenir un outil central dans l’administration de la justice.

SERVICE DES RELATIONS INTERNATIONALES

L’Utilisation de l’Intelligence Artificielle et des nouvelles technologies par le
système judiciaire en Colombie94

Contexte Général

En Colombie, le système judiciaire a entrepris l’intégration de l’intelligence artificielle (IA) afin de
moderniser ses processus et améliorer l’efficacité de l’administration de la justice. L’un des projets les
plus notables est PretorIA, un outil développé pour la Cour constitutionnelle colombienne. Ce projet
s’inscrit dans une démarche plus large de transformation numérique, visant à optimiser le traitement
des affaires judiciaires. Il a été présenté fin juillet 2020 par la Cour constitutionnelle de Colombie.

PretorIA : Présentation et fonctionnement

PretorIA a été adapté à partir du système Prometea, initialement développé en Argentine par
le parquet de Buenos Aires. Ce programme est le fruit du travail conjoint du Laboratoire
d’Innovation et d’Intelligence Artificielle de la faculté de droit de l’Université de Buenos
Aires, qui a créé Prometea, et de l’Université del Rosario en Colombie. PretorIA repose sur
un modèle d’apprentissage supervisé, utilisant des systèmes experts, et a été entraîné sur un
ensemble de 1 200 affaires labellisées par une équipe de dix juristes.

L’objectif principal de PretorIA est d’aider la Cour constitutionnelle à gérer efficacement le
grand volume de dossiers soumis chaque jour, notamment les décisions de tutela (recours
constitutionnels urgents), qui sont nombreuses en Colombie. À titre d’illustration, la Cour
constitutionnelle recevait environ 12 000 dossiers de tutela par semaine, soit environ 2 700
par jour, en 2019.95

Le logiciel est entraîné pour examiner les critères spécifiques à la Cour constitutionnelle,
notamment en matière de droits fondamentaux et de constitutionnalité des décisions. Le
système est conçu pour analyser les affaires de manière standardisée, garantissant ainsi une
uniformité dans le traitement des dossiers.

Grâce à PretorIA, le temps de traitement des affaires a considérablement diminué. Là où un
traitement manuel nécessitait 202 jours de travail par homme, PretorIA effectue la même

94 LEFEBVRE Arnaud, « En Colombie une intelligence artificielle va aider la justice », Cinquième pouvoir, 5 août

2020 [En Colombie, une intelligence artificielle va aider la justice - Cinquième-pouvoir.fr] ; SAAVEDRA
Victor, UPEGUI Juan Carlos, « PretorIA and automating the processing of human rights cases », Derechos
Digitales, Mars 2021 [https://www.derechosdigitales.org/wp-content/uploads/05_Informe-Colombia-
EN_180222.pdf]
05_Informe-Colombia-EN_180222.pdf

analyse en cinq secondes, avec un taux de succès de 95% sur 13 critères d’examen (parmi les
33 définis par la Cour). De plus, la production d’un document par PretorIA prend en
moyenne une minute, contre deux heures et quarante minutes auparavant.

Réduction des erreurs

L’un des bénéfices majeurs de PretorIA est la réduction du taux d’erreurs humaines. L’outil
génère des documents juridiques avec une précision accrue, minimisant les erreurs
typographiques et procédurales qui peuvent survenir lors de la rédaction manuelle.

Gains de Productivité

PretorIA permet d’économiser un temps précieux pour les juges et les greffiers en accélérant
la production de documents et l’analyse des décisions.
La transformation numérique induite par cet outil contribue également à alléger la charge de
travail des magistrats et à améliorer la réactivité du système judiciaire colombien.

PretorIA s’intègre aux processus juridiques existants, facilitant l’examen des affaires urgentes
et complexes. Avec un taux de réussite de 95 % sur les critères d’examen, PretorIA se
montre fiable pour automatiser des tâches de routine tout en laissant les décisions finales aux
magistrats.

Avantages et défis

Avantages : Rapidité, réduction des erreurs humaines, standardisation des processus, et gains
de productivité.
Défis : Comme tout système d’IA, PretorIA doit continuellement évoluer pour faire face à
la complexité croissante des affaires juridiques, et les juges doivent toujours valider
manuellement les résultats.

PretorIA représente un exemple probant de l’utilisation de l’intelligence artificielle dans le
domaine judiciaire en Colombie. En automatisant les tâches répétitives et en accélérant le
traitement des affaires, cet outil semble permettre à la justice colombienne de répondre aux
défis posés par l’augmentation du volume des affaires tout en garantissant la précision et
l’efficacité des décisions judiciaires. Il reste cependant essentiel de maintenir une supervision
humaine pour éviter toute dérive ou automatisation excessive dans un domaine aussi sensible
que la justice.

SERVICE DES RELATIONS INTERNATIONALES

L’utilisation de l’intelligence artificielle et autres technologies par le système
judiciaire en Espagne

L’Espagne a pris des mesures significatives pour intégrer les technologies de l’information et
l’intelligence artificielle (IA) dans le domaine de la justice. Cette intégration s’inscrit dans le
cadre plus large de la transformation numérique du pays, portée par des stratégies nationales
et des mesures législatives spécifiques. Parmi les principaux développements figure
l’« Agenda España Digital » ainsi que le décret-loi royal 6/2023 qui a formalisé l’utilisation
de l’IA au sein de l’administration de la justice.

La stratégie nationale d’intelligence artificielle (IA)

L’un des piliers de la transition numérique en Espagne est la stratégie nationale d’intelligence
artificielle, partie intégrante de l’« Agenda España Digital », un vaste plan visant à moderniser
l’administration publique d’ici 2026. Ce plan est composé de huit stratégies spécifiques, dont
l’une est dédiée à l’IA. Son objectif est de promouvoir une intelligence artificielle « inclusive,
durable et centrée sur le citoyen ». Le gouvernement espagnol entend ainsi faire de l’IA un
levier majeur pour améliorer l’efficacité des services publics, y compris celui de la justice.

Le décret-loi royal 6/2023 et ses dispositions sur l’IA dans la justice

Le décret-loi royal 6/2023, adopté le 19 décembre 2023, constitue un cadre législatif
important pour l’utilisation de l’IA dans l’administration de la justice. Ce texte fait partie
intégrante du « Plan de redressement, de transformation et de résilience de l’économie
espagnole » qui est conçu pour répondre aux défis post-Covid-19 et moderniser les services
publics.

Le décret-loi établit clairement que les outils d’IA doivent avoir un caractère instrumental et
de support, sous le contrôle humain, en conformité avec les garanties procédurales et
constitutionnelles. Cela signifie que l’IA ne peut remplacer les décisions humaines, mais
uniquement les assister.

Trois types d’actions liées à l’IA sont identifiées dans ce cadre :

-   Les actions automatisées : Les actions totalement automatisées concernent des tâches
simples ne nécessitant pas d’interprétation juridique, comme la numérotation des
dossiers, l’archivage, la production de copies, etc.
-   Les actions proactives : ce sont des actions initiées automatiquement par les systèmes
informatiques, sur la base d’informations contenues dans des dossiers, pour générer
des avertissements ou des effets directs dans une procédure.

-   Les actions assistées : L’IA peut générer des projets de documents complexes qui
serviront de support à une décision judiciaire. Toutefois, ces projets ne prennent effet
qu’après validation par un juge ou un magistrat.

Encadrement éthique et juridique

L’utilisation de l’IA dans la justice espagnole doit respecter des principes éthiques stricts,
notamment ceux énoncés dans la Charte des droits numériques adoptée en 2021. Bien que
non contraignante, cette charte sert de cadre de référence pour garantir la protection des
droits des citoyens dans un environnement numérique. Le décret-loi 6/2023 affirme que les
dispositions relatives aux juridictions sont guidées par les principes contenus dans cette
charte.

SERVICE DES RELATIONS INTERNATIONALES

L’utilisation de l’IA et des technologies par le système judiciaire en Suède

La Suède se positionne comme un acteur important dans le développement de technologies
visant à améliorer la transparence, l’accessibilité et l’efficacité de son système judiciaire, tout
en respectant les principes éthiques et juridiques liés à la protection des données. Bien que
ces initiatives soient encore en cours de développement, elles s’inscrivent dans une
dynamique plus large à l’échelle européenne et internationale, visant à intégrer l’intelligence
artificielle et d’autres technologies numériques dans le domaine de la justice.

À cet égard, comme illustré ci-dessous, plusieurs initiatives et outils sont en cours de
développement.

Anonymisation et pseudonymisation des décisions de justice

Un des projets majeurs en Suède est la création d’un outil automatisé pour l’anonymisation
et la pseudonymisation des décisions judiciaires semblable à celui mis en place par le SDER
de la Cour de cassation dans le cadre du projet open data. Le projet suédois s’inscrit dans un
mouvement plus large en Europe visant à protéger la vie privée des personnes impliquées
dans des litiges lors de la publication de jugements. L’objectif est de réduire les atteintes
potentielles à la protection des données personnelles dans les décisions rendues publiques.
Des initiatives similaires sont également en cours dans d’autres pays européens tels que
l’Autriche, le Danemark, la Finlande (outil « Anoppi »), et l’Espagne. En Suède, cet outil est
en phase de conception.

Chatbot pour l’information des justiciables

Le Domstolsverket (l’Agence nationale des tribunaux suédois) a lancé un projet de chatbot,
destiné à répondre aux questions fréquentes des justiciables concernant l’avancement de leurs
dossiers judiciaires. Ce chatbot en cours de déploiement dans les juridictions suédoises est
conçu pour faciliter l’accès à l’information judiciaire, en permettant aux justiciables de suivre
le statut de leur dossier sans avoir à solliciter directement les greffes des tribunaux. Ce projet
s’inscrit dans une tendance plus large en Europe où d’autres pays tels que l’Autriche
travaillent également sur des chatbots pour les juridictions. Le déploiement du chatbot
suédois permet ainsi d’automatiser une partie des interactions avec le public, réduisant la
charge de travail administrative des juridictions tout en améliorant l’expérience des
justiciables.

Outil de traduction automatique des décisions de justice

La Suède développe un outil de traduction automatique des arrêts de la Cour suprême vers
d’autres langues, notamment l’anglais. De tels projets permettent de renforcer l’accessibilité

des décisions judiciaires suédoises à un public international et à promouvoir la transparence
des décisions dans un contexte transnational. Cet outil sera fondé sur un système
d’apprentissage machine entraîné à partir de textes juridiques préalablement traduits, ce qui
permettra d’améliorer progressivement la qualité des traductions. En outre, il s’efforcera de
respecter les exigences strictes en matière de protection des données.
Enfin, il participe aux efforts de convergence et d’harmonisation du droit européen.

Autres initiatives européennes

Il est intéressant de noter que d’autres pays européens travaillent également sur des outils
innovants. Par exemple :

-   La Finlande : développement d’un outil de recouvrement automatisé des amendes
pénales, utilisant la « Robot Process Automation » pour relier les paiements aux
sanctions, facilitant ainsi la gestion des paiements et des défauts de paiement ;

-   La Croatie et l’Estonie : mise en place d’outils de reconnaissance vocale pour
automatiser la rédaction des procès-verbaux des audiences, un domaine que la Suède
pourrait explorer à l’avenir.

SERVICE DES RELATIONS INTERNATIONALES

Utilisation de l’intelligence artificielle au sein de la Justice Brésilienne

Note réalisée avec Mme Meggie TCHOUTIA, magistrate de liaison au Brésil

Le SRI attire l’attention du groupe de travail plus spécialement sur l’applicatif « ATHOS ».
En 2022, environ 78 millions de procès étaient en cours dans les 91 tribunaux répartis sur le
territoire brésilien, ce qui place le pays à la première place du classement des pays où le
nombre de procès est le plus élevé au monde, selon le rapport « Justiça en numeros » du
Conselho Nacional da Justiça (CNJ). Le recours à l’intelligence artificielle est devenu une
nécessité pour éviter l’engorgement judiciaire et accélérer les processus judiciaires.

Des chercheurs de la Fondation Getulio Vargas (FGV) ont réalisé une étude sur l’utilisation
de l’IA dans les tribunaux brésiliens et sur l’aide qu’elle apporte au travail quotidien des
fonctionnaires96. L’objectif était de comprendre quels problèmes ces systèmes cherchent à
résoudre et comment ils ont facilité le travail des acteurs du monde judiciaire.

Les résultats de cette étude montrent que la plupart des outils présents dans le système
judiciaire brésilien sont capables d’aider les fonctionnaires à réaliser un tri pour orienter les
procédures. Caroline Tauk, juge au tribunal régional fédéral, estime que dans le cas du
Tribunal suprême fédéral (STF), l’analyse de la réception d’un recours par un fonctionnaire,
qui prend en moyenne 44 minutes, peut être résolue par un système d’intelligence artificielle
en 5 secondes.

Pour réaliser l’enquête « Intelligence artificielle : technologie appliquée à la gestion des conflits dans le
système judiciaire », la Fondation Getulio Vargas a envoyé des questionnaires aux 91 tribunaux
du pays, qui comprennent les Cours de justice, les Cours fédérales régionales, les Cours
régionales du travail, les Cours militaires et les Cours électorales régionales, ainsi que la Cour
suprême de justice (STJ) et le Conseil national de justice (CNJ). Parmi ces organes, 44
tribunaux et le CNJ ont indiqué qu’ils disposaient d’un système d’IA, allant de simples
programmes d’automatisation à des programmes plus complexes.

A cet égard, la Cour suprême de justice possède l’un des secteurs d’intelligence
artificielle les plus avancés et les plus spécialisés du pays. Compte tenu de l’importance
de ce tribunal, ces outils deviennent essentiels, car le STJ a un volume élevé d’affaires. Parmi
ces outils, il y a notamment « ATHOS », un programme capable d’identifier et de contrôler

96 SALOMAO Luis Felipe, « Tecnologie aplicada a gestao dos conflitos no ambito do poder judiciario brasileiro

», FGV Conhecimento ]

les contentieux les plus récurrents jugés par ce tribunal (pour identifier la jurisprudence
applicable à ces affaires) et d’examiner la recevabilité des recours.

Le TJ de Sao Paulo a pour sa part triplé l’usage de robots en 2023 : 15,5 millions de tâches
ont été exécutées sur 84 applications disponibles dans toutes les unités judiciaires de l’état.
Cela représente une augmentation de traitement plus de 254% par rapport à la moyenne des
trois années antérieures qui était de 4,4 millions de taches par an.

Il est important de noter que 91% de ces outils d’IA ont été développés par les services
informatiques des tribunaux, et non par le secteur privé.

I.      Les différents systèmes d’IA et leurs fonctions
Afin de bien comprendre comment les intelligences artificielles s’insèrent dans les activités
du pouvoir judiciaire, ces systèmes peuvent être divisés en deux types de technologie (elles-
mêmes sous divisées en deux catégories distinctes). Il y a, d’une part, un premier usage qui
vise à rationaliser le temps passé sur des tâches simples, répétitives et de classification, et,
d’autre part, un second usage qui est plus proche d’une assistance pour le magistrat à la prise
de décision ou à l’orientation des procédures.

1) Les technologies déployées dans les tribunaux relatives à la rationalisation
de tâches non juridictionnelles

a) Pour les activités d’accueil et d’information au public
Certains outils aident à l’administration d’un tribunal, comme le recours à des chatbots qui
aident, orientent les justiciables et répondent à des questions simples.

Le TJ de Bahia a mis en place « o Judi », une intelligence artificielle. Cet assistant virtuel
capable de converser avec les citoyens se limite à fournir des informations administratives.
Dans le même ordre d’idées, il existe également un autre outil, appelé « AMON », qui
recueille les photos des personnes qui entrent fréquemment dans les tribunaux, de sorte à ce
que ces personnes n’aient pas à passer aux rayons X tous les jours pour entrer dans cette
unité.
b) Pour la réalisation de tâches administratives
La plupart des outils technologiques utilisés par le pouvoir judiciaire au Brésil appartiennent
à cette catégorie qui englobe les tâches administratives telles que la retranscription des
audiences. Ces technologies soutiennent directement la gestion des cabinets des juges en
effectuant des activités administratives pour aider les juges dans leur processus de prise de
décision.

Le système ATHOS du STJ entre dans cette catégorie, et la Cour de justice du Paraná dispose
d’un système similaire appelé LARRY et qui regroupe les demandes relevant du même type
de contentieux. Le système est capable d’identifier les affaires présentant le même type de
demande réparties dans l’État.

L’utilisation de l’intelligence artificielle (IA) pour automatiser les tâches répétitives dans le
système judiciaire a permis d’accélérer le traitement des procédures. Lors d’un déjeuner
organisé par l’Institut des avocats de São Paulo (IASP) le 28 aout 2023, la « ministre »
(Présidente du STJ) a déclaré qu’un projet visant à cataloguer et à regrouper les affaires

présentant des similitudes sémantiques a permis de diminuer le temps de traitement de 2 390
000 affaires, soit par des retraits, soit par des abstentions d’appel.

La présidente du STJ a indiqué que la Cour a identifié, à partir du regroupement des affaires,
des hypothèses dans lesquelles les prétentions des plaideurs étaient clairement contraires aux
précédents de la Cour. En conséquence, ils ont conclu un partenariat avec le Ministère public
de la Confédération (MPC) qui a accepté de renoncer aux prétentions ayant de faibles
chances de succès.

Depuis le début de l’accord en 2020, le nombre d’appels spéciaux (AREsps) déposés par
l’AGU (Avocat Général de l’Union) a diminué de 28%. Environ 4 850 affaires qui avaient
déjà fait l’objet d’un recours devant le STJ ont également été retirées.

2) Les technologies déjà déployées dans les tribunaux d’assistance au magistrat

a) Pour filtrer ou prioriser les affaires : sous supervision humaine
Le troisième type d’IA aide également à rendre la justice, mais en plus de classer et de filtrer
les affaires, ces technologies sont plus proches des juges et les aident à rédiger des décisions,
des sentences, ces technologies peuvent mettre en évidence certains précédents qui aident
les juges à prendre une décision.

L’une des utilités de ces outils est qu’ils permettent d’identifier les affaires judiciaires
susceptibles d’avoir des répercussions générales. Il s’agit d’affaires qui dépassent les intérêts
des deux parties impliquées dans le jugement, qui touchent un grand nombre de personnes
ayant des intérêts politiques, sociaux, économiques, et qui sont susceptibles d’avoir
d’éventuelles répercussions médiatiques.

Certains systèmes, comme « VICTOR », sont capables d’analyser en 5 secondes si une affaire
a des chances d’être classée comme ayant une "répercussion générale" (au-delà d’un simple
cas d’espèce), ce qui permet au fonctionnaire de consacrer ses efforts à une autre activité.
Un autre exemple d’outil allant dans ce sens est ELIS, de la Cour de justice de Pernambouc
(TJ PE), qui s’occupe de l’application des taxes, des processus de recouvrement des dettes,
du triage des affaires, de l’information sur le fait que le recouvrement d’une certaine dette est
toujours possible, si ce recouvrement a déjà dépassé les cinq ans autorisés par la loi pour que
l’individu puisse être accusé.

Ces outils permettent d’identifier les délais de prescription fiscale, la répercussion générale,
entre autres types de cas, mais toujours sous une double supervision humaine, à partir d’un
fonctionnaire, et ensuite du juge lui-même.

b) Pour la conciliation et l’assistance au magistrat
Enfin, le quatrième groupe d’IA dans le système judiciaire brésilien se réfère à une minorité
qui se concentre sur la phase de conciliation ou d’assistance dans la prise de décision.

Utilisant des informations provenant d’affaires judiciaires antérieures similaires, cette IA a
pour but de vérifier quelles affaires ont le plus de chances de se terminer par une conciliation
entre les parties impliquées dans l’affaire.

Lorsqu’un juge reçoit la proposition, ce système analyse le type de recours et le justiciable,
entre autres informations, pour indiquer les affaires qui ont le plus de chances d’aboutir à
une conciliation, et ceci afin de mieux informer le juge pour qu’il puisse prendre sa décision.
Pour les conciliations les plus simples, les juridictions peuvent avoir recours à un chatbot.

Concernant l’assistance à la prise de décision par le juge, il existe plusieurs types d’initiative
ayant recours à l’IA :
- Le Tj du Mato Grosso développe depuis 2020 en partenariat avec Amazon un robot
pour assister les juges dans la production de minutes de jugements ;
- Dans la justice du travail, il existe un « Monitor do Trabalho Decente » qui analyse
les décisions rendues en matière de travail des enfants, harcèlement sexuel, etc, afin
de permettre aux tribunaux de savoir quels types de décisions sont rendues sur ce
type de contentieux ;
- Gemini permet de trouver des jurisprudences sur des cas similaires pour appuyer les
décisions rendues ;
- Le TJ de Santa Catarina utilise une IA qui « esquisse » les décisions judiciaires.

II.      Une multiplication du recours à l’intelligence artificielle dans le monde
judiciaire brésilien
De nombreux exemples de l’usage de l’intelligence artificielle existent au niveau de la justice
nationale et étatique :

-     PJe : Processo judicial Electrônico
PJe offre une numérisation totale des actes via une plateforme utilisée par les juges, avocats,
et justiciables, laquelle permet de déposer une demande dans un tribunal et de suivre en
temps réel l’avancée de cette demande.

En vertu de la résolution 335/2020 du CNJ, le pouvoir judiciaire a lancé la Plateforme
numérique du pouvoir judiciaire (PDPJ-BR) qui vise non seulement à encourager l’utilisation
de l’outil PJe afin d’accroître la numérisation, mais aussi à permettre une plus grande
collaboration et intégration entre les applications existantes dans les 90 (quatre-vingt-dix)
tribunaux du pays.

Il s’avère qu’en plus de l’intégration des systèmes, il existe un mouvement clair pour appliquer
davantage d’outils technologiques à l’application et à la réalisation de la justice dans le pays.

-     Athos (STJ)
Le projet Athos date de 2018. Il a pour but d’offrir une sécurité juridique et de permettre de
gagner en rapidité dans le traitement des procédures.

L’ensemble des documents du STJ y sont compilés, soit plus de 18 millions de documents et
3,5 millions de décisions. Le logiciel trie les documents et aide au travail d’analyse des
procédures. Il recherche des cas similaires, les regroupe et permet de dégager une solution
médiane entre les différents cas, pour préparer les suivants. Il permet aussi d’établir des
statistiques, notamment afin de connaitre le nombre de décisions similaires rendues.

L’ensemble des personnes intervenant sur la procédure au tribunal travaille avec le logiciel
Athos. L’ensemble du processus décisionnel est fait avec le logiciel. Cela a permis d’accélérer
le travail et de diminuer le temps pour rendre une décision.

Plus de 90% des quelques 300 000 affaires traitées chaque année par le STJ sont numériques.
Le succès de cette initiative a inspiré l’adoption de la même pratique par les tribunaux
d’origines, qui envoient numériquement leurs dossiers au STJ, évitant ainsi les coûts élevés
de gestion et de transport du papier.

-   Socrates
Socrates est l’outil du STJ qui aide les juges à identifier à l’avance les controverses juridiques
dans les appels spéciaux. Pour un grand nombre d’affaires, l’application s’avère d’une valeur
indéniable. Athos et e-Juris sont deux autres algorithmes appliqués à la Cour des citoyens
pour identifier à l’avance les recours avec un système d’attribution et pour extraire des
références législatives et jurisprudentielles.

-   Rafa et Victor (développé en partenariat avec l’UnB, Université de Brasilia)
Rafa et Victor sont des applications gérées par le STF. Victor, utilisé depuis 2017 par la Cour
suprême, est chargé d’analyser les thèmes de répercussion générale pour filtrer les recours
extraordinaires déposés dans tout le pays. Lors d’une cérémonie dirigée par la juge Rosa
Weber, le STF a également lancé le plus récent outil de la cour, appelé VictorIA, une
application utilisant l’IA pour regrouper et classer les affaires judiciaires.

Rafa 2030 (Artificial Networks Focused on Agenda 2030) est un outil d’intelligence artificielle
utilisé pour classer les actions en fonction des objectifs de développement durable (ODD)
de l’Agenda 2030 de l’Organisation des Nations unies (ONU).

Dans l’Agenda 2030 de l’ONU, tous les pays se sont engagés à adopter dix principes dans
les domaines des droits de l’homme, du travail, de l’environnement et de la lutte contre la
corruption. Le pouvoir judiciaire brésilien a décidé de participer directement à cet agenda
afin de rendre les institutions plus efficaces, responsables et inclusives, et par conséquent de
rendre les processus judiciaires plus rapides, capables de fournir des réponses plus rapides,
et de connecter les activités des tribunaux avec les principes des ODD

-   JusticIA : le développement de l’IA dans les bases de données juridiques
Intégré à la vaste base de données Jus, l’assistant JusticIA est en mesure d’interpréter et de
simplifier les termes juridiques, de répondre aux questions et d’aider à la rédaction de
documents.

JusticIA, logiciel gratuit, est le premier service juridique d’IA disponible pour un large public
au Brésil. Développé par des spécialistes, JusticIA est une étape innovante pour l’entreprise
Jus Navigandi qui est une référence en matière d’information juridique sur l’internet brésilien.
Pionnier du monde juridique sur l’internet, Jus possède la collection la plus vaste et la plus
complète de doctrine juridique en portugais. Il compte plus de 100 000 articles rédigés par
les plus grands experts brésiliens sur les sujets traités.

-   Le Saref

Le Saref (système de présentation par reconnaissance faciale) au TJ du District Federal est
utilisé par le juge d’application des peines pour les condamnés en milieu ouvert (le condamné
utilise son téléphone pour se prendre en photo et est géolocalisé pour confirmer sa présence)

-   Bem-te-vi (STF) : système d’appui au cabinet notamment dans l’activité de tri des
procédures ;

-   Sigma (TRF): aide à la production de minutes et au classement de décisions ;

-   Analise Legal Inteligente – Alei (TRF) : assistant intelligent pour l’élaboration de
décisions en lien avec la jurisprudence antérieure ;

-   Toth qui lit la demande initiale, vérifie qu’elle est complète et, en fonction des
éléments renseignés, peut orienter la demande.

Si l’application de l’IA dans l’environnement judiciaire brésilien est déjà une pratique réelle,
les défis que pose son utilisation restent importants, notamment en ce qui concerne la
formation et l’adaptation des fonctionnaires et magistrats à la technologie ainsi que la
nécessité d’inscrire l’usage de l’intelligence artificielle dans un cadre éthique, notamment en
ce qui concerne la confidentialité des données, la responsabilité des décisions prises et la
discrimination algorithmique qui ne doit pas en créer de sociales. Les nouveaux moyens
technologiques ne sauraient s’émanciper du contrôle d’un juge.

SERVICE DES RELATIONS INTERNATIONALES

Étude synthétique comparative : l’utilisation de l’intelligence artificielle dans les
systèmes judiciaires étrangers

15 octobre 2024

L’intelligence artificielle (IA) est devenue une composante essentielle de la modernisation du
travail des acteurs économiques et juridiques, notamment dans le secteur privé. Avec
l’émergence d’outils commerciaux et publiques performants et opérationnels, les institutions
judiciaires s’intéressent aussi à l’utilisation de ces outils pour faire face aux défis que posent
l’accroissement des contentieux de masse, les délais de traitement des dossiers et la
complexité croissante des contentieux techniques. Ainsi, à l’instar de la Cour de cassation
française, de nombreuses juridictions étrangères ont entrepris des initiatives pour intégrer
des outils d’IA.

Dans un premier temps, cette étude comparative non-exhaustive propose un état des lieux
de l’utilisation de l’IA dans huit pays — l’Allemagne, l’Argentine, la Colombie, l’Espagne, le
Brésil, Singapour, l’Inde et la Suède — en regroupant les initiatives en fonction de
thématiques clés afin d’offrir une vue d’ensemble cohérente.

Puis, dans un second temps, les besoins et pistes identifiés par le groupe de travail IA de la
Cour de cassation sont mis en parallèle avec les initiatives étrangères existantes.

Partie I

I.      Assistance à la prise de décision des juges

L’un des usages les plus novateurs de l’IA dans les systèmes judiciaires consiste à assister les
juges dans la prise de décision, sans pour autant se substituer à l’humain.

Un exemple phare se trouve en Argentine avec l’outil Prometea développé par le parquet de
Buenos Aires. Cet outil, un modèle d’efficacité, permet par exemple de résoudre des litiges
sociaux et liés au logement en quelques secondes, avec un taux de réussite de 96%. En
générant automatiquement des projets de décisions, il réduit également les erreurs
typographiques de 99%.

Ce système a permis de réduire de manière spectaculaire les délais de traitement des affaires
judiciaires. Par exemple, la production de 1000 décisions relatives aux droits de logement,
qui prenait auparavant 174 jours, est maintenant réalisée en 45 jours grâce à Prometea. Dans

d’autres domaines, comme le droit du travail, le délai est passé cette fois de 83 jours à 5 jours.
Prometea a également été testé par la Cour interaméricaine des droits de l’homme, et les
résultats de son utilisation à la Cour constitutionnelle de Colombie mettent en lumière la
réduction des délais de traitement des dossiers prioritaires de 96 jours à 2 minutes, ainsi que
l’augmentation de l’efficacité dans la création de documents de 937%.

En Colombie, une version de Prometea, appelée PretorIA, est utilisée par la Cour
constitutionnelle pour analyser les décisions de tutela (réclamations constitutionnelles
urgentes). PretorIA est capable d’examiner environ 2700 décisions par jour, et met cinq
secondes à réaliser des analyses qui nécessitaient auparavant 202 jours de travail, contribuant
ainsi à la réduction des délais de traitement des dossiers. Il produit en une minute un
document dont la rédaction humaine nécessite en moyenne 2h40.

En Allemagne, des projets comme Codefy, mis en place dans les Länder tels que Bade-
Wurtemberg, offrent une aide précieuse aux juges dans le traitement des contentieux
complexes à travers une structuration automatique des dossiers ainsi qu’une assistance dans
l’analyse du contenu de ces derniers. L’idée est également de créer une « plateforme de
connaissances » avec notamment un recueil de modèles de décisions. Il peut s’agir d’affaires
avec un volume important ou une complexité particulière (ex : droit privé de la construction).

Selon le magistrat de liaison français en Allemagne, le système allemand OLGA
(OberLandesGerichtAssistent) pourrait apprendre à partir des documents analysés pour mettre
en évidence les divergences entre les mémoires et les développements dans l’argumentation
pour identifier de nouveaux paramètres. Le but est également de créer une grande base de
données avec des documents consultables grâce à une indexation automatique.

Un autre projet, MAKI, mis en place en Basse-Saxe, compare les nouveaux dossiers avec
ceux existants pour générer des propositions de décisions que les juges peuvent
personnaliser.

En Inde, l’outil SUPACE (Supreme Court Portal for Assistance in Court’s Efficiency) a été
lancé en 2021 pour aider les juges de la Cour suprême à organiser les dossiers, extraire les
informations pertinentes et rédiger des documents préparatoires. Cet outil, bien que facilitant
le travail du juge dans la prise de décision, ne prend aucune décision autonome. Ainsi, il aide
le juge, tout en garantissant que ce dernier conserve le contrôle total sur le jugement final.
C’est une caractéristique clé des initiatives que l’on retrouve chez les autres cours étrangères.

En Espagne, le décret-loi royal 6/2023, qui fait partie du Plan de redressement post-Covid-
19, encadre l’utilisation de l’IA dans l’administration publique et judiciaire. Ce cadre permet
l’utilisation de l’IA dans différentes catégories de tâches qui varient en technicité et
complexité, mais aussi en impact pour le justiciable. Si le cadre prévoit l’utilisation des IA
allant jusqu’à la rédaction d’un projet de décision (tout en exigeant que toutes les actions
générées par l’IA soient validées par un juge), la plupart des utilisations relève de
l’automatisation des tâches administratives.

II.     Automatisation des tâches et gestion des contentieux de masse

L’automatisation des tâches administratives grâce à l’IA est un moyen efficace de soulager
les juridictions des tâches répétitives et d’accélérer le traitement des contentieux de masse.

Au Brésil, le système ATHOS, utilisé par la Cour suprême de justice (STJ), est à mi-chemin
entre la gestion de contentieux de masse et l’aide à la prise de décision : il permet de regrouper
les dossiers similaires et d’analyser des millions de documents pour offrir aux juges des
solutions fondées sur la jurisprudence. Cela accélère le processus décisionnel tout en
garantissant la cohérence des décisions.

D’autres juridictions au Brésil ont aussi embrassé l’utilisation de l’IA : le TJ de Sao Paulo a
pour sa part triplé l’usage de robots en 2023. Ainsi, 15,5 millions de tâches ont été exécutées
sur 84 applications disponibles dans toutes les unités judiciaires de l’état.

Il est important de noter que 91% de ces outils d’IA ont été développés par les services
informatiques des tribunaux, et non par le secteur privé.

Il ressort des informations recueillies sur les initiatives allemandes, notamment par le biais
du magistrat de liaison, que l’Allemagne, avec sa justice fédérale, est un vivier de différents
projets (déployés ou en cours d’élaboration) en matière de gestion de contentieux de masse
ou très similaires (ex : plaintes liées au transport aérien).

Le logiciel « OLGA » (OberLandesGerichtAssistent)a notamment été utilisé dans des affaires
telles que celle du Dieselgate. Ce projet, qui combine traitement du langage naturel (NLP) et
apprentissage automatique, vise à minimiser les ressources humaines dans le cadre de la
gestion des procédures de masse. Il s’agit d’abord de numériser l’ensemble des jugements et
des mémoires de première instance afin de pouvoir affecter automatiquement, selon certains
paramètres, les dossiers en appel à des groupes thématiques et conséquemment de faciliter
leur traitement.

Le logiciel Codefy, mentionné dans la partie précédente a pour objectif un meilleur traitement
des contentieux de masse à travers une structuration automatique des dossiers ainsi qu’une
assistance dans l’analyse du contenu de ces derniers.

De nombreux outils sont également utilisés pour automatiser des tâches comme la rédaction
de procès-verbaux (à partir de reconnaissance vocale), et l’anonymisation des décisions
judiciaires. Le projet GOTTBERT (Ministère de la justice bavarois en coopération avec
l’université de Erlangen-Nürnberg), utilise l’IA pour garantir l’anonymisation des jugements
publiés, tout en maintenant un haut niveau de précision. En Suède, un projet similaire vise à
protéger les données personnelles en anonymisant les décisions avant leur publication.

Notons qu’un grand nombre de pays, non concernés par cette étude, ont des outils (ou les
envisagent) capables de « pseudonymiser » les décisions : Autriche, Danemark, Suède,
Finlande (outil « Anoppi »), Estonie (outil « Texta »), République tchèque, Croatie, Espagne,
et Luxembourg.

III.    Accessibilité et suivi des procédures judiciaires

L’utilisation de l’IA est également étudiée et envisagée pour améliorer l’accès à la justice et
faciliter le suivi des procédures.

À Singapour, plusieurs chatbots ont été développés pour aider les justiciables à comprendre
leurs droits et suivre leurs affaires. Divorce AIDE, par exemple, aide à estimer la répartition

des biens lors d’un divorce, tandis qu’un autre chatbot, fondé sur l’IA générative, est en phase
de test au Tribunal des petites créances pour fournir des conseils juridiques simples.

En Inde, des initiatives comme le système eCourts services app permettent aux citoyens
d’accéder à leurs dossiers judiciaires et de suivre leur évolution en temps réel. Les cours
virtuelles, qui permettent de juger certaines affaires en ligne, simplifient l’accès à la justice
pour les populations éloignées des centres judiciaires, et augmentent la publicité des débats.
Ces outils font souvent appel à un système partiel ou total d’intelligence artificielle, dépassant
la simple base de données ou plateforme. Le gouvernement indien a récemment approuvé le
projet de développement d’une nouvelle version de eCourt (« Phase iii ») qui s’appuiera
davantage sur l’IA.

IV.     Gestion des données et traduction automatique

Dans certains pays, l’IA est utilisée pour améliorer la gestion des données et pour surmonter
les barrières linguistiques dans le cadre de la justice.

Depuis 2017, l’Allemagne a créé un « Service de traduction automatique de la justice » fondé
sur un réseau neuronal. Ce projet a été mis en œuvre avec l’aide d’une entreprise privée
française.

En Inde, le système SUVAS (Supreme Court Vidhik Anuvaad Software) est utilisé pour
traduire automatiquement les documents judiciaires entre l’anglais et les langues locales. Cela
est particulièrement crucial dans un pays où l’anglais, bien qu’étant la langue judiciaire
officielle, n’est parlé que par 14% de la population. Ainsi, ce logiciel permet de contribuer à
une meilleure accessibilité de la justice.

De même, en Suède, un projet est en cours pour traduire automatiquement les décisions de
la Cour suprême vers d’autres langues, notamment l’anglais. Cette initiative vise à renforcer
la transparence et à faciliter la diffusion des décisions judiciaires suédoises à l’international.

V.      Défis éthiques et juridiques de l’utilisation de l’IA

Il ressort des divers conférences, publications et textes juridiques que l’utilisation croissante
de l’IA dans les systèmes judiciaires soulève des questions éthiques et juridiques importantes,
notamment en matière de responsabilité des professionnels du droit et de biais
algorithmiques.

En Allemagne, le cadre constitutionnel est particulièrement précis en ce qui concerne l’IA.
Les articles 92 et 101 de la Loi fondamentale prévoient que seules les personnes physiques
peuvent exercer le pouvoir judiciaire. L’IA ne peut donc être utilisée que pour assister les
juges, sans jamais se substituer à eux.

À Singapour, l’affaire Quoine Pte Ltd v B2C2 Ltd a mis en lumière les défis posés par
l’utilisation de systèmes d’IA. La Cour d’appel a jugé que, dans le cas des systèmes
déterministes, la responsabilité revient au programmeur, mais l’application de ce principe aux
systèmes plus complexes reste un sujet de débat.

Au Brésil, bien que l’IA est utilisée pour faciliter la prise de décision et organiser les dossiers,
le système judiciaire prévoit la garantie que les décisions finales restent sous le contrôle
humain. Par exemple, le TJ de São Paulo a considérablement augmenté l’utilisation de robots

pour automatiser les tâches administratives, mais toutes les décisions sont toujours
supervisées par un juge.

Partie II

VI.     Comparaison et liens avec les besoins identifiés par le Groupe de travail IA en
septembre 2024

L’analyse croisée, d’une part, des besoins exprimés par les chambres de la Cour de cassation
française en matière d’intelligence artificielle et, d’autre part, des technologies déjà mises en
œuvre dans d’autres juridictions à travers le monde permet de dégager des points de
convergences. Il est possible d’envisager des pistes pour la modernisation du système
judiciaire français à partir des solutions déjà déployées ailleurs ou en cours d’étude.

Tout d’abord, il ressort du GT IA de la Cour de cassation un souhait de renforcer
l’orientation automatique des dossiers et le besoin de détection des litiges sériels.

À cet égard, plusieurs systèmes utilisés à l’étranger présentent des similarités avec ce que la
Cour souhaiterait mettre en place. Par exemple, en Colombie, l’outil PretorIA aide la Cour
constitutionnelle à traiter un volume massif de recours constitutionnels (tutelas), permettant
d’identifier et de standardiser les décisions pour des affaires similaires. PretorIA est capable
d’analyser environ 2700 décisions en cinq secondes, un gain de temps considérable qui reflète
ce que la Cour de cassation pourrait attendre d’un outil d’orientation et de gestion des litiges
sériels.

Autre exemple pertinent, le système ATHOS, utilisé par la Cour suprême de justice du Brésil,
trie les contentieux les plus récurrents et propose des solutions fondées sur la jurisprudence
existante, accélérant ainsi le processus décisionnel dans les affaires de masse.

De même, en Allemagne, le projet MAKI, testé en Basse-Saxe, joue un rôle similaire en
comparant automatiquement les nouvelles affaires avec celles déjà jugées, facilitant ainsi la
gestion des contentieux de masse. Le système OLGA, utilisé dans la gestion des dossiers de
l’affaire Dieselgate, peut aussi être intéressant pour la Cour de cassation en matière
d’affectation automatique des dossiers en appel à des groupes thématiques afin de faciliter
leur traitement.

Un second besoin identifié par la Cour concerne l’assistance à la recherche juridique
et les veilles automatisées. Plusieurs chambres et le parquet général ont souligné la
nécessité d’un système centralisé permettant de consulter rapidement les bases de données
comme Jurinet ou Judilibre, tout en automatisant les veilles jurisprudentielles.

À cet égard, le système SUPACE utilisé par la Cour suprême de l’Inde est un exemple concret
d’une IA assistante. SUPACE aide les juges à organiser les informations complexes, à
effectuer des recherches juridiques avancées et à préparer des documents. Cette IA augmente
l’efficacité des juges en allégeant la charge de travail liée à la recherche d’informations, leur
permettant ainsi de se concentrer davantage sur le raisonnement juridique et la rédaction.

En Espagne, le décret-loi royal 6/2023 prémentionné met également en place des outils d’IA
destinés à assister les juges dans la rédaction de documents et dans la recherche
d’informations, tout en veillant à ce que l’IA reste un simple soutien sous supervision

humaine. Ces systèmes démontrent que les outils de recherche automatisée et de veille que
la Cour de cassation souhaite développer existent déjà dans d’autres juridictions et offrent
des résultats intéressants, même si leur utilisation reste expérimentale pour certains, et
absolument toujours encadrée par une personne physique.

Le système OLGA qui est capable d’identifier des divergences pourrait aider à apporter
des éclairages pour la Cour de cassation qui a relevé ce besoin des chambres.

En matière d’automatisation des tâches administratives, notamment pour la
« pseudonymisation » des décisions avant leur publication, la Cour de cassation pourrait
s’intéresser aux projets en cours dans plusieurs pays européens afin d’identifier d’éventuelles
pistes d’améliorations et parfaire son propre système mis en place au sein du SDER dans le
cadre du projet open data. En Suède, un outil d’anonymisation et de « pseudonymisation » des
décisions judiciaires est en cours de développement, garantissant la protection des données
personnelles tout en facilitant la publication des jugements. Un projet similaire est en cours
en Allemagne, où une IA fondée sur l’apprentissage profond est utilisée pour anonymiser
automatiquement les décisions judiciaires dans les Länder de Bavière et Bade-Wurtemberg.

Plus généralement, des juridictions de länder allemands pourraient inspirer la Cour de
cassation avec la grande panoplie d’expérimentations. Il y a par exemple un outil de
reconnaissance vocale par IA qui permet la retranscription automatique d’interrogatoires,
un logiciel permettant de réaliser une traduction rapide de documents, un Chatbot au soutien
des greffes des tribunaux, ou encore un logiciel permettant de créer des « arbres à décision»
pour représenter des processus de travail répétitif et uniformes. Ces arbres à décision
permettent ensuite à une IA d’exécuter de manière automatisée ces tâches.

L’étude des différents systèmes de traduction automatique de documents déployés à
l’étranger pourraient être une source d’enseignements pour la Cour de cassation française,
aidant ainsi à répondre aux besoins de traduction automatique juridique exprimés par la
première présidence, le parquet général, la 1ère civ et la chambre commerciale. Il conviendrait
de se rapprocher des institutions allemandes, indiennes, et suédoises.

Enfin, l’assistance à la rédaction des documents représente un domaine où la Cour de
cassation pourrait tirer des enseignements des pratiques internationales qui visent
globalement à assurer un juste équilibre entre gain d’efficacité et qualité juridique et
rédactionnelle.

Le décret-loi royal 6/2023 en Espagne encadre l’utilisation de l’IA pour générer des projets
de documents complexes, tout en s’assurant que ces documents soient validés par un juge
avant de produire des effets. Les essais de système générant des proposition de décisions en
Inde ou en Allemagne, tout comme le chatbot fondé sur l’IA générative singapourien,
actuellement testé dans le Small Claims Tribunal, aident à rédiger des conseils juridiques dans
des cas simples tels que les litiges de voisinage et les testaments.

Toujours dans l’esprit de l’aide à la rédaction des documents, le GT intelligence artificielle a
recueilli le souhait d’exploiter l’IA pour favoriser/aider à l’uniformisation des documents
(Vérification et correction automatique des normes de saisies, des oublis de moyens (Civ 1)
(Soc), (Crim) (Com), de la cohérence des textes visés et des moyens (Crim) : le système
Prometea, développé par le parquet de Buenos Aires, joue un rôle de correcteur automatique,
éliminant 99% des erreurs typographiques. Avec d’autres systèmes qui proposent des projets

de rédactions/de décisions, il pourrait servir de modèle illustrant les possibilités de l’IA pour
uniformiser/harmoniser des documents.

Les expériences de Chatbot de plusieurs cours (Inde, Allemagne, Autriche, Suède,
Singapour) peuvent servir d’inspiration pour la mise en place de systèmes semblables à la
Cour, ou encore la création d’un « avatar » pour l’institution. La retranscription
automatique, souhaitée par plusieurs chambres ainsi que par la première présidence et le
parquet général, est déjà déployée dans des juridictions allemandes (logiciel Dictasoft). La
Croatie (outil « Speech-to-text » en service dans les juridictions croates depuis décembre
2018), l’Estonie, ou encore la Hongrie développent ou ont développé des outils de création
automatisée des procès-verbaux d’audiences utilisant l’apprentissage machine
(reconnaissance vocale).

La chambre sociale a exprimé un besoin de créer un outil pouvant analyser de manière
systématique et automatique des données de la Cour notamment statistiques pour
permettre de dégager plus facilement et rapidement des tendances. Il serait opportun de se
rapprocher de nos homologues italiens pour mieux connaître le projet italien « Aut Dedere,
Aut Judicare » dont le but est de fournir des statistiques dans le domaine de la coopération
judiciaire pénale par l’exploitation automatisée de données dans les productions judiciaires
(mandats d’arrêts, extraditions, transfèrements…).

Il semble probable que certains des autres besoins exprimés par les représentants des
chambres dans le cadre du GT IA sauraient trouver des solutions/pistes de réflexions dans
les logiciels déployés par les institutions judiciaires, mais que les publications consultées pour
cette note n’ont pas permis de les mettre en évidence : il parait donc essentiel d’interroger
plus en détail nos homologues étrangers afin de creuser davantage les opportunités existantes
(zonage automatique, cartographie du litige, analyse de la jurisprudence du fond afin de
déterminer des tendances et positions dominantes sur des questions précises, analyse
statistique, etc.) ou qui sont à l’horizon car actuellement à l’étude.

ANNEXE 3 : LISTE DES AUDITIONS

COMMISSION EUROPEENNE POUR L’EFFICACITE DE LA JUSTICE (CEPEJ)

-   Mme Muriel Decot, secrétaire exécutive de la CEPEJ ;
-   M. Daniel Schmidt, secrétaire du groupe de travail de la CEPEJ sur la cyberjustice
et l’IA ;
-   M. Matthieu Quiniou, membre du bureau consultatif sur l’IA de la CEPEJ et
maitre de conférences à l’Université Paris 8 ;

CONSEIL D’ÉTAT

-   M. Thomas Andrieu, président de la huitième chambre du contentieux du Conseil
d’État ;

CONSEIL CONSTITUTIONNEL

-   M. Jean Maia, secrétaire général du Conseil constitutionnel ;

DIRECTION INTERMINISTERIELLE DU NUMÉRIQUE (DINUM)

-   Mme Stéphanie Schaer, directrice interministérielle du numérique ;
-   M. Pierre Pezziardi, conseiller de la directrice interministérielle du numérique ;
-   M. Jules Pondard, superviseur du développement d’Albert API ;

ÉCOLE NATIONALE DE LA MAGISTRATURE

-   Mme Alexandra Moreau, coordinatrice de formation pour les magistrats détachés
à l’École nationale de la magistrature ;
-   M. Tarik Lakssimi, professeur à l’Université de Lyon 2 en détachement à l’École
nationale de la magistrature au département recherche et documentation ;

JURIDICTIONS DE L’ORDRE JUDICIAIRE

-   Mme Isabelle Raynaud-Gentil, magistrate, première avocate générale près la Cour
d’appel de Paris ;
-   Mme Emmanuelle Wachenheim, magistrate, secrétaire générale du premier
président de la cour d’appel de Paris ;

LEGALTECH ET EDITEURS JURIDIQUES

-   Case Law Analytics :
o M. Jacques Lévy Véhel, directeur de recherches à l’Inria et co-fondateur
de l’outil Case Law Analytics ;
-   Dalloz :
o M. Michael Benesty, directeur R&D ;
o Capucine Hurel, responsable relation publique de Lefebvre Dalloz ;
o Erwan Royer, directeur éditorial ;
o Candice Tran Dai, directrice Sécurité des systèmes d’information de
l’entreprise Lefebvre Sarrut ;

-   Lexbase :
o M. Fabrizio Papa Techera, directeur Produit & Innovation ;
o Fabien Girard, directeur de l’Information et du Développement de
Lexbase ;
-   Lexis Nexis :
o M. Christophe Bonnet, responsable grands comptes Lexis Nexis ;
o M. Charles Daneau, responsable satisfaction client ;
o M. Jean-Pierre Sirot, directeur de produit (CPO) de LexisNexis France ;

-   Predictice :
o M. Louis Larret-Chahine, co-fondateur de la société Predictice, ancien
membre du Comité scientifique du pôle numérique du Club des Juristes ;

MINISTERE DE LA JUSTICE

-   Direction des Services Judiciaires (DSJ) :
o Mme Marion Bouhier, cheffe du pôle de l’innovation de la DSJ
o M. Julien Guet, chef du bureau des infrastructures techniques et de
l’innovation de la DSJ ;
o Mme Agnès TALON, chargé de mission DSJ pour l’open data ;

-   Secrétariat Général :
o Mme Audrey Farrugia, cheffe du service de l’expertise et de la
modernisation au secrétariat général du Ministère de la justice
-   M. Yannick Meneceur, magistrat, inspecteur général de la justice, maître de
conférences en droit du numérique à la faculté de droit de Strasbourg, ancien
membre du Conseil de l’Europe et de la CEPEJ ;

ORDRE DES AVOCATS AU CONSEIL D’ETAT ET A LA COUR DE CASSATION

-   Me Thomas Lyon-Caen, président de l’Ordre des avocats au Conseil d’État et à la
Cour de cassation
-   Me Géraud Mégret, avocat au Conseil d’État et à la Cour de cassation.

PRESIDENCE DE LA REPUBLIQUE

-   M. Arno Amabile, conseiller de la Présidence de la République pour le Sommet
de l’action sur l’IA

THINK TANK

-   Me Kami Haeri, avocat associé au cabinet White & Case, président de la
commission « Impact de l’intelligence artificielle sur les professions du Droit »
au sein du Club des Juristes.

UNIVERSITAIRES

-   M. Samuel Dahan, professeur de droit à la Cornell Univerity de New York et la
Faculté de droit de l’Université Queens’s de Kingston, fondateur du Conflict
Analytic Lab et président du Deel Lab ;
-   M. Samir Merabet, professeur de droit privé à l’Université des Antilles ;
-   M. Frédéric Rouvière, professeur de droit civil et de théorie du droit, directeur du
Laboratoire de théorie du droit, du master 2 de théorie du droit et de l’Académie
de droit de l’Université d’Aix-Marseille ;
-   M. Etienne Vergès, Professeur à l'Université Grenoble Alpes (Centre de
Recherches Juridiques)

ANNEXE 4 : GLOSSAIRE

Agent conversationnel (Chatbot) : Programme informatique spécialisé dans le langage
naturel avec un humain qui est capable de répondre à des questions ou de déclencher
l’exécution de tâches. L’agent conversationnel dialogue avec son utilisateur (par exemple,
les services de conversation automatisés dans la relation au client).

Agent intelligent : Système autonome utilisant l’intelligence artificielle, capable de
percevoir son environnement, d’analyser les données collectées et d’interagir avec celui-
ci dans le but de réaliser une tâche prédéfinie.

Ajustement (Fine Tuning) : Technique pour adapter un modèle d’intelligence artificielle
déjà entraîné à une tâche spécifique. Cela consiste à le réentraîner légèrement – à l’ajuster
– avec des données spécifiques pour qu’il réponde mieux aux besoins de cette tâche, tout
en utilisant des connaissances déjà apprises.

Algorithme :

•   Suite finie et structurée de règles ou d’étapes formelles (opérations logiques,
instructions) permettant de résoudre un problème énoncé et d’obtenir un résultat
sur la base d’éléments fournis en entrée. Il peut être exécuté de manière
automatisée et s’appuyer, le cas échéant, sur des modèles d’apprentissage
machine, garantissant une résolution efficace en un nombre fini d’opérations.

•   Ensemble d’instructions ou de règles définies utilisées pour résoudre un problème
ou effectuer une tâche spécifique.

Annotation (Data Labeling) : Tâche qui consiste à attribuer des labels (étiquettes),
valeurs, ou des descriptions spécifiques à des données (ex : marquer « pomme » sur
l’image d’un panier de fruits). Ce processus permet à l’intelligence artificielle
d’apprendre à reconnaître, classer et distinguer les différentes catégories de données et
ainsi, d’adapter en conséquence ses paramètres entraînables afin qu’elle se rapproche le
plus possible de la « bonne réponse ».

Anonymisation : Processus consistant à traiter des données à caractère personnel afin
d’empêcher totalement et de manière irréversible l’identification d’une personne
physique ou morale. Le processus d’anonymisation suppose qu’il n’y ait plus aucun
risque de lien possible entre l’information concernée et la personne à laquelle elle se
rattache. L’identification devient impossible.

Apprentissage : Phase durant laquelle un système d’intelligence artificielle ajuste ses
paramètres en analysant des données d’entraînement, dans le but de développer sa
capacité à produire des réponses pertinentes face à des questions futures.

Apprentissage automatique (Machine learning) : Approche d’IA qui consiste à
construire un modèle algorithmique capable d’apprendre à partir de données sans être
explicitement programmé pour chaque tâche Au fur et à mesure de son apprentissage et

selon la nature des données d’entrée, le modèle d’IA s’ajuste et produit de meilleurs
résultats.

Il existe trois types d’apprentissage automatique :

•   L’apprentissage supervisé. Les données utilisées pour entraîner le modèle d’IA sont
étiquetées, c’est-à-dire que des métadonnées leur sont rattachées et fournissent des
informations sur leur nature. Le modèle d’IA dispose des données d’entrée et du résultat
attendu ; il adapte alors ses paramètres entraînables pour se rapprocher le plus possible
de la « bonne réponse ».

•   L’apprentissage non supervisé : technique d’apprentissage automatique ne recourant pas
à des données annotées/étiquetées. L’IA est nourrie de masses de données importantes
(big data) et détermine elle-même les caractéristiques communes à certaines données, ce
afin de les catégoriser. L’apprentissage non supervisé est caractérisé par un pus faible
degré d’explicabilité des modèles d’IA.

•   L’apprentissage par renforcement : le modèle d’IA, nourri de données d’entrée, prend
des décisions qui seront sanctionnées positivement et négativement en fonction du
résultat attendu. La somme des récompenses permet au modèle de s’approcher d’un
comportement décisionnel optimal.

Apprentissage profond (Deep Learning) : Sous-ensemble de l’apprentissage
automatique qui repose sur l’utilisation de réseaux de neurones artificiels à plusieurs
couches. Le nombre de couches, fixé par l’humain, permet de modéliser et de traiter des
informations complexes. Pendant l’entraînement, la machine ajuste les poids des
neurones (leur pondération) pour réduire les erreurs et améliorer l’exactitude du modèle.
Tel est le cas du système Horus de reconnaissance visuelle destiné aux aveugles.

Automatisation robotisée des processus (Robotic Process Automation, dit RPA) :
Ensemble de technologies conçues pour remplacer l’exécution humaine de tâches
normées, souvent répétitives, par une exécution automatisée via un logiciel (« ro(bot) »).

Bac à sable : Environnement technique isolé, sécurisé et contrôlé, conçu pour
développer, tester et valider un système d’intelligence artificielle sans risque d’impact sur
les données en production.

Bande passante : Mesure du débit maximal d’information transmissible entre deux
ordinateurs, exprimée en bits par seconde (bps). Une bande passante élevée permet
d’échanger un grand volume de données rapidement, tandis qu’une bande passante trop
faible peut ralentir les connexions (par exemple, un « wifi qui rame »).

Banc d’essai (benchmark) : Comparaison des solutions existantes sur des critères
objectifs. Dans le cadre des modèles d’IA, il existe des jeux de données annotés, publics
correspondant à des tâches précises (classification de textes, d’images, …). Pour les
comparer, les modèles sont évalués sur ces jeux de données.

Biais algorithmique :

•   Un écart systématique par rapport à la réalité ou à l’objectivité dans un système
d’intelligence artificielle, influençant ses performances et/ou ses décisions. Cela
se produit lorsque les données utilisées pour l’entraîner sont incomplètes,
déséquilibrées ou biaisées, conduisant ainsi le modèle à produire des résultats
inexacts ou non représentatifs.

•   Erreurs systématiques dans un système d’IA qui peuvent conduire à des résultats
injustes ou discriminatoires.

Big data (mégadonnées, données massives ou grand jeu de données) : Terme
désignant des ensembles de données extrêmement volumineux et complexes qui
nécessitent des outils et des méthodes spécifiques pour leur collecte, stockage, traitement
et analyse dans de courts délais. Ces données, structurées ou non, sont issues de sources
hétérogènes (moteurs de recherche, open data, réseaux sociaux, données propriétaires,
données achetées commercialement). Pour les données issues de l’activité judiciaire, le
Big Data peut inclure des données statistiques, des traces de connexion dans les logiciels
des métiers (logs des applications), des bases de données des décisions des tribunaux. Par
extension, il désigne l’utilisation à grande échelle d’une quantité massive de données pour
en extraire des informations stratégiques, notamment par le secteur privé. Il présente des
critères de volume, de variété et de vélocité des données.

Chaînage : Processus de raisonnement utilisé en intelligence artificielle permettant
d’enchaîner des étapes logiques pour atteindre un but. Il s’appuie sur des règles et des
données, et peut fonctionner selon deux mécanismes de base (cf. Chaînage avant et
Chaînage arrière). Ces mécanismes sont essentiels pour résoudre des problèmes et imiter
le raisonnement humain.

•   Chaînage avant : Un raisonnement guidé par les données disponibles. A partir
d’informations initiales, le moteur d’inférence applique des règles dans le sens
« condition vers conclusion », enrichissant à chaque étape les données en mémoire. Dans
le domaine médical, le moteur pourrait partir de symptômes observés (fièvre et toux) pour
conclure qu’il s’agit peut-être d’une grippe.

•   Chaînage arrière : Un raisonnement guidé par un objectif ou une hypothèse. Le moteur
d’inférence part d’une conclusion potentielle et remonte vers les conditions nécessaires
pour la valider ou l’infirmer. Les étapes successives permettent de vérifier si les prérequis
sont remplis. Toujours dans le domaine médical, un moteur fonctionnant par chaînage
arrière postule que « le patient a une grippe », puis cherche à confirmer cette hypothèse
en vérifiant si les symptômes requis (fièvre et toux) sont présents.

Code source : Ensemble de fichiers textes contenant les instructions qui composent un
programme sous une forme lisible pour les humains. Il constitue une traduction
informatique du modèle algorithmique, servant de base à la création d’un logiciel
exécutable.

Code source ouvert (Open Source) : Désigne un logiciel dont le code source est ouvert,
autrement dit, librement accessible, permettant à toute personne de l’utiliser, de l’étudier,
de le copier, de le modifier et de le redistribuer, y compris sous une version modifiée.
Cette liberté est garantie à la fois sur le plan technique et juridique, conformément aux
licence Open Source.

Contexte : Désigne l’ensemble des données prises en compte par un modèle
d’intelligence artificielle lors de la prédiction. Pour associer une catégorie à un mot, on
pourra prendre en compte la phrase contenant le mot, les phrases précédentes et les
phrases suivantes. Plus la taille du contexte d’un modèle (exprimée généralement en
tokens), plus le modèle est en mesure de prendre en compte des éléments de contexte.

Destination (du système d’IA) : Usage prévu pour ce système, incluant sa finalité, son
contexte d’utilisation spécifique et les conditions dans lesquelles il est conçu pour
fonctionner (ex : un système destiné à traduire en anglais des textes anciens écrits en
français).

Données : Représentation d’une information en vue d’un traitement automatique. Les
algorithmes ne s’appliquent qu’à des informations qui peuvent être traduites
adéquatement en termes de « données » (et s’intégrer au cycle entrée / sortie des
algorithmes).

Données à caractère personnel : Toute information concernant une personne physique
identifiée ou identifiable (dite « personne concernée »), directement ou indirectement.
Parmi celles-ci, les données sensibles concernent les données relatives à des infractions,
des procédures et des condamnations pénales et des mesures de sûretés connexes.

Données ouvertes (open data) : Désigne la mise à disposition gratuite et publique de
bases de données structurées, téléchargeables dans leur intégralité. Ces données peuvent
être réutilisées librement, sous réserve de respecter les conditions définies par une licence
spécifique. Il ne faut pas confondre l’open data avec les informations publiques
accessibles individuellement sur des sites internet, mais dont les bases complètes ne sont
pas téléchargeables.

Entraînement : Processus par lequel un modèle d’apprentissage automatique apprend à
partir de données pour améliorer ses performances.

Exploration de données (Data Mining) : Processus d’analyse de grand volume de
données pour identifier des modèles, des corrélations, des tendances ou des informations
utiles, dans le but d’enrichir les systèmes d’intelligence artificielle, d’améliorer la prise
de décision ou de découvrir des connaissances cachées.

Génération augmentée par récupération (Retrieval Augmented Generation, dit
RAG) : Système d’intelligence artificielle qui combine deux étapes : la récupération
d’informations pertinentes à partir d’une base de données ou d’un ensemble de documents
(retrieval), puis la génération de texte fondé sur ces informations récupérées (generation).
Cela permet au modèle de produire des réponses plus précises et contextuelles en
intégrant des informations à jour et spécifiques aux requêtes posées.

Grand modèle de langage (Large Language Model) : Système d’intelligence artificielle
reposant sur le Deep Learning, entraîné sur une quantité massive de données textuelles.
Cette ingestion de données permet au modèle d’apprendre les règles du langage, de
maîtriser la syntaxe, l’orthographe et de développer une représentation contextuelle du

langage, ce qui le rend capable de comprendre et de répondre des requêtes complexes.
Chat GPT est un exemple de LLM.

Hypertrucage (deepfake) : Technique de synthèse de contenu multimédia reposant sur
l’IA. Elle permet de modifier des fichiers image, vidéo ou audio afin de créer des contenus
contrefaits.

Inférence : Capacité de l’intelligence artificielle ayant achevé son processus
d’apprentissage à raisonner et à tirer des conclusions à partir de données nouvelles.

Intelligence artificielle : Les termes d’intelligence artificielle regroupent l’ensemble des
sciences, théories et techniques ayant pour but la conception et le développement de
machines capables de reproduire les capacités cognitives d’un être humain.

La notion d’intelligence artificielle comporte un certain nombre de sous-catégories, parmi
lesquelles :

•   L’intelligence artificielle connexionniste (réseau de neurones) : retranscription,
dans la forme de l’IA, des phénomènes mentaux par le biais de réseaux de
neurones formels. Le système d’IA est alors composé de plusieurs couches : une
couche d’entrée qui capte les données brutes, une ou plusieurs couches dites
« cachées » qui traitent les informations en fonction d’un ensemble de paramètres
et une couche de sortie qui formule une réponse de sortie.

L’IA connexionniste se distingue de l’IA symbolique, fondée sur la
programmation logique, et dont l’intégralité du fonctionnement est lisible par
l’homme, facilitant son explicabilité.

Certains modèles d’IA, dits « hybrides », allient la logique inhérente aux IA
symboliques avec l’efficacité des méthodes d’apprentissage des IA
connexionnistes.

•   L’intelligence artificielle en périphérie (Edge IA) : système d’IA intégré à un
appareil au plus proche de son utilisateur, contrairement aux Cloud IA hébergées
sur un datacenter distant. Google assistant, Siri ou Alexa sont des exemples
d’Edge IA.

•   L’intelligence artificielle générative : IA dont la finalité est la création de
nouveau contenu texte ou multimédia en réponse à des requêtes. Elle est source
de défis éthiques et socio-économiques, génératrice de questionnements
philosophiques.

•   L’intelligence artificielle frugale : rattachable à la notion de sobriété, l’IA frugale
désigne une méthode de développement de systèmes d’IA prenant en compte
différentes problématiques (sociales, environnementales) sans se concentrer
exclusivement sur l’efficience du système. Cela se traduit par une redéfinition des
usages et des besoins : nouvelles contraintes dans l’utilisation des ressources (plus
petites quantités de données) et compromis sur le niveau de précision des résultats
obtenus.

•   L’intelligence artificielle forte (artificial general intelligence) : modèle
hypothétique de système d’IA doté de toutes les caractéristiques de l’intelligence
humaine. L’IA forte bénéficie d’une autonomie de conscience dans la résolution
de problèmes et la méthode d’apprentissage.

L’IA forte se distingue de l’IA faible (narrow AI), programmée et entraînée pour
appliquer l’intelligence exclusivement à la résolution d’un problème spécifique et
très performante dans son domaine d’entraînement, bien que moins flexible.

Enfin, l’intelligence artificielle à usage général, bien que pensée comme une IA
faible destinée à exécuter des fonctions génériques, a pu être utilisée et adaptée à
un large éventail d’applications pour lesquelles elle n’a pas été conçue
intentionnellement et spécifiquement.

•   L’intelligence artificielle d’approche probabiliste (ou statistique) : système d’IA
dont la finalité est la production de données de sortie assorties de probabilités
quant à leur exactitude.

L’IA probabiliste se distingue de l’IA déterministe, dont le degré d’inférence est
plus élevé. Bien que plus fiable, sa pertinence est limitée : elle permet
d’automatiser des tâches répétitives dont le degré d’erreur est moindre.

Interface de programmation d’application (API) : Solution informatique permettant à
des applications de communiquer entre elles et de s’échanger des données.

Logiciel : Ensemble des programmes, procédés et règles, et éventuellement de la
documentation, relatifs au fonctionnement d’un traitement de données. Le logiciel intègre
un ou plusieurs programmes informatiques.

Matrice de confusion : Mode de visualisation des résultats d’un système d’IA afin d’en
déterminer le degré d’inférence.

Exemple :

Métadonnées : Données secondaires qui accompagnent des données structurées et
fournissent des informations sur celles-ci (date et lieu de création…).

Moteur d’inférence : Logiciel intégrant une solution d’IA permettant à un système
expert de conduire des raisonnements logiques et de dériver des conclusions.

Partitionnement de données (Clustering) : Technique d’apprentissage, non supervisé,
consistant à regrouper des données similaires en sous-ensembles appelés clusters. Ces
regroupements sont faits en fonction de caractéristiques communes, souvent définies par
des critères de proximité ou de similarité, mesurés à l’aide de notions de distance entre
les objets. L’objectif est de diviser un ensemble de données en groupes homogènes afin
de faciliter leur analyse et leur interprétation.

Processeur graphique, unité de traitement graphique ou carte graphique(graphics
processing unit ou GPU) : Matériel informatique intégré à un système informatique et
assurant une fonction de calcul d’image. Son importante force de calcul l’a rendu
indispensable à l’exécution des systèmes d’IA connexionnistes, de leur phase
d’apprentissage jusqu’à leur inférence.

Profilage : Traitement utilisant les données personnelles d’un individu en vue d’analyser
et de prédire son comportement. Le profilage repose sur l’établissement d’un profil
individualisé, concernant une personne en particulier : il vise à évaluer certains de ses
aspects personnels, en vue d’émettre un jugement ou de tirer des conclusions sur elle.

Pseudonymisation : Pratique consistant à remplacer les données directement
identifiantes (nom, prénoms, etc.) d’un jeu de données par des données indirectement
identifiantes (alias, numéro séquentiel, etc.).

Requêtes (prompt) : Informations données à une IA générative pour qu’elle produise la
sortie correspondant à l’attente de son utilisateur.

Règlement sur l’intelligence artificielle (règlement IA ou IA Act) : Règlement de
l’Union européenne adopté en 2024 et visant à encadrer le développement et l’utilisation
des systèmes d’intelligence artificielle en les classifiant par niveau de risque. Les
exigences du règlement IA relèvent de la transparence des systèmes d’IA, du respect des
droits fondamentaux (données personnelles) mais aussi de la lutte conte la concurrence
déloyale et de la protection des droits de propriété intellectuelle.

Scientifique des données (data scientist ou ingénieur IA) : Personne chargée de
développer, d’entraîner et d’exploiter les systèmes d’IA.

Surapprentissage (overfitting ou surentraînement) : Méthode d’apprentissage d’IA qui
mène à l’apparition d’un système qui correspond trop précisément à une collection
particulière de données utilisées pour l’entrainement. Cette analyse risque de ne pas
correspondre à des données utilisées en phase de production et donc de ne pas permettre
une utilisation fiable du système d’IA.

Système expert : Logiciel capable de répondre à des questions en reproduisant les
mécanismes cognitifs d’un expert dans un domaine particulier. Un moteur d’inférence
peut être intégré à un système expert afin d’améliorer son efficacité.

Technologie juridique (Legal Technology) : Usage de la technologie pour développer,
proposer ou fournir des produits ou des services relatifs au droit et à la justice, ou
permettre l’accès des usagers du droit, professionnels ou non, à de tels produits ou
services.

Température (d’un modèle d’IA générative) : Mesure de la variabilité des réponses
d’un SIA à une même entrée.

Traitement automatique du langage naturel (TAL) ou natural language processing
(NLP) : Domaine multidisciplinaire impliquant la linguistique, l’informatique et
l’intelligence artificielle visant à créer des outils capables d’interpréter et de synthétiser
du texte pour diverses applications.

Transformeur (transformers) : Type d’architecture de réseau de neurones qui intègre un
mécanisme d’attention permettant de prendre en compte un contexte de grande
dimension. Principalement utilisé pour générer du texte cohérent et pertinent.

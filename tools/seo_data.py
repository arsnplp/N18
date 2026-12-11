# -*- coding: utf-8 -*-
"""Données SEO du site N°18 : villes, soins, textes.

Tout ce qui est écrit ici est publié. Ne rien inventer de vérifiable
(temps de trajet, lignes de bus, parkings) : les distances sont calculées
à vol d'oiseau depuis l'institut, et annoncées comme telles.
"""

# ⚠ À REMPLACER par le vrai nom de domaine avant la mise en ligne,
# puis relancer : python3 tools/build_seo.py
BASE = "https://www.n18-maisondesoins.fr"

TEL = "06 62 20 92 54"
TEL_INT = "+33662209254"
INSTITUT = {"lat": 43.527514, "lon": 5.438718}
ADRESSE = "150 avenue Georges Pompidou, Tour Hemilythe, 13100 Aix-en-Provence"
ITINERAIRE = ("https://maps.apple.com/place?map=h&amp;address=150+Avenue+Georges+Pompidou%2C+13100"
              "+Aix-en-Provence%2C+France&amp;coordinate=43.527514%2C5.438718&amp;name=150+Avenue+Georges+Pompidou")

# --------------------------------------------------------------------------
# Villes. "a" = à + ville, "de" = de + ville (élisions gérées à la main).
# "texte" : paragraphe propre à chaque commune (jamais dupliqué).
# --------------------------------------------------------------------------
VILLES = [
    dict(slug="venelles", nom="Venelles", a="à Venelles", de="de Venelles", type="commune",
         lat=43.5986, lon=5.4826, cp="13770",
         texte="Commune résidentielle posée sur le plateau au nord d’Aix, Venelles vit au rythme des allers-retours vers la ville. Beaucoup d’habitantes y travaillent ou y font leurs courses : un soin au N°18 se glisse facilement avant ou après une journée à Aix.",
         acces="Depuis Venelles, on rejoint Aix par le nord, en voiture ou en car."),
    dict(slug="le-tholonet", nom="Le Tholonet", a="au Tholonet", de="du Tholonet", type="commune",
         lat=43.5216, lon=5.5114, cp="13100",
         texte="Au pied de la Sainte-Victoire, Le Tholonet est l’un des villages les plus proches d’Aix côté est. Après une marche dans le massif ou une semaine chargée, un massage ou un drainage au N°18 prolonge ce besoin de calme, à quelques kilomètres seulement.",
         acces="Depuis Le Tholonet, la route descend directement vers l’est d’Aix."),
    dict(slug="meyreuil", nom="Meyreuil", a="à Meyreuil", de="de Meyreuil", type="commune",
         lat=43.4878, lon=5.4964, cp="13590",
         texte="Entre Aix et Gardanne, Meyreuil s’étire le long de la vallée de l’Arc, entre zones d’habitation et collines. Pour ses habitantes, Aix reste la ville la plus proche pour s’accorder un vrai moment de soin.",
         acces="Depuis Meyreuil, on remonte vers le sud-est d’Aix."),
    dict(slug="gardanne", nom="Gardanne", a="à Gardanne", de="de Gardanne", type="commune",
         lat=43.4548, lon=5.4696, cp="13120",
         texte="Ancienne ville minière devenue l’une des villes les plus actives du pays d’Aix, Gardanne est à une courte distance au sud. Les clientes qui en viennent combinent souvent leur soin avec une course ou un rendez-vous à Aix.",
         acces="Depuis Gardanne, Aix se rejoint en remontant vers le nord."),
    dict(slug="bouc-bel-air", nom="Bouc-Bel-Air", a="à Bouc-Bel-Air", de="de Bouc-Bel-Air", type="commune",
         lat=43.4522, lon=5.4140, cp="13320",
         texte="À mi-chemin entre Aix et Marseille, Bouc-Bel-Air est une commune résidentielle tournée vers les deux villes. Le N°18, au sud-ouest d’Aix, est l’une des adresses de soin les plus simples à rejoindre depuis chez vous.",
         acces="Depuis Bouc-Bel-Air, Aix est au nord, par l’autoroute ou les routes départementales."),
    dict(slug="cabries", nom="Cabriès", a="à Cabriès", de="de Cabriès", type="commune",
         lat=43.4411, lon=5.3800, cp="13480",
         texte="Village perché au sud-ouest d’Aix, Cabriès compte aussi le quartier de Calas. Entre le vieux village et les quartiers plus récents, ses habitantes ont l’habitude de monter à Aix pour leurs rendez-vous.",
         acces="Depuis Cabriès et Calas, Aix est au nord-est."),
    dict(slug="luynes", nom="Luynes", a="à Luynes", de="de Luynes", type="quartier",
         lat=43.4805, lon=5.4270, cp="13080",
         texte="Luynes est un quartier d’Aix-en-Provence, au sud de la ville, à la fois résidentiel et proche des grands axes. Le N°18 est tout près : de quoi réserver un soin sans traverser toute l’agglomération.",
         acces="Depuis Luynes, on remonte vers le centre d’Aix par le sud."),
    dict(slug="les-milles", nom="Les Milles", a="aux Milles", de="des Milles", type="quartier",
         lat=43.5040, lon=5.3830, cp="13290",
         texte="Village rattaché à Aix-en-Provence, Les Milles accueille aussi le grand pôle d’activités du sud-ouest de la ville. Pour celles qui y travaillent ou y habitent, un soin au N°18 se cale facilement en fin de journée.",
         acces="Depuis Les Milles, le N°18 est au nord-est, sur la route du centre."),
    dict(slug="puyricard", nom="Puyricard", a="à Puyricard", de="de Puyricard", type="quartier",
         lat=43.5810, lon=5.4190, cp="13540",
         texte="Au nord d’Aix, Puyricard est un village de la commune d’Aix entouré de vignes et de campagne. Ses habitantes descendent régulièrement en ville : le N°18 leur offre une adresse calme pour un soin sur rendez-vous.",
         acces="Depuis Puyricard, on descend vers Aix par le nord."),
    dict(slug="eguilles", nom="Éguilles", a="à Éguilles", de="d’Éguilles", type="commune",
         lat=43.5686, lon=5.3556, cp="13510",
         texte="Village perché à l’ouest d’Aix, Éguilles domine la campagne aixoise. Le N°18, installé à l’ouest de la ville, est l’un des instituts les plus pratiques à rejoindre depuis le village.",
         acces="Depuis Éguilles, Aix est à l’est, en descendant du village."),
    dict(slug="saint-cannat", nom="Saint-Cannat", a="à Saint-Cannat", de="de Saint-Cannat", type="commune",
         lat=43.6206, lon=5.2978, cp="13760",
         texte="Au nord-ouest d’Aix, sur la route de Lambesc et de Salon-de-Provence, Saint-Cannat garde son caractère de village provençal. Pour un soin plus long, comme un drainage du corps ou une madérothérapie, beaucoup de clientes font le trajet jusqu’à Aix.",
         acces="Depuis Saint-Cannat, Aix est au sud-est."),
    dict(slug="ventabren", nom="Ventabren", a="à Ventabren", de="de Ventabren", type="commune",
         lat=43.5383, lon=5.2953, cp="13122",
         texte="Village perché à l’ouest d’Aix, non loin de l’aqueduc de Roquefavour, Ventabren est à la fois proche de la ville et à l’écart de son agitation. Le N°18 vous reçoit à l’ouest d’Aix, du côté de votre arrivée.",
         acces="Depuis Ventabren, Aix est à l’est."),
    dict(slug="fuveau", nom="Fuveau", a="à Fuveau", de="de Fuveau", type="commune",
         lat=43.4531, lon=5.5617, cp="13710",
         texte="Village provençal à l’est d’Aix, entre Gardanne et Rousset, Fuveau attire de plus en plus de familles. Ses habitantes cherchent souvent un institut à Aix pour des soins qu’elles ne trouvent pas sur place.",
         acces="Depuis Fuveau, Aix est au nord-ouest."),
    dict(slug="rousset", nom="Rousset", a="à Rousset", de="de Rousset", type="commune",
         lat=43.4828, lon=5.6197, cp="13790",
         texte="À l’est d’Aix, dans la haute vallée de l’Arc, Rousset est connue pour son pôle d’entreprises de la microélectronique. Beaucoup de celles qui y travaillent passent par Aix : un soin au N°18 s’organise facilement sur le chemin.",
         acces="Depuis Rousset, Aix est à l’ouest, par l’autoroute ou la vallée de l’Arc."),
    dict(slug="pertuis", nom="Pertuis", a="à Pertuis", de="de Pertuis", type="commune",
         lat=43.6944, lon=5.5017, cp="84120",
         texte="De l’autre côté de la Durance, dans le Vaucluse, Pertuis est la porte du sud Luberon et tournée vers Aix pour beaucoup de ses habitantes. Le N°18 vaut le trajet pour un soin long, en choisissant un créneau adapté.",
         acces="Depuis Pertuis, on rejoint Aix par le sud, en traversant la Durance."),
    dict(slug="vitrolles", nom="Vitrolles", a="à Vitrolles", de="de Vitrolles", type="commune",
         lat=43.4600, lon=5.2486, cp="13127",
         texte="À l’ouest d’Aix, entre la ville et l’étang de Berre, Vitrolles est l’une des grandes communes du secteur. Ses habitantes qui cherchent un institut calme, sur rendez-vous, trouvent au N°18 une adresse à l’ouest d’Aix.",
         acces="Depuis Vitrolles, Aix est au nord-est."),
]

# Villes mises en avant dans le pied de page (8 + lien vers toutes).
VILLES_PIED = ["venelles", "le-tholonet", "puyricard", "les-milles", "gardanne", "bouc-bel-air", "eguilles", "pertuis"]

# --------------------------------------------------------------------------
# Soins
# --------------------------------------------------------------------------
SOINS = [
    dict(
        cle="drainage", slug="drainage-lymphatique", page="drainage-lymphatique.html",
        nom="Drainage lymphatique", nom_court="Drainage", kw="drainage lymphatique",
        h1="Drainage lymphatique près {de}", soin_param="drainage-lymphatique",
        prix=[("Visage", "30 min", "55"), ("Jambes", "40 min", "65"), ("Corps", "1 h", "95"), ("Corps + visage", "1 h 30", "125")],
        fourchette="de 30 min à 1 h 30, de 55 à 125 €",
        intros=[
            "Le drainage lymphatique du N°18 est un modelage aux gestes lents, réguliers et enveloppants. Chloé le pratique à la main dans son institut d’Aix-en-Provence, à environ {dist} km {de}. Visage, jambes, corps entier ou corps et visage : vous choisissez la zone, elle adapte la séance.",
            "Vous habitez {nom_a_court} et vous cherchez un drainage lymphatique dans un cadre calme ? Le N°18 vous reçoit à Aix-en-Provence, à environ {dist} km de chez vous. Les gestes sont lents et réguliers, et la séance dure de 30 minutes à 1 h 30 selon la zone choisie.",
            "Pour les habitantes {de}, le N°18 propose le drainage lymphatique en quatre formules, du visage seul au corps entier. C’est un soin de confort réalisé à la main par Chloé, sur rendez-vous, à environ {dist} km, à Aix-en-Provence.",
        ],
        ressenti="Beaucoup de clientes le choisissent pour la sensation de jambes plus légères en fin de journée, ou simplement pour s’offrir un long moment de calme. C’est un soin de bien-être : il ne remplace ni un avis médical ni une séance prescrite par un professionnel de santé.",
        deroule=["Un échange avec Chloé sur votre demande et la zone choisie.", "Le soin en cabine, aux gestes lents et réguliers, sur la durée réservée.", "Un conseil pour la suite, et une autre formule si elle vous conviendrait mieux."],
        faq=[
            ("Quelle formule de drainage choisir quand on vient {de} ?", "Tout dépend de la zone et du temps dont vous disposez. Les jambes (40 min) se glissent facilement dans une journée ; le corps (1 h) ou le corps et le visage (1 h 30) demandent de prévoir le trajet en plus. Chloé vous conseille avant de fixer le créneau."),
            ("Le drainage lymphatique du N°18 est-il un soin médical ?", "Non. C’est un modelage de confort et de bien-être. Il ne remplace ni un avis médical ni une séance prescrite par un professionnel de santé."),
        ],
        blog="drainage-lymphatique-premiere-seance",
    ),
    dict(
        cle="madero", slug="maderotherapie", page="maderotherapie.html",
        nom="Madérothérapie", nom_court="Madérothérapie", kw="madérothérapie",
        h1="Madérothérapie près {de}", soin_param="maderotherapie",
        prix=[("1 zone", "1 h", "80"), ("2 zones", "2 h", "140")],
        fourchette="1 zone en 1 h à 80 €, 2 zones en 2 h à 140 €",
        intros=[
            "La madérothérapie est un modelage du corps réalisé avec des instruments en bois. Au N°18, à environ {dist} km {de}, Chloé travaille une ou deux zones par séance, à un rythme soutenu et toujours ajusté à votre confort.",
            "Vous cherchez une séance de madérothérapie sans aller loin {de} ? Le N°18 vous reçoit à Aix-en-Provence, à environ {dist} km. Chaque instrument en bois a son usage, et Chloé adapte la pression à la zone travaillée.",
            "Pour les habitantes {de}, le N°18 propose la madérothérapie en deux formats : une zone en une heure, ou deux zones en deux heures. Un soin de confort, réalisé par Chloé dans son institut d’Aix-en-Provence, à environ {dist} km.",
        ],
        ressenti="Les instruments roulent et glissent sur la peau, avec une intensité que vous pouvez faire ajuster à tout moment. C’est un soin de confort, sans visée médicale : Chloé vous explique chaque étape pendant la séance.",
        deroule=["Vous choisissez avec Chloé la ou les zones à travailler.", "Le modelage aux instruments en bois, à un rythme soutenu et ajusté.", "Un point en fin de séance, et un rythme de rendez-vous si vous le souhaitez."],
        faq=[
            ("Une zone ou deux zones quand on vient {de} ?", "Une zone tient en une heure. Deux zones demandent deux heures : depuis {nom}, pensez à ajouter le trajet pour choisir un créneau confortable. Chloé vous aide à décider au moment de la réservation."),
            ("La madérothérapie est-elle douloureuse ?", "Le rythme est soutenu, mais la pression s’adapte à la zone et à votre confort. Vous pouvez demander à Chloé d’ajuster l’intensité à tout moment. C’est un soin de confort, sans visée médicale."),
        ],
        blog="maderotherapie-comment-se-passe-une-seance",
    ),
    dict(
        cle="massage", slug="massage", page="massages.html",
        nom="Massages", nom_court="Massage", kw="massage",
        h1="Massage près {de}", soin_param="massage-relaxant",
        prix=[("Massage relaxant", "30 min", "50"), ("Massage relaxant", "45 min", "70"), ("Massage relaxant", "1 h", "90"), ("Massage crânien", "30 min", "40"), ("Massage des mains", "25 min", "30")],
        fourchette="de 25 min à 1 h, de 30 à 90 €",
        intros=[
            "Massage relaxant, crânien ou des mains : le N°18 propose trois massages de bien-être, de vingt-cinq minutes à une heure, à environ {dist} km {de}. Chloé vous reçoit dans son institut d’Aix-en-Provence, sur rendez-vous.",
            "Vous habitez {nom_a_court} et vous avez envie d’un vrai moment pour vous ? Au N°18, à Aix-en-Provence, à environ {dist} km, Chloé propose des massages de bien-être où le geste suit votre rythme.",
            "Pour les habitantes {de}, le N°18 est une adresse calme pour un massage sur rendez-vous : relaxant en trois durées, crânien ou des mains. L’institut est à environ {dist} km, à Aix-en-Provence.",
        ],
        ressenti="Chaque massage commence par quelques mots échangés avec Chloé : ce dont vous avez envie, les zones à privilégier, la pression que vous aimez. Ce sont des soins de confort, sans visée médicale.",
        deroule=["Vous choisissez le massage et la durée qui vous font envie.", "Le massage, au rythme qui vous convient, dans une cabine calme.", "Vous repartez à votre rythme, sans précipitation."],
        faq=[
            ("Quel massage choisir pour un premier rendez-vous ?", "Le massage relaxant est le plus complet, en 30, 45 minutes ou une heure. Le massage crânien (30 min) et le massage des mains (25 min) sont des formats courts, faciles à caler dans une journée, même en venant {de}."),
            ("Peut-on offrir un massage au N°18 ?", "Appelez Chloé au 06 62 20 92 54 pour en parler : elle vous dira ce qu’il est possible d’organiser."),
        ],
        blog="massage-relaxant-cranien-ou-mains-lequel-choisir",
    ),
    dict(
        cle="postop", slug="soin-post-operatoire", page="soin-post-operatoire.html",
        nom="Soin post-opératoire", nom_court="Soin post-opératoire", kw="soin post-opératoire",
        h1="Soin post-opératoire près {de}", soin_param="soin-post-operatoire",
        prix=[],
        fourchette="tarif communiqué lors du premier échange",
        intros=[
            "Après une opération, Chloé propose au N°18 un accompagnement de confort, à environ {dist} km {de}. Il se prépare toujours par un échange avec elle, pour comprendre votre situation avant de fixer quoi que ce soit.",
            "Vous habitez {nom_a_court} et vous cherchez un soin de confort après une opération ? Le N°18, à Aix-en-Provence, à environ {dist} km, propose un accompagnement pensé autour de votre confort, en complément du suivi de votre chirurgien ou de votre médecin, jamais à sa place.",
            "Pour les habitantes {de}, le N°18 propose un soin de bien-être après une opération, construit avec vous lors d’un premier échange. L’institut est à environ {dist} km, à Aix-en-Provence.",
        ],
        ressenti="Ce n’est pas un soin médical : il vient en complément du suivi de votre chirurgien ou de votre médecin. Demandez-lui son avis avant de réserver. Si ce soin ne vous convient pas encore, Chloé vous oriente vers un autre soin de la carte.",
        deroule=["Vous appelez ou demandez un rappel pour expliquer votre situation.", "Chloé vous dit ce qui est possible, à quel moment, et ce qu’il vaut mieux attendre.", "Le rendez-vous est fixé ensemble, une fois confirmé par Chloé."],
        faq=[
            ("Puis-je venir {de} peu après mon opération ?", "Parlez-en d’abord à Chloé, et demandez l’avis de votre chirurgien ou de votre médecin. Elle vous dira ce qu’elle peut proposer et à quel moment. Pensez aussi au trajet : choisissez un créneau où quelqu’un peut vous accompagner si besoin."),
            ("Combien coûte le soin post-opératoire ?", "Le tarif est communiqué par Chloé lors du premier échange, selon votre demande. Aucun créneau n’est réservé sans sa confirmation."),
        ],
        blog="soin-apres-une-operation-questions-avant-de-reserver",
    ),
]

# --------------------------------------------------------------------------
# Blog : articles publiés (le contenu est dans tools/blog_articles.py)
# --------------------------------------------------------------------------

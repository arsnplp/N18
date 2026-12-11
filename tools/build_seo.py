#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur SEO du site N°18.

Usage : python3 tools/build_seo.py   (depuis le dossier N18)

Ce script :
  1. réécrit le menu et le pied de page de TOUTES les pages (liens Blog + villes) ;
  2. génère le hub « Aix-en-Provence et alentours », 16 pages ville et
     64 pages soin × ville (cocon sémantique) ;
  3. génère le blog (blog/index.html + articles + modèle) ;
  4. ajoute canonical, Open Graph et JSON-LD dans le <head> de chaque page ;
  5. ajoute les blocs de maillage sur l'accueil et les 4 pages soin ;
  6. écrit sitemap.xml, robots.txt et llms.txt ;
  7. contrôle titres, descriptions, H1, liens internes et JSON-LD.

Il est idempotent : on peut le relancer après chaque modification.
"""
import html, json, math, os, re, sys, glob

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
ROOT = os.path.dirname(ICI)
from seo_data import BASE, TEL, TEL_INT, INSTITUT, ADRESSE, ITINERAIRE, VILLES, VILLES_PIED, SOINS  # noqa
from blog_articles import ARTICLES  # noqa

AUJ = "2026-12-11"
HUB = "aix-en-provence-et-alentours.html"
ID_N18 = BASE + "/#n18"
ALERTES = []

def esc(s):
    return html.escape(s, quote=True)

def texte(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

# ------------------------------------------------------------------ géo
def distance_km(v):
    la1, lo1, la2, lo2 = map(math.radians, [INSTITUT["lat"], INSTITUT["lon"], v["lat"], v["lon"]])
    a = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return max(1, round(6371 * 2 * math.asin(math.sqrt(a))))

def direction(v):
    la1, lo1, la2, lo2 = map(math.radians, [INSTITUT["lat"], INSTITUT["lon"], v["lat"], v["lon"]])
    y = math.sin(lo2 - lo1) * math.cos(la2)
    x = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1)
    b = (math.degrees(math.atan2(y, x)) + 360) % 360
    noms = ["au nord", "au nord-est", "à l’est", "au sud-est", "au sud", "au sud-ouest", "à l’ouest", "au nord-ouest"]
    return noms[int((b + 22.5) // 45) % 8]

for v in VILLES:
    v["dist"] = distance_km(v)
    v["dir"] = direction(v)

def voisines(v, n=4):
    def d(a, b):
        return math.hypot(a["lat"] - b["lat"], (a["lon"] - b["lon"]) * math.cos(math.radians(a["lat"])))
    return sorted([w for w in VILLES if w is not v], key=lambda w: d(v, w))[:n]

def page_ville(v):
    return f"institut-soins-{v['slug']}.html"

def page_soin_ville(s, v):
    return f"{s['slug']}-{v['slug']}.html"

SOIN = {s["cle"]: s for s in SOINS}
VILLE = {v["slug"]: v for v in VILLES}

# ------------------------------------------------------------------ gabarits communs
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&amp;family=Anton&amp;family=DM+Sans:opsz,wght@9..40,400;9..40,500&amp;family=Pinyon+Script&amp;display=swap" rel="stylesheet">')

def header(R, cur=""):
    def c(k):
        return ' aria-current="page"' if k == cur else ""
    sous = "".join(f'<li><a href="{R}{s["page"]}" data-nav="{s["page"][:-5]}"{c(s["page"][:-5])}>{s["nom"]}</a></li>' for s in SOINS)
    return (f'<header class="top"><div class="wrap top__in"><a class="brand" href="{R}index.html" aria-label="N°18 Maison de soins, retour à l’accueil">'
            f'<span class="brand__n">N°18</span><span class="brand__s">Maison de soins</span></a>'
            f'<button class="burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button>'
            f'<nav id="menu" class="nav" aria-label="Navigation principale"><ul>'
            f'<li><a href="{R}index.html" data-nav="accueil"{c("accueil")}>Accueil</a></li>'
            f'<li class="has-sub"><button class="sub-btn" type="button" aria-expanded="false" aria-controls="sub-soins">Les soins</button><ul id="sub-soins" class="sub">{sous}</ul></li>'
            f'<li><a href="{R}tarifs.html" data-nav="tarifs"{c("tarifs")}>Tarifs</a></li>'
            f'<li><a href="{R}chloe.html" data-nav="chloe"{c("chloe")}>Chloé</a></li>'
            f'<li><a href="{R}blog/index.html" data-nav="blog"{c("blog")}>Blog</a></li>'
            f'</ul><a class="btn btn--sm" href="{R}contact.html#demande">Demander un rendez-vous</a></nav></div></header>')

def footer(R):
    soins = "".join(f'<li><a href="{R}{s["page"]}">{s["nom"]}</a></li>' for s in SOINS)
    villes = "".join(f'<li><a href="{R}{page_ville(VILLE[k])}">Soins près {VILLE[k]["de"]}</a></li>' for k in VILLES_PIED)
    return f'''<footer class="pied">
  <div class="wrap">
    <div class="pied__cta">
      <div>
        <p class="pied__sur">Prenez le temps</p>
        <h2 class="pied__titre">Réservez votre moment au N°18</h2>
      </div>
      <div class="pied__actions">
        <a class="pied__btn" href="{R}contact.html#demande">Demander un rendez-vous</a>
        <a class="pied__btn pied__btn--ligne" href="tel:{TEL_INT}">{TEL}</a>
      </div>
    </div>
    <div class="pied__grille">
      <div class="pied__marque">
        <a class="pied__logo" href="{R}index.html" aria-label="N°18 Maison de soins, retour à l’accueil"><span class="pied__n">N°18</span><span class="pied__s">Maison de soins</span></a>
        <p>Maison de soins à Aix-en-Provence. Massages et modelages de confort, non médicaux.</p>
        <a class="pied__insta" href="https://www.instagram.com/n18_maisondesoins/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor"/></svg>@n18_maisondesoins</a>
        <p class="pied__ibiza">Prochainement · Ibiza</p>
      </div>
      <nav class="pied__col" aria-label="Les soins">
        <p class="pied__label">Les soins</p>
        <ul>{soins}</ul>
      </nav>
      <nav class="pied__col" aria-label="Autour d’Aix">
        <p class="pied__label">Autour d’Aix</p>
        <ul>{villes}<li><a href="{R}{HUB}">Toutes les communes →</a></li></ul>
      </nav>
      <nav class="pied__col" aria-label="La maison">
        <p class="pied__label">La maison</p>
        <ul><li><a href="{R}index.html">Accueil</a></li><li><a href="{R}tarifs.html">Tarifs 2026</a></li><li><a href="{R}chloe.html">Chloé</a></li><li><a href="{R}blog/index.html">Blog</a></li><li><a href="{R}contact.html">Contact</a></li></ul>
      </nav>
      <div class="pied__col">
        <p class="pied__label">Nous trouver</p>
        <ul><li>150 avenue Georges Pompidou<br>Tour Hemilythe<br>13100 Aix-en-Provence</li><li><a href="tel:{TEL_INT}">{TEL}</a></li><li>Sur rendez-vous, confirmé par Chloé.</li><li><a href="{ITINERAIRE}" target="_blank" rel="noopener">Itinéraire →</a></li></ul>
      </div>
    </div>
    <div class="bas-pied">
      <p>© 2026 N°18 – Maison de soins. Soins de bien-être et de confort, sans visée médicale ni thérapeutique.</p>
      <a class="pied__haut" href="#">Haut de page ↑</a>
    </div>
  </div>
</footer>'''

def seo_bloc(path, titre, desc, ld, image="images/visuels/header-chloe.jpg", type_og="website"):
    url = BASE + "/" + (path if path != "index.html" else "")
    img = BASE + "/" + image
    graph = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)
    return ("<!-- SEO:AUTO-START -->\n"
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="{type_og}"><meta property="og:site_name" content="N°18 – Maison de soins"><meta property="og:locale" content="fr_FR">\n'
            f'<meta property="og:title" content="{esc(titre)}"><meta property="og:description" content="{esc(desc)}">\n'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="geo.region" content="FR-13"><meta name="geo.placename" content="Aix-en-Provence"><meta name="geo.position" content="{INSTITUT["lat"]};{INSTITUT["lon"]}">\n'
            f'<script type="application/ld+json">{graph}</script>\n'
            "<!-- SEO:AUTO-END -->")

def document(path, R, titre, desc, ld, corps, cur="", robots=None, image="images/visuels/header-chloe.jpg", type_og="website", extra_head=""):
    if len(titre) > 65:
        ALERTES.append(f"titre > 65 ({len(titre)}) : {path} : {titre}")
    if not (110 <= len(desc) <= 160):
        ALERTES.append(f"description {len(desc)} car. : {path}")
    rob = f'<meta name="robots" content="{robots}">\n' if robots else ""
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titre)}</title>
<meta name="description" content="{esc(desc)}">
{rob}<meta name="theme-color" content="#F3E9D9">
{FONTS}
<link rel="stylesheet" href="{R}css/style.css">
{extra_head}{seo_bloc(path, titre, desc, ld, image, type_og)}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
{header(R, cur)}
<main id="contenu">
{corps}
</main>
{footer(R)}
<script src="{R}js/site.js" defer></script>
</body>
</html>
'''

# ------------------------------------------------------------------ JSON-LD
def ld_fil(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + (u if u != "index.html" else "")}
        for i, (n, u) in enumerate(items)]}

def ld_faq(qr):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": texte(q), "acceptedAnswer": {"@type": "Answer", "text": texte(r)}} for q, r in qr]}

def ld_entreprise():
    return {
        "@type": ["DaySpa", "HealthAndBeautyBusiness"], "@id": ID_N18,
        "name": "N°18 – Maison de soins", "url": BASE + "/", "telephone": TEL_INT,
        "image": BASE + "/images/visuels/header-chloe.jpg",
        "description": "Maison de soins à Aix-en-Provence : drainage lymphatique, madérothérapie, massages et soin de confort après une opération. Soins de bien-être, non médicaux, sur rendez-vous.",
        "address": {"@type": "PostalAddress", "streetAddress": "150 avenue Georges Pompidou, Tour Hemilythe", "postalCode": "13100", "addressLocality": "Aix-en-Provence", "addressRegion": "Provence-Alpes-Côte d’Azur", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": INSTITUT["lat"], "longitude": INSTITUT["lon"]},
        "hasMap": "https://www.openstreetmap.org/?mlat=43.527514&mlon=5.438718",
        "priceRange": "30 € – 140 €", "currenciesAccepted": "EUR",
        "sameAs": ["https://www.instagram.com/n18_maisondesoins/"],
        "areaServed": [{"@type": "City", "name": "Aix-en-Provence"}] + [{"@type": "City", "name": v["nom"]} for v in VILLES],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Soins du N°18", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nom"], "url": BASE + "/" + s["page"]}} for s in SOINS]},
    }

def ld_service(s, url, zone, zone_de=""):
    d = {"@type": "Service", "name": s["nom"] + (f" près {zone_de}" if zone != "Aix-en-Provence" else " à Aix-en-Provence"),
         "serviceType": s["nom"], "url": BASE + "/" + url, "provider": {"@id": ID_N18},
         "areaServed": {"@type": "City", "name": zone}}
    if s["prix"]:
        d["offers"] = [{"@type": "Offer", "name": f"{n} ({du})", "price": p, "priceCurrency": "EUR"} for n, du, p in s["prix"]]
    return d

# ------------------------------------------------------------------ morceaux HTML
def fil_html(R, items):
    parts = [f'<a href="{R}{u}">{n}</a>' if u else n for n, u in items]
    return f'<p class="fil">{" / ".join(parts)}</p>'

def qr_html(titre_id, qr, titre="Avant de réserver"):
    det = "\n    ".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in qr)
    return f'''<section class="sec sec--filet" aria-labelledby="{titre_id}"><div class="wrap g12">
  <div class="c4 pile qr__tete"><p class="sur">Questions</p><h2 id="{titre_id}">{titre}</h2><p class="chapo">Une autre question ? Chloé vous répond directement.</p><div class="actions"><a class="btn btn--noir" href="tel:{TEL_INT}">Appeler le <span class="tel">{TEL}</span></a></div></div>
  <div class="c7 s6 qr">
    {det}
  </div>
</div></section>'''

def appel_html(R, titre, phrase, soin_param=""):
    return ""  # bandeau supprimé : le pied de page porte la réservation
    return (f'<section class="sec appel sombre"><div class="wrap g12 bas"><div class="c7 pile"><p class="sur">Rendez-vous</p><h2>{titre}</h2><p>{phrase}</p></div>'
            f'<div class="c5 s8"><div class="actions" style="margin-top:0"><a class="btn btn--clair" href="{R}contact.html?soin={soin_param}#demande">Demander un rendez-vous</a>'
            f'<a class="btn btn--ligne" href="tel:{TEL_INT}">Appeler le <span class="tel">{TEL}</span></a></div></div></div></section>')

def prix_html(s):
    if not s["prix"]:
        return ('<p class="note">Le tarif est communiqué par Chloé lors du premier échange, selon votre demande. '
                'Aucun créneau n’est réservé sans sa confirmation.</p>')
    li = "".join(f'<li><span class="nom">{n}</span><span class="dp"><span>{du}</span><span aria-hidden="true">·</span><span class="euro">{p}&nbsp;€</span></span></li>' for n, du, p in s["prix"])
    return f'<ul class="prix">{li}</ul>'

def liens_html(titre, liens, cls=""):
    li = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in liens)
    return f'<div class="maillage__bloc {cls}"><h3>{titre}</h3><ul class="maillage__liste">{li}</ul></div>'

def tete_photo(R, fond, fil, sur, h1, chapo, actions):
    return (f'<section class="page-tete page-tete--photo page-tete--long" style="--fond:url(../images/visuels/{fond})"><div class="wrap">\n'
            f'  <div class="page-tete__txt">{fil}<p class="sur">{sur}</p><h1>{h1}</h1><p class="chapo">{chapo}</p><div class="actions">{actions}</div></div>\n'
            f'</div></section>')

def tete_centre(fil, sur, h1, sous, cls=""):
    return (f'<section class="tete-chloe tete-centre {cls}">\n  <div class="tete-chloe__txt">\n    {fil}\n'
            f'    <p class="tete-chloe__sur">{sur}</p>\n    <span class="tete-chloe__trait" aria-hidden="true"></span>\n'
            f'    <h1>{h1}</h1>\n    <p class="tete-chloe__sous">{sous}</p>\n  </div>\n</section>')

# ------------------------------------------------------------------ 1. pages soin × ville
def gen_soin_ville(s, v, i):
    path = page_soin_ville(s, v)
    R = ""
    dist, dirn = v["dist"], v["dir"]
    nom_a_court = v["a"]
    intro = s["intros"][i % 3].format(dist=dist, de=v["de"], nom=v["nom"], nom_a_court=nom_a_court)
    h1 = s["h1"].format(de=v["de"])
    titre = f"{h1} | N°18 Aix-en-Provence"
    if len(titre) > 65:
        titre = f"{h1} | N°18 Aix"
    if len(titre) > 65:
        titre = f"{h1} | N°18"
    if s["prix"]:
        desc = f"{s['nom']} près {v['de']} : {s['fourchette']}, au N°18 à Aix-en-Provence, à {dist} km. Rendez-vous au {TEL}."
    else:
        desc = f"Soin de confort après une opération près {v['de']}, au N°18 à Aix-en-Provence ({dist} km). Premier échange avec Chloé au {TEL}."
    if len(desc) > 160:
        desc = f"{s['nom']} près {v['de']} : {s['fourchette']}, au N°18 à Aix ({dist} km). Rendez-vous au {TEL}."
    fil_items = [("Accueil", "index.html"), (s["nom"], s["page"]), (v["nom"], None)]
    actions = (f'<a class="btn" href="contact.html?soin={s["soin_param"]}#demande">Demander un rendez-vous</a>'
               f'<a class="lien" href="tel:{TEL_INT}">Appeler le {TEL}</a>')
    sur = "Quartier d’Aix" if v["type"] == "quartier" else "Pays d’Aix"
    tete = tete_photo(R, "header-drainage.jpg", fil_html(R, fil_items), sur, h1,
                      f"Au N°18, à Aix-en-Provence, à environ {dist} km {v['de']}. Sur rendez-vous avec Chloé.", actions)

    intro_sec = f'''<section class="sec intro" aria-labelledby="t-intro"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">{s["nom_court"]}</p><h2 id="t-intro">Un soin de confort,<br> à {dist} km {v["de"]}</h2></div>
  <div class="c7 s6 pile pile--l lecture">
    <p>{intro}</p>
    <p>{s["ressenti"]}</p>
    <p>Pour tout savoir sur le soin, ses formules et son déroulé, voyez aussi <a href="{s["page"]}">la page {s["nom"]} à Aix-en-Provence</a>.</p>
  </div>
</div></section>'''

    titres_et = ["Un échange", "Le soin", "La suite"] if s["cle"] != "postop" else ["Vous appelez", "Chloé vous répond", "Le rendez-vous"]
    etapes = "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in zip(titres_et, s["deroule"]))
    prix_sec = f'''<section class="sec sec--teinte" aria-labelledby="t-prix"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">Tarifs 2026</p><h2 id="t-prix">{"Formules et prix" if s["prix"] else "Tarif"}</h2><p class="note">Prix nets, par séance.</p></div>
  <div class="c7 s6 pile">{prix_html(s)}
    <ol class="etapes etapes--courtes">{etapes}</ol>
  </div>
</div></section>'''

    venir = f'''<section class="sec" aria-labelledby="t-venir"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">Venir au N°18</p><h2 id="t-venir">Depuis {v["nom"]}</h2></div>
  <div class="c7 s6 pile pile--l lecture">
    <p>{v["texte"]}</p>
    <p>Le N°18 se trouve à environ {dist} km {v["de"]} à vol d’oiseau : {v["nom"]} est {dirn} de l’institut. {v["acces"]} Ajoutez le trajet à la durée du soin en choisissant votre créneau.</p>
    <p><strong>Adresse :</strong> {ADRESSE}.</p>
    <div class="actions"><a class="btn btn--ligne" href="{ITINERAIRE}" target="_blank" rel="noopener">Ouvrir l’itinéraire</a><a class="lien" href="{page_ville(v)}">Tous les soins près {v["de"]}</a></div>
  </div>
</div></section>'''

    autres = [(f'{o["nom"]} près {v["de"]}', page_soin_ville(o, v)) for o in SOINS if o is not s]
    autres.append((f"Institut de soins près {v['de']}", page_ville(v)))
    vois = [(f'{s["nom"]} près {w["de"]}', page_soin_ville(s, w)) for w in voisines(v)]
    vois.append((f"{s['nom']} à Aix-en-Provence", s["page"]))
    art = next(a for a in ARTICLES if a["slug"] == s["blog"])
    lire = [(art["titre_carte"], f"blog/{art['slug']}.html"), ("Toutes les communes autour d’Aix", HUB), ("Tous les tarifs", "tarifs.html")]
    maillage = f'''<section class="sec sec--teinte maillage" aria-labelledby="t-maillage"><div class="wrap">
  <div class="entete"><p class="sur">Près de chez vous</p><h2 id="t-maillage">À découvrir aussi</h2></div>
  <div class="maillage__grille">
    {liens_html(f"Les autres soins pour les habitantes {v['de']}", autres)}
    {liens_html(f"{s['nom']} dans les communes voisines", vois)}
    {liens_html("À lire et à consulter", lire)}
  </div>
</div></section>'''

    qr = [
        (f"Combien de temps prévoir pour venir {v['de']} ?",
         f"Le N°18 est à environ {dist} km {v['de']}, à vol d’oiseau. Ajoutez le temps de trajet à la durée de votre soin et prévoyez quelques minutes d’avance pour vous installer sans vous presser."),
        (s["faq"][0][0].format(de=v["de"], nom=v["nom"]), s["faq"][0][1].format(de=v["de"], nom=v["nom"])),
        (s["faq"][1][0].format(de=v["de"], nom=v["nom"]), s["faq"][1][1].format(de=v["de"], nom=v["nom"])),
        (f"Comment réserver depuis {v['nom']} ?",
         f"Appelez Chloé au {TEL} ou laissez vos disponibilités depuis la page Contact. Elle tient son planning elle-même : votre créneau est réservé une fois qu’elle vous l’a confirmé."),
    ]
    corps = "\n\n".join([tete, intro_sec, prix_sec, venir, maillage, qr_html("t-q", qr),
                         appel_html(R, f"Réserver depuis {v['nom']}", "Choisissez votre formule, donnez vos disponibilités en tenant compte du trajet. Chloé vous confirme le créneau.", s["soin_param"])])
    ld = [ld_service(s, path, v["nom"], v["de"]),
          ld_fil([("Accueil", "index.html"), (s["nom"], s["page"]), (v["nom"], path)]),
          ld_faq(qr)]
    return path, document(path, R, titre, desc, ld, corps, cur=s["page"][:-5])

# ------------------------------------------------------------------ 2. pages ville
def gen_ville(v):
    path = page_ville(v)
    R = ""
    h1 = f"Institut de soins près {v['de']}"
    titre = f"Institut de soins près {v['de']} | N°18 Aix"
    if len(titre) > 65:
        titre = f"Soins et massages près {v['de']} | N°18"
    desc = f"Massage, drainage lymphatique, madérothérapie près {v['de']} : le N°18 vous reçoit à Aix-en-Provence, à {v['dist']} km. Rendez-vous au {TEL}."
    if len(desc) > 160:
        desc = f"Massage, drainage, madérothérapie près {v['de']} : le N°18 vous reçoit à Aix, à {v['dist']} km. Rendez-vous au {TEL}."
    tete = tete_centre(fil_html(R, [("Accueil", "index.html"), ("Autour d’Aix", HUB), (v["nom"], None)]),
                       "Maison de soins à Aix-en-Provence", h1,
                       f"À {v['dist']} km {v['de']}<br> sur rendez-vous avec Chloé", "tete-centre--long")
    cartes = "".join(
        f'<a class="soin-lien" href="{page_soin_ville(s, v)}"><span class="soin-lien__n">0{k + 1}</span>'
        f'<span class="soin-lien__nom">{s["nom"]}</span><span class="soin-lien__info">{s["fourchette"][0].upper() + s["fourchette"][1:]}</span>'
        f'<span class="soin-lien__plus">{s["nom"]} près {v["de"]} →</span></a>'
        for k, s in enumerate(SOINS))
    intro = f'''<section class="sec intro" aria-labelledby="t-intro"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">{"Quartier d’Aix" if v["type"] == "quartier" else "Pays d’Aix"}</p><h2 id="t-intro">Les habitantes {v["de"]}<br> au N°18</h2></div>
  <div class="c7 s6 pile pile--l lecture">
    <p>{v["texte"]}</p>
    <p>Au N°18, Chloé propose quatre soins de confort et de bien-être, non médicaux : le drainage lymphatique, la madérothérapie, les massages et un accompagnement après une opération. L’institut est à environ {v["dist"]} km {v["de"]}. Chaque rendez-vous est confirmé par Chloé elle-même.</p>
  </div>
</div></section>'''
    soins_sec = f'''<section class="sec sec--teinte" aria-labelledby="t-soins"><div class="wrap">
  <div class="entete"><p class="sur">La carte</p><h2 id="t-soins">Quatre soins près {v["de"]}</h2></div>
  <div class="soins-liens">{cartes}</div>
</div></section>'''
    venir = f'''<section class="sec" aria-labelledby="t-venir"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">Venir au N°18</p><h2 id="t-venir">Le trajet depuis {v["nom"]}</h2></div>
  <div class="c7 s6 pile pile--l lecture">
    <p>{v["nom"]} est {v["dir"]} de l’institut, à environ {v["dist"]} km à vol d’oiseau. {v["acces"]}</p>
    <p><strong>Adresse :</strong> {ADRESSE}. Les soins se font uniquement sur rendez-vous, confirmé par Chloé.</p>
    <div class="actions"><a class="btn btn--ligne" href="{ITINERAIRE}" target="_blank" rel="noopener">Ouvrir l’itinéraire</a><a class="lien" href="tel:{TEL_INT}">Appeler le {TEL}</a></div>
  </div>
</div></section>'''
    vois = [(f"Soins près {w['de']}", page_ville(w)) for w in voisines(v)] + [("Toutes les communes", HUB)]
    soins_aix = [(f"{s['nom']} à Aix-en-Provence", s["page"]) for s in SOINS]
    lire = [(a["titre_carte"], f"blog/{a['slug']}.html") for a in ARTICLES[:3]]
    maillage = f'''<section class="sec sec--teinte maillage" aria-labelledby="t-maillage"><div class="wrap">
  <div class="entete"><p class="sur">Près de chez vous</p><h2 id="t-maillage">À découvrir aussi</h2></div>
  <div class="maillage__grille">
    {liens_html("Les communes voisines", vois)}
    {liens_html("Les soins à Aix-en-Provence", soins_aix)}
    {liens_html("Sur le blog", lire)}
  </div>
</div></section>'''
    qr = [
        (f"Le N°18 est-il loin {v['de']} ?", f"L’institut est à environ {v['dist']} km {v['de']} à vol d’oiseau, au {ADRESSE}. Pensez à ajouter le trajet à la durée de votre soin en choisissant votre créneau."),
        (f"Quel soin choisir quand on vient {v['de']} ?", "Pour un premier rendez-vous, un massage relaxant ou un drainage des jambes sont de bons points de départ. Si vous faites le trajet pour un soin long, le drainage du corps ou la madérothérapie sur deux zones permettent de tout regrouper en une visite. Chloé vous conseille au téléphone."),
        ("Les soins du N°18 sont-ils médicaux ?", "Non. Ce sont des massages et des modelages de confort et de bien-être. Ils ne remplacent ni un avis médical ni une séance prescrite par un professionnel de santé."),
    ]
    corps = "\n\n".join([tete, intro, soins_sec, venir, maillage, qr_html("t-q", qr),
                         appel_html(R, f"Prendre rendez-vous depuis {v['nom']}", "Choisissez votre soin et donnez vos disponibilités. Chloé vous confirme le créneau.")])
    ld = [{"@type": "WebPage", "name": h1, "url": BASE + "/" + path, "about": {"@id": ID_N18},
           "spatialCoverage": {"@type": "City", "name": v["nom"]}},
          ld_fil([("Accueil", "index.html"), ("Autour d’Aix", HUB), (v["nom"], path)]), ld_faq(qr)]
    return path, document(path, R, titre, desc, ld, corps, image="images/visuels/header-chloe.jpg")

# ------------------------------------------------------------------ 3. hub
def gen_hub():
    path = HUB
    R = ""
    titre = "Soins autour d’Aix-en-Provence : 16 communes | N°18"
    desc = f"Venelles, Le Tholonet, Gardanne, Puyricard, Pertuis… Massages, drainage et madérothérapie au N°18 à Aix-en-Provence. Rendez-vous au {TEL}."
    tete = tete_centre(fil_html(R, [("Accueil", "index.html"), ("Autour d’Aix", None)]),
                       "Le N°18 et ses alentours", "Aix et alentours",
                       "Seize communes et quartiers<br> à quelques kilomètres de l’institut", "tete-centre--long")
    blocs = []
    for v in sorted(VILLES, key=lambda x: x["dist"]):
        liens = "".join(f'<li><a href="{page_soin_ville(s, v)}">{s["nom"]}</a></li>' for s in SOINS)
        blocs.append(f'<div class="commune"><h3><a href="{page_ville(v)}">{v["nom"]}</a></h3>'
                     f'<p class="commune__info">{v["dist"]} km · {v["dir"].replace("à l’", "").replace("au ", "")}{" · quartier d’Aix" if v["type"] == "quartier" else ""}</p>'
                     f'<ul>{liens}</ul></div>')
    intro = f'''<section class="sec intro" aria-labelledby="t-intro"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">Pays d’Aix</p><h2 id="t-intro">Un institut,<br> seize communes</h2></div>
  <div class="c7 s6 pile pile--l lecture">
    <p>Le N°18 vous reçoit à Aix-en-Provence, au {ADRESSE}. Beaucoup de clientes viennent des communes et quartiers voisins : Venelles, Le Tholonet, Puyricard, Les Milles, Gardanne, Bouc-Bel-Air, Éguilles, et jusqu’à Pertuis ou Vitrolles.</p>
    <p>Choisissez votre commune pour trouver la distance, les soins disponibles et les conseils pour organiser votre venue. Les distances sont calculées à vol d’oiseau depuis l’institut.</p>
  </div>
</div></section>'''
    liste = f'''<section class="sec sec--teinte" aria-labelledby="t-communes"><div class="wrap">
  <div class="entete"><p class="sur">Choisir sa commune</p><h2 id="t-communes">Les communes autour d’Aix</h2></div>
  <div class="communes">{"".join(blocs)}</div>
</div></section>'''
    soins = [(f"{s['nom']} à Aix-en-Provence", s["page"]) for s in SOINS]
    maillage = f'''<section class="sec maillage" aria-labelledby="t-maillage"><div class="wrap">
  <div class="entete"><p class="sur">À Aix-en-Provence</p><h2 id="t-maillage">Les soins du N°18</h2></div>
  <div class="maillage__grille">
    {liens_html("Les soins", soins)}
    {liens_html("Préparer sa venue", [("Tarifs 2026", "tarifs.html"), ("Contact et accès", "contact.html"), ("Qui est Chloé ?", "chloe.html")])}
    {liens_html("Sur le blog", [(a["titre_carte"], f"blog/{a['slug']}.html") for a in ARTICLES[:3]])}
  </div>
</div></section>'''
    corps = "\n\n".join([tete, intro, liste, maillage, appel_html(R, "Organiser votre venue", "Donnez vos disponibilités en tenant compte du trajet. Chloé vous confirme le créneau.")])
    ld = [{"@type": "CollectionPage", "name": "Soins autour d’Aix-en-Provence", "url": BASE + "/" + path, "about": {"@id": ID_N18},
           "hasPart": [{"@type": "WebPage", "name": f"Institut de soins près {v['de']}", "url": BASE + "/" + page_ville(v)} for v in VILLES]},
          ld_fil([("Accueil", "index.html"), ("Autour d’Aix", path)])]
    return path, document(path, R, titre, desc, ld, corps)

# ------------------------------------------------------------------ 4. blog
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
def date_h(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{'1er' if d == 1 else d} {MOIS[m - 1]} {y}"

def carte_blog(a, R):
    return (f'        <a class="billet" href="{R}blog/{a["slug"]}.html">\n'
            f'          <span class="billet__img"><img src="{R}{a["image"]}" alt="{esc(a["image_alt"])}" loading="lazy" width="{a["image_w"]}" height="{a["image_h"]}"></span>\n'
            f'          <span class="billet__meta"><span class="billet__tag">{a["tag"]}</span> <time datetime="{a["date"]}">{date_h(a["date"])}</time></span>\n'
            f'          <span class="billet__titre">{a["titre_carte"]}</span>\n'
            f'          <span class="billet__chapo">{esc(texte(a["chapo"])[:150].rsplit(" ", 1)[0])}…</span>\n'
            f'          <span class="billet__lire">Lire l’article →</span>\n'
            f'        </a>')

def gen_blog_index():
    path = "blog/index.html"
    R = "../"
    titre = "Blog bien-être à Aix-en-Provence | N°18 Maison de soins"
    desc = "Conseils de Chloé sur le drainage lymphatique, la madérothérapie, les massages et le confort après une opération, au N°18 à Aix-en-Provence."
    tete = tete_centre(fil_html(R, [("Accueil", "index.html"), ("Blog", None)]), "Le journal du N°18", "Blog",
                       "Conseils bien-être<br> par Chloé, à Aix-en-Provence", "")
    cartes = "\n".join(carte_blog(a, R) for a in sorted(ARTICLES, key=lambda a: a["date"], reverse=True))
    liste = f'''<section class="sec" aria-labelledby="t-articles"><div class="wrap">
  <div class="entete"><p class="sur">Les articles</p><h2 id="t-articles">À lire avant votre soin</h2></div>
  <div class="billets">
        <!-- BLOG:AUTO-START -->
{cartes}
        <!-- BLOG:AUTO-END -->
  </div>
</div></section>'''
    soins = [(f"{s['nom']} à Aix-en-Provence", R + s["page"]) for s in SOINS]
    maillage = f'''<section class="sec sec--teinte maillage" aria-labelledby="t-maillage"><div class="wrap">
  <div class="entete"><p class="sur">Les soins</p><h2 id="t-maillage">Passer de la lecture au soin</h2></div>
  <div class="maillage__grille">
    {liens_html("Les soins du N°18", soins)}
    {liens_html("Autour d’Aix", [(f"Soins près {VILLE[k]['de']}", R + page_ville(VILLE[k])) for k in VILLES_PIED[:4]] + [("Toutes les communes", R + HUB)])}
    {liens_html("Préparer sa venue", [("Tarifs 2026", R + "tarifs.html"), ("Contact et accès", R + "contact.html"), ("Qui est Chloé ?", R + "chloe.html")])}
  </div>
</div></section>'''
    corps = "\n\n".join([tete, liste, maillage, appel_html(R, "Envie de passer à la pratique ?", "Choisissez votre soin et donnez vos disponibilités. Chloé vous confirme le créneau.")])
    ld = [{"@type": "Blog", "name": "Le journal du N°18", "url": BASE + "/blog/index.html", "publisher": {"@id": ID_N18},
           "blogPost": [{"@type": "BlogPosting", "headline": a["titre"], "url": f"{BASE}/blog/{a['slug']}.html", "datePublished": a["date"]} for a in ARTICLES]},
          ld_fil([("Accueil", "index.html"), ("Blog", "blog/index.html")])]
    return path, document(path, R, titre, desc, ld, corps, cur="blog")

def corps_article(a, R):
    s = SOIN[a["soin"]]
    villes = "".join(f'<li><a href="{R}{page_soin_ville(s, VILLE[k])}">{s["nom"]} près {VILLE[k]["de"]}</a></li>' for k in VILLES_PIED)
    autres = [b for b in ARTICLES if b is not a][:3]
    autres_html = "".join(f'<li><a href="{R}blog/{b["slug"]}.html">{b["titre_carte"]}</a></li>' for b in autres)
    return f'''<section class="tete-article" style="--fond:url(../images/visuels/header-chloe.jpg)"><div class="wrap">
  {fil_html(R, [("Accueil", "index.html"), ("Blog", "blog/index.html"), (a["titre_carte"], None)])}
  <p class="tete-article__meta"><span class="billet__tag">{a["tag"]}</span> <time datetime="{a["date"]}">{date_h(a["date"])}</time> · Par Chloé</p>
  <h1>{a["titre"]}</h1>
</div></section>

<article class="sec article"><div class="wrap article__in">
  <div class="article__corps">
    <p class="article__chapo">{a["chapo"]}</p>
    <figure class="article__img"><img src="{R}{a["image"]}" alt="{esc(a["image_alt"])}" width="{a["image_w"]}" height="{a["image_h"]}" fetchpriority="high"></figure>
{a["corps"]}
    <aside class="encart" aria-label="Réserver">
      <p class="encart__sur">Au N°18, à Aix-en-Provence</p>
      <p class="encart__titre">{s["nom"]} avec Chloé</p>
      <p>{s["fourchette"][0].upper() + s["fourchette"][1:]}. Sur rendez-vous, confirmé par Chloé.</p>
      <div class="actions"><a class="btn btn--noir" href="{R}contact.html?soin={s["soin_param"]}#demande">Demander un rendez-vous</a><a class="lien" href="{R}{s["page"]}">Découvrir le soin</a></div>
    </aside>
  </div>
  <aside class="article__cote">
    <div class="maillage__bloc"><h3>Près de chez vous</h3><ul class="maillage__liste">{villes}<li><a href="{R}{HUB}">Toutes les communes</a></li></ul></div>
    <div class="maillage__bloc"><h3>À lire aussi</h3><ul class="maillage__liste">{autres_html}<li><a href="{R}blog/index.html">Tous les articles</a></li></ul></div>
  </aside>
</div></article>

{appel_html(R, "Une question avant de réserver ?", "Chloé vous répond directement et vous aide à choisir le bon soin.", s["soin_param"])}'''

def gen_article(a):
    path = f"blog/{a['slug']}.html"
    R = "../"
    titre = a["titre"] if len(a["titre"]) <= 58 else a["titre_carte"]
    titre = f"{titre} | N°18" if len(titre) <= 59 else titre
    carte = {"title": a["titre_carte"], "teaser": texte(a["chapo"])[:150], "tag": a["tag"], "date": a["date"],
             "image": a["image"], "imageAlt": a["image_alt"], "imageW": a["image_w"], "imageH": a["image_h"]}
    extra = "<!-- CARD " + json.dumps(carte, ensure_ascii=False) + " -->\n"
    ld = [{"@type": "BlogPosting", "headline": a["titre"], "description": a["description"], "image": BASE + "/" + a["image"],
           "datePublished": a["date"], "dateModified": a["date"], "inLanguage": "fr-FR",
           "author": {"@type": "Person", "name": "Chloé"}, "publisher": {"@id": ID_N18},
           "mainEntityOfPage": BASE + "/" + path},
          ld_fil([("Accueil", "index.html"), ("Blog", "blog/index.html"), (a["titre_carte"], path)])]
    return path, document(path, R, titre, a["description"], ld, corps_article(a, R), cur="blog",
                          image=a["image"], type_og="article", extra_head=extra)

def gen_modele():
    a = dict(slug="[slug-de-l-article]", titre="[Titre de l’article, avec le mot-clé principal]", titre_carte="[Titre court pour la carte]",
             description="[Description de 140 à 160 caractères avec le mot-clé, un bénéfice concret et le 06 62 20 92 54.]",
             tag="[Catégorie]", date="2026-01-01", image="images/visuels/soin-drainage.jpg", image_alt="[Description précise de l’image]",
             image_w=1086, image_h=1448, soin="drainage", chapo="[Chapô : 2 phrases qui disent ce que la lectrice va apprendre.]",
             corps="\n<h2>[Premier intertitre]</h2>\n<p>[Paragraphe.]</p>\n<h2>[Deuxième intertitre]</h2>\n<ul><li>[Point]</li></ul>\n")
    path, doc = gen_article(a)
    note = '''<!--
  MODÈLE D’ARTICLE N°18 (non publié, noindex).
  Pour publier un article :
   1. Ajouter l’article dans tools/blog_articles.py (copier un article existant) : slug, titre, description, tag, date, image, chapo, corps.
   2. Règle de rédaction : soins de confort, jamais de promesse médicale. Faire valider par Chloé.
   3. Lancer : python3 tools/build_seo.py   (génère la page, la carte sur blog/index.html, le sitemap).
   4. Ou, pour une page écrite à la main : copier ce fichier en blog/<slug>.html, remplir les [ ], passer robots en index,follow, puis : node tools/build-blog.mjs
   5. Vérifier la page sur http://localhost:8018/blog/<slug>.html
   6. Dans Google Search Console : inspecter l’URL et demander l’indexation.
-->
'''
    doc = doc.replace("<!-- CARD ", note + "<!-- MODELE-CARD ").replace('<meta name="theme-color"', '<meta name="robots" content="noindex, follow">\n<meta name="theme-color"', 1)
    return "blog/_modele-article.html", doc

# ------------------------------------------------------------------ 5. pages existantes
EXISTANTES = {
    "index.html": dict(cur="accueil", fil=None),
    "drainage-lymphatique.html": dict(cur="drainage-lymphatique", fil="Drainage lymphatique", soin="drainage"),
    "maderotherapie.html": dict(cur="maderotherapie", fil="Madérothérapie", soin="madero"),
    "massages.html": dict(cur="massages", fil="Massages", soin="massage"),
    "soin-post-operatoire.html": dict(cur="soin-post-operatoire", fil="Soin post-opératoire", soin="postop"),
    "tarifs.html": dict(cur="tarifs", fil="Tarifs"),
    "chloe.html": dict(cur="chloe", fil="Chloé"),
    "contact.html": dict(cur="", fil="Contact"),
}

def remplace_marqueurs(src, nom, bloc, avant):
    re_m = re.compile(rf"<!-- {nom}:AUTO-START -->.*?<!-- {nom}:AUTO-END -->\n?", re.S)
    bloc = f"<!-- {nom}:AUTO-START -->\n{bloc}\n<!-- {nom}:AUTO-END -->\n"
    if re_m.search(src):
        return re_m.sub(lambda m: bloc, src)
    i = src.find(avant)
    if i < 0:
        raise SystemExit(f"point d'insertion introuvable : {avant[:40]}")
    return src[:i] + bloc + src[i:]

def faq_depuis_page(src):
    return [(q, r) for q, r in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", src, re.S)]

def maj_existante(fichier, info):
    p = os.path.join(ROOT, fichier)
    src = open(p, encoding="utf-8").read()
    # menu + pied
    src = re.sub(r'<header class="top">.*?</header>', lambda m: header("", info["cur"]), src, count=1, flags=re.S)
    src = re.sub(r'<footer class="pied">.*?</footer>', lambda m: footer(""), src, count=1, flags=re.S)
    src = re.sub(r'<section class="sec appel sombre">.*?</section>', "", src, flags=re.S)
    # anciens JSON-LD manuels (accueil) remplacés par le bloc automatique
    src = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*</script>\n?', "", src, flags=re.S) if "SEO:AUTO-START" not in src else src
    titre = texte(re.search(r"<title>(.*?)</title>", src, re.S).group(1))
    desc = re.search(r'<meta name="description" content="([^"]*)"', src).group(1)
    faq = faq_depuis_page(src)
    ld = []
    if fichier == "index.html":
        ld = [ld_entreprise(), {"@type": "WebSite", "@id": BASE + "/#site", "name": "N°18 – Maison de soins", "url": BASE + "/", "inLanguage": "fr-FR", "publisher": {"@id": ID_N18}}]
    else:
        ld.append(ld_fil([("Accueil", "index.html"), (info["fil"], fichier)]))
        if info.get("soin"):
            ld.append(ld_service(SOIN[info["soin"]], fichier, "Aix-en-Provence"))
        if fichier == "contact.html":
            ld.append({"@type": "ContactPage", "name": "Contact et rendez-vous", "url": BASE + "/contact.html", "about": {"@id": ID_N18}})
        if fichier == "chloe.html":
            ld.append({"@type": "AboutPage", "name": "Chloé, votre praticienne", "url": BASE + "/chloe.html", "about": {"@id": ID_N18}})
    if faq:
        ld.append(ld_faq(faq))
    bloc = seo_bloc(fichier, titre, html.unescape(desc), ld).replace("<!-- SEO:AUTO-START -->\n", "").replace("\n<!-- SEO:AUTO-END -->", "")
    src = remplace_marqueurs(src, "SEO", bloc, "</head>")
    # maillage soin -> villes
    if info.get("soin"):
        s = SOIN[info["soin"]]
        art = next(a for a in ARTICLES if a["slug"] == s["blog"])
        liens = "".join(f'<li><a href="{page_soin_ville(s, v)}">{v["nom"]}</a></li>' for v in sorted(VILLES, key=lambda x: x["dist"]))
        bloc = f'''<section class="sec sec--teinte villes-soin" aria-labelledby="t-villes"><div class="wrap g12">
  <div class="c4 pile"><p class="sur">Autour d’Aix</p><h2 id="t-villes">{s["nom"]} près de chez vous</h2><p class="chapo">Le N°18 reçoit aussi les habitantes des communes voisines d’Aix-en-Provence.</p><div class="actions"><a class="lien" href="{HUB}">Toutes les communes</a><a class="lien" href="blog/{art["slug"]}.html">{art["titre_carte"]}</a></div></div>
  <div class="c7 s6"><ul class="villes-liste">{liens}</ul></div>
</div></section>'''
        src = remplace_marqueurs(src, "VILLES", bloc, '</main>')
    if fichier == "index.html":
        liens = "".join(f'<li><a href="{page_ville(v)}">{v["nom"]}</a></li>' for v in sorted(VILLES, key=lambda x: x["dist"]))
        cartes = "\n".join(carte_blog(a, "") for a in ARTICLES[:3])
        bloc = f'''<section class="sec sec--teinte blog-accueil" aria-labelledby="t-blog"><div class="wrap">
  <div class="entete"><p class="sur">Le journal</p><h2 id="t-blog">Les conseils de Chloé</h2></div>
  <div class="billets">
{cartes}
  </div>
  <div class="actions"><a class="lien" href="blog/index.html">Tous les articles</a></div>
</div></section>'''
        src = remplace_marqueurs(src, "ZONE", bloc, '<section class="sec faq"')
    open(p, "w", encoding="utf-8").write(src)

# ------------------------------------------------------------------ 6. fichiers techniques
def gen_sitemap(pages):
    def u(path, prio, freq="monthly"):
        loc = BASE + "/" + (path if path != "index.html" else "")
        return f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{AUJ}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
    lignes = [u("index.html", "1.0", "weekly")]
    lignes += [u(s["page"], "0.9") for s in SOINS]
    lignes += [u("tarifs.html", "0.8"), u(HUB, "0.8"), u("contact.html", "0.7"), u("chloe.html", "0.6"), u("blog/index.html", "0.6", "weekly")]
    lignes += [u(page_ville(v), "0.7") for v in VILLES]
    lignes += [u(page_soin_ville(s, v), "0.6") for s in SOINS for v in VILLES]
    blog = "\n".join(f"  <url>\n    <loc>{BASE}/blog/{a['slug']}.html</loc>\n    <lastmod>{a['date']}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>" for a in ARTICLES)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(lignes) + "\n  <!-- BLOG:AUTO-START -->\n" + blog + "\n  <!-- BLOG:AUTO-END -->\n</urlset>\n")

ROBOTS = f"""User-agent: *
Allow: /
Disallow: /blog/_modele-article.html
Disallow: /tools/
Disallow: /gabarit-ville.html
Disallow: /index.avant-ibiza.html
Disallow: /index.avant-sections.html

Sitemap: {BASE}/sitemap.xml
"""

def gen_llms():
    soins = "\n".join(f"- [{s['nom']} à Aix-en-Provence]({BASE}/{s['page']}) : {s['fourchette']}." for s in SOINS)
    villes = ", ".join(v["nom"] for v in VILLES)
    blog = "\n".join(f"- [{a['titre']}]({BASE}/blog/{a['slug']}.html)" for a in ARTICLES)
    return f"""# N°18 – Maison de soins (Aix-en-Provence)

> Institut de soins de confort et de bien-être, non médicaux, à Aix-en-Provence : drainage lymphatique, madérothérapie, massages et accompagnement de confort après une opération. Soins réalisés par Chloé, sur rendez-vous.

- Adresse : {ADRESSE}
- Téléphone : {TEL}
- Réservation : par téléphone ou via {BASE}/contact.html ; chaque créneau est confirmé par Chloé.
- Instagram : https://www.instagram.com/n18_maisondesoins/

## Soins et tarifs 2026
{soins}
- [Tous les tarifs]({BASE}/tarifs.html)

## Communes voisines desservies
{villes}. Page récapitulative : {BASE}/{HUB}

## Blog
{blog}
"""

# ------------------------------------------------------------------ 7. contrôles
def controles():
    pages = sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html")))
    pages = [p for p in pages if "index.avant" not in p and "gabarit-ville" not in p]
    casses, nb = [], 0
    for p in pages:
        src = open(p, encoding="utf-8").read()
        rel = os.path.relpath(p, ROOT)
        if "_modele" not in rel:
            h1 = len(re.findall(r"<h1[ >]", src))
            if h1 != 1:
                ALERTES.append(f"{h1} H1 : {rel}")
            if 'rel="canonical"' not in src:
                ALERTES.append(f"pas de canonical : {rel}")
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S):
            try:
                json.loads(blob)
            except Exception as e:
                ALERTES.append(f"JSON-LD invalide : {rel} : {e}")
        for href in re.findall(r'(?:href|src)="([^"#?:]+)(?:[#?][^"]*)?"', src):
            if href.startswith(("http", "mailto", "tel", "//")) or not href:
                continue
            cible = os.path.normpath(os.path.join(os.path.dirname(p), href))
            nb += 1
            if not os.path.exists(cible):
                casses.append(f"{rel} -> {href}")
    titres = {}
    for p in pages:
        if "_modele" in p:
            continue
        t = re.search(r"<title>(.*?)</title>", open(p, encoding="utf-8").read(), re.S).group(1)
        titres.setdefault(t, []).append(os.path.relpath(p, ROOT))
    for t, ps in titres.items():
        if len(ps) > 1:
            ALERTES.append(f"titre en double : {t} : {ps}")
    return pages, nb, casses

# ------------------------------------------------------------------ main
def ecrire(path, contenu):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(contenu)

def main():
    gen = []
    for i, v in enumerate(VILLES):
        for j, s in enumerate(SOINS):
            gen.append(gen_soin_ville(s, v, i + j))
        gen.append(gen_ville(v))
    gen.append(gen_hub())
    gen.append(gen_blog_index())
    for a in ARTICLES:
        gen.append(gen_article(a))
    gen.append(gen_modele())
    for path, doc in gen:
        ecrire(path, doc)
    for f, info in EXISTANTES.items():
        maj_existante(f, info)
    ecrire("sitemap.xml", gen_sitemap(gen))
    ecrire("robots.txt", ROBOTS)
    ecrire("llms.txt", gen_llms())
    pages, nb, casses = controles()
    print(f"✅ {len(gen)} pages générées, {len(EXISTANTES)} pages mises à jour, {len(pages)} pages contrôlées, {nb} liens internes vérifiés.")
    if casses:
        print(f"✗ {len(casses)} liens cassés :")
        for c in sorted(set(casses))[:40]:
            print("   ", c)
    if ALERTES:
        print(f"⚠ {len(ALERTES)} alertes :")
        for a in ALERTES[:60]:
            print("   ", a)

if __name__ == "__main__":
    main()

# N°18 – Site vitrine : à compléter avant mise en ligne

## Photos du shooting (dossier `images/`)
Chaque cadre en arche affiche pour l'instant une affiche N°18. Déposer la photo avec exactement ce nom : elle passe par-dessus automatiquement.
accueil-ouverture.jpg, chloe-portrait.jpg, jessica-portrait.jpg, institut-accueil.jpg, drainage-geste.jpg, accueil-chloe.jpg,
maderotherapie-geste.jpg, massage-relaxant.jpg, massage-cranien.jpg, institut-cabine.jpg, institut-detail.jpg, institut-exterieur.jpg
Format conseillé : vertical 4:5. Le cadrage se règle par cadre avec `--pos` dans le style de la figure.

## Habillage
- `images/visuels/` : visuels du kit (félin, soie, rosettes, onde, papier, Ibiza).
- `images/affiches/` : les 30 affiches N°18 (créations originales).
- `images/motifs/` : léopards et rosettes en tuiles pour les fonds.

## Formulaire
`js/site.js`, variable `FORM_ENDPOINT` : vide. Le formulaire n'annonce aucun envoi et renvoie vers l'appel. Renseigner une adresse de réception pour l'activer ; le succès ne s'affiche que si le serveur répond OK.

## Informations à obtenir de Chloé
- E-mail, WhatsApp, Instagram, horaires
- Parcours et formations confirmées (section masquée dans chloe.html, attribut `hidden` à retirer)
- Validation du déroulement du drainage, du texte madérothérapie (outils) et de toute la page post-opératoire
- Accès : étage, interphone, stationnement
- Mentions légales et politique de confidentialité, à lier dans le pied de page

## SEO local (pages villes, cocon, blog)
Tout est généré par `python3 tools/build_seo.py` (à relancer après chaque modification de `tools/seo_data.py` ou `tools/blog_articles.py`).
- **NOM DE DOMAINE À CONFIRMER** : `BASE` dans `tools/seo_data.py` vaut pour l'instant `https://www.n18-maisondesoins.fr` (provisoire). Le remplacer, relancer le script : canonical, Open Graph, JSON-LD, sitemap.xml, robots.txt et llms.txt se mettent à jour.
- Pages générées : hub `aix-en-provence-et-alentours.html`, 16 pages `institut-soins-<ville>.html`, 64 pages `<soin>-<ville>.html`, blog (`blog/index.html` + 4 articles + `blog/_modele-article.html`).
- Distances calculées à vol d'oiseau depuis l'institut. Aucun temps de trajet, ligne de bus ou parking n'a été inventé : à ajouter quand Chloé les confirme (champ `acces` de chaque ville).
- Textes des articles et des pages villes : À VALIDER PAR CHLOÉ (soins de confort, aucune promesse médicale).
- Blog : nouveaux sujets en attente dans `tools/blog-calendar.json`. Article écrit à la main : copier `blog/_modele-article.html`, puis `node tools/build-blog.mjs`.
- Après la mise en ligne : Google Search Console (soumettre sitemap.xml), fiche Google Business Profile (même nom, adresse, téléphone que le site), récupérer de vrais avis Google, annuaires locaux.
- `gabarit-ville.html` n'est plus utile (remplacé par les pages générées) : peut être supprimé.

## Pages soins (drainage, madérothérapie, massages, post-op)
- Chaque page a 3 emplacements dans « Le soin, en vrai » : 1 vidéo (videos/<soin>.mp4, 10 à 20 s, sans son) et 2 photos (images/<soin>-geste.jpg, images/<soin>-detail.jpg). La description du plan à tourner est écrite dans chaque cadre.
- Le fond de l'en-tête est un visuel d'ambiance provisoire : à remplacer par une photo du soin en action (paysage, sujet à droite).
- Avis : 3 emplacements par page pour de vrais avis Google sur ce soin. Ne pas inventer d'avis.
- À valider par Chloé : « Ce soin n'est pas adapté si… », le déroulé de la méthode (étapes), et les réponses de la FAQ.

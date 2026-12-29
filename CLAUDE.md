# Le Mag Maliboo

Site statique du magazine de l'agence Maliboo, publié par GitHub Pages sur https://www.referencement-maliboo.com (branche `main`, dossier `docs/`).

## Organisation

- `mag/articles/*.json` : un fichier par article. C'est la seule chose à ajouter pour publier.
- `mag/mag_b.py` : le générateur (avec `mag/build.py`, `mag/piste_b.py`), `mag/ui.css` et `mag/ui.js` : le design « kiosque » (décembre 2026).
- `mag/js/` : les scènes 3D déjà construites (sources dans `mag/sources-3d/`) ; `mag/objets/` : les objets 3D photographiés et leurs couleurs. Ne rien y toucher pour publier un article.
- Chaque article reçoit tout seul un objet et une couleur, d'après les mots de son adresse puis sa rubrique, sans répéter ceux des 5 derniers numéros. Pour les imposer : champ `"objet"` (nom d'un fichier de `mag/objets/`, sans `.webp`) dans le JSON.
- `docs/` : le site construit. Ne jamais le modifier à la main, il est entièrement réécrit à chaque construction.

Construire le site : `cd mag && python3 mag_b.py prod` (réécrit `docs/`). Aperçu local : `python3 mag_b.py` (écrit `mag/apercu-b/`, ignoré par git).

## Publier un article (lundi et jeudi)

1. Lire les titres et rubriques des articles existants dans `mag/articles/` pour ne pas répéter un sujet.
2. Choisir un sujet utile à un artisan, un commerçant, une profession libérale ou une PME : référencement Google, fiche Google et Google Maps, avis clients, visibilité dans les IA (GEO), Google Ads. Alterner les rubriques. Un article par mois au moins porte sur les avis clients.
   Priorité demandée par Laurent (décembre 2026) : parler davantage de SEO, de GEO et de SEA. En dehors de l'article mensuel sur les avis, la plupart des articles portent sur l'un de ces trois sujets, à tour de rôle :
   - SEO : référencement naturel du site internet (pages, contenus, titres, vitesse, Search Console, liens). Rubrique `google`.
   - GEO : visibilité dans les réponses des IA (ChatGPT, Gemini, Aperçus IA de Google). Rubrique `ia`.
   - SEA : publicité sur Google (Google Ads, annonces locales, budget, mots clés). Rubrique `pub`.
   La fiche Google et Google Maps, ainsi que les coulisses, passent au second plan : un article de temps en temps.
3. Vérifier par une recherche web tout fait daté ou susceptible d'avoir changé (règles de Google, fonctionnalités, lois). Ne rien affirmer qui n'ait été vérifié.
4. Créer `mag/articles/AAAA-MM-JJ-slug.json` en copiant la structure d'un article existant : `slug`, `date` (date du jour, AAAA-MM-JJ), `rubrique` (`ia`, `avis`, `google`, `pub` ou `coulisses`), `titre`, `titre_seo`, `description`, `chapeau`, `corps` (blocs `p`, `h2`, `liste`), `conseil` (`titre`, `texte`, `etapes` : 3 ou 4 étapes concrètes), `mot` (`terme`, `definition`), `enbref` (3 points), `annonce` (`titre`, `texte`, `lien` vers une page de https://www.maliboo-referencement.fr/, `bouton`).
5. Construire, vérifier que la nouvelle page existe dans `docs/` et que la une l'affiche, puis valider et pousser sur `main` avec un message de commit court en français.
6. Donner à Laurent le lien de l'article : `https://www.referencement-maliboo.com/<slug>/`.

## Photos (souhait de Laurent : « de temps en temps »)

- Environ un article sur deux, seulement quand une photo aide vraiment (une vitrine, un comptoir, un écran de téléphone). Pas d'obligation.
- Uniquement des photos sous licence libre (CC0, domaine public, CC BY, CC BY-SA, Unsplash, Pexels), trouvées par exemple avec l'API Openverse (`https://api.openverse.org/v1/images/?q=...&license=cc0,pdm,by,by-sa`). Noter l'auteur, la licence et la page source.
- Aucun visage reconnaissable, aucune marque ou enseigne lisible, rien de daté (Covid, etc.). Photo regardée avant publication.
- Fichier : `mag/photos/<slug>/<nom>.jpg`, 960 à 1200 px de large, moins de 250 Ko. Le générateur le copie à côté de la page de l'article.
- La photo s'affiche dans un cadre blanc légèrement incliné, sous le chapeau de l'article, avec légende et crédit dans le cadre ; la couverture garde son objet 3D. Laurent ne veut pas de photo nue posée entre deux paragraphes : ne pas mettre de bloc photo dans `corps`.
- Champ à placer au premier niveau de l'article (à côté de `chapeau`) : `"photo": {"photo": "nom.jpg", "alt": "description précise", "legende": "une phrase", "credit": "Auteur, Banque", "source": "url de la page source", "licence": "CC BY-SA 4.0", "licence_url": "url de la licence"}`. `licence` et `licence_url` peuvent être omis pour une photo sans licence à citer (Unsplash, Pexels, CC0).
- Format paysage de préférence (4:3 ou 3:2).
- Crédits en texte simple, jamais de lien externe (choix de Laurent). Le générateur affiche l'adresse de la licence en clair, ce que demandent les licences CC BY et CC BY-SA. Préférer les photos CC0 ou domaine public quand c'est possible.

## Règles de rédaction

- Français, vouvoiement, phrases courtes, ton concret. Au moins 1000 mots pour le texte principal (chapeau et corps), jamais moins (demande de Laurent, décembre 2026). Guillemets français « », espaces avant : ; ? ! (le générateur pose les espaces insécables).
- Titre : une accroche courte puis un complément, séparés par « ? » ou « : » (l'accroche s'affiche en très gros sur la couverture, idéalement moins de 45 caractères).
- Chaque article contient un conseil applicable tout de suite.
- Aucun nom de client de Maliboo sans l'accord de Laurent. Aucune promesse chiffrée de résultat. Jamais de garantie sur les réponses des IA.
- Toujours un lien vers maliboo-referencement.fr dans le bloc `annonce`.
- Ne jamais écrire que les articles sont rédigés ou assistés par une IA. Signature : « la rédaction Maliboo ».
- Pas de nom de famille pour Laurent sur le site.
- Les exemples (villes, métiers, noms d'entreprise) sont inventés et vraisemblables ; les villes sont de préférence en France.

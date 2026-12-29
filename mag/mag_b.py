# -*- coding: utf-8 -*-
"""Le Mag Maliboo, le kiosque (design de décembre 2026).
   Chaque article reçoit tout seul sa couleur et son objet (voir REGLES) ; on peut les imposer dans son JSON avec "objet" et "couleur".
   python3 mag_b.py           -> apercu-b/ (aperçu : liens en index.html, CSS et JS dans chaque page)
   python3 mag_b.py prod      -> dist/     (site réel : www.referencement-maliboo.com)
   Un article = un fichier JSON dans articles/. Rien d'autre à modifier pour publier."""
import datetime, glob, json, os, re, shutil, sys
import build as B
import piste_b as P

ICI = os.path.dirname(os.path.abspath(__file__))
PROD = len(sys.argv) > 1 and sys.argv[1] == "prod"
# site réel : dossier docs/ à la racine du dépôt (publié par GitHub Pages) ; aperçu : mag/apercu-b/
OUT = os.path.join(os.path.dirname(ICI), "docs") if PROD else os.path.join(ICI, "apercu-b")
DOM, HOTE, AGENCE, TEL = B.DOM, B.HOTE, B.AGENCE, B.TEL
T, e, typo, RUB = B.T, B.e, B.typo, B.RUB
BD_EN_LIGNE = True
BD = "https://referencement-maliboo.fr/"

AVIS = B.AVIS + [("Ted", "Webcamo.com", "Nous avons confié le référencement de nos sites à la société Maliboo qui, grâce à leur discours professionnel, clair et précis, nous a permis d'avoir un prestataire à la hauteur de nos exigences. Webcamo est le leader de la rencontre par webcam en France, nous ne pouvions choisir une entreprise au hasard. Notre domaine d'activité est un des plus concurrentiels sur Internet et nous observons en permanence l'évolution du positionnement de nos sites même sur les mots clés les plus difficiles à placer. Si vous recherchez un prestataire de référencement vraiment efficace, c'est sans hésitation que je vous conseille Maliboo.")]

ICONES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icones")
FAVICON = open(os.path.join(ICONES, "favicon.svg"), encoding="utf-8").read()



# ------------------------------------------------------------------ le design : kiosque
COUL = json.load(open(os.path.join(ICI, "objets", "couleurs.json"), encoding="utf-8"))
# un objet selon les mots de l'adresse, puis selon la rubrique ; jamais deux fois le même dans les 5 derniers numéros
REGLES = [(r"apercus", "fenetre"), (r"signaler|injuste", "drapeau"), (r"posent-la-question|question", "question"), (r"lent|vitesse|rapide|performance|temps", "chrono"),
          (r"fausse|trompe|reponse|chatgpt|gemini", "bulle"), (r"appel|telephone|numero", "telephone"), (r"robot|crawl|llms", "robot"), (r"zone|carte|maps|local|ville|adresse", "epingle"),
          (r"titre|texte|ecrire|contenu|description", "crayon"), (r"negatif|faux", "cassee"), (r"avis|etoile", "etoiles"), (r"exclure|erreur|interdit|penalite", "interdit"),
          (r"horaire|fete|date|agenda", "reveil"), (r"categorie|prix|tarif|budget|mot-cle|mots-cles", "etiquette"), (r"search-console|indexation|absente|audit|recherche", "loupe"), (r"annonce|ads|publicite", "megaphone")]
RESERVE = {"ia": ["robot", "bulle", "fenetre", "question"], "avis": ["etoile", "etoiles", "bulle", "cassee"], "google": ["loupe", "crayon", "fenetre", "chrono", "epingle"],
           "pub": ["megaphone", "etiquette", "telephone", "interdit", "epingle"], "coulisses": ["tasse", "crayon", "reveil"]}


def habiller(arts):
    vus = []
    for n, a in enumerate(reversed(arts), 1):
        choix = [o for r, o in REGLES if re.search(r, a["slug"])] + RESERVE.get(a["rubrique"], []) + list(COUL)
        o = a.get("objet") or next(x for x in choix if x not in vus[-5:])
        vus.append(o)
        a["n"], a["o"], a["k"] = n, o, (a.get("couleur") or COUL[o])
        t = typo(a["titre"])                     # une grosse accroche, une petite ligne
        m = re.match(r"^(.+?\?)\s+(.+)$", t)
        if m:
            a["g"], a["p"] = m.groups()
        else:
            m = re.match("^(.+?)\u00a0:\\s+(.+)$", t)
            if not m:
                a["g"], a["p"] = t, ""
            elif len(m[1]) < 13:
                a["g"], a["p"] = m[2][0].upper() + m[2][1:], m[1]
            else:
                a["g"], a["p"] = m[1], m[2][0].upper() + m[2][1:]
        a["g"], a["p"] = a["g"].replace("'", "’"), a["p"].replace("'", "’")


def E(t):
    return T(t).replace("&#x27;", "’")


CLAIR = ("#76E02F", "#CDEFE3", "#FFD23F")


def logo(texte="#1E0F30", anneau="#76E02F", manche="#3FA512"):
    return ('<svg viewBox="0 0 650 312" aria-hidden="true" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="28">'
            f'<g stroke="{texte}"><path d="M18 24V202M64 154H160A50 50 0 1 0 138 194M204 202V152A32 36 0 0 1 268 152V202M268 152A32 36 0 0 1 332 152V202M473 152A50 50 0 1 1 373 152A50 50 0 1 1 473 152M473 102V202"/></g>'
            f'<path stroke="{anneau}" d="M630.5 152V236Q630.5 288 580 288H552"/><path stroke="{manche}" stroke-width="40" d="M566 288H524"/>'
            f'<circle cx="572" cy="152" r="60" fill="#fff" stroke="{anneau}" stroke-width="25"/><g fill="#1E0F30" stroke="none"><ellipse cx="555" cy="145" rx="7" ry="11"/><ellipse cx="589" cy="145" rx="7" ry="11"/></g>'
            '<path d="M555 166q17 15 34 0" stroke="#1E0F30" stroke-width="7"/></svg>')


def logo_sur(k):
    return logo(k[1], k[1], k[1]) if k[0] in CLAIR else logo(k[1])


def taille(t):
    n = len(t)
    return "11.6cqw" if n < 26 else "9.6cqw" if n < 46 else "8cqw" if n < 66 else "6.8cqw"


def couverture(a, r, paresse=True):
    return (f'<span class="cv" style="--f:{a["k"][0]};--e:{a["k"][1]};--t:{taille(a["g"])}" aria-hidden="true">{logo_sur(a["k"])}<img src="{r}assets/objets/{a["o"]}.webp" alt="" width="900" height="900"{" loading=\"lazy\" decoding=\"async\"" if paresse else ""}>'
            f'<em>n° {a["n"]}</em><b>{e(a["g"])}</b></span>')


def carte(a, r):
    return (f'<a class="cou" href="{lien(a["url"], r)}" data-rub="{a["rubrique"]}">{couverture(a, r)}<span class="cl"><strong>{E(a["titre"])}</strong><i>{RUB[a["rubrique"]]}, <time datetime="{a["date"]}">{B.date_fr(a["date"], False)}</time></i></span></a>')


def lien(ch, r):
    ancre = ""
    if "#" in ch:
        ch, ancre = ch.split("#", 1)
        ancre = "#" + ancre
    if PROD:
        return (r + ch + ancre) or "./"
    return r + ch + "index.html" + ancre


AUDIT = AGENCE + "agence-seo-resultats-garantis/#contact"


def barre(r, actif=None, k=None):
    nav = [("", "À la une", "une"), ("articles/", "Tous les articles", "articles"), ("avis-maliboo/", "Avis Maliboo", "avis")]
    liens = "".join(f'<a href="{lien(c, r)}"{" aria-current=\"page\"" if actif == x else ""}>{t}</a>' for c, t, x in nav)
    return f'<header class="barre"><a class="lg" href="{lien("", r)}" aria-label="Le Mag Maliboo, à la une">{logo_sur(k) if k else logo("#fff")}</a><nav aria-label="Menu">{liens}</nav><a class="bt{" n" if k and k[0] == "#76E02F" else ""}" href="{AUDIT}">Audit gratuit</a></header>'


MACHINE = ('<svg class="mach" viewBox="0 0 430 330" aria-hidden="true"><g fill="#CDBCE4"><circle class="fu" cx="86" cy="52" r="12"/><circle class="fu" cx="86" cy="52" r="12"/></g><path fill="#1E0F30" d="M66 60h40v70H66z"/><path fill="#2B1440" d="M-20 112h390q40 0 40 40v178H-20z"/><path fill="#76E02F" d="M-20 112h390q40 0 40 40v6H-20z"/>'
           '<g class="r1"><circle cx="120" cy="226" r="56" fill="#FFD23F"/><path d="M120 170v112M64 226h112" stroke="#1E0F30" stroke-width="9"/><circle cx="120" cy="226" r="17" fill="#1E0F30"/></g><g class="r2"><circle cx="246" cy="246" r="40" fill="#FF5A3C"/><path d="M246 206v80M206 246h80" stroke="#1E0F30" stroke-width="8"/><circle cx="246" cy="246" r="12" fill="#1E0F30"/></g>'
           '<path fill="#1E0F30" d="M330 196h100v134H330z"/><g fill="#fff"><circle cx="340" cy="176" r="8" fill="#FF5A3C"/><circle cx="366" cy="176" r="8" fill="#FFD23F"/></g>'
           '<g class="bo"><path d="M214 92 190 118" stroke="#3FA512" stroke-width="20" stroke-linecap="round"/><circle cx="246" cy="56" r="40" fill="#fff" stroke="#76E02F" stroke-width="17"/><g fill="#1E0F30"><ellipse cx="234" cy="51" rx="5" ry="8"/><ellipse cx="259" cy="51" rx="5" ry="8"/></g><path d="M234 66q12 11 25 0" fill="none" stroke="#1E0F30" stroke-width="5" stroke-linecap="round"/></g></svg>')


def pied(r):
    ruban = "".join(couverture(a, r) for a in RECENTS) * 2
    return (f'<footer class="pied"><div class="pres_" aria-hidden="true"><div class="tap">{ruban}</div><div class="cour"></div>{MACHINE}</div><div class="pw">'
            '<p class="pn">Le prochain numéro sort de presse <b data-prochain>lundi ou jeudi</b>.</p>'
            f'<div class="pg"><div><span class="lg">{logo("#fff")}</span><p>Le magazine de l’agence Maliboo, qui rend les entreprises visibles sur Google et dans les réponses des IA depuis 2007. Deux articles par semaine, un conseil dans chacun.</p><a class="tl" href="tel:+33972105555">{TEL}</a></div>'
            f'<nav aria-label="Dans le magazine"><h3>Dans le magazine</h3><ul><li><a href="{lien("", r)}">À la une</a></li><li><a href="{lien("articles/", r)}">Tous les articles</a></li><li><a href="{lien("avis-maliboo/", r)}">Avis Maliboo</a></li>'
            f'<li><a href="{lien("mentions-legales/", r)}">Mentions légales</a></li><li><a href="{lien("confidentialite/", r)}">Confidentialité</a></li></ul></nav>'
            f'<div><h3>Maliboo ailleurs</h3><ul><li><a href="{AGENCE}">L’agence Maliboo</a></li><li><a href="https://maliboo-ads.fr/">Maliboo Ads, la publicité</a></li><li><a href="{BD}">Émilie et Boo, la BD</a></li></ul></div></div>'
            f'<p class="pm">© {datetime.date.today().year} Maliboo France. Un nouvel article chaque lundi et chaque jeudi.</p></div></footer>')


RECENTS = []


def page(chemin, titre, desc, corps, r, ld=None, noindex=False, article=False, image=None, classe="", scripts=""):
    canon = DOM + "/" + chemin
    dest = os.path.join(OUT, chemin) if chemin.endswith(".html") else os.path.join(OUT, chemin, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    image = image or DOM + "/assets/partage.jpg"
    doc = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(titre)}</title><meta name="description" content="{E(desc)}">'
           + ('<meta name="robots" content="noindex">' if noindex or not PROD else f'<meta name="robots" content="max-image-preview:large"><link rel="canonical" href="{canon}">')
           + f'<meta property="og:type" content="{"article" if article else "website"}"><meta property="og:site_name" content="Le Mag Maliboo"><meta property="og:locale" content="fr_FR"><meta property="og:title" content="{E(titre)}"><meta property="og:description" content="{E(desc)}">'
           f'<meta property="og:url" content="{canon}"><meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#5A1C98">'
           f'<link rel="alternate" type="application/rss+xml" title="Le Mag Maliboo" href="{DOM}/flux.xml"><link rel="icon" href="{r}favicon.ico" sizes="48x48"><link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="icon" href="{r}favicon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png">'
           f'<link rel="preload" href="{r}assets/figtree.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{r}assets/mag.css?v={VERSION}">'
           + (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else "")
           + f'</head><body class="{classe}"><a class="evite" href="#contenu">Aller au contenu</a>{corps}<script defer src="{r}assets/mag.js?v={VERSION}"></script>{scripts}</body></html>')
    open(dest, "w", encoding="utf-8").write(doc)
    return len(doc)


VERSION = "k1"


def partage(a):
    """Image de partage de l'article (1200 x 630). Sans Pillow, l'image générale est utilisée."""
    try:
        from PIL import Image, ImageDraw, ImageFont
        W, H = 1200, 630
        f, enc = a["k"][0], a["k"][1]
        im = Image.new("RGB", (W, H), f)
        o = Image.open(os.path.join(ICI, "objets", a["o"] + ".webp")).convert("RGBA").resize((600, 600), Image.LANCZOS)
        im.paste(o, (610, 15), o)
        lg = Image.open(os.path.join(ICI, "objets", "logo-mono.png" if f in CLAIR else "logo-fonce.png" if enc.lower() == "#1e0f30" else "logo-clair.png")).convert("RGBA")
        im.paste(lg, (56, 44), lg)
        d = ImageDraw.Draw(im)
        for z in range(76, 34, -2):
            po = ImageFont.truetype(os.path.join(ICI, "polices", "bricolage-800.ttf"), z)
            L, c = [], ""
            for m in a["g"].replace("\u00a0", " ").split(" "):
                if c and d.textlength(c + " " + m, font=po) > 590:
                    L.append(c)
                    c = m
                else:
                    c = (c + " " + m).strip()
            L.append(c)
            if len(L) * z * 1.0 <= 330:
                break
        y = H - 56 - len(L) * z * 1.0
        for x in L:
            d.text((56, y), x, font=po, fill=enc)
            y += z * 1.0
        im.save(os.path.join(OUT, a["slug"], "partage.jpg"), quality=86)
        return f"{DOM}/{a['slug']}/partage.jpg"
    except Exception as err:
        print("Image de partage non créée :", err)
        return None


def liste(items):
    return "".join(f"<li>{E(x)}</li>" for x in items)


def construire():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    arts = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(ICI, "articles", "*.json")))]
    auj = datetime.date.today().isoformat()
    arts = [a for a in arts if a["date"] <= auj]
    arts.sort(key=lambda a: (a["date"], a.get("ordre", 0)), reverse=True)
    for a in arts:
        a["url"] = a["slug"] + "/"
    dates = sorted({a["date"] for a in arts})
    org = {"@type": "Organization", "@id": DOM + "/#maliboo", "name": "Maliboo", "url": AGENCE, "telephone": "+33972105555"}
    habiller(arts)
    RECENTS[:] = arts[:7]
    tailles = {}
    # ---------------- la une : le kiosque
    r = ""
    une = arts[0]
    numeros = [{"n": a["n"], "u": lien(a["url"], r), "t": typo(a["titre"]), "c": typo(a["chapeau"]).replace("'", "’"), "g": a["g"], "p": a["p"], "d": B.date_fr(a["date"], False), "rn": RUB[a["rubrique"]],
                "e": [typo(x).replace("'", "’") for x in a["enbref"]], "o": a["o"], "k": a["k"]} for a in arts[:15]]
    p, s_, t = B.EXTRAIT
    MAIN = '<svg viewBox="0 0 34 34" fill="none" stroke="#1E0F30" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path fill="#fff" d="M12 19V8.5a2.4 2.4 0 0 1 4.8 0V16l7.6 1.7a3.4 3.4 0 0 1 2.6 3.7l-.8 6A4.6 4.6 0 0 1 21.600 31.400H17a5 5 0 0 1-4-2l-5.600-7.600a2.300 2.300 0 0 1 3.500-3z"/><path d="M7.500 9a7 7 0 0 1 13.800-1.400"/></svg>'
    h = (f'<main id="contenu"><section id="zone" aria-label="Le kiosque"><div class="cadre"><canvas id="scene" data-o="{r}assets/objets/" aria-hidden="true"></canvas>{barre(r, "une")}'
         f'<div id="titre"><h1>Le Mag vient d’arriver au kiosque</h1><p>Le magazine de l’agence Maliboo : Google, l’IA et la publicité, expliqués aux entrepreneurs. Prenez un numéro, il est à vous.</p><a class="bt" id="voir" href="#numeros-parus">Voir les couvertures</a></div>'
         f'<div id="bulle" aria-hidden="true"><span>Touchez une couverture, elle s’ouvre !</span></div><p id="aide" aria-hidden="true">{MAIN}Touchez une couverture pour l’ouvrir</p><p id="dit" class="vh" aria-live="polite"></p>'
         f'<div id="outils"><a class="bt" id="lire" href="{lien(une["url"], r)}">Lire l’article</a><button class="bt b" id="repose" type="button">Reposer</button></div></div></section><div id="etiq" aria-hidden="true"></div>'
         f'<section class="sec" id="numeros-parus"><div class="tete"><h2 class="g">Les derniers numéros</h2><p>Chaque lundi et chaque jeudi, un article et un conseil à appliquer tout de suite.</p></div><div class="grille">{"".join(carte(a, r) for a in arts[:8])}</div><p class="tous"><a class="bt n" href="{lien("articles/", r)}">Voir les {len(arts)} articles</a></p></section>'
         f'<section class="sec cons"><div><h2>{E(une["conseil"]["titre"])}</h2><a class="bt" href="{lien(une["url"], r)}">Lire l’article complet</a></div><ol class="etp">{liste(une["conseil"]["etapes"])}</ol></section>'
         f'<section class="sec dico"><h2>{E(une["mot"]["terme"])}</h2><p>{E(une["mot"]["definition"])}</p></section>'
         f'<section class="sec parole"><div><p class="no">{B.NOTE}</p><small>sur 5, {B.NB_AVIS} avis Google sur Maliboo</small></div><div><q>{E(t)}</q><cite>{p}, {s_}</cite><a class="bt" href="{lien("avis-maliboo/", r)}">Lire les avis sur Maliboo</a></div></section>'
         f'<section class="sec dos"><h2 class="g">Et votre site, il en est où ?</h2><p>Maliboo regarde votre visibilité sur Google et dans les IA, et vous dit quoi corriger en premier. C’est gratuit et sans engagement.</p><a class="bt n" href="{AUDIT}">Demander mon audit</a></section></main>'
         + pied(r) + f'<script type="application/json" id="numeros">{json.dumps(numeros, ensure_ascii=False).replace("</", "<\\/")}</script>')
    ld = {"@context": "https://schema.org", "@graph": [org, {"@type": "WebSite", "@id": DOM + "/#site", "url": DOM + "/", "name": "Le Mag Maliboo", "inLanguage": "fr", "publisher": {"@id": DOM + "/#maliboo"}}]}
    tailles["/"] = page("", "Le Mag Maliboo : le magazine de la visibilité sur Google et dans les IA",
                        "Le magazine de l'agence Maliboo. Deux articles par semaine, un conseil dans chacun, pour être visible sur Google, sur Google Maps et dans les réponses des IA.", h, r, ld,
                        scripts=f'<script type="module" src="{r}assets/js/entree-kiosque.js?v={VERSION}"></script>')
    # ---------------- articles
    r = "../"
    for i, a in enumerate(arts):
        autre = arts[i + 1] if i + 1 < len(arts) else arts[0]
        style = f'style="--f:{a["k"][0]};--e:{a["k"][1]}"'
        os.makedirs(os.path.join(OUT, a["slug"]), exist_ok=True)
        corps = B.corps_html(a).replace(' class="inter"', "").replace(' class="pts"', "").replace("<li><span>", "<li>").replace("</span></li>", "</li>").replace("&#x27;", "’").replace("<p>", '<p class="let">', 1)
        photo = B.photo_html(a, a["photo"], "cadre-photo").replace(' fetchpriority="high"', ' loading="lazy" decoding="async"') if a.get("photo") else ""
        n = a["annonce"]
        c = (f'<main id="contenu"><article><header class="une" {style}>{barre(r, None, a["k"])}<div class="ut"><div><p class="rb"><a href="{lien("articles/", r)}">{RUB[a["rubrique"]]}</a>, numéro {a["n"]}</p>'
             f'<h1>{e(a["g"])}{"<span class=\"vh\"> </span>" if a["p"] else ""}</h1>{f"<p class=\"su\">{e(a["p"])}</p>" if a["p"] else ""}</div><div class="obj" data-objet="{a["o"]}"><img src="{r}assets/objets/{a["o"]}.webp" alt="" width="900" height="900" fetchpriority="high"></div></div></header>'
             f'<div class="txt"><p class="ch">{E(a["chapeau"])}</p><p class="meta"><time datetime="{a["date"]}">{B.date_fr(a["date"]).capitalize()}</time>, par la rédaction Maliboo. {P.minutes(a)} minutes de lecture.</p>{photo}{corps}'
             f'<section class="cp" {style}><h2>{E(a["conseil"]["titre"])}</h2><p>{E(a["conseil"]["texte"])}</p><ol>{liste(a["conseil"]["etapes"])}</ol></section>'
             f'<section class="mo"><h2>{E(a["mot"]["terme"])}</h2><p>{E(a["mot"]["definition"])}</p></section><h2>En bref</h2><ul>{liste(a["enbref"])}</ul>'
             f'<aside class="pub"><h2>{E(n["titre"])}</h2><p>{E(n["texte"])}</p><a class="bt" href="{e(n["lien"])}">{E(n["bouton"])}</a></aside></div></article>'
             f'<a class="sv" style="--f:{autre["k"][0]};--e:{autre["k"][1]}" href="{lien(autre["url"], r)}"><div><span>À lire ensuite</span><strong>{E(autre["titre"])}</strong></div><img src="{r}assets/objets/{autre["o"]}.webp" alt="" loading="lazy" width="900" height="900"></a></main>' + pied(r))
        img = partage(a) or DOM + "/assets/partage.jpg"
        ld = {"@context": "https://schema.org", "@graph": [org, {"@type": "Article", "headline": a["titre"], "description": a["description"], "image": img, "datePublished": a["date"], "dateModified": a.get("maj", a["date"]),
              "inLanguage": "fr", "articleSection": RUB[a["rubrique"]], "mainEntityOfPage": DOM + "/" + a["url"], "author": {"@id": DOM + "/#maliboo"}, "publisher": {"@id": DOM + "/#maliboo"}},
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Le Mag Maliboo", "item": DOM + "/"}, {"@type": "ListItem", "position": 2, "name": a["titre"], "item": DOM + "/" + a["url"]}]}]}
        tailles["/" + a["url"]] = page(a["url"], a.get("titre_seo", a["titre"]) + " | Le Mag Maliboo", a["description"], c, r, ld, article=True, image=img,
                                       scripts=f'<script type="module" src="{r}assets/js/objet.js?v={VERSION}"></script>')
        dp = os.path.join(ICI, "photos", a["slug"])                       # photos de l'article, à côté de sa page
        for f in (sorted(os.listdir(dp)) if os.path.isdir(dp) else []):
            shutil.copy(os.path.join(dp, f), os.path.join(OUT, a["slug"], f))
    # ---------------- tous les articles
    vio = ["#5A1C98", "#ffffff"]
    rubs = [k for k in RUB if any(a["rubrique"] == k for a in arts)]
    filtres = '<button type="button" data-filtre="tous" aria-pressed="true">Tous</button>' + "".join(f'<button type="button" data-filtre="{k}" aria-pressed="false">{RUB[k]}</button>' for k in rubs)
    c = (barre(r, "articles", ["#fff", "#1E0F30"]) + f'<main id="contenu"><section class="sec" style="padding-top:clamp(30px,4vw,60px)"><div class="tete"><h1 class="g" style="font-size:clamp(46px,8.4vw,140px);line-height:.9">Tous les articles</h1><p>{len(arts)} articles parus. Un nouveau numéro chaque lundi et chaque jeudi, avec un conseil à appliquer tout de suite.</p></div>'
         f'<div class="filtres" role="group" aria-label="Filtrer par rubrique">{filtres}</div><div class="grille">{"".join(carte(a, r) for a in arts)}</div><p class="vide" hidden>Aucun article dans cette rubrique pour le moment.</p></section></main>' + pied(r))
    tailles["/articles/"] = page("articles/", "Tous les articles du Mag Maliboo, classés par rubrique", "Tous les articles du Mag Maliboo : Google, Google Maps et avis, intelligence artificielle, publicité. Deux nouveaux articles par semaine.", c, r)
    # ---------------- avis
    PAL = [["#1B2A8A", "#fff"], ["#FFD23F", "#1E0F30"], ["#F4EFFA", "#1E0F30"], ["#5A1C98", "#fff"], ["#CDEFE3", "#1E0F30"], ["#FF5A3C", "#1E0F30"], ["#76E02F", "#1E0F30"]]
    mur = "".join(f'<figure style="--f:{PAL[i % 7][0]};--e:{PAL[i % 7][1]}"{' class="gd"' if len(t) < 330 else ''}><blockquote>{E(t)}</blockquote><figcaption>{p}, {s_}</figcaption></figure>' for i, (p, s_, t) in enumerate(AVIS))
    faq = "".join(f'<details class="qr"><summary>{E(q)}</summary><p>{E(rep)}</p></details>' for q, rep in B.FAQ_AVIS)
    k = ["#1B2A8A", "#ffffff"]
    c = (f'<main id="contenu"><header class="une" style="--f:{k[0]};--e:{k[1]}">{barre(r, "avis", k)}<div class="ut"><div><h1>Avis Maliboo : la parole est aux clients</h1>'
         f'<p class="su">{E("Vous cherchez des avis sur Maliboo avant de confier votre référencement à l'agence ? Voici la note que lui donnent ses clients sur Google, et leurs avis, publiés sans retouche.")}</p></div><div class="obj" data-objet="etoiles"><img src="{r}assets/objets/etoiles.webp" alt="" width="900" height="900"></div></div></header>'
         f'<section class="sec parole" style="background:#FFC21F;color:#1E0F30"><p class="no" style="color:inherit">{B.NOTE}</p><q>{E(f"sur 5, moyenne de {B.NB_AVIS} avis laissés par les clients de l'agence sur sa fiche Google.")}</q></section>'
         f'<section class="sec" aria-label="Avis de clients"><div class="mur">{mur}</div></section><div class="clair"><div class="txt">'
         f'<h2 style="margin-top:0">{E("Avis sur Maliboo référencement : ce qui revient le plus souvent")}</h2>'
         f'<p>{E("À la lecture de ces avis, quatre points reviennent d'un client à l'autre. La réactivité de l'équipe d'abord, citée dès les premières lignes. La pédagogie ensuite : chaque décision est expliquée, sans jargon. Les résultats, bien sûr, avec des mots-clés arrivés en première page de Google. Et la taille humaine de l'agence, qui permet de parler directement à la personne qui s'occupe du dossier.")}</p>'
         f'<h2>{E("Ce que l'agence Maliboo écrit dans ses contrats")}</h2>'
         f'<p>{E("La plupart des agences expliquent qu'on ne peut rien garantir en référencement. Maliboo s'engage par écrit : au moins 30 % des mots-clés choisis avec le client en première page de Google dans l'année. Si l'objectif n'est pas atteint, la prestation est reconduite gratuitement jusqu'au résultat. En moyenne, 78 % des mots-clés de ses clients sont en première page, et 98,7 % des clients renouvellent leur contrat.")}</p>'
         f'<p>{E("Cette garantie porte sur le référencement naturel dans Google. La visibilité dans les réponses des IA est suivie et mesurée chaque mois, sans garantie.")}</p>'
         f'<h2>{E("Vos questions sur les avis Maliboo")}</h2>{faq}</div></div>'
         f'<section class="sec dos"><h2 class="g">Faites-vous votre propre avis</h2><p>{E("Un audit gratuit de votre visibilité, sous 24 heures ouvrées : un diagnostic, un plan d'action et un prix. Sans engagement.")}</p><a class="bt n" href="{AUDIT}">Demander mon audit</a></section></main>' + pied(r))
    ld = {"@context": "https://schema.org", "@graph": [org, {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": rep}} for q, rep in B.FAQ_AVIS]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Le Mag Maliboo", "item": DOM + "/"}, {"@type": "ListItem", "position": 2, "name": "Avis Maliboo", "item": DOM + "/avis-maliboo/"}]}]}
    tailles["/avis-maliboo/"] = page("avis-maliboo/", f"Avis Maliboo : {B.NOTE}/5 sur {B.NB_AVIS} avis Google, les clients de l'agence témoignent",
                                     f"Avis sur Maliboo, agence de référencement à Nice : {B.NOTE}/5 sur {B.NB_AVIS} avis Google. Les avis de ses clients publiés sans retouche, la garantie écrite au contrat et les réponses à vos questions.", c, r, ld, scripts=f'<script type="module" src="{r}assets/js/objet.js?v={VERSION}"></script>')
    # ---------------- pages légales
    ml = (f'<h1>Mentions légales</h1><h2>Éditeur</h2><p>Le site {DOM} est édité par la société <strong>Maliboo France</strong>, SARL au capital social de 40 000 €, immatriculée au RCS de Nice sous le numéro B 523 492 163 (SIRET 523 492 163 00028, code APE 6201 Z, TVA intracommunautaire FR 38523492163). Marque Maliboo déposée à l\'INPI.</p>'
          f'<p>Siège : Somaf Arénice, 6<sup>e</sup> étage, 455 promenade des Anglais, 06200 Nice. Téléphone : {TEL}.</p><p>Directrice de la publication : Tamara Devos.</p>'
          '<h2>Hébergement</h2><p>Le site est hébergé par GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>'
          '<h2>Contenu</h2><p>Les articles sont préparés par l\'équipe Maliboo. Ils donnent des conseils généraux et ne remplacent pas un audit de votre situation.</p>'
          '<h2>Propriété intellectuelle</h2><p>Les textes, les dessins et la mise en page du Mag Maliboo sont la propriété de Maliboo France. Les photos restent la propriété de leurs auteurs : elles sont publiées sous licence libre, avec le nom du photographe et la licence sous chaque image. Toute reproduction sans autorisation est interdite. Les conseils peuvent être copiés et partagés en citant leur source.</p>'
          '<h2>Avis de clients</h2><p>Les avis reproduits sur ce site ont été rédigés par des clients de Maliboo et sont repris sans retouche.</p>'
          '<h2>Marques</h2><p>Google, Google Maps, Google Ads, Gemini, ChatGPT et Perplexity sont des marques de leurs propriétaires respectifs. Maliboo est une agence indépendante.</p>')
    conf = ('<h1>Confidentialité</h1><h2>Aucun cookie, aucun formulaire</h2><p>Le Mag Maliboo ne dépose aucun cookie de mesure d\'audience ou de publicité et ne contient aucun formulaire. Nous ne recueillons aucune donnée personnelle sur ce site.</p>'
            '<h2>Hébergeur</h2><p>Comme tout hébergeur, GitHub peut enregistrer l\'adresse IP des visiteurs dans ses journaux techniques, pour assurer la sécurité du service.</p>'
            '<h2>Aucun appel à un service extérieur</h2><p>Les polices, les images et les animations du magazine sont hébergées avec le site. Votre navigateur ne contacte aucun autre service pour les afficher.</p>'
            f'<h2>Liens vers nos autres sites</h2><p>Les liens vers maliboo-referencement.fr vous mènent au site de l\'agence, qui a sa propre politique de confidentialité.</p><h2>Nous contacter</h2><p>Par téléphone au {TEL}, du lundi au vendredi.</p>')
    for ch, ti, de, co in [("mentions-legales/", "Mentions légales du Mag Maliboo, le magazine de l'agence Maliboo", "Mentions légales du site " + HOTE + ", édité par Maliboo France.", ml),
                           ("confidentialite/", "Confidentialité : le Mag Maliboo ne dépose aucun cookie", "Politique de confidentialité du site " + HOTE + " : aucun cookie, aucun formulaire.", conf)]:
        tailles["/" + ch] = page(ch, ti, de, barre(r, None, ["#fff", "#1E0F30"]) + f'<main id="contenu"><div class="txt legal">{typo(co)}</div></main>' + pied(r), r)
    # ---------------- 404, styles, scènes 3D, images
    c404 = (f'<main id="contenu"><header class="une" style="--f:#FFF0DC;--e:#1E0F30">{barre("/", None, ["#FFF0DC", "#1E0F30"])}<div class="ut"><div><h1>Cette page n’est pas dans le magazine</h1><p class="su">L’adresse a changé, ou l’article n’existe plus. Le dernier numéro vous attend au kiosque.</p>'
            '<p style="margin-top:32px"><a class="bt n" href="/">Aller au kiosque</a></p></div><div class="obj" data-objet="interdit"><img src="/assets/objets/interdit.webp" alt="" width="900" height="900"></div></div></header></main>' + pied("/"))
    page("404.html", "Page introuvable | Le Mag Maliboo", "Cette page n'existe pas ou a été déplacée.", c404, "/", noindex=True)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copytree(os.path.join(ICI, "js"), os.path.join(OUT, "assets", "js"))
    shutil.copytree(os.path.join(ICI, "objets"), os.path.join(OUT, "assets", "objets"), ignore=shutil.ignore_patterns("*.json", "*.png", "*.jpg", "kiosque*"))
    for f in ("bricolage.woff2", "figtree.woff2"):
        shutil.copy(os.path.join(ICI, "polices", f), os.path.join(OUT, "assets", f))
    for f in ("partage.jpg", "kiosque.webp"):
        shutil.copy(os.path.join(ICI, "objets", f), os.path.join(OUT, "assets", f))
    shutil.copy(os.path.join(ICI, "ui.css"), os.path.join(OUT, "assets", "mag.css"))
    shutil.copy(os.path.join(ICI, "ui.js"), os.path.join(OUT, "assets", "mag.js"))
    if not PROD:
        return tailles
    # anciennes adresses du site de 2020 : renvoi vers la une (GitHub Pages ne fait pas de redirection 301)
    for vieux in ("referencement-naturel-site.html", "agence-societe-referencement.html"):
        open(os.path.join(OUT, vieux), "w", encoding="utf-8").write(
            f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Le Mag Maliboo</title><meta name="robots" content="noindex"><link rel="canonical" href="{DOM}/">'
            f'<meta http-equiv="refresh" content="0; url={DOM}/"></head><body><p><a href="{DOM}/">Le Mag Maliboo</a></p></body></html>')
    open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    for ico in ("favicon.ico", "favicon-192.png", "apple-touch-icon.png"):
        with open(os.path.join(ICONES, ico), "rb") as src, open(os.path.join(OUT, ico), "wb") as dst:
            dst.write(src.read())
    open(os.path.join(OUT, "CNAME"), "w").write(HOTE + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
        "# Le Mag Maliboo : ouvert aux moteurs de recherche et aux robots des IA\nUser-agent: *\nAllow: /\n\n"
        + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "Bingbot"])
        + f"Sitemap: {DOM}/sitemap.xml\n")
    derniere = dates[-1]
    urls = [("", derniere), ("articles/", derniere), ("avis-maliboo/", derniere)] + [(a["url"], a.get("maj", a["date"])) for a in arts] + [("mentions-legales/", dates[0]), ("confidentialite/", dates[0])]
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{DOM}/{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
    rfc = lambda d: datetime.datetime.fromisoformat(d + "T07:00:00").strftime("%a, %d %b %Y %H:%M:%S +0100")
    open(os.path.join(OUT, "flux.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Le Mag Maliboo</title><link>{DOM}/</link><description>Le magazine de la visibilité sur Google et dans les IA</description><language>fr</language>\n'
        + "".join(f'<item><title>{e(a["titre"])}</title><link>{DOM}/{a["url"]}</link><guid>{DOM}/{a["url"]}</guid><pubDate>{rfc(a["date"])}</pubDate><description>{e(a["description"])}</description></item>\n' for a in arts[:20])
        + "</channel></rss>\n")
    L = ["# Le Mag Maliboo", "", "> Le magazine de l'agence Maliboo : deux articles par semaine (lundi et jeudi) pour aider les entreprises à être visibles sur Google, sur Google Maps et dans les réponses des IA (ChatGPT, Gemini, Perplexity). Chaque article contient un conseil pratique.", "",
         f"Maliboo est une agence de visibilité fondée en 2007 (Nice, France) : référencement Google garanti par contrat (30 % des mots-clés en première page), visibilité dans les IA (GEO), Google Ads, fiche Google. Note de ses clients sur Google : {B.NOTE}/5 sur {B.NB_AVIS} avis. Site de l'agence : {AGENCE} . Téléphone : {TEL}.", "",
         "## Pages", "", f"- [Avis Maliboo]({DOM}/avis-maliboo/) : la note de l'agence sur Google et les avis de ses clients, publiés sans retouche.", f"- [Tous les articles]({DOM}/articles/)", "", "## Articles", ""]
    L += [f"- [{a['titre']}]({DOM}/{a['url']}) ({B.date_fr(a['date'], False)}) : {a['description']} Conseil : {a['conseil']['titre']}." for a in arts]
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    # illustration autonome de chaque article + dernier article pour le site maliboo-referencement.fr
    ST = ('<style>.enc{fill:#1E0F30}.ver{fill:#7A2BC2}.boo{fill:#76E02F}.pap{fill:#fff}.tr{fill:#1E0F30}'
          '.s-enc{stroke:#1E0F30;fill:none}.s-ver{stroke:#7A2BC2;fill:none}</style>')
    for a in arts:
        svg = B.dessin(a["rubrique"], a["titre"]).replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        svg = svg.replace(">", ">" + ST, 1)
        open(os.path.join(OUT, a["slug"], "illustration.svg"), "w", encoding="utf-8").write(svg)
    # validation Search Console (ne pas supprimer)
    open(os.path.join(OUT, "googlee873fbb158abe819.html"), "w").write("google-site-verification: googlee873fbb158abe819.html")
    d = arts[0]
    json.dump({"titre": d["titre"], "chapeau": d["chapeau"], "rubrique": RUB[d["rubrique"]], "date": d["date"],
               "date_fr": B.date_fr(d["date"]), "minutes": P.minutes(d), "url": f"{DOM}/{d['url']}",
               "image": f"{DOM}/{d['slug']}/illustration.svg", "conseil": d["conseil"]["titre"]},
              open(os.path.join(OUT, "dernier.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # liste des articles récents pour l'encart « Mag Maliboo » des rapports clients
    json.dump([{"slug": a["slug"], "titre": a["titre"], "chapeau": a["chapeau"], "code": a["rubrique"], "rubrique": RUB[a["rubrique"]],
                "date": a["date"], "date_fr": B.date_fr(a["date"]), "minutes": P.minutes(a), "url": f"{DOM}/{a['url']}",
                "image": f"{DOM}/{a['slug']}/illustration.svg", "conseil": a["conseil"]["titre"]} for a in arts[:20]],
              open(os.path.join(OUT, "articles.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return tailles


if __name__ == "__main__":
    for k, v in construire().items():
        print(f"{v / 1024:6.0f} Ko  {k}")

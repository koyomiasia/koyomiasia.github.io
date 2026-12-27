#!/usr/bin/env python3
"""Génère le site statique (dossier dist/) à partir d'AniList et des fichiers
de config/ et data/.

Utilisation :
    python scripts/build.py                     # interroge AniList puis génère
    python scripts/build.py --donnees f.json    # génère depuis une sauvegarde
    python scripts/build.py --sauver f.json     # garde aussi une copie des données

Python 3.11 ou plus, bibliothèque standard uniquement.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
import tomllib
import unicodedata
import urllib.parse
from pathlib import Path
from zoneinfo import ZoneInfo

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import anilist  # noqa: E402
from traductions import TRAD, JOURS_L, MOIS_L, SAISONS_L  # noqa: E402

# Langues du site. video : langue préférée des liens de streaming ; lecture : langue des manhwas listés.
LANGUES_SITE = {
    "fr": {"nom_long": "Français", "dossier": "", "html": "fr", "locale": "fr_FR", "nom": "FR", "video": "french", "lecture": "FR"},
    "en": {"nom_long": "English", "dossier": "en/", "html": "en", "locale": "en_US", "nom": "EN", "video": "english", "lecture": "EN"},
    "es": {"nom_long": "Español", "dossier": "es/", "html": "es", "locale": "es_ES", "nom": "ES", "video": "spanish", "lecture": "EN"},
    "pt": {"nom_long": "Português", "dossier": "pt/", "html": "pt-BR", "locale": "pt_BR", "nom": "PT", "video": "portuguese", "lecture": "EN"},
    "de": {"nom_long": "Deutsch", "dossier": "de/", "html": "de", "locale": "de_DE", "nom": "DE", "video": "german", "lecture": "EN"},
    "nl": {"nom_long": "Nederlands", "dossier": "nl/", "html": "nl", "locale": "nl_NL", "nom": "NL", "video": "english", "lecture": "EN"},
    "id": {"nom_long": "Bahasa Indonesia", "dossier": "id/", "html": "id", "locale": "id_ID", "nom": "ID", "video": "english", "lecture": "EN"},
    "zh": {"nom_long": "繁體中文", "dossier": "zh/", "html": "zh-Hant", "locale": "zh_TW", "nom": "中文", "video": "chinese", "lecture": "EN"},
}
# Langue de la page en cours de génération, changée par construire().
LANGUE = "fr"
MANQUANTES: set[tuple[str, str]] = set()  # (langue, texte) sans traduction (vérifié par les tests)


def fr() -> bool:
    return LANGUE == "fr"


def en() -> bool:
    return LANGUE == "en"


def info_langue() -> dict:
    return LANGUES_SITE[LANGUE]


def t(texte: str) -> str:
    """Traduit un texte français (ou une clé « @… ») dans la langue de la page."""
    if fr() or not texte:
        return texte
    dico = TRAD[LANGUE]
    if texte not in dico:
        MANQUANTES.add((LANGUE, texte))
        return TRAD["en"].get(texte, texte)
    return dico[texte]


class Brut(str):
    """Morceau de HTML déjà sûr (pas d'échappement dans les cartes)."""


def cap(texte: str) -> str:
    """Majuscule initiale sans toucher au reste (« december » resterait en minuscule avec capitalize)."""
    return texte[:1].upper() + texte[1:]


def assets() -> str:
    """Préfixe des fichiers communs (CSS, JS, images) : la version anglaise est dans /en/."""
    return "" if fr() else "../"


def heure(q: dt.datetime, complet: bool = False) -> Brut:
    """Heure de Paris, que vus.js convertit à l'heure locale du visiteur hors de France."""
    texte = cap(date_txt(q.date())) + t(" à ") + f"{q:%H:%M}" if complet else f"{q:%H:%M}"
    return Brut(f'<time class="{"hc" if complet else "h"}" datetime="{q.isoformat()}">{e(texte)}</time>')


def tz_label() -> str:
    return f'<span class="tz">{e(t("heure de Paris"))}</span>'

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]
FORMATS = {
    "TV": "Série TV", "TV_SHORT": "Format court", "MOVIE": "Film", "SPECIAL": "Spécial",
    "OVA": "OAV", "ONA": "ONA (web)", "MUSIC": "Clip", "MANGA": "Manga",
    "NOVEL": "Light novel", "ONE_SHOT": "One-shot",
}
GENRES = {
    "Action": "Action", "Adventure": "Aventure", "Comedy": "Comédie", "Drama": "Drame",
    "Ecchi": "Ecchi", "Fantasy": "Fantasy", "Horror": "Horreur", "Mahou Shoujo": "Magical girl",
    "Mecha": "Mecha", "Music": "Musique", "Mystery": "Mystère", "Psychological": "Psychologique",
    "Romance": "Romance", "Sci-Fi": "Science-fiction", "Slice of Life": "Tranche de vie",
    "Sports": "Sport", "Supernatural": "Surnaturel", "Thriller": "Thriller",
}
LANGUES = {"french": "FR", "english": "EN", "korean": "KR", "japanese": "JP", "chinese": "CN",
           "spanish": "ES", "german": "DE", "italian": "IT", "portuguese": "PT"}
# Catégories proposées en filtre sur les pages anime : (clé, libellé, genres AniList, tags AniList).
CATEGORIES_ANIME = [
    ("isekai", "Isekai", [], ["Isekai"]),
    ("shonen", "Shōnen", [], ["Shounen"]),
    ("shojo", "Shōjo", [], ["Shoujo"]),
    ("seinen", "Seinen", [], ["Seinen"]),
    ("josei", "Josei", [], ["Josei"]),
    ("yuri", "Yuri (GL)", [], ["Yuri", "Girls' Love", "Shoujo Ai"]),
    ("yaoi", "Yaoi (BL)", [], ["Boys' Love", "Yaoi", "Shounen Ai"]),
    ("action", "Action", ["Action"], []),
    ("aventure", "Aventure", ["Adventure"], []),
    ("comedie", "Comédie", ["Comedy"], []),
    ("romance", "Romance", ["Romance"], []),
    ("fantasy", "Fantasy", ["Fantasy"], []),
    ("tranche", "Tranche de vie", ["Slice of Life"], []),
    ("scifi", "Science-fiction", ["Sci-Fi"], []),
    ("mystere", "Mystère", ["Mystery"], []),
    ("horreur", "Horreur", ["Horror"], []),
    ("sport", "Sport", ["Sports"], []),
    ("mecha", "Mecha", ["Mecha"], []),
    ("donghua", "Donghua (chinois)", [], []),
]


def fmt(code) -> str:
    return t(FORMATS.get(code, ""))


def genre_txt(g: str) -> str:
    if fr():
        return GENRES.get(g, g)
    return g if en() else t(GENRES.get(g, g))


def pays_txt(code) -> str:
    return t(PAYS.get(code, ""))


def plateformes_video() -> list[str]:
    return ["crunchyroll", "netflix", "hidive", "disney", "prime"] if not fr() else \
        ["crunchyroll", "adn", "netflix", "disney", "prime"]


def categories_de(media: dict) -> list[str]:
    genres = set(media.get("genres") or [])
    tags = {t["name"] for t in (media.get("tags") or [])
            if (t.get("rank") or 0) >= 60 and not t.get("isMediaSpoiler")}
    cats = [cle for cle, _, g, t in CATEGORIES_ANIME if genres & set(g) or tags & set(t)]
    if media.get("countryOfOrigin") == "CN":
        cats.append("donghua")
    return cats


def barre_filtres(cles_presentes: set[str]) -> str:
    puces = [f'<button type="button" class="filtre" data-filtre="" aria-pressed="true">{e(t("Tous"))}</button>']
    puces += [f'<button type="button" class="filtre" data-filtre="{cle}" aria-pressed="false">{e(t(nom))}</button>'
              for cle, nom, _, _ in CATEGORIES_ANIME if cle in cles_presentes]
    return (f'<input id="recherche" class="recherche" type="search" placeholder="{e(t("Rechercher un titre…"))}" '
            f'aria-label="{e(t("Rechercher un titre"))}" autocomplete="off">'
            f'<details class="bloc-filtres"><summary class="bouton-filtrer">{e(t("Filtrer"))}'
            '<span class="choix-filtre"></span></summary>'
            f'<div class="filtres" role="group" aria-label="{e(t("Filtrer par catégorie"))}">' + "".join(puces)
            + f'</div></details><p class="vide filtre-vide" hidden>{e(t("Aucun résultat sur cette page."))}</p>')


SCRIPT_FILTRES = """<script>
(function () {
  var boutons = document.querySelectorAll('.filtre');
  if (!boutons.length) return;
  var recherche = document.getElementById('recherche');
  var cleActive = '';
  function sansAccents(t) { return (t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function appliquer(cle) {
    cleActive = cle;
    boutons.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filtre === cle ? 'true' : 'false'); });
    var choix = document.querySelector('.choix-filtre'), actif = document.querySelector('.filtre[data-filtre="' + cle + '"]');
    if (choix) choix.textContent = cle && actif ? ' : ' + actif.textContent : '';
    var mots = recherche ? sansAccents(recherche.value.trim()) : '';
    var visibles = 0;
    document.querySelectorAll('.carte[data-cat]').forEach(function (c) {
      var ok = !cle || (' ' + c.dataset.cat + ' ').indexOf(' ' + cle + ' ') >= 0;
      if (ok && mots) {
        var titres = sansAccents((c.querySelector('h3') || {}).textContent + ' ' + ((c.querySelector('.second') || {}).textContent || ''));
        ok = titres.indexOf(mots) >= 0;
      }
      c.hidden = !ok; if (ok) visibles++;
    });
    document.querySelectorAll('main section').forEach(function (s) {
      if (!s.querySelector('.carte[data-cat]')) return;
      s.hidden = !s.querySelector('.carte[data-cat]:not([hidden])');
    });
    document.querySelectorAll('.jours a').forEach(function (a) {
      var s = document.querySelector(a.getAttribute('href')); if (s) a.hidden = s.hidden;
    });
    document.querySelector('.filtre-vide').hidden = visibles > 0;
    history.replaceState(null, '', cle ? '#' + cle : location.pathname);
  }
  boutons.forEach(function (b) { b.addEventListener('click', function () { appliquer(b.dataset.filtre); }); });
  if (recherche) recherche.addEventListener('input', function () { appliquer(cleActive); });
  var depart = location.hash.slice(1);
  if (depart && document.querySelector('.filtre[data-filtre="' + depart + '"]')) {
    appliquer(depart);
    var bloc = document.querySelector('.bloc-filtres');
    if (bloc) bloc.open = true;
  }
})();
</script>"""

PAYS = {"JP": "Japon", "CN": "Chine", "KR": "Corée du Sud", "TW": "Taïwan"}

e = html.escape


# --------------------------------------------------------------------------
# Outils
# --------------------------------------------------------------------------
def url_sure(url: str | None) -> str | None:
    """N'accepte que des liens http(s)."""
    if not url:
        return None
    return url if urllib.parse.urlparse(url).scheme in ("http", "https") else None


def date_fr(d: dt.date, avec_jour: bool = True) -> str:
    txt = f"{d.day} {MOIS[d.month - 1]} {d.year}"
    return f"{JOURS[d.weekday()]} {txt}" if avec_jour else txt


def date_txt(d: dt.date, avec_jour: bool = True) -> str:
    """Date dans la langue de la page."""
    if fr():
        return date_fr(d, avec_jour)
    jour, mois = JOURS_L[LANGUE][d.weekday()], MOIS_L[LANGUE][d.month - 1]
    if LANGUE == "zh":
        txt = f"{d.year}年{d.month}月{d.day}日"
        return f"{txt} {jour}" if avec_jour else txt
    if LANGUE in ("nl", "id"):
        txt = f"{d.day} {mois} {d.year}"
        return f"{jour} {txt}" if avec_jour else txt
    if LANGUE in ("es", "pt"):
        txt = f"{d.day} de {mois} de {d.year}"
        return f"{jour}, {txt}" if avec_jour else txt
    if LANGUE == "de":
        txt = f"{d.day}. {mois} {d.year}"
        return f"{jour}, {txt}" if avec_jour else txt
    txt = f"{mois} {d.day}, {d.year}"
    return f"{jour}, {txt}" if avec_jour else txt


def mois_txt(m: int, annee: int) -> str:
    if LANGUE == "zh":
        return f"{annee}年{m}月"
    if LANGUE in ("es", "pt"):
        return f"{MOIS_L[LANGUE][m - 1]} de {annee}"
    return f"{(MOIS if fr() else MOIS_L[LANGUE])[m - 1]} {annee}"


def jour_txt(d: dt.date) -> str:
    return (JOURS if fr() else JOURS_L[LANGUE])[d.weekday()]


def date_floue(sd: dict | None) -> tuple[dt.date | None, str]:
    """Convertit une date AniList {year, month, day} (parfois incomplète)."""
    if not sd or not sd.get("year"):
        return None, t("date inconnue")
    y, m, j = sd["year"], sd.get("month"), sd.get("day")
    if m and j:
        d = dt.date(y, m, j)
        return d, date_txt(d, avec_jour=False)
    if m:
        return dt.date(y, m, 1), mois_txt(m, y)
    return dt.date(y, 1, 1), str(y)


def debut_anime(m: dict, tz) -> tuple[dt.date | None, str, "str | Brut"]:
    """Date de début d'un anime : (date, texte simple, texte affiché).

    AniList donne startDate à la date japonaise, sans heure. Les animes de fin de soirée passent
    souvent après minuit au Japon, donc la veille en France. Quand l'heure exacte du 1er épisode
    est connue, on prend la date à l'heure de Paris (convertie en JS pour les visiteurs étrangers).
    """
    nae = m.get("nextAiringEpisode") or {}
    if nae.get("airingAt") and nae.get("episode") == 1:
        q = dt.datetime.fromtimestamp(nae["airingAt"], tz)
        txt = date_txt(q.date(), avec_jour=False)
        return q.date(), txt, Brut(f'<time class="d" datetime="{q.isoformat()}">{e(txt)}</time>')
    d, txt = date_floue(m.get("startDate"))
    sd = m.get("startDate") or {}
    if d and sd.get("month") and sd.get("day"):
        return d, txt, txt + t(" (date au Japon)")
    return d, txt, txt


def debut_html(affiche: "str | Brut") -> Brut:
    """« Début : … » prêt pour les détails d'une carte."""
    modele = e(t("Début : {d}"))
    return Brut(modele.replace("{d}", affiche if isinstance(affiche, Brut) else e(affiche)))


SAISONS = {"WINTER": ("hiver", "janvier à mars"), "SPRING": ("printemps", "avril à juin"),
           "SUMMER": ("été", "juillet à septembre"), "FALL": ("automne", "octobre à décembre")}
PAGE_SAISON: list[tuple[str, str]] = []  # (fichier, libellé) de la page saison, rempli par construire()


def saison_affichee(jour: dt.date) -> tuple[str, int]:
    """Saison AniList à mettre en avant : celle qui commence dans les ~2 semaines.

    AniList range décembre dans l'hiver de l'année suivante (WINTER = déc. à fév.).
    """
    d = jour + dt.timedelta(days=14)
    if d.month == 12:
        return "WINTER", d.year + 1
    code = {1: "WINTER", 2: "WINTER", 3: "SPRING", 4: "SPRING", 5: "SPRING", 6: "SUMMER", 7: "SUMMER",
            8: "SUMMER", 9: "FALL", 10: "FALL", 11: "FALL"}[d.month]
    return code, d.year


def fichier_saison(code: str, annee: int) -> str:
    return f"anime-{slug(SAISONS[code][0])}-{annee}.html"


def titre(media: dict) -> tuple[str, str | None]:
    t = media.get("title") or {}
    principal = t.get("romaji") or t.get("english") or t.get("native") or "Sans titre"
    second = t.get("english") if t.get("english") and t.get("english") != principal else None
    return principal, second


def nom_saison(code: str) -> tuple[str, str]:
    """(nom, mois) de la saison dans la langue de la page."""
    return SAISONS[code] if fr() else SAISONS_L[LANGUE][code]


# --------------------------------------------------------------------------
# Plateformes légales
# --------------------------------------------------------------------------
class Plateformes:
    def __init__(self, config: dict):
        self.par_cle = config
        self.par_nom_anilist = {}
        for cle, p in config.items():
            if not url_sure(p.get("accueil")):
                raise ValueError(f"Plateforme {cle} : adresse d'accueil invalide")
            for nom in p.get("anilist", []):
                self.par_nom_anilist[nom.lower()] = cle

    def lien_fiche(self, cle: str, url: str) -> tuple[str, bool]:
        """Renvoie (lien, est_affilié) pour une fiche précise."""
        modele = self.par_cle[cle].get("modele")
        if modele:
            return modele.replace("{url}", urllib.parse.quote(url, safe="")), True
        return url, False

    def lien_accueil(self, cle: str) -> tuple[str, bool]:
        p = self.par_cle[cle]
        if p.get("affiliation"):
            return p["affiliation"], True
        if not fr() and url_sure(p.get("accueil_en")):
            return p["accueil_en"], False
        return p["accueil"], False

    def depuis_anilist(self, media: dict, prefere: str | None = None) -> list[tuple[str, str]]:
        """Liens de streaming officiels d'une fiche, filtrés par la liste blanche.
        Un seul lien par plateforme, en privilégiant la version française."""
        choisis: dict[str, tuple[int, str, str]] = {}
        for lien in media.get("externalLinks") or []:
            cle = self.par_nom_anilist.get((lien.get("site") or "").lower())
            url = url_sure(lien.get("url"))
            if not cle or not url:
                continue
            # Liens de lecture (Webtoon, Piccoma…) : AniList ne les classe pas toujours en STREAMING.
            if lien.get("type") != "STREAMING" and not self.par_cle[cle].get("lecture"):
                continue
            langue = (lien.get("language") or "").lower()
            voulu = {"FR": "french", "EN": "english"}.get(prefere or "", info_langue()["video"])
            score = 2 if langue == voulu else 1 if not langue else 0
            if cle not in choisis or score > choisis[cle][0]:
                choisis[cle] = (score, url, langue)
        tries = sorted(choisis.items(), key=lambda x: -x[1][0])
        return [(cle, url, LANGUES.get(langue, "")) for cle, (_, url, langue) in tries]

    def html_liens(self, liens: list[tuple[str, str | None]]) -> str:
        if not liens:
            return ""
        morceaux = []
        for lien in liens:
            cle, url = lien[0], lien[1]
            langue = lien[2] if len(lien) > 2 else ""
            if langue == langue_page():
                langue = ""  # inutile d'indiquer la langue de la page
            href, affilie = self.lien_fiche(cle, url) if url else self.lien_accueil(cle)
            rel = "sponsored noopener" if affilie else "noopener"
            morceaux.append(
                f'<a class="plateforme" href="{e(href)}" rel="{rel}" target="_blank">'
                f'{e(self.par_cle[cle]["nom"])}{f" ({e(langue)})" if langue else ""}</a>'
            )
        return '<div class="plateformes">' + "".join(morceaux) + "</div>"


def langue_page() -> str:
    return LANGUES.get(info_langue()["video"], "")


# --------------------------------------------------------------------------
# Gabarit commun
# --------------------------------------------------------------------------
# Catégories du menu principal, chacune avec ses sous-pages.
CATEGORIES = [
    ("Anime", [("index.html", "Cette semaine"), ("a-venir.html", "Prochains animes"),
               ("catalogue-anime.html", "Catalogue")]),
    ("Manga", [("manga.html", "Nouveautés au Japon")]),
    ("Manhwa", [("manhwa.html", "Nouveautés en français"), ("manhwa-en-cours.html", "Populaires en français"),
                ("catalogue-manhwa.html", "Catalogue VF")]),
    ("Watchlist", [("watchlist.html", "Ma watchlist")]),
]
CATEGORIE_GL = ("GL thaï & dramas", [("gl-dramas.html", "En ce moment")])


def avec_gl(cfg: dict) -> bool:
    return bool(cfg.get("sections", {}).get("gl_dramas"))


def version_fichiers() -> str:
    """Empreinte du CSS et du JS : change dès qu'ils changent, pour que les
    navigateurs (surtout sur téléphone) ne gardent pas une ancienne version."""
    import hashlib
    h = hashlib.sha1()
    for nom in ("style.css", "vus.js"):
        h.update((RACINE / "static" / nom).read_bytes())
    return h.hexdigest()[:8]


def bloc_avis(cfg: dict) -> str:
    """Encadré « Une idée pour améliorer le site ? » en bas de chaque page (Google Form)."""
    lien = url_sure(cfg["site"].get("formulaire_avis"))
    if not lien:
        return ""
    return f"""<section class="avis" aria-labelledby="titre-avis">
  <h2 id="titre-avis">{e(t("Une idée pour améliorer le site ?"))}</h2>
  <p>{e(t("Un bug, une catégorie qui manque, une plateforme à ajouter… Dites-le-nous, ça prend 30 secondes."))}</p>
  <a class="filtre bouton-avis" aria-pressed="true" href="{e(lien)}" target="_blank" rel="noopener">{e(t("Donner mon avis"))}</a>
</section>"""


def bloc_pub(cfg: dict, emplacement: str) -> str:
    pub = cfg["pub"]
    slot = pub.get("emplacements", {}).get(emplacement)
    if not (pub.get("actif") and pub.get("adsense_client") and slot):
        return ""
    return (
        f'<aside class="pub" aria-label="{e(t("Publicité"))}"><span class="pub-label">{e(t("Publicité"))}</span>'
        f'<ins class="adsbygoogle" style="display:block" data-ad-client="{e(pub["adsense_client"])}" '
        f'data-ad-slot="{e(slot)}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
        f"<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></aside>"
    )


def page(cfg: dict, fichier: str, titre_page: str, intro: str, contenu: str, maj: dt.datetime,
         titre_seo: str | None = None, image: str | None = None, tete: str = "") -> str:
    site = cfg["site"]
    titre_onglet = f'{titre_seo or titre_page} · {site["nom"]}'
    pub = cfg["pub"]
    script_pub = ""
    if pub.get("actif") and pub.get("adsense_client"):
        script_pub = (
            '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
            f'?client={e(pub["adsense_client"])}" crossorigin="anonymous"></script>'
        )
    categories = [(n, sp[:1] + PAGE_SAISON + sp[1:] if n == "Anime" else sp) for n, sp in CATEGORIES]
    categories += [CATEGORIE_GL] if avec_gl(cfg) and fr() else []
    code_gv = (cfg.get("stats") or {}).get("google_verification", "")
    if fichier == "index.html":
        site_ld = json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": site["nom"],
                              "url": site["url_base"] + "/"}, ensure_ascii=False)
        script_pub += f'<script type="application/ld+json">{site_ld}</script>'
    if code_gv and fichier == "index.html" and fr():
        script_pub += f'<meta name="google-site-verification" content="{e(code_gv)}">'
    code_gc = (cfg.get("stats") or {}).get("goatcounter", "")
    if code_gc and re.fullmatch(r"[a-z0-9-]+", code_gc):
        script_pub += (f'<script data-goatcounter="https://{code_gc}.goatcounter.com/count" '
                       'async src="https://gc.zgo.at/count.js"></script>')
    nav, sous_nav = "", ""
    for nom_cat, sous_pages in categories:
        active = any(f == fichier for f, _ in sous_pages) or (
            nom_cat == "Anime" and fichier.startswith("anime-"))
        nav += (f'<a href="{sous_pages[0][0]}"{" aria-current=true" if active else ""}>'
                f'{e(t(nom_cat))}</a>')
        if active:
            sous_nav = '<nav class="sous-nav" aria-label="' + e(t(nom_cat)) + '">' + "".join(
                f'<a href="{f}"{" aria-current=page" if f == fichier else ""}>'
                f'{e(lib if (f, lib) in PAGE_SAISON else t(lib))}</a>'
                for f, lib in sous_pages) + "</nav>"
    chemin = "" if fichier == "index.html" else fichier
    url = f'{site["url_base"]}/{info_langue()["dossier"]}{chemin}'
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l["html"]}" href="{e(site["url_base"])}/{l["dossier"]}{e(chemin)}">'
        for l in LANGUES_SITE.values()) + f'\n<link rel="alternate" hreflang="x-default" href="{e(site["url_base"])}/{e(chemin)}">'
    a = assets()
    autre_langue = (
        '<details class="langue"><summary aria-label="Langue / Language" title="Langue / Language">'
        f'<img src="{a}drapeau-{LANGUE}.svg" alt="" width="26" height="17"></summary>'
        '<ul class="menu-langues">' + "".join(
            f'<li><a href="{a}{l["dossier"]}{chemin or "index.html"}" hreflang="{l["html"]}" lang="{l["html"]}"'
            f'{" aria-current=true" if code == LANGUE else ""}>'
            f'<img src="{a}drapeau-{code}.svg" alt="" width="24" height="16">{l["nom_long"]}</a></li>'
            for code, l in LANGUES_SITE.items()) + "</ul></details>")
    if image:
        balises_image = (f'<meta property="og:image" content="{e(image)}">\n'
                         '<meta name="twitter:card" content="summary">')
    else:
        balises_image = (f'<meta property="og:image" content="{e(site["url_base"])}/apercu.png">\n'
                         '<meta property="og:image:width" content="1200">\n'
                         '<meta property="og:image:height" content="630">\n'
                         '<meta name="twitter:card" content="summary_large_image">')
    banniere = (f'<img class="banniere" src="{a}banniere.jpg" width="1120" height="500" alt="">\n  '
                if fichier == "index.html" else "")
    return f"""<!DOCTYPE html>
<html lang="{info_langue()["html"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre_onglet)}</title>
<meta name="description" content="{e(intro)}">
<link rel="canonical" href="{e(url)}">
{alternates}
<meta property="og:title" content="{e(titre_onglet)}">
<meta property="og:site_name" content="{e(site["nom"])}">
<meta property="og:description" content="{e(intro)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{info_langue()["locale"]}">
<meta property="og:url" content="{e(url)}">
{balises_image}
<link rel="icon" href="{a}favicon.ico" sizes="48x48">
<link rel="icon" href="{a}favicon-96.png" sizes="96x96" type="image/png">
<link rel="icon" href="{a}logo-192.png" sizes="192x192" type="image/png">
<link rel="icon" href="{a}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<meta name="theme-color" content="#6d28d9">
<link rel="stylesheet" href="{a}style.css?v={version_fichiers()}">
<script>try{{if(localStorage.getItem('koyomiasia-desc:'+location.pathname)==='0')document.documentElement.classList.add('sans-desc')}}catch(e){{}}</script>
{script_pub}
{tete}
</head>
<body>
<header class="entete">
  <a class="logo" href="index.html" aria-label="{e(site["nom"])} – {e(t("accueil"))}"><picture><source srcset="{a}logo-sombre.png" media="(prefers-color-scheme: dark)"><img src="{a}logo-clair.png" width="140" height="54" alt="{e(site["nom"])}"></picture></a>
  <nav class="categories">{nav}</nav>
  {autre_langue}
</header>
{sous_nav}
<main>
  {banniere}<h1>{e(titre_page)}</h1>
  {f'<p class="intro">{e(intro)}</p><button type="button" class="bascule-desc" aria-expanded="true">{e(t("Masquer la description"))}</button>' if intro else ""}
  {bloc_pub(cfg, "haut")}
  {contenu}
  {bloc_pub(cfg, "bas")}
</main>
{bloc_avis(cfg)}
<footer>
  <p>{pied_maj(maj)}</p>
  <p>{e(t("Nous ne renvoyons que vers des plateformes légales. Certains liens sont affiliés : nous pouvons toucher une commission, sans surcoût pour vous."))}</p>
  <p><a href="mentions-legales.html">{e(t("Mentions légales"))}</a> ·
  <a href="confidentialite.html">{e(t("Confidentialité et cookies"))}</a></p>
</footer>
{SCRIPT_FILTRES if 'class="filtres"' in contenu else ""}
<script src="{a}vus.js?v={version_fichiers()}" defer></script>
</body>
</html>
"""


def pied_maj(maj: dt.datetime) -> str:
    anilist_lien = '<a href="https://anilist.co" rel="noopener">AniList</a>'
    if not fr():
        return t("@pied").format(date=e(date_txt(maj.date())), heure=f"{maj:%H:%M}", anilist=anilist_lien)
    return (f"Mis à jour le {e(date_fr(maj.date()))} à {maj:%H:%M} (heure de Paris). "
            f"Données anime et manga : {anilist_lien} (site non officiel, sans lien avec AniList). "
            "Horaires de diffusion japonais convertis à l'heure de Paris ; la mise en ligne en France peut "
            "différer selon la plateforme.")


FORMATS_SAISON = {"TV", "TV_SHORT", "ONA"}


def nombre_saisons(media: dict) -> int:
    """Nombre de saisons (anime) ou de tomes (manga) quand on peut le savoir, sinon 0.
    Anime : 1 si la fiche n'a ni suite ni saison précédente en série ; sinon inconnu."""
    if media.get("type") == "MANGA":
        return media.get("volumes") or 0
    edges = (media.get("relations") or {}).get("edges")
    if edges is None:
        return 0
    for ed in edges:
        noeud = ed.get("node") or {}
        if ed.get("relationType") in ("SEQUEL", "PREQUEL") and noeud.get("type") == "ANIME" \
                and noeud.get("format") in FORMATS_SAISON:
            return 0
    return 1


def carte(plats: Plateformes, media: dict, details: list[str], liens: list | None = None,
          lien_fiche: bool = True) -> str:
    principal, second = titre(media)
    page_fiche = FICHES.get(media.get("id")) if lien_fiche else None
    titre_html = f'<a href="{e(page_fiche)}">{e(principal)}</a>' if page_fiche else e(principal)
    img = url_sure((media.get("coverImage") or {}).get("large"))
    couleur = (media.get("coverImage") or {}).get("color") or "#334"
    image = (
        f'<img src="{e(img)}" alt="" loading="lazy" width="90" height="128">' if img
        else f'<div class="sans-image" style="background:{e(couleur)}"></div>'
    )
    genres = [genre_txt(g) for g in (media.get("genres") or [])[:3]]
    if liens is None:
        liens = plats.depuis_anilist(media)
    fiche = url_sure(media.get("siteUrl"))
    cats = " ".join(categories_de(media))
    genre_media = "manga" if media.get("type") == "MANGA" or media.get("chapters") or media.get("format") in (
        "MANGA", "ONE_SHOT", "NOVEL") else "anime"
    if genre_media == "manga" and media.get("countryOfOrigin") == "KR":
        genre_media = "manhwa"
    vu = (f'<button type="button" class="vu" data-id="{media.get("id")}" data-titre="{e(principal)}" '
          f'data-img="{e(img or "")}" data-url="{e(fiche or "")}" data-type="{genre_media}" '
          f'data-total="{media.get("episodes") or media.get("chapters") or ""}" '
          f'data-saisons="{nombre_saisons(media) or ""}" '
          f'aria-pressed="false">+ Watchlist</button>') if media.get("id") else ""
    return f"""<article class="carte" data-cat="{e(cats)}">
  {image}
  <div class="infos">
    <h3>{titre_html}</h3>
    {f'<p class="second">{e(second)}</p>' if second else ""}
    <p class="details">{" · ".join(d if isinstance(d, Brut) else e(d) for d in details if d)}</p>
    {f'<p class="genres">{e(", ".join(genres))}</p>' if genres else ""}
    {plats.html_liens(liens)}
    <div class="bas-carte">{vu}{f'<a class="fiche" href="{e(fiche)}" rel="noopener" target="_blank">{e(t("Fiche AniList"))}</a>' if fiche else ""}</div>
  </div>
</article>"""


def encadre_plateformes(plats: Plateformes, cles: list[str]) -> str:
    liens = plats.html_liens([(c, None) for c in cles])
    return f'<section class="ou-regarder"><h2>{e(t("Où regarder légalement ?"))}</h2>{liens}</section>'


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def garder(media: dict, cfg: dict) -> bool:
    if not media or media.get("isAdult"):
        return False
    pays = cfg["anilist"].get("pays")
    return not pays or media.get("countryOfOrigin") in pays


def page_semaine(cfg, plats, donnees, tz, maj) -> str:
    par_jour: dict[dt.date, list] = {}
    for d in donnees["diffusions"]:
        if not garder(d.get("media"), cfg):
            continue
        quand = dt.datetime.fromtimestamp(d["airingAt"], tz)
        par_jour.setdefault(quand.date(), []).append((quand, d))

    aujourd_hui = maj.date()
    sommaire, sections = [], []
    for i, jour in enumerate(sorted(par_jour)):
        ident = f"j{jour:%Y%m%d}"
        relatif = "Aujourd'hui" if jour == aujourd_hui else "Hier" if jour == aujourd_hui - dt.timedelta(1) \
            else "Demain" if jour == aujourd_hui + dt.timedelta(1) else ""
        nom = t(relatif) if relatif else jour_txt(jour).capitalize()
        sommaire.append(f'<a href="#{ident}">{e(nom)} {jour.day}</a>')
        if relatif:
            titre_jour = f"{e(nom)} <small>{e(date_txt(jour))}</small>"
        else:
            titre_jour = e(cap(date_txt(jour)))
        cartes = []
        for quand, d in sorted(par_jour[jour], key=lambda x: (x[0], -(x[1]["media"].get("popularity") or 0))):
            m = d["media"]
            ep = f'{t("Épisode")} {d["episode"]}' + (f' / {m["episodes"]}' if m.get("episodes") else "")
            cartes.append(carte(plats, m, [heure(quand), ep, fmt(m.get("format"))]))
        sections.append(
            f'<section class="jour" id="{ident}"><h2>{titre_jour}</h2>'
            f'<div class="grille">{"".join(cartes)}</div></section>'
        )
        if i == 1:
            sections.append(bloc_pub(cfg, "milieu"))
    if not sections:
        sections = [f'<p class="vide">{e(t("Aucune diffusion trouvée pour cette période."))}</p>']
    if not fr():
        avertissement = f'<p class="avertissement">{t("@avertissement")}</p>'
    else:
        avertissement = (
            '<p class="avertissement"><strong>À savoir :</strong> les horaires sont ceux de la '
            'diffusion au Japon, convertis à <span class="tz">l’heure de Paris</span>. La <strong>VOSTFR</strong> arrive '
            "souvent le jour même ou quelques heures plus tard sur les plateformes françaises "
            "(Crunchyroll, ADN…). La <strong>VF</strong> sort en général plusieurs semaines après, "
            "et pas pour toutes les séries.</p>")
    presentes = {c for jour in par_jour.values() for _, d in jour for c in categories_de(d["media"])}
    contenu = (
        avertissement
        + barre_filtres(presentes)
        + f'<p class="titre-filtres">{e(t("Jours"))}</p>'
        + f'<nav class="jours">{"".join(sommaire)}</nav>'
        + "".join(sections)
        + encadre_plateformes(plats, plateformes_video())
    )
    return page(cfg, "index.html", t("Anime : les sorties de la semaine"),
                t("Tous les nouveaux épisodes d'anime jour par jour, à l'heure française, "
                  "avec les plateformes légales où les regarder."), contenu, maj,
                titre_seo=t("Calendrier anime : sorties et horaires de la semaine"))


# --------------------------------------------------------------------------
# Une page par anime (diffusés cette semaine ou annoncés)
# --------------------------------------------------------------------------
FICHES: dict[int, str] = {}  # id AniList -> nom de la page, rempli par fiches_anime()
STATUTS = {"RELEASING": "En cours de diffusion", "FINISHED": "Terminé", "NOT_YET_RELEASED": "Pas encore sorti",
           "HIATUS": "En pause", "CANCELLED": "Annulé"}


def slug(texte: str) -> str:
    t = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60].rstrip("-") or "anime"


def nom_fiche(media: dict) -> str:
    return f"anime-{slug(titre(media)[0])}-{media['id']}.html"


def fiches_anime(cfg, plats, donnees, tz, maj) -> dict[str, str]:
    medias: dict[int, dict] = {}
    episodes: dict[int, list] = {}
    for d in donnees["diffusions"]:
        m = d.get("media")
        if not garder(m, cfg) or not m.get("id"):
            continue
        medias.setdefault(m["id"], m)
        episodes.setdefault(m["id"], []).append((dt.datetime.fromtimestamp(d["airingAt"], tz), d["episode"]))
    for m in donnees.get("anime_a_venir", []) + (donnees.get("saison") or {}).get("medias", []):
        if garder(m, cfg) and m.get("id") and m.get("format") != "MUSIC":
            medias.setdefault(m["id"], m)
    # Fiches des animes qui ne sont plus diffusés cette semaine ni annoncés : gardées en ligne
    # (Google les a peut-être indexées), sans agenda puisque les horaires ne sont plus suivis.
    archives = set()
    for cle, a in (donnees.get("archive") or {}).items():
        m = a.get("media") or {}
        if m.get("id") and m["id"] not in medias and garder(m, cfg):
            medias[m["id"]] = m
            archives.add(m["id"])
    FICHES.clear()
    FICHES.update({i: nom_fiche(m) for i, m in medias.items()})
    pages, agendas = {}, {}
    for i, m in medias.items():
        evts = [] if i in archives else episodes_agenda(m, sorted(episodes.get(i, [])), tz, maj)
        if evts:
            agendas[FICHES[i][:-5] + ".ics"] = ics(cfg, m, evts, maj)
        pages[FICHES[i]] = fiche_anime(cfg, plats, m, sorted(episodes.get(i, [])), tz, maj, bool(evts))
    return pages, agendas



def maj_archive(cfg: dict, donnees: dict, archive: dict, maj: dt.datetime) -> dict:
    """Ajoute à l'archive des fiches les animes qui ont une fiche cette nuit (id -> media, date)."""
    archive = dict(archive)
    medias = [d.get("media") for d in donnees.get("diffusions", [])]
    medias += donnees.get("anime_a_venir", []) + (donnees.get("saison") or {}).get("medias", [])
    for m in medias:
        if m and m.get("id") and garder(m, cfg) and m.get("format") != "MUSIC":
            archive[str(m["id"])] = {"media": m, "vu": maj.date().isoformat()}
    return archive


def episodes_agenda(m: dict, eps: list, tz, maj: dt.datetime) -> list:
    """Épisodes à venir pour l'agenda : connus, puis estimés chaque semaine (3 de plus)."""
    connus = {n: q for q, n in eps if n}
    nae = m.get("nextAiringEpisode") or {}
    if nae.get("airingAt") and nae.get("episode"):
        connus.setdefault(nae["episode"], dt.datetime.fromtimestamp(nae["airingAt"], tz))
    if not connus:
        return []
    evts = [(q, n, False) for n, q in sorted(connus.items()) if q >= maj - dt.timedelta(days=1)]
    dernier_n = max(connus)
    dernier_q = connus[dernier_n]
    total = m.get("episodes")
    for k in range(1, 4):
        n = dernier_n + k
        if total and n > total:
            break
        evts.append((dernier_q + dt.timedelta(weeks=k), n, True))
    return evts


def _ics_texte(t: str) -> str:
    return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _ics_plier(ligne: str) -> str:
    """Coupe les lignes à 75 octets (RFC 5545)."""
    morceaux, courant = [], ""
    for car in ligne:
        limite = 75 if not morceaux else 74
        if len((courant + car).encode()) > limite:
            morceaux.append(courant)
            courant = ""
        courant += car
    morceaux.append(courant)
    return "\r\n ".join(morceaux)


def ics(cfg: dict, m: dict, evts: list, maj: dt.datetime) -> str:
    principal, _ = titre(m)
    url = f"{cfg['site']['url_base']}/{info_langue()['dossier']}{FICHES[m['id']]}"
    utc = dt.timezone.utc
    stamp = maj.astimezone(utc).strftime("%Y%m%dT%H%M%SZ")
    nom = _ics_texte(principal)
    lignes = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//KoyomiAsia//Calendrier anime//FR",
              "CALSCALE:GREGORIAN", "METHOD:PUBLISH", f"X-WR-CALNAME:{nom} · KoyomiAsia",
              "X-WR-TIMEZONE:Europe/Paris", "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H"]
    for q, n, estime in evts:
        desc = (t("Horaire estimé (même jour et même heure que l'épisode précédent), mis à jour chaque nuit. ")
                if estime else t("Diffusion au Japon, heure convertie automatiquement. ")) + url
        ep_txt = f"{t('épisode')} {n}"
        lignes += ["BEGIN:VEVENT", f"UID:anilist-{m['id']}-ep{n}@koyomiasia", f"DTSTAMP:{stamp}",
                   f"DTSTART:{q.astimezone(utc):%Y%m%dT%H%M%SZ}", "DURATION:PT30M",
                   f"SUMMARY:{nom} – {ep_txt}" + (f" ({t('estimé')})" if estime else ""),
                   f"DESCRIPTION:{_ics_texte(desc)}", f"URL:{url}",
                   "BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:-PT10M",
                   f"DESCRIPTION:{nom} – {ep_txt}", "END:VALARM", "END:VEVENT"]
    lignes.append("END:VCALENDAR")
    return "\r\n".join(_ics_plier(ligne) for ligne in lignes) + "\r\n"


def bloc_agenda(cfg: dict, fichier_ics: str) -> str:
    base = cfg["site"]["url_base"]
    webcal = "webcal://" + base.split("://", 1)[-1] + "/" + info_langue()["dossier"] + fichier_ics
    google = "https://calendar.google.com/calendar/render?cid=" + urllib.parse.quote(webcal, safe="")
    return (
        f'<section class="agenda"><h2>📅 {e(t("Ajouter à mon agenda"))}</h2>'
        f"<p>{e(t('Les prochains épisodes s’ajoutent à ton agenda, avec un rappel 10 minutes avant, et les horaires se mettent à jour tout seuls.'))}</p>"
        f'<p class="boutons-agenda"><a class="bouton-agenda" href="{e(google)}" rel="noopener" '
        f'target="_blank">{e(t("Google Agenda"))}</a>'
        f'<a class="bouton-agenda" href="{e(webcal)}">iPhone / Outlook</a>'
        f'<a class="bouton-agenda" href="{e(fichier_ics)}" download>{e(t("Fichier .ics"))}</a></p>'
        f'<p class="petit">{e(t("Le fichier .ics ajoute seulement les épisodes déjà connus, sans mise à jour automatique. Les épisodes « estimés » sont calculés d’après l’horaire de la semaine précédente."))}</p>'
        "</section>")


def page_saison(cfg, plats, saison: dict, maj) -> str:
    code, annee = saison["code"], saison["annee"]
    nom, mois = nom_saison(code)
    gardes = [m for m in saison.get("medias", []) if garder(m, cfg) and m.get("format") != "MUSIC"]
    cartes = []
    for m in gardes:
        _, _, debut = debut_anime(m, maj.tzinfo)
        nb = t("{n} épisodes").format(n=m["episodes"]) if m.get("episodes") else ""
        cartes.append(carte(plats, m, [debut_html(debut), fmt(m.get("format")), nb]))
    if not cartes:
        contenu = f'<p class="vide">{e(t("La liste de cette saison n’est pas encore disponible."))}</p>'
    else:
        contenu = (barre_filtres({c for m in gardes for c in categories_de(m)})
                   + f'<div class="grille">{"".join(cartes[:30])}</div>' + bloc_pub(cfg, "milieu")
                   + f'<div class="grille">{"".join(cartes[30:])}</div>')
    titre_saison = f"{nom} {annee}"
    if not fr():
        valeurs = {"saison": titre_saison, "Saison": cap(titre_saison), "n": len(cartes), "mois": mois}
        return page(cfg, fichier_saison(code, annee), t("@saison_titre").format(**valeurs),
                    t("@saison_intro").format(**valeurs),
                    contenu + encadre_plateformes(plats, plateformes_video()), maj,
                    titre_seo=t("@saison_seo").format(**valeurs))
    return page(cfg, fichier_saison(code, annee), f"Animes de l'{titre_saison}" if nom[0] in "aeéiouh"
                else f"Animes du {titre_saison}",
                f"Les {len(cartes)} nouveaux animes de la saison {titre_saison} ({mois}) : dates de sortie, "
                "nombre d'épisodes et plateformes légales pour les regarder en France, du plus attendu au moins attendu.",
                contenu + encadre_plateformes(plats, plateformes_video()), maj,
                titre_seo=f"Anime {titre_saison} : la liste des nouveaux animes de la saison")


def fiche_anime(cfg, plats, m: dict, eps: list, tz, maj: dt.datetime, agenda: bool = False) -> str:
    principal, second = titre(m)
    total = m.get("episodes")
    prochain = next(((q, n) for q, n in eps if q >= maj), None)
    nae = m.get("nextAiringEpisode") or {}
    if not prochain and nae.get("airingAt"):
        q = dt.datetime.fromtimestamp(nae["airingAt"], tz)
        if q >= maj:
            prochain = (q, nae.get("episode"))
    _, debut_txt, debut_aff = debut_anime(m, tz)
    format_txt = fmt(m.get("format"))
    statut = t(STATUTS.get(m.get("status"), ""))

    blocs = []
    if prochain:
        q, n = prochain
        ep = (f"{t('Épisode')} {n}" + (t(" sur {total}").format(total=total) if total else "")) if n \
            else t("Prochain épisode")
        blocs.append(
            f'<section class="prochain"><h2>{e(t("Prochain épisode"))}</h2><p class="gros">{e(ep)}</p>'
            f'<p><strong>{heure(q, complet=True)}</strong> ({tz_label()})</p></section>')
    elif m.get("status") == "NOT_YET_RELEASED":
        blocs.append(
            f'<section class="prochain"><h2>{e(t("Date de sortie au Japon"))}</h2><p class="gros">{e(cap(date_floue(m.get("startDate"))[1]))}</p>'
            f"<p>{e(t('L’heure exacte sera ajoutée dès qu’elle sera connue.'))}</p></section>")

    texte = []
    if prochain:
        q = prochain[0]
        if not fr():
            texte.append(t("@fiche_jour").format(titre=principal, jour=jour_txt(q.date()), heure=f"{q:%H:%M}"))
            texte.append(t("@fiche_vost"))
        else:
            texte.append(f"Les nouveaux épisodes de {principal} sortent au Japon le {JOURS[q.weekday()]} "
                         f"vers {q:%H:%M}, heure de Paris.")
            texte.append("La VOSTFR arrive en général le jour même ou quelques heures plus tard sur les "
                         "plateformes légales. La VF, quand elle existe, sort plusieurs semaines après.")
    liens = plats.depuis_anilist(m)
    if not liens:
        texte.append(t("Aucune plateforme légale n'est encore indiquée pour cette série. "
                       "Cette page sera mise à jour automatiquement dès qu'une diffusion sera annoncée."))
    if texte:
        blocs.append(f'<p class="texte-fiche">{e(" ".join(texte))}</p>')

    details = [format_txt, statut, t("{n} épisodes").format(n=total) if total else "",
               debut_html(debut_aff), pays_txt(m.get("countryOfOrigin"))]
    blocs.insert(0, f'<div class="grille fiche-carte">{carte(plats, m, details, liens, lien_fiche=False)}</div>')

    if eps:
        lignes = "".join(
            f'<tr{" class=passe" if q < maj else ""}><td>{e(t("Épisode"))} {n}</td>'
            f'<td>{e(cap(date_txt(q.date())))}</td><td>{heure(q)}</td></tr>' for q, n in eps)
        blocs.append(
            f'<section><h2>{e(t("Épisodes de la semaine"))}</h2><table class="episodes"><thead><tr><th>{e(t("Épisode"))}</th>'
            f'<th>Date</th><th>{e(t("Heure"))} ({tz_label()})</th></tr></thead><tbody>{lignes}</tbody></table></section>')
    if agenda:
        blocs.append(bloc_agenda(cfg, FICHES[m["id"]][:-5] + ".ics"))
    blocs.append(f'<p class="retour"><a href="index.html">← {e(t("Toutes les sorties de la semaine"))}</a> · '
                 f'<a href="a-venir.html">{e(t("Prochains animes"))}</a></p>')

    img = url_sure((m.get("coverImage") or {}).get("large"))
    donnees_ld = {"@context": "https://schema.org", "@type": "TVSeries", "name": principal,
                  "genre": [genre_txt(g) for g in (m.get("genres") or [])], "inLanguage": "ja"}
    if second:
        donnees_ld["alternateName"] = second
    if img:
        donnees_ld["image"] = img
    if total:
        donnees_ld["numberOfEpisodes"] = total
    d0, _ = date_floue(m.get("startDate"))
    sd = m.get("startDate") or {}
    if d0 and sd.get("month") and sd.get("day"):
        donnees_ld["startDate"] = d0.isoformat()
    ld = json.dumps(donnees_ld, ensure_ascii=False).replace("</", "<\\/")
    tete = f'<script type="application/ld+json">{ld}</script>'

    if not fr():
        cle = "@fiche_ep" if (prochain or eps) else "@fiche_date"
        titre_page = t(cle + "_titre").format(titre=principal, date=debut_txt)
        intro = t(cle + "_intro").format(titre=principal, date=debut_txt)
        titre_seo = t(cle + "_seo").format(titre=principal, date=debut_txt)
    elif prochain or eps:
        titre_page = f"{principal} : date et heure de sortie des épisodes"
        intro = (f"Quand sort le prochain épisode de {principal} ? Date et heure de diffusion en France "
                 "(heure de Paris) et plateformes légales pour le regarder en VOSTFR.")
        titre_seo = f"{principal} : heure de sortie de l'épisode en France"
    else:
        titre_page = f"{principal} : date de sortie"
        intro = (f"Date de sortie de l'anime {principal} ({debut_txt}) et plateformes légales pour le "
                 "regarder en France.")
        titre_seo = f"{principal} : date de sortie de l'anime"
    return page(cfg, FICHES[m["id"]], titre_page, intro, "".join(blocs), maj, titre_seo,
                image=img, tete=tete)


def liens_fr(plats: Plateformes, media: dict) -> list:
    """Uniquement les liens de lecture dans la langue de lecture de la page (français, sinon anglais)."""
    return [(cle, url) for cle, url, langue in plats.depuis_anilist(media, info_langue()["lecture"])
            if langue == info_langue()["lecture"]]


def page_liste(cfg, plats, medias, fichier, titre_page, intro, type_media, maj, encadre, titre_seo=None,
               fr_seul=False, recents_d_abord=False) -> str:
    items = []
    for m in medias:
        if not garder(m, cfg):
            continue
        if fr_seul and not liens_fr(plats, m):
            continue
        if type_media == "MANGA" and m.get("format") == "NOVEL":
            continue  # les light novels ne sont pas des mangas
        if type_media == "ANIME":
            quand, _, txt = debut_anime(m, maj.tzinfo)
        else:
            quand, txt = date_floue(m.get("startDate"))
        items.append((quand or dt.date.max, txt, m))
    items.sort(key=lambda x: (x[0], -(x[2].get("popularity") or 0)))
    if recents_d_abord:
        items.sort(key=lambda x: (x[0] == dt.date.max, -x[0].toordinal() if x[0] != dt.date.max else 0))

    par_mois: dict[str, list] = {}
    for quand, txt, m in items:
        cle = cap(mois_txt(quand.month, quand.year)) if quand != dt.date.max else t("Date à confirmer")
        details = [debut_html(txt), fmt(m.get("format")), pays_txt(m.get("countryOfOrigin"))]
        if type_media == "MANGA":
            details.append(t("En cours") if m.get("status") == "RELEASING" else "")
        par_mois.setdefault(cle, []).append(carte(plats, m, details, liens_fr(plats, m) if fr_seul else None))
    sections = [
        f'<section><h2>{e(mois)}</h2><div class="grille">{"".join(c)}</div></section>'
        for mois, c in par_mois.items()
    ] or [f'<p class="vide">{e(t("Rien de prévu pour le moment."))}</p>']
    milieu = len(sections) // 2
    sections.insert(milieu, bloc_pub(cfg, "milieu"))
    if items:
        sections.insert(0, barre_filtres({c for _, _, m in items for c in categories_de(m)}))
    return page(cfg, fichier, t(titre_page), t(intro), "".join(sections) + encadre, maj,
                t(titre_seo) if titre_seo else None)


def encadre_lecture(plats: Plateformes) -> str:
    choix = ("webtoon", "piccoma", "verytoon") if fr() else ("webtoon", "tapas", "tappytoon", "manta")
    cles = [c for c in choix if c in plats.par_cle]
    liens = plats.html_liens([(c, None) for c in cles])
    return f'<section class="ou-regarder"><h2>{e(t("Où lire des manhwas en français ?"))}</h2>{liens}</section>'


def page_catalogue_manhwa(cfg, plats, medias, maj) -> str:
    gardes = [m for m in medias if garder(m, cfg) and liens_fr(plats, m)]
    cartes = []
    for m in gardes:
        an = (m.get("startDate") or {}).get("year")
        etat = t({"RELEASING": "En cours", "FINISHED": "Terminé", "HIATUS": "En pause"}.get(m.get("status"), ""))
        details = [etat, t("depuis {an}").format(an=an) if an else "",
                   t("{n} chapitres").format(n=m["chapters"]) if m.get("chapters") else ""]
        cartes.append(carte(plats, m, details, liens_fr(plats, m)))
    if not cartes:
        contenu = f'<p class="vide">{e(t("Catalogue indisponible pour le moment."))}</p>'
    else:
        contenu = (barre_filtres({c for m in gardes for c in categories_de(m)})
                   + f'<div class="grille">{"".join(cartes[:30])}</div>' + bloc_pub(cfg, "milieu")
                   + f'<div class="grille">{"".join(cartes[30:])}</div>')
    return page(cfg, "catalogue-manhwa.html", t("Manhwa : le catalogue en français"),
                t("{n} manhwas qu'on peut lire légalement en français, en cours ou terminés, "
                  "classés par popularité. Cherchez un titre ou filtrez par catégorie.").format(n=len(cartes)),
                contenu + encadre_lecture(plats), maj,
                titre_seo=t("Catalogue manhwa VF : tous les webtoons à lire en français"))


def page_catalogue(cfg, plats, medias, maj) -> str:
    gardes = [m for m in medias if garder(m, cfg)]
    cartes = []
    for rang, m in enumerate(gardes, 1):
        _, txt = date_floue(m.get("startDate"))
        nb = t("{n} épisodes").format(n=m["episodes"]) if m.get("episodes") else ""
        details = [f"{t('n°')} {rang}", fmt(m.get("format")),
                   str((m.get("startDate") or {}).get("year") or ""), nb]
        cartes.append(carte(plats, m, details))
    if not cartes:
        contenu = f'<p class="vide">{e(t("Catalogue indisponible pour le moment."))}</p>'
    else:
        contenu = (barre_filtres({c for m in gardes for c in categories_de(m)})
                   + f'<div class="grille">{"".join(cartes[:30])}</div>' + bloc_pub(cfg, "milieu")
                   + f'<div class="grille">{"".join(cartes[30:])}</div>')
    return page(cfg, "catalogue-anime.html", t("Anime : le catalogue"),
                t("Les {n} animes les plus populaires de tous les temps, classés par popularité, "
                  "avec les plateformes légales où les regarder. Cherchez un titre ou filtrez par catégorie.").format(n=len(cartes)),
                contenu + encadre_plateformes(plats, plateformes_video()), maj,
                titre_seo=t("Catalogue anime : les plus populaires et où les regarder"))


def page_populaires(cfg, plats, medias, maj) -> str:
    cartes = []
    for rang, m in enumerate([m for m in medias if garder(m, cfg) and liens_fr(plats, m)], 1):
        _, txt = date_floue(m.get("startDate"))
        details = [f"{t('n°')} {rang}", t("depuis {an}").format(an=txt) if txt != t("date inconnue") else "",
                   t("{n} chapitres").format(n=m["chapters"]) if m.get("chapters") else ""]
        cartes.append(carte(plats, m, details, liens_fr(plats, m)))
    gardes = [m for m in medias if garder(m, cfg) and liens_fr(plats, m)]
    filtres = barre_filtres({c for m in gardes for c in categories_de(m)}) if gardes else ""
    contenu = filtres + (f'<div class="grille">{"".join(cartes[:24])}</div>' + bloc_pub(cfg, "milieu")
               + f'<div class="grille">{"".join(cartes[24:])}</div>') if cartes else \
        f'<p class="vide">{e(t("Liste indisponible pour le moment."))}</p>'
    return page(cfg, "manhwa-en-cours.html", t("Manhwa : les plus populaires, en français"),
                t("Les manhwas en cours de publication les plus suivis, classés par popularité, "
                  "uniquement ceux qu'on peut lire légalement en français."), contenu + encadre_lecture(plats), maj,
                titre_seo=t("Manhwas populaires à lire en français légalement"))


def charger_gl(chemin: Path, plats: Plateformes) -> list[dict]:
    with chemin.open("rb") as f:
        series = tomllib.load(f).get("serie", [])
    for s in series:
        if not s.get("titre"):
            raise ValueError(f"{chemin.name} : une série n'a pas de titre")
        for cle in s.get("plateformes", []):
            if cle not in plats.par_cle:
                raise ValueError(
                    f"{chemin.name} : « {s['titre']} » cite la plateforme « {cle} », absente de la "
                    "liste blanche de config/site.toml. Ajoutez-la là-bas si elle est légale."
                )
        for cle, url in (s.get("liens") or {}).items():
            if cle not in s.get("plateformes", []) or not url_sure(url):
                raise ValueError(f"{chemin.name} : « {s['titre']} », lien « {cle} » invalide")
        for champ in ("debut", "fin"):
            if champ in s and not isinstance(s[champ], dt.date):
                raise ValueError(f"{chemin.name} : « {s['titre']} », {champ} doit s'écrire AAAA-MM-JJ")
    return series


def page_gl(cfg, plats, series, maj) -> str:
    aujourd_hui = maj.date()
    en_cours, a_venir, finies = [], [], []
    for s in series:
        debut, fin = s.get("debut"), s.get("fin")
        if fin and fin < aujourd_hui - dt.timedelta(days=14):
            finies.append(s)
        elif debut and debut > aujourd_hui:
            a_venir.append(s)
        else:
            en_cours.append(s)

    def bloc(s):
        img = url_sure(s.get("image"))
        details = [s.get("pays", ""), s.get("genre", "")]
        if s.get("jour"):
            details.append(f'chaque {s["jour"]}' + (f' à {s["heure"]}' if s.get("heure") else ""))
        if s.get("episodes"):
            details.append(f'{s["episodes"]} épisodes')
        if s.get("debut"):
            details.append(f'début le {date_fr(s["debut"], avec_jour=False)}')
        liens = [(c, (s.get("liens") or {}).get(c)) for c in s.get("plateformes", [])]
        return f"""<article class="carte">
  {f'<img src="{e(img)}" alt="" loading="lazy" width="90" height="128">' if img else '<div class="sans-image"></div>'}
  <div class="infos">
    <h3>{e(s["titre"])}</h3>
    {f'<p class="second">{e(s["titre_original"])}</p>' if s.get("titre_original") else ""}
    <p class="details">{" · ".join(d if isinstance(d, Brut) else e(d) for d in details if d)}</p>
    {f'<p class="resume">{e(s["resume"])}</p>' if s.get("resume") else ""}
    {plats.html_liens(liens)}
  </div>
</article>"""

    sections = []
    for nom, liste in (("En cours de diffusion", en_cours), ("Bientôt", a_venir)):
        if liste:
            liste.sort(key=lambda s: s.get("debut") or dt.date.max)
            sections.append(f'<section><h2>{nom}</h2><div class="grille">{"".join(map(bloc, liste))}</div></section>')
    if not sections:
        sections.append('<p class="vide">Section en préparation : les premières séries arrivent bientôt.</p>')
    return page(cfg, "gl-dramas.html", "GL thaï & dramas asiatiques",
                "Les séries GL thaïlandaises et les dramas asiatiques à suivre, avec leurs jours "
                "de diffusion et les plateformes légales.",
                "".join(sections) + encadre_plateformes(plats, ["gagaoolala", "viki", "iqiyi", "wetv", "youtube"]),
                maj)


def page_texte(cfg, fichier, titre_page, corps, maj) -> str:
    return page(cfg, fichier, titre_page, "", f'<div class="texte">{corps}</div>', maj)


def mentions(cfg, maj) -> str:
    contact = cfg["site"].get("contact") or "[adresse de contact à compléter]"
    editeur = cfg["site"].get("editeur") or "[nom ou pseudonyme à compléter]"
    if not fr():
        return page_texte(cfg, "mentions-legales.html", t("Mentions légales"),
                          t("@mentions").format(editeur=e(editeur), contact=e(contact)), maj)
    return page_texte(cfg, "mentions-legales.html", "Mentions légales", f"""
<p><strong>Éditeur :</strong> {e(editeur)}. Contact : {e(contact)}.</p>
<p><strong>Hébergeur :</strong> GitHub Pages, GitHub, Inc., 88 Colin P. Kelly Jr. Street,
San Francisco, CA 94107, États-Unis.</p>
<p><strong>Données :</strong> les informations sur les animes et mangas proviennent de l'API
publique d'AniList. Ce site n'est ni affilié ni approuvé par AniList. Les titres, images et
marques appartiennent à leurs ayants droit.</p>
<p><strong>Liens :</strong> le site ne renvoie qu'à des plateformes de diffusion et de vente
légales. Certains liens sont des liens d'affiliation.</p>""", maj)


def confidentialite(cfg, maj) -> str:
    if not fr():
        return page_texte(cfg, "confidentialite.html", t("Confidentialité et cookies"), t("@confidentialite") + (
            t("@goatcounter") if (cfg.get("stats") or {}).get("goatcounter") else ""), maj)
    return page_texte(cfg, "confidentialite.html", "Confidentialité et cookies", """
<p>Ce site ne crée pas de compte et ne collecte aucune donnée personnelle de lui-même.</p>
<p>La watchlist est enregistrée uniquement dans votre navigateur (stockage local).
Elle n'est jamais envoyée à nos serveurs ni à personne d'autre. Vider les données du site
dans votre navigateur l'efface.</p>
<p>Si de la publicité est affichée, notre régie publicitaire (par exemple Google AdSense)
peut déposer des cookies pour mesurer l'audience et personnaliser les annonces. Ces cookies
ne sont déposés qu'avec votre accord, recueilli via le bandeau de consentement.
Vous pouvez retirer votre accord à tout moment depuis ce bandeau.</p>
<p>Les liens d'affiliation peuvent permettre à la plateforme de destination de savoir que
vous venez de ce site.</p>
<p>Les images des affiches sont chargées depuis les serveurs d'AniList.</p>""" + (
        "<p>Pour compter les visites, nous utilisons GoatCounter, un outil sans cookies qui ne "
        "collecte aucune donnée personnelle : il enregistre seulement la page vue, le site d'où vous "
        "venez, le type d'appareil et le pays, de façon anonyme.</p>"
        if (cfg.get("stats") or {}).get("goatcounter") else ""), maj)


# --------------------------------------------------------------------------
# Programme principal
# --------------------------------------------------------------------------
def recuperer(cfg: dict, maintenant: dt.datetime) -> dict:
    a = cfg["anilist"]
    debut = maintenant.replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(days=a["jours_passes"])
    fin = debut + dt.timedelta(days=a["jours_passes"] + a["jours_futurs"] + 1)
    aaaammjj = lambda d: int(d.strftime("%Y%m%d"))  # noqa: E731
    jour = maintenant.date()
    print("AniList : diffusions de la semaine…")
    diff = anilist.diffusions(int(debut.timestamp()), int(fin.timestamp()))
    print(f"  {len(diff)} épisodes")
    print("AniList : prochains animes…")
    av = anilist.nouveautes("ANIME", aaaammjj(jour), aaaammjj(jour + dt.timedelta(days=a["anime_a_venir_jours"])))
    print(f"  {len(av)} séries")
    code_s, annee_s = saison_affichee(jour)
    print(f"AniList : animes de la saison {code_s} {annee_s}…")
    sa = anilist.saison(code_s, annee_s)
    print(f"  {len(sa)} séries")
    print("AniList : catalogue des animes populaires…")
    cat = anilist.populaires("ANIME", max_pages=a.get("catalogue_pages", 10))
    print(f"  {len(cat)} séries")
    print("AniList : nouveaux mangas…")
    fenetre = (aaaammjj(jour - dt.timedelta(days=a["manga_jours_passes"])),
               aaaammjj(jour + dt.timedelta(days=a["manga_jours_futurs"])))
    ma = anilist.nouveautes("MANGA", *fenetre, pays="JP")
    print(f"  {len(ma)} séries")
    print("AniList : nouveaux manhwas…")
    mh = anilist.nouveautes("MANGA", aaaammjj(jour - dt.timedelta(days=a["manhwa_jours_passes"])),
                            fenetre[1], pays="KR", max_pages=14, recents_d_abord=True)
    print(f"  {len(mh)} séries")
    plats = Plateformes(cfg["plateformes"])
    par_mois: dict[str, int] = {}
    for m in mh:
        if liens_fr(plats, m):
            sd = m.get("startDate") or {}
            cle = f'{sd.get("year")}-{sd.get("month") or 0:02d}'
            par_mois[cle] = par_mois.get(cle, 0) + 1
    print("  lisibles en français, par mois de début :", dict(sorted(par_mois.items(), reverse=True)))
    print("AniList : catalogue des manhwas…")
    cm = anilist.populaires("MANGA", max_pages=a.get("catalogue_manhwa_pages", 20), pays="KR")
    print(f"  {len(cm)} séries, dont {sum(1 for m in cm if liens_fr(plats, m))} lisibles en français")
    print("AniList : manhwas populaires en cours…")
    mc = anilist.en_cours("MANGA", "KR", max_pages=4)
    print(f"  {len(mc)} séries")
    return {"genere_le": maintenant.isoformat(), "diffusions": diff, "anime_a_venir": av, "manga": ma,
            "manhwa": mh, "manhwa_en_cours": mc, "catalogue_anime": cat,
            "catalogue_manhwa": cm, "saison": {"code": code_s, "annee": annee_s, "medias": sa}}


def construire(cfg: dict, donnees: dict, series_gl: list, plats: Plateformes, sortie: Path, maj: dt.datetime):
    global LANGUE
    if sortie.exists():
        shutil.rmtree(sortie)
    sortie.mkdir(parents=True)
    urls = []
    total = 0
    for langue in LANGUES_SITE:
        LANGUE = langue
        dossier = sortie / info_langue()["dossier"]
        dossier.mkdir(exist_ok=True)
        pages, agendas = pages_langue(cfg, donnees, series_gl, plats, maj)
        for nom, contenu in pages.items():
            (dossier / nom).write_text(contenu, encoding="utf-8")
        for nom, contenu in agendas.items():
            (dossier / nom).write_bytes(contenu.encode("utf-8"))
        urls += [info_langue()["dossier"] + ("" if n == "index.html" else n) for n in pages]
        total += len(pages)
    LANGUE = "fr"
    for fichier in (RACINE / "static").iterdir():
        if fichier.is_file():
            shutil.copy(fichier, sortie / fichier.name)

    base = cfg["site"]["url_base"]
    plan = "".join(f"<url><loc>{e(base)}/{u}</loc><lastmod>{maj:%Y-%m-%d}</lastmod></url>" for u in urls)
    (sortie / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{plan}</urlset>\n', encoding="utf-8")
    (sortie / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    (sortie / ".nojekyll").write_text("")
    print(f"Site généré dans {sortie} ({total} pages en {len(LANGUES_SITE)} langues)")


def pages_langue(cfg: dict, donnees: dict, series_gl: list, plats: Plateformes, maj: dt.datetime):
    """Toutes les pages du site dans la langue en cours (LANGUE)."""
    tz = ZoneInfo(cfg["site"]["fuseau"])
    saison = donnees.get("saison") or {}
    PAGE_SAISON.clear()
    if saison.get("code") in SAISONS:
        PAGE_SAISON.append((fichier_saison(saison["code"], saison["annee"]),
                            f'{nom_saison(saison["code"])[0].capitalize()} {saison["annee"]}'))
    fiches, agendas = fiches_anime(cfg, plats, donnees, tz, maj)
    pages = {
        "index.html": page_semaine(cfg, plats, donnees, tz, maj),
        "a-venir.html": page_liste(
            cfg, plats, donnees["anime_a_venir"], "a-venir.html", "Anime : les prochaines séries",
            "Les nouvelles séries et saisons d'anime annoncées pour les trois prochains mois.",
            "ANIME", maj, encadre_plateformes(plats, plateformes_video()[:3]),
            titre_seo="Prochains animes : calendrier des nouvelles séries"),
        "catalogue-anime.html": page_catalogue(cfg, plats, donnees.get("catalogue_anime", []), maj),
        "manga.html": page_liste(
            cfg, plats, donnees["manga"], "manga.html", "Manga : les nouveautés au Japon",
            "Les nouvelles séries de manga qui démarrent au Japon ce mois-ci et le mois prochain. "
            "Les tomes français sortent en général plusieurs mois ou années plus tard.",
            "MANGA", maj, "", titre_seo="Calendrier manga : les nouvelles séries au Japon"),
        "manhwa.html": page_liste(
            cfg, plats, donnees.get("manhwa", []), "manhwa.html", "Manhwa : les nouveautés en français",
            "Les manhwas (webtoons coréens) lancés ces derniers mois et disponibles légalement en "
            "français, des plus récents aux plus anciens.",
            "MANGA", maj, encadre_lecture(plats), titre_seo="Nouveaux manhwas et webtoons à lire en français",
            fr_seul=True, recents_d_abord=True),
        "catalogue-manhwa.html": page_catalogue_manhwa(cfg, plats, donnees.get("catalogue_manhwa", []), maj),
        "manhwa-en-cours.html": page_populaires(cfg, plats, donnees.get("manhwa_en_cours", []), maj),
        "watchlist.html": page(cfg, "watchlist.html", t("Ma watchlist"),
            t("Cliquez sur « + Watchlist » sur une carte, ou ajoutez n'importe quel titre à la main : à voir, en cours (avec votre épisode) ou vu. "
              "Votre liste reste uniquement dans ce navigateur : pas de compte, rien n'est envoyé."),
            '<div id="liste-vus" data-categories="' + e(json.dumps(
                [[c, t(n)] for c, n, _, _ in CATEGORIES_ANIME], ensure_ascii=False)) + '">'
            f'<p class="vide">{e(t("Chargement…"))}</p></div>', maj),
        "mentions-legales.html": mentions(cfg, maj),
        "confidentialite.html": confidentialite(cfg, maj),
    }
    if avec_gl(cfg) and fr():
        pages["gl-dramas.html"] = page_gl(cfg, plats, series_gl, maj)
    if PAGE_SAISON:
        pages[PAGE_SAISON[0][0]] = page_saison(cfg, plats, saison, maj)
    pages.update(fiches)
    return pages, agendas


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--donnees", type=Path, help="générer depuis un fichier JSON sauvegardé")
    p.add_argument("--sauver", type=Path, help="enregistrer les données AniList récupérées")
    p.add_argument("--sortie", type=Path, default=RACINE / "dist")
    p.add_argument("--archive", type=Path, help="fichier JSON des fiches à garder en ligne (mis à jour)")
    p.add_argument("--maintenant", help="date/heure à simuler (ISO), pour les tests")
    args = p.parse_args(argv)

    with (RACINE / "config" / "site.toml").open("rb") as f:
        cfg = tomllib.load(f)
    tz = ZoneInfo(cfg["site"]["fuseau"])
    maj = dt.datetime.fromisoformat(args.maintenant).astimezone(tz) if args.maintenant else dt.datetime.now(tz)
    plats = Plateformes(cfg["plateformes"])
    series_gl = charger_gl(RACINE / "data" / "gl_dramas.toml", plats)

    if args.donnees:
        donnees = json.loads(args.donnees.read_text(encoding="utf-8"))
    else:
        donnees = recuperer(cfg, maj)
    if args.sauver:
        args.sauver.write_text(json.dumps(donnees, ensure_ascii=False), encoding="utf-8")
    if args.archive:
        ancienne = json.loads(args.archive.read_text(encoding="utf-8")) if args.archive.exists() else {}
        donnees["archive"] = maj_archive(cfg, donnees, ancienne, maj)
        args.archive.write_text(json.dumps(donnees["archive"], ensure_ascii=False), encoding="utf-8")

    construire(cfg, donnees, series_gl, plats, args.sortie, maj)


if __name__ == "__main__":
    main()

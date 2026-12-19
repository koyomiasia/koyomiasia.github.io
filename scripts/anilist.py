"""Petit client pour l'API GraphQL d'AniList (https://graphql.anilist.co).

Uniquement la bibliothèque standard Python : rien à installer.
Les requêtes sont volontairement peu nombreuses (quelques pages par nuit)
pour respecter la limite de débit et les conditions d'utilisation d'AniList
(pas de collecte massive de données).
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

API_URL = "https://graphql.anilist.co"
USER_AGENT = "calendrier-sorties-fr/1.0"

# Champs communs à toutes les fiches (anime ou manga).
MEDIA_FIELDS = """
  id
  type
  siteUrl
  isAdult
  format
  countryOfOrigin
  popularity
  genres
  tags { name rank isMediaSpoiler }
  episodes
  chapters
  volumes
  status
  startDate { year month day }
  nextAiringEpisode { airingAt episode }
  title { romaji english native }
  coverImage { large color }
  externalLinks { site url type language }
  relations { edges { relationType node { type format } } }
"""

AIRING_QUERY = """
query ($page: Int, $debut: Int, $fin: Int) {
  Page(page: $page, perPage: 50) {
    pageInfo { hasNextPage }
    airingSchedules(airingAt_greater: $debut, airingAt_lesser: $fin, sort: TIME) {
      airingAt
      episode
      media { %s }
    }
  }
}
""" % MEDIA_FIELDS

def _requete_media(filtres: str, arguments: str, tri: str = "POPULARITY_DESC") -> str:
    return """
query ($page: Int%s) {
  Page(page: $page, perPage: 50) {
    pageInfo { hasNextPage }
    media(%s, isAdult: false, sort: %s) { %s }
  }
}
""" % (arguments, filtres, tri, MEDIA_FIELDS)


MEDIA_QUERY = _requete_media(
    "type: $type, startDate_greater: $debut, startDate_lesser: $fin",
    ", $type: MediaType, $debut: FuzzyDateInt, $fin: FuzzyDateInt")
MEDIA_PAYS_QUERY = _requete_media(
    "type: $type, countryOfOrigin: $pays, startDate_greater: $debut, startDate_lesser: $fin",
    ", $type: MediaType, $pays: CountryCode, $debut: FuzzyDateInt, $fin: FuzzyDateInt")
# Du plus récent au plus ancien : sinon les séries toutes neuves, encore peu
# populaires, sont coupées par la limite de pages.
MEDIA_PAYS_RECENTS_QUERY = _requete_media(
    "type: $type, countryOfOrigin: $pays, startDate_greater: $debut, startDate_lesser: $fin",
    ", $type: MediaType, $pays: CountryCode, $debut: FuzzyDateInt, $fin: FuzzyDateInt",
    tri="START_DATE_DESC")
POPULAIRES_QUERY = _requete_media("type: $type", ", $type: MediaType")
POPULAIRES_PAYS_QUERY = _requete_media("type: $type, countryOfOrigin: $pays", ", $type: MediaType, $pays: CountryCode")
EN_COURS_QUERY = _requete_media(
    "type: $type, countryOfOrigin: $pays, status: RELEASING",
    ", $type: MediaType, $pays: CountryCode")


SAISON_QUERY = _requete_media("type: ANIME, season: $saison, seasonYear: $annee",
                              ", $saison: MediaSeason, $annee: Int")


class AniListError(RuntimeError):
    pass


def requete(query: str, variables: dict, *, essais: int = 4, pause: float = 2.1) -> dict:
    """Envoie une requête GraphQL et renvoie le champ `data`.

    Réessaie en cas de limite de débit (429) ou d'erreur serveur, en
    respectant l'en-tête Retry-After quand AniList le fournit.
    """
    corps = json.dumps({"query": query, "variables": variables}).encode()
    for tentative in range(essais + 1):
        req = urllib.request.Request(
            API_URL,
            data=corps,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": USER_AGENT,
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as rep:
                donnees = json.load(rep)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and tentative < essais:
                attente = int(e.headers.get("Retry-After") or 0) or 5 * 2**tentative
                print(f"  AniList HTTP {e.code}, nouvel essai dans {attente} s")
                time.sleep(attente)
                continue
            raise AniListError(f"HTTP {e.code} : {e.read()[:300]!r}") from e
        except urllib.error.URLError as e:
            if tentative < essais:
                time.sleep(5 * 2**tentative)
                continue
            raise AniListError(f"Réseau : {e}") from e

        if donnees.get("errors"):
            raise AniListError(json.dumps(donnees["errors"], ensure_ascii=False)[:500])
        time.sleep(pause)  # reste poli avec l'API
        return donnees["data"]
    raise AniListError("Nombre d'essais dépassé")


def _paginer(query: str, variables: dict, cle: str, max_pages: int) -> list:
    resultats = []
    for page in range(1, max_pages + 1):
        data = requete(query, {**variables, "page": page})["Page"]
        resultats.extend(data[cle])
        if not data["pageInfo"]["hasNextPage"]:
            break
    return resultats


def diffusions(debut_ts: int, fin_ts: int, max_pages: int = 12) -> list:
    """Épisodes d'anime diffusés entre deux horodatages Unix."""
    return _paginer(AIRING_QUERY, {"debut": debut_ts, "fin": fin_ts}, "airingSchedules", max_pages)


def nouveautes(type_media: str, debut: int, fin: int, pays: str | None = None, max_pages: int = 2,
               recents_d_abord: bool = False) -> list:
    """Séries (ANIME ou MANGA) qui commencent entre deux dates AAAAMMJJ,
    éventuellement limitées à un pays d'origine (JP, KR…)."""
    if pays:
        requete_ = MEDIA_PAYS_RECENTS_QUERY if recents_d_abord else MEDIA_PAYS_QUERY
        return _paginer(requete_, {"type": type_media, "pays": pays, "debut": debut, "fin": fin},
                        "media", max_pages)
    return _paginer(MEDIA_QUERY, {"type": type_media, "debut": debut, "fin": fin}, "media", max_pages)


def en_cours(type_media: str, pays: str, max_pages: int = 1) -> list:
    """Séries en cours de publication les plus populaires d'un pays."""
    return _paginer(EN_COURS_QUERY, {"type": type_media, "pays": pays}, "media", max_pages)


def populaires(type_media: str, max_pages: int = 10, pays: str | None = None) -> list:
    """Les séries les plus populaires de tous les temps (catalogue)."""
    if pays:
        return _paginer(POPULAIRES_PAYS_QUERY, {"type": type_media, "pays": pays}, "media", max_pages)
    return _paginer(POPULAIRES_QUERY, {"type": type_media}, "media", max_pages)


def saison(code: str, annee: int, max_pages: int = 4) -> list:
    """Animes d'une saison AniList (WINTER, SPRING, SUMMER, FALL), par popularité."""
    return _paginer(SAISON_QUERY, {"saison": code, "annee": annee}, "media", max_pages)

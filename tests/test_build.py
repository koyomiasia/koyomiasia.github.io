"""Tests hors ligne : génèrent le site depuis des données AniList d'exemple."""
import datetime as dt
import json
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import build  # noqa: E402


class TestSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dossier = Path(tempfile.mkdtemp())
        build.main(["--donnees", str(RACINE / "tests/fixtures/anilist.json"),
                    "--sortie", str(cls.dossier), "--maintenant", "2026-12-16T12:00:00+01:00"])
        cls.semaine = (cls.dossier / "index.html").read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dossier)

    def test_pages_generees(self):
        self.assertFalse((self.dossier / "gl-dramas.html").exists())
        self.assertNotIn("gl-dramas.html", self.semaine)
        for nom in ["index.html", "a-venir.html", "manga.html",
                    "mentions-legales.html", "confidentialite.html", "style.css",
                    "sitemap.xml", "robots.txt", "watchlist.html", "logo-icone.png", "logo-clair.png", "logo-sombre.png", "banniere.jpg", "apercu.png"]:
            self.assertTrue((self.dossier / nom).exists(), nom)

    def test_jours_et_heures_de_paris(self):
        self.assertIn("Aujourd&#x27;hui", self.semaine)
        self.assertIn("Hier", self.semaine)
        self.assertIn("mercredi 16 décembre 2026", self.semaine)
        self.assertIn("15:30", self.semaine)

    def test_filtres(self):
        self.assertNotIn("Serie Adulte", self.semaine)
        self.assertNotIn("Serie Hors Pays", self.semaine)
        self.assertIn("Serie Test Gamma", self.semaine)

    def test_pas_de_lien_pirate_ni_javascript(self):
        self.assertNotIn("pirate.example", self.semaine)
        self.assertNotIn("javascript:", self.semaine)
        self.assertNotIn("officiel.example", self.semaine)  # lien INFO, pas streaming

    def test_lien_francais_prefere(self):
        self.assertIn("crunchyroll.com/fr/series/X", self.semaine)
        self.assertNotIn('crunchyroll.com/series/X"', self.semaine)

    def test_echappement_html(self):
        self.assertIn("&lt;b&gt;Beta&lt;/b&gt;", self.semaine)

    def test_pas_de_pub_quand_inactive(self):
        self.assertNotIn("adsbygoogle", self.semaine)

    def test_gl_vide(self):
        cfg = tomllib.load((RACINE / "config/site.toml").open("rb"))
        plats = build.Plateformes(cfg["plateformes"])
        gl = build.page_gl(cfg, plats, [], dt.datetime(2026, 12, 16, 12))
        self.assertIn("Section en préparation", gl)

    def test_manhwa(self):
        mh = (self.dossier / "manhwa.html").read_text(encoding="utf-8")
        self.assertIn("Manhwa Nouveau", mh)
        self.assertIn("webtoons.com/fr/x", mh)
        self.assertNotIn("webtoons.com/en/x", mh)
        self.assertNotIn("tapas.io/series", mh)  # lien anglais masqué
        pop = (self.dossier / "manhwa-en-cours.html").read_text(encoding="utf-8")
        self.assertNotIn("Manhwa Deux", pop)  # aucun lien français
        self.assertNotIn("Manhwa Populaire", pop)  # lien anglais seulement

    def test_categories(self):
        self.assertIn('data-filtre="isekai"', self.semaine)
        self.assertIn('data-filtre="yaoi"', self.semaine)
        self.assertNotIn('data-filtre="shojo"', self.semaine)  # rang de tag trop faible
        self.assertIn('data-filtre="donghua"', self.semaine)    # série chinoise (Gamma)
        self.assertIn("isekai action", self.semaine)
        self.assertIn("aria-pressed", self.semaine)
        for nom in ("manga.html", "manhwa.html", "index.html"):
            contenu = (self.dossier / nom).read_text(encoding="utf-8")
            self.assertIn('class="filtres"', contenu, nom)
            self.assertEqual(contenu.count('id="recherche"'), 1, nom)

    def test_deja_vus(self):
        self.assertIn('class="vu" data-id="1"', self.semaine)
        self.assertIn('data-type="anime"', self.semaine)
        self.assertIn('vus.js', self.semaine)
        self.assertTrue((self.dossier / "watchlist.html").exists())
        self.assertTrue((self.dossier / "vus.js").exists())
        manga = (self.dossier / "manga.html").read_text(encoding="utf-8")
        self.assertIn('data-type="manga"', manga)
        manhwa = (self.dossier / "manhwa.html").read_text(encoding="utf-8")
        self.assertIn('data-type="manhwa"', manhwa)

    def test_catalogue_manhwa(self):
        cat = (self.dossier / "catalogue-manhwa.html").read_text(encoding="utf-8")
        self.assertIn("Manhwa Nouveau", cat)
        self.assertNotIn("Manhwa Deux", cat)
        self.assertIn('id="recherche"', cat)

    def test_avis(self):
        self.assertIn("Une idée pour améliorer le site ?", self.semaine)
        self.assertIn("docs.google.com/forms/d/e/1FAIpQLSeAABRQUv2v1bTznhrrxOuXrzXYCzbda6mbnGK5m7WFNejS6Q/viewform", self.semaine)

    def test_catalogue(self):
        cat = (self.dossier / "catalogue-anime.html").read_text(encoding="utf-8")
        self.assertIn('id="recherche"', cat)
        self.assertIn("Serie Test Alpha", cat)
        self.assertIn("n° 2", cat)
        self.assertIn("catalogue-anime.html", self.semaine)

    def test_fiches_anime(self):
        gamma = self.dossier / "anime-serie-test-gamma-4.html"
        self.assertTrue(gamma.exists())
        html_g = gamma.read_text(encoding="utf-8")
        self.assertIn("date et heure de sortie des épisodes", html_g)
        self.assertIn("heure de Paris", html_g)
        self.assertIn('"@type": "TVSeries"', html_g)
        self.assertIn('href="anime-serie-test-gamma-4.html"', self.semaine)
        self.assertFalse(list(self.dossier.glob("anime-serie-adulte-*")))
        self.assertFalse(list(self.dossier.glob("anime-serie-hors-pays-*")))
        self.assertTrue((self.dossier / "anime-nouvel-anime-janvier-10.html").exists())
        plan = (self.dossier / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("anime-serie-test-gamma-4.html", plan)
        self.assertIn("&lt;b&gt;Beta&lt;/b&gt;", (self.dossier / "anime-serie-test-b-beta-b-2.html").read_text(encoding="utf-8"))

    def test_page_saison_et_agenda(self):
        saison = self.dossier / "anime-hiver-2027.html"
        self.assertTrue(saison.exists())
        html_s = saison.read_text(encoding="utf-8")
        self.assertIn("Animes de l&#x27;hiver 2027", html_s)
        self.assertIn("Anime Hiver Test", html_s)
        self.assertIn('href="anime-hiver-2027.html"', self.semaine)
        self.assertTrue((self.dossier / "anime-anime-hiver-test-20.html").exists())
        ics = (self.dossier / "anime-serie-test-gamma-4.ics").read_bytes().decode("utf-8")
        self.assertIn("BEGIN:VCALENDAR", ics)
        self.assertIn("DTSTART:20261217T170000Z", ics)
        self.assertIn("épisode 6 (estimé)", ics)
        self.assertTrue(all(len(l.encode()) <= 75 for l in ics.split("\r\n")))
        gamma = (self.dossier / "anime-serie-test-gamma-4.html").read_text(encoding="utf-8")
        self.assertIn("calendar.google.com/calendar/render?cid=webcal%3A%2F%2F", gamma)
        self.assertNotIn(".ics", (self.dossier / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertIn("https://koyomiasia.goatcounter.com/count", self.semaine)

    def test_version_anglaise(self):
        en = (self.dossier / "en" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<html lang="en">', en)
        self.assertIn("Anime release schedule this week", en)
        self.assertIn('href="../style.css', en)
        self.assertIn('hreflang="fr"', en)
        self.assertIn('href="en/index.html"', self.semaine)
        self.assertIn("Wednesday, December 16, 2026", en)
        for fr in ("Épisode", "Où regarder", "Mentions légales", "Catégories", "heure de Paris"):
            self.assertNotIn(fr, en, fr)
        self.assertEqual(set(), build.MANQUANTES)
        for nom in ("en/anime-serie-test-gamma-4.html", "en/anime-hiver-2027.html", "en/watchlist.html",
                    "en/mentions-legales.html", "en/anime-serie-test-gamma-4.ics"):
            self.assertTrue((self.dossier / nom).exists(), nom)
        self.assertIn("Next episode", (self.dossier / "en/anime-serie-test-gamma-4.html").read_text(encoding="utf-8"))
        self.assertIn("en/anime-serie-test-gamma-4.html", (self.dossier / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertIn('<time class="h" datetime="2026-12-17T18:00:00+01:00">18:00</time>', self.semaine)

    def test_chinois_et_neerlandais(self):
        zh = (self.dossier / "zh" / "index.html").read_text(encoding="utf-8")
        nl = (self.dossier / "nl" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<html lang="zh-Hant">', zh)
        self.assertIn("本週動畫播出時間表", zh)
        self.assertIn("2026年12月16日 星期三", zh)
        self.assertIn('<html lang="nl">', nl)
        self.assertIn("Anime-releases van deze week", nl)
        self.assertIn("woensdag 16 december 2026", nl)
        for page in (zh, nl):
            for fr in ("Épisode", "Où regarder", "Mentions légales", "Catégories", "heure de Paris"):
                self.assertNotIn(fr, page, fr)
        for nom in ("zh/anime-serie-test-gamma-4.html", "nl/anime-hiver-2027.html", "zh/watchlist.html",
                    "nl/mentions-legales.html"):
            self.assertTrue((self.dossier / nom).exists(), nom)
        # Menu déroulant des langues, français sélectionné par défaut sur la version française
        self.assertIn('<details class="langue">', self.semaine)
        self.assertIn('<img src="drapeau-fr.svg" alt="" width="26" height="17"></summary>', self.semaine)
        self.assertIn('<a href="index.html" hreflang="fr" lang="fr" aria-current=true>', self.semaine)
        self.assertIn('<a href="../zh/index.html" hreflang="zh-Hant" lang="zh-Hant" aria-current=true>', zh)

    def test_espagnol_portugais_allemand_indonesien(self):
        attendu = {"es": ("miércoles, 16 de diciembre de 2026", "Anime: los estrenos de la semana"),
                   "pt": ("quarta-feira, 16 de dezembro de 2026", "Animes: os lançamentos da semana"),
                   "de": ("Mittwoch, 16. Dezember 2026", "Anime: die Neuerscheinungen der Woche"),
                   "id": ("Rabu 16 Desember 2026", "Anime: jadwal rilis minggu ini")}
        for code, (date, titre) in attendu.items():
            page = (self.dossier / code / "index.html").read_text(encoding="utf-8")
            self.assertIn(date, page, code)
            self.assertIn(titre, page, code)
            self.assertNotIn("Où regarder", page, code)
            self.assertTrue((self.dossier / code / "anime-hiver-2027.html").exists(), code)
            self.assertIn(f'drapeau-{code}.svg', self.semaine)

    def test_date_debut_heure_de_paris(self):
        # Mardi 19/01/2027 0h00 au Japon = lundi 18/01 16h00 à Paris : AniList note le 19.
        tz = build.ZoneInfo("Europe/Paris")
        m = {"startDate": {"year": 2027, "month": 1, "day": 19},
             "nextAiringEpisode": {"episode": 1, "airingAt": 1800284400}}
        build.LANGUE = "fr"
        d, txt, aff = build.debut_anime(m, tz)
        self.assertEqual(build.dt.date(2027, 1, 18), d)
        self.assertIn('<time class="d" datetime="2027-01-18T16:00:00+01:00">18 janvier 2027</time>', aff)
        sans_heure = {"startDate": {"year": 2027, "month": 1, "day": 19}}
        self.assertEqual("19 janvier 2027 (date au Japon)", build.debut_anime(sans_heure, tz)[2])

    def test_archive_des_fiches(self):
        # Un anime qui n'est plus diffusé garde sa fiche (sans agenda) grâce à l'archive.
        dossier = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, dossier)
        archive = dossier / "archive.json"
        ancien = {"id": 999, "title": {"romaji": "Ancienne Serie", "english": None}, "format": "TV",
                  "status": "FINISHED", "startDate": {"year": 2026, "month": 4, "day": 5}, "episodes": 12,
                  "genres": ["Action"], "tags": [], "externalLinks": [], "countryOfOrigin": "JP",
                  "isAdult": False, "nextAiringEpisode": None}
        archive.write_text(json.dumps({"999": {"media": ancien, "vu": "2026-06-01"}}), encoding="utf-8")
        build.main(["--donnees", str(RACINE / "tests/fixtures/anilist.json"), "--sortie", str(dossier / "site"),
                    "--maintenant", "2026-12-16T12:00:00+01:00", "--archive", str(archive)])
        self.assertTrue((dossier / "site/anime-ancienne-serie-999.html").exists())
        self.assertTrue((dossier / "site/en/anime-ancienne-serie-999.html").exists())
        self.assertFalse((dossier / "site/anime-ancienne-serie-999.ics").exists())
        self.assertIn("anime-ancienne-serie-999.html", (dossier / "site/sitemap.xml").read_text(encoding="utf-8"))
        maj = json.loads(archive.read_text(encoding="utf-8"))
        self.assertIn("999", maj)
        self.assertEqual("2026-12-16", maj["4"]["vu"])  # les fiches de la semaine y entrent

    def test_dates_incompletes(self):
        av = (self.dossier / "a-venir.html").read_text(encoding="utf-8")
        self.assertIn("février 2027", av)


class TestGl(unittest.TestCase):
    def setUp(self):
        with (RACINE / "config/site.toml").open("rb") as f:
            self.plats = build.Plateformes(tomllib.load(f)["plateformes"])

    def _ecrire(self, texte):
        f = Path(tempfile.mkstemp(suffix=".toml")[1])
        f.write_text(texte, encoding="utf-8")
        self.addCleanup(f.unlink)
        return f

    def test_plateforme_inconnue_refusee(self):
        f = self._ecrire('[[serie]]\ntitre = "X"\nplateformes = ["sitepirate"]\n')
        with self.assertRaisesRegex(ValueError, "liste blanche"):
            build.charger_gl(f, self.plats)

    def test_serie_valide(self):
        f = self._ecrire('[[serie]]\ntitre = "Série GL"\npays = "Thaïlande"\ngenre = "GL"\n'
                         'debut = 2027-01-09\njour = "samedi"\nheure = "15:00"\n'
                         'plateformes = ["youtube"]\nliens = { youtube = "https://www.youtube.com/@x" }\n')
        series = build.charger_gl(f, self.plats)
        cfg = tomllib.load((RACINE / "config/site.toml").open("rb"))
        html = build.page_gl(cfg, self.plats, series, dt.datetime(2026, 12, 16, 12))
        self.assertIn("Bientôt", html)
        self.assertIn("chaque samedi à 15:00", html)
        self.assertIn("https://www.youtube.com/@x", html)

    def test_pub_active(self):
        cfg = tomllib.load((RACINE / "config/site.toml").open("rb"))
        cfg["pub"] = {"actif": True, "adsense_client": "ca-pub-1", "emplacements": {"haut": "123"}}
        self.assertIn('data-ad-slot="123"', build.bloc_pub(cfg, "haut"))
        self.assertEqual("", build.bloc_pub(cfg, "bas"))


if __name__ == "__main__":
    unittest.main()

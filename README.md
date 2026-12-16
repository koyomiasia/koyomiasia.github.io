# KoyomiAsia : calendrier des sorties anime & manga (site en français)

Site statique régénéré chaque nuit par GitHub Actions à partir de l'API GraphQL
d'AniList, publié gratuitement sur GitHub Pages.

## Pages

| Page | Contenu | Source |
|---|---|---|
| `index.html` | Épisodes d'anime d'hier à J+7, jour par jour, heure de Paris | AniList (auto) |
| `a-venir.html` | Nouveaux animes qui démarrent dans les 90 jours | AniList (auto) |
| `manga.html` | Nouvelles séries manga au Japon (±30 jours) | AniList (auto) |
| `manhwa.html`, `manhwa-en-cours.html` | Nouveaux manhwas, manhwas populaires en cours, liens de lecture légale (VF en priorité) | AniList (auto) |
| `gl-dramas.html` | GL thaï et dramas (**désactivée** : `gl_dramas = true` dans `[sections]` pour l'activer) | `data/gl_dramas.toml` (à la main) |
| `mentions-legales.html`, `confidentialite.html` | Pages légales (à compléter) | |

## Fichiers à modifier à la main

- `config/site.toml` : nom du site, adresse, réglages pub, **liste blanche des
  plateformes légales** et liens d'affiliation.
- `data/gl_dramas.toml` : la section GL/dramas. Un bloc `[[serie]]` par série
  (modèle commenté dans le fichier). Modifiable directement sur github.com
  (icône crayon) : le site se régénère tout seul après l'enregistrement.

## Garde-fous

- Seuls les liens `STREAMING` d'AniList dont la plateforme figure dans la liste
  blanche sont affichés. Tout autre site est ignoré.
- Dans `gl_dramas.toml`, une plateforme absente de la liste blanche fait
  échouer la génération (le site en ligne reste alors inchangé).
- Contenus « adultes » d'AniList exclus.
- Liens affiliés marqués `rel="sponsored"`, mention d'affiliation en pied de page.

## Mise en ligne (une seule fois)

1. Créer un dépôt GitHub (public pour GitHub Pages gratuit) et y pousser ces fichiers.
2. Settings > Pages > Source : **GitHub Actions**.
3. Actions > « Générer et publier le site » > **Run workflow**.
4. Mettre l'adresse obtenue dans `url_base` de `config/site.toml`.

## Lancer en local

```bash
python3 scripts/build.py                      # interroge AniList, écrit dist/
python3 scripts/build.py --donnees tests/fixtures/anilist.json   # hors ligne
python3 -m unittest discover -s tests
```

Python 3.11+ uniquement, aucune dépendance.

## Conditions AniList (vérifiées le 16/12/2026)

<https://anilist.gitbook.io/anilist-apiv2-docs/docs/guide/terms-of-use>
- Gratuit en usage commercial sous 150 $ de revenus par mois, sans autorisation
  à demander. Au-delà : licence commerciale (contact@anilist.co).
- Interdit : servir de stockage/sauvegarde, collecte massive. Le script fait
  une dizaine de requêtes par nuit, avec une pause entre chacune.
- Interdit : service concurrent de même nature (gestionnaire de listes).
- Le nom du site ne doit pas être « AniList » / « AniChart » seul.

## Publicité

Mettre `actif = true` et les identifiants dans `[pub]` de `config/site.toml`.
En Europe, Google AdSense exige un bandeau de consentement certifié (CMP) :
celui de Google (« Confidentialité et messages » dans AdSense) est gratuit et
s'active sans toucher au code.

"""Traductions anglaises des textes du site (clé = texte français exact utilisé dans build.py)."""

JOURS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MOIS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
           "October", "November", "December"]
SAISONS_EN = {"WINTER": ("winter", "January to March"), "SPRING": ("spring", "April to June"),
              "SUMMER": ("summer", "July to September"), "FALL": ("fall", "October to December")}

EN = {
    # Menus
    "Anime": "Anime", "Manga": "Manga", "Manhwa": "Manhwa", "Watchlist": "Watchlist",
    "Cette semaine": "This week", "Prochains animes": "Upcoming anime", "Catalogue": "Catalog",
    "Nouveautés au Japon": "New in Japan", "Nouveautés en français": "New in English",
    "Populaires en français": "Popular in English", "Catalogue VF": "Catalog", "Ma watchlist": "My watchlist",
    "accueil": "home", "Masquer la description": "Hide description",
    "Mentions légales": "Legal notice", "Confidentialité et cookies": "Privacy and cookies",
    "Nous ne renvoyons que vers des plateformes légales. Certains liens sont affiliés : nous pouvons toucher "
    "une commission, sans surcoût pour vous.":
        "We only link to legal platforms. Some links are affiliate links: we may earn a commission at no "
        "extra cost to you.",
    "Une idée pour améliorer le site ?": "An idea to improve the site?",
    "Un bug, une catégorie qui manque, une plateforme à ajouter… Dites-le-nous, ça prend 30 secondes.":
        "A bug, a missing category, a platform to add… Tell us, it takes 30 seconds.",
    "Donner mon avis": "Give feedback", "Publicité": "Advertisement",
    # Filtres
    "Tous": "All", "Rechercher un titre…": "Search a title…", "Rechercher un titre": "Search a title",
    "Catégories": "Categories", "Filtrer par catégorie": "Filter by category",
    "Aucun résultat sur cette page.": "No results on this page.", "Jours": "Days",
    "Isekai": "Isekai", "Shōnen": "Shōnen", "Shōjo": "Shōjo", "Seinen": "Seinen", "Josei": "Josei",
    "Yuri (GL)": "Yuri (GL)", "Yaoi (BL)": "Yaoi (BL)", "Action": "Action", "Aventure": "Adventure",
    "Comédie": "Comedy", "Romance": "Romance", "Fantasy": "Fantasy", "Tranche de vie": "Slice of life",
    "Science-fiction": "Sci-fi", "Mystère": "Mystery", "Horreur": "Horror", "Sport": "Sports",
    "Mecha": "Mecha", "Donghua (chinois)": "Donghua (Chinese)",
    # Formats, statuts, pays
    "Série TV": "TV series", "Format court": "TV short", "Film": "Movie", "Spécial": "Special",
    "OAV": "OVA", "ONA (web)": "ONA (web)", "Clip": "Music video", "Light novel": "Light novel",
    "One-shot": "One-shot",
    "En cours de diffusion": "Airing", "Terminé": "Finished", "Pas encore sorti": "Not yet released",
    "En pause": "On hiatus", "Annulé": "Cancelled", "En cours": "Ongoing",
    "Japon": "Japan", "Chine": "China", "Corée du Sud": "South Korea", "Taïwan": "Taiwan",
    # Dates et détails
    "Aujourd'hui": "Today", "Hier": "Yesterday", "Demain": "Tomorrow",
    "date inconnue": "unknown date", "Date à confirmer": "Date to be confirmed",
    "Début : {d}": "Starts: {d}", "{n} épisodes": "{n} episodes", "{n} chapitres": "{n} chapters",
    "depuis {an}": "since {an}", "n°": "#", "Épisode": "Episode", "épisode": "episode", "estimé": "estimated",
    " sur {total}": " of {total}", "Heure": "Time", "heure de Paris": "Paris time",
    "Fiche AniList": "AniList page", "Où regarder légalement ?": "Where to watch legally?",
    "Où lire des manhwas en français ?": "Where to read manhwa legally?",
    # Page semaine
    "Anime : les sorties de la semaine": "Anime release schedule this week",
    "Tous les nouveaux épisodes d'anime jour par jour, à l'heure française, avec les plateformes légales où "
    "les regarder.":
        "Every new anime episode day by day, converted to your time zone, with the legal platforms to "
        "watch them.",
    "Calendrier anime : sorties et horaires de la semaine": "Anime calendar: this week's releases and times",
    "Aucune diffusion trouvée pour cette période.": "No broadcasts found for this period.",
    # Pages d'anime et agenda
    "Prochain épisode": "Next episode", "Date de sortie au Japon": "Release date in Japan",
    "L’heure exacte sera ajoutée dès qu’elle sera connue.": "The exact time will be added as soon as it is known.",
    "Aucune plateforme légale n'est encore indiquée pour cette série. Cette page sera mise à jour "
    "automatiquement dès qu'une diffusion sera annoncée.":
        "No legal platform is listed for this series yet. This page will update automatically as soon as a "
        "release is announced.",
    "Épisodes de la semaine": "This week's episodes",
    "Toutes les sorties de la semaine": "All of this week's releases",
    "Ajouter à mon agenda": "Add to my calendar",
    "Les prochains épisodes s’ajoutent à ton agenda, avec un rappel 10 minutes avant, et les horaires se "
    "mettent à jour tout seuls.":
        "Upcoming episodes are added to your calendar with a reminder 10 minutes before, and times update "
        "automatically.",
    "Google Agenda": "Google Calendar", "Fichier .ics": ".ics file",
    "Le fichier .ics ajoute seulement les épisodes déjà connus, sans mise à jour automatique. Les épisodes "
    "« estimés » sont calculés d’après l’horaire de la semaine précédente.":
        "The .ics file only adds episodes already known, without automatic updates. “Estimated” episodes "
        "are based on the previous week's time.",
    "Horaire estimé (même jour et même heure que l'épisode précédent), mis à jour chaque nuit. ":
        "Estimated time (same day and time as the previous episode), updated every night. ",
    "Diffusion au Japon, heure convertie automatiquement. ": "Broadcast in Japan, time converted automatically. ",
    "La liste de cette saison n’est pas encore disponible.": "This season's list is not available yet.",
    # Listes
    "Anime : les prochaines séries": "Upcoming anime series",
    "Les nouvelles séries et saisons d'anime annoncées pour les trois prochains mois.":
        "New anime series and seasons announced for the next three months.",
    "Prochains animes : calendrier des nouvelles séries": "Upcoming anime: calendar of new series",
    "Rien de prévu pour le moment.": "Nothing scheduled for now.",
    "Anime : le catalogue": "Anime catalog",
    "Les {n} animes les plus populaires de tous les temps, classés par popularité, avec les plateformes "
    "légales où les regarder. Cherchez un titre ou filtrez par catégorie.":
        "The {n} most popular anime of all time, ranked by popularity, with the legal platforms to watch "
        "them. Search a title or filter by category.",
    "Catalogue anime : les plus populaires et où les regarder": "Anime catalog: the most popular and where to watch them",
    "Catalogue indisponible pour le moment.": "Catalog unavailable for now.",
    "Liste indisponible pour le moment.": "List unavailable for now.",
    "Manga : les nouveautés au Japon": "Manga: new series in Japan",
    "Les nouvelles séries de manga qui démarrent au Japon ce mois-ci et le mois prochain. Les tomes français "
    "sortent en général plusieurs mois ou années plus tard.":
        "New manga series starting in Japan this month and next. English volumes usually come out months "
        "or years later.",
    "Calendrier manga : les nouvelles séries au Japon": "Manga calendar: new series in Japan",
    "Manhwa : les nouveautés en français": "Manhwa: new series in English",
    "Les manhwas (webtoons coréens) lancés ces derniers mois et disponibles légalement en français, des plus "
    "récents aux plus anciens.":
        "Manhwa (Korean webtoons) launched in recent months and legally available in English, newest first.",
    "Nouveaux manhwas et webtoons à lire en français": "New manhwa and webtoons to read in English",
    "Manhwa : le catalogue en français": "Manhwa catalog in English",
    "{n} manhwas qu'on peut lire légalement en français, en cours ou terminés, classés par popularité. "
    "Cherchez un titre ou filtrez par catégorie.":
        "{n} manhwa you can legally read in English, ongoing or finished, ranked by popularity. Search a "
        "title or filter by category.",
    "Catalogue manhwa VF : tous les webtoons à lire en français": "Manhwa catalog: webtoons to read legally in English",
    "Manhwa : les plus populaires, en français": "Manhwa: the most popular, in English",
    "Les manhwas en cours de publication les plus suivis, classés par popularité, uniquement ceux qu'on peut "
    "lire légalement en français.":
        "The most followed ongoing manhwa, ranked by popularity, only those you can legally read in English.",
    "Manhwas populaires à lire en français légalement": "Popular manhwa to read legally in English",
    # Watchlist
    "Cliquez sur « + Watchlist » sur une carte, ou ajoutez n'importe quel titre à la main : à voir, en cours "
    "(avec votre épisode) ou vu. Votre liste reste uniquement dans ce navigateur : pas de compte, rien n'est "
    "envoyé.":
        "Click “+ Watchlist” on a card, or add any title by hand: to watch, watching (with your episode) or "
        "watched. Your list stays only in this browser: no account, nothing is sent.",
    "Chargement…": "Loading…",
}

"""Traductions anglaises des textes du site (clé = texte français exact utilisé dans build.py)."""

JOURS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MOIS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
           "October", "November", "December"]
SAISONS_EN = {"WINTER": ("winter", "January to March"), "SPRING": ("spring", "April to June"),
              "SUMMER": ("summer", "July to September"), "FALL": ("fall", "October to December")}

EN = {
    # Textes longs (clés « @… ») et petits mots
    " à ": ", ",
    "@pied": "Updated on {date} at {heure} (Paris time). Anime and manga data: {anilist} (unofficial site, not "
             "affiliated with AniList). Japanese broadcast times are converted automatically; availability may "
             "differ by platform and country.",
    "@avertissement": '<strong>Good to know:</strong> times are those of the Japanese broadcast, shown in '
                      '<span class="tz">Paris time</span><span class="tz-note" hidden> (converted for you)</span>. '
                      "Days follow Paris time. Simulcasts with English subtitles usually arrive the same day or a "
                      "few hours later on Crunchyroll, Netflix or HIDIVE; English dubs come later, and not for "
                      "every series.",
    "@saison_titre": "{Saison} anime",
    "@saison_intro": "All {n} new anime of the {saison} season ({mois}): release dates, episode counts and legal "
                     "platforms to watch them, from most to least anticipated.",
    "@saison_seo": "{Saison} anime: the full list of new anime this season",
    "@fiche_jour": "New episodes of {titre} air in Japan every {jour} around {heure} Paris time.",
    "@fiche_vost": "Simulcasts with English subtitles usually arrive the same day or a few hours later on legal "
                   "platforms. English dubs, when they exist, come several weeks later.",
    "@fiche_ep_titre": "{titre}: episode release date and time",
    "@fiche_ep_intro": "When is the next episode of {titre} out? Release date and time, converted to your time "
                       "zone, and legal platforms to watch it with subtitles.",
    "@fiche_ep_seo": "{titre}: next episode release time",
    "@fiche_date_titre": "{titre}: release date",
    "@fiche_date_intro": "Release date of the anime {titre} ({date}) and legal platforms to watch it.",
    "@fiche_date_seo": "{titre}: anime release date",
    "@mentions": "<p><strong>Publisher:</strong> {editeur}. Contact: {contact}.</p>"
                 "<p><strong>Host:</strong> GitHub Pages, GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, "
                 "CA 94107, United States.</p>"
                 "<p><strong>Data:</strong> anime and manga information comes from the public AniList API. This "
                 "site is neither affiliated with nor endorsed by AniList. Titles, images and trademarks belong to "
                 "their owners.</p>"
                 "<p><strong>Links:</strong> this site only links to legal streaming and reading platforms and "
                 "stores. Some links are affiliate links.</p>",
    "@confidentialite": "<p>This site has no accounts and does not collect any personal data by itself.</p>"
                        "<p>Your watchlist is stored only in your browser (local storage). It is never sent to our "
                        "servers or to anyone else. Clearing this site's data in your browser deletes it.</p>"
                        "<p>If ads are shown, our ad provider (for example Google AdSense) may set cookies to "
                        "measure audiences and personalise ads, only with your consent, which you can withdraw at "
                        "any time.</p>"
                        "<p>Affiliate links may let the destination platform know that you came from this site.</p>"
                        "<p>Cover images are loaded from AniList's servers.</p>",
    "@goatcounter": "<p>To count visits we use GoatCounter, a cookie-free tool that collects no personal data: it "
                    "only records the page viewed, the referring site, the device type and the country, "
                    "anonymously.</p>",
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

# ---------------------------------------------------------------------------
# Chinois traditionnel (Taïwan)
# ---------------------------------------------------------------------------
JOURS_ZH = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
MOIS_ZH = [f"{i}月" for i in range(1, 13)]
SAISONS_ZH = {"WINTER": ("冬季", "1 月至 3 月"), "SPRING": ("春季", "4 月至 6 月"),
              "SUMMER": ("夏季", "7 月至 9 月"), "FALL": ("秋季", "10 月至 12 月")}

ZH = {
    " à ": " ",
    "@pied": "更新時間：{date} {heure}（巴黎時間）。動畫與漫畫資料來源：{anilist}（非官方網站，與 AniList 無關）。"
             "日本播出時間會自動換算；上架時間可能因平台與地區而異。",
    "@avertissement": '<strong>小提醒：</strong>時間為日本首播時間，以<span class="tz">巴黎時間</span>'
                      '<span class="tz-note" hidden>（已為你換算）</span>顯示。日期分組依巴黎時間。'
                      "附字幕的同步播出通常在當天或數小時後於正版平台上架；配音版較晚推出，且並非每部作品都有。",
    "@saison_titre": "{saison}新番",
    "@saison_intro": "{saison}（{mois}）的 {n} 部新番：首播日期、集數，以及可合法觀看的平台，依期待度排序。",
    "@saison_seo": "{saison}新番：本季新動畫完整列表",
    "@fiche_jour": "《{titre}》的新集數每週{jour}約 {heure}（巴黎時間）在日本播出。",
    "@fiche_vost": "附字幕版本通常在當天或數小時後於正版平台上架；配音版（若有）會晚幾週推出。",
    "@fiche_ep_titre": "《{titre}》：每集播出日期與時間",
    "@fiche_ep_intro": "《{titre}》下一集什麼時候播？播出日期與時間（換算成你的時區），以及可合法觀看的平台。",
    "@fiche_ep_seo": "《{titre}》下一集播出時間",
    "@fiche_date_titre": "《{titre}》：首播日期",
    "@fiche_date_intro": "動畫《{titre}》的首播日期（{date}）與可合法觀看的平台。",
    "@fiche_date_seo": "《{titre}》動畫首播日期",
    "@mentions": "<p><strong>發行人：</strong>{editeur}。聯絡方式：{contact}。</p>"
                 "<p><strong>主機服務：</strong>GitHub Pages，GitHub, Inc.，88 Colin P. Kelly Jr. Street, "
                 "San Francisco, CA 94107, 美國。</p>"
                 "<p><strong>資料：</strong>動畫與漫畫資訊來自 AniList 公開 API。本站與 AniList 無任何關聯，"
                 "亦未獲其認可。作品名稱、圖片與商標均屬其權利人所有。</p>"
                 "<p><strong>連結：</strong>本站只連結到合法的串流、閱讀平台與商店。部分連結為聯盟行銷連結。</p>",
    "@confidentialite": "<p>本站沒有帳號系統，也不會自行收集任何個人資料。</p>"
                        "<p>你的待看清單只儲存在你的瀏覽器（本機儲存）中，不會傳送到我們的伺服器或任何人。"
                        "清除瀏覽器中本站的資料就會刪除清單。</p>"
                        "<p>若顯示廣告，廣告商（例如 Google AdSense）可能會在你同意後使用 Cookie 來統計流量與"
                        "個人化廣告，你可以隨時撤回同意。</p>"
                        "<p>聯盟連結可能讓目的地平台得知你來自本站。</p>"
                        "<p>封面圖片從 AniList 的伺服器載入。</p>",
    "@goatcounter": "<p>我們使用 GoatCounter 統計造訪次數。它不使用 Cookie，也不收集個人資料，"
                    "只會匿名記錄瀏覽的頁面、來源網站、裝置類型與國家。</p>",
    "Anime": "動畫", "Manga": "漫畫", "Manhwa": "韓漫", "Watchlist": "待看清單",
    "Cette semaine": "本週", "Prochains animes": "即將播出", "Catalogue": "作品目錄",
    "Nouveautés au Japon": "日本新作", "Nouveautés en français": "英文新作",
    "Populaires en français": "英文熱門", "Catalogue VF": "作品目錄", "Ma watchlist": "我的待看清單",
    "accueil": "首頁", "Masquer la description": "隱藏說明",
    "Mentions légales": "法律聲明", "Confidentialité et cookies": "隱私權與 Cookie",
    "Nous ne renvoyons que vers des plateformes légales. Certains liens sont affiliés : nous pouvons toucher "
    "une commission, sans surcoût pour vous.":
        "我們只連結到正版平台。部分連結為聯盟連結：我們可能會獲得佣金，你不需多付任何費用。",
    "Une idée pour améliorer le site ?": "有改善網站的點子嗎？",
    "Un bug, une catégorie qui manque, une plateforme à ajouter… Dites-le-nous, ça prend 30 secondes.":
        "發現錯誤、缺少的分類、想新增的平台……告訴我們吧，只要 30 秒。",
    "Donner mon avis": "提供意見", "Publicité": "廣告",
    "Tous": "全部", "Rechercher un titre…": "搜尋作品…", "Rechercher un titre": "搜尋作品",
    "Catégories": "分類", "Filtrer par catégorie": "依分類篩選",
    "Aucun résultat sur cette page.": "本頁沒有結果。", "Jours": "日期",
    "Isekai": "異世界", "Shōnen": "少年", "Shōjo": "少女", "Seinen": "青年", "Josei": "女性向",
    "Yuri (GL)": "百合 (GL)", "Yaoi (BL)": "耽美 (BL)", "Action": "動作", "Aventure": "冒險",
    "Comédie": "喜劇", "Romance": "戀愛", "Fantasy": "奇幻", "Tranche de vie": "日常",
    "Science-fiction": "科幻", "Mystère": "懸疑", "Horreur": "恐怖", "Sport": "運動",
    "Mecha": "機戰", "Donghua (chinois)": "國漫（中國動畫）",
    "Drame": "劇情", "Ecchi": "Ecchi", "Magical girl": "魔法少女", "Musique": "音樂",
    "Psychologique": "心理", "Surnaturel": "超自然", "Thriller": "驚悚",
    "Série TV": "電視動畫", "Format court": "短篇動畫", "Film": "劇場版", "Spécial": "特別篇",
    "OAV": "OVA", "ONA (web)": "網路動畫", "Clip": "音樂影片", "Light novel": "輕小說", "One-shot": "短篇",
    "En cours de diffusion": "播出中", "Terminé": "已完結", "Pas encore sorti": "尚未播出",
    "En pause": "暫停中", "Annulé": "已取消", "En cours": "連載中",
    "Japon": "日本", "Chine": "中國", "Corée du Sud": "南韓", "Taïwan": "台灣",
    "Aujourd'hui": "今天", "Hier": "昨天", "Demain": "明天",
    "date inconnue": "日期未定", "Date à confirmer": "日期待定",
    "Début : {d}": "首播：{d}", "{n} épisodes": "共 {n} 集", "{n} chapitres": "共 {n} 話",
    "depuis {an}": "自 {an} 起", "n°": "第", "Épisode": "第集", "épisode": "集", "estimé": "預估",
    " sur {total}": " / {total}", "Heure": "時間", "heure de Paris": "巴黎時間",
    "Fiche AniList": "AniList 頁面", "Où regarder légalement ?": "哪裡可以合法觀看？",
    "Où lire des manhwas en français ?": "哪裡可以合法閱讀韓漫？",
    "Anime : les sorties de la semaine": "本週動畫播出時間表",
    "Tous les nouveaux épisodes d'anime jour par jour, à l'heure française, avec les plateformes légales où "
    "les regarder.":
        "每天的動畫新集數，換算成你的時區，並附上可合法觀看的平台。",
    "Calendrier anime : sorties et horaires de la semaine": "動畫行事曆：本週播出與時間",
    "Aucune diffusion trouvée pour cette période.": "這段期間沒有播出資料。",
    "Prochain épisode": "下一集", "Date de sortie au Japon": "日本首播日期",
    "L’heure exacte sera ajoutée dès qu’elle sera connue.": "確切時間公布後會立即更新。",
    "Aucune plateforme légale n'est encore indiquée pour cette série. Cette page sera mise à jour "
    "automatiquement dès qu'une diffusion sera annoncée.":
        "這部作品目前還沒有正版平台資訊。一旦公布播出平台，本頁會自動更新。",
    "Épisodes de la semaine": "本週集數",
    "Toutes les sorties de la semaine": "本週所有播出",
    "Ajouter à mon agenda": "加入我的行事曆",
    "Les prochains épisodes s’ajoutent à ton agenda, avec un rappel 10 minutes avant, et les horaires se "
    "mettent à jour tout seuls.":
        "接下來的集數會加入你的行事曆，並在播出前 10 分鐘提醒，時間也會自動更新。",
    "Google Agenda": "Google 日曆", "Fichier .ics": ".ics 檔案",
    "Le fichier .ics ajoute seulement les épisodes déjà connus, sans mise à jour automatique. Les épisodes "
    "« estimés » sont calculés d’après l’horaire de la semaine précédente.":
        ".ics 檔案只會加入目前已知的集數，不會自動更新。「預估」集數是依照上週的時間推算。",
    "Horaire estimé (même jour et même heure que l'épisode précédent), mis à jour chaque nuit. ":
        "預估時間（與上一集同一天、同一時間），每晚更新。",
    "Diffusion au Japon, heure convertie automatiquement. ": "日本播出，時間已自動換算。",
    "La liste de cette saison n’est pas encore disponible.": "本季列表尚未公布。",
    "Anime : les prochaines séries": "即將播出的動畫",
    "Les nouvelles séries et saisons d'anime annoncées pour les trois prochains mois.":
        "未來三個月已公布的新動畫與續作。",
    "Prochains animes : calendrier des nouvelles séries": "即將播出的動畫：新作行事曆",
    "Rien de prévu pour le moment.": "目前沒有排定的作品。",
    "Anime : le catalogue": "動畫作品目錄",
    "Les {n} animes les plus populaires de tous les temps, classés par popularité, avec les plateformes "
    "légales où les regarder. Cherchez un titre ou filtrez par catégorie.":
        "史上最受歡迎的 {n} 部動畫，依人氣排序，並附上可合法觀看的平台。可搜尋作品或依分類篩選。",
    "Catalogue anime : les plus populaires et où les regarder": "動畫目錄：最熱門作品與觀看平台",
    "Catalogue indisponible pour le moment.": "目錄暫時無法使用。",
    "Liste indisponible pour le moment.": "列表暫時無法使用。",
    "Manga : les nouveautés au Japon": "漫畫：日本新連載",
    "Les nouvelles séries de manga qui démarrent au Japon ce mois-ci et le mois prochain. Les tomes français "
    "sortent en général plusieurs mois ou années plus tard.":
        "本月與下個月在日本開始連載的新漫畫。中文單行本通常會在數個月或數年後推出。",
    "Calendrier manga : les nouvelles séries au Japon": "漫畫行事曆：日本新連載",
    "Manhwa : les nouveautés en français": "韓漫：英文新作",
    "Les manhwas (webtoons coréens) lancés ces derniers mois et disponibles légalement en français, des plus "
    "récents aux plus anciens.":
        "近幾個月推出、可合法以英文閱讀的韓漫（韓國條漫），由新到舊排列。",
    "Nouveaux manhwas et webtoons à lire en français": "可合法閱讀的韓漫與條漫新作",
    "Manhwa : le catalogue en français": "韓漫作品目錄（英文）",
    "{n} manhwas qu'on peut lire légalement en français, en cours ou terminés, classés par popularité. "
    "Cherchez un titre ou filtrez par catégorie.":
        "{n} 部可合法以英文閱讀的韓漫，包含連載中與已完結，依人氣排序。可搜尋作品或依分類篩選。",
    "Catalogue manhwa VF : tous les webtoons à lire en français": "韓漫目錄：可合法閱讀的條漫",
    "Manhwa : les plus populaires, en français": "韓漫：最熱門作品（英文）",
    "Les manhwas en cours de publication les plus suivis, classés par popularité, uniquement ceux qu'on peut "
    "lire légalement en français.":
        "最多人追的連載中韓漫，依人氣排序，只列出可合法以英文閱讀的作品。",
    "Manhwas populaires à lire en français légalement": "熱門韓漫：合法閱讀",
    "Cliquez sur « + Watchlist » sur une carte, ou ajoutez n'importe quel titre à la main : à voir, en cours "
    "(avec votre épisode) ou vu. Votre liste reste uniquement dans ce navigateur : pas de compte, rien n'est "
    "envoyé.":
        "點作品卡片上的「+ Watchlist」，或手動新增任何作品：想看、在看（附集數）或看完。"
        "清單只會存在這個瀏覽器裡：不需帳號，也不會傳送任何資料。",
    "Chargement…": "載入中…",
}

# ---------------------------------------------------------------------------
# Néerlandais
# ---------------------------------------------------------------------------
JOURS_NL = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]
MOIS_NL = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september",
           "oktober", "november", "december"]
SAISONS_NL = {"WINTER": ("winter", "januari t/m maart"), "SPRING": ("lente", "april t/m juni"),
              "SUMMER": ("zomer", "juli t/m september"), "FALL": ("herfst", "oktober t/m december")}

NL = {
    " à ": " om ",
    "@pied": "Bijgewerkt op {date} om {heure} (tijd in Parijs). Anime- en mangagegevens: {anilist} (onofficiële "
             "site, niet verbonden aan AniList). Japanse uitzendtijden worden automatisch omgerekend; "
             "beschikbaarheid kan per platform en land verschillen.",
    "@avertissement": '<strong>Goed om te weten:</strong> de tijden zijn die van de Japanse uitzending, getoond in '
                      '<span class="tz">tijd in Parijs</span><span class="tz-note" hidden> (voor jou omgerekend)</span>. '
                      "De dagen volgen de tijd in Parijs. Simulcasts met ondertiteling verschijnen meestal dezelfde "
                      "dag of een paar uur later op Crunchyroll, Netflix of HIDIVE; nagesynchroniseerde versies "
                      "komen later, en niet voor elke serie.",
    "@saison_titre": "Anime van de {saison}",
    "@saison_intro": "Alle {n} nieuwe anime van het {saison}seizoen ({mois}): releasedatums, aantal afleveringen "
                     "en legale platforms om ze te kijken, van meest naar minst verwacht.",
    "@saison_seo": "Anime {saison}: de volledige lijst met nieuwe anime dit seizoen",
    "@fiche_jour": "Nieuwe afleveringen van {titre} worden in Japan elke {jour} rond {heure} (tijd in Parijs) "
                   "uitgezonden.",
    "@fiche_vost": "Ondertitelde simulcasts verschijnen meestal dezelfde dag of een paar uur later op legale "
                   "platforms. Nagesynchroniseerde versies, als die er zijn, komen enkele weken later.",
    "@fiche_ep_titre": "{titre}: releasedatum en -tijd van de afleveringen",
    "@fiche_ep_intro": "Wanneer komt de volgende aflevering van {titre} uit? Releasedatum en -tijd, omgerekend "
                       "naar jouw tijdzone, en legale platforms om hem te kijken.",
    "@fiche_ep_seo": "{titre}: releasetijd van de volgende aflevering",
    "@fiche_date_titre": "{titre}: releasedatum",
    "@fiche_date_intro": "Releasedatum van de anime {titre} ({date}) en legale platforms om hem te kijken.",
    "@fiche_date_seo": "{titre}: releasedatum van de anime",
    "@mentions": "<p><strong>Uitgever:</strong> {editeur}. Contact: {contact}.</p>"
                 "<p><strong>Hosting:</strong> GitHub Pages, GitHub, Inc., 88 Colin P. Kelly Jr. Street, "
                 "San Francisco, CA 94107, Verenigde Staten.</p>"
                 "<p><strong>Gegevens:</strong> de informatie over anime en manga komt van de openbare API van "
                 "AniList. Deze site is niet verbonden aan en niet goedgekeurd door AniList. Titels, afbeeldingen "
                 "en merken zijn eigendom van hun rechthebbenden.</p>"
                 "<p><strong>Links:</strong> deze site linkt alleen naar legale streaming- en leesplatforms en "
                 "winkels. Sommige links zijn affiliatelinks.</p>",
    "@confidentialite": "<p>Deze site heeft geen accounts en verzamelt zelf geen persoonsgegevens.</p>"
                        "<p>Je watchlist wordt alleen in je browser opgeslagen (lokale opslag). Hij wordt nooit naar "
                        "onze servers of naar iemand anders gestuurd. Als je de gegevens van deze site in je browser "
                        "wist, wordt hij verwijderd.</p>"
                        "<p>Als er advertenties worden getoond, kan onze advertentiepartner (bijvoorbeeld Google "
                        "AdSense) cookies plaatsen om bezoekers te meten en advertenties te personaliseren, alleen "
                        "met jouw toestemming, die je altijd kunt intrekken.</p>"
                        "<p>Via affiliatelinks kan het platform van bestemming zien dat je van deze site komt.</p>"
                        "<p>Coverafbeeldingen worden geladen vanaf de servers van AniList.</p>",
    "@goatcounter": "<p>Om bezoeken te tellen gebruiken we GoatCounter, een tool zonder cookies die geen "
                    "persoonsgegevens verzamelt: alleen de bekeken pagina, de verwijzende site, het type apparaat "
                    "en het land, anoniem.</p>",
    "Anime": "Anime", "Manga": "Manga", "Manhwa": "Manhwa", "Watchlist": "Watchlist",
    "Cette semaine": "Deze week", "Prochains animes": "Binnenkort", "Catalogue": "Catalogus",
    "Nouveautés au Japon": "Nieuw in Japan", "Nouveautés en français": "Nieuw in het Engels",
    "Populaires en français": "Populair in het Engels", "Catalogue VF": "Catalogus", "Ma watchlist": "Mijn watchlist",
    "accueil": "home", "Masquer la description": "Beschrijving verbergen",
    "Mentions légales": "Juridische informatie", "Confidentialité et cookies": "Privacy en cookies",
    "Nous ne renvoyons que vers des plateformes légales. Certains liens sont affiliés : nous pouvons toucher "
    "une commission, sans surcoût pour vous.":
        "We linken alleen naar legale platforms. Sommige links zijn affiliatelinks: we kunnen een commissie "
        "ontvangen, zonder extra kosten voor jou.",
    "Une idée pour améliorer le site ?": "Een idee om de site te verbeteren?",
    "Un bug, une catégorie qui manque, une plateforme à ajouter… Dites-le-nous, ça prend 30 secondes.":
        "Een bug, een ontbrekende categorie, een platform om toe te voegen… Laat het ons weten, het duurt 30 seconden.",
    "Donner mon avis": "Feedback geven", "Publicité": "Advertentie",
    "Tous": "Alle", "Rechercher un titre…": "Zoek een titel…", "Rechercher un titre": "Zoek een titel",
    "Catégories": "Categorieën", "Filtrer par catégorie": "Filteren op categorie",
    "Aucun résultat sur cette page.": "Geen resultaten op deze pagina.", "Jours": "Dagen",
    "Isekai": "Isekai", "Shōnen": "Shōnen", "Shōjo": "Shōjo", "Seinen": "Seinen", "Josei": "Josei",
    "Yuri (GL)": "Yuri (GL)", "Yaoi (BL)": "Yaoi (BL)", "Action": "Actie", "Aventure": "Avontuur",
    "Comédie": "Komedie", "Romance": "Romantiek", "Fantasy": "Fantasy", "Tranche de vie": "Slice of life",
    "Science-fiction": "Sciencefiction", "Mystère": "Mysterie", "Horreur": "Horror", "Sport": "Sport",
    "Mecha": "Mecha", "Donghua (chinois)": "Donghua (Chinees)",
    "Drame": "Drama", "Ecchi": "Ecchi", "Magical girl": "Magical girl", "Musique": "Muziek",
    "Psychologique": "Psychologisch", "Surnaturel": "Bovennatuurlijk", "Thriller": "Thriller",
    "Série TV": "Tv-serie", "Format court": "Korte serie", "Film": "Film", "Spécial": "Special",
    "OAV": "OVA", "ONA (web)": "ONA (web)", "Clip": "Videoclip", "Light novel": "Light novel", "One-shot": "One-shot",
    "En cours de diffusion": "Wordt uitgezonden", "Terminé": "Afgelopen", "Pas encore sorti": "Nog niet uit",
    "En pause": "Gepauzeerd", "Annulé": "Geannuleerd", "En cours": "Lopend",
    "Japon": "Japan", "Chine": "China", "Corée du Sud": "Zuid-Korea", "Taïwan": "Taiwan",
    "Aujourd'hui": "Vandaag", "Hier": "Gisteren", "Demain": "Morgen",
    "date inconnue": "datum onbekend", "Date à confirmer": "Datum nog niet bekend",
    "Début : {d}": "Start: {d}", "{n} épisodes": "{n} afleveringen", "{n} chapitres": "{n} hoofdstukken",
    "depuis {an}": "sinds {an}", "n°": "nr.", "Épisode": "Aflevering", "épisode": "aflevering", "estimé": "geschat",
    " sur {total}": " van {total}", "Heure": "Tijd", "heure de Paris": "tijd in Parijs",
    "Fiche AniList": "AniList-pagina", "Où regarder légalement ?": "Waar legaal kijken?",
    "Où lire des manhwas en français ?": "Waar legaal manhwa lezen?",
    "Anime : les sorties de la semaine": "Anime-releases van deze week",
    "Tous les nouveaux épisodes d'anime jour par jour, à l'heure française, avec les plateformes légales où "
    "les regarder.":
        "Alle nieuwe anime-afleveringen per dag, omgerekend naar jouw tijdzone, met de legale platforms om ze "
        "te kijken.",
    "Calendrier anime : sorties et horaires de la semaine": "Animekalender: releases en tijden van deze week",
    "Aucune diffusion trouvée pour cette période.": "Geen uitzendingen gevonden voor deze periode.",
    "Prochain épisode": "Volgende aflevering", "Date de sortie au Japon": "Releasedatum in Japan",
    "L’heure exacte sera ajoutée dès qu’elle sera connue.": "De exacte tijd wordt toegevoegd zodra die bekend is.",
    "Aucune plateforme légale n'est encore indiquée pour cette série. Cette page sera mise à jour "
    "automatiquement dès qu'une diffusion sera annoncée.":
        "Er is nog geen legaal platform bekend voor deze serie. Deze pagina wordt automatisch bijgewerkt zodra "
        "een release wordt aangekondigd.",
    "Épisodes de la semaine": "Afleveringen van deze week",
    "Toutes les sorties de la semaine": "Alle releases van deze week",
    "Ajouter à mon agenda": "Toevoegen aan mijn agenda",
    "Les prochains épisodes s’ajoutent à ton agenda, avec un rappel 10 minutes avant, et les horaires se "
    "mettent à jour tout seuls.":
        "De volgende afleveringen worden aan je agenda toegevoegd, met een herinnering 10 minuten van tevoren, "
        "en de tijden worden automatisch bijgewerkt.",
    "Google Agenda": "Google Agenda", "Fichier .ics": ".ics-bestand",
    "Le fichier .ics ajoute seulement les épisodes déjà connus, sans mise à jour automatique. Les épisodes "
    "« estimés » sont calculés d’après l’horaire de la semaine précédente.":
        "Het .ics-bestand voegt alleen al bekende afleveringen toe, zonder automatische updates. “Geschatte” "
        "afleveringen zijn gebaseerd op de tijd van de vorige week.",
    "Horaire estimé (même jour et même heure que l'épisode précédent), mis à jour chaque nuit. ":
        "Geschatte tijd (zelfde dag en tijd als de vorige aflevering), elke nacht bijgewerkt. ",
    "Diffusion au Japon, heure convertie automatiquement. ": "Uitzending in Japan, tijd automatisch omgerekend. ",
    "La liste de cette saison n’est pas encore disponible.": "De lijst van dit seizoen is nog niet beschikbaar.",
    "Anime : les prochaines séries": "Binnenkort: nieuwe anime",
    "Les nouvelles séries et saisons d'anime annoncées pour les trois prochains mois.":
        "Nieuwe anime-series en -seizoenen die zijn aangekondigd voor de komende drie maanden.",
    "Prochains animes : calendrier des nouvelles séries": "Binnenkort: kalender van nieuwe anime",
    "Rien de prévu pour le moment.": "Voorlopig niets gepland.",
    "Anime : le catalogue": "Animecatalogus",
    "Les {n} animes les plus populaires de tous les temps, classés par popularité, avec les plateformes "
    "légales où les regarder. Cherchez un titre ou filtrez par catégorie.":
        "De {n} populairste anime aller tijden, gerangschikt op populariteit, met de legale platforms om ze te "
        "kijken. Zoek een titel of filter op categorie.",
    "Catalogue anime : les plus populaires et où les regarder": "Animecatalogus: de populairste en waar je ze kijkt",
    "Catalogue indisponible pour le moment.": "Catalogus momenteel niet beschikbaar.",
    "Liste indisponible pour le moment.": "Lijst momenteel niet beschikbaar.",
    "Manga : les nouveautés au Japon": "Manga: nieuwe series in Japan",
    "Les nouvelles séries de manga qui démarrent au Japon ce mois-ci et le mois prochain. Les tomes français "
    "sortent en général plusieurs mois ou années plus tard.":
        "Nieuwe mangaseries die deze en volgende maand in Japan beginnen. Vertaalde volumes verschijnen meestal "
        "maanden of jaren later.",
    "Calendrier manga : les nouvelles séries au Japon": "Mangakalender: nieuwe series in Japan",
    "Manhwa : les nouveautés en français": "Manhwa: nieuw in het Engels",
    "Les manhwas (webtoons coréens) lancés ces derniers mois et disponibles légalement en français, des plus "
    "récents aux plus anciens.":
        "Manhwa (Koreaanse webtoons) die de afgelopen maanden zijn verschenen en legaal in het Engels te lezen "
        "zijn, nieuwste eerst.",
    "Nouveaux manhwas et webtoons à lire en français": "Nieuwe manhwa en webtoons om legaal te lezen",
    "Manhwa : le catalogue en français": "Manhwacatalogus (Engels)",
    "{n} manhwas qu'on peut lire légalement en français, en cours ou terminés, classés par popularité. "
    "Cherchez un titre ou filtrez par catégorie.":
        "{n} manhwa die je legaal in het Engels kunt lezen, lopend of afgelopen, gerangschikt op populariteit. "
        "Zoek een titel of filter op categorie.",
    "Catalogue manhwa VF : tous les webtoons à lire en français": "Manhwacatalogus: webtoons om legaal te lezen",
    "Manhwa : les plus populaires, en français": "Manhwa: de populairste (Engels)",
    "Les manhwas en cours de publication les plus suivis, classés par popularité, uniquement ceux qu'on peut "
    "lire légalement en français.":
        "De meest gevolgde lopende manhwa, gerangschikt op populariteit, alleen die je legaal in het Engels "
        "kunt lezen.",
    "Manhwas populaires à lire en français légalement": "Populaire manhwa om legaal te lezen",
    "Cliquez sur « + Watchlist » sur une carte, ou ajoutez n'importe quel titre à la main : à voir, en cours "
    "(avec votre épisode) ou vu. Votre liste reste uniquement dans ce navigateur : pas de compte, rien n'est "
    "envoyé.":
        "Klik op “+ Watchlist” op een kaart, of voeg zelf een titel toe: nog kijken, bezig (met je aflevering) "
        "of gezien. Je lijst blijft alleen in deze browser: geen account, er wordt niets verstuurd.",
    "Chargement…": "Laden…",
}


# ---------------------------------------------------------------------------
# Espagnol, portugais (Brésil), allemand, indonésien : traductions rangées dans
# le même ordre que le dictionnaire EN (clés françaises reprises de EN).
# ---------------------------------------------------------------------------
GENRES_EN_PLUS = ["Drame", "Ecchi", "Magical girl", "Musique", "Psychologique", "Surnaturel", "Thriller"]


def _par_ordre(liste: list[str], genres: list[str]) -> dict[str, str]:
    cles = list(EN) + GENRES_EN_PLUS
    if len(liste) + len(genres) != len(cles):
        raise ValueError(f"{len(liste) + len(genres)} traductions pour {len(cles)} clés")
    return dict(zip(cles, liste + genres))


JOURS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MOIS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
           "octubre", "noviembre", "diciembre"]
SAISONS_ES = {"WINTER": ("invierno", "de enero a marzo"), "SPRING": ("primavera", "de abril a junio"),
              "SUMMER": ("verano", "de julio a septiembre"), "FALL": ("otoño", "de octubre a diciembre")}

ES = _par_ordre([
    " a las ",
    "Actualizado el {date} a las {heure} (hora de París). Datos de anime y manga: {anilist} (sitio no oficial, sin "
    "relación con AniList). Los horarios de emisión japoneses se convierten automáticamente; la disponibilidad "
    "puede variar según la plataforma y el país.",
    '<strong>Para saber:</strong> los horarios son los de la emisión japonesa, mostrados en <span class="tz">hora de '
    'París</span><span class="tz-note" hidden> (convertida para ti)</span>. Los días siguen la hora de París. Los '
    "simulcasts con subtítulos en español suelen llegar el mismo día o unas horas después a Crunchyroll, Netflix u "
    "otras plataformas; los doblajes llegan más tarde, y no para todas las series.",
    "Anime de {saison}",
    "Los {n} animes nuevos de la temporada de {saison} ({mois}): fechas de estreno, número de episodios y "
    "plataformas legales para verlos, del más al menos esperado.",
    "Anime de {saison}: la lista completa de animes nuevos de la temporada",
    "Los nuevos episodios de {titre} se emiten en Japón cada {jour} hacia las {heure} (hora de París).",
    "Los simulcasts con subtítulos suelen llegar el mismo día o unas horas después a las plataformas legales. Los "
    "doblajes, cuando existen, llegan varias semanas después.",
    "{titre}: fecha y hora de estreno de los episodios",
    "¿Cuándo sale el próximo episodio de {titre}? Fecha y hora de estreno, convertidas a tu zona horaria, y "
    "plataformas legales para verlo con subtítulos.",
    "{titre}: hora de estreno del próximo episodio",
    "{titre}: fecha de estreno",
    "Fecha de estreno del anime {titre} ({date}) y plataformas legales para verlo.",
    "{titre}: fecha de estreno del anime",
    "<p><strong>Editor:</strong> {editeur}. Contacto: {contact}.</p><p><strong>Alojamiento:</strong> GitHub Pages, "
    "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos.</p><p><strong>Datos:"
    "</strong> la información de anime y manga procede de la API pública de AniList. Este sitio no está afiliado "
    "ni respaldado por AniList. Los títulos, imágenes y marcas pertenecen a sus propietarios.</p><p><strong>Enlaces:"
    "</strong> este sitio solo enlaza a plataformas legales de streaming y lectura, y a tiendas. Algunos enlaces son "
    "de afiliado.</p>",
    "<p>Este sitio no tiene cuentas y no recoge por sí mismo ningún dato personal.</p><p>Tu watchlist se guarda "
    "solo en tu navegador (almacenamiento local). Nunca se envía a nuestros servidores ni a nadie. Si borras los "
    "datos de este sitio en tu navegador, se elimina.</p><p>Si se muestran anuncios, nuestro proveedor publicitario "
    "(por ejemplo Google AdSense) puede usar cookies para medir la audiencia y personalizar los anuncios, solo con tu "
    "consentimiento, que puedes retirar en cualquier momento.</p><p>Los enlaces de afiliado pueden permitir que la "
    "plataforma de destino sepa que vienes de este sitio.</p><p>Las portadas se cargan desde los servidores de "
    "AniList.</p>",
    "<p>Para contar las visitas usamos GoatCounter, una herramienta sin cookies que no recoge datos personales: solo "
    "registra, de forma anónima, la página vista, el sitio de origen, el tipo de dispositivo y el país.</p>",
    "Anime", "Manga", "Manhwa", "Watchlist", "Esta semana", "Próximos animes", "Catálogo", "Novedades en Japón",
    "Novedades en inglés", "Populares en inglés", "Catálogo", "Mi watchlist", "inicio", "Ocultar la descripción",
    "Aviso legal", "Privacidad y cookies",
    "Solo enlazamos a plataformas legales. Algunos enlaces son de afiliado: podemos recibir una comisión, sin coste "
    "extra para ti.",
    "¿Una idea para mejorar el sitio?",
    "Un error, una categoría que falta, una plataforma que añadir… Cuéntanoslo, son 30 segundos.",
    "Dar mi opinión", "Publicidad", "Todos", "Buscar un título…", "Buscar un título", "Categorías",
    "Filtrar por categoría", "No hay resultados en esta página.", "Días",
    "Isekai", "Shōnen", "Shōjo", "Seinen", "Josei", "Yuri (GL)", "Yaoi (BL)", "Acción", "Aventura", "Comedia",
    "Romance", "Fantasía", "Recuentos de la vida", "Ciencia ficción", "Misterio", "Terror", "Deportes", "Mecha",
    "Donghua (chino)",
    "Serie de TV", "Formato corto", "Película", "Especial", "OVA", "ONA (web)", "Videoclip", "Novela ligera",
    "One-shot", "En emisión", "Finalizado", "Aún no estrenado", "En pausa", "Cancelado", "En curso",
    "Japón", "China", "Corea del Sur", "Taiwán", "Hoy", "Ayer", "Mañana", "fecha desconocida",
    "Fecha por confirmar", "Estreno: {d}", "{n} episodios", "{n} capítulos", "desde {an}", "n.º", "Episodio",
    "episodio", "estimado", " de {total}", "Hora", "hora de París", "Ficha de AniList",
    "¿Dónde verlo legalmente?", "¿Dónde leer manhwas legalmente?",
    "Anime: los estrenos de la semana",
    "Todos los nuevos episodios de anime día a día, convertidos a tu zona horaria, con las plataformas legales "
    "donde verlos.",
    "Calendario anime: estrenos y horarios de la semana",
    "No se encontraron emisiones para este periodo.", "Próximo episodio", "Fecha de estreno en Japón",
    "La hora exacta se añadirá en cuanto se conozca.",
    "Todavía no hay ninguna plataforma legal indicada para esta serie. Esta página se actualizará automáticamente "
    "en cuanto se anuncie un estreno.",
    "Episodios de la semana", "Todos los estrenos de la semana", "Añadir a mi calendario",
    "Los próximos episodios se añaden a tu calendario, con un aviso 10 minutos antes, y los horarios se actualizan "
    "solos.",
    "Google Calendar", "Archivo .ics",
    "El archivo .ics solo añade los episodios ya conocidos, sin actualización automática. Los episodios «estimados» "
    "se calculan según el horario de la semana anterior.",
    "Horario estimado (mismo día y misma hora que el episodio anterior), actualizado cada noche. ",
    "Emisión en Japón, hora convertida automáticamente. ",
    "La lista de esta temporada aún no está disponible.",
    "Anime: las próximas series",
    "Las nuevas series y temporadas de anime anunciadas para los próximos tres meses.",
    "Próximos animes: calendario de nuevas series", "Nada previsto por ahora.", "Anime: el catálogo",
    "Los {n} animes más populares de todos los tiempos, ordenados por popularidad, con las plataformas legales "
    "donde verlos. Busca un título o filtra por categoría.",
    "Catálogo anime: los más populares y dónde verlos", "Catálogo no disponible por ahora.",
    "Lista no disponible por ahora.", "Manga: novedades en Japón",
    "Las nuevas series de manga que empiezan en Japón este mes y el próximo. Los tomos traducidos suelen salir "
    "varios meses o años después.",
    "Calendario manga: nuevas series en Japón", "Manhwa: novedades en inglés",
    "Los manhwas (webtoons coreanos) lanzados en los últimos meses y disponibles legalmente en inglés, del más "
    "reciente al más antiguo.",
    "Nuevos manhwas y webtoons para leer en inglés", "Manhwa: el catálogo en inglés",
    "{n} manhwas que se pueden leer legalmente en inglés, en curso o finalizados, ordenados por popularidad. Busca "
    "un título o filtra por categoría.",
    "Catálogo manhwa: webtoons para leer legalmente en inglés", "Manhwa: los más populares, en inglés",
    "Los manhwas en curso más seguidos, ordenados por popularidad, solo los que se pueden leer legalmente en inglés.",
    "Manhwas populares para leer legalmente en inglés",
    "Haz clic en «+ Watchlist» en una tarjeta, o añade cualquier título a mano: por ver, viendo (con tu episodio) o "
    "visto. Tu lista se queda solo en este navegador: sin cuenta, no se envía nada.",
    "Cargando…",
], ["Drama", "Ecchi", "Magical girl", "Música", "Psicológico", "Sobrenatural", "Thriller"])

JOURS_PT = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
MOIS_PT = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
           "novembro", "dezembro"]
SAISONS_PT = {"WINTER": ("inverno", "de janeiro a março"), "SPRING": ("primavera", "de abril a junho"),
              "SUMMER": ("verão", "de julho a setembro"), "FALL": ("outono", "de outubro a dezembro")}

PT = _par_ordre([
    " às ",
    "Atualizado em {date} às {heure} (horário de Paris). Dados de anime e mangá: {anilist} (site não oficial, sem "
    "vínculo com o AniList). Os horários de exibição japoneses são convertidos automaticamente; a disponibilidade "
    "pode variar conforme a plataforma e o país.",
    '<strong>Bom saber:</strong> os horários são os da exibição japonesa, mostrados no <span class="tz">horário de '
    'Paris</span><span class="tz-note" hidden> (convertido para você)</span>. Os dias seguem o horário de Paris. Os '
    "simulcasts legendados em português costumam chegar no mesmo dia ou algumas horas depois na Crunchyroll, Netflix "
    "ou outras plataformas; as versões dubladas chegam depois, e não para todas as séries.",
    "Animes de {saison}",
    "Os {n} animes novos da temporada de {saison} ({mois}): datas de estreia, número de episódios e plataformas "
    "legais para assistir, do mais ao menos aguardado.",
    "Animes de {saison}: a lista completa dos animes novos da temporada",
    "Os novos episódios de {titre} vão ao ar no Japão toda {jour} por volta das {heure} (horário de Paris).",
    "Os simulcasts legendados costumam chegar no mesmo dia ou algumas horas depois nas plataformas legais. As "
    "versões dubladas, quando existem, chegam algumas semanas depois.",
    "{titre}: data e horário de lançamento dos episódios",
    "Quando sai o próximo episódio de {titre}? Data e horário de lançamento, convertidos para o seu fuso horário, e "
    "plataformas legais para assistir legendado.",
    "{titre}: horário do próximo episódio",
    "{titre}: data de estreia",
    "Data de estreia do anime {titre} ({date}) e plataformas legais para assistir.",
    "{titre}: data de estreia do anime",
    "<p><strong>Editor:</strong> {editeur}. Contato: {contact}.</p><p><strong>Hospedagem:</strong> GitHub Pages, "
    "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos.</p><p><strong>Dados:"
    "</strong> as informações de anime e mangá vêm da API pública do AniList. Este site não é afiliado nem endossado "
    "pelo AniList. Títulos, imagens e marcas pertencem aos seus donos.</p><p><strong>Links:</strong> este site só "
    "aponta para plataformas legais de streaming e leitura e para lojas. Alguns links são de afiliado.</p>",
    "<p>Este site não tem contas e não coleta nenhum dado pessoal por conta própria.</p><p>Sua watchlist fica "
    "guardada apenas no seu navegador (armazenamento local). Ela nunca é enviada aos nossos servidores nem a "
    "ninguém. Apagar os dados deste site no navegador a exclui.</p><p>Se houver anúncios, nosso parceiro de "
    "publicidade (por exemplo o Google AdSense) pode usar cookies para medir a audiência e personalizar os anúncios, "
    "somente com o seu consentimento, que você pode retirar a qualquer momento.</p><p>Links de afiliado podem "
    "informar à plataforma de destino que você veio deste site.</p><p>As capas são carregadas dos servidores do "
    "AniList.</p>",
    "<p>Para contar as visitas usamos o GoatCounter, uma ferramenta sem cookies que não coleta dados pessoais: ela "
    "registra apenas, de forma anônima, a página vista, o site de origem, o tipo de aparelho e o país.</p>",
    "Anime", "Mangá", "Manhwa", "Watchlist", "Esta semana", "Próximos animes", "Catálogo", "Novidades no Japão",
    "Novidades em inglês", "Populares em inglês", "Catálogo", "Minha watchlist", "início", "Ocultar a descrição",
    "Aviso legal", "Privacidade e cookies",
    "Só indicamos plataformas legais. Alguns links são de afiliado: podemos receber uma comissão, sem custo extra "
    "para você.",
    "Uma ideia para melhorar o site?",
    "Um bug, uma categoria faltando, uma plataforma para adicionar… Conte pra gente, leva 30 segundos.",
    "Dar minha opinião", "Publicidade", "Todos", "Buscar um título…", "Buscar um título", "Categorias",
    "Filtrar por categoria", "Nenhum resultado nesta página.", "Dias",
    "Isekai", "Shōnen", "Shōjo", "Seinen", "Josei", "Yuri (GL)", "Yaoi (BL)", "Ação", "Aventura", "Comédia",
    "Romance", "Fantasia", "Slice of life", "Ficção científica", "Mistério", "Terror", "Esportes", "Mecha",
    "Donghua (chinês)",
    "Série de TV", "Formato curto", "Filme", "Especial", "OVA", "ONA (web)", "Videoclipe", "Light novel", "One-shot",
    "Em exibição", "Finalizado", "Ainda não lançado", "Em pausa", "Cancelado", "Em andamento",
    "Japão", "China", "Coreia do Sul", "Taiwan", "Hoje", "Ontem", "Amanhã", "data desconhecida",
    "Data a confirmar", "Estreia: {d}", "{n} episódios", "{n} capítulos", "desde {an}", "nº", "Episódio",
    "episódio", "estimado", " de {total}", "Horário", "horário de Paris", "Página no AniList",
    "Onde assistir legalmente?", "Onde ler manhwas legalmente?",
    "Animes: os lançamentos da semana",
    "Todos os novos episódios de anime, dia a dia, convertidos para o seu fuso horário, com as plataformas legais "
    "onde assistir.",
    "Calendário de animes: lançamentos e horários da semana",
    "Nenhuma exibição encontrada para este período.", "Próximo episódio", "Data de estreia no Japão",
    "O horário exato será adicionado assim que for conhecido.",
    "Ainda não há nenhuma plataforma legal indicada para esta série. Esta página será atualizada automaticamente "
    "assim que um lançamento for anunciado.",
    "Episódios da semana", "Todos os lançamentos da semana", "Adicionar à minha agenda",
    "Os próximos episódios entram na sua agenda, com um lembrete 10 minutos antes, e os horários se atualizam "
    "sozinhos.",
    "Google Agenda", "Arquivo .ics",
    "O arquivo .ics só adiciona os episódios já conhecidos, sem atualização automática. Os episódios “estimados” "
    "são calculados com base no horário da semana anterior.",
    "Horário estimado (mesmo dia e mesmo horário do episódio anterior), atualizado toda noite. ",
    "Exibição no Japão, horário convertido automaticamente. ",
    "A lista desta temporada ainda não está disponível.",
    "Animes: as próximas séries",
    "As novas séries e temporadas de anime anunciadas para os próximos três meses.",
    "Próximos animes: calendário das novas séries", "Nada previsto por enquanto.", "Animes: o catálogo",
    "Os {n} animes mais populares de todos os tempos, por ordem de popularidade, com as plataformas legais onde "
    "assistir. Busque um título ou filtre por categoria.",
    "Catálogo de animes: os mais populares e onde assistir", "Catálogo indisponível no momento.",
    "Lista indisponível no momento.", "Mangá: novidades no Japão",
    "As novas séries de mangá que começam no Japão neste mês e no próximo. Os volumes traduzidos costumam sair "
    "meses ou anos depois.",
    "Calendário de mangás: novas séries no Japão", "Manhwa: novidades em inglês",
    "Os manhwas (webtoons coreanos) lançados nos últimos meses e disponíveis legalmente em inglês, do mais recente "
    "ao mais antigo.",
    "Novos manhwas e webtoons para ler em inglês", "Manhwa: o catálogo em inglês",
    "{n} manhwas que dá para ler legalmente em inglês, em andamento ou finalizados, por ordem de popularidade. "
    "Busque um título ou filtre por categoria.",
    "Catálogo de manhwas: webtoons para ler legalmente em inglês", "Manhwa: os mais populares, em inglês",
    "Os manhwas em andamento mais acompanhados, por ordem de popularidade, só os que dá para ler legalmente em "
    "inglês.",
    "Manhwas populares para ler legalmente em inglês",
    "Clique em “+ Watchlist” em um card, ou adicione qualquer título à mão: para assistir, assistindo (com o seu "
    "episódio) ou assistido. Sua lista fica só neste navegador: sem conta, nada é enviado.",
    "Carregando…",
], ["Drama", "Ecchi", "Magical girl", "Música", "Psicológico", "Sobrenatural", "Suspense"])

JOURS_DE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MOIS_DE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober",
           "November", "Dezember"]
SAISONS_DE = {"WINTER": ("Winter", "Januar bis März"), "SPRING": ("Frühling", "April bis Juni"),
              "SUMMER": ("Sommer", "Juli bis September"), "FALL": ("Herbst", "Oktober bis Dezember")}

DE = _par_ordre([
    " um ",
    "Aktualisiert am {date} um {heure} Uhr (Pariser Zeit). Anime- und Mangadaten: {anilist} (inoffizielle Seite, "
    "nicht mit AniList verbunden). Japanische Sendezeiten werden automatisch umgerechnet; die Verfügbarkeit kann je "
    "nach Plattform und Land abweichen.",
    '<strong>Gut zu wissen:</strong> Die Zeiten sind die der japanischen Ausstrahlung, angezeigt in <span '
    'class="tz">Pariser Zeit</span><span class="tz-note" hidden> (für dich umgerechnet)</span>. Die Tage richten '
    "sich nach Pariser Zeit. Simulcasts mit deutschen Untertiteln erscheinen meist am selben Tag oder wenige Stunden "
    "später bei Crunchyroll, Netflix oder anderen Plattformen; deutsche Synchronfassungen kommen später und nicht "
    "für jede Serie.",
    "Anime {Saison}",
    "Alle {n} neuen Anime der Season {Saison} ({mois}): Starttermine, Folgenzahl und legale Plattformen zum "
    "Anschauen, vom meisterwarteten zum am wenigsten erwarteten.",
    "Anime {Saison}: die komplette Liste der neuen Anime dieser Season",
    "Neue Folgen von {titre} laufen in Japan jeden {jour} gegen {heure} Uhr (Pariser Zeit).",
    "Simulcasts mit Untertiteln erscheinen meist am selben Tag oder wenige Stunden später auf legalen Plattformen. "
    "Synchronfassungen kommen, falls es sie gibt, einige Wochen später.",
    "{titre}: Erscheinungsdatum und Uhrzeit der Folgen",
    "Wann kommt die nächste Folge von {titre}? Erscheinungsdatum und Uhrzeit, umgerechnet in deine Zeitzone, und "
    "legale Plattformen, um sie mit Untertiteln zu schauen.",
    "{titre}: Uhrzeit der nächsten Folge",
    "{titre}: Starttermin",
    "Starttermin des Anime {titre} ({date}) und legale Plattformen zum Anschauen.",
    "{titre}: Starttermin des Anime",
    "<p><strong>Herausgeber:</strong> {editeur}. Kontakt: {contact}.</p><p><strong>Hosting:</strong> GitHub Pages, "
    "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA.</p><p><strong>Daten:</strong> Die "
    "Informationen zu Anime und Manga stammen aus der öffentlichen AniList-API. Diese Seite ist weder mit AniList "
    "verbunden noch von AniList unterstützt. Titel, Bilder und Marken gehören ihren Inhabern.</p><p><strong>Links:"
    "</strong> Diese Seite verlinkt nur auf legale Streaming- und Leseplattformen sowie Shops. Einige Links sind "
    "Affiliate-Links.</p>",
    "<p>Diese Seite hat keine Konten und sammelt selbst keine personenbezogenen Daten.</p><p>Deine Watchlist wird "
    "nur in deinem Browser gespeichert (lokaler Speicher). Sie wird nie an unsere Server oder an andere gesendet. "
    "Wenn du die Daten dieser Seite im Browser löschst, ist sie weg.</p><p>Falls Werbung angezeigt wird, kann unser "
    "Werbepartner (zum Beispiel Google AdSense) Cookies setzen, um Besucher zu messen und Werbung zu "
    "personalisieren, nur mit deiner Einwilligung, die du jederzeit widerrufen kannst.</p><p>Über Affiliate-Links "
    "kann die Zielplattform erfahren, dass du von dieser Seite kommst.</p><p>Coverbilder werden von den Servern von "
    "AniList geladen.</p>",
    "<p>Zum Zählen der Besuche nutzen wir GoatCounter, ein Tool ohne Cookies, das keine personenbezogenen Daten "
    "sammelt: Es erfasst nur anonym die aufgerufene Seite, die verweisende Seite, den Gerätetyp und das Land.</p>",
    "Anime", "Manga", "Manhwa", "Watchlist", "Diese Woche", "Kommende Anime", "Katalog", "Neu in Japan",
    "Neu auf Englisch", "Beliebt auf Englisch", "Katalog", "Meine Watchlist", "Startseite",
    "Beschreibung ausblenden", "Impressum", "Datenschutz und Cookies",
    "Wir verlinken nur auf legale Plattformen. Einige Links sind Affiliate-Links: Wir erhalten eventuell eine "
    "Provision, ohne Mehrkosten für dich.",
    "Eine Idee, um die Seite zu verbessern?",
    "Ein Fehler, eine fehlende Kategorie, eine Plattform zum Hinzufügen… Sag es uns, es dauert 30 Sekunden.",
    "Feedback geben", "Werbung", "Alle", "Titel suchen…", "Titel suchen", "Kategorien", "Nach Kategorie filtern",
    "Keine Ergebnisse auf dieser Seite.", "Tage",
    "Isekai", "Shōnen", "Shōjo", "Seinen", "Josei", "Yuri (GL)", "Yaoi (BL)", "Action", "Abenteuer", "Komödie",
    "Romance", "Fantasy", "Slice of Life", "Science-Fiction", "Mystery", "Horror", "Sport", "Mecha",
    "Donghua (chinesisch)",
    "TV-Serie", "Kurzformat", "Film", "Special", "OVA", "ONA (Web)", "Musikvideo", "Light Novel", "One-Shot",
    "Läuft gerade", "Abgeschlossen", "Noch nicht erschienen", "Pausiert", "Abgebrochen", "Laufend",
    "Japan", "China", "Südkorea", "Taiwan", "Heute", "Gestern", "Morgen", "Datum unbekannt",
    "Datum noch offen", "Start: {d}", "{n} Folgen", "{n} Kapitel", "seit {an}", "Nr.", "Folge", "Folge",
    "geschätzt", " von {total}", "Uhrzeit", "Pariser Zeit", "AniList-Seite",
    "Wo legal schauen?", "Wo Manhwa legal lesen?",
    "Anime: die Neuerscheinungen der Woche",
    "Alle neuen Anime-Folgen Tag für Tag, umgerechnet in deine Zeitzone, mit den legalen Plattformen zum Anschauen.",
    "Anime-Kalender: Neuerscheinungen und Uhrzeiten der Woche",
    "Für diesen Zeitraum wurden keine Ausstrahlungen gefunden.", "Nächste Folge", "Starttermin in Japan",
    "Die genaue Uhrzeit wird ergänzt, sobald sie bekannt ist.",
    "Für diese Serie ist noch keine legale Plattform angegeben. Diese Seite wird automatisch aktualisiert, sobald "
    "eine Veröffentlichung angekündigt wird.",
    "Folgen der Woche", "Alle Neuerscheinungen der Woche", "Zu meinem Kalender hinzufügen",
    "Die nächsten Folgen werden zu deinem Kalender hinzugefügt, mit einer Erinnerung 10 Minuten vorher, und die "
    "Uhrzeiten aktualisieren sich von selbst.",
    "Google Kalender", ".ics-Datei",
    "Die .ics-Datei fügt nur bereits bekannte Folgen hinzu, ohne automatische Aktualisierung. „Geschätzte“ Folgen "
    "werden anhand der Uhrzeit der Vorwoche berechnet.",
    "Geschätzte Uhrzeit (gleicher Tag und gleiche Uhrzeit wie die vorige Folge), jede Nacht aktualisiert. ",
    "Ausstrahlung in Japan, Uhrzeit automatisch umgerechnet. ",
    "Die Liste dieser Season ist noch nicht verfügbar.",
    "Anime: die kommenden Serien",
    "Die neuen Anime-Serien und -Staffeln, die für die nächsten drei Monate angekündigt sind.",
    "Kommende Anime: Kalender der neuen Serien", "Derzeit nichts geplant.", "Anime: der Katalog",
    "Die {n} beliebtesten Anime aller Zeiten, nach Beliebtheit sortiert, mit den legalen Plattformen zum "
    "Anschauen. Suche einen Titel oder filtere nach Kategorie.",
    "Anime-Katalog: die beliebtesten und wo man sie schaut", "Katalog derzeit nicht verfügbar.",
    "Liste derzeit nicht verfügbar.", "Manga: Neues aus Japan",
    "Die neuen Mangaserien, die diesen und nächsten Monat in Japan starten. Übersetzte Bände erscheinen meist "
    "Monate oder Jahre später.",
    "Manga-Kalender: neue Serien in Japan", "Manhwa: neu auf Englisch",
    "Manhwa (koreanische Webtoons), die in den letzten Monaten gestartet sind und legal auf Englisch verfügbar "
    "sind, die neuesten zuerst.",
    "Neue Manhwa und Webtoons zum Lesen auf Englisch", "Manhwa: der Katalog auf Englisch",
    "{n} Manhwa, die man legal auf Englisch lesen kann, laufend oder abgeschlossen, nach Beliebtheit sortiert. "
    "Suche einen Titel oder filtere nach Kategorie.",
    "Manhwa-Katalog: Webtoons legal auf Englisch lesen", "Manhwa: die beliebtesten, auf Englisch",
    "Die meistverfolgten laufenden Manhwa, nach Beliebtheit sortiert, nur solche, die man legal auf Englisch "
    "lesen kann.",
    "Beliebte Manhwa legal auf Englisch lesen",
    "Klicke auf einer Karte auf „+ Watchlist“ oder füge einen beliebigen Titel von Hand hinzu: noch schauen, am "
    "Schauen (mit deiner Folge) oder gesehen. Deine Liste bleibt nur in diesem Browser: kein Konto, nichts wird "
    "gesendet.",
    "Wird geladen…",
], ["Drama", "Ecchi", "Magical Girl", "Musik", "Psychologisch", "Übernatürlich", "Thriller"])

JOURS_ID = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
MOIS_ID = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober",
           "November", "Desember"]
SAISONS_ID = {"WINTER": ("musim dingin", "Januari–Maret"), "SPRING": ("musim semi", "April–Juni"),
              "SUMMER": ("musim panas", "Juli–September"), "FALL": ("musim gugur", "Oktober–Desember")}

ID = _par_ordre([
    " pukul ",
    "Diperbarui pada {date} pukul {heure} (waktu Paris). Data anime dan manga: {anilist} (situs tidak resmi, tidak "
    "berafiliasi dengan AniList). Jam tayang Jepang dikonversi otomatis; ketersediaan bisa berbeda menurut platform "
    "dan negara.",
    '<strong>Perlu diketahui:</strong> jam yang tercantum adalah jam tayang di Jepang, ditampilkan dalam <span '
    'class="tz">waktu Paris</span><span class="tz-note" hidden> (sudah dikonversi untukmu)</span>. Pembagian hari '
    "mengikuti waktu Paris. Simulcast bersubtitle biasanya hadir di hari yang sama atau beberapa jam kemudian di "
    "Crunchyroll, Netflix, atau platform lain; versi dubbing datang belakangan, dan tidak untuk semua seri.",
    "Anime {saison}",
    "Semua {n} anime baru {saison} ({mois}): tanggal tayang, jumlah episode, dan platform legal untuk "
    "menontonnya, dari yang paling dinanti.",
    "Anime {saison}: daftar lengkap anime baru musim ini",
    "Episode baru {titre} tayang di Jepang setiap hari {jour} sekitar pukul {heure} (waktu Paris).",
    "Simulcast bersubtitle biasanya hadir di hari yang sama atau beberapa jam kemudian di platform legal. Versi "
    "dubbing, jika ada, datang beberapa minggu kemudian.",
    "{titre}: tanggal dan jam tayang episode",
    "Kapan episode berikutnya {titre} rilis? Tanggal dan jam tayang, dikonversi ke zona waktumu, serta platform "
    "legal untuk menontonnya dengan subtitle.",
    "{titre}: jam tayang episode berikutnya",
    "{titre}: tanggal tayang",
    "Tanggal tayang anime {titre} ({date}) dan platform legal untuk menontonnya.",
    "{titre}: tanggal tayang anime",
    "<p><strong>Penerbit:</strong> {editeur}. Kontak: {contact}.</p><p><strong>Hosting:</strong> GitHub Pages, "
    "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Amerika Serikat.</p><p><strong>Data:"
    "</strong> informasi anime dan manga berasal dari API publik AniList. Situs ini tidak berafiliasi dengan dan "
    "tidak didukung oleh AniList. Judul, gambar, dan merek dagang adalah milik pemiliknya.</p><p><strong>Tautan:"
    "</strong> situs ini hanya menautkan ke platform streaming dan baca yang legal serta toko. Beberapa tautan "
    "adalah tautan afiliasi.</p>",
    "<p>Situs ini tidak memiliki akun dan tidak mengumpulkan data pribadi apa pun.</p><p>Watchlist-mu hanya "
    "disimpan di browsermu (penyimpanan lokal). Watchlist tidak pernah dikirim ke server kami atau ke siapa pun. "
    "Menghapus data situs ini di browser akan menghapusnya.</p><p>Jika iklan ditampilkan, mitra iklan kami "
    "(misalnya Google AdSense) dapat memakai cookie untuk mengukur pengunjung dan mempersonalisasi iklan, hanya "
    "dengan persetujuanmu, yang bisa kamu tarik kapan saja.</p><p>Tautan afiliasi dapat memberi tahu platform "
    "tujuan bahwa kamu datang dari situs ini.</p><p>Gambar sampul dimuat dari server AniList.</p>",
    "<p>Untuk menghitung kunjungan kami memakai GoatCounter, alat tanpa cookie yang tidak mengumpulkan data pribadi: "
    "hanya mencatat secara anonim halaman yang dilihat, situs perujuk, jenis perangkat, dan negara.</p>",
    "Anime", "Manga", "Manhwa", "Watchlist", "Minggu ini", "Anime mendatang", "Katalog", "Baru di Jepang",
    "Baru dalam bahasa Inggris", "Populer dalam bahasa Inggris", "Katalog", "Watchlist saya", "beranda",
    "Sembunyikan deskripsi", "Informasi hukum", "Privasi dan cookie",
    "Kami hanya menautkan ke platform legal. Beberapa tautan adalah tautan afiliasi: kami mungkin mendapat komisi, "
    "tanpa biaya tambahan untukmu.",
    "Punya ide untuk memperbaiki situs ini?",
    "Bug, kategori yang kurang, platform yang perlu ditambahkan… Beri tahu kami, hanya 30 detik.",
    "Beri masukan", "Iklan", "Semua", "Cari judul…", "Cari judul", "Kategori", "Saring menurut kategori",
    "Tidak ada hasil di halaman ini.", "Hari",
    "Isekai", "Shōnen", "Shōjo", "Seinen", "Josei", "Yuri (GL)", "Yaoi (BL)", "Aksi", "Petualangan", "Komedi",
    "Romansa", "Fantasi", "Slice of life", "Fiksi ilmiah", "Misteri", "Horor", "Olahraga", "Mecha",
    "Donghua (Tiongkok)",
    "Serial TV", "Format pendek", "Film", "Spesial", "OVA", "ONA (web)", "Video musik", "Light novel", "One-shot",
    "Sedang tayang", "Selesai", "Belum rilis", "Hiatus", "Dibatalkan", "Berlanjut",
    "Jepang", "Tiongkok", "Korea Selatan", "Taiwan", "Hari ini", "Kemarin", "Besok", "tanggal belum diketahui",
    "Tanggal belum pasti", "Mulai: {d}", "{n} episode", "{n} chapter", "sejak {an}", "No.", "Episode", "episode",
    "perkiraan", " dari {total}", "Jam", "waktu Paris", "Halaman AniList",
    "Nonton legal di mana?", "Baca manhwa legal di mana?",
    "Anime: jadwal rilis minggu ini",
    "Semua episode anime baru hari demi hari, dikonversi ke zona waktumu, beserta platform legal untuk menontonnya.",
    "Kalender anime: rilis dan jam tayang minggu ini",
    "Tidak ada penayangan untuk periode ini.", "Episode berikutnya", "Tanggal tayang di Jepang",
    "Jam pastinya akan ditambahkan begitu diketahui.",
    "Belum ada platform legal untuk seri ini. Halaman ini akan diperbarui otomatis begitu penayangan diumumkan.",
    "Episode minggu ini", "Semua rilis minggu ini", "Tambahkan ke kalenderku",
    "Episode berikutnya ditambahkan ke kalendermu, dengan pengingat 10 menit sebelumnya, dan jamnya diperbarui "
    "otomatis.",
    "Google Kalender", "File .ics",
    "File .ics hanya menambahkan episode yang sudah diketahui, tanpa pembaruan otomatis. Episode “perkiraan” "
    "dihitung dari jam tayang minggu sebelumnya.",
    "Jam perkiraan (hari dan jam yang sama dengan episode sebelumnya), diperbarui setiap malam. ",
    "Tayang di Jepang, jam dikonversi otomatis. ",
    "Daftar musim ini belum tersedia.",
    "Anime: seri mendatang",
    "Seri dan musim anime baru yang diumumkan untuk tiga bulan ke depan.",
    "Anime mendatang: kalender seri baru", "Belum ada jadwal untuk saat ini.", "Anime: katalog",
    "{n} anime terpopuler sepanjang masa, diurutkan menurut popularitas, beserta platform legal untuk menontonnya. "
    "Cari judul atau saring menurut kategori.",
    "Katalog anime: yang terpopuler dan tempat menontonnya", "Katalog belum tersedia saat ini.",
    "Daftar belum tersedia saat ini.", "Manga: seri baru di Jepang",
    "Seri manga baru yang mulai terbit di Jepang bulan ini dan bulan depan. Volume terjemahan biasanya terbit "
    "berbulan-bulan atau bertahun-tahun kemudian.",
    "Kalender manga: seri baru di Jepang", "Manhwa: baru dalam bahasa Inggris",
    "Manhwa (webtoon Korea) yang rilis beberapa bulan terakhir dan bisa dibaca legal dalam bahasa Inggris, dari "
    "yang terbaru.",
    "Manhwa dan webtoon baru untuk dibaca dalam bahasa Inggris", "Manhwa: katalog dalam bahasa Inggris",
    "{n} manhwa yang bisa dibaca legal dalam bahasa Inggris, berlanjut atau selesai, diurutkan menurut popularitas. "
    "Cari judul atau saring menurut kategori.",
    "Katalog manhwa: webtoon untuk dibaca legal dalam bahasa Inggris", "Manhwa: terpopuler, dalam bahasa Inggris",
    "Manhwa berlanjut yang paling banyak diikuti, diurutkan menurut popularitas, hanya yang bisa dibaca legal dalam "
    "bahasa Inggris.",
    "Manhwa populer untuk dibaca legal dalam bahasa Inggris",
    "Klik “+ Watchlist” pada kartu, atau tambahkan judul apa pun secara manual: mau ditonton, sedang ditonton "
    "(dengan episodemu), atau sudah ditonton. Daftarmu hanya ada di browser ini: tanpa akun, tidak ada yang dikirim.",
    "Memuat…",
], ["Drama", "Ecchi", "Magical girl", "Musik", "Psikologis", "Supernatural", "Thriller"])

# Ajouts postérieurs (hors de l'ordre des listes ci-dessus).
for _dico, _txt in ((EN, " (Japan date)"), (ZH, "（日本日期）"), (NL, " (datum in Japan)"),
                    (ES, " (fecha en Japón)"), (PT, " (data no Japão)"), (DE, " (Datum in Japan)"),
                    (ID, " (tanggal di Jepang)")):
    _dico[" (date au Japon)"] = _txt
for _dico, _txt in ((EN, "Filter"), (ZH, "篩選"), (NL, "Filteren"), (ES, "Filtrar"), (PT, "Filtrar"),
                    (DE, "Filtern"), (ID, "Saring")):
    _dico["Filtrer"] = _txt

TRAD = {"en": EN, "zh": ZH, "nl": NL, "es": ES, "pt": PT, "de": DE, "id": ID}
JOURS_L = {"en": JOURS_EN, "zh": JOURS_ZH, "nl": JOURS_NL, "es": JOURS_ES, "pt": JOURS_PT, "de": JOURS_DE,
           "id": JOURS_ID}
MOIS_L = {"en": MOIS_EN, "zh": MOIS_ZH, "nl": MOIS_NL, "es": MOIS_ES, "pt": MOIS_PT, "de": MOIS_DE, "id": MOIS_ID}
SAISONS_L = {"en": SAISONS_EN, "zh": SAISONS_ZH, "nl": SAISONS_NL, "es": SAISONS_ES, "pt": SAISONS_PT,
             "de": SAISONS_DE, "id": SAISONS_ID}

// Watchlist : liste gardée uniquement dans le navigateur du visiteur (localStorage).
var LANGUE = (document.documentElement.lang || 'fr').slice(0, 2);  // fr, en, zh, nl
var EN = LANGUE === 'en';
// T(texte français, texte anglais) : renvoie le texte dans la langue de la page.
// Chinois et néerlandais : dictionnaire ci-dessous (clé = texte français), sinon anglais.
var TRAD_JS = {
  zh: {
    '✓ Dans ma watchlist': '✓ 已在待看清單', 'Rechercher dans ma watchlist…': '搜尋我的待看清單…',
    'Rechercher dans ma watchlist': '搜尋我的待看清單', 'Anime': '動畫', 'Manga': '漫畫', 'Manhwa': '韓漫',
    '<summary>⇄ Transférer ma watchlist vers un autre appareil</summary>': '<summary>⇄ 把待看清單轉移到其他裝置</summary>',
    '<p class="petit">Le plus simple : appuyez sur « Partager le lien », envoyez-le-vous (message, e-mail…) ': '<p class="petit">最簡單的方法：點「分享連結」，傳給自己（訊息、電子郵件…），',
    'et ouvrez-le sur l\u2019autre appareil : la watchlist s\u2019importe toute seule. ': '再到另一台裝置上打開，清單就會自動匯入。',
    'Sinon, copiez le code ou téléchargez le fichier, puis collez-le ou choisissez-le sur l\u2019autre appareil et appuyez sur « Importer ». ': '也可以複製代碼或下載檔案，在另一台裝置上貼上或選擇檔案，再點「匯入」。',
    'Les titres sont ajoutés à la liste existante ; pour un même titre, la version la plus récente est gardée.</p>': '作品會加入現有清單；同一部作品會保留最新的版本。</p>',
    '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Partager le lien</button><button type="button" class="filtre" data-action="copier">Copier mon code</button>': '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">分享連結</button><button type="button" class="filtre" data-action="copier">複製我的代碼</button>',
    '<button type="button" class="filtre" data-action="fichier">Télécharger le fichier</button></div>': '<button type="button" class="filtre" data-action="fichier">下載檔案</button></div>',
    '<textarea class="code-transfert" rows="3" placeholder="Collez ici le code de votre autre appareil…" aria-label="Code de transfert"></textarea>': '<textarea class="code-transfert" rows="3" placeholder="在這裡貼上另一台裝置的代碼…" aria-label="轉移代碼"></textarea>',
    '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importer</button>': '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">匯入</button>',
    '<label class="filtre">Choisir un fichier<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>': '<label class="filtre">選擇檔案<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>',
    'Lien ou code non reconnu. Vérifiez qu\u2019il est complet.': '無法辨識連結或代碼，請確認是否完整。',
    ' titre(s) importé(s).': ' 部作品已匯入。', 'Rien de nouveau à importer.': '沒有新的作品可匯入。',
    'Code ou fichier non reconnu. Vérifiez qu\u2019il est complet.': '無法辨識代碼或檔案，請確認是否完整。',
    'Ma watchlist KoyomiAsia': '我的 KoyomiAsia 待看清單',
    'Choisissez où envoyer le lien, puis ouvrez-le sur l\u2019autre appareil.': '選擇要傳送連結的地方，再到另一台裝置上打開。',
    'Lien copié ! Ouvrez-le sur l\u2019autre appareil.': '已複製連結！請在另一台裝置上打開。',
    'Lien affiché ci-dessus : copiez-le à la main.': '連結顯示在上方，請手動複製。',
    'Code copié ! Collez-le sur votre autre appareil.': '已複製代碼！請貼到另一台裝置上。',
    'Code affiché ci-dessus : copiez-le à la main.': '代碼顯示在上方，請手動複製。',
    'Fichier téléchargé.': '檔案已下載。',
    '+ Ajouter un titre qui n\'est pas sur le site': '+ 新增本站沒有的作品',
    'Titre': '作品名稱', 'ex. Frieren': '例如：葬送的芙莉蓮', 'Statut': '狀態',
    'À voir': '想看', 'En cours': '在看', 'Vu': '看完', 'Vus': '看完',
    'Épisode / chapitre': '集數／話數', 'ex. 12': '例如：12', 'Saison / tome': '季／集', 'ex. 2': '例如：2',
    'Nombre total (facultatif)': '總數（選填）', 'ex. 24': '例如：24', 'Lien (facultatif)': '連結（選填）',
    'Ajouter': '新增', ' · ajouté le ': ' · 加入於 ', 'fr-FR': 'zh-TW',
    'Saison ': 'S', 'Tome ': 'Vol. ', 'Saison': '季', 'Tome': '冊',
    'Numéro de saison': '第幾季', 'Numéro de tome': '第幾冊',
    'Épisode': '集數', 'Chapitre': '話數', 'Pas commencé': '還沒開始', 'Épisode ': 'EP ', 'Chapitre ': 'Ch. ',
    'Mon lien': '我的連結', 'Fiche AniList': 'AniList 頁面', 'Retirer': '移除',
    'Tous': '全部', 'Animes': '動畫', 'Catégories': '分類', 'Filtrer par catégorie': '依分類篩選',
    'Aucun titre ne correspond à la recherche.': '沒有符合搜尋的作品。',
    'Votre watchlist est vide. Cliquez sur « + Watchlist » sur une carte, ou ajoutez un titre avec le formulaire ci-dessus.': '你的待看清單是空的。點作品卡片上的「+ Watchlist」，或用上方表單新增作品。',
    'Afficher la description': '顯示說明', 'Masquer la description': '隱藏說明',
    ' à ': ' ', 'votre heure locale': '你的當地時間'
  },
  nl: {
    '✓ Dans ma watchlist': '✓ In mijn watchlist', 'Rechercher dans ma watchlist…': 'Zoek in mijn watchlist…',
    'Rechercher dans ma watchlist': 'Zoek in mijn watchlist', 'Anime': 'Anime', 'Manga': 'Manga', 'Manhwa': 'Manhwa',
    '<summary>⇄ Transférer ma watchlist vers un autre appareil</summary>': '<summary>⇄ Mijn watchlist naar een ander apparaat overzetten</summary>',
    '<p class="petit">Le plus simple : appuyez sur « Partager le lien », envoyez-le-vous (message, e-mail…) ': '<p class="petit">Het makkelijkst: tik op “Link delen”, stuur hem naar jezelf (bericht, e-mail…) ',
    'et ouvrez-le sur l\u2019autre appareil : la watchlist s\u2019importe toute seule. ': 'en open hem op het andere apparaat: de watchlist wordt vanzelf geïmporteerd. ',
    'Sinon, copiez le code ou téléchargez le fichier, puis collez-le ou choisissez-le sur l\u2019autre appareil et appuyez sur « Importer ». ': 'Of kopieer de code of download het bestand, plak of kies het op het andere apparaat en tik op “Importeren”. ',
    'Les titres sont ajoutés à la liste existante ; pour un même titre, la version la plus récente est gardée.</p>': 'Titels worden aan de bestaande lijst toegevoegd; bij dezelfde titel blijft de nieuwste versie bewaard.</p>',
    '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Partager le lien</button><button type="button" class="filtre" data-action="copier">Copier mon code</button>': '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Link delen</button><button type="button" class="filtre" data-action="copier">Mijn code kopiëren</button>',
    '<button type="button" class="filtre" data-action="fichier">Télécharger le fichier</button></div>': '<button type="button" class="filtre" data-action="fichier">Bestand downloaden</button></div>',
    '<textarea class="code-transfert" rows="3" placeholder="Collez ici le code de votre autre appareil…" aria-label="Code de transfert"></textarea>': '<textarea class="code-transfert" rows="3" placeholder="Plak hier de code van je andere apparaat…" aria-label="Overdrachtscode"></textarea>',
    '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importer</button>': '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importeren</button>',
    '<label class="filtre">Choisir un fichier<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>': '<label class="filtre">Bestand kiezen<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>',
    'Lien ou code non reconnu. Vérifiez qu\u2019il est complet.': 'Link of code niet herkend. Controleer of hij volledig is.',
    ' titre(s) importé(s).': ' titel(s) geïmporteerd.', 'Rien de nouveau à importer.': 'Niets nieuws om te importeren.',
    'Code ou fichier non reconnu. Vérifiez qu\u2019il est complet.': 'Code of bestand niet herkend. Controleer of het volledig is.',
    'Ma watchlist KoyomiAsia': 'Mijn KoyomiAsia-watchlist',
    'Choisissez où envoyer le lien, puis ouvrez-le sur l\u2019autre appareil.': 'Kies waar je de link naartoe stuurt en open hem op het andere apparaat.',
    'Lien copié ! Ouvrez-le sur l\u2019autre appareil.': 'Link gekopieerd! Open hem op het andere apparaat.',
    'Lien affiché ci-dessus : copiez-le à la main.': 'Link staat hierboven: kopieer hem handmatig.',
    'Code copié ! Collez-le sur votre autre appareil.': 'Code gekopieerd! Plak hem op je andere apparaat.',
    'Code affiché ci-dessus : copiez-le à la main.': 'Code staat hierboven: kopieer hem handmatig.',
    'Fichier téléchargé.': 'Bestand gedownload.',
    '+ Ajouter un titre qui n\'est pas sur le site': '+ Een titel toevoegen die niet op de site staat',
    'Titre': 'Titel', 'ex. Frieren': 'bv. Frieren', 'Statut': 'Status',
    'À voir': 'Nog kijken', 'En cours': 'Bezig', 'Vu': 'Gezien', 'Vus': 'Gezien',
    'Épisode / chapitre': 'Aflevering / hoofdstuk', 'ex. 12': 'bv. 12', 'Saison / tome': 'Seizoen / volume', 'ex. 2': 'bv. 2',
    'Nombre total (facultatif)': 'Totaal aantal (optioneel)', 'ex. 24': 'bv. 24', 'Lien (facultatif)': 'Link (optioneel)',
    'Ajouter': 'Toevoegen', ' · ajouté le ': ' · toegevoegd op ', 'fr-FR': 'nl-NL',
    'Saison ': 'Seizoen ', 'Tome ': 'Volume ', 'Saison': 'Seizoen', 'Tome': 'Volume',
    'Numéro de saison': 'Seizoensnummer', 'Numéro de tome': 'Volumenummer',
    'Épisode': 'Aflevering', 'Chapitre': 'Hoofdstuk', 'Pas commencé': 'Nog niet begonnen', 'Épisode ': 'Aflevering ', 'Chapitre ': 'Hoofdstuk ',
    'Mon lien': 'Mijn link', 'Fiche AniList': 'AniList-pagina', 'Retirer': 'Verwijderen',
    'Tous': 'Alle', 'Animes': 'Anime', 'Catégories': 'Categorieën', 'Filtrer par catégorie': 'Filteren op categorie',
    'Aucun titre ne correspond à la recherche.': 'Geen titel komt overeen met je zoekopdracht.',
    'Votre watchlist est vide. Cliquez sur « + Watchlist » sur une carte, ou ajoutez un titre avec le formulaire ci-dessus.': 'Je watchlist is leeg. Klik op “+ Watchlist” op een kaart, of voeg een titel toe met het formulier hierboven.',
    'Afficher la description': 'Beschrijving tonen', 'Masquer la description': 'Beschrijving verbergen',
    ' à ': ' om ', 'votre heure locale': 'jouw lokale tijd'
  }
};
// Espagnol, portugais, allemand, indonésien : même ordre que le dictionnaire chinois ci-dessus.
(function () {
  var cles = Object.keys(TRAD_JS.zh);
  function ordre(l) { var d = {}; cles.forEach(function (k, i) { d[k] = l[i]; }); return d; }
  function html(sum, p1, p2, p3, p4, lien, copier, fichier, coller, codeLbl, importer, choisir) {
    return ['<summary>⇄ ' + sum + '</summary>', '<p class="petit">' + p1, p2, p3, p4 + '</p>',
      '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">' + lien + '</button><button type="button" class="filtre" data-action="copier">' + copier + '</button>',
      '<button type="button" class="filtre" data-action="fichier">' + fichier + '</button></div>',
      '<textarea class="code-transfert" rows="3" placeholder="' + coller + '" aria-label="' + codeLbl + '"></textarea>',
      '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">' + importer + '</button>',
      '<label class="filtre">' + choisir + '<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>'];
  }
  TRAD_JS.es = ordre(['✓ En mi watchlist', 'Buscar en mi watchlist…', 'Buscar en mi watchlist', 'Anime', 'Manga', 'Manhwa'].concat(
    html('Pasar mi watchlist a otro dispositivo', 'Lo más fácil: toca «Compartir enlace», envíatelo (mensaje, correo…) ',
      'y ábrelo en el otro dispositivo: la watchlist se importa sola. ',
      'Si no, copia el código o descarga el archivo, pégalo o elígelo en el otro dispositivo y toca «Importar». ',
      'Los títulos se añaden a la lista existente; para un mismo título se guarda la versión más reciente.',
      'Compartir enlace', 'Copiar mi código', 'Descargar el archivo', 'Pega aquí el código de tu otro dispositivo…',
      'Código de transferencia', 'Importar', 'Elegir un archivo'),
    ['Enlace o código no reconocido. Comprueba que esté completo.', ' título(s) importado(s).', 'Nada nuevo que importar.',
     'Código o archivo no reconocido. Comprueba que esté completo.', 'Mi watchlist de KoyomiAsia',
     'Elige dónde enviar el enlace y ábrelo en el otro dispositivo.', '¡Enlace copiado! Ábrelo en el otro dispositivo.',
     'Enlace mostrado arriba: cópialo a mano.', '¡Código copiado! Pégalo en tu otro dispositivo.', 'Código mostrado arriba: cópialo a mano.',
     'Archivo descargado.', '+ Añadir un título que no está en el sitio', 'Título', 'ej. Frieren', 'Estado',
     'Por ver', 'Viendo', 'Visto', 'Vistos', 'Episodio / capítulo', 'ej. 12', 'Temporada / tomo', 'ej. 2',
     'Total (opcional)', 'ej. 24', 'Enlace (opcional)', 'Añadir', ' · añadido el ', 'es-ES',
     'Temporada ', 'Tomo ', 'Temporada', 'Tomo', 'Número de temporada', 'Número de tomo', 'Episodio', 'Capítulo',
     'Sin empezar', 'Episodio ', 'Capítulo ', 'Mi enlace', 'Ficha de AniList', 'Quitar', 'Todos', 'Anime',
     'Categorías', 'Filtrar por categoría', 'Ningún título coincide con la búsqueda.',
     'Tu watchlist está vacía. Haz clic en «+ Watchlist» en una tarjeta, o añade un título con el formulario de arriba.',
     'Mostrar la descripción', 'Ocultar la descripción', ' a las ', 'tu hora local']));
  TRAD_JS.pt = ordre(['✓ Na minha watchlist', 'Buscar na minha watchlist…', 'Buscar na minha watchlist', 'Anime', 'Mangá', 'Manhwa'].concat(
    html('Passar minha watchlist para outro aparelho', 'O mais fácil: toque em “Compartilhar link”, envie para você mesmo (mensagem, e-mail…) ',
      'e abra no outro aparelho: a watchlist é importada sozinha. ',
      'Ou copie o código ou baixe o arquivo, cole ou escolha no outro aparelho e toque em “Importar”. ',
      'Os títulos são adicionados à lista existente; para um mesmo título, fica a versão mais recente.',
      'Compartilhar link', 'Copiar meu código', 'Baixar o arquivo', 'Cole aqui o código do seu outro aparelho…',
      'Código de transferência', 'Importar', 'Escolher um arquivo'),
    ['Link ou código não reconhecido. Verifique se está completo.', ' título(s) importado(s).', 'Nada novo para importar.',
     'Código ou arquivo não reconhecido. Verifique se está completo.', 'Minha watchlist do KoyomiAsia',
     'Escolha onde enviar o link e abra no outro aparelho.', 'Link copiado! Abra no outro aparelho.',
     'Link exibido acima: copie à mão.', 'Código copiado! Cole no seu outro aparelho.', 'Código exibido acima: copie à mão.',
     'Arquivo baixado.', '+ Adicionar um título que não está no site', 'Título', 'ex.: Frieren', 'Status',
     'Para assistir', 'Assistindo', 'Assistido', 'Assistidos', 'Episódio / capítulo', 'ex.: 12', 'Temporada / volume', 'ex.: 2',
     'Total (opcional)', 'ex.: 24', 'Link (opcional)', 'Adicionar', ' · adicionado em ', 'pt-BR',
     'Temporada ', 'Volume ', 'Temporada', 'Volume', 'Número da temporada', 'Número do volume', 'Episódio', 'Capítulo',
     'Não começado', 'Episódio ', 'Capítulo ', 'Meu link', 'Página no AniList', 'Remover', 'Todos', 'Anime',
     'Categorias', 'Filtrar por categoria', 'Nenhum título corresponde à busca.',
     'Sua watchlist está vazia. Clique em “+ Watchlist” em um card, ou adicione um título com o formulário acima.',
     'Mostrar a descrição', 'Ocultar a descrição', ' às ', 'seu horário local']));
  TRAD_JS.de = ordre(['✓ In meiner Watchlist', 'In meiner Watchlist suchen…', 'In meiner Watchlist suchen', 'Anime', 'Manga', 'Manhwa'].concat(
    html('Meine Watchlist auf ein anderes Gerät übertragen', 'Am einfachsten: Tippe auf „Link teilen“, schick ihn dir selbst (Nachricht, E-Mail…) ',
      'und öffne ihn auf dem anderen Gerät: Die Watchlist wird automatisch importiert. ',
      'Oder kopiere den Code bzw. lade die Datei herunter, füge sie auf dem anderen Gerät ein oder wähle sie aus und tippe auf „Importieren“. ',
      'Die Titel werden zur bestehenden Liste hinzugefügt; beim selben Titel bleibt die neueste Version erhalten.',
      'Link teilen', 'Meinen Code kopieren', 'Datei herunterladen', 'Füge hier den Code deines anderen Geräts ein…',
      'Übertragungscode', 'Importieren', 'Datei auswählen'),
    ['Link oder Code nicht erkannt. Prüfe, ob er vollständig ist.', ' Titel importiert.', 'Nichts Neues zu importieren.',
     'Code oder Datei nicht erkannt. Prüfe, ob alles vollständig ist.', 'Meine KoyomiAsia-Watchlist',
     'Wähle, wohin du den Link schickst, und öffne ihn auf dem anderen Gerät.', 'Link kopiert! Öffne ihn auf dem anderen Gerät.',
     'Link steht oben: Kopiere ihn von Hand.', 'Code kopiert! Füge ihn auf deinem anderen Gerät ein.', 'Code steht oben: Kopiere ihn von Hand.',
     'Datei heruntergeladen.', '+ Einen Titel hinzufügen, der nicht auf der Seite ist', 'Titel', 'z. B. Frieren', 'Status',
     'Noch schauen', 'Am Schauen', 'Gesehen', 'Gesehen', 'Folge / Kapitel', 'z. B. 12', 'Staffel / Band', 'z. B. 2',
     'Gesamtzahl (optional)', 'z. B. 24', 'Link (optional)', 'Hinzufügen', ' · hinzugefügt am ', 'de-DE',
     'Staffel ', 'Band ', 'Staffel', 'Band', 'Staffelnummer', 'Bandnummer', 'Folge', 'Kapitel',
     'Nicht begonnen', 'Folge ', 'Kapitel ', 'Mein Link', 'AniList-Seite', 'Entfernen', 'Alle', 'Anime',
     'Kategorien', 'Nach Kategorie filtern', 'Kein Titel passt zur Suche.',
     'Deine Watchlist ist leer. Klicke auf einer Karte auf „+ Watchlist“ oder füge einen Titel mit dem Formular oben hinzu.',
     'Beschreibung einblenden', 'Beschreibung ausblenden', ' um ', 'deine Ortszeit']));
  TRAD_JS.id = ordre(['✓ Ada di watchlist', 'Cari di watchlist saya…', 'Cari di watchlist saya', 'Anime', 'Manga', 'Manhwa'].concat(
    html('Pindahkan watchlist ke perangkat lain', 'Cara termudah: ketuk “Bagikan tautan”, kirim ke dirimu sendiri (pesan, email…) ',
      'lalu buka di perangkat lain: watchlist akan terimpor otomatis. ',
      'Atau salin kodenya atau unduh filenya, lalu tempel atau pilih di perangkat lain dan ketuk “Impor”. ',
      'Judul ditambahkan ke daftar yang sudah ada; untuk judul yang sama, versi terbaru yang disimpan.',
      'Bagikan tautan', 'Salin kode saya', 'Unduh file', 'Tempel kode dari perangkat lainmu di sini…',
      'Kode transfer', 'Impor', 'Pilih file'),
    ['Tautan atau kode tidak dikenali. Pastikan sudah lengkap.', ' judul diimpor.', 'Tidak ada yang baru untuk diimpor.',
     'Kode atau file tidak dikenali. Pastikan sudah lengkap.', 'Watchlist KoyomiAsia saya',
     'Pilih tujuan pengiriman tautan, lalu buka di perangkat lain.', 'Tautan disalin! Buka di perangkat lain.',
     'Tautan ada di atas: salin secara manual.', 'Kode disalin! Tempel di perangkat lainmu.', 'Kode ada di atas: salin secara manual.',
     'File diunduh.', '+ Tambahkan judul yang tidak ada di situs', 'Judul', 'mis. Frieren', 'Status',
     'Mau ditonton', 'Sedang ditonton', 'Sudah ditonton', 'Sudah ditonton', 'Episode / chapter', 'mis. 12', 'Season / volume', 'mis. 2',
     'Jumlah total (opsional)', 'mis. 24', 'Tautan (opsional)', 'Tambah', ' · ditambahkan ', 'id-ID',
     'Season ', 'Vol. ', 'Season', 'Volume', 'Nomor season', 'Nomor volume', 'Episode', 'Chapter',
     'Belum mulai', 'Episode ', 'Chapter ', 'Tautan saya', 'Halaman AniList', 'Hapus', 'Semua', 'Anime',
     'Kategori', 'Saring menurut kategori', 'Tidak ada judul yang cocok.',
     'Watchlist-mu masih kosong. Klik “+ Watchlist” pada kartu, atau tambahkan judul dengan formulir di atas.',
     'Tampilkan deskripsi', 'Sembunyikan deskripsi', ' pukul ', 'waktu lokalmu']));
  Object.keys(TRAD_JS).forEach(function (l) {
    if (Object.keys(TRAD_JS[l]).some(function (k) { return TRAD_JS[l][k] === undefined; })) console.warn('TRAD_JS incomplet : ' + l);
  });
})();
// Ajouts postérieurs (hors de l'ordre des listes ci-dessus).
(function () {
  var plus = { 'Filtrer': { zh: '篩選', nl: 'Filteren', es: 'Filtrar', pt: 'Filtrar', de: 'Filtern', id: 'Saring' } };
  Object.keys(plus).forEach(function (k) { Object.keys(plus[k]).forEach(function (l) { TRAD_JS[l][k] = plus[k][l]; }); });
})();
// Menu des langues : se ferme quand on clique ailleurs.
document.addEventListener('click', function (ev) {
  document.querySelectorAll('details.langue[open]').forEach(function (d) { if (!d.contains(ev.target)) d.removeAttribute('open'); });
});
function T(fr, en) {
  if (LANGUE === 'fr') return fr;
  var d = TRAD_JS[LANGUE];
  return (d && d[fr] !== undefined) ? d[fr] : en;
}
(function () {
  var CLE = 'koyomiasia-deja-vus';
  function lire() { try { return JSON.parse(localStorage.getItem(CLE)) || {}; } catch (e) { return {}; } }
  function ecrire(l) { try { localStorage.setItem(CLE, JSON.stringify(l)); } catch (e) {} }

  function majBouton(b, vu) {
    b.setAttribute('aria-pressed', vu ? 'true' : 'false');
    b.textContent = vu ? T('✓ Dans ma watchlist', '✓ In my watchlist') : '+ Watchlist';
  }

  var liste = lire();
  document.querySelectorAll('button.vu').forEach(function (b) {
    majBouton(b, !!liste[b.dataset.id]);
    b.addEventListener('click', function () {
      var l = lire(), id = b.dataset.id;
      if (l[id]) { delete l[id]; }
      else {
        var carte = b.closest('.carte');
        l[id] = { t: b.dataset.titre, img: b.dataset.img, url: b.dataset.url, type: b.dataset.type, s: 'avoir', ep: 0, total: parseInt(b.dataset.total, 10) || 0, nsa: parseInt(b.dataset.saisons, 10) || 0,
                  cat: carte ? (carte.dataset.cat || '') : '', d: Date.now() };
      }
      ecrire(l);
      document.querySelectorAll('button.vu[data-id="' + id + '"]').forEach(function (x) { majBouton(x, !!l[id]); });
    });
  });

  var zone = document.getElementById('liste-vus');
  if (!zone) return;
  var CATEGORIES = [];
  try { CATEGORIES = JSON.parse(zone.dataset.categories || '[]'); } catch (e) {}
  var filtreActif = '', typeActif = ''; var filtresOuverts = false;
  var NOMS_TYPES = { anime: T('Anime', 'Anime'), manga: T('Manga', 'Manga'), manhwa: T('Manhwa', 'Manhwa') };
  var recherche = el0('input', { id: 'recherche', 'class': 'recherche', type: 'search',
    placeholder: T('Rechercher dans ma watchlist…', 'Search my watchlist…'), 'aria-label': T('Rechercher dans ma watchlist', 'Search my watchlist'), autocomplete: 'off' });
  zone.parentNode.insertBefore(recherche, zone);
  recherche.addEventListener('input', function () { afficher(); });

  // ---- Transfert vers un autre appareil (code à copier ou fichier), sans compte ----
  function encoder(l) { return 'KOYO1:' + btoa(unescape(encodeURIComponent(JSON.stringify(l)))); }
  // Version compressée (plus courte) pour le lien de partage.
  function b64url(bytes) { var s = ''; bytes.forEach(function (b) { s += String.fromCharCode(b); });
    return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function deb64url(t) { t = t.replace(/-/g, '+').replace(/_/g, '/'); var s = atob(t), a = new Uint8Array(s.length);
    for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return a; }
  function compresser(l) {
    var brut = new TextEncoder().encode(JSON.stringify(l));
    if (!window.CompressionStream) return Promise.resolve(encoder(l));
    return new Response(new Blob([brut]).stream().pipeThrough(new CompressionStream('deflate-raw')))
      .arrayBuffer().then(function (buf) { return 'KOYO2:' + b64url(new Uint8Array(buf)); });
  }
  function decompresser(txt) {
    return new Response(new Blob([deb64url(txt.slice(6))]).stream().pipeThrough(new DecompressionStream('deflate-raw')))
      .text();
  }
  function decoder(txt) {
    txt = (txt || '').trim();
    var json = txt.indexOf('KOYO1:') === 0 ? decodeURIComponent(escape(atob(txt.slice(6).replace(/\s+/g, '')))) : txt;
    var brut = JSON.parse(json), propre = {};
    if (!brut || typeof brut !== 'object') throw new Error('format');
    Object.keys(brut).forEach(function (id) {
      var x = brut[id];
      if (!x || typeof x.t !== 'string' || !/^[\w-]{1,40}$/.test(id)) return;
      propre[id] = {
        t: x.t.slice(0, 200), type: ['anime', 'manga', 'manhwa'].indexOf(x.type) >= 0 ? x.type : 'anime',
        s: ['avoir', 'encours', 'vu'].indexOf(x.s) >= 0 ? x.s : 'vu',
        ep: Math.max(0, parseInt(x.ep, 10) || 0), sa: Math.max(1, parseInt(x.sa, 10) || 1),
        total: Math.max(0, parseInt(x.total, 10) || 0), nsa: Math.max(0, parseInt(x.nsa, 10) || 0),
        img: /^https:\/\//.test(x.img || '') ? x.img : '', url: /^https:\/\//.test(x.url || '') ? x.url : '',
        lien: /^https?:\/\//i.test(x.lien || '') ? x.lien : '', cat: typeof x.cat === 'string' ? x.cat.slice(0, 300) : '',
        d: parseInt(x.d, 10) || Date.now()
      };
    });
    return propre;
  }
  var transfert = el0('details', { 'class': 'ajout' });
  transfert.innerHTML = T('<summary>⇄ Transférer ma watchlist vers un autre appareil</summary>', '<summary>⇄ Move my watchlist to another device</summary>')
    + T('<p class="petit">Le plus simple : appuyez sur « Partager le lien », envoyez-le-vous (message, e-mail…) ', '<p class="petit">Easiest: tap “Share link”, send it to yourself (message, email…) ')
    + T('et ouvrez-le sur l\u2019autre appareil : la watchlist s\u2019importe toute seule. ', 'and open it on the other device: the watchlist imports itself. ')
    + T('Sinon, copiez le code ou téléchargez le fichier, puis collez-le ou choisissez-le sur l\u2019autre appareil et appuyez sur « Importer ». ', 'Or copy the code or download the file, then paste it or pick it on the other device and tap “Import”. ')
    + T('Les titres sont ajoutés à la liste existante ; pour un même titre, la version la plus récente est gardée.</p>', 'Titles are added to the existing list; for the same title, the most recent version is kept.</p>')
    + T('<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Partager le lien</button><button type="button" class="filtre" data-action="copier">Copier mon code</button>', '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Share link</button><button type="button" class="filtre" data-action="copier">Copy my code</button>')
    + T('<button type="button" class="filtre" data-action="fichier">Télécharger le fichier</button></div>', '<button type="button" class="filtre" data-action="fichier">Download file</button></div>')
    + T('<textarea class="code-transfert" rows="3" placeholder="Collez ici le code de votre autre appareil…" aria-label="Code de transfert"></textarea>', '<textarea class="code-transfert" rows="3" placeholder="Paste the code from your other device here…" aria-label="Transfer code"></textarea>')
    + T('<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importer</button>', '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Import</button>')
    + T('<label class="filtre">Choisir un fichier<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>', '<label class="filtre">Choose a file<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>')
    + '<p class="petit etat-transfert" role="status"></p>';
  zone.parentNode.insertBefore(transfert, zone);
  var zoneCode = transfert.querySelector('.code-transfert'), etat = transfert.querySelector('.etat-transfert');
  function importer(txt) {
    txt = (txt || '').trim();
    var m = txt.match(/#importer=(KOYO2:[\w-]+)/); if (m) txt = m[1];
    if (txt.indexOf('KOYO2:') === 0) {
      decompresser(txt).then(importer, function () { etat.textContent = T('Lien ou code non reconnu. Vérifiez qu\u2019il est complet.', 'Link or code not recognised. Check that it is complete.'); });
      return;
    }
    try {
      var nouveaux = decoder(txt), l = lire(), n = 0;
      Object.keys(nouveaux).forEach(function (id) {
        if (!l[id] || (nouveaux[id].d || 0) >= (l[id].d || 0)) { l[id] = nouveaux[id]; n++; }
      });
      ecrire(l); afficher(); zoneCode.value = '';
      etat.textContent = n ? n + T(' titre(s) importé(s).', ' title(s) imported.') : T('Rien de nouveau à importer.', 'Nothing new to import.');
    } catch (e) { etat.textContent = T('Code ou fichier non reconnu. Vérifiez qu\u2019il est complet.', 'Code or file not recognised. Check that it is complete.'); }
  }
  transfert.addEventListener('click', function (ev) {
    var action = ev.target.dataset && ev.target.dataset.action;
    if (action === 'lien') {
      compresser(lire()).then(function (code) {
        var lien = location.origin + location.pathname + '#importer=' + code;
        zoneCode.value = lien;
        if (navigator.share) {
          navigator.share({ title: T('Ma watchlist KoyomiAsia', 'My KoyomiAsia watchlist'), url: lien }).catch(function () {});
          etat.textContent = T('Choisissez où envoyer le lien, puis ouvrez-le sur l\u2019autre appareil.', 'Choose where to send the link, then open it on the other device.');
        } else {
          (navigator.clipboard ? navigator.clipboard.writeText(lien) : Promise.reject()).then(
            function () { etat.textContent = T('Lien copié ! Ouvrez-le sur l\u2019autre appareil.', 'Link copied! Open it on the other device.'); },
            function () { etat.textContent = T('Lien affiché ci-dessus : copiez-le à la main.', 'Link shown above: copy it by hand.'); });
        }
      });
    } else if (action === 'copier') {
      var code = encoder(lire()); zoneCode.value = code; zoneCode.select();
      (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(
        function () { etat.textContent = T('Code copié ! Collez-le sur votre autre appareil.', 'Code copied! Paste it on your other device.'); },
        function () { etat.textContent = T('Code affiché ci-dessus : copiez-le à la main.', 'Code shown above: copy it by hand.'); });
    } else if (action === 'fichier') {
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([JSON.stringify(lire(), null, 1)], { type: 'application/json' }));
      a.download = 'koyomiasia-watchlist.json'; document.body.appendChild(a); a.click(); a.remove();
      etat.textContent = T('Fichier téléchargé.', 'File downloaded.');
    } else if (action === 'importer') {
      importer(zoneCode.value);
    }
  });
  if (location.hash.indexOf('#importer=') === 0) {
    transfert.open = true;
    importer(location.hash);
    history.replaceState(null, '', location.pathname);
  }
  transfert.querySelector('input[type=file]').addEventListener('change', function (ev) {
    var f = ev.target.files[0]; if (!f) return;
    var r = new FileReader(); r.onload = function () { importer(String(r.result)); }; r.readAsText(f);
  });
  function sansAccents(x) { return (x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function el0(tag, attrs) { var n = document.createElement(tag); for (var k in attrs) n.setAttribute(k, attrs[k]); return n; }
  function el(tag, attrs, texte) {
    var n = document.createElement(tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (texte) n.textContent = texte;
    return n;
  }
  function modifier(id, f) { var m = lire(); if (m[id]) { f(m[id]); ecrire(m); } afficher(); }
  function lienSur(u) { return /^https?:\/\//i.test(u || ''); }

  // Formulaire pour ajouter un titre absent du site (rien n'est envoyé : tout reste ici).
  function formulaire() {
    var det = el('details', { 'class': 'ajout' });
    det.appendChild(el('summary', {}, T('+ Ajouter un titre qui n\'est pas sur le site', '+ Add a title that is not on the site')));
    var f = el('form', { 'class': 'form-ajout' });
    function champ(lab, input) { var l = el('label', {}, lab); l.appendChild(input); f.appendChild(l); return input; }
    var titre = champ(T('Titre', 'Title'), el('input', { type: 'text', required: '', maxlength: '120', placeholder: T('ex. Frieren', 'e.g. Frieren') }));
    var type = champ('Type', el('select', {}));
    [['anime', 'Anime'], ['manga', T('Manga', 'Manga')], ['manhwa', T('Manhwa', 'Manhwa')]].forEach(function (o) { var op = el('option', { value: o[0] }, o[1]); type.appendChild(op); });
    var statut = champ(T('Statut', 'Status'), el('select', {}));
    [['avoir', T('À voir', 'To watch')], ['encours', T('En cours', 'Watching')], ['vu', T('Vu', 'Watched')]].forEach(function (o) { statut.appendChild(el('option', { value: o[0] }, o[1])); });
    var ep = champ(T('Épisode / chapitre', 'Episode / chapter'), el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: T('ex. 12', 'e.g. 12') }));
    var saisonF = champ(T('Saison / tome', 'Season / volume'), el('input', { type: 'number', min: '1', max: '999', inputmode: 'numeric', placeholder: T('ex. 2', 'e.g. 2') }));
    var total = champ(T('Nombre total (facultatif)', 'Total count (optional)'), el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: T('ex. 24', 'e.g. 24') }));
    var lien = champ(T('Lien (facultatif)', 'Link (optional)'), el('input', { type: 'url', maxlength: '500', placeholder: 'https://…' }));
    var ok = el('button', { type: 'submit', 'class': 'filtre', 'aria-pressed': 'true' }, T('Ajouter', 'Add'));
    f.appendChild(ok);
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var t = titre.value.trim(); if (!t) return;
      var m = lire();
      m['m' + Date.now()] = { t: t, type: type.value, s: statut.value, ep: parseInt(ep.value, 10) || 0, total: parseInt(total.value, 10) || 0, sa: parseInt(saisonF.value, 10) || 1,
                              lien: lienSur(lien.value.trim()) ? lien.value.trim() : '', cat: '', d: Date.now() };
      ecrire(m); afficher();
    });
    det.appendChild(f);
    return det;
  }

  function carteListe(id, x) {
    var art = el('article', { 'class': 'carte' });
    if (/^https:\/\//.test(x.img || '')) art.appendChild(el('img', { src: x.img, alt: '', loading: 'lazy', width: '90', height: '128' }));
    else art.appendChild(el('div', { 'class': 'sans-image' }, (x.t || '?').charAt(0).toUpperCase()));
    var infos = el('div', { 'class': 'infos' });
    infos.appendChild(el('h3', {}, x.t));
    var genre = x.type || 'anime', anime = genre === 'anime';
    var parSaison = genre !== 'manga';  // animes et manhwas : saisons ; mangas : tomes
    infos.appendChild(el('p', { 'class': 'second' }, NOMS_TYPES[genre] + T(' · ajouté le ', ' · added ') + new Date(x.d).toLocaleDateString(T('fr-FR', 'en-US'))));

    var statut = el('select', { 'class': 'statut', 'aria-label': T('Statut', 'Status') });
    [['avoir', T('À voir', 'To watch')], ['encours', T('En cours', 'Watching')], ['vu', T('Vu', 'Watched')]].forEach(function (o) {
      var op = el('option', { value: o[0] }, o[1]); if ((x.s || 'vu') === o[0]) op.selected = true; statut.appendChild(op);
    });
    statut.addEventListener('change', function () { modifier(id, function (y) { y.s = statut.value; }); });
    var ligne = el('div', { 'class': 'compteur' });
    ligne.appendChild(statut);
    var sa = x.sa || 1, saison, groupe = el('div', { 'class': 'groupe-saison' });
    var motSaison = parSaison ? T('Saison ', 'Season ') : T('Tome ', 'Volume ');
    if (x.nsa) {
      // Nombre connu : menu de 1 à ce nombre (une seule option s'il n'y en a qu'une).
      saison = el('select', { 'class': 'statut', 'aria-label': parSaison ? T('Saison', 'Season') : T('Tome', 'Volume') });
      for (var k = 1; k <= Math.max(x.nsa, sa); k++) {
        var os = el('option', { value: String(k) }, motSaison + k + ' / ' + x.nsa); if (k === sa) os.selected = true; saison.appendChild(os);
      }
      if (x.nsa === 1) saison.disabled = true;
    } else {
      // Nombre inconnu : on tape le numéro.
      saison = el('input', { 'class': 'statut num-saison', type: 'number', min: '1', max: '999', inputmode: 'numeric',
                             value: String(sa), 'aria-label': parSaison ? T('Numéro de saison', 'Season number') : T('Numéro de tome', 'Volume number') });
      var lab = el('span', { 'class': 'num-ep' }, motSaison.trim());
      groupe.appendChild(lab);
    }
    saison.addEventListener('change', function () { modifier(id, function (y) { y.sa = Math.max(1, parseInt(saison.value, 10) || 1); }); });
    groupe.appendChild(saison);
    ligne.appendChild(groupe);
    var choix = el('select', { 'class': 'statut', 'aria-label': anime ? T('Épisode', 'Episode') : T('Chapitre', 'Chapter') });
    var courant = x.ep || 0;
    var max = Math.max(x.total || 0, courant + (x.total ? 0 : 50), x.total ? 0 : 100);
    for (var n = 0; n <= max; n++) {
      var libelle = n === 0 ? (anime ? T('Pas commencé', 'Not started') : T('Pas commencé', 'Not started')) : (anime ? T('Épisode ', 'Episode ') : T('Chapitre ', 'Chapter ')) + n + (x.total ? ' / ' + x.total : '');
      var op = el('option', { value: String(n) }, libelle); if (n === courant) op.selected = true; choix.appendChild(op);
    }
    choix.addEventListener('change', function () { modifier(id, function (y) { y.ep = parseInt(choix.value, 10) || 0; }); });
    var groupeEp = el('div', { 'class': 'groupe-saison' });
    groupeEp.appendChild(el('span', { 'class': 'num-ep' }, anime ? T('Épisode', 'Episode') : T('Chapitre', 'Chapter')));
    groupeEp.appendChild(choix);
    ligne.appendChild(groupeEp);
    infos.appendChild(ligne);

    var bas = el('div', { 'class': 'bas-carte' });
    if (lienSur(x.lien)) bas.appendChild(el('a', { 'class': 'fiche', href: x.lien, rel: 'noopener nofollow', target: '_blank' }, T('Mon lien', 'My link')));
    if (/^https:\/\//.test(x.url || '')) bas.appendChild(el('a', { 'class': 'fiche', href: x.url, rel: 'noopener', target: '_blank' }, T('Fiche AniList', 'AniList page')));
    var retirer = el('button', { type: 'button', 'class': 'vu' }, T('Retirer', 'Remove'));
    retirer.addEventListener('click', function () { var m = lire(); delete m[id]; ecrire(m); afficher(); });
    bas.appendChild(retirer);
    infos.appendChild(bas); art.appendChild(infos);
    return art;
  }

  function afficher() {
    var l = lire(), ids = Object.keys(l);
    var ouvert = zone.querySelector('details.ajout') && zone.querySelector('details.ajout').open;
    zone.textContent = '';
    var form = formulaire(); if (ouvert && !ids.length) form.open = true;
    zone.appendChild(form);
    // Onglets par type : Tous, Animes, Mangas, Manhwas.
    var types = el('div', { 'class': 'filtres types', role: 'group', 'aria-label': 'Type' });
    [['', T('Tous', 'All')], ['anime', T('Animes', 'Anime')], ['manga', T('Manga', 'Manga')], ['manhwa', T('Manhwa', 'Manhwa')]].forEach(function (c) {
      var n = c[0] ? ids.filter(function (id) { return (l[id].type || 'anime') === c[0]; }).length : ids.length;
      var b = el('button', { type: 'button', 'class': 'filtre', 'aria-pressed': c[0] === typeActif ? 'true' : 'false' }, c[1] + ' (' + n + ')');
      b.addEventListener('click', function () { typeActif = c[0]; afficher(); });
      types.appendChild(b);
    });
    zone.appendChild(types);
    if (typeActif) ids = ids.filter(function (id) { return (l[id].type || 'anime') === typeActif; });
    var presentes = {};
    ids.forEach(function (id) { (l[id].cat || '').split(' ').forEach(function (c) { if (c) presentes[c] = 1; }); });
    if (!presentes[filtreActif]) filtreActif = '';
    var dispo = CATEGORIES.filter(function (c) { return presentes[c[0]]; });
    if (dispo.length) {
      var bloc = el('details', { 'class': 'bloc-filtres' });
      if (filtresOuverts) bloc.open = true;
      bloc.addEventListener('toggle', function () { filtresOuverts = bloc.open; });
      var nomActif = (dispo.filter(function (c) { return c[0] === filtreActif; })[0] || [])[1];
      bloc.appendChild(el('summary', { 'class': 'bouton-filtrer' }, T('Filtrer', 'Filter') + (nomActif ? ' : ' + nomActif : '')));
      var barre = el('div', { 'class': 'filtres', role: 'group', 'aria-label': T('Filtrer par catégorie', 'Filter by category') });
      [['', T('Tous', 'All')]].concat(dispo).forEach(function (c) {
        var b = el('button', { type: 'button', 'class': 'filtre', 'aria-pressed': c[0] === filtreActif ? 'true' : 'false' }, c[1]);
        b.addEventListener('click', function () { filtreActif = c[0]; afficher(); });
        barre.appendChild(b);
      });
      bloc.appendChild(barre);
      zone.appendChild(bloc);
    }
    if (filtreActif) ids = ids.filter(function (id) { return (' ' + (l[id].cat || '') + ' ').indexOf(' ' + filtreActif + ' ') >= 0; });
    var mots = sansAccents(recherche.value.trim());
    var total = ids.length;
    if (mots) ids = ids.filter(function (id) { return sansAccents(l[id].t).indexOf(mots) >= 0; });
    if (!ids.length && total) {
      zone.appendChild(el('p', { 'class': 'vide' }, T('Aucun titre ne correspond à la recherche.', 'No title matches your search.')));
      return;
    }
    if (!ids.length) {
      zone.appendChild(el('p', { 'class': 'vide' },
        T('Votre watchlist est vide. Cliquez sur « + Watchlist » sur une carte, ou ajoutez un titre avec le formulaire ci-dessus.', 'Your watchlist is empty. Click “+ Watchlist” on a card, or add a title with the form above.')));
      return;
    }
    [['encours', T('En cours', 'Watching')], ['avoir', T('À voir', 'To watch')], ['vu', T('Vus', 'Watched')]].forEach(function (g) {
      var items = ids.filter(function (id) { return (l[id].s || 'vu') === g[0]; })
                     .sort(function (a, b) { return l[b].d - l[a].d; });
      if (!items.length) return;
      var sec = el('section'); sec.appendChild(el('h2', {}, g[1] + ' (' + items.length + ')'));
      var grille = el('div', { 'class': 'grille' });
      items.forEach(function (id) { grille.appendChild(carteListe(id, l[id])); });
      sec.appendChild(grille); zone.appendChild(sec);
    });
  }
  afficher();
})();

// Description de la page (intro + encadré) : masquable, choix mémorisé par page.
(function () {
  var bouton = document.querySelector('.bascule-desc');
  if (!bouton) return;
  var cle = 'koyomiasia-desc:' + location.pathname;
  var racine = document.documentElement;
  // Quand la description est cachée, la barre de recherche se place à côté du bouton.
  var ligne = document.createElement('div');
  ligne.className = 'ligne-desc';
  bouton.parentNode.insertBefore(ligne, bouton);
  ligne.appendChild(bouton);
  var recherche = document.getElementById('recherche');
  var repere = document.createComment('recherche');
  if (recherche) recherche.parentNode.insertBefore(repere, recherche);
  function maj() {
    var cache = racine.classList.contains('sans-desc');
    if (recherche) {
      if (cache) ligne.appendChild(recherche);
      else if (repere.parentNode) repere.parentNode.insertBefore(recherche, repere);
    }
    bouton.textContent = cache ? T('Afficher la description', 'Show description') : T('Masquer la description', 'Hide description');
    bouton.setAttribute('aria-expanded', cache ? 'false' : 'true');
  }
  bouton.addEventListener('click', function () {
    var cache = racine.classList.toggle('sans-desc');
    try { if (cache) localStorage.setItem(cle, '0'); else localStorage.removeItem(cle); } catch (e) {}
    maj();
  });
  maj();
})();

// Horaires : convertis à l'heure locale du visiteur s'il n'est pas sur le fuseau de Paris.
(function () {
  var tz;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { return; }
  if (!tz || tz === 'Europe/Paris') return;
  var loc = T('fr-FR', 'en-US');
  function jour(d, zone) { return d.toLocaleDateString('en-CA', { timeZone: zone }); }
  document.querySelectorAll('time.h, time.hc').forEach(function (t) {
    var d = new Date(t.getAttribute('datetime'));
    if (isNaN(d)) return;
    var heure = d.toLocaleTimeString(loc, { hour: '2-digit', minute: '2-digit' });
    if (t.classList.contains('hc')) {
      t.textContent = d.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' }) + T(' à ', ', ') + heure;
    } else {
      t.textContent = (jour(d, tz) !== jour(d, 'Europe/Paris') ? d.toLocaleDateString(loc, { weekday: 'short' }) + ' ' : '') + heure;
    }
  });
  // Dates de premier épisode (heure exacte connue) : date locale du visiteur.
  document.querySelectorAll('time.d').forEach(function (t) {
    var d = new Date(t.getAttribute('datetime'));
    if (!isNaN(d) && jour(d, tz) !== jour(d, 'Europe/Paris')) t.textContent = d.toLocaleDateString(loc, { day: 'numeric', month: 'long', year: 'numeric' });
  });
  document.querySelectorAll('.tz').forEach(function (s) { s.textContent = T('votre heure locale', 'your local time'); });
  document.querySelectorAll('.tz-note').forEach(function (s) { s.hidden = false; });
})();

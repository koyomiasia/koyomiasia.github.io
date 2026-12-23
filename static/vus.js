// Watchlist : liste gardée uniquement dans le navigateur du visiteur (localStorage).
var EN = document.documentElement.lang === 'en';  // version anglaise du site
(function () {
  var CLE = 'koyomiasia-deja-vus';
  function lire() { try { return JSON.parse(localStorage.getItem(CLE)) || {}; } catch (e) { return {}; } }
  function ecrire(l) { try { localStorage.setItem(CLE, JSON.stringify(l)); } catch (e) {} }

  function majBouton(b, vu) {
    b.setAttribute('aria-pressed', vu ? 'true' : 'false');
    b.textContent = vu ? (EN ? '✓ In my watchlist' : '✓ Dans ma watchlist') : '+ Watchlist';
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
  var filtreActif = '', typeActif = '';
  var NOMS_TYPES = { anime: 'Anime', manga: 'Manga', manhwa: 'Manhwa' };
  var recherche = el0('input', { id: 'recherche', 'class': 'recherche', type: 'search',
    placeholder: (EN ? 'Search my watchlist…' : 'Rechercher dans ma watchlist…'), 'aria-label': (EN ? 'Search my watchlist' : 'Rechercher dans ma watchlist'), autocomplete: 'off' });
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
  transfert.innerHTML = (EN ? '<summary>⇄ Move my watchlist to another device</summary>' : '<summary>⇄ Transférer ma watchlist vers un autre appareil</summary>')
    + (EN ? '<p class="petit">Easiest: tap “Share link”, send it to yourself (message, email…) ' : '<p class="petit">Le plus simple : appuyez sur « Partager le lien », envoyez-le-vous (message, e-mail…) ')
    + (EN ? 'and open it on the other device: the watchlist imports itself. ' : 'et ouvrez-le sur l\u2019autre appareil : la watchlist s\u2019importe toute seule. ')
    + (EN ? 'Or copy the code or download the file, then paste it or pick it on the other device and tap “Import”. ' : 'Sinon, copiez le code ou téléchargez le fichier, puis collez-le ou choisissez-le sur l\u2019autre appareil et appuyez sur « Importer ». ')
    + (EN ? 'Titles are added to the existing list; for the same title, the most recent version is kept.</p>' : 'Les titres sont ajoutés à la liste existante ; pour un même titre, la version la plus récente est gardée.</p>')
    + (EN ? '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Share link</button><button type="button" class="filtre" data-action="copier">Copy my code</button>' : '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Partager le lien</button><button type="button" class="filtre" data-action="copier">Copier mon code</button>')
    + (EN ? '<button type="button" class="filtre" data-action="fichier">Download file</button></div>' : '<button type="button" class="filtre" data-action="fichier">Télécharger le fichier</button></div>')
    + (EN ? '<textarea class="code-transfert" rows="3" placeholder="Paste the code from your other device here…" aria-label="Transfer code"></textarea>' : '<textarea class="code-transfert" rows="3" placeholder="Collez ici le code de votre autre appareil…" aria-label="Code de transfert"></textarea>')
    + (EN ? '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Import</button>' : '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importer</button>')
    + (EN ? '<label class="filtre">Choose a file<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>' : '<label class="filtre">Choisir un fichier<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>')
    + '<p class="petit etat-transfert" role="status"></p>';
  zone.parentNode.insertBefore(transfert, zone);
  var zoneCode = transfert.querySelector('.code-transfert'), etat = transfert.querySelector('.etat-transfert');
  function importer(txt) {
    txt = (txt || '').trim();
    var m = txt.match(/#importer=(KOYO2:[\w-]+)/); if (m) txt = m[1];
    if (txt.indexOf('KOYO2:') === 0) {
      decompresser(txt).then(importer, function () { etat.textContent = (EN ? 'Link or code not recognised. Check that it is complete.' : 'Lien ou code non reconnu. Vérifiez qu\u2019il est complet.'); });
      return;
    }
    try {
      var nouveaux = decoder(txt), l = lire(), n = 0;
      Object.keys(nouveaux).forEach(function (id) {
        if (!l[id] || (nouveaux[id].d || 0) >= (l[id].d || 0)) { l[id] = nouveaux[id]; n++; }
      });
      ecrire(l); afficher(); zoneCode.value = '';
      etat.textContent = n ? n + (EN ? ' title(s) imported.' : ' titre(s) importé(s).') : (EN ? 'Nothing new to import.' : 'Rien de nouveau à importer.');
    } catch (e) { etat.textContent = (EN ? 'Code or file not recognised. Check that it is complete.' : 'Code ou fichier non reconnu. Vérifiez qu\u2019il est complet.'); }
  }
  transfert.addEventListener('click', function (ev) {
    var action = ev.target.dataset && ev.target.dataset.action;
    if (action === 'lien') {
      compresser(lire()).then(function (code) {
        var lien = location.origin + location.pathname + '#importer=' + code;
        zoneCode.value = lien;
        if (navigator.share) {
          navigator.share({ title: (EN ? 'My KoyomiAsia watchlist' : 'Ma watchlist KoyomiAsia'), url: lien }).catch(function () {});
          etat.textContent = (EN ? 'Choose where to send the link, then open it on the other device.' : 'Choisissez où envoyer le lien, puis ouvrez-le sur l\u2019autre appareil.');
        } else {
          (navigator.clipboard ? navigator.clipboard.writeText(lien) : Promise.reject()).then(
            function () { etat.textContent = (EN ? 'Link copied! Open it on the other device.' : 'Lien copié ! Ouvrez-le sur l\u2019autre appareil.'); },
            function () { etat.textContent = (EN ? 'Link shown above: copy it by hand.' : 'Lien affiché ci-dessus : copiez-le à la main.'); });
        }
      });
    } else if (action === 'copier') {
      var code = encoder(lire()); zoneCode.value = code; zoneCode.select();
      (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(
        function () { etat.textContent = (EN ? 'Code copied! Paste it on your other device.' : 'Code copié ! Collez-le sur votre autre appareil.'); },
        function () { etat.textContent = (EN ? 'Code shown above: copy it by hand.' : 'Code affiché ci-dessus : copiez-le à la main.'); });
    } else if (action === 'fichier') {
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([JSON.stringify(lire(), null, 1)], { type: 'application/json' }));
      a.download = 'koyomiasia-watchlist.json'; document.body.appendChild(a); a.click(); a.remove();
      etat.textContent = (EN ? 'File downloaded.' : 'Fichier téléchargé.');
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
    det.appendChild(el('summary', {}, (EN ? '+ Add a title that is not on the site' : '+ Ajouter un titre qui n\'est pas sur le site')));
    var f = el('form', { 'class': 'form-ajout' });
    function champ(lab, input) { var l = el('label', {}, lab); l.appendChild(input); f.appendChild(l); return input; }
    var titre = champ((EN ? 'Title' : 'Titre'), el('input', { type: 'text', required: '', maxlength: '120', placeholder: (EN ? 'e.g. Frieren' : 'ex. Frieren') }));
    var type = champ('Type', el('select', {}));
    [['anime', 'Anime'], ['manga', 'Manga'], ['manhwa', 'Manhwa']].forEach(function (o) { var op = el('option', { value: o[0] }, o[1]); type.appendChild(op); });
    var statut = champ((EN ? 'Status' : 'Statut'), el('select', {}));
    [['avoir', (EN ? 'To watch' : 'À voir')], ['encours', (EN ? 'Watching' : 'En cours')], ['vu', (EN ? 'Watched' : 'Vu')]].forEach(function (o) { statut.appendChild(el('option', { value: o[0] }, o[1])); });
    var ep = champ((EN ? 'Episode / chapter' : 'Épisode / chapitre'), el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: (EN ? 'e.g. 12' : 'ex. 12') }));
    var saisonF = champ((EN ? 'Season / volume' : 'Saison / tome'), el('input', { type: 'number', min: '1', max: '999', inputmode: 'numeric', placeholder: (EN ? 'e.g. 2' : 'ex. 2') }));
    var total = champ((EN ? 'Total count (optional)' : 'Nombre total (facultatif)'), el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: (EN ? 'e.g. 24' : 'ex. 24') }));
    var lien = champ((EN ? 'Link (optional)' : 'Lien (facultatif)'), el('input', { type: 'url', maxlength: '500', placeholder: 'https://…' }));
    var ok = el('button', { type: 'submit', 'class': 'filtre', 'aria-pressed': 'true' }, (EN ? 'Add' : 'Ajouter'));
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
    infos.appendChild(el('p', { 'class': 'second' }, NOMS_TYPES[genre] + (EN ? ' · added ' : ' · ajouté le ') + new Date(x.d).toLocaleDateString((EN ? 'en-US' : 'fr-FR'))));

    var statut = el('select', { 'class': 'statut', 'aria-label': (EN ? 'Status' : 'Statut') });
    [['avoir', (EN ? 'To watch' : 'À voir')], ['encours', (EN ? 'Watching' : 'En cours')], ['vu', (EN ? 'Watched' : 'Vu')]].forEach(function (o) {
      var op = el('option', { value: o[0] }, o[1]); if ((x.s || 'vu') === o[0]) op.selected = true; statut.appendChild(op);
    });
    statut.addEventListener('change', function () { modifier(id, function (y) { y.s = statut.value; }); });
    var ligne = el('div', { 'class': 'compteur' });
    ligne.appendChild(statut);
    var sa = x.sa || 1, saison, groupe = el('div', { 'class': 'groupe-saison' });
    var motSaison = parSaison ? (EN ? 'Season ' : 'Saison ') : (EN ? 'Volume ' : 'Tome ');
    if (x.nsa) {
      // Nombre connu : menu de 1 à ce nombre (une seule option s'il n'y en a qu'une).
      saison = el('select', { 'class': 'statut', 'aria-label': parSaison ? (EN ? 'Season' : 'Saison') : (EN ? 'Volume' : 'Tome') });
      for (var k = 1; k <= Math.max(x.nsa, sa); k++) {
        var os = el('option', { value: String(k) }, motSaison + k + ' / ' + x.nsa); if (k === sa) os.selected = true; saison.appendChild(os);
      }
      if (x.nsa === 1) saison.disabled = true;
    } else {
      // Nombre inconnu : on tape le numéro.
      saison = el('input', { 'class': 'statut num-saison', type: 'number', min: '1', max: '999', inputmode: 'numeric',
                             value: String(sa), 'aria-label': parSaison ? (EN ? 'Season number' : 'Numéro de saison') : (EN ? 'Volume number' : 'Numéro de tome') });
      var lab = el('span', { 'class': 'num-ep' }, motSaison.trim());
      groupe.appendChild(lab);
    }
    saison.addEventListener('change', function () { modifier(id, function (y) { y.sa = Math.max(1, parseInt(saison.value, 10) || 1); }); });
    groupe.appendChild(saison);
    ligne.appendChild(groupe);
    var choix = el('select', { 'class': 'statut', 'aria-label': anime ? (EN ? 'Episode' : 'Épisode') : (EN ? 'Chapter' : 'Chapitre') });
    var courant = x.ep || 0;
    var max = Math.max(x.total || 0, courant + (x.total ? 0 : 50), x.total ? 0 : 100);
    for (var n = 0; n <= max; n++) {
      var libelle = n === 0 ? (anime ? (EN ? 'Not started' : 'Pas commencé') : (EN ? 'Not started' : 'Pas commencé')) : (anime ? (EN ? 'Episode ' : 'Épisode ') : (EN ? 'Chapter ' : 'Chapitre ')) + n + (x.total ? ' / ' + x.total : '');
      var op = el('option', { value: String(n) }, libelle); if (n === courant) op.selected = true; choix.appendChild(op);
    }
    choix.addEventListener('change', function () { modifier(id, function (y) { y.ep = parseInt(choix.value, 10) || 0; }); });
    var groupeEp = el('div', { 'class': 'groupe-saison' });
    groupeEp.appendChild(el('span', { 'class': 'num-ep' }, anime ? (EN ? 'Episode' : 'Épisode') : (EN ? 'Chapter' : 'Chapitre')));
    groupeEp.appendChild(choix);
    ligne.appendChild(groupeEp);
    infos.appendChild(ligne);

    var bas = el('div', { 'class': 'bas-carte' });
    if (lienSur(x.lien)) bas.appendChild(el('a', { 'class': 'fiche', href: x.lien, rel: 'noopener nofollow', target: '_blank' }, (EN ? 'My link' : 'Mon lien')));
    if (/^https:\/\//.test(x.url || '')) bas.appendChild(el('a', { 'class': 'fiche', href: x.url, rel: 'noopener', target: '_blank' }, (EN ? 'AniList page' : 'Fiche AniList')));
    var retirer = el('button', { type: 'button', 'class': 'vu' }, (EN ? 'Remove' : 'Retirer'));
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
    [['', (EN ? 'All' : 'Tous')], ['anime', EN ? 'Anime' : 'Animes'], ['manga', 'Manga'], ['manhwa', 'Manhwa']].forEach(function (c) {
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
      zone.appendChild(el('p', { 'class': 'titre-filtres' }, (EN ? 'Categories' : 'Catégories')));
      var barre = el('div', { 'class': 'filtres', role: 'group', 'aria-label': (EN ? 'Filter by category' : 'Filtrer par catégorie') });
      [['', (EN ? 'All' : 'Tous')]].concat(dispo).forEach(function (c) {
        var b = el('button', { type: 'button', 'class': 'filtre', 'aria-pressed': c[0] === filtreActif ? 'true' : 'false' }, c[1]);
        b.addEventListener('click', function () { filtreActif = c[0]; afficher(); });
        barre.appendChild(b);
      });
      zone.appendChild(barre);
    }
    if (filtreActif) ids = ids.filter(function (id) { return (' ' + (l[id].cat || '') + ' ').indexOf(' ' + filtreActif + ' ') >= 0; });
    var mots = sansAccents(recherche.value.trim());
    var total = ids.length;
    if (mots) ids = ids.filter(function (id) { return sansAccents(l[id].t).indexOf(mots) >= 0; });
    if (!ids.length && total) {
      zone.appendChild(el('p', { 'class': 'vide' }, (EN ? 'No title matches your search.' : 'Aucun titre ne correspond à la recherche.')));
      return;
    }
    if (!ids.length) {
      zone.appendChild(el('p', { 'class': 'vide' },
        (EN ? 'Your watchlist is empty. Click “+ Watchlist” on a card, or add a title with the form above.' : 'Votre watchlist est vide. Cliquez sur « + Watchlist » sur une carte, ou ajoutez un titre avec le formulaire ci-dessus.')));
      return;
    }
    [['encours', (EN ? 'Watching' : 'En cours')], ['avoir', (EN ? 'To watch' : 'À voir')], ['vu', (EN ? 'Watched' : 'Vus')]].forEach(function (g) {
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
    bouton.textContent = cache ? (EN ? 'Show description' : 'Afficher la description') : (EN ? 'Hide description' : 'Masquer la description');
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
  var loc = EN ? 'en-US' : 'fr-FR';
  function jour(d, zone) { return d.toLocaleDateString('en-CA', { timeZone: zone }); }
  document.querySelectorAll('time.h, time.hc').forEach(function (t) {
    var d = new Date(t.getAttribute('datetime'));
    if (isNaN(d)) return;
    var heure = d.toLocaleTimeString(loc, { hour: '2-digit', minute: '2-digit' });
    if (t.classList.contains('hc')) {
      t.textContent = d.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' }) + (EN ? ', ' : ' à ') + heure;
    } else {
      t.textContent = (jour(d, tz) !== jour(d, 'Europe/Paris') ? d.toLocaleDateString(loc, { weekday: 'short' }) + ' ' : '') + heure;
    }
  });
  document.querySelectorAll('.tz').forEach(function (s) { s.textContent = EN ? 'your local time' : 'votre heure locale'; });
  document.querySelectorAll('.tz-note').forEach(function (s) { s.hidden = false; });
})();

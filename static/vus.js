// Watchlist : liste gardée uniquement dans le navigateur du visiteur (localStorage).
(function () {
  var CLE = 'koyomiasia-deja-vus';
  function lire() { try { return JSON.parse(localStorage.getItem(CLE)) || {}; } catch (e) { return {}; } }
  function ecrire(l) { try { localStorage.setItem(CLE, JSON.stringify(l)); } catch (e) {} }

  function majBouton(b, vu) {
    b.setAttribute('aria-pressed', vu ? 'true' : 'false');
    b.textContent = vu ? '✓ Dans ma watchlist' : '+ Watchlist';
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
    placeholder: 'Rechercher dans ma watchlist…', 'aria-label': 'Rechercher dans ma watchlist', autocomplete: 'off' });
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
  transfert.innerHTML = '<summary>⇄ Transférer ma watchlist vers un autre appareil</summary>'
    + '<p class="petit">Le plus simple : appuyez sur « Partager le lien », envoyez-le-vous (message, e-mail…) '
    + 'et ouvrez-le sur l\u2019autre appareil : la watchlist s\u2019importe toute seule. '
    + 'Sinon, copiez le code ou téléchargez le fichier, puis collez-le ou choisissez-le sur l\u2019autre appareil et appuyez sur « Importer ». '
    + 'Les titres sont ajoutés à la liste existante ; pour un même titre, la version la plus récente est gardée.</p>'
    + '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="lien">Partager le lien</button><button type="button" class="filtre" data-action="copier">Copier mon code</button>'
    + '<button type="button" class="filtre" data-action="fichier">Télécharger le fichier</button></div>'
    + '<textarea class="code-transfert" rows="3" placeholder="Collez ici le code de votre autre appareil…" aria-label="Code de transfert"></textarea>'
    + '<div class="boutons-transfert"><button type="button" class="filtre" aria-pressed="true" data-action="importer">Importer</button>'
    + '<label class="filtre">Choisir un fichier<input type="file" accept=".json,.txt,application/json,text/plain" hidden></label></div>'
    + '<p class="petit etat-transfert" role="status"></p>';
  zone.parentNode.insertBefore(transfert, zone);
  var zoneCode = transfert.querySelector('.code-transfert'), etat = transfert.querySelector('.etat-transfert');
  function importer(txt) {
    txt = (txt || '').trim();
    var m = txt.match(/#importer=(KOYO2:[\w-]+)/); if (m) txt = m[1];
    if (txt.indexOf('KOYO2:') === 0) {
      decompresser(txt).then(importer, function () { etat.textContent = 'Lien ou code non reconnu. Vérifiez qu\u2019il est complet.'; });
      return;
    }
    try {
      var nouveaux = decoder(txt), l = lire(), n = 0;
      Object.keys(nouveaux).forEach(function (id) {
        if (!l[id] || (nouveaux[id].d || 0) >= (l[id].d || 0)) { l[id] = nouveaux[id]; n++; }
      });
      ecrire(l); afficher(); zoneCode.value = '';
      etat.textContent = n ? n + ' titre(s) importé(s).' : 'Rien de nouveau à importer.';
    } catch (e) { etat.textContent = 'Code ou fichier non reconnu. Vérifiez qu\u2019il est complet.'; }
  }
  transfert.addEventListener('click', function (ev) {
    var action = ev.target.dataset && ev.target.dataset.action;
    if (action === 'lien') {
      compresser(lire()).then(function (code) {
        var lien = location.origin + location.pathname + '#importer=' + code;
        zoneCode.value = lien;
        if (navigator.share) {
          navigator.share({ title: 'Ma watchlist KoyomiAsia', url: lien }).catch(function () {});
          etat.textContent = 'Choisissez où envoyer le lien, puis ouvrez-le sur l\u2019autre appareil.';
        } else {
          (navigator.clipboard ? navigator.clipboard.writeText(lien) : Promise.reject()).then(
            function () { etat.textContent = 'Lien copié ! Ouvrez-le sur l\u2019autre appareil.'; },
            function () { etat.textContent = 'Lien affiché ci-dessus : copiez-le à la main.'; });
        }
      });
    } else if (action === 'copier') {
      var code = encoder(lire()); zoneCode.value = code; zoneCode.select();
      (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(
        function () { etat.textContent = 'Code copié ! Collez-le sur votre autre appareil.'; },
        function () { etat.textContent = 'Code affiché ci-dessus : copiez-le à la main.'; });
    } else if (action === 'fichier') {
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([JSON.stringify(lire(), null, 1)], { type: 'application/json' }));
      a.download = 'koyomiasia-watchlist.json'; document.body.appendChild(a); a.click(); a.remove();
      etat.textContent = 'Fichier téléchargé.';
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
    det.appendChild(el('summary', {}, '+ Ajouter un titre qui n\'est pas sur le site'));
    var f = el('form', { 'class': 'form-ajout' });
    function champ(lab, input) { var l = el('label', {}, lab); l.appendChild(input); f.appendChild(l); return input; }
    var titre = champ('Titre', el('input', { type: 'text', required: '', maxlength: '120', placeholder: 'ex. Frieren' }));
    var type = champ('Type', el('select', {}));
    [['anime', 'Anime'], ['manga', 'Manga'], ['manhwa', 'Manhwa']].forEach(function (o) { var op = el('option', { value: o[0] }, o[1]); type.appendChild(op); });
    var statut = champ('Statut', el('select', {}));
    [['avoir', 'À voir'], ['encours', 'En cours'], ['vu', 'Vu']].forEach(function (o) { statut.appendChild(el('option', { value: o[0] }, o[1])); });
    var ep = champ('Épisode / chapitre', el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: 'ex. 12' }));
    var saisonF = champ('Saison / tome', el('input', { type: 'number', min: '1', max: '999', inputmode: 'numeric', placeholder: 'ex. 2' }));
    var total = champ('Nombre total (facultatif)', el('input', { type: 'number', min: '0', max: '99999', inputmode: 'numeric', placeholder: 'ex. 24' }));
    var lien = champ('Lien (facultatif)', el('input', { type: 'url', maxlength: '500', placeholder: 'https://…' }));
    var ok = el('button', { type: 'submit', 'class': 'filtre', 'aria-pressed': 'true' }, 'Ajouter');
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
    infos.appendChild(el('p', { 'class': 'second' }, NOMS_TYPES[genre] + ' · ajouté le ' + new Date(x.d).toLocaleDateString('fr-FR')));

    var statut = el('select', { 'class': 'statut', 'aria-label': 'Statut' });
    [['avoir', 'À voir'], ['encours', 'En cours'], ['vu', 'Vu']].forEach(function (o) {
      var op = el('option', { value: o[0] }, o[1]); if ((x.s || 'vu') === o[0]) op.selected = true; statut.appendChild(op);
    });
    statut.addEventListener('change', function () { modifier(id, function (y) { y.s = statut.value; }); });
    var ligne = el('div', { 'class': 'compteur' });
    ligne.appendChild(statut);
    var sa = x.sa || 1, saison, groupe = el('div', { 'class': 'groupe-saison' });
    var motSaison = parSaison ? 'Saison ' : 'Tome ';
    if (x.nsa) {
      // Nombre connu : menu de 1 à ce nombre (une seule option s'il n'y en a qu'une).
      saison = el('select', { 'class': 'statut', 'aria-label': parSaison ? 'Saison' : 'Tome' });
      for (var k = 1; k <= Math.max(x.nsa, sa); k++) {
        var os = el('option', { value: String(k) }, motSaison + k + ' / ' + x.nsa); if (k === sa) os.selected = true; saison.appendChild(os);
      }
      if (x.nsa === 1) saison.disabled = true;
    } else {
      // Nombre inconnu : on tape le numéro.
      saison = el('input', { 'class': 'statut num-saison', type: 'number', min: '1', max: '999', inputmode: 'numeric',
                             value: String(sa), 'aria-label': parSaison ? 'Numéro de saison' : 'Numéro de tome' });
      var lab = el('span', { 'class': 'num-ep' }, motSaison.trim());
      groupe.appendChild(lab);
    }
    saison.addEventListener('change', function () { modifier(id, function (y) { y.sa = Math.max(1, parseInt(saison.value, 10) || 1); }); });
    groupe.appendChild(saison);
    ligne.appendChild(groupe);
    var choix = el('select', { 'class': 'statut', 'aria-label': anime ? 'Épisode' : 'Chapitre' });
    var courant = x.ep || 0;
    var max = Math.max(x.total || 0, courant + (x.total ? 0 : 50), x.total ? 0 : 100);
    for (var n = 0; n <= max; n++) {
      var libelle = n === 0 ? (anime ? 'Pas commencé' : 'Pas commencé') : (anime ? 'Épisode ' : 'Chapitre ') + n + (x.total ? ' / ' + x.total : '');
      var op = el('option', { value: String(n) }, libelle); if (n === courant) op.selected = true; choix.appendChild(op);
    }
    choix.addEventListener('change', function () { modifier(id, function (y) { y.ep = parseInt(choix.value, 10) || 0; }); });
    var groupeEp = el('div', { 'class': 'groupe-saison' });
    groupeEp.appendChild(el('span', { 'class': 'num-ep' }, anime ? 'Épisode' : 'Chapitre'));
    groupeEp.appendChild(choix);
    ligne.appendChild(groupeEp);
    infos.appendChild(ligne);

    var bas = el('div', { 'class': 'bas-carte' });
    if (lienSur(x.lien)) bas.appendChild(el('a', { 'class': 'fiche', href: x.lien, rel: 'noopener nofollow', target: '_blank' }, 'Mon lien'));
    if (/^https:\/\//.test(x.url || '')) bas.appendChild(el('a', { 'class': 'fiche', href: x.url, rel: 'noopener', target: '_blank' }, 'Fiche AniList'));
    var retirer = el('button', { type: 'button', 'class': 'vu' }, 'Retirer');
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
    [['', 'Tous'], ['anime', 'Animes'], ['manga', 'Mangas'], ['manhwa', 'Manhwas']].forEach(function (c) {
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
      zone.appendChild(el('p', { 'class': 'titre-filtres' }, 'Catégories'));
      var barre = el('div', { 'class': 'filtres', role: 'group', 'aria-label': 'Filtrer par catégorie' });
      [['', 'Tous']].concat(dispo).forEach(function (c) {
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
      zone.appendChild(el('p', { 'class': 'vide' }, 'Aucun titre ne correspond à la recherche.'));
      return;
    }
    if (!ids.length) {
      zone.appendChild(el('p', { 'class': 'vide' },
        'Votre watchlist est vide. Cliquez sur « + Watchlist » sur une carte, ou ajoutez un titre avec le formulaire ci-dessus.'));
      return;
    }
    [['encours', 'En cours'], ['avoir', 'À voir'], ['vu', 'Vus']].forEach(function (g) {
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
    bouton.textContent = cache ? 'Afficher la description' : 'Masquer la description';
    bouton.setAttribute('aria-expanded', cache ? 'false' : 'true');
  }
  bouton.addEventListener('click', function () {
    var cache = racine.classList.toggle('sans-desc');
    try { if (cache) localStorage.setItem(cle, '0'); else localStorage.removeItem(cle); } catch (e) {}
    maj();
  });
  maj();
})();

// « Déjà vus » : liste gardée uniquement dans le navigateur du visiteur (localStorage).
(function () {
  var CLE = 'koyomiasia-deja-vus';
  function lire() { try { return JSON.parse(localStorage.getItem(CLE)) || {}; } catch (e) { return {}; } }
  function ecrire(l) { try { localStorage.setItem(CLE, JSON.stringify(l)); } catch (e) {} }

  function majBouton(b, vu) {
    b.setAttribute('aria-pressed', vu ? 'true' : 'false');
    b.textContent = vu ? '✓ Déjà vu' : 'Déjà vu ?';
  }

  var liste = lire();
  document.querySelectorAll('button.vu').forEach(function (b) {
    majBouton(b, !!liste[b.dataset.id]);
    b.addEventListener('click', function () {
      var l = lire(), id = b.dataset.id;
      if (l[id]) { delete l[id]; }
      else {
        var carte = b.closest('.carte');
        l[id] = { t: b.dataset.titre, img: b.dataset.img, url: b.dataset.url, type: b.dataset.type,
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
  var filtreActif = '';
  function el(tag, attrs, texte) {
    var n = document.createElement(tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (texte) n.textContent = texte;
    return n;
  }
  function afficher() {
    var l = lire(), ids = Object.keys(l);
    zone.textContent = '';
    // Boutons de catégories, seulement celles présentes dans la liste.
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
    if (!ids.length) {
      zone.appendChild(el('p', { 'class': 'vide' },
        'Votre liste est vide. Cliquez sur « Déjà vu ? » sur une carte pour l\'ajouter ici.'));
      return;
    }
    [['anime', 'Animes'], ['manga', 'Mangas et manhwas']].forEach(function (g) {
      var items = ids.filter(function (id) { return (l[id].type || 'anime') === g[0]; })
                     .sort(function (a, b) { return l[b].d - l[a].d; });
      if (!items.length) return;
      var sec = el('section'); sec.appendChild(el('h2', {}, g[1] + ' (' + items.length + ')'));
      var grille = el('div', { 'class': 'grille' });
      items.forEach(function (id) {
        var x = l[id], art = el('article', { 'class': 'carte' });
        if (/^https:\/\//.test(x.img || '')) art.appendChild(el('img', { src: x.img, alt: '', loading: 'lazy', width: '90', height: '128' }));
        else art.appendChild(el('div', { 'class': 'sans-image' }));
        var infos = el('div', { 'class': 'infos' });
        infos.appendChild(el('h3', {}, x.t));
        infos.appendChild(el('p', { 'class': 'second' }, 'Ajouté le ' + new Date(x.d).toLocaleDateString('fr-FR')));
        var bas = el('div', { 'class': 'bas-carte' });
        var retirer = el('button', { type: 'button', 'class': 'vu', 'aria-pressed': 'true' }, 'Retirer');
        retirer.addEventListener('click', function () { var m = lire(); delete m[id]; ecrire(m); afficher(); });
        bas.appendChild(retirer);
        if (/^https:\/\//.test(x.url || '')) bas.appendChild(el('a', { 'class': 'fiche', href: x.url, rel: 'noopener', target: '_blank' }, 'Fiche AniList'));
        infos.appendChild(bas); art.appendChild(infos); grille.appendChild(art);
      });
      sec.appendChild(grille); zone.appendChild(sec);
    });
  }
  afficher();
})();

/* N°18 – Maison de soins : menu, emplacements d'image, demande de rendez-vous. */
(function () {
  'use strict';

  /* ───────── À BRANCHER ─────────
     Adresse qui reçoit les demandes (Formspree, fonction serveur, webhook…).
     Tant qu'elle est vide, le formulaire n'annonce aucun envoi et renvoie vers l'appel direct. */
  var FORM_ENDPOINT = '';
  var TEL_AFFICHE = '06 62 20 92 54';
  var TEL_LIEN = 'tel:+33662209254';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Images absentes : on retire la balise, le cadre de rôle (ou le motif de secours) reste visible. */
  $$('.slot img, .decor img').forEach(function (img) {
    var out = function () { if (img.parentNode) img.parentNode.removeChild(img); };
    if (img.complete && img.naturalWidth === 0) out(); else img.addEventListener('error', out);
  });

  /* Menu mobile et sous-menu des soins */
  var burger = $('.burger'), nav = $('#menu'), subBtn = $('.sub-btn');
  function fermer() { if (nav) nav.classList.remove('ouvert'); if (burger) burger.setAttribute('aria-expanded', 'false'); if (subBtn) subBtn.setAttribute('aria-expanded', 'false'); }
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var o = nav.classList.toggle('ouvert');
      burger.setAttribute('aria-expanded', String(o));
    });
  }
  if (subBtn) {
    subBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      subBtn.setAttribute('aria-expanded', String(subBtn.getAttribute('aria-expanded') !== 'true'));
    });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { fermer(); } });
  document.addEventListener('click', function (e) { if (subBtn && !e.target.closest('.has-sub')) subBtn.setAttribute('aria-expanded', 'false'); });

  /* Présélection du soin */
  function choisirSoin(v) {
    var sel = $('#f-soin');
    if (!sel || !v) return;
    for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === v) { sel.selectedIndex = i; return; }
  }
  try { choisirSoin(new URLSearchParams(location.search).get('soin')); } catch (e) {}

  /* Demande de rendez-vous : un succès ne s'affiche qu'après un envoi réellement accepté. */
  var form = $('#demande-form'), etat = $('#demande-etat');
  function recap(d) {
    return '<dl><dt>Prénom</dt><dd>' + esc(d.prenom) + '</dd><dt>Téléphone</dt><dd>' + esc(d.telephone) + '</dd>' +
      (d.email ? '<dt>E-mail</dt><dd>' + esc(d.email) + '</dd>' : '') +
      '<dt>Demande</dt><dd>' + esc(d.soinTexte) + '</dd><dt>Disponibilités</dt><dd>' + esc(d.disponibilites) + '</dd></dl>';
  }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function montrer(html) { etat.innerHTML = html; etat.hidden = false; etat.focus(); }
  var appel = '<a class="btn" href="' + TEL_LIEN + '">Appeler le ' + TEL_AFFICHE + '</a>';

  if (form && etat) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      ['f-prenom', 'f-tel', 'f-soin', 'f-dispo'].forEach(function (id) {
        var el = document.getElementById(id), err = document.getElementById(id + '-err');
        var bad = !el.value.trim() || (id === 'f-tel' && el.value.replace(/\D/g, '').length < 9);
        el.setAttribute('aria-invalid', String(bad));
        if (err) err.hidden = !bad;
        if (bad && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      var sel = $('#f-soin');
      var d = {
        prenom: $('#f-prenom').value.trim(), telephone: $('#f-tel').value.trim(), email: $('#f-email').value.trim(),
        soin: sel.value, soinTexte: sel.options[sel.selectedIndex].text,
        disponibilites: $('#f-dispo').value.trim(), message: $('#f-msg').value.trim()
      };
      if (!FORM_ENDPOINT) {
        montrer('<h3>Votre demande n’a pas été envoyée</h3><p>L’envoi en ligne n’est pas encore activé sur ce site. Pour réserver, appelez Chloé : elle note votre créneau et vous le confirme.</p>' + recap(d) + '<div>' + appel + '</div>');
        return;
      }
      var b = $('button[type="submit"]', form); b.disabled = true; b.textContent = 'Envoi en cours…';
      fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(d) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); form.hidden = true;
          montrer('<h3>Demande envoyée</h3><p>Merci ' + esc(d.prenom) + '. Chloé vous rappelle pour confirmer votre créneau. Le rendez-vous est réservé une fois confirmé par Chloé.</p>' + recap(d)); })
        .catch(function () { b.disabled = false; b.textContent = 'Envoyer ma demande';
          montrer('<h3>L’envoi n’a pas abouti</h3><p>Votre demande n’est pas partie. Réessayez dans un instant ou appelez directement Chloé.</p><div>' + appel + '</div>'); });
    });
  }

  /* Aperçu en un seul fichier : les liens entre pages affichent la vue correspondante. */
  if (window.N18_APERCU) {
    var pages = $$('[data-page]'), titres = window.N18_TITRES || {};
    var montrerPage = function (nom) {
      var trouve = false;
      pages.forEach(function (p) { var m = p.getAttribute('data-page') === nom; p.hidden = !m; if (m) trouve = true; });
      if (!trouve) return false;
      $$('.nav a[data-nav]').forEach(function (a) { if (a.getAttribute('data-nav') === nom) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
      if (titres[nom]) document.title = titres[nom];
      return true;
    };
    var depuisHash = function () {
      var h = (location.hash || '').slice(1) || 'accueil';
      if (!montrerPage(h)) { var el = document.getElementById(h); if (el) { var p = el.closest('[data-page]'); if (p) montrerPage(p.getAttribute('data-page')); el.scrollIntoView(); } else montrerPage('accueil'); }
    };
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[href]'); if (!a) return;
      var m = /^([a-z-]+)\.html(?:\?soin=([a-z-]+))?(?:#([\w-]+))?$/.exec(a.getAttribute('href')); if (!m) return;
      e.preventDefault(); fermer();
      var nom = m[1] === 'index' ? 'accueil' : m[1];
      montrerPage(nom); choisirSoin(m[2]);
      try { history.replaceState(null, '', '#' + nom); } catch (x) { location.hash = nom; }
      var cible = m[3] && document.getElementById(m[3]);
      if (cible) cible.scrollIntoView(); else window.scrollTo(0, 0);
    });
    window.addEventListener('hashchange', depuisHash);
    depuisHash();
  } else {
    $$('.nav a').forEach(function (a) { a.addEventListener('click', fermer); });
  }
})();

/* Hauteur du header d'accueil : pile le premier écran (menu + bandeau déduits) */
(function () {
  var o = document.querySelector('.ouverture');
  if (!o) return;
  function cale() {
    var h = 0;
    ['.top', '.defile'].forEach(function (s) { var e = document.querySelector(s); if (e) h += e.offsetHeight; });
    document.documentElement.style.setProperty('--haut-top', h + 'px');
  }
  cale();
  window.addEventListener('resize', cale);
})();

/* Cartes soins : déclenche l'arrivée quand la grille entre à l'écran */
(function(){
  var g=document.querySelector('.cartes');
  if(!g||!('IntersectionObserver' in window))return;
  document.documentElement.classList.add('js-anim');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){g.classList.add('vu');io.disconnect();}});},{threshold:.2});
  io.observe(g);
})();

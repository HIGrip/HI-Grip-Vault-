/* HÏ Grip — Zakelijk: Aanvraag 2.0 (zk-ask): doelgroep, Anders-velden, gepersonaliseerd, belmoment en controle. */
(function () {
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var SEGMENT = { retailer: 'winkel', club: 'club', studio: 'studio' };

  function toggle(box, on) {
    if (!box) return;
    box.hidden = !on;
    if ('disabled' in box) box.disabled = !on;
  }

  function clearErr(el) {
    var f = el.closest('.zk-field'), e = f && f.querySelector('.zk-field__err');
    if (f) f.classList.remove('is-bad');
    if (e) e.textContent = '';
    el.removeAttribute('aria-invalid');
  }

  function workdays(n) {
    var out = [], d = new Date();
    while (out.length < n) {
      d.setDate(d.getDate() + 1);
      if (d.getDay() === 0 || d.getDay() === 6) continue;
      out.push(new Date(d));
    }
    return out;
  }

  function setup(box) {
    if (box.dataset.zkaReady) return;
    box.dataset.zkaReady = 'true';
    var form = box.closest('form');
    form.noValidate = true;
    var lang = document.documentElement.lang || 'nl';
    var loc = lang.indexOf('nl') === 0 ? 'nl-NL' : lang;

    // Doelgroep: alleen de gekozen groep is zichtbaar en wordt verstuurd
    function audience() {
      var on = box.querySelector('[data-zka-aud]:checked');
      $$('[data-zka-group]', box).forEach(function (g) { toggle(g, !!on && g.dataset.zkaGroup === on.dataset.zkaAud); });
    }
    $$('[data-zka-aud]', box).forEach(function (r) { r.addEventListener('change', audience); });

    // Knoppen elders op de pagina kiezen alvast de juiste doelgroep
    $$('[data-zk-segment]').forEach(function (a) {
      if (a.dataset.zkaSeg) return;
      a.dataset.zkaSeg = 'true';
      a.addEventListener('click', function () {
        var r = box.querySelector('[data-zka-aud="' + (SEGMENT[a.dataset.zkSegment] || a.dataset.zkSegment) + '"]');
        if (r) { r.checked = true; audience(); }
      });
    });

    // Keuzes: meerkeuze in één verborgen veld, Anders opent een typveld
    $$('[data-zka-choice]', box).forEach(function (q) {
      var other = q.querySelector('[data-zka-other-box]'), multi = q.querySelector('[data-zka-multi-val]');
      q.addEventListener('change', function () {
        if (multi) {
          var vals = $$('input[type=checkbox]:checked', q).map(function (c) { return c.value; });
          multi.value = vals.join(', ');
          multi.disabled = !vals.length;
        }
        if (other) {
          var flag = q.querySelector('[data-zka-other]'), inp = other.querySelector('input');
          var on = !!(flag && flag.checked);
          if (on === !other.hidden) return;
          other.hidden = !on;
          inp.disabled = !on;
          if (on) inp.focus(); else { inp.value = ''; clearErr(inp); }
        }
      });
    });

    // Gepersonaliseerd wisselt de aantallen en toont de uitleg
    var perso = box.querySelector('[data-zka-perso]'), persoVal = box.querySelector('[data-zka-perso-val]');
    if (perso) perso.addEventListener('change', function () {
      var on = perso.checked;
      persoVal.value = on ? 'Ja' : 'Nee';
      $$('[data-zka-amount]', box).forEach(function (g) {
        var mine = (g.dataset.zkaAmount === 'perso') === on;
        g.hidden = !mine;
        $$('input', g).forEach(function (i) { i.disabled = !mine; if (!mine) i.checked = false; });
      });
      var hint = box.querySelector('[data-zka-perso-hint]');
      if (hint) hint.hidden = !on;
    });

    // Belmoment: de komende werkdagen, vanaf morgen
    var days = box.querySelector('[data-zka-days]');
    workdays(parseInt(box.dataset.days, 10) || 5).forEach(function (d) {
      var label = d.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' });
      var l = document.createElement('label');
      l.className = 'zka-day';
      l.innerHTML = '<input type="radio" name="contact[Dag]"><span><small></small><b></b><small></small></span>';
      var inp = l.querySelector('input'), parts = l.querySelectorAll('small');
      inp.value = label;
      inp.setAttribute('aria-label', label);
      parts[0].textContent = d.toLocaleDateString(loc, { weekday: 'short' }).replace('.', '');
      parts[1].textContent = d.toLocaleDateString(loc, { month: 'short' }).replace('.', '');
      l.querySelector('b').textContent = d.getDate();
      days.appendChild(l);
    });

    var when = box.querySelector('[data-zka-when]'), note = box.querySelector('[data-zka-note]');
    var submit = box.querySelector('[data-zka-submit]'), errWhen = box.querySelector('[data-zka-err-when]');
    function way() {
      var call = !!box.querySelector('[data-zka-way="call"]:checked');
      toggle(when, call);
      if (note) note.hidden = call;
      submit.textContent = call ? box.dataset.submitCall : box.dataset.submitMail;
      return call;
    }
    $$('[data-zka-way]', box).forEach(function (r) { r.addEventListener('change', way); });
    when.addEventListener('change', function () { errWhen.textContent = ''; });

    // Foutmelding verdwijnt zodra je typt
    box.addEventListener('input', function (e) { if (e.target.matches('[data-zka-req]')) clearErr(e.target); });

    // Capture op window: Shopify's hCaptcha-script verstuurt anders zelf via form.submit(), ook als de controle faalt
    window.addEventListener('submit', function (e) {
      if (e.target !== form) return;
      var first = null;
      $$('[data-zka-req]', box).forEach(function (el) {
        if (el.disabled || el.closest('[hidden]')) return;
        var v = el.value.trim(), msg = '';
        if (!v) msg = box.dataset.errRequired;
        else if (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = box.dataset.errEmail;
        else if (el.type === 'tel' && v.replace(/\D/g, '').length < 9) msg = box.dataset.errPhone;
        var f = el.closest('.zk-field'), err = f && f.querySelector('.zk-field__err');
        if (f) f.classList.toggle('is-bad', !!msg);
        if (err) err.textContent = msg;
        if (msg) { el.setAttribute('aria-invalid', 'true'); if (!first) first = el; } else el.removeAttribute('aria-invalid');
      });
      if (way() && (!when.querySelector('input[name="contact[Dag]"]:checked') || !when.querySelector('input[name="contact[Tijd]"]:checked'))) {
        errWhen.textContent = box.dataset.errWhen;
        if (!first) first = when.querySelector('input');
      }
      if (note && note.hidden) note.querySelector('textarea').value = '';
      if (first) { e.preventDefault(); e.stopImmediatePropagation(); first.focus(); }
    }, true);

    audience();
    way();
  }

  function init(root) { $$('[data-zka]', root || document).forEach(setup); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { init(); });
  else init();
  document.addEventListener('shopify:section:load', function (e) { init(e.target); });
})();

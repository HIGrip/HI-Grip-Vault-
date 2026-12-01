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

    // Belmoment: werkdagen vanaf morgen. Met agendakoppeling alleen de vrije halve uren uit de agenda van info@
    var days = box.querySelector('[data-zka-days]'), times = box.querySelector('[data-zka-times]');
    var slot = box.querySelector('[data-zka-slot]'), fixedTimes = times.innerHTML;
    var nDays = parseInt(box.dataset.days, 10) || 5, url = box.dataset.slotsUrl, agenda = null, asked = false;

    function note_(text) {
      var p = document.createElement('p');
      p.className = 'zka-hint zka-times__note';
      p.textContent = text;
      return p;
    }

    function renderDays(list) {
      days.innerHTML = '';
      list.forEach(function (day) {
        var d = new Date(day.datum + 'T12:00:00'), full = !!day.tijden && !day.tijden.length;
        var label = d.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' });
        var l = document.createElement('label');
        l.className = 'zka-day' + (full ? ' is-full' : '');
        l.innerHTML = '<input type="radio" name="contact[Dag]"><span><small></small><b></b><small></small></span>';
        var inp = l.querySelector('input'), parts = l.querySelectorAll('small');
        inp.value = label;
        inp.dataset.iso = day.datum;
        inp.disabled = full;
        inp.setAttribute('aria-label', label);
        parts[0].textContent = d.toLocaleDateString(loc, { weekday: 'short' }).replace('.', '');
        parts[1].textContent = d.toLocaleDateString(loc, { month: 'short' }).replace('.', '');
        l.querySelector('b').textContent = d.getDate();
        days.appendChild(l);
      });
    }

    function renderTimes(list) {
      times.innerHTML = '';
      if (!list) { times.appendChild(note_(box.dataset.pickDay)); return; }
      if (!list.length) { times.appendChild(note_(box.dataset.noTimes)); return; }
      list.forEach(function (t) {
        var l = document.createElement('label');
        l.className = 'zka-chip';
        l.innerHTML = '<input type="radio" name="contact[Tijd]"><span></span>';
        l.querySelector('input').value = t;
        l.querySelector('span').textContent = t;
        times.appendChild(l);
      });
    }

    function fixed() {
      agenda = null;
      renderDays(workdays(nDays).map(function (d) {
        return { datum: d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2), tijden: null };
      }));
      times.innerHTML = fixedTimes;
    }

    // Pas ophalen als iemand voor bellen kiest; lukt het niet, dan de vaste tijden
    function loadAgenda() {
      if (asked || !url) return;
      asked = true;
      days.innerHTML = '';
      days.appendChild(note_(box.dataset.loading));
      times.innerHTML = '';
      var ctrl = window.AbortController ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 8000);
      fetch(url + (url.indexOf('?') < 0 ? '?' : '&') + 'dagen=' + nDays, ctrl ? { signal: ctrl.signal } : {})
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (data) {
          clearTimeout(timer);
          if (!data || !data.dagen || !data.dagen.length) throw new Error('leeg');
          agenda = {};
          data.dagen.forEach(function (d) { agenda[d.datum] = d.tijden || []; });
          renderDays(data.dagen);
          renderTimes(null);
        })
        .catch(function () { clearTimeout(timer); fixed(); });
    }

    fixed();
    if (url) times.innerHTML = '';
    days.addEventListener('change', function (e) {
      if (agenda && e.target.dataset.iso) renderTimes(agenda[e.target.dataset.iso]);
    });

    var when = box.querySelector('[data-zka-when]'), note = box.querySelector('[data-zka-note]');
    var submit = box.querySelector('[data-zka-submit]'), errWhen = box.querySelector('[data-zka-err-when]');
    function way() {
      var on = box.querySelector('[data-zka-way]:checked'), kind = on ? on.dataset.zkaWay : 'mail', call = kind !== 'mail';
      toggle(when, call);
      if (note) note.hidden = call;
      submit.textContent = kind === 'video' ? box.dataset.submitVideo : call ? box.dataset.submitCall : box.dataset.submitMail;
      if (call) loadAgenda();
      return call;
    }
    $$('[data-zka-way]', box).forEach(function (r) { r.addEventListener('change', way); });
    when.addEventListener('change', function () { errWhen.textContent = ''; });

    function fieldValue(sel) {
      var el = $$(sel, box).filter(function (i) { return !i.matches(':disabled'); })[0];
      return el ? el.value.trim().replace(/\s*·\s*/g, ' ') : '';
    }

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
      var day = when.querySelector('input[name="contact[Dag]"]:checked'), time = when.querySelector('input[name="contact[Tijd]"]:checked');
      if (way() && (!day || !time)) {
        errWhen.textContent = box.dataset.errWhen;
        if (!first) first = when.querySelector('input:not(:disabled)');
      }
      var video = !!box.querySelector('[data-zka-way="video"]:checked');
      if (slot) slot.value = day && time ? [day.dataset.iso + ' ' + time.value].concat(video ? ['Google Meet'] : [], fieldValue('[autocomplete="name"]'), fieldValue('[autocomplete="organization"]')).join(' · ') : '';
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

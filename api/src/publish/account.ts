// The reader's account row: photo, name and Arithland ID, at the top of the
// catalog and of every published book, where the bazaar header shows it.
// The row follows mbooks' own colours (the page's CSS variables). «خروج از حساب»
// looks and asks as everywhere in Arithland (games/site/elemath/idrow.js and
// account-row.css in EducationMarket: keep the words and colours in step), then
// ends the mbooks session and then signs out of the Arithland account
// itself (bazaar /game-logout), else that session would sign the reader
// straight back in; the login page then returns to the same page.

export const ACCOUNT_CSS = `
.mb-account{ display:flex; align-items:center; gap:.6rem; margin:0 0 .8rem; min-height:2.6rem; font-size:.88rem; line-height:1.45 }
.mb-account:empty{ display:none }
#title-block-header .mb-account{ order:-3; align-self:stretch; justify-self:stretch; width:100% }
.mb-account .mb-pic{ width:3.25rem; height:3.25rem; border-radius:50%; object-fit:cover; flex:none; background:var(--rule, #d9ddd8); border:1px solid var(--rule, #d9ddd8) }
.mb-account .mb-none{ display:inline-flex; align-items:center; justify-content:center; font-weight:700; font-size:1.25rem; color:var(--ink-2, #4a5570) }
.mb-account .mb-me{ display:flex; align-items:center; gap:.6rem; flex:1 1 auto; min-width:0; color:inherit; text-decoration:none }
.mb-account .mb-who{ display:flex; flex-direction:column; min-width:0; flex:1 1 auto }
.mb-account .mb-who b{ overflow:hidden; text-overflow:ellipsis; white-space:nowrap }
.mb-account .mb-at{ align-self:flex-start; color:var(--ink-2, #4a5570); font-size:.8rem; unicode-bidi:isolate }
.mb-account .mb-out{ --mb-red:#c62828; flex:none; font:inherit; font-size:13px; font-weight:700; color:var(--mb-red); background:color-mix(in srgb, var(--mb-red) 7%, transparent); border:1px solid color-mix(in srgb, var(--mb-red) 55%, transparent); border-radius:999px; padding:0 14px; min-height:44px; white-space:nowrap; cursor:pointer }
.mb-account .mb-out:hover, .mb-account .mb-out:focus-visible{ background:color-mix(in srgb, var(--mb-red) 15%, transparent) }
.mb-ask{ position:fixed; inset:0; background:#0008; display:flex; align-items:center; justify-content:center; z-index:2000; padding:16px }
.mb-ask > div{ background:#fff; color:#1d2430; border-radius:18px; padding:20px; max-width:420px; width:100%; text-align:start; box-shadow:0 10px 40px #0004 }
.mb-ask h3{ margin:0 0 6px; font-size:18px; color:inherit }
.mb-ask p{ font-size:14px; margin:0; line-height:1.9; color:inherit }
.mb-ask .mb-row2{ display:flex; gap:8px; flex-wrap:wrap; margin-top:16px }
.mb-ask button{ flex:1 1 auto; font:inherit; font-size:15px; font-weight:700; min-height:44px; padding:0 18px; border-radius:12px; cursor:pointer; border:1px solid color-mix(in srgb, currentColor 30%, transparent); background:transparent; color:inherit }
.mb-ask .mb-stay{ background:#1d2430; color:#fff; border-color:transparent }
`;

export const ACCOUNT_JS = `
(function () {
  var row = document.getElementById('mb-account');
  if (!row) return;
  var fa = (document.documentElement.lang || 'fa').slice(0, 2) !== 'en';
  var tld = /(^|\\.)arith\\.ir$/.test(location.hostname) ? 'ir' : 'land';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  fetch('/api/auth/me', { credentials: 'same-origin' }).then(function (r) { return r.json(); }).then(function (j) {
    var u = j && j.user;
    if (!u) return;
    var pic = u.avatarUrl
      ? '<img class="mb-pic" src="' + esc(u.avatarUrl) + '" alt="">'
      : '<span class="mb-pic mb-none" aria-hidden="true">' + esc((u.name || '?').trim().charAt(0)) + '</span>';
    // Photo and name open the Arithland profile (photo, name, ID), as in the bazaar header.
    row.innerHTML = '<a class="mb-me" href="https://bazaar.arith.' + tld + '/profile?lang=' + (fa ? 'fa' : 'en') + '" title="' + (fa ? 'ویرایش عکس و نام' : 'Edit your photo and name') + '">' + pic +
      '<span class="mb-who"><b>' + esc(u.name || '') + '</b>' +
      (u.username ? '<span class="mb-at" dir="ltr">@' + esc(u.username) + '</span>' : '') + '</span></a>' +
      '<button type="button" class="mb-out" title="' + (fa ? 'خروج از حساب آریث‌لند' : 'Sign out of your Arithland account') + '">' + (fa ? 'خروج از حساب' : 'Sign out') + '</button>';
    row.querySelector('.mb-out').addEventListener('click', ask);
    function leave() {
      var go = function () {
        location.href = 'https://bazaar.arith.' + tld + '/game-logout?' + new URLSearchParams({ game: 'mbooks', next: location.pathname, lang: fa ? 'fa' : 'en' }).toString();
      };
      fetch('/api/auth/logout', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: '{}' }).then(go, go);
    }
    function ask() {
      if (document.querySelector('.mb-ask')) return;
      var back = document.activeElement;
      var d = document.createElement('div');
      d.className = 'mb-ask';
      d.setAttribute('role', 'alertdialog');
      d.setAttribute('aria-modal', 'true');
      d.setAttribute('aria-labelledby', 'mb-ask-h');
      d.setAttribute('aria-describedby', 'mb-ask-p');
      d.innerHTML = '<div><h3 id="mb-ask-h">' + (fa ? 'خروج از حساب کاربری' : 'Sign out of your account') + '</h3>' +
        '<p id="mb-ask-p">' + (fa ? 'پیشرفت و ستاره‌های شما در حسابتان محفوظ می‌ماند. برای ورود دوباره می‌توانید از کد پیامکی، حساب گوگل یا کلید عبور استفاده کنید؛ هر کدام که برای حسابتان فعال است. آیا می‌خواهید از حساب خود خارج شوید؟'
          : 'Your progress and stars stay safe in your account. To sign in again, use an SMS code, your Google account or a passkey, whichever is set up for your account. Do you want to sign out?') + '</p>' +
        '<div class="mb-row2"><button type="button" class="mb-stay">' + (fa ? 'نه، می‌مانم' : 'No, stay') + '</button>' +
        '<button type="button" class="mb-leave">' + (fa ? 'بله، خارج می‌شوم' : 'Yes, sign me out') + '</button></div></div>';
      document.body.appendChild(d);
      function close() { d.remove(); document.removeEventListener('keydown', onKey, true); if (back && back.focus) back.focus({ preventScroll: true }); }
      function onKey(e) { if (e.key === 'Escape') { e.preventDefault(); close(); } }
      document.addEventListener('keydown', onKey, true);
      d.addEventListener('click', function (e) {
        if (e.target === d || e.target.closest('.mb-stay')) close();
        else if (e.target.closest('.mb-leave')) { d.querySelector('.mb-leave').disabled = true; leave(); }
      });
      d.querySelector('.mb-stay').focus({ preventScroll: true });
    }
  }, function () { /* offline: no row */ });
})();
`;

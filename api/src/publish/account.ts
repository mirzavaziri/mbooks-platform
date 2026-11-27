// The reader's account row: photo, name and Arithland ID, at the top of the
// catalog and of every published book, where the bazaar header shows it.
// The row follows mbooks' own colours (the page's CSS variables). «خروج»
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
.mb-account .mb-out{ font:inherit; font-size:.8rem; color:var(--moss, #2f6b5a); background:transparent; border:1px solid currentColor; border-radius:999px; padding:.3rem .9rem; cursor:pointer }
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
      '<button type="button" class="mb-out">' + (fa ? 'خروج' : 'Sign out') + '</button>';
    row.querySelector('.mb-out').addEventListener('click', function () {
      var go = function () {
        location.href = 'https://bazaar.arith.' + tld + '/game-logout?' + new URLSearchParams({ game: 'mbooks', next: location.pathname, lang: fa ? 'fa' : 'en' }).toString();
      };
      fetch('/api/auth/logout', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: '{}' }).then(go, go);
    });
  }, function () { /* offline: no row */ });
})();
`;

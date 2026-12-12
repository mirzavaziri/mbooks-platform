// node --import tsx --test test/access.test.ts   (no database needed)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { decidePublic, rulesActive, FALLBACK_FROM, type AccessInput, type Rules } from '../src/lib/rules.js';
import { parseGuest, serializeGuest, guestRead, tehranDay, isBot, isBookDocument } from '../src/lib/guest.js';

const BEFORE = FALLBACK_FROM - 1000;
const AFTER = FALLBACK_FROM + 3600_000;
const rules: Rules = { from: FALLBACK_FROM, mode: 'auto', reads: 3, plays: 10 };
const UA = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131 Mobile Safari/537.36';
const fa = { slug: 'gereh', type: 'fiction-fa', open: false };
const en = { slug: 'girihbench-en', type: 'textbook-en', open: false };

function inp(over: Partial<AccessInput>): AccessInput {
  return { book: fa, user: null, uri: '/gereh/', ir: true, userAgent: UA, cookies: {}, hostname: 'mbooks.arith.land', rules, now: AFTER, ...over };
}
const never = async () => { throw new Error('backend must not be asked'); };

test('switch: inactive one second before 1 Dey, active at 00:00 Tehran', () => {
  assert.equal(rulesActive(rules, FALLBACK_FROM - 1), false);
  assert.equal(rulesActive(rules, FALLBACK_FROM), true);
  assert.equal(rulesActive({ ...rules, mode: 'on' }, BEFORE), true);
  assert.equal(rulesActive({ ...rules, mode: 'off' }, AFTER), false);
  assert.equal(new Date(FALLBACK_FROM).toISOString(), '2026-12-21T20:30:00.000Z');
});

test('before 1 Dey nothing changes', async () => {
  assert.deepEqual(await decidePublic(inp({ now: BEFORE }), never), { code: 401, loginPath: '/login' });
  assert.deepEqual(await decidePublic(inp({ now: BEFORE, ir: false }), never), { code: 401, loginPath: '/login' });
  assert.deepEqual(await decidePublic(inp({ now: BEFORE, user: { arithUserId: 5 } }), never), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ now: BEFORE, book: { ...fa, open: true } }), never), { code: 204 });
});

test('Iranian guest: three books, then the login; the same book again the same day', async () => {
  let cookie: string | undefined;
  for (const slug of ['a-book', 'b-book', 'c-book']) {
    const r = await decidePublic(inp({ book: { ...fa, slug }, uri: `/${slug}/`, cookies: { 'arith-guest': cookie } }), never);
    assert.equal(r.code, 204);
    assert.ok(r.setCookie, 'a new book sets the cookie');
    assert.match(r.setCookie!, /; Domain=arith\.land; Path=\/; Max-Age=31536000; Secure; SameSite=Lax$/);
    cookie = r.setCookie!.split(';')[0].slice('arith-guest='.length);
  }
  assert.equal(parseGuest(cookie).r, 3);
  // the fourth book
  assert.deepEqual(await decidePublic(inp({ book: { ...fa, slug: 'd-book' }, uri: '/d-book/', cookies: { 'arith-guest': cookie } }), never), { code: 401, loginPath: '/login' });
  // its images too
  assert.equal((await decidePublic(inp({ book: { ...fa, slug: 'd-book' }, uri: '/d-book/figures/1.png', cookies: { 'arith-guest': cookie } }), never)).code, 401);
  // a book already opened today, page and files, no new cookie
  assert.deepEqual(await decidePublic(inp({ book: { ...fa, slug: 'b-book' }, uri: '/b-book/index.html', cookies: { 'arith-guest': cookie } }), never), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ book: { ...fa, slug: 'b-book' }, uri: '/b-book/x.css', cookies: { 'arith-guest': cookie } }), never), { code: 204 });
  // the next day the same book is a new reading session, and none is left
  assert.equal((await decidePublic(inp({ book: { ...fa, slug: 'b-book' }, uri: '/b-book/', cookies: { 'arith-guest': cookie }, now: AFTER + 86400_000 }), never)).code, 401);
});

test('files of a book never count; the .ir domain gets its own cookie', async () => {
  const r = await decidePublic(inp({ uri: '/gereh/figures/a.webp' }), never);
  assert.deepEqual(r, { code: 204 });
  const r2 = await decidePublic(inp({ hostname: 'mbooks.arith.ir' }), never);
  assert.match(r2.setCookie!, /Domain=arith\.ir;/);
});

test('the games\' plays in the cookie are kept and do not use up the reads', async () => {
  const games = '1~p7~r0~gfraxum.1a2b3~gprofit.1a2b4';
  const r = await decidePublic(inp({ cookies: { 'arith-guest': games } }), never);
  const g = parseGuest(r.setCookie!.split(';')[0].slice(12));
  assert.equal(g.p, 7);
  assert.deepEqual(g.g, [['fraxum', '1a2b3'], ['profit', '1a2b4']]);
  assert.equal(g.r, 1);
  // ten plays use up the allowance for books too (whichever comes first)
  assert.deepEqual(await decidePublic(inp({ cookies: { 'arith-guest': '1~p10~r0' } }), never), { code: 401, loginPath: '/login' });
  assert.deepEqual(await decidePublic(inp({ cookies: { 'arith-guest': '1~p10~r1~bgereh.' + tehranDay(AFTER) } }), never), { code: 204 });
});

test('outside Iran: free without sign-in, in any language; crawlers still meet the wall', async () => {
  assert.deepEqual(await decidePublic(inp({ ir: false }), never), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ ir: false, book: en, uri: '/girihbench-en/' }), never), { code: 204 });
  for (const ua of ['Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)', 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2)', 'ClaudeBot/1.0', 'CCBot/2.0', 'curl/8.5.0', 'python-requests/2.32', '']) {
    assert.deepEqual(await decidePublic(inp({ ir: false, userAgent: ua }), never), { code: 401, loginPath: '/login' }, ua);
    assert.deepEqual(await decidePublic(inp({ ir: true, userAgent: ua }), never), { code: 401, loginPath: '/login' }, ua);
  }
});

test('English books in Iran keep their flag and are never counted', async () => {
  assert.deepEqual(await decidePublic(inp({ book: en, uri: '/girihbench-en/' }), never), { code: 401, loginPath: '/login' });
  assert.deepEqual(await decidePublic(inp({ book: { ...en, open: true }, uri: '/girihbench-en/' }), never), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ book: en, uri: '/girihbench-en/', user: { arithUserId: 9 } }), never), { code: 204 });
});

test('signed in: the backend decides from the account, even when the address is abroad', async () => {
  const asked: string[] = [];
  const no = async (id: number, slug: string, ip: boolean) => { asked.push(`${id}:${slug}:${ip}`); return false; };
  const yes = async (id: number, slug: string, ip: boolean) => { asked.push(`${id}:${slug}:${ip}`); return true; };
  assert.deepEqual(await decidePublic(inp({ user: { arithUserId: 9 } }), yes), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ user: { arithUserId: 9 } }), no), { code: 401, loginPath: '/subscribe' });
  // a verified Iranian phone behind a VPN: the address says abroad, the backend says no
  assert.deepEqual(await decidePublic(inp({ user: { arithUserId: 9 }, ir: false }), no), { code: 401, loginPath: '/subscribe' });
  assert.deepEqual(await decidePublic(inp({ user: { arithUserId: 9 }, uri: '/gereh/fig.png' }), no), { code: 204 });
  assert.deepEqual(await decidePublic(inp({ user: { arithUserId: null } }), no), { code: 204 });
  assert.deepEqual(asked, ['9:gereh:true', '9:gereh:true', '9:gereh:false']);
});

test('cookie parser: round trip, junk is a fresh cookie, caps kept', () => {
  const s = '1~p10~r2~gfraxum.abc~gpro-fit.z9~bgereh.20261222~bsherlos-fa.20261223';
  assert.equal(serializeGuest(parseGuest(s)), s);
  assert.deepEqual(parseGuest('garbage'), { p: 0, r: 0, g: [], b: [] });
  assert.deepEqual(parseGuest('2~p3'), { p: 0, r: 0, g: [], b: [] });
  assert.equal(parseGuest('1~p3~gBAD.x~b.1~bx.123').g.length, 0);
  const many = '1~p0~r0' + Array.from({ length: 12 }, (_, i) => `~gg${i}.${i}`).join('');
  assert.equal(parseGuest(many).g.length, 12);
  assert.equal(parseGuest(serializeGuest(parseGuest(many))).g.length, 10);
  assert.equal(guestRead('1~p0~r3', 'x', true, 3).allow, false);
});

test('Tehran day and document paths', () => {
  assert.equal(tehranDay(Date.UTC(2026, 11, 21, 20, 29)), '20261221');
  assert.equal(tehranDay(Date.UTC(2026, 11, 21, 20, 30)), '20261222');
  for (const u of ['/gereh', '/gereh/', '/gereh/index.html', '/gereh/?x=1']) assert.equal(isBookDocument(u), true, u);
  for (const u of ['/gereh/fig.png', '/gereh/a/index.html', '/gereh/style.css']) assert.equal(isBookDocument(u), false, u);
  assert.equal(isBot(UA), false);
  assert.equal(isBot('Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Version/18.0 Mobile/15E148 Safari/604.1'), false);
});

const FIX = '/root/EducationMarket/games/data/arith-guest-fixtures.json';
test('agrees with the games\' fixtures (fork B)', { skip: !existsSync(FIX) }, () => {
  const fx = JSON.parse(readFileSync(FIX, 'utf8'));
  const cases: any[] = Array.isArray(fx) ? fx : fx.cases ?? [];
  assert.ok(cases.length > 0);
  for (const c of cases) {
    const got = parseGuest(c.in);
    assert.equal(got.p, c.parsed.p, c.name);
    assert.equal(got.r, c.parsed.r, c.name);
    assert.deepEqual(got.g.map(([game, t36]) => ({ game, t: parseInt(t36, 36) })), c.parsed.g, c.name);
    assert.deepEqual(got.b.map(([book, day]) => ({ book, day })), c.parsed.b, c.name);
    assert.equal(serializeGuest(got), c.canon, c.name);
  }
});

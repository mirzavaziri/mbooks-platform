// The site-wide guest allowance cookie, shared with the games (client.js)
// on .arith.land / .arith.ir (plan section 3):
//   arith-guest=1~p<plays>~r<reads>~g<game>.<minute36>~…~b<slug>.<yyyymmdd>~…
// p = paid-game plays, r = book reading sessions (one book on one Tehran
// day), at most 10 g and 3 b entries. mbooks only ever changes r and the b
// entries; p and the g entries are kept exactly as the games wrote them.
// Anything unreadable counts as a fresh cookie (failing toward free).

export type Guest = { p: number; r: number; g: [string, string][]; b: [string, string][] };

export const GUEST_COOKIE = 'arith-guest';
const MAX_G = 10;
const MAX_B = 3;
const SLUG = /^[a-z0-9-]+$/;

export function emptyGuest(): Guest {
  return { p: 0, r: 0, g: [], b: [] };
}

export function parseGuest(raw: string | undefined | null): Guest {
  const out = emptyGuest();
  if (!raw) return out;
  const parts = String(raw).split('~');
  if (parts[0] !== '1') return out;
  for (const part of parts.slice(1)) {
    const tag = part[0];
    const rest = part.slice(1);
    if (tag === 'p' || tag === 'r') {
      if (!/^(0|[1-9]\d{0,2})$/.test(rest)) continue;
      out[tag] = Number(rest);
    } else if (tag === 'g' || tag === 'b') {
      const dot = rest.indexOf('.');
      if (dot <= 0) continue;
      const name = rest.slice(0, dot);
      const val = rest.slice(dot + 1);
      if (!SLUG.test(name)) continue;
      if (tag === 'g' ? !/^[0-9a-z]{1,10}$/.test(val) : !/^\d{8}$/.test(val)) continue;
      out[tag].push([name, val]);
    }
  }
  // every entry is read; the writer keeps the last 10 and 3
  return out;
}

export function serializeGuest(g: Guest): string {
  const parts = ['1', `p${g.p}`, `r${g.r}`];
  for (const [n, v] of g.g.slice(-MAX_G)) parts.push(`g${n}.${v}`);
  for (const [n, v] of g.b.slice(-MAX_B)) parts.push(`b${n}.${v}`);
  return parts.join('~');
}

/** yyyymmdd of the Tehran day (UTC+3:30, Iran keeps no daylight saving). */
export function tehranDay(now = Date.now()): string {
  const d = new Date(now + 210 * 60_000);
  return `${d.getUTCFullYear()}${String(d.getUTCMonth() + 1).padStart(2, '0')}${String(d.getUTCDate()).padStart(2, '0')}`;
}

/** The book's slug as it is written in the cookie. */
export function cookieSlug(slug: string): string {
  return slug.toLowerCase().replace(/[^a-z0-9-]/g, '-').slice(0, 60);
}

export type GuestDecision = { allow: boolean; cookie?: string };

/**
 * May an Iranian guest open this (Persian) book? `doc` is true for the
 * book's page itself, which counts a new (book, day); its images and other
 * files never count. The allowance is used up by `plays` paid-game plays
 * or `reads` reading sessions, whichever comes first; a book already
 * opened today stays open for the rest of that day.
 */
export function guestRead(raw: string | undefined, slug: string, doc: boolean, reads: number, plays = 10, now = Date.now()): GuestDecision {
  const g = parseGuest(raw);
  const s = cookieSlug(slug);
  const today = tehranDay(now);
  if (g.b.some(([n, d]) => n === s && d === today)) return { allow: true };
  if (g.r >= reads || g.p >= plays) return { allow: false };
  if (!doc) return { allow: true };
  g.r += 1;
  g.b = g.b.filter(([n]) => n !== s);
  g.b.push([s, today]);
  return { allow: true, cookie: serializeGuest(g) };
}

/** Known search engines, AI crawlers and scripted clients keep the login wall. */
const BOT = /bot\b|bot\/|crawl|spider|slurp|archiver|scrap|headless|facebookexternalhit|meta-externalagent|gptbot|chatgpt|oai-searchbot|claude|anthropic|ccbot|perplexity|bytespider|amazonbot|applebot|petalbot|semrush|ahrefs|yandex|baidu|duckduck|curl\/|wget\/|python-requests|python-urllib|aiohttp|httpx|go-http-client|okhttp|java\/|libwww|node-fetch|axios|^$/i;

export function isBot(userAgent: string | undefined): boolean {
  return BOT.test(String(userAgent ?? '').trim());
}

/** The book page itself: /<slug>, /<slug>/ or /<slug>/index.html. */
export function isBookDocument(uri: string): boolean {
  const path = uri.split('?')[0].split('#')[0];
  return /^\/[^/]+\/?$/.test(path) || /^\/[^/]+\/index\.html$/.test(path);
}

export function guestSetCookie(value: string, hostname: string): string {
  const domain = /(^|\.)arith\.ir$/.test(hostname) ? 'arith.ir' : 'arith.land';
  return `${GUEST_COOKIE}=${value}; Domain=${domain}; Path=/; Max-Age=31536000; Secure; SameSite=Lax`;
}

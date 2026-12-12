// The access rules of 1 Dey 1405 (approved by the owner 2026-12-12; plan in
// EducationMarket docs/access-rules-dey.md). The rules themselves live in
// the bazaar backend (settings access_rules_from / access_rules_mode); this
// file asks its internal API (never reachable from the internet: nginx
// listens on 8090 inside bazar_network only, key in INTERNAL_API_KEY) and
// keeps the answer for 60 seconds.
//
// Failure is never a reason to lock a reader out: if the backend does not
// answer, the built-in date below is used (the same constant as the games'
// client.js), and a failed subscription check allows the page.

import { guestRead, guestSetCookie, isBookDocument, isBot, GUEST_COOKIE } from './guest.js';

export type Rules = { from: number; mode: 'auto' | 'on' | 'off'; reads: number; plays: number };

// 1 Dey 1405 00:00 Tehran (UTC+3:30, no daylight saving).
export const FALLBACK_FROM = Date.UTC(2026, 11, 21, 20, 30);
const FALLBACK: Rules = { from: FALLBACK_FROM, mode: 'auto', reads: 3, plays: 10 };

const base = () => (process.env.ARITH_INTERNAL_URL ?? 'http://bazar_nginx:8090').replace(/\/+$/, '');
const key = () => process.env.INTERNAL_API_KEY ?? '';

let cached: { rules: Rules; until: number } | null = null;

async function fetchJson(path: string, init: RequestInit, timeoutMs: number): Promise<any> {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), timeoutMs);
  try {
    const res = await fetch(base() + path, {
      ...init,
      signal: ctl.signal,
      headers: { Accept: 'application/json', 'X-Internal-Key': key(), ...(init.headers ?? {}) },
    });
    const body = await res.json().catch(() => null);
    return { status: res.status, body };
  } finally {
    clearTimeout(timer);
  }
}

export function parseRules(body: any): Rules | null {
  const d = body?.data ?? body;
  if (!d || typeof d !== 'object') return null;
  const from = Date.parse(String(d.from ?? ''));
  const mode = d.mode === 'on' || d.mode === 'off' ? d.mode : 'auto';
  const reads = Number(d.guest?.reads);
  const plays = Number(d.guest?.plays);
  if (!Number.isFinite(from)) return null;
  return {
    from,
    mode,
    reads: Number.isInteger(reads) && reads > 0 ? reads : 3,
    plays: Number.isInteger(plays) && plays > 0 ? plays : 10,
  };
}

export async function getRules(now = Date.now()): Promise<Rules> {
  if (cached && cached.until > now) return cached.rules;
  if (!key()) return FALLBACK;
  try {
    const { status, body } = await fetchJson('/api/v1/internal/access/rules', { method: 'GET' }, 800);
    const rules = status === 200 ? parseRules(body) : null;
    if (rules) {
      cached = { rules, until: now + 60_000 };
      return rules;
    }
  } catch {
    // fall through to the built-in date
  }
  cached = { rules: cached?.rules ?? FALLBACK, until: now + 15_000 };
  return cached.rules;
}

export function rulesActive(rules: Rules, now = Date.now()): boolean {
  if (rules.mode === 'on') return true;
  if (rules.mode === 'off') return false;
  return now >= rules.from;
}

// One book read by a signed-in reader: the backend decides Iran or not from
// the account (verified Iranian phone) or, failing that, from `ir` (the
// visitor's address, nginx geo), counts the read when the Iran rules apply
// (once per book per Tehran day, AccessService::play with game 'mbooks')
// and says whether the reader may go on (trial, subscription or abroad). Kept 5 minutes per
// (reader, book) so a reader turning pages does not ask every time.
const playCache = new Map<string, { access: boolean; until: number }>();

export async function readerMayRead(arithUserId: number, slug: string, ipIran: boolean, now = Date.now()): Promise<boolean> {
  const k = `${arithUserId}:${slug}:${ipIran ? 1 : 0}`;
  const hit = playCache.get(k);
  if (hit && hit.until > now) return hit.access;
  if (!key()) return true;
  let access = true;
  try {
    const { status, body } = await fetchJson(
      '/api/v1/internal/access/play',
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user: arithUserId, game: 'mbooks', item: slug, ir: ipIran }),
      },
      800,
    );
    if (status === 200) {
      const d = body?.data ?? body;
      access = d?.access !== false;
    }
  } catch {
    access = true;
  }
  playCache.set(k, { access, until: now + (access ? 300_000 : 60_000) });
  if (playCache.size > 5000) {
    for (const [ck, v] of playCache) if (v.until <= now) playCache.delete(ck);
  }
  return access;
}

// ---- The decision for one public book request (plan section 3) ----

export type PublicBook = { slug: string; type: string; open: boolean };
export type AccessInput = {
  book: PublicBook;
  user: { arithUserId: number | null } | null;
  uri: string;
  ir: boolean;
  userAgent: string | undefined;
  cookies: Record<string, string | undefined>;
  hostname: string;
  rules: Rules;
  now?: number;
};
export type AccessResult = { code: 204 | 401; loginPath?: '/login' | '/subscribe'; setCookie?: string };

export async function decidePublic(
  input: AccessInput,
  mayRead: (arithUserId: number, slug: string, ipIran: boolean) => Promise<boolean> = readerMayRead,
): Promise<AccessResult> {
  const { book, user } = input;
  const now = input.now ?? Date.now();
  if (book.open) return { code: 204 };
  const active = rulesActive(input.rules, now);
  const english = book.type === 'textbook-en';

  if (user) {
    // Signed in: before 1 Dey, English books and the book's files are let
    // through as before. For a Persian book's page the backend decides from
    // the account (owner, 2026-12-12: a verified Iranian phone means the
    // Iran rules even behind a VPN; otherwise the address decides, which is
    // why the address's verdict is passed along) and answers trial,
    // subscription or abroad. X-Arith-IR alone never lets a reader through.
    if (!active || english || !isBookDocument(input.uri) || user.arithUserId == null) return { code: 204 };
    return (await mayRead(user.arithUserId, book.slug, input.ir)) ? { code: 204 } : { code: 401, loginPath: '/subscribe' };
  }

  // A guest. Before 1 Dey, and always for crawlers, the login wall stays.
  if (!active || isBot(input.userAgent)) return { code: 401, loginPath: '/login' };
  // Outside Iran every book is free to read without signing in.
  if (!input.ir) return { code: 204 };
  // In Iran an English book keeps its own flag (not open: sign in), and is never counted.
  if (english) return { code: 401, loginPath: '/login' };
  const d = guestRead(input.cookies[GUEST_COOKIE], book.slug, isBookDocument(input.uri), input.rules.reads, input.rules.plays, now);
  if (!d.allow) return { code: 401, loginPath: '/login' };
  return d.cookie ? { code: 204, setCookie: guestSetCookie(d.cookie, input.hostname) } : { code: 204 };
}

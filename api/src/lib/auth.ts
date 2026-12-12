import { createHash, createHmac, randomBytes, timingSafeEqual } from 'node:crypto';
import type { FastifyReply, FastifyRequest } from 'fastify';
import { pool } from '../db/pool.js';

const SESSION_COOKIE = 'mb_session';
const SESSION_TTL_MS = 30 * 24 * 60 * 60 * 1000; // 30 days

export type SessionUser = {
  id: string;
  email: string | null;
  phone: string | null;
  name: string;
  username: string | null;
  avatarUrl: string | null;
  color: string;
  isAdmin: boolean;
  // the reader's bazaar account (null for authors' email accounts and for
  // readers who have not signed in through bazaar since 2026-12-10)
  arithUserId: number | null;
};

export function newOpaqueToken(): string {
  return randomBytes(32).toString('base64url');
}

export function hashToken(token: string): string {
  return createHash('sha256').update(token).digest('hex');
}

export async function createSession(userId: string, userAgent: string | undefined, reply: FastifyReply) {
  const token = newOpaqueToken();
  const tokenHash = hashToken(token);
  const expiresAt = new Date(Date.now() + SESSION_TTL_MS);

  await pool.query(
    'insert into sessions (user_id, token_hash, user_agent, expires_at) values ($1, $2, $3, $4)',
    [userId, tokenHash, userAgent ?? null, expiresAt],
  );

  reply.setCookie(SESSION_COOKIE, token, {
    httpOnly: true,
    secure: process.env.NODE_ENV === 'production',
    sameSite: 'lax',
    path: '/',
    expires: expiresAt,
  });
}

export async function destroySession(request: FastifyRequest, reply: FastifyReply) {
  const token = request.cookies[SESSION_COOKIE];
  if (token) {
    await pool.query('delete from sessions where token_hash = $1', [hashToken(token)]);
  }
  reply.clearCookie(SESSION_COOKIE, { path: '/' });
}

export async function currentUser(request: FastifyRequest): Promise<SessionUser | null> {
  const token = request.cookies[SESSION_COOKIE];
  if (!token) return null;

  const { rows } = await pool.query(
    `select u.id, u.email, u.phone, u.name, u.username, u.avatar_url, u.color, u.is_admin, u.arith_user_id
       from sessions s
       join users u on u.id = s.user_id
      where s.token_hash = $1 and s.expires_at > now()`,
    [hashToken(token)],
  );
  if (rows.length === 0) return null;
  const row = rows[0];
  return {
    id: row.id,
    email: row.email,
    phone: row.phone,
    name: row.name,
    username: row.username,
    avatarUrl: row.avatar_url,
    color: row.color,
    isAdmin: row.is_admin,
    arithUserId: row.arith_user_id == null ? null : Number(row.arith_user_id),
  };
}

export async function requireUser(request: FastifyRequest, reply: FastifyReply): Promise<SessionUser | null> {
  const user = await currentUser(request);
  if (!user) {
    reply.code(401).send({ error: 'not_authenticated' });
    return null;
  }
  return user;
}

export type BookRole = 'owner' | 'author' | 'editor' | 'reviewer';

// A book's actual membership role, except: a platform admin is always
// 'owner' everywhere (no membership row needed), and anyone with a session
// gets a read-only 'reviewer' on a book whose visibility is 'public' even
// without membership - membership stays reserved for granting edit/review
// access.
export async function roleInBook(userId: string, bookId: string): Promise<BookRole | null> {
  const { rows } = await pool.query(
    `select bm.role as member_role, b.visibility, u.is_admin
       from books b
       join users u on u.id = $1
       left join book_members bm on bm.book_id = b.id and bm.user_id = $1
      where b.id = $2 and b.deleted_at is null`,
    [userId, bookId],
  );
  const row = rows[0];
  if (!row) return null;
  if (row.is_admin) return 'owner';
  if (row.member_role) return row.member_role;
  if (row.visibility === 'public') return 'reviewer';
  return null;
}

const ROLE_RANK: Record<BookRole, number> = { reviewer: 0, editor: 1, author: 2, owner: 3 };

export function roleAtLeast(role: BookRole | null, min: BookRole): boolean {
  if (!role) return false;
  return ROLE_RANK[role] >= ROLE_RANK[min];
}

// ---- SSO handoff from the arith.land gateway (bazaar) ----
// bazaar mints a short-lived HS256 JWT (MbooksSsoGateway, same shape as the
// existing MathBallSsoGateway it already uses for MathBall - another
// separate stack with its own user table) right after its own phone-OTP
// login, so mbooks never has to know about SMS/OTP itself. Verified here
// by hand (base64url(header).base64url(payload).base64url(HMAC-SHA256))
// rather than pulling in a JWT library for one verify call.

export type SsoPayload = {
  // Since 2026-12-10 the reader's key; older tokens may lack it.
  arith_user_id?: number | null;
  // May be null for a Google-only Arithland account.
  phone_number: string | null;
  name: string;
  is_super_admin: boolean;
  exp: number;
  // Since 2026-11-27, for the reader's account row (photo, name and ID).
  username?: string | null;
  avatar_url?: string | null;
};

function ssoSecret(): string {
  const secret = process.env.MBOOKS_SSO_SECRET;
  if (!secret) throw new Error('MBOOKS_SSO_SECRET is not set');
  return secret;
}

function base64urlJson(part: string): any {
  return JSON.parse(Buffer.from(part, 'base64url').toString('utf8'));
}

export function verifySsoToken(token: string): SsoPayload | null {
  const parts = token.split('.');
  if (parts.length !== 3) return null;
  const [headerPart, payloadPart, sigPart] = parts;

  let header: { alg?: string };
  try {
    header = base64urlJson(headerPart);
  } catch {
    return null;
  }
  if (header.alg !== 'HS256') return null;

  const expectedSig = createHmac('sha256', ssoSecret())
    .update(`${headerPart}.${payloadPart}`)
    .digest('base64url');
  const a = Buffer.from(sigPart);
  const b = Buffer.from(expectedSig);
  if (a.length !== b.length || !timingSafeEqual(a, b)) return null;

  let payload: SsoPayload;
  try {
    payload = base64urlJson(payloadPart);
  } catch {
    return null;
  }
  const id = payload.arith_user_id;
  const hasId = typeof id === 'number' && Number.isInteger(id) && id > 0;
  if ((!hasId && !payload.phone_number) || !payload.exp || Date.now() / 1000 > payload.exp) return null;
  if (!hasId) payload.arith_user_id = null;
  return payload;
}

// Finds the reader, creating one on first visit: by arith_user_id first
// (the bazaar account), then by phone (readers from before 2026-12-10, whose
// row then gets the id). The phone is kept up to date when the token has
// one and never cleared; a phone already held by ANOTHER row is not taken
// from it. Trusts the token's is_super_admin claim every time (not just at
// creation), so a promotion/demotion on the bazaar side takes effect on
// that person's next sign-in here without any manual step on mbooks.
export async function findOrCreateSsoUser(payload: SsoPayload): Promise<string> {
  const arithId = payload.arith_user_id ?? null;
  const phone = payload.phone_number || null;
  const client = await pool.connect();
  try {
    await client.query('begin');
    let row: { id: string; phone: string | null; arith_user_id: string | null } | undefined;
    if (arithId !== null) {
      row = (await client.query('select id, phone, arith_user_id from users where arith_user_id = $1 for update', [arithId])).rows[0];
    }
    if (!row && phone) {
      const byPhone = (await client.query('select id, phone, arith_user_id from users where phone = $1 for update', [phone])).rows[0];
      // a phone row that belongs to another bazaar account is not this reader
      if (byPhone && (arithId === null || byPhone.arith_user_id === null || Number(byPhone.arith_user_id) === arithId)) row = byPhone;
    }

    // the phone may be set only when no other row holds it
    let newPhone: string | null = null;
    if (phone && (!row || row.phone !== phone)) {
      const holder = (await client.query('select id from users where phone = $1', [phone])).rows[0];
      if (!holder) newPhone = phone;
    }

    let userId: string;
    if (row) {
      userId = row.id;
      await client.query(
        `update users set name = $1, is_admin = $2, username = $3, avatar_url = coalesce($4, avatar_url),
           arith_user_id = coalesce(arith_user_id, $5), phone = coalesce($6, phone), updated_at = now() where id = $7`,
        [payload.name, payload.is_super_admin, payload.username ?? null, payload.avatar_url ?? null, arithId, newPhone, userId],
      );
    } else {
      const created = await client.query(
        `insert into users (phone, arith_user_id, name, color, is_admin, username, avatar_url) values ($1, $2, $3, $4, $5, $6, $7) returning id`,
        [newPhone, arithId, payload.name, randomColor(), payload.is_super_admin, payload.username ?? null, payload.avatar_url ?? null],
      );
      userId = created.rows[0].id;
    }
    await client.query('commit');
    return userId;
  } catch (err) {
    await client.query('rollback');
    throw err;
  } finally {
    client.release();
  }
}

function randomColor(): string {
  const palette = ['#2563eb', '#16a34a', '#d97706', '#be185d', '#7c3aed', '#0891b2'];
  return palette[Math.floor(Math.random() * palette.length)];
}

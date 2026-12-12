import { readFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import Fastify from 'fastify';
import cookie from '@fastify/cookie';
import cors from '@fastify/cors';
import multipart from '@fastify/multipart';
import compress from '@fastify/compress';

import authRoutes from './routes/auth.js';
import bookRoutes from './routes/books.js';
import adapterRoutes from './routes/adapter.js';
import assetRoutes from './routes/assets.js';
import adminRoutes from './routes/admin.js';
import publishRoutes from './routes/publish.js';
// import donateRoutes from './routes/donate.js';
import { currentUser, roleInBook } from './lib/auth.js';
import { decidePublic, getRules } from './lib/rules.js';
import { pool } from './db/pool.js';
import { FA_FONTS_CSS } from './publish/page.js';

const here = dirname(fileURLToPath(import.meta.url));
const studioDir = process.env.MBOOKS_STUDIO_DIR ?? join(here, '..', '..', 'studio');

const app = Fastify({ logger: true, trustProxy: true });

await app.register(cookie);
await app.register(cors, { origin: false });
await app.register(compress, { global: true, threshold: 512 });
await app.register(multipart, { limits: { fileSize: 50 * 1024 * 1024 } });

await app.register(authRoutes);
await app.register(bookRoutes);
await app.register(adapterRoutes);
await app.register(assetRoutes);
await app.register(adminRoutes);
await app.register(publishRoutes);
// Financial support is switched off until the owner decides (2026-12-12); the
// widget is off in publish/render.ts too. To bring it back, restore this line:
// await app.register(donateRoutes);

app.get('/healthz', async () => ({ ok: true }));

// ---- HTML pages (login / library / the studio itself) ----
const loginHtml = readFileSync(join(studioDir, 'login.html'), 'utf8');
const libraryHtml = readFileSync(join(studioDir, 'library.html'), 'utf8');
const peopleTemplate = readFileSync(join(studioDir, 'people.html'), 'utf8');
const studioTemplate = readFileSync(join(studioDir, 'studio.html'), 'utf8');
const adapterJs = readFileSync(join(studioDir, 'adapter.js'), 'utf8');
const adapterJsGz = gzipSync(adapterJs, { level: 9 });
const STUDIO_ANCHOR = '<script src="/vendor/mathjax-tex-svg.js" async></script>\n<script>';

const HTML = 'text/html; charset=utf-8';

// Two sign-ins (2026-11-27). Readers use their Arithland account: /login
// hands them to the shared bazaar login (the same page as the education
// market and the games), which comes back through /api/auth/sso to the page
// they asked for. Authors and editors keep the email sign-in, now at
// /author/login; nothing sends a reader there.
const SAFE_NEXT = /^\/(?!\/)[A-Za-z0-9_.\/-]*$/;
function bazaarLogin(request: { hostname: string }, next: string): string {
  const tld = /(^|\.)arith\.ir$/.test(request.hostname) ? 'ir' : 'land';
  const params = new URLSearchParams({ game: 'mbooks', next: SAFE_NEXT.test(next) ? next : '/', lang: 'fa' });
  return `https://bazaar.arith.${tld}/game-login?${params.toString()}`;
}
app.get<{ Querystring: { next?: string } }>('/login', async (request, reply) =>
  reply.redirect(bazaarLogin(request, String(request.query.next ?? '/'))),
);
app.get('/author/login', async (_request, reply) => reply.type(HTML).send(loginHtml));

// nginx auth_request target for the published reader pages (static files
// under /var/www/mbooks/<slug>/, see nginx/mbooks.conf in the
// EducationMarket repo). nginx passes the requested path in
// X-Original-URI; 204 lets the static file through, 401 makes nginx send
// the visitor to the login named in X-Login-Path, 403 means signed in but
// not a member. Since 2026-11-27 every book needs a signed-in reader (the
// Arithland account); a private one also needs membership, and its 401
// goes to the authors' sign-in. Paths that are not a book's folder are
// allowed (nginx then serves them or 404s as before).
app.get('/_access', async (request, reply) => {
  const uri = String(request.headers['x-original-uri'] ?? '');
  const slug = decodeURIComponent(uri.split('?')[0].split('/')[1] ?? '');
  if (!slug) return reply.code(204).send();
  const { rows } = await pool.query(
    `select b.id, b.visibility, b.type, bs.data->>'open' as open from books b left join book_settings bs on bs.book_id = b.id
      where b.slug = $1 and b.deleted_at is null`,
    [slug],
  );
  const book = rows[0];
  if (!book) return reply.code(204).send();
  // A public book with book_settings.open = true is free to read without
  // signing in (the English novel, meant for readers outside Iran too).
  if (book.visibility === 'public' && book.open === 'true') return reply.code(204).send();
  const user = await currentUser(request);
  if (book.visibility === 'private') {
    if (!user) {
      reply.header('x-login-path', '/author/login');
      return reply.code(401).send();
    }
    const role = await roleInBook(user.id, book.id);
    return reply.code(role ? 204 : 403).send();
  }
  // From 1 Dey 1405 (access rules, plan section 3): guests in Iran read
  // three books, then sign in; signed-in readers in Iran need the trial or a
  // subscription for Persian books; outside Iran books are free. nginx
  // sets X-Arith-IR from its geo table (a visitor cannot send it). Before
  // the switch this is exactly the old rule: every book needs a sign-in.
  const result = await decidePublic({
    book: { slug, type: String(book.type), open: false },
    user: user ? { arithUserId: user.arithUserId } : null,
    uri,
    ir: request.headers['x-arith-ir'] === '1',
    userAgent: request.headers['user-agent'],
    cookies: request.cookies,
    hostname: request.hostname,
    rules: await getRules(),
  });
  if (result.setCookie) reply.header('x-guest-cookie', result.setCookie);
  if (result.loginPath) reply.header('x-login-path', result.loginPath);
  return reply.code(result.code).send();
});

// There is one library, arith.land/library (owner, 2026-12-10): it lists
// every public book with its cover on Persian and English shelves. A plain
// visit to mbooks (and a reader's return after signing in, next=/) goes
// there on the same family domain; no login is needed to look.
app.get('/', async (request, reply) => {
  const tld = /(^|\.)arith\.ir$/.test(request.hostname) ? 'ir' : 'land';
  return reply.redirect(`https://arith.${tld}/library`);
});

app.get('/library', async (request, reply) => {
  const user = await currentUser(request);
  if (!user) return reply.redirect('/author/login');
  return reply.type(HTML).send(libraryHtml);
});

app.get<{ Params: { bookId: string } }>('/book/:bookId', async (request, reply) => {
  const user = await currentUser(request);
  if (!user) return reply.redirect('/author/login');
  const role = await roleInBook(user.id, request.params.bookId);
  if (!role) return reply.code(404).type(HTML).send('<p>Book not found, or you are not a member of it.</p>');

  // Starts by putting back the exact text STUDIO_ANCHOR matches (the
  // MathJax <script> tag + the next tag's opening) - a plain
  // .replace(STUDIO_ANCHOR, bootstrap) without this silently dropped the
  // MathJax <script src> tag itself (it's inside the matched anchor),
  // leaving window.MathJax as just the inline config object with no
  // typesetPromise ever defined - every formula on every page rendered
  // as raw, un-typeset $...$ text, with no console error anywhere to
  // point at it (confirmed in production 2026-10-21 via a headless
  // Chromium check: window.MathJax existed, window.MathJax.typesetPromise
  // did not, and the vendor script tag was simply missing from the DOM).
  const bootstrap = `${STUDIO_ANCHOR}
    window.__MBOOK_ID__=${JSON.stringify(request.params.bookId)};
    window.__MBOOK_USER__=${JSON.stringify({ id: user.id, name: user.name, color: user.color, role })};
  </script>
  <script src="/adapter.js"></script>
  <script>`;

  if (!studioTemplate.includes(STUDIO_ANCHOR)) {
    app.log.error('studio.html anchor not found; adapter bootstrap was not injected');
    return reply.code(500).send('studio template misconfigured');
  }

  const html = studioTemplate.replace(STUDIO_ANCHOR, bootstrap);
  return reply.type(HTML).send(html);
});

app.get<{ Params: { bookId: string } }>('/book/:bookId/people', async (request, reply) => {
  const user = await currentUser(request);
  if (!user) return reply.redirect('/author/login');
  const role = await roleInBook(user.id, request.params.bookId);
  if (!role) return reply.code(404).type(HTML).send('<p>Book not found, or you are not a member of it.</p>');

  const bootstrap = `<script>window.__MBOOK_ID__=${JSON.stringify(request.params.bookId)};window.__MBOOK_ROLE__=${JSON.stringify(role)};</script>`;
  return reply.type(HTML).send(peopleTemplate.replace('<script>', bootstrap + '\n<script>'));
});

app.get('/adapter.js', async (request, reply) => {
  reply.type('application/javascript; charset=utf-8');
  if (acceptsGzip(request)) {
    reply.header('content-encoding', 'gzip');
    return reply.send(adapterJsGz);
  }
  return reply.send(adapterJs);
});

// Pre-gzipped once at startup: these never change at runtime, and the
// Arvan<->Germany link (an SSH tunnel) is slow enough that shipping the
// ~2MB MathJax bundle uncompressed made it the dominant cost of opening
// the studio. nginx also proxy_caches these paths (see nginx/mbooks.conf
// in the arithland repo), so in practice this tunnel is only hit once.
const vendorFiles = new Map(
  ['marked.min.js', 'purify.min.js', 'mathjax-tex-svg.js'].map((name) => {
    const raw = readFileSync(join(studioDir, 'vendor', name));
    return [name, { raw, gz: gzipSync(raw, { level: 9 }) }] as const;
  }),
);
app.get<{ Params: { name: string } }>('/vendor/:name', async (request, reply) => {
  const file = vendorFiles.get(request.params.name);
  if (!file) return reply.code(404).send();
  reply.header('cache-control', 'public, max-age=31536000, immutable');
  reply.type('application/javascript; charset=utf-8');
  if (acceptsGzip(request)) {
    reply.header('content-encoding', 'gzip');
    return reply.send(file.gz);
  }
  return reply.send(file.raw);
});

function acceptsGzip(request: { headers: Record<string, unknown> }): boolean {
  const h = request.headers['accept-encoding'];
  return typeof h === 'string' && h.includes('gzip');
}

const port = Number(process.env.PORT ?? 3300);
const host = process.env.HOST ?? '0.0.0.0';
app.listen({ port, host }).catch((err) => {
  app.log.error(err);
  process.exit(1);
});

process.on('SIGTERM', async () => {
  await app.close();
  await pool.end();
  process.exit(0);
});

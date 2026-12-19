// A deliberately small markdown-ish subset for block `body`/`text` fields,
// matching the syntax already used in the two imported books (see the
// author guide: this is the format new authors write in too):
//   **bold**, *italic*, $inline math$, $$display math$$,
//   [term]{.gls key=glossary-key}, @label (cross-reference),
//   "a. "/"1. " consecutive lines -> an ordered list, "- " -> unordered.
// Not a general markdown engine - anything outside this list is escaped
// and shown literally rather than silently mis-rendered.

export type NumberingEntry = { kind: string; display: string; anchorId: string };
export type GlossaryEntry = { term: string; def: string; wiki?: string; mathworld?: string };

export type InlineContext = {
  numbering: Map<string, NumberingEntry>;
  glossary: Map<string, GlossaryEntry>;
  unresolvedRefs: Set<string>;
  // Resolves an image picked in the studio («Insert image» puts
  // ![caption](asset:<id>){width=N%} into a text field).
  resolveAsset?: (ref: string) => { url: string } | null;
  // Footnotes of the block being rendered: «⟦fn:k⟧» in its text is the
  // k-th entry (1-based) of `notes`; `fnNext` numbers them across the book.
  notes?: string[];
  lang?: 'en' | 'fa'; // Persian footnote numbers in a Persian book
  fnNext?: { n: number };
  fnSeen?: Array<{ id: string; n: number; text: string }>;
};

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// Takes $$...$$ and $...$ out first, leaving a placeholder (\u0002n\u0002)
// for each, escapes everything else, applies the remaining inline rules to
// the text, then puts the formulas back. Emphasis and a glossary term may
// therefore hold a formula («*if $P$ then $Q$*»); no other rule reaches
// across a placeholder.
export function renderInline(raw: string, ctx: InlineContext): string {
  if (!raw) return '';

  const parts: Array<{ math: 'display' | 'inline' | null; text: string }> = [];
  let i = 0;
  while (i < raw.length) {
    if (raw.startsWith('$$', i)) {
      const end = raw.indexOf('$$', i + 2);
      if (end !== -1) {
        parts.push({ math: 'display', text: raw.slice(i + 2, end) });
        i = end + 2;
        continue;
      }
    }
    if (raw[i] === '$') {
      const end = raw.indexOf('$', i + 1);
      if (end !== -1) {
        parts.push({ math: 'inline', text: raw.slice(i + 1, end) });
        i = end + 1;
        continue;
      }
    }
    const nextDollar = raw.indexOf('$', i + 1);
    const chunkEnd = nextDollar === -1 ? raw.length : nextDollar;
    parts.push({ math: null, text: raw.slice(i, chunkEnd) });
    i = chunkEnd;
  }

  const formulas: string[] = [];
  const masked = parts
    .map((p) => {
      // The TeX source is HTML-escaped (MathJax reads the text content, so
      // \\(r<n\\) still typesets): unescaped, "<n" opened a bogus tag that
      // swallowed the rest of the paragraph.
      if (p.math === null) return p.text;
      formulas.push(
        p.math === 'display'
          ? `<span class="math display">\\[${escapeHtml(p.text)}\\]</span>`
          : `<span class="math inline">\\(${escapeHtml(p.text)}\\)</span>`,
      );
      return `\u0002${formulas.length - 1}\u0002`;
    })
    .join('');
  return renderPlainInline(masked, ctx).replace(/\u0002(\d+)\u0002/g, (_m, n) => formulas[Number(n)]);
}

function renderPlainInline(text: string, ctx: InlineContext): string {
  // `inline code` is pulled out first so nothing inside it (an "@", a "*")
  // is treated as markup, then restored at the end.
  const codeSpans: string[] = [];
  let out = escapeHtml(text).replace(/`([^`\n\u0002]+)`/g, (_m, c: string) => {
    codeSpans.push(`<code>${c}</code>`);
    return `\u0001${codeSpans.length - 1}\u0001`;
  });

  // ![caption](asset:<id>){width=N%} - an image inserted in the studio,
  // drawn as in the studio preview (60% wide unless a width is given).
  // A span, not a <figure>, because it may sit inside a <p>.
  out = out.replace(
    /!\[([^\]\u0002]*)\]\(asset:([A-Za-z0-9_-]+)\)(?:\{width=(\d{1,3})%\})?/g,
    (m, cap: string, id: string, w: string | undefined) => {
      const asset = ctx.resolveAsset?.(id);
      if (!asset) return m;
      const width = w ? Math.min(Number(w), 100) : 60;
      const caption = cap ? `<span class="inl-cap">${cap}</span>` : '';
      return `<span class="inl-fig"><img src="${asset.url}" alt="${cap}" style="width:${width}%" loading="lazy">${caption}</span>`;
    },
  );

  // [term]{.gls key=some-key} - must run before bold/italic, which would
  // otherwise see the brackets as plain text.
  out = out.replace(/\[([^\]]+)\]\{\.gls key=([a-zA-Z0-9-]+)\}/g, (_m, term: string, key: string) => {
    const entry = ctx.glossary.get(key);
    if (!entry) return term;
    const attrs = [
      `data-key="${escapeHtml(key)}"`,
      `data-term="${escapeHtml(entry.term)}"`,
      `data-def="${escapeHtml(entry.def)}"`,
      entry.wiki ? `data-wiki="${escapeHtml(entry.wiki)}"` : '',
      entry.mathworld ? `data-mw="${escapeHtml(entry.mathworld)}"` : '',
    ]
      .filter(Boolean)
      .join(' ');
    return `<span class="gls" ${attrs} tabindex="0">${term}</span>`;
  });

  // @label - a cross-reference to a numbered environment, figure or
  // exercise. Written with a genre prefix (@thm-handshake, @fig-lgv), but
  // the block's own `label` field is stored bare ("handshake"), matching
  // the two already-imported books - so the prefix is stripped before
  // looking the rest up.
  // (?<![\w.]) so an email address like "x@gmail.com" is left alone -
  // a real cross-reference is never preceded by a letter/digit/dot.
  out = out.replace(/(?<![\w.])@([a-zA-Z0-9-]+)/g, (m, refWithPrefix: string) => {
    const bareLabel = refWithPrefix.replace(
      /^(thm|lem|prp|prop|cor|def|rem|exm|prin|prn|ex|fig)-/,
      '',
    );
    // Exact (prefixed) match first: numbering registers "fig-x" and
    // "exm-x" separately, so a figure and an example may share a bare label.
    const entry = ctx.numbering.get(refWithPrefix) ?? ctx.numbering.get(bareLabel);
    if (!entry) {
      ctx.unresolvedRefs.add(refWithPrefix);
      return m;
    }
    return `<a href="#${entry.anchorId}">${entry.display}</a>`;
  });

  // [text](#id) - a link inside the same page (an index or a list of
  // symbols pointing at a ⟦id⟧ anchor); the text may hold one [..] pair.
  out = out.replace(/\[((?:[^\[\]\u0002]|\[[^\]\u0002]*\])+)\]\(#([a-z0-9][a-z0-9-]*)\)/g, (_m, t: string, id: string) =>
    `<a href="#${id}">${t}</a>`);

  // [text](https://...) - an external link (a book written from LaTeX
  // keeps its \\href links).
  out = out.replace(/\[([^\]\u0002]+)\]\(((?:https?:\/\/|mailto:)[^)\s]+)\)/g, (_m, t: string, u: string) =>
    `<a href="${u}" target="_blank" rel="noopener">${t}</a>`);

  // A pair of marks with a formula between them counts only when it hugs its
  // text («*a $x$*», not «2 * $x$ * 3»).
  out = out.replace(/\*\*(?:([^*\u0002]+)|(?=\S)([^*]+)(?<=\S))\*\*/g, (_m, a, b) => `<strong>${a ?? b}</strong>`);
  out = out.replace(
    /(?<![a-zA-Z0-9*])\*(?:([^*\u0002]+)|(?=\S)([^*]+)(?<=\S))\*(?![a-zA-Z0-9*])/g,
    (_m, a, b) => `<em>${a ?? b}</em>`,
  );

  // Stable deep-link anchors of a sentence: ⟦some-id⟧ ... ⟦/⟧ becomes a
  // <span id> that a link like /book/#some-id opens and highlights.
  out = out.replace(/⟦([a-z0-9][a-z0-9-]*)⟧/g, '<span class="sanc" id="$1">').replace(/⟦\/⟧/g, '</span>');
  // a hard line break (verse) written as <br> in the source
  out = out.replace(/&lt;br&gt;/g, '<br>');
  // ⟦fn:k⟧ - the k-th footnote of this block, numbered across the book.
  out = out.replace(/⟦fn:(\d+)⟧/g, (m, k: string) => {
    const text = ctx.notes?.[Number(k) - 1];
    if (text === undefined || !ctx.fnNext || !ctx.fnSeen) return '';
    const n = ++ctx.fnNext.n;
    const id = `fn-${n}`;
    ctx.fnSeen.push({ id, n, text });
    return `<sup class="fnref"><a href="#${id}" id="fnref-${n}">${ctx.lang === 'fa' ? String(n).replace(/\d/g, (d) => '۰۱۲۳۴۵۶۷۸۹'[Number(d)]) : n}</a></sup>`;
  });

  return out.replace(/\u0001(\d+)\u0001/g, (_m, i) => codeSpans[Number(i)]);
}

const SEPARATOR_ROW = /^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?$/;

// Splits a pipe-table row into cells, without breaking on a "|" that is
// inside a $...$/$$...$$ math span (e.g. "$n!/|\mathrm{Aut}(G)|$" has a
// literal pipe in it) - masks math spans with a placeholder first, splits,
// then restores them.
function splitTableRow(line: string): string[] {
  const spans: string[] = [];
  const masked = line.replace(/\$\$[^$]*\$\$|\$[^$]*\$/g, (m) => {
    spans.push(m);
    return `\u0000${spans.length - 1}\u0000`;
  });
  const trimmed = masked.trim().replace(/^\|/, '').replace(/\|$/, '');
  return trimmed
    .split('|')
    .map((cell) => cell.trim().replace(/\u0000(\d+)\u0000/g, (_m, i) => spans[Number(i)]));
}

// Splits a body into block-level pieces: paragraphs, runs of consecutive
// "a. "/"1. " lines (ordered list) or "- " lines (unordered), and pipe
// tables (a header row, a "| --- | --- |" separator, then body rows).
export function renderBody(raw: string, ctx: InlineContext): string {
  if (!raw) return '';
  const lines = raw.replace(/\r\n/g, '\n').split('\n');
  const html: string[] = [];
  let para: string[] = [];
  let list: { type: 'a' | '1' | '-'; items: string[] } | null = null;

  function flushPara() {
    if (para.length) {
      html.push(`<p>${renderInline(para.join(' '), ctx)}</p>`);
      para = [];
    }
  }
  function flushList() {
    if (list) {
      const tag = list.type === '-' ? 'ul' : 'ol';
      const typeAttr = list.type === '-' ? '' : ` type="${list.type}"`;
      html.push(
        `<${tag}${typeAttr}>${list.items.map((it) => `<li><p>${renderInline(it, ctx)}</p></li>`).join('')}</${tag}>`,
      );
      list = null;
    }
  }

  // The line of the list's next item (same kind, next number or letter) if
  // nothing but text follows line `from` before it; -1 otherwise.
  function beforeNextItem(from: number, open: { type: string; items: string[] }): number {
    const n = open.items.length;
    const next = open.type === 'a' ? String.fromCharCode(97 + n) : String(n + 1);
    for (let j = from + 1; j < lines.length && lines[j].trim() !== ''; j++) {
      const m = /^([a-z]|\d+)\.\s/.exec(lines[j].trim());
      if (m) return m[1] === next ? j : -1;
    }
    return -1;
  }

  for (let i = 0; i < lines.length; i++) {
    const trimmed = lines[i].trim();
    if (trimmed === '') {
      flushPara();
      flushList();
      continue;
    }

    // "> " lines: a blockquote (an epigraph, a notice quoted inside a
    // story). Consecutive ">" lines form one quote; a bare ">" separates
    // its paragraphs. The studio preview gets the same from marked.js.
    if (/^>(\s|$)/.test(trimmed)) {
      flushPara();
      flushList();
      const inner: string[] = [];
      let j = i;
      while (j < lines.length && /^>(\s|$)/.test(lines[j].trim())) {
        inner.push(lines[j].trim().replace(/^>\s?/, ''));
        j++;
      }
      html.push(`<blockquote>${renderBody(inner.join('\n'), ctx)}</blockquote>`);
      i = j - 1;
      continue;
    }

    if (trimmed.startsWith('|') && i + 1 < lines.length && SEPARATOR_ROW.test(lines[i + 1].trim())) {
      flushPara();
      flushList();
      const headerCells = splitTableRow(trimmed);
      let j = i + 2;
      const bodyRows: string[][] = [];
      while (j < lines.length && lines[j].trim().startsWith('|')) {
        bodyRows.push(splitTableRow(lines[j].trim()));
        j++;
      }
      html.push(
        // a header row with nothing in it: a table without headings (a word square, a magic square)
        (headerCells.every((c) => c === '')
          ? '<table><tbody>'
          : '<table><thead><tr>' +
            headerCells.map((c) => `<th>${renderInline(c, ctx)}</th>`).join('') +
            '</tr></thead><tbody>') +
          bodyRows.map((row) => `<tr>${row.map((c) => `<td>${renderInline(c, ctx)}</td>`).join('')}</tr>`).join('') +
          '</tbody></table>',
      );
      i = j - 1;
      continue;
    }

    const orderedMatch = /^([a-z]|\d+)\.\s+(.*)$/.exec(trimmed);
    const bulletMatch = /^-\s+(.*)$/.exec(trimmed);
    if (orderedMatch) {
      flushPara();
      const marker = /^[a-z]$/.test(orderedMatch[1]) ? 'a' : '1';
      if (!list || list.type !== marker) {
        flushList();
        list = { type: marker, items: [] };
      }
      list.items.push(orderedMatch[2]);
    } else if (bulletMatch) {
      flushPara();
      if (!list || list.type !== '-') {
        flushList();
        list = { type: '-', items: [] };
      }
      list.items.push(bulletMatch[1]);
    } else {
      // A displayed formula on its own line between two items belongs to the
      // item above it; as a paragraph of its own it ended the list and the
      // next item was numbered 1 again.
      const end = list && list.type !== '-' && trimmed.startsWith('$$') ? beforeNextItem(i, list) : -1;
      if (list && end !== -1) {
        list.items[list.items.length - 1] += ' ' + lines.slice(i, end).map((l) => l.trim()).join(' ');
        i = end - 1;
        continue;
      }
      flushList();
      para.push(trimmed);
    }
  }
  flushPara();
  flushList();
  return html.join('\n');
}

// node --import tsx --test test/inline.test.ts   (no database needed)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { renderBody, renderInline, type InlineContext } from '../src/publish/inline.js';
import { renderBlock } from '../src/publish/blocks.js';
import { renderPage } from '../src/publish/page.js';

const ctx = (): InlineContext => ({
  numbering: new Map(), unresolvedRefs: new Set(), glossary: new Map([['m', { term: 'T', def: 'D' }]]),
});
const M = (t: string) => `<span class="math inline">\\(${t}\\)</span>`;
const inl = (s: string) => renderInline(s, ctx());
const block = (type: string, fields: any, lang: 'en' | 'fa' = 'fa') =>
  renderBlock({ id: 'b1', type, fields }, { ctx: ctx(), lang, resolveAsset: (r) => (r === 'local:p.jpg' ? { url: '/p' } : null) });

test('emphasis runs across a formula', () => {
  assert.equal(inl('*if $P$ then $Q$* x'), `<em>if ${M('P')} then ${M('Q')}</em> x`);
  assert.equal(inl('**a $x$**, *b* and *$y$ c*'), `<strong>a ${M('x')}</strong>, <em>b</em> and <em>${M('y')} c</em>`);
  assert.equal(inl('2 * $x$ * 3 and *a*'), `2 * ${M('x')} * 3 and <em>a</em>`);
  assert.equal(inl('$a^*$ b $c^*$'), `${M('a^*')} b ${M('c^*')}`);
});

test('a glossary term may hold a formula', () => {
  const span = (t: string) => `<span class="gls" data-key="m" data-term="T" data-def="D" tabindex="0">${t}</span>`;
  assert.equal(inl('a [$k$-term]{.gls key=m} b'), `a ${span(`${M('k')}-term`)} b`);
  assert.equal(inl('a [$k$-x]{.gls key=none}'), `a ${M('k')}-x`);
  assert.equal(inl('$[a,b[$ and [c]{.gls key=m}'), `${M('[a,b[')} and ${span('c')}`);
});

test('a displayed formula between two items does not restart the numbering', () => {
  const h = renderBody('1. a\n2. b:\n$$x$$\n3. c', ctx());
  assert.equal(h.match(/<ol/g)?.length, 1);
  assert.equal(h.match(/<li>/g)?.length, 3);
  // after the last item, or before a new list, it stays a paragraph of its own
  assert.match(renderBody('1. a\n$$x$$\ntext', ctx()), /<\/ol>\n<p>/);
  assert.equal(renderBody('1. a\n$$x$$\n1. b', ctx()).match(/<ol/g)?.length, 2);
});

test('example: folded solution inside the box, before the end mark', () => {
  const h = block('example', { body: 'q', sol: 'answer *$x$*' });
  assert.match(h, /<details class="reveal late-math mathjax_ignore"><summary>حل<\/summary>.*<em>.*<\/details>\n<p class="endmark-line">.*♠/s);
  assert.match(block('example', { body: 'q', sol: 's' }, 'en'), /<summary>Solution</);
  assert.doesNotMatch(block('example', { body: 'q', sol: '' }), /details/);
  assert.doesNotMatch(block('theorem', { body: 'q', sol: 's' }), /details/);
});

test('tag «new» in Persian; credit under the portrait of a quotation', () => {
  assert.match(block('exercise', { body: 'q', tags: ['new'] }), />تازه</);
  assert.match(block('quote', { text: 'q', image: 'local:p.jpg', credit: 'X' }), /تصویر: X/);
  assert.doesNotMatch(block('quote', { text: 'q', credit: 'X' }), /credit/);
});

test('credit under the picture of a history note, only with a picture', () => {
  assert.match(block('history', { body: 'h', image: 'local:p.jpg', credit: 'X' }), /<p>h<\/p><p class="credit">تصویر: X</);
  assert.doesNotMatch(block('history', { body: 'h', credit: 'X' }), /credit/);
});

test('link to the other edition only when the setting is there', () => {
  const page = (o?: any) => renderPage({ title: 'T', authors: [], lang: 'fa', direction: 'rtl', otherEdition: o } as any, '', '', '');
  assert.match(page({ url: 'https://mbooks.arith.land/x-en/', title: 'X' }), /hreflang="en"[^>]*href="https:\/\/mbooks\.arith\.land\/x-en\/"[^>]*>English edition: X</);
  assert.doesNotMatch(page(), /other-edition/);
  assert.doesNotMatch(page({ url: 'javascript:x', title: 'X' }), /other-edition/);
});

test('a table whose heading row is empty has no heading row at all', () => {
  const h = renderBody('|  |  |\n| --- | --- |\n| a | b |\n| c | d |', ctx());
  assert.equal(h, '<table><tbody><tr><td>a</td><td>b</td></tr><tr><td>c</td><td>d</td></tr></tbody></table>');
  assert.match(renderBody('|  | 1 |\n| --- | --- |\n| a | b |', ctx()), /<thead><tr><th><\/th><th>1<\/th>/);
});

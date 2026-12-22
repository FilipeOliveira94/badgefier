// html`…` is what keeps saved data (an imported backup can hold anything) from becoming markup.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { esc, html, raw } from '../src/lib/html.ts';

test('html escapes values, in text, attributes and lists', () => {
  const x = `<img src=x onerror="a('b')">&`, e = '&lt;img src=x onerror=&quot;a(&#39;b&#39;)&quot;&gt;&amp;';
  assert.equal(esc(x), e);
  assert.equal(html`<p title="${x}">${x}${[x, 1]}</p>`.s, `<p title="${e}">${e}${e}1</p>`);
});
test('only html and raw go in as markup; false, true, null and undefined print nothing, 0 prints', () => {
  assert.equal(html`${html`<b>${'<'}</b>`}${raw('<i>')}${[html`<u>`, false]}${true}${null}${undefined}${0}`.s, '<b>&lt;</b><i><u>0');
});
test('an object that looks like Html is still escaped', () => {
  const fake = JSON.parse('{"s":"<b>"}');
  assert.equal(html`${fake}`.s, '[object Object]');
});

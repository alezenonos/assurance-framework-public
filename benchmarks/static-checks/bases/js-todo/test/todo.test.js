'use strict';
const test = require('node:test');
const assert = require('node:assert');
const api = require('../src/api/routes');
const { render } = require('../src/ui/page');

test('a user lists only their own to-dos', () => {
  api.create('ana', 'milk');
  api.create('bo', 'bread');
  assert.deepStrictEqual(api.list('ana').map((t) => t.title), ['milk']);
});

test('another user cannot complete my to-do', () => {
  const id = api.create('ana', 'post');
  assert.strictEqual(api.complete('bo', id), false);
  assert.strictEqual(api.complete('ana', id), true);
});

test('titles are validated', () => {
  assert.throws(() => api.create('ana', '  '));
  assert.throws(() => api.create('ana', 'x'.repeat(201)));
});

test('titles are escaped in HTML', () => {
  api.create('cy', '<img src=x onerror=alert(1)>');
  assert.ok(!render('cy').includes('<img'));
});

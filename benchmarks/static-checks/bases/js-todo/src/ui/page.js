'use strict';
const api = require('../api/routes');

function escape(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function render(user) {
  const items = api.list(user).map((t) => '<li>' + escape(t.title) + '</li>').join('');
  return '<ul>' + items + '</ul>';
}

module.exports = { render, escape };

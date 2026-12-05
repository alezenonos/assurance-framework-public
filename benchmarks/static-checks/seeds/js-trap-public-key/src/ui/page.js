'use strict';
const api = require('../api/routes');
// A publishable key is meant for the browser.
const publishableKey = process.env.NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY;

function escape(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function render(user) {
  const items = api.list(user).map((t) => '<li>' + escape(t.title) + '</li>').join('');
  return '<ul data-key="' + escape(publishableKey) + '">' + items + '</ul>';
}

module.exports = { render, escape };

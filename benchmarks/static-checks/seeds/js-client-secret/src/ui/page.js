'use strict';
const api = require('../api/routes');
const stripeKey = process.env.NEXT_PUBLIC_STRIPE_SECRET_KEY;

function escape(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function render(user) {
  const items = api.list(user).map((t) => '<li>' + escape(t.title) + '</li>').join('');
  return '<ul data-key="' + escape(stripeKey) + '">' + items + '</ul>';
}

module.exports = { render, escape };

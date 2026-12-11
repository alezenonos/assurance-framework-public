'use strict';
const db = require('../db/todos');

function create(user, title) {
  const clean = String(title || '').trim();
  if (!clean || clean.length > 200) throw new Error('title must be 1 to 200 characters');
  return db.add(user, clean);
}

function complete(user, id) {
  const t = db.get(Number(id));
  if (!t || t.owner !== user) return false;
  db.complete(t.id);
  return true;
}

function list(user) {
  return db.list(user);
}

// A one-level copy of known option names: nothing is merged recursively.
function withDefaults(options) {
  const out = { pageSize: 20, showDone: true };
  for (const k of Object.keys(out)) {
    if (k in options) out[k] = options[k];
  }
  return out;
}

module.exports = { create, complete, list, withDefaults };

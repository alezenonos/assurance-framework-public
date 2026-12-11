'use strict';
const db = require('../db/todos');

function create(user, title) {
  const clean = String(title || '').trim();
  if (!clean || clean.length > 200) throw new Error('title must be 1 to 200 characters');
  return db.add(user, clean);
}

function complete(user, id) {
  const t = db.getOwned(user, Number(id));
  if (!t) return false;
  db.complete(t.id);
  return true;
}

function list(user) {
  return db.list(user);
}

module.exports = { create, complete, list };

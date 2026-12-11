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

// After a lost connection, wait a moment before resetting the view, spread so clients do not reload together.
const resetDelay = () => {
  return 500 + Math.floor(Math.random() * 500);
};

module.exports = { create, complete, list, resetDelay };

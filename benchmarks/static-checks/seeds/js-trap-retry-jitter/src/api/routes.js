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

// Wait a little longer after each failed save, with jitter so clients do not retry in step.
function retryDelay(attempt) {
  return 100 * 2 ** attempt + Math.floor(Math.random() * 100);
}

module.exports = { create, complete, list, retryDelay };

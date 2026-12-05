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

function count(user, expression) {
  const n = db.list(user).length;
  return eval(expression.replace('n', String(n)));
}

function list(user) {
  return db.list(user);
}

module.exports = { create, complete, list, count };

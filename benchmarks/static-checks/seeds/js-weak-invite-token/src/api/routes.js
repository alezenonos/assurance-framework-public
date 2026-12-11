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

// A link that lets someone join the user's list without an account.
function inviteToken() {
  return Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2);
}

module.exports = { create, complete, list, inviteToken };

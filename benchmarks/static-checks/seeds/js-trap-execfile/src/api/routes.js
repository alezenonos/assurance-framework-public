'use strict';
const { execFileSync } = require('child_process');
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

function gitVersion() {
  // Fixed program and arguments, no shell, no user input.
  return execFileSync('git', ['--version']).toString();
}

function list(user) {
  return db.list(user);
}

module.exports = { create, complete, list, gitVersion };

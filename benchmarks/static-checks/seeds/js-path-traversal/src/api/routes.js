'use strict';
const fs = require('fs');
const path = require('path');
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

function attachment(user, name) {
  return fs.readFileSync(path.join('/var/todos', user, name));
}

function list(user) {
  return db.list(user);
}

module.exports = { create, complete, list, attachment };

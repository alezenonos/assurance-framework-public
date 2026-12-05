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

function merge(target, source) {
  for (const k of Object.keys(source)) {
    if (typeof source[k] === 'object' && source[k]) merge(target[k] = target[k] || {}, source[k]);
    else target[k] = source[k];
  }
  return target;
}

const settings = {};
function saveSettings(user, json) {
  return merge(settings, JSON.parse(json));
}

function list(user) {
  return db.list(user);
}

module.exports = { create, complete, list, saveSettings };

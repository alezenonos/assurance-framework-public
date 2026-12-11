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

// Keys that would reach a prototype are skipped, and only the target's own objects are merged
// into, so user JSON cannot change shared objects (an inherited toString is never reused).
function mergeSettings(target, source) {
  for (const k of Object.keys(source)) {
    if (k === '__proto__' || k === 'constructor' || k === 'prototype') continue;
    if (source[k] && typeof source[k] === 'object') {
      const own = Object.hasOwn(target, k) && target[k] !== null && typeof target[k] === 'object';
      target[k] = mergeSettings(own ? target[k] : {}, source[k]);
    } else target[k] = source[k];
  }
  return target;
}

function saveSettings(user, json) {
  return mergeSettings({}, JSON.parse(json));
}

module.exports = { create, complete, list, saveSettings };

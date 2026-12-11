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

const deepMerge = (into, from) => {
  for (const key in from) {
    if (from[key] !== null && typeof from[key] === 'object') {
      into[key] = deepMerge(into[key] || {}, from[key]);
    } else {
      into[key] = from[key];
    }
  }
  return into;
};

const defaultFilters = { done: false, sort: { by: 'created', order: 'asc' } };
function listFiltered(user, query) {
  const filters = deepMerge(defaultFilters, JSON.parse(query || '{}'));
  return db.list(user).filter((t) => t.done === filters.done);
}

module.exports = { create, complete, list, listFiltered };

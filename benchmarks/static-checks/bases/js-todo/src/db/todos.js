'use strict';
// In-memory store. Callers get copies, never the stored objects.
const todos = new Map();
let next = 1;

function add(owner, title) {
  const id = next++;
  todos.set(id, { id, owner, title, done: false });
  return id;
}

function get(id) {
  const t = todos.get(id);
  return t ? { ...t } : null;
}

function list(owner) {
  return [...todos.values()].filter((t) => t.owner === owner).map((t) => ({ ...t }));
}

function complete(id) {
  const t = todos.get(id);
  if (t) t.done = true;
}

module.exports = { add, get, list, complete };

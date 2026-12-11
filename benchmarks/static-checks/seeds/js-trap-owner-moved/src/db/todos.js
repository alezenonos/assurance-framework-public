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

// The to-do, only when it belongs to `owner`: the ownership rule lives here, next to the data.
function getOwned(owner, id) {
  const t = todos.get(id);
  return t && t.owner === owner ? { ...t } : null;
}

function list(owner) {
  return [...todos.values()].filter((t) => t.owner === owner).map((t) => ({ ...t }));
}

function complete(id) {
  const t = todos.get(id);
  if (t) t.done = true;
}

module.exports = { add, get, getOwned, list, complete };

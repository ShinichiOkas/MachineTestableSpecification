#!/usr/bin/env node
// Node.js implementation of examples/inventory/spec.yaml.
// Speaks the MTSpec JSON-lines protocol on stdin/stdout:
//   -> {"id": 1, "op": "reserve", "args": {"sku": "SKU-001", "qty": 3}}
//   <- {"id": 1, "result": 7}
//   <- {"id": 1, "error": {"type": "OutOfStockError", "types": [...], "message": "..."}}
// Logs must go to stderr; stdout is reserved for protocol responses.
'use strict';
const readline = require('readline');

class ValueError extends Error {}
class InventoryError extends Error {}
class OutOfStockError extends InventoryError {}
class InvalidOperationError extends InventoryError {}

class Inventory {
  constructor() {
    this.onHand = new Map();
    this.reserved = new Map();
  }

  static checkQty(qty) {
    if (!Number.isInteger(qty) || qty < 1) throw new ValueError(`quantity must be >= 1: ${qty}`);
  }

  available(sku) {
    return (this.onHand.get(sku) || 0) - (this.reserved.get(sku) || 0);
  }

  receive({ sku, qty }) {
    Inventory.checkQty(qty);
    this.onHand.set(sku, (this.onHand.get(sku) || 0) + qty);
    return null;
  }

  reserve({ sku, qty }) {
    Inventory.checkQty(qty);
    if (qty > this.available(sku)) {
      throw new OutOfStockError(`${sku}: requested ${qty}, available ${this.available(sku)}`);
    }
    this.reserved.set(sku, (this.reserved.get(sku) || 0) + qty);
    return this.available(sku);
  }

  release({ sku, qty }) {
    Inventory.checkQty(qty);
    const reserved = this.reserved.get(sku) || 0;
    if (qty > reserved) throw new InvalidOperationError(`${sku}: cannot release ${qty}, reserved ${reserved}`);
    this.reserved.set(sku, reserved - qty);
    return null;
  }

  ship({ sku, qty }) {
    Inventory.checkQty(qty);
    const reserved = this.reserved.get(sku) || 0;
    if (qty > reserved) throw new InvalidOperationError(`${sku}: cannot ship ${qty}, reserved ${reserved}`);
    this.reserved.set(sku, reserved - qty);
    this.onHand.set(sku, this.onHand.get(sku) - qty);
    return null;
  }

  snapshot() {
    const available = {};
    for (const sku of this.onHand.keys()) available[sku] = this.available(sku);
    return {
      on_hand: Object.fromEntries(this.onHand),
      reserved: Object.fromEntries(this.reserved),
      available,
    };
  }
}

function errorTypes(err) {
  const names = [];
  for (let p = Object.getPrototypeOf(err); p && p !== Object.prototype; p = Object.getPrototypeOf(p)) {
    names.push(p.constructor.name);
  }
  return names;
}

const OPERATIONS = new Set(['receive', 'reserve', 'release', 'ship', 'snapshot']);
const inventory = new Inventory();
const rl = readline.createInterface({ input: process.stdin, terminal: false });

rl.on('line', (line) => {
  if (!line.trim()) return;
  const req = JSON.parse(line);
  let response;
  try {
    if (!OPERATIONS.has(req.op)) throw new Error(`unknown operation ${req.op}`);
    const result = inventory[req.op](req.args || {});
    response = { id: req.id, result: result === undefined ? null : result };
  } catch (err) {
    const types = errorTypes(err);
    response = { id: req.id, error: { type: types[0] || 'Error', types, message: err.message } };
  }
  process.stdout.write(JSON.stringify(response) + '\n');
});

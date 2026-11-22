// Satu pemeriksaan kecil: node src/sim.test.js
import assert from "node:assert/strict";
import { readdirSync } from "node:fs";
import { AGENTS, CEO_PATH } from "./agents.js";
import { ceoAt, makeSim, pathLength, pathPoint, step } from "./sim.js";

const files = readdirSync(new URL("../../agents/", import.meta.url)).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3)).sort();
assert.deepEqual(AGENTS.map((a) => a.id).sort(), files, "daftar agen harus sama dengan agents/");

assert.deepEqual(pathPoint(CEO_PATH, 0), CEO_PATH[0]);
assert.deepEqual(pathPoint(CEO_PATH, pathLength(CEO_PATH)), CEO_PATH.at(-1));
assert.equal(ceoAt(0).phase, "meja");
assert.equal(ceoAt(4 + pathLength(CEO_PATH) / 100 + 1).phase, "lapor");
assert.equal(ceoAt(0).pos, null);

const s = makeSim(7);
for (let i = 0; i < 600; i++) step(s, 0.1);
const w = Object.values(s.agents).filter((a) => a.work).length;
assert.ok(w > 0 && w < AGENTS.length, "sebagian bekerja, sebagian tidak");
const lv = Object.fromEntries(AGENTS.map((a) => [a.id, a.id === "ceo"]));
step(s, 0.1, lv);
assert.deepEqual(Object.keys(s.agents).filter((id) => s.agents[id].work), ["ceo"], "live menggantikan acak");
console.log("sim test ok");

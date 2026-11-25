// Satu pemeriksaan kecil: node src/sim.test.js
import assert from "node:assert/strict";
import { readdirSync } from "node:fs";
import { AGENTS } from "./agents.js";
import { makeSim, rng, step } from "./sim.js";

const files = readdirSync(new URL("../../agents/", import.meta.url)).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3)).sort();
assert.deepEqual(AGENTS.map((a) => a.id).sort(), files, "daftar agen harus sama dengan agents/");

const r = rng(3);
for (let i = 0; i < 100; i++) assert.ok(r() >= 0 && r() < 1, "rng harus 0 sampai 1");

const s = makeSim(7);
for (let i = 0; i < 600; i++) step(s, 0.1);
const w = Object.values(s.agents).filter((a) => a.work).length;
assert.ok(w > 0 && w < AGENTS.length, "sebagian bekerja, sebagian tidak");

const lv = Object.fromEntries(AGENTS.map((a) => [a.id, a.id === "ceo"]));
step(s, 0.1, lv);
assert.deepEqual(Object.keys(s.agents).filter((id) => s.agents[id].work), ["ceo"], "live menggantikan acak");
console.log("sim test ok");

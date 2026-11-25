// Pemeriksaan proyeksi, tabrakan, dan agen terdekat: node src/iso.test.js
import assert from "node:assert/strict";
import { AGENTS, MAP, ROOMS } from "./agents.js";
import { nearestAgent, point, roomAt, solid } from "./iso.js";

const a = point(0, 0), b = point(1, 0), c = point(0, 1);
assert.equal(b.x - a.x, 32, "setengah lebar tile 32");
assert.equal(b.y - a.y, 16, "setengah tinggi tile 16");
assert.equal(c.x, a.x - 32);
assert.equal(c.y, a.y + 16);

assert.equal(solid(9.5, 15.5), true, "meja copywriter menahan langkah");
assert.equal(solid(9.5, 16.5), false, "lorong di depan meja bebas");
assert.equal(solid(-0.1, 4), true, "luar peta menahan langkah");
assert.equal(solid(MAP.w, 4), true);

assert.equal(roomAt(3, 3).id, "direksi");
assert.equal(roomAt(12, 3).id, "tech");
assert.equal(roomAt(3, 12).id, "ops");
assert.equal(roomAt(21, 16).id, "owner");
assert.equal(roomAt(0, 0), null, "jalan di luar ruangan");

for (const r of ROOMS) {
  assert.ok(r.x + r.w <= MAP.w && r.y + r.h <= MAP.h, `ruang ${r.id} harus di dalam peta`);
}
for (const ag of AGENTS) {
  assert.ok(ag.tile[0] > 1 && ag.tile[0] < MAP.w - 1 && ag.tile[1] > 1 && ag.tile[1] < MAP.h - 1, `${ag.id} di peta`);
  assert.ok(roomAt(ag.tile[0], ag.tile[1]), `${ag.id} harus di dalam ruangan`);
  assert.equal(solid(ag.tile[0] + 0.5, ag.tile[1] + 0.5), true, `${ag.id} duduk di meja yang menahan langkah`);
}

const p = { x: 9.5, y: 16.5 };
assert.equal(nearestAgent(p).id, "copywriter", "agen terdekat dari lorong");
assert.equal(nearestAgent({ x: 1, y: 1 }), null, "tidak ada agen di pojok");
console.log("iso test ok");

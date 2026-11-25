// Renderer isometrik 2:1 dari kode, tanpa aset luar. Semua warna dari palet merek.
import { AGENTS, DESKS, MAP, OWNER_DESK, ROOMS, TILE } from "./agents.js";

export const VIEW = { w: 1100, h: 680 };
export const ZOOM = 1.25;
export const WALL = 56;

const HW = TILE.w / 2, HH = TILE.h / 2;
const ORIGIN_X = MAP.h * HW, ORIGIN_Y = WALL;
const WORLD = { w: (MAP.w + MAP.h) * HW, h: (MAP.w + MAP.h) * HH + WALL };

const C = {
  bg: "#f3ede1", walk: "#f0e8d8", walkAlt: "#ece3d1",
  ink: "#17130f", cream: "#efe6d3", coral: "#e24e2a",
  deskTop: "#d8c3a0", deskL: "#b99a70", deskR: "#a8875f",
  idle: "#6d6558", monitor: "#3a352d", shadow: "rgba(23,19,15,0.16)",
  wall: "#d9cbb1", wallTop: "#c6b596",
};

export function point(x, y) {
  return { x: ORIGIN_X + (x - y) * HW, y: ORIGIN_Y + (x + y) * HH };
}

export function roomAt(x, y) {
  return ROOMS.find((r) => x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h) || null;
}

export function solid(x, y) {
  if (x < 0.35 || y < 0.35 || x > MAP.w - 0.35 || y > MAP.h - 0.35) return true;
  for (const oy of [-0.3, 0, 0.3]) {
    for (const ox of [-0.3, 0, 0.3]) {
      if (DESKS.has(`${Math.floor(x + ox)},${Math.floor(y + oy)}`)) return true;
    }
  }
  return false;
}

export function makePlayer() {
  return { x: 14.5, y: 9.5, moving: false };
}

export const SPEED = 3.4;

export function movePlayer(p, keys, dt) {
  let dx = 0, dy = 0;
  if (keys.has("w") || keys.has("arrowup")) { dx -= 1; dy -= 1; }
  if (keys.has("s") || keys.has("arrowdown")) { dx += 1; dy += 1; }
  if (keys.has("a") || keys.has("arrowleft")) { dx -= 1; dy += 1; }
  if (keys.has("d") || keys.has("arrowright")) { dx += 1; dy -= 1; }
  p.moving = dx !== 0 || dy !== 0;
  if (!p.moving) return;
  const n = Math.hypot(dx, dy);
  dx = (dx / n) * SPEED * dt;
  dy = (dy / n) * SPEED * dt;
  if (!solid(p.x + dx, p.y)) p.x += dx;
  if (!solid(p.x, p.y + dy)) p.y += dy;
}

export function nearestAgent(p, max = 1.8) {
  let best = null, bd = max;
  for (const a of AGENTS) {
    const d = Math.hypot(a.tile[0] + 0.5 - p.x, a.tile[1] + 0.5 - p.y);
    if (d < bd) { bd = d; best = a; }
  }
  return best;
}

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

export function makeCamera(p) {
  const c = point(p.x, p.y);
  return {
    x: clamp(c.x - VIEW.w / ZOOM / 2, 0, WORLD.w - VIEW.w / ZOOM),
    y: clamp(c.y - VIEW.h / ZOOM / 2, 0, WORLD.h - VIEW.h / ZOOM),
  };
}

export function updateCamera(cam, p, dt) {
  const c = point(p.x, p.y);
  const tx = clamp(c.x - VIEW.w / ZOOM / 2, 0, WORLD.w - VIEW.w / ZOOM);
  const ty = clamp(c.y - VIEW.h / ZOOM / 2, 0, WORLD.h - VIEW.h / ZOOM);
  const k = Math.min(1, dt * 9);
  cam.x += (tx - cam.x) * k;
  cam.y += (ty - cam.y) * k;
}

function poly(g, pts, fill) {
  g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
  g.closePath(); g.fillStyle = fill; g.fill();
}

function rect(g, x, y, w, h, fill) { g.fillStyle = fill; g.fillRect(x, y, w, h); }

function rr(g, x, y, w, h, r, fill) {
  g.beginPath();
  g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r);
  g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r);
  g.arcTo(x, y, x + w, y, r); g.closePath(); g.fillStyle = fill; g.fill();
}

function text(g, s, x, y, size, fill, halo = false) {
  g.font = `bold ${size}px 'DejaVu Sans', sans-serif`;
  g.textAlign = "center";
  if (halo) { g.lineWidth = 3; g.strokeStyle = C.cream; g.strokeText(s, x, y); }
  g.fillStyle = fill; g.fillText(s, x, y);
}

function drawFloor(g) {
  for (let y = 0; y < MAP.h; y++) {
    for (let x = 0; x < MAP.w; x++) {
      const r = roomAt(x, y);
      const fill = r ? ((x + y) % 2 ? r.alt : r.floor) : ((x + y) % 2 ? C.walkAlt : C.walk);
      const t = point(x, y), rt = point(x + 1, y), b = point(x + 1, y + 1), l = point(x, y + 1);
      poly(g, [[t.x, t.y], [rt.x, rt.y], [b.x, b.y], [l.x, l.y]], fill);
    }
  }
  for (const r of ROOMS) {
    const p = [point(r.x, r.y), point(r.x + r.w, r.y), point(r.x + r.w, r.y + r.h), point(r.x, r.y + r.h)];
    g.beginPath(); g.moveTo(p[0].x, p[0].y);
    for (let i = 1; i < 4; i++) g.lineTo(p[i].x, p[i].y);
    g.closePath(); g.strokeStyle = "rgba(23,19,15,0.22)"; g.lineWidth = 2; g.stroke();
  }
}

function drawWalls(g) {
  const p0 = point(0, 0), px = point(MAP.w, 0), py = point(0, MAP.h);
  poly(g, [[p0.x, p0.y], [px.x, px.y], [px.x, px.y - WALL], [p0.x, p0.y - WALL]], C.wall);
  poly(g, [[p0.x, p0.y], [py.x, py.y], [py.x, py.y - WALL], [p0.x, p0.y - WALL]], C.wall);
  g.strokeStyle = C.wallTop; g.lineWidth = 4;
  g.beginPath(); g.moveTo(p0.x, p0.y - WALL); g.lineTo(px.x, px.y - WALL); g.stroke();
  g.beginPath(); g.moveTo(p0.x, p0.y - WALL); g.lineTo(py.x, py.y - WALL); g.stroke();
  g.strokeStyle = C.ink; g.lineWidth = 2;
  g.beginPath(); g.moveTo(p0.x, p0.y); g.lineTo(px.x, px.y); g.stroke();
  g.beginPath(); g.moveTo(p0.x, p0.y); g.lineTo(py.x, py.y); g.stroke();

  const mid = { x: (p0.x + px.x) / 2, y: (p0.y + px.y) / 2 };
  g.save(); g.translate(mid.x, mid.y - WALL / 2 + 5); g.rotate(Math.atan2(px.y - p0.y, px.x - p0.x));
  text(g, "HYUNG HOMIES", 0, 0, 15, C.ink); g.restore();
}

function drawRoomLabels(g) {
  g.textAlign = "left";
  g.font = "bold 12px 'DejaVu Sans', sans-serif";
  for (const r of ROOMS) {
    const p = point(r.x + 0.5, r.y + 0.9);
    g.fillStyle = "rgba(23,19,15,0.68)";
    g.fillText(r.title, p.x, p.y);
  }
}

function drawDesk(g, tx, ty, active, time, phase, owner = false) {
  const c = point(tx + 0.5, ty + 0.5);
  poly(g, [[c.x - 28, c.y - 22], [c.x, c.y - 8], [c.x, c.y + 14], [c.x - 28, c.y]], C.deskL);
  poly(g, [[c.x, c.y - 8], [c.x + 28, c.y - 22], [c.x + 28, c.y], [c.x, c.y + 14]], C.deskR);
  poly(g, [[c.x, c.y - 36], [c.x + 28, c.y - 22], [c.x, c.y - 8], [c.x - 28, c.y - 22]],
    owner ? C.coral : C.deskTop);
  if (!owner) {
    rect(g, c.x + 6, c.y - 42, 12, 9, active ? C.coral : C.monitor);
    rect(g, c.x + 10, c.y - 33, 4, 4, C.monitor);
    if (active) {
      g.globalAlpha = 0.55 + 0.45 * Math.abs(Math.sin(time * 3 + phase));
      rect(g, c.x + 8, c.y - 40, 8, 5, C.cream);
      g.globalAlpha = 1;
    }
  }
}

function drawBust(g, tx, ty, lines, active, time, phase) {
  const c = point(tx + 0.5, ty + 0.05);
  const bob = active ? Math.sin(time * 2.4 + phase) * 1.2 : 0;
  rr(g, c.x - 9, c.y - 34 + bob, 18, 12, 3, active ? C.coral : C.idle);
  rect(g, c.x - 5, c.y - 46 + bob, 10, 10, C.cream);
  rect(g, c.x - 5, c.y - 46 + bob, 10, 3, C.ink);
  lines.forEach((s, i) => text(g, s, c.x, c.y - 52 + bob + i * 9, 8.5, C.ink, true));
}

function drawPlayer(g, p, time) {
  const c = point(p.x, p.y);
  const bob = p.moving ? Math.sin(time * 11) * 1.6 : 0;
  g.fillStyle = C.shadow;
  g.beginPath(); g.ellipse(c.x, c.y + 2, 13, 6, 0, 0, Math.PI * 2); g.fill();
  rect(g, c.x - 6, c.y - 12, 5, 12, C.ink);
  rect(g, c.x + 1, c.y - 12, 5, 12, C.ink);
  rr(g, c.x - 8, c.y - 29 + bob, 16, 18, 3, C.coral);
  rect(g, c.x - 5, c.y - 40 + bob, 10, 10, C.cream);
  rect(g, c.x - 5, c.y - 40 + bob, 10, 3, C.ink);
  text(g, "Komisaris", c.x, c.y - 47 + bob, 9, C.ink, true);
}

function drawSelected(g, a) {
  const t = point(a.tile[0], a.tile[1]);
  const rt = point(a.tile[0] + 1, a.tile[1]), b = point(a.tile[0] + 1, a.tile[1] + 1), l = point(a.tile[0], a.tile[1] + 1);
  g.beginPath(); g.moveTo(t.x, t.y); g.lineTo(rt.x, rt.y); g.lineTo(b.x, b.y); g.lineTo(l.x, l.y); g.closePath();
  g.strokeStyle = C.coral; g.lineWidth = 3; g.stroke();
}

let backdrop = null;

function makeBackdrop() {
  const cv = document.createElement("canvas");
  cv.width = Math.ceil(WORLD.w); cv.height = Math.ceil(WORLD.h);
  const g = cv.getContext("2d");
  g.fillStyle = C.bg; g.fillRect(0, 0, cv.width, cv.height);
  drawFloor(g); drawWalls(g); drawRoomLabels(g);
  return cv;
}

export function draw(g, { player, sim, live, selected, time, cam }) {
  if (!backdrop) backdrop = makeBackdrop();
  g.fillStyle = C.bg; g.fillRect(0, 0, VIEW.w, VIEW.h);
  g.save();
  g.scale(ZOOM, ZOOM);
  g.translate(-cam.x, -cam.y);
  g.drawImage(backdrop, 0, 0);

  const sel = selected ? AGENTS.find((a) => a.id === selected) : null;
  if (sel) drawSelected(g, sel);

  const items = [];
  for (const a of AGENTS) {
    const active = live ? !!live[a.id] : !!(sim.agents[a.id] && sim.agents[a.id].work);
    items.push({ d: a.tile[0] + a.tile[1] - 0.2, f: () => drawBust(g, a.tile[0], a.tile[1], a.label, active, time, a.tile[0] * 1.7 + a.tile[1]) });
    items.push({ d: a.tile[0] + a.tile[1] + 0.2, f: () => drawDesk(g, a.tile[0], a.tile[1], active, time, a.tile[0] * 1.7 + a.tile[1]) });
  }
  items.push({ d: OWNER_DESK[0] + OWNER_DESK[1] + 0.2, f: () => drawDesk(g, OWNER_DESK[0], OWNER_DESK[1], false, time, 0, true) });
  items.push({ d: player.x + player.y + 0.1, f: () => drawPlayer(g, player, time) });
  items.sort((a, b) => a.d - b.d).forEach((it) => it.f());
  g.restore();
}

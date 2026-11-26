// Renderer isometrik pixel art, digambar dari kode. Tanpa aset pihak ketiga.
import { AGENTS, DECOR, MAP, OWNER_DESK, ROOMS, SOLID, TILE } from "./agents.js";

export const WALL = 34;
export const DEFAULT_VIEW = { w: 683, h: 360 };
export const SPEED = 3.2;

const HW = TILE.w / 2, HH = TILE.h / 2;
const ORIGIN_X = MAP.h * HW, ORIGIN_Y = WALL;
export const WORLD = { w: (MAP.w + MAP.h) * HW, h: (MAP.w + MAP.h) * HH + WALL };
export const PIXEL_SCALE = 3;

const C = {
  bg: "#2a241f", walk: "#f1e8d7", walkAlt: "#ece2cd",
  ink: "#221c18", cream: "#f2e8d5", coral: "#e24e2a",
  skin: "#e0b48c", hair: "#3b2f2f",
  wood: "#c79a68", woodLit: "#ddb887", woodDark: "#9a7048",
  metal: "#8c8478", screen: "#3d5a52",
  green: "#5c7a52", greenLit: "#7d9a6a",
  sky: "#a9c9d6", wall: "#d9c9ae", wallTop: "#c4b294", base: "#a8896a",
  shadow: "rgba(34,28,24,0.16)",
};

export function point(x, y) {
  return { x: ORIGIN_X + (x - y) * HW, y: ORIGIN_Y + (x + y) * HH };
}

export function roomAt(x, y) {
  return ROOMS.find((r) => x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h) || null;
}

export function solid(x, y) {
  if (x < 0.3 || y < 0.3 || x > MAP.w - 0.3 || y > MAP.h - 0.3) return true;
  for (const oy of [-0.25, 0, 0.25]) {
    for (const ox of [-0.25, 0, 0.25]) {
      if (SOLID.has(`${Math.floor(x + ox)},${Math.floor(y + oy)}`)) return true;
    }
  }
  return false;
}

export function makePlayer() {
  return { x: 15.5, y: 10.5, moving: false };
}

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
const r = (g, x, y, w, h, fill) => { g.fillStyle = fill; g.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };

function poly(g, pts, fill) {
  g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
  g.closePath(); g.fillStyle = fill; g.fill();
}

function text(g, s, x, y, size, fill, halo = false) {
  g.font = `bold ${size}px 'DejaVu Sans', sans-serif`;
  g.textAlign = "center";
  if (halo) { g.lineWidth = 1; g.strokeStyle = C.cream; g.strokeText(s, x, y); }
  g.fillStyle = fill; g.fillText(s, x, y);
}

function shadow(g, x, y, w, h) {
  g.fillStyle = C.shadow;
  g.beginPath(); g.ellipse(x, y, w, h, 0, 0, Math.PI * 2); g.fill();
}

export function makeCamera(p, view = DEFAULT_VIEW) {
  const c = point(p.x, p.y);
  return {
    x: clamp(c.x - view.w / 2, 0, Math.max(0, WORLD.w - view.w)),
    y: clamp(c.y - view.h / 2, 0, Math.max(0, WORLD.h - view.h)),
  };
}

export function updateCamera(cam, p, dt, view = DEFAULT_VIEW) {
  const c = point(p.x, p.y);
  const tx = clamp(c.x - view.w / 2, 0, Math.max(0, WORLD.w - view.w));
  const ty = clamp(c.y - view.h / 2, 0, Math.max(0, WORLD.h - view.h));
  const k = Math.min(1, dt * 9);
  cam.x += (tx - cam.x) * k;
  cam.y += (ty - cam.y) * k;
}

function drawFloor(g) {
  for (let y = 0; y < MAP.h; y++) {
    for (let x = 0; x < MAP.w; x++) {
      const room = roomAt(x, y);
      const fill = room ? ((x + y) % 2 ? room.alt : room.floor) : ((x + y) % 2 ? C.walkAlt : C.walk);
      const t = point(x, y), rt = point(x + 1, y), b = point(x + 1, y + 1), l = point(x, y + 1);
      poly(g, [[t.x, t.y], [rt.x, rt.y], [b.x, b.y], [l.x, l.y]], fill);
    }
  }
  for (const room of ROOMS) {
    const a = point(room.x + 1, room.y + 1), b = point(room.x + room.w - 1, room.y + 1);
    const c = point(room.x + room.w - 1, room.y + room.h - 1), d = point(room.x + 1, room.y + room.h - 1);
    poly(g, [[a.x, a.y], [b.x, b.y], [c.x, c.y], [d.x, d.y]], room.rug);
    g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.lineTo(c.x, c.y); g.lineTo(d.x, d.y); g.closePath();
    g.strokeStyle = "rgba(34,28,24,0.18)"; g.lineWidth = 1; g.stroke();
    poly(g, [[a.x, a.y + 1], [b.x, b.y + 1], [c.x, c.y + 1], [d.x, d.y + 1]], "rgba(34,28,24,0.07)");
    const ia = point(room.x + 2, room.y + 2), ib = point(room.x + room.w - 2, room.y + 2);
    const ic = point(room.x + room.w - 2, room.y + room.h - 2), id = point(room.x + 2, room.y + room.h - 2);
    g.beginPath(); g.moveTo(ia.x, ia.y); g.lineTo(ib.x, ib.y); g.lineTo(ic.x, ic.y); g.lineTo(id.x, id.y); g.closePath();
    g.strokeStyle = "rgba(34,28,24,0.13)"; g.lineWidth = 1; g.stroke();
  }
}

function drawWalls(g) {
  const p0 = point(0, 0), px = point(MAP.w, 0), py = point(0, MAP.h);
  poly(g, [[p0.x, p0.y], [px.x, px.y], [px.x, px.y - WALL], [p0.x, p0.y - WALL]], C.wall);
  poly(g, [[p0.x, p0.y], [py.x, py.y], [py.x, py.y - WALL], [p0.x, p0.y - WALL]], C.wall);
  g.strokeStyle = C.wallTop; g.lineWidth = 2;
  g.beginPath(); g.moveTo(p0.x, p0.y - WALL); g.lineTo(px.x, px.y - WALL); g.stroke();
  g.beginPath(); g.moveTo(p0.x, p0.y - WALL); g.lineTo(py.x, py.y - WALL); g.stroke();
  g.strokeStyle = C.base; g.lineWidth = 3;
  g.beginPath(); g.moveTo(p0.x, p0.y); g.lineTo(px.x, px.y); g.stroke();
  g.beginPath(); g.moveTo(p0.x, p0.y); g.lineTo(py.x, py.y); g.stroke();

  for (const room of ROOMS) {
    const a = point(room.x, room.y), b = point(room.x + room.w, room.y), c = point(room.x, room.y + room.h);
    poly(g, [[a.x, a.y], [b.x, b.y], [b.x, b.y - 20], [a.x, a.y - 20]], C.wall);
    poly(g, [[a.x, a.y], [c.x, c.y], [c.x, c.y - 20], [a.x, a.y - 20]], "#cbb99c");
    g.strokeStyle = C.wallTop; g.lineWidth = 1;
    g.beginPath(); g.moveTo(a.x, a.y - 20); g.lineTo(b.x, b.y - 20); g.stroke();
    g.beginPath(); g.moveTo(a.x, a.y - 20); g.lineTo(c.x, c.y - 20); g.stroke();
    const mid = point(room.x + room.w / 2, room.y);
    g.strokeStyle = "rgba(34,28,24,0.18)";
    g.beginPath(); g.moveTo(mid.x - 7, mid.y - 16); g.lineTo(mid.x + 7, mid.y - 9); g.lineTo(mid.x + 7, mid.y - 4); g.lineTo(mid.x - 7, mid.y - 11); g.closePath(); g.stroke();
    g.strokeStyle = C.base; g.lineWidth = 2;
    g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke();
    g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(c.x, c.y); g.stroke();
  }

  for (let i = 4; i < MAP.w - 4; i += 7) {
    const a = point(i, 0), b = point(i + 3, 0);
    poly(g, [[a.x, a.y - 9], [b.x, b.y - 9], [b.x, b.y - 25], [a.x, a.y - 25]], C.cream);
    poly(g, [[a.x + 1, a.y - 10], [b.x - 1, b.y - 10], [b.x - 1, b.y - 24], [a.x + 1, a.y - 24]], C.sky);
  }
  for (let j = 5; j < MAP.h - 4; j += 8) {
    const a = point(0, j), b = point(0, j + 3);
    poly(g, [[a.x, a.y - 9], [b.x, b.y - 9], [b.x, b.y - 25], [a.x, a.y - 25]], C.cream);
    poly(g, [[a.x + 1, a.y - 10], [b.x - 1, b.y - 10], [b.x - 1, b.y - 24], [a.x + 1, a.y - 24]], C.sky);
  }

  g.strokeStyle = "rgba(34,28,24,0.08)"; g.lineWidth = 1;
  for (let i = 4; i < MAP.w; i += 4) {
    const p = point(i, 0);
    g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(p.x, p.y - WALL); g.stroke();
  }
  for (let j = 4; j < MAP.h; j += 4) {
    const p = point(0, j);
    g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(p.x, p.y - WALL); g.stroke();
  }

  const wc = point(0, 9);
  g.beginPath(); g.arc(wc.x, wc.y - 20, 4, 0, Math.PI * 2);
  g.fillStyle = C.cream; g.fill(); g.strokeStyle = C.ink; g.lineWidth = 1; g.stroke();
  g.beginPath(); g.moveTo(wc.x, wc.y - 20); g.lineTo(wc.x + 2, wc.y - 22); g.stroke();
  g.beginPath(); g.moveTo(wc.x, wc.y - 20); g.lineTo(wc.x, wc.y - 17); g.stroke();

  const mid = { x: (p0.x + px.x) / 2, y: (p0.y + px.y) / 2 };
  g.save();
  g.translate(Math.round(mid.x), Math.round(mid.y - 17));
  g.rotate(Math.atan2(px.y - p0.y, px.x - p0.x));
  r(g, -45, -8, 90, 16, C.ink);
  g.font = "bold 8px 'DejaVu Sans', sans-serif";
  g.textAlign = "center"; g.fillStyle = C.cream;
  g.fillText("HYUNG HOMIES", 0, 3);
  g.restore();
}

function desk(g, tx, ty, active, time, phase, owner = false) {
  const c = point(tx + 0.5, ty + 0.5);
  shadow(g, c.x, c.y + 2, 15, 3);
  r(g, c.x - 10, c.y - 2, 2, 6, C.woodDark);
  r(g, c.x + 8, c.y - 2, 2, 6, C.woodDark);
  poly(g, [[c.x - 15, c.y - 10], [c.x, c.y - 2], [c.x, c.y + 8], [c.x - 15, c.y]], C.woodDark);
  poly(g, [[c.x, c.y - 2], [c.x + 15, c.y - 10], [c.x + 15, c.y], [c.x, c.y + 8]], C.wood);
  poly(g, [[c.x, c.y - 18], [c.x + 15, c.y - 10], [c.x, c.y - 2], [c.x - 15, c.y - 10]], owner ? C.coral : C.woodLit);
  if (owner) return;
  g.strokeStyle = "rgba(34,28,24,0.24)"; g.lineWidth = 1;
  g.beginPath(); g.moveTo(c.x, c.y - 18); g.lineTo(c.x + 15, c.y - 10); g.lineTo(c.x, c.y - 2); g.lineTo(c.x - 15, c.y - 10); g.closePath(); g.stroke();
  g.strokeStyle = "rgba(34,28,24,0.16)";
  g.beginPath(); g.moveTo(c.x - 11, c.y - 11); g.lineTo(c.x - 3, c.y - 15); g.stroke();
  g.beginPath(); g.moveTo(c.x - 7, c.y - 8); g.lineTo(c.x + 1, c.y - 12); g.stroke();

  r(g, c.x + 4, c.y - 25, 10, 8, C.ink);
  r(g, c.x + 5, c.y - 24, 8, 6, active ? C.coral : C.screen);
  r(g, c.x + 7, c.y - 17, 4, 2, C.ink);
  if (active) {
    g.globalAlpha = 0.5 + 0.5 * Math.abs(Math.sin(time * 3 + phase));
    r(g, c.x + 6, c.y - 23, 6, 4, C.cream);
    g.globalAlpha = 1;
  }
  r(g, c.x - 12, c.y - 16, 9, 2, C.ink);
  r(g, c.x + 1, c.y - 17, 2, 2, C.cream);
  r(g, c.x - 13, c.y - 13, 4, 3, C.cream);
}

function panel(g, tx, ty, room) {
  const a = point(tx, ty), b = point(tx + 1, ty);
  const h = 11;
  poly(g, [[a.x, a.y], [b.x, b.y], [b.x, b.y - h], [a.x, a.y - h]], room && room.id === "tech" ? "#b8c1b1" : "#cbbda6");
  g.strokeStyle = C.cream; g.lineWidth = 1;
  g.beginPath(); g.moveTo(a.x, a.y - h); g.lineTo(b.x, b.y - h); g.stroke();
  g.strokeStyle = "rgba(34,28,24,0.12)";
  g.beginPath(); g.moveTo(a.x, a.y - 4); g.lineTo(b.x, b.y - 4); g.stroke();
}

function bust(g, tx, ty, lines, active, time, phase, labelAlpha = 1) {
  const c = point(tx + 0.5, ty + 0.12);
  const bob = active ? Math.sin(time * 2.5 + phase) * 0.8 : 0;
  const hair = [C.hair, "#6b4a2f", "#2f2a26", "#8a6a4a"][(tx + ty) % 4];
  r(g, c.x - 7, c.y - 24, 14, 5, C.woodDark);
  r(g, c.x - 7, c.y - 24, 14, 1, C.woodLit);
  r(g, c.x - 7, c.y - 22 + bob, 14, 8, active ? C.coral : ["#7d7466", "#6f7f74", "#8a7a63", "#6d6a74"][(tx * 3 + ty) % 4]);
  r(g, c.x - 4, c.y - 31 + bob, 8, 9, C.skin);
  r(g, c.x - 4, c.y - 31 + bob, 8, 3, hair);
  r(g, c.x - 2, c.y - 27 + bob, 1, 1, C.ink);
  r(g, c.x + 1, c.y - 27 + bob, 1, 1, C.ink);
  g.globalAlpha = labelAlpha;
  lines.forEach((s, i) => text(g, s, c.x, c.y - 36 + bob + i * 6, 5, C.ink, true));
  g.globalAlpha = 1;
}

function player(g, p, time) {
  const c = point(p.x, p.y);
  const step = p.moving ? Math.sin(time * 12) : 0;
  shadow(g, c.x, c.y + 1, 10, 3);
  g.strokeStyle = C.coral; g.lineWidth = 1;
  g.beginPath(); g.ellipse(c.x, c.y + 1, 7, 3, 0, 0, Math.PI * 2); g.stroke();
  r(g, c.x - 4, c.y - 5, 2, 5 + step, C.ink);
  r(g, c.x + 2, c.y - 5, 2, 5 - step, C.ink);
  r(g, c.x - 5, c.y - 13, 10, 8, C.coral);
  r(g, c.x - 3, c.y - 19, 6, 6, C.skin);
  r(g, c.x - 3, c.y - 19, 6, 2, C.hair);
  text(g, "Komisaris", c.x, c.y - 24, 5, C.ink, true);
}

function decor(g, d, time) {
  const c = point(d.tile[0] + 0.5, d.tile[1] + 0.5);
  shadow(g, c.x, c.y + 1, 9, 3);
  if (d.kind === "plant") {
    r(g, c.x - 3, c.y - 6, 6, 5, C.woodDark);
    r(g, c.x - 3, c.y - 6, 6, 1, C.woodLit);
    r(g, c.x - 1, c.y - 12, 2, 6, C.green);
    r(g, c.x - 5, c.y - 15, 4, 5, C.green);
    r(g, c.x + 1, c.y - 16, 4, 6, C.greenLit);
    r(g, c.x - 4, c.y - 18, 4, 3, C.greenLit);
  } else if (d.kind === "shelf") {
    r(g, c.x - 6, c.y - 18, 12, 17, C.woodDark);
    r(g, c.x - 5, c.y - 17, 10, 15, C.wood);
    for (let i = 0; i < 3; i++) {
      r(g, c.x - 4, c.y - 15 + i * 5, 8, 1, C.ink);
      r(g, c.x - 4, c.y - 14 + i * 5, 2, 3, [C.coral, C.cream, C.green][i]);
      r(g, c.x - 1, c.y - 14 + i * 5, 2, 3, [C.cream, C.coral, C.cream][i]);
    }
  } else if (d.kind === "server") {
    r(g, c.x - 5, c.y - 19, 10, 18, C.ink);
    r(g, c.x - 4, c.y - 18, 8, 16, "#3a3631");
    for (let i = 0; i < 4; i++) {
      const on = Math.sin(time * 3 + i) > 0;
      r(g, c.x - 2, c.y - 16 + i * 4, 1, 1, on ? C.coral : C.green);
      r(g, c.x, c.y - 16 + i * 4, 3, 1, "#5a544b");
    }
  } else if (d.kind === "cooler") {
    r(g, c.x - 4, c.y - 10, 8, 9, C.cream);
    g.strokeStyle = C.ink; g.lineWidth = 1; g.strokeRect(Math.round(c.x - 4) + 0.5, Math.round(c.y - 10) + 0.5, 7, 8);
    r(g, c.x - 3, c.y - 16, 6, 6, C.sky);
    r(g, c.x - 1, c.y - 8, 2, 2, C.ink);
  } else if (d.kind === "coffee") {
    r(g, c.x - 7, c.y - 12, 14, 10, C.woodDark);
    r(g, c.x - 7, c.y - 12, 14, 2, C.woodLit);
    r(g, c.x - 3, c.y - 18, 6, 7, C.ink);
    r(g, c.x - 1, c.y - 16, 2, 2, C.coral);
    r(g, c.x + 4, c.y - 14, 2, 2, C.cream);
  } else if (d.kind === "printer") {
    r(g, c.x - 6, c.y - 10, 12, 8, C.metal);
    r(g, c.x - 6, c.y - 10, 12, 2, C.cream);
    r(g, c.x - 4, c.y - 13, 8, 3, C.cream);
    r(g, c.x - 1, c.y - 15, 2, 2, C.ink);
  } else if (d.kind === "whiteboard") {
    r(g, c.x - 7, c.y - 18, 14, 14, C.ink);
    r(g, c.x - 6, c.y - 17, 12, 12, C.cream);
    r(g, c.x - 4, c.y - 14, 8, 1, C.coral);
    r(g, c.x - 4, c.y - 11, 6, 1, C.metal);
    r(g, c.x - 4, c.y - 8, 7, 1, C.metal);
  } else if (d.kind === "table") {
    r(g, c.x - 7, c.y - 8, 14, 6, C.woodDark);
    r(g, c.x - 8, c.y - 12, 16, 5, C.woodLit);
    r(g, c.x - 6, c.y - 7, 2, 5, C.woodDark);
    r(g, c.x + 4, c.y - 7, 2, 5, C.woodDark);
    r(g, c.x - 1, c.y - 14, 2, 2, C.cream);
  } else if (d.kind === "chair") {
    r(g, c.x - 6, c.y - 8, 12, 7, C.woodDark);
    r(g, c.x - 6, c.y - 13, 12, 5, C.cream);
    r(g, c.x - 5, c.y - 7, 4, 4, C.coral);
    r(g, c.x + 1, c.y - 7, 4, 4, C.coral);
  }
}

function selectedRing(g, a) {
  const t = point(a.tile[0], a.tile[1]), rt = point(a.tile[0] + 1, a.tile[1]);
  const b = point(a.tile[0] + 1, a.tile[1] + 1), l = point(a.tile[0], a.tile[1] + 1);
  g.beginPath(); g.moveTo(t.x, t.y); g.lineTo(rt.x, rt.y); g.lineTo(b.x, b.y); g.lineTo(l.x, l.y); g.closePath();
  g.strokeStyle = C.coral; g.lineWidth = 2; g.stroke();
}

let backdrop = null;

function makeBackdrop() {
  const cv = document.createElement("canvas");
  cv.width = Math.ceil(WORLD.w); cv.height = Math.ceil(WORLD.h);
  const g = cv.getContext("2d");
  g.fillStyle = C.bg; g.fillRect(0, 0, cv.width, cv.height);
  drawFloor(g); drawWalls(g);
  return cv;
}

export function draw(g, { player: p, sim, live, selected, time, cam, view = DEFAULT_VIEW }) {
  if (!backdrop) backdrop = makeBackdrop();
  g.fillStyle = C.bg; g.fillRect(0, 0, view.w, view.h);
  const ox = Math.max(0, (view.w - WORLD.w) / 2), oy = Math.max(0, (view.h - WORLD.h) / 2);
  g.save();
  g.translate(Math.round(ox - cam.x), Math.round(oy - cam.y));
  g.drawImage(backdrop, 0, 0);
  g.strokeStyle = C.cream; g.lineWidth = 2;
  g.strokeRect(1, 1, WORLD.w - 2, WORLD.h - 2);

  const sel = selected ? AGENTS.find((a) => a.id === selected) : null;
  if (sel) selectedRing(g, sel);

  const items = [];
  for (const a of AGENTS) {
    const active = live ? !!live[a.id] : !!(sim.agents[a.id] && sim.agents[a.id].work);
    const phase = a.tile[0] * 1.7 + a.tile[1];
    const dist = Math.hypot(a.tile[0] - p.x, a.tile[1] - p.y);
    const alpha = dist < 7 ? 1 : 0.8;
    items.push({ d: a.tile[0] + a.tile[1] - 0.35, f: () => panel(g, a.tile[0], a.tile[1], roomAt(a.tile[0], a.tile[1])) });
    items.push({ d: a.tile[0] + a.tile[1] - 0.2, f: () => bust(g, a.tile[0], a.tile[1], a.label, active, time, phase, alpha) });
    items.push({ d: a.tile[0] + a.tile[1] + 0.2, f: () => desk(g, a.tile[0], a.tile[1], active, time, phase) });
  }
  items.push({ d: OWNER_DESK[0] + OWNER_DESK[1] + 0.2, f: () => desk(g, OWNER_DESK[0], OWNER_DESK[1], false, time, 0, true) });
  for (const d of DECOR) items.push({ d: d.tile[0] + d.tile[1] + 0.25, f: () => decor(g, d, time) });
  items.push({ d: p.x + p.y + 0.15, f: () => player(g, p, time) });
  items.sort((a, b) => a.d - b.d).forEach((it) => it.f());
  for (const room of ROOMS) {
    const p = point(room.x + room.w / 2, room.y + 0.6);
    g.font = "bold 5.5px 'DejaVu Sans', sans-serif";
    const w = g.measureText(room.title).width + 5;
    r(g, p.x - w / 2, p.y - 7, w, 9, C.cream);
    g.strokeStyle = C.ink; g.lineWidth = 1;
    g.strokeRect(Math.round(p.x - w / 2) + 0.5, Math.round(p.y - 7) + 0.5, Math.round(w) - 1, 8);
    g.fillStyle = C.ink; g.textAlign = "center"; g.fillText(room.title, p.x, p.y - 1);
  }
  g.restore();
}

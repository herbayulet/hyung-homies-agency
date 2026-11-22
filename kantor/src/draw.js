// Gambar kantor di kanvas 1000x660 dengan kotak piksel. Warna sama dengan docs/office.svg.
import { AGENTS, BOSS, ROOMS } from "./agents.js";
import { step } from "./sim.js";

const C = { ink: "#26232e", sand: "#f3ede1", zone: "#e8dfcd", desk: "#c9bb9f", teal: "#2f6f73", pink: "#e8457f", skin: "#e0b48c", hair: "#3b2f2f" };
export const W = 1000, H = 660;

const rect = (g, x, y, w, h, fill) => { g.fillStyle = fill; g.fillRect(x, y, w, h); };
const frame = (g, x, y, w, h, fill, lw = 2) => { rect(g, x, y, w, h, C.ink); rect(g, x + lw, y + lw, w - 2 * lw, h - 2 * lw, fill); };

function person(g, body) {
  rect(g, -7, 0, 14, 12, C.skin); rect(g, -7, 0, 14, 4, C.hair); rect(g, -11, 12, 22, 12, body);
}

function bubble(g, x, y, text) {
  g.font = "12px sans-serif";
  const w = g.measureText(text).width + 14;
  frame(g, x - w / 2, y - 16, w, 20, "#fff");
  g.fillStyle = C.ink; g.textAlign = "center"; g.fillText(text, x, y - 2);
}

function desk(g, a, work, t, phase) {
  const p = a.accent ? C.pink : C.teal;
  g.save(); g.translate(a.x, a.y); g.scale(a.scale || 1, a.scale || 1);
  frame(g, -36, 0, 72, 28, C.desk);
  rect(g, -14, 5, 28, 14, C.ink);
  g.globalAlpha = work ? 0.55 + 0.45 * Math.abs(Math.sin(t * 3 + phase)) : 1;
  if (work) rect(g, -11, 8, 22, 8, p);
  g.globalAlpha = 1;
  g.save(); g.translate(0, 31); person(g, p); g.restore();
  if (work) {
    frame(g, 30, -8, 24, 12, C.sand, 1);
    for (let i = 0; i < 3; i++) {
      g.globalAlpha = 0.2 + 0.8 * (Math.sin(t * 7 + phase + i * 1.1) > 0 ? 1 : 0);
      rect(g, 34 + 6 * i, -3, 3, 3, C.ink);
    }
    g.globalAlpha = 1;
  }
  g.fillStyle = C.ink; g.font = "13px sans-serif"; g.textAlign = "center";
  a.label.forEach((ln, i) => g.fillText(ln, 0, 72 + 14 * i));
  g.restore();
}

export function render(g, sim, ceo) {
  rect(g, 0, 0, W, H, C.sand);
  for (const r of ROOMS) {
    frame(g, r.x, r.y, r.w, r.h, C.zone);
    g.fillStyle = C.ink; g.font = "bold 16px sans-serif"; g.textAlign = "left"; g.fillText(r.title, r.x + 14, r.y + 24);
  }
  AGENTS.forEach((a, i) => {
    const s = sim.agents[a.id];
    const away = a.id === "ceo" && ceo.phase !== "meja";
    desk(g, a, s.work && !away, sim.t, i * 1.7);
  });
  desk(g, { ...BOSS, label: [], accent: false }, false, sim.t, 0);
  g.fillStyle = C.ink; g.textAlign = "center";
  g.font = "bold 14px sans-serif"; g.fillText("Komisaris", BOSS.x, 486);
  g.font = "12px sans-serif"; g.fillText(BOSS.name, BOSS.x, 505); g.fillText("Setuju atau tolak", BOSS.x, 527); g.fillText("setiap posting", BOSS.x, 543);
  if (ceo.pos) {
    g.save(); g.translate(ceo.pos[0], ceo.pos[1] - 30);
    person(g, C.pink); rect(g, -11, 24, 8, 8, C.ink); rect(g, 3, 24, 8, 8, C.ink);
    g.restore();
    if (ceo.phase === "lapor") { bubble(g, ceo.pos[0], ceo.pos[1] - 64, "Laporan siap"); bubble(g, 915, 346, "oke"); }
  }
}

export function setup(canvas) {
  const dpr = window.devicePixelRatio || 1;
  canvas.width = W * dpr; canvas.height = H * dpr;
  const g = canvas.getContext("2d");
  g.scale(dpr, dpr); g.imageSmoothingEnabled = false;
  return g;
}

// Tahap 1: simulasi acak. Tahap 2: status kerja nyata lewat step(sim, dt, live). Gerak CEO tetap simulasi. Murni, tanpa DOM.
import { AGENTS, CEO_PATH } from "./agents.js";

export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function pathLength(pts) {
  return pts.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]), 0);
}

export function pathPoint(pts, d) {
  for (let i = 1; i < pts.length; i++) {
    const seg = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    if (d <= seg) {
      const k = seg ? d / seg : 0;
      return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k];
    }
    d -= seg;
  }
  return pts[pts.length - 1];
}

const SPEED = 100; // px per detik
const WAIT = 4, HOLD = 3;

// Posisi CEO pada waktu t: diam di meja, jalan, tahan di komisaris, kembali.
export function ceoAt(t, pts = CEO_PATH) {
  const walk = pathLength(pts) / SPEED;
  const u = t % (WAIT + walk + HOLD + walk);
  if (u < WAIT) return { pos: null, phase: "meja" };
  if (u < WAIT + walk) return { pos: pathPoint(pts, (u - WAIT) * SPEED), phase: "jalan" };
  if (u < WAIT + walk + HOLD) return { pos: pts[pts.length - 1], phase: "lapor" };
  return { pos: pathPoint(pts, pathLength(pts) - (u - WAIT - walk - HOLD) * SPEED), phase: "kembali" };
}

export function makeSim(seed = 1) {
  const r = rng(seed);
  const agents = Object.fromEntries(AGENTS.map((a) => [a.id, { work: r() < 0.6, until: 2 + r() * 6 }]));
  return { t: 0, r, agents };
}

// live = {agentId: bool} dari /status.json. Kalau ada, status kerja nyata menggantikan acak.
export function step(sim, dt, live = null) {
  sim.t += dt;
  if (live) {
    for (const [id, s] of Object.entries(sim.agents)) s.work = !!live[id];
    return;
  }
  for (const s of Object.values(sim.agents)) {
    if (sim.t >= s.until) {
      s.work = !s.work;
      s.until = sim.t + (s.work ? 4 + sim.r() * 8 : 2 + sim.r() * 4);
    }
  }
}

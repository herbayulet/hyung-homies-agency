// Tahap 1: simulasi acak. Tahap 2: status kerja nyata lewat step(sim, dt, live). Murni, tanpa DOM.
import { AGENTS } from "./agents.js";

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

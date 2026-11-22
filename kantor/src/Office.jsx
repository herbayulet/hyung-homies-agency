import { useEffect, useRef } from "react";
import { setup, render, W, H } from "./draw.js";
import { ceoAt, makeSim, step } from "./sim.js";

export default function Office({ onMode }) {
  const ref = useRef(null);
  useEffect(() => {
    const g = setup(ref.current);
    const sim = makeSim(Date.now() % 1000);
    sim.t = Number(new URLSearchParams(location.search).get("t")) || 0; // ?t=12 untuk menguji adegan tertentu
    let last = performance.now(), raf, live = null, stopped = false;
    const poll = async () => {
      try {
        const r = await fetch("/status.json", { cache: "no-store" });
        live = r.ok ? await r.json() : null;
      } catch { live = null; } // tanpa server: kembali ke simulasi
      onMode(live ? "nyata" : "simulasi");
      if (!stopped) timer = setTimeout(poll, 2000);
    };
    let timer;
    poll();
    const tick = (now) => {
      step(sim, Math.min((now - last) / 1000, 0.1), live);
      last = now;
      render(g, sim, ceoAt(sim.t));
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => { stopped = true; clearTimeout(timer); cancelAnimationFrame(raf); };
  }, [onMode]);
  return (
    <canvas ref={ref} role="img" aria-label="Kantor virtual: 21 agen di tiga ruang, pemilik di sisi kanan"
      style={{ width: "100%", maxWidth: W, aspectRatio: `${W} / ${H}`, imageRendering: "pixelated" }} />
  );
}

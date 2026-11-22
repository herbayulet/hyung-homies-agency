import { useEffect, useRef } from "react";
import { setup, render, W, H } from "./draw.js";
import { ceoAt, makeSim, step } from "./sim.js";

export default function Office({ onMode }) {
  const ref = useRef(null);
  const modeRef = useRef(onMode);
  modeRef.current = onMode;
  useEffect(() => {
    const g = setup(ref.current);
    const sim = makeSim(Date.now() % 1000);
    sim.t = Number(new URLSearchParams(location.search).get("t")) || 0; // ?t=12 untuk menguji adegan tertentu
    let last = performance.now(), raf, live = null, stopped = false;
    let fails = 0;
    const poll = async () => {
      try {
        const r = await fetch("/status.json", { cache: "no-store", signal: AbortSignal.timeout(1500) });
        if (!r.ok) throw new Error(r.status);
        live = await r.json();
        fails = 0;
      } catch {
        if (++fails >= 2) live = null; // satu gagal tidak mengacak tampilan, dua berturut-turut kembali ke simulasi
      }
      modeRef.current(live ? "nyata" : "simulasi");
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
  }, []);
  return (
    <canvas ref={ref} role="img" aria-label="Kantor virtual: 21 agen di tiga ruang, pemilik di sisi kanan"
      style={{ width: "100%", maxWidth: W, aspectRatio: `${W} / ${H}`, imageRendering: "pixelated" }} />
  );
}

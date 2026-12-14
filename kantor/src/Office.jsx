import { useEffect, useRef, useState } from "react";
import { AGENTS, ROOMS } from "./agents.js";
import { WORLD, draw, makeCamera, makePlayer, movePlayer, nearestAgent, updateCamera } from "./iso.js";
import { makeSim, step } from "./sim.js";
import Studio from "./Studio.jsx";

const MOVE = new Set(["w", "a", "s", "d", "arrowup", "arrowdown", "arrowleft", "arrowright"]);
const panel = { position: "absolute", background: "#f2e8d5", color: "#221c18", border: "2px solid #221c18", borderRadius: 3 };

export default function Office() {
  const wrap = useRef(null), ref = useRef(null);
  const [live, setLive] = useState(null);
  const [near, setNear] = useState(null);
  const [selected, setSelected] = useState(null);
  const [studioOpen, setStudioOpen] = useState(false);
  const studioButton = useRef(null);
  const liveRef = useRef(null), nearRef = useRef(null), selRef = useRef(null);
  liveRef.current = live; selRef.current = selected;
  const closeStudio = () => {
    setStudioOpen(false);
    requestAnimationFrame(() => studioButton.current?.focus());
  };

  useEffect(() => {
    const canvas = ref.current, parent = wrap.current;
    const g = canvas.getContext("2d");
    const view = { w: 683, h: 360 };
    const player = makePlayer();
    const cam = makeCamera(player, view);
    const sim = makeSim(Date.now() % 1000);
    const keys = new Set();
    let raf, timer, last = performance.now(), stopped = false, fails = 0;

    const resize = () => {
      const cw = parent.clientWidth, ch = parent.clientHeight;
      const scale = Math.max(2, Math.min(cw / WORLD.w, ch / WORLD.h));
      const w = Math.max(320, Math.round(cw / scale));
      const h = Math.max(180, Math.round(ch / scale));
      canvas.width = w; canvas.height = h;
      view.w = w; view.h = h;
      const t = makeCamera(player, view);
      cam.x = t.x; cam.y = t.y;
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(parent);

    const onKey = (e) => {
      const k = e.key.toLowerCase();
      if (MOVE.has(k)) { keys.add(k); e.preventDefault(); return; }
      if (k === "e") {
        const a = nearestAgent(player);
        setSelected(a ? (selRef.current === a.id ? null : a.id) : null);
      }
       if (k === "escape") { setSelected(null); closeStudio(); }
    };
    const onUp = (e) => keys.delete(e.key.toLowerCase());
    window.addEventListener("keydown", onKey);
    window.addEventListener("keyup", onUp);

    const poll = async () => {
      try {
        const res = await fetch("/status.json", { cache: "no-store", signal: AbortSignal.timeout(1500) });
        if (!res.ok) throw new Error(res.status);
        const data = await res.json();
        setLive(data); liveRef.current = data; fails = 0;
      } catch {
        if (++fails >= 2) { setLive(null); liveRef.current = null; }
      }
      if (!stopped) timer = setTimeout(poll, 2000);
    };
    poll();

    const tick = (now) => {
      const dt = Math.min((now - last) / 1000, 0.05);
      last = now;
      movePlayer(player, keys, dt);
      step(sim, dt, liveRef.current);
      updateCamera(cam, player, dt, view);
      draw(g, { player, sim, live: liveRef.current, selected: selRef.current, time: now / 1000, cam, view });
      const a = nearestAgent(player);
      const id = a ? a.id : null;
      if (id !== nearRef.current) { nearRef.current = id; setNear(id); }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);

    return () => {
      stopped = true;
      clearTimeout(timer); cancelAnimationFrame(raf); ro.disconnect();
      window.removeEventListener("keydown", onKey); window.removeEventListener("keyup", onUp);
    };
  }, []);

  const agent = selected ? AGENTS.find((a) => a.id === selected) : null;
  const room = agent ? ROOMS.find((r) => r.id === agent.room) : null;
  const nearAgent = near ? AGENTS.find((a) => a.id === near) : null;
  const working = agent && live ? !!live[agent.id] : null;
  const mode = live ? "nyata" : "simulasi";

  return (
    <div ref={wrap} style={{ position: "fixed", inset: 0, overflow: "hidden", background: "#f3ede1", fontFamily: "'DejaVu Sans', Verdana, sans-serif" }}>
      <canvas ref={ref} role="img"
        aria-label="Kantor isometrik: 24 agen di empat ruang, komisaris berjalan dengan WASD"
        style={{ position: "absolute", inset: 0, width: "100%", height: "100%", imageRendering: "pixelated" }} />

      <div style={{ ...panel, left: 16, top: 14, padding: "6px 10px", display: "flex", gap: 9, alignItems: "center" }}>
        <span style={{ width: 9, height: 9, background: "#e24e2a", marginTop: 3 }} />
        <div>
          <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: "0.02em" }}>HYUNG HOMIES</div>
          <div style={{ fontSize: 10, color: "#6b6255" }}>Kantor virtual</div>
        </div>
        <button
          ref={studioButton}
          type="button"
          aria-haspopup="dialog"
          aria-expanded={studioOpen}
          aria-controls={studioOpen ? "studio-dialog" : undefined}
          onClick={() => setStudioOpen(true)}
          style={{ ...panel, position: "static", minWidth: 44, minHeight: 44, padding: "6px 9px", font: "inherit", fontSize: 12, fontWeight: 700, cursor: "pointer" }}
        >
          Studio
        </button>
      </div>

      <div style={{ ...panel, right: 16, top: 14, padding: "5px 9px", fontSize: 11, display: "flex", gap: 7, alignItems: "center", pointerEvents: "none" }}>
        <span style={{ width: 7, height: 7, background: mode === "nyata" ? "#2f6f73" : "#a8875f" }} />
        {mode === "nyata" ? "Status kerja nyata" : "Simulasi"}
      </div>

      <div style={{ ...panel, left: 16, bottom: 14, padding: "5px 9px", fontSize: 11, pointerEvents: "none", color: "#4b453b" }}>
        WASD atau panah untuk jalan. E untuk lihat agen. Esc untuk tutup.
      </div>

      {nearAgent && !agent && (
        <div style={{ ...panel, left: "50%", bottom: 14, transform: "translateX(-50%)", padding: "5px 11px", fontSize: 12, background: "#221c18", color: "#f2e8d5", borderColor: "#e24e2a", pointerEvents: "none" }}>
          E · {nearAgent.label.join(" ")}
        </div>
      )}

      {agent && (
        <aside style={{ ...panel, right: 16, top: 56, width: 262, padding: 14, boxShadow: "0 8px 24px rgba(34,28,24,0.22)" }}>
          <div style={{ fontSize: 18, fontWeight: 700, lineHeight: 1.15 }}>{agent.label.join(" ")}</div>
          <div style={{ fontSize: 11, marginTop: 3, color: "#6b6255" }}>{room ? room.title : ""}</div>
          <div style={{ marginTop: 12, fontSize: 12, display: "flex", alignItems: "center", gap: 7 }}>
            <span style={{ width: 7, height: 7, background: working ? "#e24e2a" : mode === "nyata" ? "#7d7466" : "#a8875f" }} />
            {mode === "nyata" ? (working ? "Bekerja" : "Diam") : "Status simulasi"}
          </div>
          <button onClick={() => setSelected(null)}
            style={{ marginTop: 16, padding: "5px 9px", fontSize: 11, fontFamily: "inherit", background: "#f2e8d5", color: "#221c18", border: "2px solid #221c18", borderRadius: 2, cursor: "pointer" }}>
            Tutup
          </button>
        </aside>
      )}
      {studioOpen && <Studio onClose={closeStudio} />}
    </div>
  );
}

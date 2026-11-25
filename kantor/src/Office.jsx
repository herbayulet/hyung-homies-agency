import { useEffect, useRef, useState } from "react";
import { AGENTS, ROOMS } from "./agents.js";
import { VIEW, draw, makeCamera, makePlayer, movePlayer, nearestAgent, updateCamera } from "./iso.js";
import { makeSim, step } from "./sim.js";

const MOVE = new Set(["w", "a", "s", "d", "arrowup", "arrowdown", "arrowleft", "arrowright"]);
const box = { position: "absolute", background: "#efe6d3", color: "#17130f", border: "2px solid #17130f", borderRadius: 4 };

export default function Office({ onMode }) {
  const ref = useRef(null);
  const [live, setLive] = useState(null);
  const [mode, setMode] = useState("simulasi");
  const [near, setNear] = useState(null);
  const [selected, setSelected] = useState(null);
  const liveRef = useRef(null), nearRef = useRef(null), selRef = useRef(null), modeRef = useRef(onMode);
  liveRef.current = live; selRef.current = selected; modeRef.current = onMode;

  useEffect(() => {
    const canvas = ref.current;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = VIEW.w * dpr; canvas.height = VIEW.h * dpr;
    const g = canvas.getContext("2d");
    g.scale(dpr, dpr);

    const player = makePlayer();
    const cam = makeCamera(player);
    const sim = makeSim(Date.now() % 1000);
    const keys = new Set();
    let raf, timer, last = performance.now(), stopped = false, fails = 0;

    const onKey = (e) => {
      const k = e.key.toLowerCase();
      if (MOVE.has(k)) { keys.add(k); e.preventDefault(); return; }
      if (k === "e") {
        const a = nearestAgent(player);
        setSelected(a ? (selRef.current === a.id ? null : a.id) : null);
      }
      if (k === "escape") setSelected(null);
    };
    const onUp = (e) => keys.delete(e.key.toLowerCase());
    window.addEventListener("keydown", onKey);
    window.addEventListener("keyup", onUp);

    const poll = async () => {
      try {
        const r = await fetch("/status.json", { cache: "no-store", signal: AbortSignal.timeout(1500) });
        if (!r.ok) throw new Error(r.status);
        const data = await r.json();
        setLive(data); liveRef.current = data; fails = 0;
      } catch {
        if (++fails >= 2) { setLive(null); liveRef.current = null; }
      }
      const m = liveRef.current ? "nyata" : "simulasi";
      setMode(m); modeRef.current(m);
      if (!stopped) timer = setTimeout(poll, 2000);
    };
    poll();

    const tick = (now) => {
      const dt = Math.min((now - last) / 1000, 0.05);
      last = now;
      movePlayer(player, keys, dt);
      step(sim, dt, liveRef.current);
      updateCamera(cam, player, dt);
      draw(g, { player, sim, live: liveRef.current, selected: selRef.current, time: now / 1000, cam });
      const a = nearestAgent(player);
      const id = a ? a.id : null;
      if (id !== nearRef.current) { nearRef.current = id; setNear(id); }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);

    return () => {
      stopped = true;
      clearTimeout(timer); cancelAnimationFrame(raf);
      window.removeEventListener("keydown", onKey); window.removeEventListener("keyup", onUp);
    };
  }, []);

  const agent = selected ? AGENTS.find((a) => a.id === selected) : null;
  const room = agent ? ROOMS.find((r) => r.id === agent.room) : null;
  const nearAgent = near ? AGENTS.find((a) => a.id === near) : null;
  const working = agent && live ? !!live[agent.id] : null;

  return (
    <div style={{ position: "relative", maxWidth: VIEW.w, margin: "0 auto" }}>
      <canvas ref={ref} role="img"
        aria-label="Kantor isometrik: 21 agen di empat ruang, komisaris bisa berjalan dengan WASD"
        style={{ display: "block", width: "100%", aspectRatio: `${VIEW.w} / ${VIEW.h}`, background: "#f3ede1" }} />

      <div style={{ ...box, left: 12, top: 12, padding: "6px 10px", fontSize: 12, display: "flex", gap: 8, alignItems: "center" }}>
        <span style={{ width: 8, height: 8, background: mode === "nyata" ? "#2f6f73" : "#a8875f", display: "inline-block" }} />
        {mode === "nyata" ? "Status kerja nyata" : "Simulasi"}
      </div>

      <div style={{ ...box, left: 12, bottom: 12, padding: "6px 10px", fontSize: 12 }}>
        WASD atau panah untuk jalan. E untuk lihat agen. Esc untuk tutup.
      </div>

      {nearAgent && !agent && (
        <div style={{ ...box, left: "50%", bottom: 12, transform: "translateX(-50%)", padding: "6px 12px", fontSize: 13, background: "#17130f", color: "#efe6d3", borderColor: "#e24e2a" }}>
          E · {nearAgent.label.join(" ")}
        </div>
      )}

      {agent && (
        <aside style={{ ...box, right: 12, top: 12, width: 260, padding: 14, boxShadow: "0 8px 24px rgba(23,19,15,0.18)" }}>
          <div style={{ fontSize: 17, fontWeight: 700, lineHeight: 1.2 }}>{agent.label.join(" ")}</div>
          <div style={{ fontSize: 12, marginTop: 2, color: "#6d6558" }}>{room ? room.title : ""}</div>
          <div style={{ marginTop: 12, fontSize: 13 }}>
            <span style={{ display: "inline-block", width: 8, height: 8, marginRight: 6, background: working ? "#e24e2a" : mode === "nyata" ? "#6d6558" : "#a8875f" }} />
            {mode === "nyata" ? (working ? "Bekerja" : "Diam") : "Status simulasi"}
          </div>
          <button onClick={() => setSelected(null)}
            style={{ marginTop: 16, padding: "6px 10px", fontSize: 12, fontFamily: "inherit", background: "#efe6d3", color: "#17130f", border: "2px solid #17130f", borderRadius: 3, cursor: "pointer" }}>
            Tutup
          </button>
        </aside>
      )}
    </div>
  );
}

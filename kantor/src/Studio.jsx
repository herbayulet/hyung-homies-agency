import { useEffect, useRef, useState } from "react";
import { emptyPayload, summarize } from "./studio.js";

const frame = {
  background: "#f2e8d5",
  color: "#221c18",
  border: "2px solid #221c18",
  borderRadius: 3,
};

const title = (item) => item.title;
const date = (value) => {
  if (!value) return "";
  const parsed = new Date(value);
  return Number.isNaN(parsed.valueOf()) ? "" : parsed.toLocaleString("id-ID");
};

function RecentList({ heading, items, kind }) {
  return (
    <section style={{ minWidth: 0 }}>
      <h3 style={{ margin: "0 0 8px", fontSize: 14 }}>{heading}</h3>
      {items.length ? (
        <ul style={{ margin: 0, padding: 0, listStyle: "none", display: "grid", gap: 7 }}>
          {items.map((item) => (
            <li key={`${kind}-${item.id}`} style={{ borderTop: "1px solid #9a8b76", paddingTop: 7, minWidth: 0 }}>
              <div style={{ display: "flex", justifyContent: "space-between", gap: 10, alignItems: "baseline" }}>
                <span style={{ minWidth: 0, overflowWrap: "anywhere", fontWeight: 700 }}>{title(item)}</span>
                <span style={{ flexShrink: 0, fontSize: 12 }}>{item.status}</span>
              </div>
              <div style={{ marginTop: 3, color: "#4b453b", fontSize: 12 }}>
                {kind === "score" && item.total !== null ? `${item.total}/100 · ` : ""}
                {date(kind === "score" ? item.createdAt : item.updatedAt)}
              </div>
            </li>
          ))}
        </ul>
      ) : <p style={{ margin: 0, color: "#4b453b", fontSize: 13 }}>Belum ada {heading.toLowerCase()}.</p>}
    </section>
  );
}

export default function Studio({ onClose }) {
  const closeRef = useRef(null);
  const [payload, setPayload] = useState(emptyPayload);
  const [loadState, setLoadState] = useState("loading");
  const data = summarize(payload);

  useEffect(() => {
    let active = true;
    let inFlight = false;

    const refresh = async () => {
      if (inFlight) return;
      inFlight = true;
      try {
        const response = await fetch("/studio.json", { cache: "no-store" });
        if (response.status === 404) {
          if (active) {
            setPayload(emptyPayload());
            setLoadState("ready");
          }
          return;
        }
        if (!response.ok) throw new Error(`Studio request failed: ${response.status}`);
        const next = await response.json();
        if (active) {
          setPayload(next);
          setLoadState("ready");
        }
      } catch {
        if (active) setLoadState("error");
      } finally {
        inFlight = false;
      }
    };

    closeRef.current?.focus();
    refresh();
    const timer = setInterval(refresh, 5000);
    return () => {
      active = false;
      clearInterval(timer);
    };
  }, []);

  return (
    <div style={{
      position: "fixed", inset: 0, zIndex: 5, padding: 12, boxSizing: "border-box", display: "flex",
      alignItems: "center", justifyContent: "center", background: "rgba(34,28,24,0.62)",
    }}>
      <section
        id="studio-dialog"
        role="dialog"
        aria-modal="true"
        aria-labelledby="studio-title"
        onKeyDown={(event) => {
          if (event.key === "Tab") {
            event.preventDefault();
            closeRef.current?.focus();
          }
        }}
        style={{ ...frame, boxSizing: "border-box", width: "min(920px, calc(100vw - 24px))", maxHeight: "calc(100vh - 24px)", overflowY: "auto", padding: 16, boxShadow: "0 8px 24px rgba(34,28,24,0.35)" }}
      >
        <header style={{ display: "flex", justifyContent: "space-between", gap: 12, alignItems: "center", borderBottom: "2px solid #221c18", paddingBottom: 10 }}>
          <div style={{ minWidth: 0 }}>
            <h2 id="studio-title" style={{ margin: 0, fontSize: 22, lineHeight: 1.2 }}>Studio</h2>
            <div style={{ marginTop: 3, color: "#4b453b", fontSize: 13, overflowWrap: "anywhere" }}>
              {data.project?.title ?? "Creative intelligence"} · Hanya baca
            </div>
          </div>
          <button
            ref={closeRef}
            type="button"
            onClick={onClose}
            style={{ ...frame, minWidth: 44, minHeight: 44, padding: "7px 10px", font: "inherit", cursor: "pointer" }}
          >
            Tutup
          </button>
        </header>

        <div aria-live="polite" style={{ marginTop: 12, fontSize: 13 }}>
          {loadState === "loading" && <p>Memuat data Studio...</p>}
          {loadState === "error" && (
            <p role="status" style={{ color: "#721f17" }}>Data Studio tidak bisa dimuat. Panel akan mencoba lagi.</p>
          )}
          {loadState === "ready" && data.counts.ideas + data.counts.scripts + data.counts.scores === 0 && (
            <p>Belum ada data Studio. Jalankan export CLI untuk mengisi panel ini.</p>
          )}
        </div>

        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 88px), 1fr))", gap: 8, marginTop: 12 }}>
          {[
            ["Gagasan", data.counts.ideas],
            ["Naskah", data.counts.scripts],
            ["Skor", data.counts.scores],
          ].map(([label, count]) => (
            <div key={label} style={{ border: "1px solid #6b6255", padding: "8px 10px", minWidth: 0 }}>
              <div style={{ fontSize: 13 }}>{label}</div>
              <strong style={{ display: "block", marginTop: 3, fontSize: 20 }}>{count}</strong>
            </div>
          ))}
        </div>

        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 220px), 1fr))", gap: 16, marginTop: 18 }}>
          <RecentList heading="Gagasan terbaru" items={data.ideas} kind="idea" />
          <RecentList heading="Naskah terbaru" items={data.scripts} kind="script" />
          <RecentList heading="Skor terbaru" items={data.scores} kind="score" />
        </div>
      </section>
    </div>
  );
}

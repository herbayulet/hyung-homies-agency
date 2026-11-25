import { useState } from "react";
import Office from "./Office.jsx";

export default function App() {
  const [mode, setMode] = useState("simulasi");
  return (
    <main style={{ fontFamily: "'DejaVu Sans', Verdana, sans-serif", background: "#f3ede1", color: "#17130f", minHeight: "100vh", padding: 16, boxSizing: "border-box" }}>
      <div style={{ maxWidth: 1100, margin: "0 auto" }}>
        <h1 style={{ fontSize: 20, margin: "0 0 12px" }}>Kantor virtual hyung-homies-agency</h1>
        <Office onMode={setMode} />
        <p style={{ fontSize: 13, margin: "10px 0 0", color: "#4b453b" }}>
          {mode === "nyata"
            ? "Status kerja dibaca dari berkas kejadian. Posisi agen dan perabot digambar dari kode, bukan rekaman video."
            : "Mode simulasi: status kerja diacak karena berkas kejadian tidak terbaca. Posisi agen tetap."}
        </p>
      </div>
    </main>
  );
}

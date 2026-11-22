import { useState } from "react";
import Office from "./Office.jsx";

// Label di bawah harus selalu sesuai mode: simulasi (tanpa server) atau status nyata.
export default function App() {
  const [mode, setMode] = useState("simulasi");
  return (
    <main style={{ fontFamily: "'DejaVu Sans', Verdana, sans-serif", background: "#f3ede1", color: "#26232e", minHeight: "100vh", padding: 16, boxSizing: "border-box" }}>
      <div style={{ maxWidth: 1000, margin: "0 auto" }}>
        <h1 style={{ fontSize: 20, margin: "0 0 12px" }}>Kantor virtual hyung-homies-agency</h1>
        <Office onMode={setMode} />
        <p style={{ fontSize: 14, margin: "12px 0 0" }}>{mode === "nyata"
            ? "Status kerja nyata dari berkas kejadian. Gerak CEO ke komisaris masih simulasi."
            : "Mode simulasi: gerak karyawan di atas acak, belum menunjukkan pekerjaan nyata."}</p>
      </div>
    </main>
  );
}

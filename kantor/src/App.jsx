import Office from "./Office.jsx";

// Tahap 1: data masih simulasi. Label di bawah harus tetap ada sampai tahap 2 (status nyata).
export default function App() {
  return (
    <main style={{ fontFamily: "'DejaVu Sans', Verdana, sans-serif", background: "#f3ede1", color: "#26232e", minHeight: "100vh", padding: 16, boxSizing: "border-box" }}>
      <div style={{ maxWidth: 1000, margin: "0 auto" }}>
        <h1 style={{ fontSize: 20, margin: "0 0 12px" }}>Kantor virtual hyung-homies-agency</h1>
        <Office />
        <p style={{ fontSize: 14, margin: "12px 0 0" }}>Mode simulasi: gerak karyawan di atas acak, belum menunjukkan pekerjaan nyata.</p>
      </div>
    </main>
  );
}

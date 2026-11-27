// Posisi meja di kanvas 1000x660. id = nama berkas di ../agents/ (dicek oleh sim.test.js).
const ROW = (ids, x0, dx, y, labels) => ids.map((id, i) => ({ id, label: labels[i], x: x0 + dx * i, y }));

export const ROOMS = [
  { x: 30, y: 40, w: 300, h: 260, title: "Direksi" },
  { x: 350, y: 40, w: 620, h: 260, title: "Tech" },
  { x: 30, y: 320, w: 710, h: 250, title: "Operasional" },
  { x: 760, y: 320, w: 210, h: 250, title: "Pemilik" },
];

export const CEO = { id: "ceo", label: ["CEO (Claude)"], x: 180, y: 78, scale: 1.35, accent: true };
export const BOSS = { x: 865, y: 375, scale: 1.2, name: "Herbayu E. Nugroho Str, Ak" };

const L = (s) => s.split("|");
export const AGENTS = [
  CEO,
  ...ROW(["cfo", "cmo", "cto"], 80, 100, 205, ["CFO", "CMO", "CTO"].map(L)),
  ...["software-engineer|Software|Engineer", "code-reviewer|Code|Reviewer", "pipeline-engineer|Pipeline|Engineer",
    "devops-engineer|DevOps|Engineer", "qa-engineer|QA|Engineer", "security-engineer|Security|Engineer"].map((s, i) => {
    const [id, ...label] = L(s);
    return { id, label, x: 450 + 200 * (i % 3), y: i < 3 ? 85 : 190 };
  }),
  ...["account-director|Account|Director", "account-manager|Account|Manager", "brand-strategist|Brand|Strategist",
    "creative-director|Creative|Director", "creator-relations|Creator|Relations", "producer|Producer",
    "copywriter|Copywriter", "seo-specialist|SEO|Specialist", "social-media-specialist|Social Media",
    "data-analyst|Data Analyst", "video-editor|Video Editor"].map((s, i) => {
    const [id, ...label] = L(s);
    const r = i < 6 ? 0 : 1, c = i % 6;
    return { id, label, x: 95 + 112 * c + (r ? 56 : 0), y: r ? 466 : 360 };
  }),
];

// Jalur CEO ke meja komisaris, lewat celah antar ruang.
export const CEO_PATH = [[180, 168], [180, 310], [800, 310], [800, 450]];

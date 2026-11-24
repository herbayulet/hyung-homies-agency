// Tata letak kantor isometrik. Koordinat dalam tile, bukan piksel.
// id = nama berkas di ../agents/ (dicek oleh sim.test.js).
export const TILE = { w: 64, h: 32 };
export const MAP = { w: 26, h: 21 };

export const ROOMS = [
  { id: "direksi", title: "Direksi", x: 2, y: 2, w: 7, h: 5, floor: "#efe6d3", alt: "#eadfc9" },
  { id: "tech", title: "Tech", x: 11, y: 2, w: 9, h: 7, floor: "#e6e2d6", alt: "#e0dbcd" },
  { id: "ops", title: "Operasional", x: 2, y: 11, w: 13, h: 9, floor: "#e8dcc4", alt: "#e2d5ba" },
  { id: "owner", title: "Pemilik", x: 16, y: 11, w: 9, h: 9, floor: "#efded4", alt: "#ead6cb" },
];

const seat = (id, label, x, y, room) => ({ id, label: label.split("|"), tile: [x, y], room });

export const AGENTS = [
  seat("ceo", "CEO", 3, 3, "direksi"),
  seat("cfo", "CFO", 6, 3, "direksi"),
  seat("cmo", "CMO", 3, 6, "direksi"),
  seat("cto", "CTO", 6, 6, "direksi"),

  seat("software-engineer", "Software|Engineer", 12, 3, "tech"),
  seat("code-reviewer", "Code|Reviewer", 15, 3, "tech"),
  seat("pipeline-engineer", "Pipeline|Engineer", 18, 3, "tech"),
  seat("devops-engineer", "DevOps|Engineer", 12, 6, "tech"),
  seat("qa-engineer", "QA|Engineer", 15, 6, "tech"),
  seat("security-engineer", "Security|Engineer", 18, 6, "tech"),

  seat("account-director", "Account|Director", 3, 12, "ops"),
  seat("account-manager", "Account|Manager", 6, 12, "ops"),
  seat("brand-strategist", "Brand|Strategist", 9, 12, "ops"),
  seat("creative-director", "Creative|Director", 12, 12, "ops"),
  seat("creator-relations", "Creator|Relations", 3, 15, "ops"),
  seat("producer", "Producer", 6, 15, "ops"),
  seat("copywriter", "Copywriter", 9, 15, "ops"),
  seat("seo-specialist", "SEO|Specialist", 12, 15, "ops"),
  seat("social-media-specialist", "Social|Media", 3, 18, "ops"),
  seat("data-analyst", "Data|Analyst", 6, 18, "ops"),
  seat("video-editor", "Video|Editor", 9, 18, "ops"),
];

// Meja komisaris. Pemain mulai di lorong tengah, bukan di meja.
export const OWNER_DESK = [21, 14];

export const DESKS = new Set([...AGENTS.map((a) => a.tile.join(",")), OWNER_DESK.join(",")]);

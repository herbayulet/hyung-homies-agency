// Tata letak kantor isometrik. Koordinat dalam tile, bukan piksel.
// id = nama berkas di ../agents/ (dicek oleh sim.test.js).
export const TILE = { w: 32, h: 16 };
export const MAP = { w: 30, h: 26 };

export const ROOMS = [
  { id: "direksi", title: "Direksi", x: 2, y: 2, w: 9, h: 6, floor: "#efe3cd", alt: "#ece0ca", rug: "#dcc6a8" },
  { id: "tech", title: "Tech", x: 13, y: 2, w: 12, h: 8, floor: "#e4e0d3", alt: "#e0dccd", rug: "#bcc7bb" },
  { id: "ops", title: "Operasional", x: 2, y: 11, w: 14, h: 13, floor: "#e9dcc2", alt: "#e6d7bb", rug: "#d9b79f" },
  { id: "owner", title: "Pemilik", x: 18, y: 11, w: 11, h: 11, floor: "#efded4", alt: "#ecd7cc", rug: "#e0b0a2" },
];

const seat = (id, label, x, y, room) => ({ id, label: label.split("|"), tile: [x, y], room });

export const AGENTS = [
  seat("ceo", "CEO", 3, 3, "direksi"),
  seat("cfo", "CFO", 6, 3, "direksi"),
  seat("cmo", "CMO", 3, 6, "direksi"),
  seat("cto", "CTO", 6, 6, "direksi"),

  seat("software-engineer", "Software", 14, 3, "tech"),
  seat("code-reviewer", "Code Review", 17, 3, "tech"),
  seat("pipeline-engineer", "Pipeline", 20, 3, "tech"),
  seat("devops-engineer", "DevOps", 14, 6, "tech"),
  seat("qa-engineer", "QA", 17, 6, "tech"),
  seat("security-engineer", "Security", 20, 6, "tech"),

  seat("account-director", "Account Dir", 3, 12, "ops"),
  seat("account-manager", "Account Mgr", 7, 12, "ops"),
  seat("brand-strategist", "Brand", 11, 12, "ops"),
  seat("creative-director", "Creative", 3, 15, "ops"),
  seat("creator-relations", "Creator Rel", 7, 15, "ops"),
  seat("producer", "Producer", 11, 15, "ops"),
  seat("copywriter", "Copywriter", 3, 18, "ops"),
  seat("seo-specialist", "SEO|Specialist", 7, 18, "ops"),
  seat("social-media-specialist", "Social", 11, 18, "ops"),
  seat("data-analyst", "Data", 3, 21, "ops"),
  seat("video-editor", "Video", 7, 21, "ops"),
  seat("idea-researcher", "Idea|Research", 11, 21, "ops"),
  seat("script-writer", "Script|Writer", 3, 23, "ops"),
  seat("story-analyst", "Story|Analyst", 7, 23, "ops"),
];

// Meja komisaris. Pemain mulai di lorong tengah, bukan di meja.
export const OWNER_DESK = [22, 15];

export const DECOR = [
  { kind: "plant", tile: [9, 3] },
  { kind: "shelf", tile: [9, 6] },
  { kind: "server", tile: [23, 3] },
  { kind: "plant", tile: [23, 6] },
  { kind: "cooler", tile: [13, 8] },
  { kind: "coffee", tile: [14, 12] },
  { kind: "printer", tile: [14, 15] },
  { kind: "plant", tile: [14, 18] },
  { kind: "shelf", tile: [19, 12] },
  { kind: "plant", tile: [27, 12] },
  { kind: "chair", tile: [26, 19] },
  { kind: "table", tile: [25, 17] },
  { kind: "plant", tile: [20, 20] },
  { kind: "plant", tile: [15, 21] },
  { kind: "plant", tile: [8, 7] },
  { kind: "whiteboard", tile: [24, 6] },
  { kind: "chair", tile: [24, 12] },
  { kind: "plant", tile: [16, 16] },
  { kind: "chair", tile: [12, 21] },
  { kind: "shelf", tile: [24, 8] },
  { kind: "plant", tile: [20, 12] },
  { kind: "chair", tile: [7, 5] },
  { kind: "table", tile: [21, 8] },
  { kind: "whiteboard", tile: [15, 20] },
  { kind: "plant", tile: [2, 20] },
  { kind: "chair", tile: [24, 19] },
  { kind: "plant", tile: [27, 19] },
  { kind: "plant", tile: [17, 14] },
];

export const WALLS = new Set();
for (const r of ROOMS) {
  for (let x = r.x; x < r.x + r.w; x++) WALLS.add(`${x},${r.y}`);
  for (let y = r.y; y < r.y + r.h; y++) WALLS.add(`${r.x},${y}`);
}

export const SOLID = new Set([
  ...AGENTS.map((a) => a.tile.join(",")),
  OWNER_DESK.join(","),
  ...DECOR.map((d) => d.tile.join(",")),
  ...WALLS,
]);

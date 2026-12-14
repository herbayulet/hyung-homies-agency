export function emptyPayload() {
  return {
    generated_at: null,
    project: null,
    ideas: [],
    scripts: [],
    scores: [],
    events: [],
  };
}

const records = (payload, key) => Array.isArray(payload?.[key])
  ? payload[key].filter((item) => item && typeof item === "object" && !Array.isArray(item))
  : [];

const latest = (items, field) => [...items].sort((a, b) => {
  const dateOrder = String(b[field] ?? "").localeCompare(String(a[field] ?? ""));
  return dateOrder || Number(b.id ?? 0) - Number(a.id ?? 0);
});

const text = (value, fallback) => typeof value === "string" && value.trim() ? value : fallback;

export function summarize(payload) {
  const ideas = records(payload, "ideas");
  const scripts = records(payload, "scripts");
  const scores = records(payload, "scores");
  const scriptTitles = new Map(scripts.map((script) => [script.id, text(script.title, `Naskah #${script.id}`)]));

  return {
    project: payload?.project && typeof payload.project === "object" ? payload.project : null,
    generatedAt: text(payload?.generated_at, null),
    counts: { ideas: ideas.length, scripts: scripts.length, scores: scores.length },
    ideas: latest(ideas, "updated_at").slice(0, 5).map((idea) => ({
      id: idea.id,
      title: text(idea.title, "Gagasan tanpa judul"),
      status: text(idea.status, "unknown"),
      updatedAt: idea.updated_at ?? null,
    })),
    scripts: latest(scripts, "updated_at").slice(0, 5).map((script) => ({
      id: script.id,
      title: text(script.title, `Naskah #${script.id}`),
      status: text(script.status, "unknown"),
      version: script.version ?? null,
      updatedAt: script.updated_at ?? null,
    })),
    scores: latest(scores, "created_at").slice(0, 5).map((score) => ({
      id: score.id,
      title: scriptTitles.get(score.script_id) ?? `Naskah #${score.script_id}`,
      status: "scored",
      total: Number.isFinite(score.total) ? score.total : null,
      createdAt: score.created_at ?? null,
    })),
  };
}

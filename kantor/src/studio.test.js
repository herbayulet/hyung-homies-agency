import assert from "node:assert/strict";
import { emptyPayload, summarize } from "./studio.js";

assert.deepEqual(emptyPayload(), {
  generated_at: null,
  project: null,
  ideas: [],
  scripts: [],
  scores: [],
  events: [],
});

assert.deepEqual(summarize(), {
  project: null,
  generatedAt: null,
  counts: { ideas: 0, scripts: 0, scores: 0 },
  ideas: [],
  scripts: [],
  scores: [],
});

const source = {
  generated_at: "2026-12-11T12:00:00Z",
  project: { slug: "hyung-homies", title: "Hyung Homies" },
  ideas: [
    { id: 1, title: "Older idea", status: "draft", updated_at: "2026-12-10T12:00:00Z" },
    { id: 2, title: "Newer idea", status: "approved", updated_at: "2026-12-11T12:00:00Z" },
  ],
  scripts: [
    { id: 7, idea_id: 2, title: "New script", version: 1, status: "scored", updated_at: "2026-12-11T12:00:00Z" },
  ],
  scores: [
    { id: 4, script_id: 7, total: 82, created_at: "2026-12-11T12:00:00Z" },
  ],
};

assert.deepEqual(summarize(source), {
  project: source.project,
  generatedAt: source.generated_at,
  counts: { ideas: 2, scripts: 1, scores: 1 },
  ideas: [
    { id: 2, title: "Newer idea", status: "approved", updatedAt: "2026-12-11T12:00:00Z" },
    { id: 1, title: "Older idea", status: "draft", updatedAt: "2026-12-10T12:00:00Z" },
  ],
  scripts: [
    { id: 7, title: "New script", status: "scored", version: 1, updatedAt: "2026-12-11T12:00:00Z" },
  ],
  scores: [
    { id: 4, title: "New script", status: "scored", total: 82, createdAt: "2026-12-11T12:00:00Z" },
  ],
});

console.log("studio test ok");

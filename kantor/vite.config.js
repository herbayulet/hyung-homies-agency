import { defineConfig } from "vite";

// ponytail: tanpa plugin-react, esbuild sudah cukup untuk JSX. Tambah plugin kalau perlu fast refresh.
export default defineConfig({ esbuild: { jsx: "automatic" } });

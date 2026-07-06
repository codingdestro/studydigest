import { defineConfig } from "wxt";

export default defineConfig({
  srcDir: "src",
  manifest: {
    name: "StudyDigest",
    version: "0.1.0",
    description: "Save and organize study content with AI",
    permissions: ["storage", "activeTab"],
  },
});

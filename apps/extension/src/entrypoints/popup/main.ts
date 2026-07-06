import { storage } from "wxt/storage";

async function main() {
  const app = document.getElementById("app");
  if (!app) return;

  app.innerHTML = "<h1>StudyDigest</h1><p>Click to save this page</p>";

  const btn = document.getElementById("save");
  if (btn) {
    btn.addEventListener("click", async () => {
      const [tab] = await browser.tabs.query({ active: true, currentWindow: true });
      if (tab?.id) {
        await browser.tabs.sendMessage(tab.id, { action: "extractContent" });
      }
    });
  }
}

document.addEventListener("DOMContentLoaded", main);

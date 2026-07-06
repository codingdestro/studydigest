import { defineContentScript } from "wxt/sandbox";

export default defineContentScript({
  matches: ["<all_urls>"],
  main() {
    browser.runtime.onMessage.addListener((message: { action: string }) => {
      if (message.action === "extractContent") {
        const title = document.title;
        const text = document.body.innerText.slice(0, 5000);
        const url = window.location.href;
        return Promise.resolve({ title, text, url });
      }
    });
  },
});

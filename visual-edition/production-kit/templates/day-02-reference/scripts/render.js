// Render build/index.html to output/raw-2x.png (2508×2508).
// Usage: NODE_PATH=/path/to/node_modules node scripts/render.js
// Requires Playwright + a Chromium headless shell. Override paths with CHROME_PATH / NODE_PATH.

const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const CHROME =
  process.env.CHROME_PATH ||
  '/Users/floraxu/Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell';

(async () => {
  const browser = await chromium.launch({
    executablePath: CHROME,
    args: ['--force-device-scale-factor=2', '--font-render-hinting=none'],
  });
  const page = await browser.newPage({
    viewport: { width: 1254, height: 1254 },
    deviceScaleFactor: 2,
  });
  await page.goto('file://' + path.join(ROOT, 'build', 'index.html'));
  await page.waitForTimeout(1200);
  await page.screenshot({ path: path.join(ROOT, 'output', 'raw-2x.png') });

  const boxes = await page.evaluate(() => {
    const out = {};
    for (const sel of ['.p1', '.p2', '.p3', '.p4', '.p5', '.p6', '.p2-body', '.p2-inset', '.p2-caption']) {
      const el = document.querySelector(sel);
      if (el) {
        const r = el.getBoundingClientRect();
        out[sel] = [r.x, r.y, r.width, r.height].map((v) => Math.round(v * 10) / 10);
      }
    }
    return out;
  });
  console.log(JSON.stringify(boxes, null, 1));
  await browser.close();
})();

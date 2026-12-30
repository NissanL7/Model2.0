import { chromium } from "playwright";
import fs from "node:fs/promises";
import path from "node:path";

const targets = [
  { name: "Poly Haven — Arm Chair 01", url: "https://polyhaven.com/a/ArmChair_01", dir: "Props/Furniture/ArmChair_01", kind: "individual" },
  { name: "Poly Haven — Multi Cleaner Bottle", url: "https://polyhaven.com/a/multi_cleaner_bottle", dir: "Props/Containers/multi_cleaner_bottle", kind: "individual" },
  { name: "Poly Haven — Moss 01", url: "https://polyhaven.com/a/moss_01", dir: "Environments/Nature/Vegetation/moss_01", kind: "individual" },
  { name: "Poly Haven — Namaqualand Boulder 05", url: "https://polyhaven.com/a/namaqualand_boulder_05", dir: "Environments/Nature/Rocks/namaqualand_boulder_05", kind: "individual" },
  { name: "Kenney — Car Kit", url: "https://kenney.nl/assets/car-kit", dir: "Vehicles/Kenney_Car_Kit", kind: "pack" },
  { name: "Kenney — City Kit Roads", url: "https://kenney.nl/assets/city-kit-roads", dir: "Environments/City/Kenney_City_Kit_Roads", kind: "pack" },
  { name: "Kenney — City Kit Commercial", url: "https://kenney.nl/assets/city-kit-commercial", dir: "Environments/City/Kenney_City_Kit_Commercial", kind: "pack" }
];

const browser = await chromium.launch({ headless: true });
const results = [];

try {
  for (const target of targets) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1 });
    const folder = path.resolve(target.dir);
    await fs.mkdir(folder, { recursive: true });
    let status = "captured";
    let detail = "";

    try {
      await page.goto(target.url, { waitUntil: "domcontentloaded", timeout: 90000 });
      await page.waitForTimeout(6500);
      await page.screenshot({ path: path.join(folder, "source-page.png"), fullPage: true, animations: "disabled", timeout: 60000 });

      if (target.kind === "individual") {
        const canvases = page.locator("canvas");
        if (await canvases.count()) {
          const canvas = canvases.first();
          if (await canvas.isVisible().catch(() => false)) {
            await canvas.screenshot({ path: path.join(folder, "model-viewer.png"), timeout: 30000 });
            detail = "Individual asset page captured; model-viewer.png is a screenshot of the page's first visible 3D canvas.";
          } else {
            detail = "Individual asset page captured; no visible 3D canvas was available for a separate viewer capture.";
          }
        } else {
          detail = "Individual asset page captured; no canvas element was available for a separate viewer capture.";
        }
      } else {
        detail = "Official pack page captured. This is a pack-level preview, not an individual thumbnail for every model in the pack.";
      }
    } catch (error) {
      status = "failed";
      detail = String(error?.message || error);
    }

    const readmePath = path.join(folder, "README.md");
    try {
      let readme = await fs.readFile(readmePath, "utf8");
      const marker = target.kind === "individual"
        ? "![Official source-page screenshot](source-page.png)"
        : "![Official Kenney pack-page screenshot](source-page.png)";
      if (!readme.includes(marker) && readme.startsWith("#")) {
        const lines = readme.split("\n");
        lines.splice(1, 0, "", marker);
        await fs.writeFile(readmePath, lines.join("\n"));
      }
    } catch {}

    results.push({ ...target, status, detail });
    await page.close();
  }
} finally {
  await browser.close();
}

const log = [
  "# Official Source Preview Capture Log",
  "",
  "Screenshots are captured from the original publishers' webpages using a real browser (Playwright). They are not AI-generated.",
  "",
  "| Asset / pack | Capture | Source | Notes |",
  "|---|---|---|---|",
  ...results.map(r => {
    const capture = r.status === "captured" ? (r.kind === "individual" ? "[source-page.png + model-viewer.png when available]" : "[source-page.png]") : "Capture failed";
    return `| ${r.name} | ${capture} | ${r.url} | ${r.detail.replaceAll("|", "\\|")} |`;
  }),
  "",
  "Kenney publishes these assets as downloadable packs rather than separate model-detail pages. Therefore, the Kenney screenshots are correctly labeled as pack-level references and are not copied into each model's folder as if they showed that exact model.",
  ""
].join("\n");

await fs.writeFile("SOURCE_PREVIEW_CAPTURE_LOG.md", log);
if (results.some(r => r.status === "failed")) {
  console.error("One or more source pages failed to capture. See SOURCE_PREVIEW_CAPTURE_LOG.md.");
  process.exitCode = 1;
}

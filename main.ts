// Entry point for make.fun competition news-image-20261129.
// Copies the pre-drawn entry image to the output directory.
// Node 22, standard library only; no network.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(import.meta.dirname, "entry.png");
const target = join(outputDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts (looked at ${source})`);
}
mkdirSync(outputDir, { recursive: true });
copyFileSync(source, target);
console.log(`wrote ${target}`);

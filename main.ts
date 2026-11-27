import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}
const bytes = readFileSync(src);
if (bytes.length < 8 || bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e
    || bytes[3] !== 0x47 || bytes[4] !== 0x0d || bytes[5] !== 0x0a
    || bytes[6] !== 0x1a || bytes[7] !== 0x0a) {
  console.error("entry.png is not a valid PNG (bad magic bytes)");
  process.exit(1);
}
if (bytes.length > 1048576) {
  console.error("entry.png exceeds 1 MiB");
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log("wrote entry.png (" + bytes.length + " bytes)");

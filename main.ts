import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const source = join(dirname(fileURLToPath(import.meta.url)), 'entry.png');
const outputDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
const destination = join(outputDir, 'entry.png');

if (!existsSync(source)) {
  throw new Error(`Missing newspaper image: ${source}. Run python3 draw.py first.`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, destination);

const pngSignature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const copiedSize = statSync(destination).size;
if (copiedSize > 1048576) {
  throw new Error(`Copied image is ${copiedSize} bytes; maximum allowed is 1048576 bytes.`);
}
if (!readFileSync(destination).subarray(0, 8).equals(pngSignature)) {
  throw new Error(`Copied image has an invalid PNG signature: ${destination}`);
}

console.log(`Saved ${destination} (${copiedSize} bytes); PNG checks passed.`);

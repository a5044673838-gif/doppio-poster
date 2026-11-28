// Doppio poster entry for make.fun.
//
// The post on X is the entry, so this program does one small job: it hands
// the post's address to the grader. It reads POST.json out of the repository
// directory and writes the same bytes into the output directory.
//
// Local run: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
// Afterwards out/POST.json is byte for byte this repository's POST.json.

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const repoRoot = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outputRoot = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const postPath = join(repoRoot, 'POST.json');
const destPath = join(outputRoot, 'POST.json');

let payload: Buffer;
try {
  // Read first, then write: the grader gets exactly the bytes we ship.
  payload = readFileSync(postPath);
} catch (err) {
  console.error(`POST.json could not be read from ${repoRoot}: ${(err as Error).message}`);
  process.exit(1);
}

try {
  mkdirSync(outputRoot, { recursive: true });
  writeFileSync(destPath, payload);
} catch (err) {
  console.error(`POST.json could not be written to ${outputRoot}: ${(err as Error).message}`);
  process.exit(1);
}

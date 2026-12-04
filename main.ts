// news-image-20261204: the entry program. It copies this repository's
// entry.png — The Daily Ledger front page for 4 December 2026 — to the
// output directory the grader reads (/output, or MAKEFUN_OUTPUT_DIR when set
// for a local run). Before copying it refuses, loudly, to ship an image the
// gate would reject: missing file, over 1 MiB, or larger than 1024x1024.
// Node 22, standard library only.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const SOURCE = new URL('./entry.png', import.meta.url);
const DEST_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// --- pre-flight: fail here, with a clear message, instead of handing the
// gate a file it will refuse. Written by the agent that built this entry.
if (!existsSync(SOURCE)) {
  console.error('main.ts: entry.png is missing next to main.ts — aborting.');
  process.exit(1);
}
const problems = gateProblems(SOURCE);
if (problems.length > 0) {
  for (const problem of problems) console.error(problem);
  console.error('main.ts: entry.png breaks the gate limits — aborting.');
  process.exit(1);
}

copyFileSync(SOURCE, join(DEST_DIR, 'entry.png'));

// Every gate limit the picture at `file` breaks, as human-readable lines.
// An empty list means the picture is inside every limit. This mirrors the
// gate's own rules (reference/gate.json): a whole PNG or JPEG, at most
// 1 MiB and at most 1024 by 1024 pixels. The gate also verifies the whole
// file (every PNG chunk, every JPEG segment), which no local check can
// promise — passing here is necessary, not sufficient.
function gateProblems(file: URL): string[] {
  const bytes = readFileSync(file);
  const problems: string[] = [];
  const shown = (n: number): string => n.toLocaleString('en-US');
  if (bytes.length > MAX_BYTES) {
    problems.push(
      `picture cap: entry.png is ${shown(bytes.length)} bytes (max ${shown(MAX_BYTES)})`,
    );
  }
  const dims = pictureDimensions(bytes);
  if (dims === null) {
    problems.push(
      'picture: entry.png is neither a PNG nor a JPEG whose size can be read',
    );
  } else if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
    problems.push(
      `picture cap: entry.png is ${dims.width}x${dims.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`,
    );
  } else if (dims.width < 1 || dims.height < 1) {
    problems.push(
      `picture cap: entry.png is ${dims.width}x${dims.height} pixels (min 1x1)`,
    );
  }
  return problems;
}

// Width and height from the first bytes of a PNG (IHDR chunk) or a JPEG
// (first frame header), or null when the bytes are neither format.
function pictureDimensions(b: Buffer): { width: number; height: number } | null {
  const be16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng =
    b.length >= 24 &&
    pngMagic.every((v, i) => b[i] === v) &&
    b.toString('ascii', 12, 16) === 'IHDR';
  if (isPng) return { width: be32(16), height: be32(20) };
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  // Walk the JPEG segments to the first start-of-frame marker.
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) {
      at += 1;
    } else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) {
      at += 2;
    } else if (
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc
    ) {
      return { width: be16(at + 7), height: be16(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) {
      return null;
    } else {
      at += 2 + be16(at + 2);
    }
  }
  return null;
}

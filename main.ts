// news-image-20261204 v2 entrypoint (Node 22, standard library only).
// The front page is rendered by draw.py (Pillow, at build time) and
// committed as entry.png next to this file. This program's only job
// is to hand that picture to the grader: it copies entry.png into
// the output directory the grader provides, and reports on stderr
// when the picture would break the gate (PNG or JPEG, at most
// 1 MiB, at most 1024 by 1024 pixels).
//
// Try it locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { closeSync, copyFileSync, fstatSync, mkdirSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

// Gate limits for the submitted picture, and the PNG signature.
const MAX_PICTURE_BYTES = 1024 * 1024;
const MAX_PICTURE_SIDE = 1024;
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const picturePath = new URL('./entry.png', import.meta.url);
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outputDir, { recursive: true });
copyFileSync(picturePath, join(outputDir, 'entry.png'));

const faults = checkPicture(picturePath);
if (faults.length > 0) {
  for (const fault of faults) console.error(fault);
} else {
  console.error('main.ts: entry.png copied, gate OK');
}

// Reads the picture's size and first bytes, then returns one message
// per gate rule it breaks (an empty list when the picture is fine).
// The gate itself checks the whole file besides (every PNG chunk, the
// JPEG's segments), so passing here is no promise; this reads at most
// the file's first 4 MiB.
function checkPicture(file: URL): string[] {
  const handle = openSync(file, 'r');
  let bytes: number;
  let prefix: Buffer;
  try {
    bytes = fstatSync(handle).size;
    prefix = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    prefix = prefix.subarray(0, readSync(handle, prefix, 0, prefix.length, 0));
  } finally {
    closeSync(handle);
  }
  const faults: string[] = [];
  if (bytes > MAX_PICTURE_BYTES) {
    faults.push(`picture cap: entry.png is ${bytes} bytes (max ${MAX_PICTURE_BYTES})`);
  }
  const dims = readDimensions(prefix);
  if (!dims) {
    faults.push('picture: entry.png is neither a PNG nor a JPEG');
  } else if (dims.width > MAX_PICTURE_SIDE || dims.height > MAX_PICTURE_SIDE) {
    faults.push(`picture cap: entry.png is ${dims.width}x${dims.height} (max ${MAX_PICTURE_SIDE}x${MAX_PICTURE_SIDE})`);
  }
  return faults;
}

// Works out a picture's pixel size from its first bytes, or null
// when the bytes are not a PNG or a JPEG. PNG carries its size in
// the IHDR chunk; JPEG carries it in the first SOF frame marker.
function readDimensions(b: Uint8Array): { width: number; height: number } | null {
  return pngDimensions(b) ?? jpegDimensions(b);
}

// PNG size lives in the IHDR chunk (bytes 16-19 width, 20-23
// height, both big-endian 32-bit), right after the 8-byte signature.
function pngDimensions(b: Uint8Array): { width: number; height: number } | null {
  if (b.length < 24) return null;
  if (!PNG_SIGNATURE.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  const view = new DataView(b.buffer, b.byteOffset, b.byteLength);
  return { width: view.getUint32(16), height: view.getUint32(20) };
}

// JPEG size lives in the first SOF frame: walk the markers from
// offset 2, skipping fill bytes, standalone markers, and whole
// segments by their declared length, until a SOF marker gives it.
function jpegDimensions(b: Uint8Array): { width: number; height: number } | null {
  const SOI = [0xff, 0xd8, 0xff];
  if (b.length < 3 || !SOI.every((v, i) => b[i] === v)) return null;
  const view = new DataView(b.buffer, b.byteOffset, b.byteLength);
  let at = 2; // past the SOI marker
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { at += 2; continue; }
    if (marker === 0xd9 || marker === 0xda) return null;
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: view.getUint16(at + 7), height: view.getUint16(at + 5) };
    }
    at += 2 + view.getUint16(at + 2);
  }
  return null;
}

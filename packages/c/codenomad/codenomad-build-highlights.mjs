// Build vendor/highlights.wasm for the vendored rune-highlights crate
// from the @pierre/highlights 0.2.0 WAT sources (Source: pierre-highlights).
// Uses the patched scripts/build.ts transformWat + system wat2wasm
// (WAT2WASM_BIN), without the Binaryen optimization passes.
// Also repairs the crate's .cargo-checksum.json entry for the rebuilt
// file (the vendor tarball ships without it; see the spec).
import { createHash } from 'node:crypto'
import { readFileSync, writeFileSync } from 'node:fs'
import path from 'node:path'

const mod = await import('./pierre-highlights/scripts/build.ts')
const sourceUrl = new URL('./pierre-highlights/src/highlights.wat', import.meta.url)
const { code } = mod.transformWat(sourceUrl)
const wasmBytes = mod.wat2wasm(sourceUrl.pathname, code)
const out = process.argv[2] || 'highlights.wasm'
writeFileSync(out, wasmBytes)
console.log(`highlights.wasm: ${wasmBytes.length} bytes -> ${out}`)

const crateDir = path.dirname(path.dirname(out))
const checksumPath = path.join(crateDir, '.cargo-checksum.json')
const checksum = JSON.parse(readFileSync(checksumPath, 'utf8'))
const rel = path.relative(crateDir, out).split(path.sep).join('/')
checksum.files[rel] = createHash('sha256').update(wasmBytes).digest('hex')
writeFileSync(checksumPath, JSON.stringify(checksum))
console.log(`checksum repaired: ${rel}`)

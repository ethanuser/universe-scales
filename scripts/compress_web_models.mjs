#!/usr/bin/env node
// Build the compressed copies of the registered GLBs that the site loads.
//
//   node scripts/compress_web_models.mjs            refresh stale or missing copies
//   node scripts/compress_web_models.mjs --force    rebuild every copy
//   node scripts/compress_web_models.mjs --check    exit 1 if any copy is stale or missing
//   node scripts/compress_web_models.mjs --only bucket.glb wine-bottle.glb
//
// The GLBs in content/visualizations/models/ stay the source of truth: their builders, the
// geometry audits, fetch_model_assets.py --verify and the Python tests all read them, and they
// must stay decoder-free. This script writes a smaller copy of each one to
// content/visualizations/models-web/ (textures as WebP at most 2048 px, geometry quantized and
// EXT_meshopt_compression packed, decoded in the browser by the vendored MeshoptDecoder) and
// records it in content/visualizations/models-web.json, keyed by the source path, as
// `{ src, bytes, sha256, source_sha256 }`. models.json is not touched (its entries must match
// the handoff entries the Python tests compare). js/experiences/models.js loads a copy only while
// its `source_sha256` equals the registry entry's `sha256`, so a rebuilt source model whose copy
// was not refreshed falls back to the original. A copy that saves under 10% is not kept; the
// manifest records it as null.
import { execFile } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { promisify } from 'node:util';

const run = promisify(execFile);
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const registryPath = path.join(root, 'content/visualizations/models.json');
const manifestPath = path.join(root, 'content/visualizations/models-web.json');
const sourceDir = 'content/visualizations/models/';
const webDir = 'content/visualizations/models-web/';
const CLI = ['--yes', '@gltf-transform/cli@4.5.1'];
const MAX_TEXTURE = 2048;
const WEBP_QUALITY = 88;
const MIN_SAVING = 0.1;
const JOBS = 6;

const args = process.argv.slice(2);
const force = args.includes('--force');
const check = args.includes('--check');
const only = args.includes('--only') ? new Set(args.slice(args.indexOf('--only') + 1).map(name => path.basename(name))) : null;

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const webPath = src => webDir + src.slice(sourceDir.length);

function readGlbJson(bytes) {
    if (bytes.readUInt32LE(0) !== 0x46546c67) throw new Error('not a GLB');
    const length = bytes.readUInt32LE(12);
    return JSON.parse(bytes.subarray(20, 20 + length).toString('utf8'));
}

async function gltf(command, input, output, extra = []) {
    await run('npx', [...CLI, command, input, output, ...extra], { maxBuffer: 64 << 20 });
}

// Every meshopt-packed buffer view must decode with the decoder the site ships.
async function checkDecodes(bytes) {
    const { MeshoptDecoder } = await import(path.join(root, 'js/vendor/three/addons/libs/meshopt_decoder.module.js'));
    await MeshoptDecoder.ready;
    const json = readGlbJson(bytes);
    const jsonLength = bytes.readUInt32LE(12);
    const binStart = 20 + jsonLength + 8;
    for (const view of json.bufferViews || []) {
        const ext = view.extensions?.EXT_meshopt_compression;
        if (!ext) continue;
        const source = bytes.subarray(binStart + (ext.byteOffset || 0), binStart + (ext.byteOffset || 0) + ext.byteLength);
        const target = new Uint8Array(ext.count * ext.byteStride);
        MeshoptDecoder.decodeGltfBuffer(target, ext.count, ext.byteStride, source, ext.mode, ext.filter || 'NONE');
    }
}

// Extensions that change how a model looks or must survive into the copy.
function lostExtensions(before, after) {
    const kept = new Set(after.extensionsUsed || []);
    return (before.extensionsUsed || []).filter(name => !kept.has(name));
}

async function compress(src) {
    const sourceBytes = readFileSync(path.join(root, src));
    const sourceJson = readGlbJson(sourceBytes);
    const work = mkdtempSync(path.join(tmpdir(), 'web-glb-'));
    try {
        let current = path.join(root, src);
        if (sourceJson.images?.length) {
            const resized = path.join(work, 'resized.glb');
            await gltf('resize', current, resized, ['--width', String(MAX_TEXTURE), '--height', String(MAX_TEXTURE)]);
            const webp = path.join(work, 'webp.glb');
            await gltf('webp', resized, webp, ['--quality', String(WEBP_QUALITY)]);
            current = webp;
        }
        const packed = path.join(work, 'packed.glb');
        await gltf('meshopt', current, packed);
        const bytes = readFileSync(packed);
        const json = readGlbJson(bytes);
        const lost = lostExtensions(sourceJson, json);
        if (lost.length) throw new Error(`${src}: lost ${lost.join(', ')}`);
        await checkDecodes(bytes);
        return { sourceBytes, bytes };
    } finally {
        rmSync(work, { recursive: true, force: true });
    }
}

const registry = JSON.parse(readFileSync(registryPath, 'utf8'));
const sources = [...new Set(registry.models.map(entry => entry.src)
    .filter(src => src?.startsWith(sourceDir) && src.endsWith('.glb')))].sort();
const manifest = existsSync(manifestPath) ? JSON.parse(readFileSync(manifestPath, 'utf8')).models : {};

function isCurrent(src) {
    const sourceSha = sha256(readFileSync(path.join(root, src)));
    if (!(src in manifest)) return false;
    const web = manifest[src];
    if (web === null) return true;
    if (web.source_sha256 !== sourceSha || web.src !== webPath(src)) return false;
    const file = path.join(root, web.src);
    return existsSync(file) && sha256(readFileSync(file)) === web.sha256;
}

const stale = sources.filter(src => (!only || only.has(path.basename(src))) && (force || !isCurrent(src)));
const webFiles = new Set(sources.map(webPath));
const orphans = existsSync(path.join(root, webDir))
    ? readdirSync(path.join(root, webDir)).map(name => webDir + name).filter(file => !webFiles.has(file)) : [];
const unregistered = Object.keys(manifest).filter(src => !sources.includes(src));

if (check) {
    for (const src of stale) console.error(`stale web copy: ${src}`);
    for (const file of [...orphans, ...unregistered]) console.error(`unregistered web copy: ${file}`);
    process.exit(stale.length || orphans.length || unregistered.length ? 1 : 0);
}

mkdirSync(path.join(root, webDir), { recursive: true });
let done = 0, failed = 0;
const queue = [...stale];
async function worker() {
    while (queue.length) {
        const src = queue.shift();
        try {
            const { sourceBytes, bytes } = await compress(src);
            const target = webPath(src);
            let web = null;
            if (bytes.length <= sourceBytes.length * (1 - MIN_SAVING)) {
                writeFileSync(path.join(root, target), bytes);
                web = { src: target, bytes: bytes.length, sha256: sha256(bytes), source_sha256: sha256(sourceBytes) };
            } else rmSync(path.join(root, target), { force: true });
            manifest[src] = web;
            done++;
            console.log(`${String(done).padStart(3)}/${stale.length} ${path.basename(src)}: `
                + `${(sourceBytes.length / 1024).toFixed(0)} KB -> ${web ? `${(bytes.length / 1024).toFixed(0)} KB` : 'kept original'}`);
        } catch (error) {
            failed++;
            console.error(`FAILED ${src}: ${error.stderr || error.message}`);
        }
    }
}
await Promise.all(Array.from({ length: JOBS }, worker));
for (const file of orphans) rmSync(path.join(root, file), { force: true });
for (const src of unregistered) delete manifest[src];
// One line per model keeps diffs readable.
const lines = Object.keys(manifest).sort().map(src => `    ${JSON.stringify(src)}: ${JSON.stringify(manifest[src])}`);
writeFileSync(manifestPath, `{\n  "generator": "scripts/compress_web_models.mjs",\n  "models": {\n${lines.join(',\n')}\n  }\n}\n`);

const sum = list => list.reduce((total, value) => total + value, 0);
const before = sum(sources.map(src => statSync(path.join(root, src)).size));
const after = sum(sources.map(src => {
    const web = manifest[src];
    return web ? web.bytes : statSync(path.join(root, src)).size;
}));
console.log(`${sources.length} registered GLBs: ${(before / 1e6).toFixed(1)} MB as sources, `
    + `${(after / 1e6).toFixed(1)} MB as served${failed ? `; ${failed} FAILED` : ''}`);
process.exit(failed ? 1 : 0);

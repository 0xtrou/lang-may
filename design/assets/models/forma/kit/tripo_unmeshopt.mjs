import fs from 'fs';
import { MeshoptDecoder } from './forma/node_modules/three/examples/jsm/libs/meshopt_decoder.module.js';
const [src, dst] = process.argv.slice(2);
await MeshoptDecoder.ready;
const data = fs.readFileSync(src);
const length = data.readUInt32LE(8);
let off = 12, js = null, binc = null;
while (off < length) {
  const cl = data.readUInt32LE(off), ct = data.readUInt32LE(off + 4);
  const chunk = data.subarray(off + 8, off + 8 + cl); off += 8 + cl;
  if (ct === 0x4E4F534A) js = JSON.parse(chunk.toString('utf8')); else if (ct === 0x004E4942) binc = chunk;
}
const out = []; let pos = 0; const newbvs = [];
const pad = () => { while (pos % 4) { out.push(Buffer.from([0])); pos++; } };
for (const bv of js.bufferViews) {
  const ext = bv.extensions && bv.extensions.EXT_meshopt_compression;
  let raw;
  if (!ext) raw = Buffer.from(binc.subarray(bv.byteOffset || 0, (bv.byteOffset || 0) + bv.byteLength));
  else {
    const src_ = new Uint8Array(binc.subarray(ext.byteOffset || 0, (ext.byteOffset || 0) + ext.byteLength));
    const dec = new Uint8Array(ext.count * ext.byteStride);
    MeshoptDecoder.decodeGltfBuffer(dec, ext.count, ext.byteStride, src_, ext.mode || 'ATTRIBUTES', ext.filter || 'NONE');
    raw = Buffer.from(dec.buffer);
  }
  pad();
  const nb = {}; for (const k of Object.keys(bv)) if (!['extensions', 'byteOffset', 'buffer'].includes(k)) nb[k] = bv[k];
  nb.buffer = 0; nb.byteOffset = pos; nb.byteLength = raw.length;
  if (ext && (ext.mode || 'ATTRIBUTES') === 'ATTRIBUTES') nb.byteStride = ext.byteStride; 
  newbvs.push(nb); out.push(raw); pos += raw.length;
}
pad();
js.bufferViews = newbvs; js.buffers = [{ byteLength: pos }];
for (const k of ['extensionsUsed', 'extensionsRequired']) if (js[k]) { js[k] = js[k].filter(e => e !== 'EXT_meshopt_compression'); if (!js[k].length) delete js[k]; }
let jb = Buffer.from(JSON.stringify(js)); while (jb.length % 4) jb = Buffer.concat([jb, Buffer.from(' ')]);
const bin = Buffer.concat(out);
const hdr = Buffer.alloc(12); hdr.writeUInt32LE(0x46546C67, 0); hdr.writeUInt32LE(2, 4); hdr.writeUInt32LE(12 + 8 + jb.length + 8 + bin.length, 8);
const c1 = Buffer.alloc(8); c1.writeUInt32LE(jb.length, 0); c1.writeUInt32LE(0x4E4F534A, 4);
const c2 = Buffer.alloc(8); c2.writeUInt32LE(bin.length, 0); c2.writeUInt32LE(0x004E4942, 4);
fs.writeFileSync(dst, Buffer.concat([hdr, c1, jb, c2, bin]));
console.log('ok', dst, bin.length);

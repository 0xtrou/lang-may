// Headless render of the standard review viewer. Called by render_asset.py; do not edit the look here.
// usage: node shot.cjs <workdir> <query-string> <out.png>
const {chromium} = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [root, query, out] = process.argv.slice(2);
const types = {'.js': 'text/javascript', '.html': 'text/html', '.glb': 'model/gltf-binary'};
const srv = http.createServer((q, s) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(path.resolve(root))) { s.writeHead(403); return s.end(); }
  fs.readFile(f, (e, b) => {
    if (e) { s.writeHead(404); return s.end(); }
    s.writeHead(200, {'Content-Type': types[path.extname(f)] || 'application/octet-stream'}); s.end(b);
  });
}).listen(0, async () => {
  const port = srv.address().port;
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader']});
  let code = 0;
  try {
    const p = await b.newPage();
    const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (/fail|error|warn/i.test(m.text())) errs.push(m.text()); });
    await p.goto(`http://localhost:${port}/viewer_standard.html?${query}`);
    await p.waitForFunction('window.done', null, {timeout: 180000});
    const u = await p.evaluate('window.shot');
    fs.writeFileSync(out, Buffer.from(u.split(',')[1], 'base64'));
    if (errs.length) console.error('page errors:', errs.join(' | '));
  } catch (e) { console.error('RENDER FAILED:', e.message); code = 2; }
  await b.close(); srv.close(); process.exit(code);
});

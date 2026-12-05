const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=process.argv[2];
const srv=http.createServer((q,s)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){s.writeHead(404);return s.end();}
s.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});s.end(b);});}).listen(8765,async()=>{
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('console',m=>console.log('console',m.text()));
await p.goto('http://localhost:8765/view.html');await p.waitForFunction('window.done',null,{timeout:60000});
const shots=await p.evaluate('window.shots');shots.forEach((u,i)=>fs.writeFileSync(path.join(root,`shot${i}.png`),Buffer.from(u.split(',')[1],'base64')));
await b.close();srv.close();});

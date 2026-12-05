const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const [root,d,ty,az,el,out,cx,cy,w,hh]=process.argv.slice(2);
const srv=http.createServer((q,s)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){s.writeHead(404);return s.end();}
s.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});s.end(b);});}).listen(8766,async()=>{
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
await p.goto(`http://localhost:8766/viewk.html?d=${d}&ty=${ty}&az=${az}&el=${el}&cx=${cx||0}&cy=${cy||0}&w=${w||900}&h=${hh||675}`);await p.waitForFunction('window.done',null,{timeout:60000});
const u=await p.evaluate('window.shot');fs.writeFileSync(path.join(root,out),Buffer.from(u.split(',')[1],'base64'));await b.close();srv.close();});

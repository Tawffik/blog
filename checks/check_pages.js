#!/usr/bin/env node
// Pre-publish check. Usage: node checks/check_pages.js URL [URL...]
// Needs node 22 and google-chrome. Exits 1 on any failure.
// Failure classes: overflow-x, tap-target (<40px on phone), console-error, dead-link, emdash, noindex (labs only).
const {spawn}=require('child_process');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const urls=process.argv.slice(2);if(!urls.length){console.error('no urls');process.exit(2)}
(async()=>{const ch=spawn('google-chrome',['--headless=new','--no-sandbox','--disable-gpu','--remote-debugging-port=9340','--user-data-dir=/tmp/chk-prof','about:blank'],{stdio:'ignore'});await sleep(4000);
let bad=0;const fail=(u,w,c,m)=>{bad++;console.log(`FAIL [${c}] ${u} @${w}: ${m}`)};
for(const url of urls)for(const w of [390,768,1440]){
const t=await (await fetch('http://127.0.0.1:9340/json/new?about:blank',{method:'PUT'})).json();const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const pend={};const errs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id])pend[m.id](m.result);if(m.method=='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.text);if(m.method=='Runtime.consoleAPICalled'&&m.params.type=='error')errs.push('console.error')};
const send=(me,p={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method:me,params:p}))});
await send('Runtime.enable');await send('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:w<500});await send('Page.navigate',{url:url+(url.includes('?')?'&':'?')+'cb='+Date.now()});await sleep(3000);
const r=await send('Runtime.evaluate',{returnByValue:true,awaitPromise:true,expression:`(async()=>{
for(const b of document.querySelectorAll('button:not(.theme):not(.menu)')){b.click();await new Promise(r=>setTimeout(r,100))}
const d=document.documentElement;const small=${w<500}?[...document.querySelectorAll('button:not(.theme):not(.menu),input[type=range]')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height<38}).length:0;
const links=[...new Set([...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.startsWith(location.origin)&&!h.includes('$'+'{')))];
return JSON.stringify({ox:d.scrollWidth-d.clientWidth,small,links,dash:document.body.innerText.includes('\\u2014'),noindex:!!document.querySelector('meta[name=robots][content*=noindex]')})})()`});
const o=JSON.parse(r.result.value);
if(o.ox>0)fail(url,w,'overflow-x',o.ox+'px');if(o.small)fail(url,w,'tap-target',o.small+' elements under 38px');if(errs.length)fail(url,w,'console-error',errs.join(','));if(o.dash)fail(url,w,'emdash','found');
if(w==1440){if(/\/labs\//.test(url)&&!o.noindex)fail(url,w,'noindex','missing');for(const l of o.links){const c=(await fetch(l,{redirect:'follow'})).status;if(c!=200)fail(url,w,'dead-link',l+' '+c)}}
ws.close()}
ch.kill();console.log(bad?`${bad} failure(s)`:'ALL CHECKS PASSED');process.exit(bad?1:0)})();

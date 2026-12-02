#!/usr/bin/env python3
"""Builds unlisted lab pages: labs/replay.html, labs/denylist.html. Data from labs/data/*.json is inlined.
Not in index/feed/sitemap. Reads no network, makes no target requests."""
import json, os
src = open('build.py').read().split('posts = []')[0]
g = {'__file__': os.path.abspath('build.py')}; exec(src, g)
CSS = '''
.lab-note{border:1px dashed #ffc53d88;background:#ffc53d12;border-radius:10px;padding:10px 14px;margin:18px 0;font-size:14px;color:var(--w)}
.ph{display:none}.isph .ph{display:block}
.ctl{border:1px solid var(--l);background:var(--p);border-radius:12px;padding:18px;margin:18px 0}
.ctl label{display:flex;justify-content:space-between;gap:12px;font:13px "IBM Plex Mono",monospace;color:var(--m);margin:10px 0 4px}
.ctl label b{color:var(--a)}input[type=range]{width:100%;accent-color:var(--a)}
.seg{display:inline-flex;border:1px solid var(--l);border-radius:8px;overflow:hidden}.seg button{background:var(--p);color:var(--m);border:0;padding:6px 14px;font:13px "IBM Plex Mono",monospace;cursor:pointer}
.seg button.on{background:var(--a);color:#fff}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.panel{border:1px solid var(--l);background:var(--p);border-radius:12px;padding:18px}
.panel h3{margin:0 0 4px;font:600 13px "IBM Plex Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--m)}
.big{font:600 38px "IBM Plex Mono",monospace}.sub{color:var(--m);font-size:13px}
.bar{height:12px;background:var(--l);border-radius:6px;position:relative;margin:10px 0 4px}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:var(--a)}
.bar u{position:absolute;top:-4px;bottom:-4px;width:2px;background:var(--t)}
.lift.pos{color:var(--c)}.lift.neg{color:var(--r)}.lift.zero{color:var(--m)}
.verdict{margin:18px 0;padding:14px 18px;border-left:3px solid var(--a);background:var(--p);border-radius:0 10px 10px 0}
table.t{width:100%;border-collapse:collapse;font:13px "IBM Plex Mono",monospace}table.t td,table.t th{padding:6px 8px;border-top:1px solid var(--l);text-align:right}table.t th:first-child,table.t td:first-child{text-align:left}
table.t th{color:var(--m);font-weight:500}
svg text{fill:var(--m);font:10.5px "IBM Plex Mono",monospace}svg .grid{stroke:var(--l)}
.tip{position:fixed;pointer-events:none;background:var(--p);border:1px solid var(--l);padding:8px 10px;border-radius:8px;font:12px "IBM Plex Mono",monospace;display:none;z-index:9;max-width:260px}
nav b{margin-right:18px}.seg button{white-space:nowrap}
@media(max-width:700px){.cols{grid-template-columns:1fr}}
'''
def page(name, title, desc, body, js, data):
    d = json.load(open(f'labs/data/{data}.json'))
    ph = d['meta'].get('placeholder', False)
    inner = (f'<style>{CSS}</style><div id=root class="{"isph" if ph else ""}"><div class="tag mono" style="margin-top:36px">LAB · DRAFT, UNLISTED</div>'
             + '<div class="lab-note ph mono">PLACEHOLDER DATA: random numbers so the layout can be reviewed. Not real results. Do not publish.</div>'
             + body + f'<script id=data type="application/json">{json.dumps(d,separators=(",",":"))}</script><div class=tip id=tip></div><script>{js}</script></div>')
    html = g['shell'](title + ' | Zero Track Lab', desc, inner)
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">', 1)
    open(f'labs/{name}.html', 'w').write(html)

REPLAY_BODY = '''
<h1 style="font-size:clamp(30px,5vw,48px)">Honest replay lab</h1>
<p class=lead>A cluster alert says "this advisory means more of the same is coming". Move the thresholds and see what it is worth. Every setting is compared with a baseline that alerts on everything, on the older data it was tuned on (train) and on newer data it never saw (holdout). 181 logic-class advisories from open-source projects, 2026.</p>
<div class=ctl>
 <label>min advisories in cluster (same project and class, last 180 days) <b id=cv></b></label><input type=range id=cs min=1 max=8 step=1 value=3>
 <label>min cluster score <b id=sv></b></label><input type=range id=sl min=1 max=4 step=0.1 value=1.8>
 <div class=sub id=def style="margin-top:8px"></div>
</div>
<div class=cols>
 <div class=panel><h3>Train</h3><div class=sub id=tn></div><div class=big id=tp></div><div class=bar><i id=tbar></i><u id=tbase></u></div><div class=sub id=tl></div></div>
 <div class=panel><h3>Holdout</h3><div class=sub id=hn></div><div class=big id=hp></div><div class=bar><i id=hbar></i><u id=hbase></u></div><div class=sub id=hl></div></div>
</div>
<div class=verdict id=verdict></div>
<h2>Every threshold, same data</h2>
<div class=panel style="overflow-x:auto"><svg id=chart width=100% height=240 role=img aria-label="Precision by score threshold, holdout versus baseline"></svg><div class=sub>Line: holdout precision at each min score (current min count). Dashed: holdout baseline. Dots are sized by alert count; small dots mean few alerts.</div></div>
<h2>How to read it</h2>
<div class=panel><p>Precision = alerts followed by a related advisory within the window, divided by alerts. Baseline = how often <em>any</em> advisory in the same period gets a follow-up. If precision is not clearly above baseline, the alert adds nothing: a high number just reflects that follow-ups are common. The bar tick marks the baseline. With under about 30 alerts the gap is inside the noise, and the lab says so.</p><p class=sub>Hits are the same project and class advisory within 90 days after. Holdout hits are cut off where the data ends, so holdout precision is biased low and this is exploratory. The 62 non-logic advisories (XSS and similar) are excluded from alerting. Data: public GitHub repository advisories. Static page, no requests to any target.</p></div>
'''
REPLAY_JS = r'''
const D=JSON.parse(document.getElementById('data').textContent),A=D.advisories,SM=Math.floor(D.meta.smax*10)/10;
const $=i=>document.getElementById(i);$('sl').max=Math.min(SM,4);
const pct=x=>x==null?'n/a':Math.round(x*100)+'%';
function stat(split,c,s){const S=A.filter(a=>a.split==split),al=S.filter(a=>a.count>=c&&a.score>=s-1e-9);
 const hit=al.filter(a=>a.hit).length;return{n:S.length,al:al.length,hit,p:al.length?hit/al.length:null,base:S.filter(a=>a.hit).length/S.length}}
function lift(st){if(st.p==null)return'<span class="lift zero">no alerts at this setting</span>';const d=Math.round((st.p-st.base)*100);
 const cls=d>=10&&st.al>=30?'pos':d<=0?'neg':'zero';return`<span class="lift ${cls}">${d>0?'+':''}${d} pts vs baseline ${pct(st.base)}</span> · ${st.hit}/${st.al} alerts hit`}
function fill(k,st){$(k+'p').textContent=pct(st.p);$(k+'bar').style.width=(st.p||0)*100+'%';$(k+'base').style.left=st.base*100+'%';
 $(k+'l').innerHTML=lift(st);$(k+'n').textContent=`${st.n} advisories, ${st.al} alerts`}
function draw(){const s=+$('sl').value,mc=+$('cs').value,XM=Math.min(SM,4);$('sv').textContent=s.toFixed(1);$('cv').textContent=mc;
 const t=stat('train',mc,s),h=stat('test',mc,s);fill('t',t);fill('h',h);
 const G=D.grid.find(g=>g.min_count==mc&&Math.abs(g.min_score-s)<1e-9);
 $('def').textContent=G?`Matches the exported grid row: train ${G.train_hits}/${G.train_alerts}, holdout ${G.test_hits}/${G.test_alerts}.`:'Free setting, computed live from the advisory list.';
 let v;if(h.p==null)v='No alerts fire on the holdout at this setting.';
 else{const d=Math.round((h.p-h.base)*100);
  v=`On unseen data this setting reaches <b>${pct(h.p)}</b> against a baseline of <b>${pct(h.base)}</b> (${d>0?'+':''}${d} points) from ${h.al} alerts. `+
  (h.al<30?'That is too few alerts to tell it apart from chance. ':'')+
  (t.p!=null&&t.p-h.p>0.15?`Train looked much better (${pct(t.p)} against a ${pct(t.base)} baseline): most of that was the high base rate in the training period, not the alert. `:'')+
  (d<10?'Not shown to beat alerting on everything.':'A gap this size deserves a closer look, still on one short period.');}
 $('verdict').innerHTML=v;
 const xs=[];for(let x=1;x<=XM+1e-9;x+=0.1)xs.push(+x.toFixed(1));
 const pts=xs.map(x=>({x,st:stat('test',mc,x)}));
 const CW=Math.max(280,$('chart').parentNode.clientWidth-36),R=CW-14;$('chart').setAttribute('viewBox',`0 0 ${CW} 240`);
 const X=x=>36+(x-1)/(XM-1)*(R-36),Y=p=>210-p*190;let g='';
 for(let p=0;p<=1.001;p+=.25)g+=`<line class=grid x1=36 x2=${R} y1=${Y(p)} y2=${Y(p)}></line><text x=0 y=${Y(p)+4}>${Math.round(p*100)}%</text>`;
 for(let x=1;x<=XM;x+=1)g+=`<text x=${X(x)-6} y=230>${x}</text>`;
 g+=`<line x1=36 x2=${R} y1=${Y(h.base)} y2=${Y(h.base)} stroke="var(--w)" stroke-dasharray="5 4"></line>`;
 const ok=pts.filter(q=>q.st.p!=null);g+=`<polyline fill=none stroke="var(--a)" stroke-width=2 points="${ok.map(q=>X(q.x)+','+Y(q.st.p)).join(' ')}"></polyline>`;
 g+=ok.map(q=>`<circle cx=${X(q.x)} cy=${Y(q.st.p)} r=${2+Math.min(6,Math.sqrt(q.st.al)/2)} fill="var(--a)" opacity=.7><title>score ${q.x}: ${pct(q.st.p)} from ${q.st.al} alerts</title></circle>`).join('');
 g+=`<line x1=${X(s)} x2=${X(s)} y1=10 y2=212 stroke="var(--t)" opacity=.5></line>`;$('chart').innerHTML=g}
$('sl').oninput=draw;$('cs').oninput=draw;window.onresize=draw;draw();
'''

DENY_BODY = '''
<h1 style="font-size:clamp(30px,5vw,48px)">Denylist drift timeline</h1>
<p class=lead>LiteLLM keeps a hand-written list of request parameters that callers may not set. New parameters keep arriving in provider code. Each row below is one sensitive-looking name: the bar runs from the commit that introduced it to the commit that added it to the list, or to the end of the data if it never was.</p>
<div class=ctl><div class=seg id=sort><button data-s=all class=on>All</button><button data-s=fixed>Added later</button><button data-s=open>Not on list</button></div></div>
<div class=cols>
 <div class=panel><h3 id=h1></h3><div class=big id=n></div><div class=sub id=nsub></div></div>
 <div class=panel><h3>Median days unguarded</h3><div class=big id=med></div><div class=sub id=medsub></div></div>
</div>
<div class=panel style="margin-top:14px;overflow-x:auto"><svg id=chart width=100% role=img aria-label="Timeline of denylist lag per parameter"></svg></div>
<div class=verdict id=verdict></div>
<h2>What this does not show</h2>
<div class=panel><p>These are names that look sensitive (they contain token, key, secret, endpoint and similar), matched in git history. Several are harmless, such as cost-per-token or a tokenizer marker. The names of parameters still missing from the list are withheld: only counts are shown. A name missing from the list is not a vulnerability, and nothing here was tested against any live system. Whether a parameter can be set from an HTTP request is a separate question this lab does not answer.</p><p class=sub id=meta></p></div>
'''
DENY_JS = r'''
const D=JSON.parse(document.getElementById('data').textContent),END=D.meta.window.split('..')[1],T1=new Date(END),DAY=864e5;
const F=D.flags.map(f=>({...f,a:new Date(f.introduced),b:f.denylist_added?new Date(f.denylist_added):T1,open:!f.denylist_added})).map(f=>({...f,days:Math.round((f.b-f.a)/DAY)}));
let so='all';const $=i=>document.getElementById(i);
const med=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[Math.floor(a.length/2)]:null};
$('meta').textContent=`Window ${D.meta.window}, repo ${D.meta.repo}. ${D.meta.watcher_summary.already_guarded_at_intro} further names were already guarded when they appeared and are not shown. Method: string match on lines added in git history of a shallow public clone; one extraction window may be truncated.`;
function draw(){document.querySelectorAll('#sort button').forEach(b=>b.classList.toggle('on',b.dataset.s==so));
 let L=F.filter(f=>so=='all'||(so=='fixed')==!f.open);
 $('h1').textContent=so=='open'?'Not on the list':so=='fixed'?'Added to list later':'Names flagged';
 $('n').textContent=L.length;$('nsub').textContent=`${F.filter(f=>!f.open).length} added later, ${F.filter(f=>f.open).length} not on the list`;
 const m=med(L.map(f=>f.days));$('med').textContent=m==null?'n/a':m+' d';
 $('medsub').textContent=L.length?`longest ${Math.max(...L.map(f=>f.days))} days. Open rows count to ${END}.`:'';
 const t0=Math.min(...F.map(f=>+f.a)),t1=+T1,RH=18,H=L.length*RH+44,Wd=Math.max(280,$('chart').parentNode.clientWidth-36),LB=Wd<500?112:190,NC=Wd<500?17:28,X=t=>LB+(t-t0)/(t1-t0||1)*(Wd-LB-14);
 let g='';let mi=0;for(let t=new Date(t0);+t<=t1;t=new Date(t.getFullYear(),t.getMonth()+1,1),mi++){const x=X(+t);g+=`<line class=grid x1=${x} x2=${x} y1=22 y2=${H-14}></line>`+((Wd>=500||mi%2==0)?`<text x=${x-9} y=14>${t.toLocaleString('en',{month:'short'})}</text>`:'')}
 L.forEach((f,i)=>{const y=34+i*RH,a=X(+f.a),b=X(+f.b);
  g+=`<text x=0 y=${y+4}>${f.param.slice(0,NC)}</text><rect x=${a} y=${y-3} width=${Math.max(2,b-a)} height=6 rx=3 fill="${f.open?'var(--r)':'var(--w)'}" opacity=${f.open?.5:.7}></rect><circle cx=${a} cy=${y} r=4 fill="var(--w)"></circle>`+(f.open?'':`<circle cx=${b} cy=${y} r=4 fill="var(--c)"></circle>`)+`<title>${f.param}: introduced ${f.introduced}, ${f.open?'not on the list at '+END:'listed '+f.denylist_added}, ${f.days} days</title>`});
 const ly=H-2,l2=LB+86;g+=`<circle cx=${LB} cy=${ly} r=4 fill="var(--w)"></circle><text x=${LB+9} y=${ly+4}>introduced</text><circle cx=${l2} cy=${ly} r=4 fill="var(--c)"></circle><text x=${l2+9} y=${ly+4}>listed</text>`;
 $('chart').setAttribute('viewBox',`0 0 ${Wd} ${H+8}`);$('chart').setAttribute('height',H+8);$('chart').innerHTML=g;
 const fx=F.filter(f=>!f.open);
 $('verdict').innerHTML=`Of the ${F.length} flagged names, <b>${fx.length}</b> were added to the list later, after a median of <b>${med(fx.map(f=>f.days))} days</b>, and <b>${F.length-fx.length}</b> are still not on it. A list written by hand follows the surface it guards.`}
$('sort').onclick=e=>{if(e.target.dataset.s){so=e.target.dataset.s;draw()}};window.onresize=draw;draw();
'''

page('replay','Honest replay lab','Move a threshold and compare a cluster alert with a baseline, on train and holdout data.',REPLAY_BODY,REPLAY_JS,'replay')
page('denylist','Denylist drift timeline','How long sensitive parameters existed in provider code before reaching a hand-written denylist.',DENY_BODY,DENY_JS,'denylist')
print('built')

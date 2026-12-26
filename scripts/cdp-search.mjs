import { spawn } from 'node:child_process';
import fs from 'node:fs';
const D = process.argv[2];
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new','--remote-debugging-port=9334',`--user-data-dir=${D}/prof`,'--no-first-run','about:blank']);
let tabs;
for (let i=0;i<40&&!tabs;i++){ await new Promise(r=>setTimeout(r,500)); tabs = await fetch('http://127.0.0.1:9334/json').then(r=>r.json()).catch(()=>null); }
const ws = new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
await new Promise(r=>ws.onopen=r);
let id=0; const pend={}; const errors=[];
ws.onmessage=(e)=>{const m=JSON.parse(e.data); if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id]} if(m.method==='Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description); if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error') errors.push(m.params.args.map(a=>a.value).join(' '));};
const cmd=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
const ev=async(x)=>(await cmd('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true})).result?.result?.value;
const sleep=(ms)=>new Promise(r=>setTimeout(r,ms));
const shot=async(f)=>{const r=await cmd('Page.captureScreenshot');fs.writeFileSync(`${D}/${f}`,Buffer.from(r.result.data,'base64'))};
// food search (top bar): suggestions, cross-country results, synonyms, filters, deep link
const type = async (q) => { await ev(`{const i=document.getElementById('gq'); i.focus(); i.value=${JSON.stringify(q)}; i.dispatchEvent(new Event('input'))}`); await sleep(400); };
const enter = async () => { await ev(`document.getElementById('gq').dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}))`); await sleep(1200); };
const res = `(()=>{const it=[...document.querySelectorAll('#list .item')];return {scope:document.getElementById('scope').textContent.trim(),n:it.length,grp:[...document.querySelectorAll('#list .grp')].slice(0,6).map(g=>g.textContent.trim()).join(' | '),top:it.slice(0,3).map(l=>l.querySelector('b').textContent+' / '+l.querySelector('.item-meta').textContent.trim()).join(' || '),pins:document.querySelectorAll('.leaflet-marker-icon').length,hash:location.hash}})()`;
for (const [name,w,h,mobile] of [['desk',1440,900,false],['mob',390,844,true]]) {
  await cmd('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile});
  await cmd('Emulation.setTouchEmulationEnabled',{enabled:mobile});
  await cmd('Page.navigate',{url:'http://localhost:4719/?s='+name}); await sleep(1500);
  await ev(`localStorage.setItem('lang','zh'); localStorage.setItem('country','DE')`);
  await cmd('Page.navigate',{url:'http://localhost:4719/?s='+name+'x#wien'}); await sleep(3000);
  if (mobile) await ev(`document.getElementById('gqBtn').click()`);
  await type('拉面');
  console.log(name,'suggest 拉面:',await ev(`[...document.querySelectorAll('#suggest li')].map(l=>l.textContent.trim().replace(/\\s+/g,' ')).join(' | ')`));
  await shot(`${name}-s-suggest.png`);
  await enter();
  console.log(name,'拉面:',JSON.stringify(await ev(res)));
  await shot(`${name}-s-ramen.png`);
  for (const q of ['饺子','schnitzel','paella','生蚝','pastel de nata','牛排','cinnamon bun','维也纳 牛排','维也纳牛排','Graz schnitzel','croissant']) {
    await type(q); await enter();
    const r = await ev(`(()=>{const it=[...document.querySelectorAll('#list .item')];const flags={};for(const l of it){const m=l.querySelector('.item-meta').textContent.match(/\\p{RI}\\p{RI}/u);if(m)flags[m[0]]=(flags[m[0]]||0)+1}return document.getElementById('scope').textContent.trim()+' :: '+JSON.stringify(flags)})()`);
    console.log(name,q+':',r);
  }
  // filters on 饺子
  await type('饺子'); await enter();
  await ev(`document.querySelector('[data-scope=city]').click()`); await sleep(800);
  console.log(name,'饺子 city(wien):',await ev(`document.getElementById('scope').textContent.trim()`));
  await ev(`document.querySelector('[data-scope=country]').click()`); await sleep(800);
  await ev(`document.querySelector('[data-mich]').click()`); await sleep(800);
  console.log(name,'饺子 michelin:',await ev(`document.getElementById('scope').textContent.trim()+' allMich='+[...document.querySelectorAll('#list .item')].every(l=>l.querySelector('.michelin'))`));
  await ev(`document.querySelector('[data-mich]').click()`); await sleep(500);
  await ev(`{const s=document.querySelector('[data-k=sort]'); s.value='count'; s.dispatchEvent(new Event('change',{bubbles:true}))}`); await sleep(800);
  console.log(name,'sort count monotone:',await ev(`(()=>{const it=[...document.querySelectorAll('#list .item')].map(l=>l.dataset.id);return it.length+' items'})()`));
  // click a result in another country
  await type('paella'); await enter();
  await ev(`document.querySelector('#list .item').click()`); await sleep(1600);
  console.log(name,'pick paella:',JSON.stringify(await ev(`({ctry:document.getElementById('ctry').value,city:document.getElementById('city').value,card:!document.getElementById('card').hidden&&document.querySelector('#card h2').textContent,search:document.getElementById('gq').value})`)));
  await shot(`${name}-s-pick.png`);
  // Escape (card first, then search)
  await ev(`document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))`); await sleep(300);
  await ev(`document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))`); await sleep(1200);
  console.log(name,'after Esc:',JSON.stringify(await ev(`({q:document.getElementById('gq').value,filters:document.getElementById('sfilters').hidden,scope:document.getElementById('scope').textContent.trim(),hash:location.hash})`)));
  // suggestion: city and guide
  if (mobile) await ev(`document.getElementById('gqBtn').click()`);
  await type('nata');
  console.log(name,'suggest nata:',await ev(`[...document.querySelectorAll('#suggest li')].map(l=>l.textContent.trim().replace(/\\s+/g,' ')).join(' | ')`));
  await ev(`[...document.querySelectorAll('#suggest li')].find(l=>l.classList.contains('sg-guide'))?.click()`); await sleep(1500);
  console.log(name,'guide pick:',JSON.stringify(await ev(`({ctry:document.getElementById('ctry').value,city:document.getElementById('city').value,scope:document.getElementById('scope').textContent.trim()})`)));
  // place names narrow the area (whole names only: 柏林 must not match 都柏林)
  for (const [hsh,q] of [['ie','都柏林 拉面'],['ie','柏林 拉面'],['de','柏林 拉面'],['de','巴伐利亚 猪肘'],['de','柏林']]) {
    await cmd('Page.navigate',{url:'http://localhost:4719/?s='+name+hsh+encodeURIComponent(q)+'#'+hsh+'/search='+encodeURIComponent(q)}); await sleep(2500);
    console.log(name,'place',hsh,q+':',await ev(`document.getElementById('scope').textContent.trim()+' :: '+[...document.querySelectorAll('#list .grp')].map(g=>g.textContent.trim()).join(' | ')`));
  }
  // deep link + EN
  await cmd('Page.navigate',{url:'http://localhost:4719/?s='+name+'d#es/search='+encodeURIComponent('海鲜饭')}); await sleep(3000);
  console.log(name,'deep link:',JSON.stringify(await ev(res)));
  await ev(`document.getElementById('lang').click()`); await sleep(600);
  console.log(name,'EN:',JSON.stringify(await ev(`({scope:document.getElementById('scope').textContent.trim(),f:document.getElementById('sfilters').textContent.replace(/\\s+/g,' ').trim(),ph:document.getElementById('gq').placeholder})`)));
  await shot(`${name}-s-en.png`);
  await ev(`document.getElementById('lang').click()`); await sleep(300);
}
console.log('errors:',errors);
ws.close(); chrome.kill();

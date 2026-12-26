import { spawn } from 'node:child_process';
import fs from 'node:fs';
const D = process.argv[2];
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new','--remote-debugging-port=9333',`--user-data-dir=${D}/prof`,'--no-first-run','about:blank']);
let tabs;
for (let i=0;i<40&&!tabs;i++){ await new Promise(r=>setTimeout(r,500)); tabs = await fetch('http://127.0.0.1:9333/json').then(r=>r.json()).catch(()=>null); }
const ws = new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
await new Promise(r=>ws.onopen=r);
let id=0; const pend={}; const errors=[];
ws.onmessage=(e)=>{const m=JSON.parse(e.data); if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id]} if(m.method==='Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description); if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error') errors.push(m.params.args.map(a=>a.value).join(' '));};
const cmd=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
const ev=async(x)=>(await cmd('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true})).result?.result?.value;
const sleep=(ms)=>new Promise(r=>setTimeout(r,ms));
const shot=async(f)=>{const r=await cmd('Page.captureScreenshot');fs.writeFileSync(`${D}/${f}`,Buffer.from(r.result.data,'base64'))};
await cmd('Runtime.enable'); await cmd('Page.enable');
const counts=`({pins:document.querySelectorAll('.pin').length,bubbles:document.querySelectorAll('.bubble').length,scope:document.getElementById('scope').textContent})`;
for (const [name,w,h,mobile] of [['desk',1440,900,false],['mob',390,844,true]]) {
  await cmd('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile});
  await cmd('Emulation.setTouchEmulationEnabled',{enabled:mobile});
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name}); await sleep(1500);
  await ev(`localStorage.setItem('lang','zh'); localStorage.setItem('country','DE')`);
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'x'}); await sleep(3000);
  console.log(name,'NRW:',JSON.stringify(await ev(counts)));
  await shot(`${name}-nrw.png`);
  // fly to Düsseldorf via select
  await ev(`{const c=document.getElementById('city'); c.value='duesseldorf'; c.dispatchEvent(new Event('change'))}`); await sleep(2000);
  console.log(name,'Düsseldorf:',JSON.stringify(await ev(counts)), await ev('location.hash'));
  // search across NRW, click result -> card at zoom>=16 (unclustered)
  if (mobile) await ev(`document.getElementById('listToggle').click()`);
  await ev(`{const q=document.getElementById('q'); q.value='猪肘'; q.dispatchEvent(new Event('input'))}`); await sleep(400);
  console.log(name,'search 猪肘:',await ev(`[...document.querySelectorAll('#list .item b')].map(b=>b.textContent).join(' | ')`));
  await ev(`document.querySelector('#list .item').click()`); await sleep(1500);
  console.log(name,'card:',await ev(`!document.getElementById('card').hidden && document.querySelector('#card h2').textContent`));
  await shot(`${name}-card.png`);
  // click a visible marker
  await ev(`{const q=document.getElementById('q'); q.value=''; q.dispatchEvent(new Event('input'))}`); await sleep(300);
  await ev(`document.querySelector('.leaflet-marker-icon .pin').closest('.leaflet-marker-icon').click()`); await sleep(1200);
  console.log(name,'marker card:',await ev(`!document.getElementById('card').hidden && document.querySelector('#card h2').textContent`));
  // language switch
  await ev(`document.getElementById('lang').click()`); await sleep(500);
  console.log(name,'EN:',JSON.stringify(await ev(`({btn:document.getElementById('lang').textContent,title:document.getElementById('brandTitle').textContent,scope:document.getElementById('scope').textContent,chip:document.querySelector('.chip').textContent,card:document.getElementById('card').hidden?null:document.querySelector('#card .card-cat').textContent+' | '+document.querySelector('#card .dishes').textContent.slice(0,60)})`)));
  await shot(`${name}-en.png`);
  await ev(`document.getElementById('lang').click()`); await sleep(300);
  // chip filter
  await ev(`document.querySelector('[data-cat=bar]').click()`); await sleep(400);
  console.log(name,'bar only:',JSON.stringify(await ev(counts)));
  // France: #paris switches the country, search croissant, open a card, EN, then back to Germany
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'fr#paris'}); await sleep(3000);
  const fr=`({title:document.getElementById('brandTitle').textContent,doc:document.title,on:document.getElementById('ctry').selectedOptions[0]?.textContent,city:document.getElementById('city').value,opts:document.getElementById('city').options.length,chips:[...document.querySelectorAll('.chip')].map(c=>c.dataset.cat).join(','),credits:document.getElementById('credits').textContent.slice(0,40),...${counts}})`;
  console.log(name,'FR #paris:',JSON.stringify(await ev(fr)));
  await shot(`${name}-paris.png`);
  if (mobile) await ev(`document.getElementById('listToggle').click()`);
  await ev(`{const q=document.getElementById('q'); q.value='croissant'; q.dispatchEvent(new Event('input'))}`); await sleep(400);
  console.log(name,'search croissant:',await ev(`document.getElementById('scope').textContent+' :: '+[...document.querySelectorAll('#list .item-meta')].slice(0,5).map(b=>b.textContent).join(' | ')`));
  await ev(`document.querySelector('#list .item').click()`); await sleep(1500);
  console.log(name,'FR card:',await ev(`!document.getElementById('card').hidden && document.querySelector('#card h2').textContent+' | '+document.querySelector('#card .card-cat').textContent`));
  await ev(`{const q=document.getElementById('q'); q.value=''; q.dispatchEvent(new Event('input'))}`);
  await ev(`document.getElementById('lang').click()`); await sleep(500);
  console.log(name,'FR EN:',JSON.stringify(await ev(fr)));
  await ev(`document.getElementById('lang').click()`); await sleep(300);
  // more countries: #roma switches to Italy; local category chip + guide
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'it#roma'}); await sleep(3000);
  console.log(name,'IT #roma:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`), await ev(`document.querySelector('[data-cat=local]')?.textContent`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'es#madrid'}); await sleep(3000);
  console.log(name,'ES #madrid:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'nl#amsterdam'}); await sleep(3000);
  console.log(name,'NL #amsterdam:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'be#bruxelles'}); await sleep(3000);
  console.log(name,'BE #bruxelles:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'at#wien'}); await sleep(3000);
  console.log(name,'AT #wien:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'ch#zuerich'}); await sleep(3000);
  console.log(name,'CH #zuerich:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'pt#lisboa'}); await sleep(3000);
  console.log(name,'PT #lisboa:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'cz#praha'}); await sleep(3000);
  console.log(name,'CZ #praha:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'hu#budapest'}); await sleep(3000);
  console.log(name,'HU #budapest:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'dk#kobenhavn'}); await sleep(3000);
  console.log(name,'DK #kobenhavn:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'se#stockholm'}); await sleep(3000);
  console.log(name,'SE #stockholm:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'gr#athina'}); await sleep(3000);
  console.log(name,'GR #athina:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'pl#warszawa'}); await sleep(3000);
  console.log(name,'PL #warszawa:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'no#oslo'}); await sleep(3000);
  console.log(name,'NO #oslo:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'tr#istanbul'}); await sleep(3000);
  console.log(name,'TR #istanbul:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'hr#zagreb'}); await sleep(3000);
  console.log(name,'HR #zagreb:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'fi#helsinki'}); await sleep(3000);
  console.log(name,'FI #helsinki:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'si#ljubljana'}); await sleep(3000);
  console.log(name,'SI #ljubljana:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'gb#london'}); await sleep(3000);
  console.log(name,'GB #london:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'ie#dublin'}); await sleep(3000);
  console.log(name,'IE #dublin:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'rs#beograd'}); await sleep(3000);
  console.log(name,'RS #beograd:',JSON.stringify(await ev(fr)), await ev(`[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / ')`));
  await shot(`${name}-roma.png`);
  // city must-eat guide: #lyon, tap quenelle, list filters, tap again clears
  await cmd('Page.navigate',{url:'http://localhost:4719/?m='+name+'g#lyon'}); await sleep(3000);
  if (mobile) await ev(`document.getElementById('listToggle').click()`);
  const g=`({shown:!document.getElementById('guide').hidden,chips:[...document.querySelectorAll('.gchip')].map(c=>c.textContent.trim()).join(' / '),scope:document.getElementById('scope').textContent,items:document.querySelectorAll('#list .item').length})`;
  console.log(name,'guide lyon:',JSON.stringify(await ev(g)));
  await ev(`[...document.querySelectorAll('.gchip')].find(c=>c.textContent.includes('Quenelle')).click()`); await sleep(1200);
  console.log(name,'guide quenelle:',JSON.stringify(await ev(g)), await ev(`[...document.querySelectorAll('#list .item b')].map(b=>b.textContent).join(' | ')`));
  await shot(`${name}-guide.png`);
  await ev(`document.querySelector('.gclear').click()`); await sleep(500);
  console.log(name,'guide cleared:',JSON.stringify(await ev(g)));
  await ev(`{const c=document.getElementById('ctry'); c.value='DE'; c.dispatchEvent(new Event('change'))}`); await sleep(1500);
  console.log(name,'back to DE:',JSON.stringify(await ev(fr)), await ev('location.hash'));
}
console.log('errors:',errors);
ws.close(); chrome.kill();

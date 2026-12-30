// node gesamt_test.js SEITENORDNER BILDORDNER (Playwright)
const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const [,,Z,X]=process.argv;
const attr=()=>{window.__db={};window.claude={use:async()=>({doc:p=>({set:async d=>{window.__db[p]=d}}),collection:k=>({limit:()=>({onSnapshot:f=>f({docs:k==='marken-menschen'?[{id:'5988-5988',data:()=>({korrigieren:false,text:'heller',fertig:true,antwort:'Haare heller'})}]:[]})})})})}};
for(const [n,o] of [['handy',{...devices['iPhone 14'],colorScheme:'dark'}],['pc',{viewport:{width:1300,height:900},colorScheme:'dark'}],['hell',{viewport:{width:760,height:900},colorScheme:'light'}]]){
const c=await b.newContext(o);await c.addInitScript(attr);const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('requestfailed',r=>console.log('FAIL',r.url()));
await p.goto('file://'+Z+'/index.html');await p.waitForFunction(()=>[...document.querySelectorAll('.k img')].every(i=>i.naturalWidth===512),null,{timeout:20000});await p.screenshot({path:X+'/'+n+'1.png'});
await p.locator('.k .m').nth(4).click();await p.locator('.k .b').nth(9).click();await p.fill('#no','Hut größer');await p.click('#ch button:nth-child(5)');await p.waitForTimeout(200);await p.screenshot({path:X+'/'+n+'2.png'});
await p.click('#wei');await p.click('#zu');await p.locator('.ab').first().click();console.log(n,await p.textContent('#st'),await p.evaluate(()=>JSON.stringify(window.__db)));
await p.selectOption('#ber','zahlen');await p.waitForTimeout(700);const z=await p.locator('.k').count();await p.fill('#su','nian');await p.waitForTimeout(500);const s=await p.locator('.k b').allTextContents();await p.fill('#su','');await p.click('#nur');await p.waitForTimeout(400);
console.log('Zahlen',z,'Suche',s.slice(0,6).join(','),'markiert',await p.locator('.k').count(),'Überbreite',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
if(n==='pc'){await p.click('#nur');let g=0;for(const v of await p.evaluate(()=>D.map(b=>b.id))){await p.selectOption('#ber',v);await p.waitForFunction(()=>[...document.querySelectorAll('.k img')].every(i=>i.naturalWidth===512),null,{timeout:30000});g+=await p.locator('.k').count()}console.log('Bilder gesamt',g)}
await c.close()}await b.close()})()

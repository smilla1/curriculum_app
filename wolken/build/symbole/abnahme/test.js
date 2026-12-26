const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 14'],colorScheme:'dark'});
await c.addInitScript(()=>{window.__db={};window.claude={use:async n=>({doc:p=>({set:async d=>{window.__db[p]=d}}),collection:k=>({limit:()=>({onSnapshot:f=>f({docs:k=='marken'?[{id:'w002',data:()=>({passt:false,notiz:'aus db'})}]:[]})})})})}});
const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('requestfailed',r=>console.log('FAIL',r.url()));
await p.goto('file://'+process.argv[2]+'/index.html');await p.waitForTimeout(600);
await p.locator('.k .m').nth(0).tap();await p.locator('.k .b').nth(9).tap();await p.fill('#no','Test');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/t2.png'});
await p.tap('#wei');console.log(await p.textContent('#dt'));await p.tap('#zu');await p.locator('.ab').first().tap();
console.log(await p.evaluate(()=>JSON.stringify(window.__db)),await p.textContent('#st'));
await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:'/tmp/t1.png'});await p.tap('#nur');console.log(await p.evaluate(()=>[...document.querySelectorAll(".k img")].filter(i=>i.naturalWidth==512).length));console.log(await p.locator('.k:visible').count(),await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
await b.close()})()

const {chromium}=require('playwright');const M=require('./plano.json');const q=process.argv.slice(2).map(Number);
(async()=>{const b=await chromium.launch();const f=(q.length?q:M.map((_,i)=>i)).slice();
await Promise.all([1,2,3,4].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/video.html');await p.evaluate(()=>document.fonts.load('80px Anton'));
let i;while((i=f.shift())!==undefined){await p.evaluate(m=>go(m),M[i]);await p.screenshot({path:`ov/${String(i).padStart(4,'0')}.png`,omitBackground:true})}}));await b.close()})()

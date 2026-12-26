const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/t.html');
await p.evaluate(async m=>{await document.fonts.load('80px Anton');go(m)},require('./meta.json'));await p.waitForTimeout(300);await p.screenshot({path:'teste.png'});await b.close()})()

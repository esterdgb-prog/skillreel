// uso: node textos.js <pasta-saida> [quadro ...]   -> f_XXXX.png (frente) e b_XXXX.png (atrás da pessoa)
const {chromium}=require('playwright');const [,,dir,...q]=process.argv;
(async()=>{const b=await chromium.launch();const url='file://'+__dirname+'/textos.html';
 const abre=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto(url);
  await p.evaluate(()=>Promise.all([document.fonts.load('80px Anton'),document.fonts.load('80px PopB')]));return p};
 const ps=await Promise.all([1,2,3,4].map(abre));
 let fila=[];const qs=q.length?q.map(Number):[...Array(956).keys()];
 for(const n of qs)for(const k of [0,1])if(await ps[0].evaluate(([t,k])=>ativo(t,k),[n/30,k]))fila.push([n,k]);
 await Promise.all(ps.map(async p=>{let j;while(j=fila.shift()){const [n,k]=j;await p.evaluate(([t,k])=>desenha(t,k),[n/30,k]);
  await p.screenshot({path:`${dir}/${k?'b':'f'}_${String(n).padStart(4,'0')}.png`,omitBackground:true});}}));
 await b.close()})();

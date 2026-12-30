const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
['meta','sources','ch1','ch2','ch3','ch45','formulas','teachers','glossary','transcript','textbook','quiz','quiz_extra','homework','a4'].forEach(f=>{ try{ vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx); }catch(e){ console.log('LOAD ERR',f,e.message);} });
const CHAPS=[['ch1',ctx.KB_CH1],['ch2',ctx.KB_CH2],['ch3',ctx.KB_CH3],['ch4',ctx.KB_CH4],['ch5',ctx.KB_CH5]].filter(x=>x[1]);
let total=0;
for(const [k,c] of CHAPS){
  let n=0;
  console.log('\n===== '+k+' '+c.title+' =====');
  (c.sections||[]).forEach(s=>{
    console.log(' 【'+s.title+'】 ('+s.level+')');
    (s.points||[]).forEach(p=>{ n++; total++; console.log('    - '+p.title+'  ['+p.level+']'); });
  });
  console.log('  小节数:'+(c.sections||[]).length+'  知识点:'+n);
}
console.log('\n知识点总计:',total);

const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
['meta','sources','ch1','ch2','ch3','ch45','formulas','teachers','glossary','transcript','textbook','quiz','quiz_extra','homework','a4'].forEach(f=>{try{vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx);}catch(e){console.log('ERR',f,e.message);}});
const CH=[['ch1',ctx.KB_CH1],['ch2',ctx.KB_CH2],['ch3',ctx.KB_CH3],['ch4',ctx.KB_CH4],['ch5',ctx.KB_CH5]];
CH.forEach(([id,c])=>{
  if(!c){console.log(id,'MISSING');return;}
  const secs=(c.sections||[]).map(s=>({t:s.title, level:s.level, pts:(s.points||[]).length}));
  let pts=0, figs=(c.figures||[]).length;
  secs.forEach(s=>pts+=s.pts);
  console.log('\n==',id,c.title,'objective=',!!c.objective,'figures=',figs,'sections=',secs.length,'points=',pts);
  secs.forEach(s=>console.log('  -',s.level,'|',s.t,'(',s.pts,'点)'));
});

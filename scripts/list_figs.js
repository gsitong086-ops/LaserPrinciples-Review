const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
['ch1','ch2','ch3','ch45'].forEach(f=>vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx));
const CH=[['ch1',ctx.KB_CH1],['ch2',ctx.KB_CH2],['ch3',ctx.KB_CH3],['ch4',ctx.KB_CH4],['ch5',ctx.KB_CH5]];
CH.forEach(([id,c])=>{
  if(!c)return;
  console.log('\n==',id);
  (c.figures||[]).forEach(f=>{
    const exist=fs.existsSync(f.src);
    console.log(' ', exist?'✓':'✗', f.src, '|', f.title, '|', f.source||'');
  });
});

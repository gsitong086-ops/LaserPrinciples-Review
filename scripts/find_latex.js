const fs=require('fs');
const files=['ch1','ch2','ch3','ch45','formulas','quiz','homework','glossary','teachers','transcript','textbook','a4'];
const re=/\\(frac|alpha|beta|gamma|Delta|nu|lambda|sqrt|pi|tau|mu|theta|omega|rho|sigma|infty|cdot|times|geq|leq|phi|eta|kappa|chi|psi|varepsilon)\b/g;
let total=0;
files.forEach(f=>{
  const p='js/'+f+'.js';
  if(!fs.existsSync(p))return;
  const s=fs.readFileSync(p,'utf8');
  const hits=[...s.matchAll(re)];
  if(hits.length){ total+=hits.length;
    console.log('===',f,hits.length);
    hits.slice(0,8).forEach(m=>{
      const i=m.index; console.log('  …'+s.slice(Math.max(0,i-25),i+25).replace(/\n/g,' ')+'…');
    });
  }
});
console.log('TOTAL',total);

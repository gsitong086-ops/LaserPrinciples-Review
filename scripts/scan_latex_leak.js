const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..');
const files=['ch1','ch2','ch3','ch45','quiz','homework','glossary','teachers','a4','sources','transcript','textbook'];
const cmds=/\\(frac|sqrt|mathrm|sum|int|left|right|alpha|beta|gamma|Delta|delta|nu|lambda|tau|mu|theta|omega|rho|sigma|pi|infty|cdot|times|geq|leq|exp|text|left|begin)\b/g;
let total=0;
files.forEach(f=>{
  const txt=fs.readFileSync(path.join(root,'js',f+'.js'),'utf8');
  txt.split(/\n/).forEach((line,i)=>{
    if(line.includes('"latex"'))return; // latex 字段正常
    const hits=line.match(cmds);
    if(hits){total++;console.log(`[${f}:${i+1}] ${hits.join(',')} :: ${line.trim().slice(0,120)}`);}
  });
});
console.log('=== 正文裸LaTeX行数:',total);
// 扫描可能的 LaTeX 包裹残留 $...$ 或 \( \)
files.forEach(f=>{
  const txt=fs.readFileSync(path.join(root,'js',f+'.js'),'utf8');
  if(/\$[^$]+\$|\\\(|\\\)/.test(txt)) console.log('行内定界符残留:',f);
});

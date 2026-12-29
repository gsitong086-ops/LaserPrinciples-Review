const fs=require('fs'),vm=require('vm'),path=require('path');
const root=path.join(__dirname,'..');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
const files=['ch1','ch2','ch3','ch45','formulas','quiz','homework','glossary','teachers','a4','sources','transcript','textbook'];
files.forEach(f=>{try{vm.runInContext(fs.readFileSync(path.join(root,'js',f+'.js'),'utf8'),ctx)}catch(e){}});
// 收集所有文本字段
const texts=[];
function walk(o,depth){
  if(depth>6)return;
  if(typeof o==='string'){texts.push(o);return;}
  if(Array.isArray(o)){o.forEach(x=>walk(x,depth+1));return;}
  if(o&&typeof o==='object'){Object.values(o).forEach(x=>walk(x,depth+1));}
}
[ctx.KB_CH1,ctx.KB_CH2,ctx.KB_CH3,ctx.KB_CH4,ctx.KB_CH5,ctx.KB_FORMULAS,ctx.KB_QUIZ,ctx.KB_HOMEWORK,ctx.KB_GLOSSARY,ctx.KB_TEACHERS,ctx.KB_A4].forEach(x=>walk(x,0));
const blob=texts.join('\n');
// 1) 下划线标识符
const tok={};
let m; const re=/[A-Za-z\u0370-\u03FF]_[A-Za-z0-9]+/g;
while((m=re.exec(blob))){tok[m[0]]=(tok[m[0]]||0)+1;}
console.log('=== ASCII 下划线标识（按出现次数）===');
Object.entries(tok).sort((a,b)=>b[1]-a[1]).forEach(([k,v])=>console.log(v,k));
// 2) 裸 LaTeX 命令（非 formulas.latex 字段）
const latex={};
const re2=/\\(frac|sqrt|alpha|beta|gamma|Delta|delta|nu|lambda|tau|mu|theta|omega|rho|sigma|pi|infty|cdot|times|geq|leq|mathrm|exp|left|right|sum|int|cdot|times)\b/g;
while((m=re2.exec(blob))){latex[m[0]]=(latex[m[0]]||0)+1;}
console.log('=== 裸 LaTeX 命令 ===', JSON.stringify(latex));
// 3) Unicode 上下标字符统计
const sub=blob.match(/[₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₔₕₖₗₘₙₚₛₜ]/g)||[];
const sup=blob.match(/[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻ]/g)||[];
console.log('=== Unicode 下标字符数',sub.length,'上标字符数',sup.length);

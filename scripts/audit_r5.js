const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
['meta','sources','ch1','ch2','ch3','ch45','formulas','teachers','glossary','transcript','textbook','quiz','quiz_extra','homework','a4'].forEach(f=>{ try{ vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx); }catch(e){ console.log('LOAD ERR',f,e.message);} });

// 1) 收集可见文本（排除 formulas.latex 这类专供 KaTeX 的字段）
const CHAPS=[ctx.KB_CH1,ctx.KB_CH2,ctx.KB_CH3,ctx.KB_CH4,ctx.KB_CH5].filter(Boolean);
const visible=[];
function walk(o,path){
  if(o==null)return;
  if(typeof o==='string'){ visible.push(path+': '+o); return; }
  if(Array.isArray(o)){ o.forEach((x,i)=>walk(x,path+'['+i+']')); return; }
  if(typeof o==='object'){ Object.keys(o).forEach(k=>{ if(k==='latex')return; walk(o[k],path+'.'+k); }); }
}
CHAPS.forEach(c=>walk(c,'CH'));
walk(ctx.KB_FORMULAS,'F');
walk(ctx.KB_QUIZ||[],'Q'); walk(ctx.KB_QUIZ_EXTRA||[],'QX');
walk(ctx.KB_HOMEWORK,'HW'); walk(ctx.KB_A4,'A4');
walk(ctx.KB_GLOSSARY,'G'); walk(ctx.KB_TEACHERS,'T');

const leakRe=/\\(frac|alpha|beta|gamma|Delta|nu|lambda|sqrt|pi|tau|mu|theta|omega|rho|sigma|infty|cdot|times|geq|leq|phi|eta|kappa|chi|psi|varepsilon|mathrm|sqrt|left|right|exp|text)\b/g;
const leaks=[];
visible.forEach(s=>{ const m=s.match(leakRe); if(m) leaks.push(s.slice(0,90)+'  => '+[...new Set(m)].join(',')); });
console.log('【可见文本 LaTeX 泄漏】',leaks.length); leaks.slice(0,30).forEach(x=>console.log('  '+x));

// 2) 题库重复（按题干归一化）
const q=(ctx.KB_QUIZ||[]).concat(ctx.KB_QUIZ_EXTRA||[]);
const norm=t=>String(t||'').replace(/\s+/g,'').toLowerCase();
const seen={},dup=[];
q.forEach(x=>{ const k=norm(x.question); if(seen[k])dup.push(x.id+' ~ '+seen[k]); else seen[k]=x.id; });
console.log('\n【题库】总数',q.length,' 重复题干:',dup.length); dup.forEach(d=>console.log('  重复 '+d));

// 3) 公式 latex 括号平衡与裸多字符下标
const F=ctx.KB_FORMULAS||[];
let fbad=[];
F.forEach(f=>{ const t=f.latex||''; if((t.match(/\{/g)||[]).length!==(t.match(/\}/g)||[]).length) fbad.push(f.id+' 括号不平衡');
  const bare=t.match(/_\{[a-z]{2,}\}/g); if(bare&&!/mathrm/.test(t)) fbad.push(f.id+' 裸多字符下标 '+bare.join(',')); });
console.log('\n【公式】',F.length,' 问题:',fbad.length); fbad.forEach(x=>console.log('  '+x));

// 4) 作业配图现状
const hw=ctx.KB_HOMEWORK||{items:[]};
console.log('\n【作业】',hw.items.length,' 配图字段:',hw.items.map(h=>h.figures?h.figures.length:0).join(','));

// 5) 知识点计数
let tot=0; CHAPS.forEach(c=>{ let n=0;(c.sections||[]).forEach(s=>(s.points||[]).forEach(()=>n++)); tot+=n; console.log('  '+c.id+' 知识点 '+n); });
console.log('知识点总计',tot);

// 6) undefined/NaN
const all=JSON.stringify({q,CHAPS,F:ctx.KB_FORMULAS,HW:ctx.KB_HOMEWORK});
console.log('\n【undefined/NaN】',(all.match(/undefined|NaN/g)||[]).length);

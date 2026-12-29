const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
['meta','ch1','ch2','ch3','ch45','formulas','quiz','quiz_extra','glossary','teachers','transcript','textbook','sources','homework','a4'].forEach(f=>{
  try{ vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx); }catch(e){ console.log('ERR',f,e.message); }
});
const CH=[ctx.KB_CH1,ctx.KB_CH2,ctx.KB_CH3,ctx.KB_CH4,ctx.KB_CH5].filter(Boolean);
let pts=0, figs=0;
CH.forEach(c=>{ (c.sections||[]).forEach(s=>{ pts+=(s.points||[]).length; }); figs+=(c.figures||[]).length; });
const q=(ctx.KB_QUIZ||[]).concat(ctx.KB_QUIZ_EXTRA||[]), hw=ctx.KB_HOMEWORK||{};
const byType={}, byCh={};
q.forEach(x=>{byType[x.type]=(byType[x.type]||0)+1; byCh[x.chapter]=(byCh[x.chapter]||0)+1;});
const qMiss=q.filter(x=>!x.answer||!x.analysis||!x.ref).map(x=>x.id);
const hwItems=hw.items||[];
const hMiss=hwItems.filter(x=>!x.answer).map(x=>x.no);
console.log('章节',CH.length,'知识点',pts,'图',figs,'公式',(ctx.KB_FORMULAS||[]).length,'题库',q.length,'作业',hwItems.length,'概念',(ctx.KB_GLOSSARY||[]).length,'重点',(ctx.KB_TEACHERS||[]).length,'录音',(ctx.KB_TRANSCRIPT&&ctx.KB_TRANSCRIPT.segments?ctx.KB_TRANSCRIPT.segments.length:0),'教材',(ctx.KB_TEXTBOOK||[]).length);
console.log('题型',JSON.stringify(byType));
console.log('章节分布',JSON.stringify(byCh));
console.log('题缺答案/解析/依据',qMiss.length, qMiss.join(','));
console.log('作业缺答案',hMiss.length, hMiss.join(','));
// 公式源码泄漏扫描（剔除 F.latex 源码字段，只扫用户可见文本）
const F=(ctx.KB_FORMULAS||[]).map(function(f){var r={};for(var k in f){if(k!=='latex')r[k]=f[k];}return r;});
const all=JSON.stringify({q,hw,CH,F,G:ctx.KB_GLOSSARY,T:ctx.KB_TEACHERS,A:ctx.KB_A4||[]});
const leak=[...all.matchAll(/\\(frac|alpha|beta|gamma|Delta|nu|lambda|sqrt|pi|tau|mu|theta|omega|rho|sigma|infty|cdot|times|geq|leq|cdot|phi|eta|kappa|chi|psi|varepsilon)\b/g)].map(m=>m[0]);
console.log('LaTeX命令泄漏', leak.length, [...new Set(leak)].join(','));
console.log('undefined/NaN', (all.match(/undefined|NaN/g)||[]).length);

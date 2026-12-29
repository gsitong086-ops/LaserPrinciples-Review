const fs=require('fs'),vm=require('vm');
const ctx={console}; ctx.window=ctx; vm.createContext(ctx);
const order=['meta','sources','ch1','ch2','ch3','ch45','formulas','teachers','glossary','transcript','textbook','quiz','quiz_extra','homework','a4'];
order.forEach(f=>{ try{ vm.runInContext(fs.readFileSync('js/'+f+'.js','utf8'),ctx); }catch(e){ console.log('LOAD ERR',f,e.message);} });

const q=(ctx.KB_QUIZ||[]).concat(ctx.KB_QUIZ_EXTRA||[]);
const TYPES=['单项选择题','多项选择题','填空题','名词解释','简答题','计算题','综合分析题'];
const CH=['ch1','ch2','ch3','ch4','ch5'];
const req=['id','type','chapter','topic','question','answer','analysis','ref'];
let bad=[];
q.forEach(x=>{
  req.forEach(k=>{ if(x[k]==null||x[k]==='') bad.push(x.id+':缺'+k); });
  if(!TYPES.includes(x.type)) bad.push(x.id+':题型'+x.type);
  if(!CH.includes(x.chapter)) bad.push(x.id+':章节'+x.chapter);
  if(/单项选择|多项选择/.test(x.type)&&(!Array.isArray(x.options)||!x.options.length)) bad.push(x.id+':选项空');
});
console.log('题库总数',q.length);
const bt={},bc={}; q.forEach(x=>{bt[x.type]=(bt[x.type]||0)+1;bc[x.chapter]=(bc[x.chapter]||0)+1;});
console.log('题型',JSON.stringify(bt));
console.log('章节',JSON.stringify(bc));
console.log('字段问题',bad.length,bad.slice(0,20).join(' | '));

// 作业
const hw=ctx.KB_HOMEWORK||{items:[]};
console.log('作业数',hw.items.length);
const hb=[]; hw.items.forEach(x=>{ if(!x.answer) hb.push(x.no); });
console.log('作业缺答案',hb.length,hb.join(','));

// 图片存在性
const CHAP=[ctx.KB_CH1,ctx.KB_CH2,ctx.KB_CH3,ctx.KB_CH4,ctx.KB_CH5].filter(Boolean);
let figs=[];
CHAP.forEach(c=>{(c.figures||[]).forEach(f=>figs.push(f.src));});
const missing=figs.filter(s=>!fs.existsSync(s));
console.log('图',figs.length,'缺失',missing.length,missing.join(','));

// 公式字段
const F=ctx.KB_FORMULAS||[];
const fbad=F.filter(f=>!f.latex||!f.expr||!/\\/.test(f.latex)).map(f=>f.id);
console.log('公式',F.length,'字段/LaTeX问题',fbad.join(','));

// 表达式纯文本泄漏扫描
const all=JSON.stringify({q,hw:hw,CH,F,G:ctx.KB_GLOSSARY,T:ctx.KB_TEACHERS,A:ctx.KB_A4||[]});
const leak=[...all.matchAll(/\\(frac|alpha|beta|gamma|Delta|nu|lambda|sqrt|pi|tau|mu|theta|omega|rho|sigma|infty|cdot|times|geq|leq|phi|eta|kappa|chi|psi|varepsilon)\b/g)].map(m=>m[0]);
console.log('LaTeX泄漏',leak.length,[...new Set(leak)].join(','));
console.log('undefined/NaN',(all.match(/undefined|NaN/g)||[]).length);

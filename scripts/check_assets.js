const fs = require('fs'), path = require('path');
let missing = [];
const html = fs.readFileSync('index.html', 'utf8');
const refs = [...html.matchAll(/(?:src|href)="([^"]+)"/g)].map(m => m[1])
  .filter(u => !u.startsWith('data:') && !u.startsWith('http'));
refs.forEach(u => { const p = u.split('?')[0]; if (p && !fs.existsSync(p)) missing.push(u); });
const app = fs.readFileSync('js/app.js', 'utf8');
[...app.matchAll(/docs\/[^"]+/g)].forEach(m => { if (!fs.existsSync(m[0])) missing.push(m[0]); });
const css = fs.readFileSync('vendor/katex/katex.min.css', 'utf8');
[...css.matchAll(/url\(([^)]+)\)/g)].forEach(m => {
  const f = m[1].replace(/["']/g, '');
  if (!f.includes('fonts/')) return;
  if (!fs.existsSync(path.join('vendor/katex', f))) missing.push('katex font ' + f);
});
['ch1', 'ch2', 'ch3', 'ch45', 'homework'].forEach(f => {
  const j = fs.readFileSync('js/' + f + '.js', 'utf8');
  [...j.matchAll(/assets\/img\/[^"']+/g)].forEach(m => { if (!fs.existsSync(m[0])) missing.push(m[0]); });
});
console.log('index 引用资源数', refs.length, '缺失:', missing.length);
missing.forEach(m => console.log('  缺', m));

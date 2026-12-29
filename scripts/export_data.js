// 把站点内联 JS 数据序列化为 JSON，供本地生成 DOCX 使用（不提交到公开仓库）
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.join(__dirname, '..');
const ctx = { window: {}, console };
vm.createContext(ctx);

const files = ['ch1', 'ch2', 'ch3', 'ch45', 'formulas', 'glossary', 'teachers',
  'sources', 'textbook', 'transcript', 'meta', 'homework', 'a4', 'quiz', 'quiz_extra'];
files.forEach(f => {
  vm.runInContext(fs.readFileSync(path.join(root, 'js', f + '.js'), 'utf8'), ctx);
});

const w = ctx.window;
const data = {
  chapters: [w.KB_CH1, w.KB_CH2, w.KB_CH3, w.KB_CH4, w.KB_CH5],
  formulas: w.KB_FORMULAS || [],
  glossary: w.KB_GLOSSARY || [],
  teachers: w.KB_TEACHERS || [],
  textbook: w.KB_TEXTBOOK || [],
  transcript: w.KB_TRANSCRIPT || { meta: {}, segments: [] },
  homework: w.KB_HOMEWORK || { items: [] },
  a4: w.KB_A4 || null,
  quiz: (w.KB_QUIZ || []).concat(w.KB_QUIZ_EXTRA || []),
  meta: w.KB_META || {}
};

const outDir = path.join(root, 'output');
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, '_data.json'), JSON.stringify(data, null, 1), 'utf8');

let points = 0;
data.chapters.forEach(ch => (ch.sections || []).forEach(s => points += (s.points || []).length));
console.log('chapters', data.chapters.length, 'points', points,
  'formulas', data.formulas.length, 'quiz', data.quiz.length,
  'hw', data.homework.items.length, 'glossary', data.glossary.length);

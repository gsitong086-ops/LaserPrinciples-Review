/* 激光原理基础 · 开卷复习系统 前端逻辑（纯本地，无外部服务） */
(function () {
  "use strict";

  // ---------- 数据聚合 ----------
  var CHAPTERS = [window.KB_CH1, window.KB_CH2, window.KB_CH3, window.KB_CH4, window.KB_CH5];
  var FORMULAS = window.KB_FORMULAS || [];
  var TEACHERS = window.KB_TEACHERS || [];
  var GLOSSARY = window.KB_GLOSSARY || [];
  var SOURCES = window.KB_SOURCES || [];
  var TRANSCRIPT = window.KB_TRANSCRIPT || { meta: {}, chapters: [], segments: [] };
  var TEXTBOOK = window.KB_TEXTBOOK || [];
  var HOMEWORK = window.KB_HOMEWORK || { file: "", note: "", items: [] };

  var POINTS = [];
  CHAPTERS.forEach(function (ch) {
    (ch.sections || []).forEach(function (sec) {
      (sec.points || []).forEach(function (p) {
        POINTS.push(Object.assign({}, p, {
          chapterId: ch.id, chapterNo: ch.no, chapterTitle: ch.title,
          sectionId: sec.id, sectionTitle: sec.title, level: p.level || sec.level
        }));
      });
    });
  });
  function pointById(id) { return POINTS.find(function (p) { return p.id === id; }); }

  // ---------- 本地持久化 ----------
  var LS_KEY = "laser_review_v1";
  var state = { favs: [], mastered: [], notes: {}, mistakes: [], recent: [], theme: "light" };
  try {
    var saved = JSON.parse(localStorage.getItem(LS_KEY) || "null");
    if (saved) state = Object.assign(state, saved);
  } catch (e) { /* 损坏则重置 */ }
  function save() { localStorage.setItem(LS_KEY, JSON.stringify(state)); }
  save();

  // ---------- 工具 ----------
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function escapeReg(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  function highlight(text, kw) {
    var t = esc(text);
    if (!kw) return t;
    kw.split(/\s+/).filter(Boolean).forEach(function (k) {
      var re = new RegExp("(" + escapeReg(esc(k)) + ")", "gi");
      t = t.replace(re, "<mark>$1</mark>");
    });
    return t;
  }
  function fmtSources(srcs) {
    if (!srcs || !srcs.length) return "";
    return '<div class="src">来源：' + srcs.map(function (s) {
      return esc(s.type) + "·" + esc(s.file) + (s.loc ? "（" + esc(s.loc) + "）" : "");
    }).join("；") + "</div>";
  }
  function addRecent(id) {
    state.recent = [id].concat(state.recent.filter(function (x) { return x !== id; })).slice(0, 8);
    save();
  }

  // ---------- 主题 ----------
  function applyTheme() {
    document.documentElement.setAttribute("data-theme", state.theme);
    var lbl = state.theme === "dark" ? "☀️ 浅色" : "🌙 深色";
    var t1 = document.getElementById("themeToggle"), t2 = document.getElementById("themeToggleTop");
    if (t1) t1.textContent = lbl; if (t2) t2.textContent = lbl;
  }
  function toggleTheme() { state.theme = state.theme === "dark" ? "light" : "dark"; save(); applyTheme(); }

  // ---------- 视图路由 ----------
  var current = "home";
  var content = document.getElementById("content");

  function nav(view) {
    current = view;
    document.querySelectorAll(".nav-item").forEach(function (b) { b.classList.toggle("active", b.dataset.view === view); });
    document.getElementById("sidebar").classList.remove("open");
    render();
  }

  // ---------- 渲染：首页 ----------
  function renderHome() {
    var totalPoints = POINTS.length;
    var mastered = state.mastered.length;
    var favs = state.favs.length;
    var review = totalPoints - mastered;
    var teacherCount = TEACHERS.length;
    var formulaCount = FORMULAS.length;

    var recent = state.recent.map(pointById).filter(Boolean);
    var recentHtml = recent.length
      ? recent.map(function (p) { return '<div class="result" data-point="' + p.id + '"><div class="point-title">' + esc(p.title) + '</div><div class="src">' + esc(p.chapterTitle) + " · " + esc(p.sectionTitle) + "</div></div>"; }).join("")
      : '<div class="empty">暂无最近查看，去知识库浏览后会自动记录。</div>';

    var hot = GLOSSARY.slice(0, 8).map(function (g) {
      return '<span class="chip" data-g="' + esc(g.term) + '">' + esc(g.term) + "</span>";
    }).join("");

    content.innerHTML =
      '<h1>' + esc(KB_META.name) + ' · 复习总览</h1>' +
      '<div class="grid stat-grid">' +
        '<div class="card stat"><div class="num">' + CHAPTERS.length + '</div><div class="lbl">章节数量</div></div>' +
        '<div class="card stat"><div class="num">' + totalPoints + '</div><div class="lbl">已整理知识点</div></div>' +
        '<div class="card stat"><div class="num">' + teacherCount + '</div><div class="lbl">老师重点条目</div></div>' +
        '<div class="card stat"><div class="num">' + formulaCount + '</div><div class="lbl">收录公式</div></div>' +
        '<div class="card stat"><div class="num">' + mastered + '</div><div class="lbl">已掌握</div></div>' +
        '<div class="card stat"><div class="num">' + Math.max(0, review) + '</div><div class="lbl">待复习</div></div>' +
      "</div>" +
      '<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:14px;">' +
        '<div class="card"><h3>考试规则（来自课堂录音）</h3><div class="src">' + esc(KB_META.exam.source) + '</div>' +
          '<ul>' + KB_META.exam.allowed.map(function (x) { return "<li>可带：" + esc(x) + "</li>"; }).join("") +
          KB_META.exam.forbidden.map(function (x) { return "<li>不可带：" + esc(x) + "</li>"; }).join("") + "</ul>" +
          '<div>' + KB_META.exam.score.map(function (s) { return '<span class="chip">' + esc(s.type) + " " + esc(s.weight) + "</span>"; }).join("") + "</div>" +
        "</div>" +
        '<div class="card"><h3>高频概念快捷入口</h3><div>' + hot + "</div>" +
          '<h3 style="margin-top:14px;">最近查看</h3>' + recentHtml +
        "</div>" +
      "</div>" +
      '<div class="card" style="margin-top:14px;"><h3>复习建议</h3><ul>' + KB_META.exam.advice.map(function (a) { return "<li>" + esc(a) + "</li>"; }).join("") + "</ul></div>";

    content.querySelectorAll("[data-point]").forEach(function (n) { n.onclick = function () { openPoint(n.dataset.point); }; });
    content.querySelectorAll("[data-g]").forEach(function (n) { n.onclick = function () { doSearch(n.dataset.g, "knowledge"); }; });
  }

  // ---------- 渲染：知识库 ----------
  function pointActions(p) {
    var fav = state.favs.includes(p.id), mas = state.mastered.includes(p.id);
    return '<div class="actions">' +
      '<button class="btn-ghost" data-act="fav" data-id="' + p.id + '">' + (fav ? "⭐ 已收藏" : "☆ 收藏") + "</button>" +
      '<button class="btn-ghost" data-act="master" data-id="' + p.id + '">' + (mas ? "✅ 已掌握" : "标记掌握") + "</button>" +
      '<button class="btn-ghost" data-act="note" data-id="' + p.id + '">📝 笔记</button>' +
      '<button class="btn-ghost" data-act="jump" data-id="' + p.id + '">🔗 定位</button>' +
      "</div>";
  }
  function pointHtml(p, kw) {
    var h = '<div class="point" id="pt-' + p.id + '">' +
      '<div class="point-head"><div><span class="point-title">' + highlight(p.title, kw) + "</span> " +
      '<span class="badge">' + esc(p.level || "") + "</span></div>" +
      '<div class="src">' + esc(p.chapterTitle) + " · " + esc(p.sectionTitle) + "</div></div>" +
      '<div class="point-body">';
    if (p.definition) h += '<div class="def">' + highlight(p.definition, kw) + "</div>";
    if (p.bullets && p.bullets.length) h += "<ul>" + p.bullets.map(function (b) { return "<li>" + highlight(b, kw) + "</li>"; }).join("") + "</ul>";
    if (p.relations && p.relations.length) h += "<div class='src'>关联：" + p.relations.map(esc).join("；") + "</div>";
    if (p.pitfalls && p.pitfalls.length) h += '<div class="pitfall">⚠️ 易错：' + p.pitfalls.map(function (x) { return highlight(x, kw); }).join("；") + "</div>";
    h += fmtSources(p.sources);
    h += pointActions(p);
    var note = state.notes[p.id];
    if (note) h += '<div class="def" style="margin-top:8px;">📒 个人笔记：' + esc(note) + "</div>";
    h += "</div></div>";
    return h;
  }

  function renderKnowledge(kw) {
    kw = kw || "";
    var html = '<h1>章节知识库</h1><div class="toolbar"><input id="kbFilter" placeholder="在本知识库内筛选知识点…" value="' + esc(kw) + '"></div>';
    CHAPTERS.forEach(function (ch) {
      var pts = POINTS.filter(function (p) { return p.chapterId === ch.id; });
      var note = "";
      html += '<details class="chapter-card card" open><summary class="chapter-head"><span>第' + ch.no + "章 " + esc(ch.title) + "</span><span class='badge'>" + pts.length + " 点</span></summary>";
      if (ch.objective) html += '<div class="src" style="margin:6px 0;">教学要求：' + esc(ch.objective) + "</div>";
      var sections = ch.sections || [];
      sections.forEach(function (sec) {
        var secPts = pts.filter(function (p) { return p.sectionId === sec.id; });
        html += '<details open><summary>' + esc(sec.title) + ' <span class="badge">' + esc(sec.level || "") + "</span></summary>";
        secPts.forEach(function (p) { html += pointHtml(p, kw); });
        html += "</details>";
      });
      html += "</details>";
    });
    content.innerHTML = html;
    var kbFilter = document.getElementById("kbFilter");
    kbFilter.oninput = function () {
      var q = kbFilter.value.trim();
      document.querySelectorAll(".point").forEach(function (p) {
        p.style.display = (!q || p.textContent.toLowerCase().indexOf(q.toLowerCase()) >= 0) ? "" : "none";
      });
    };
    bindPointActions(content);
  }

  function openPoint(id) {
    nav("knowledge");
    var p = pointById(id);
    if (!p) return;
    addRecent(id);
    var node = document.getElementById("pt-" + id);
    if (node) { node.scrollIntoView({ behavior: "smooth", block: "center" }); node.style.outline = "2px solid var(--accent)"; setTimeout(function () { node.style.outline = ""; }, 1600); }
  }

  function bindPointActions(scope) {
    scope.querySelectorAll("[data-act]").forEach(function (b) {
      b.onclick = function () {
        var id = b.dataset.id, act = b.dataset.act, p = pointById(id);
        if (!p) return;
        if (act === "fav") {
          var i = state.favs.indexOf(id); i >= 0 ? state.favs.splice(i, 1) : state.favs.push(id); save();
        } else if (act === "master") {
          var j = state.mastered.indexOf(id); j >= 0 ? state.mastered.splice(j, 1) : state.mastered.push(id); save();
        } else if (act === "note") {
          var cur = state.notes[id] || "";
          var v = prompt("个人笔记（保存在本机浏览器）：", cur);
          if (v != null) { if (v.trim()) state.notes[id] = v.trim(); else delete state.notes[id]; save(); }
        } else if (act === "jump") { openPoint(id); }
        render();
      };
    });
  }

  // ---------- 搜索 ----------
  function buildIndex() {
    var idx = [];
    POINTS.forEach(function (p) {
      idx.push({ type: "知识点", id: p.id, title: p.title, text: [p.definition, (p.bullets || []).join(" "), (p.pitfalls || []).join(" ")].join(" "), chapter: p.chapterTitle, source: p.sources, point: p });
    });
    FORMULAS.forEach(function (f) {
      idx.push({ type: "公式", id: f.id, title: f.name, text: [f.expr, f.symbols.map(function (s) { return s.s + " " + s.m; }).join(" "), f.meaning, f.condition].join(" "), chapter: chapterOfFormula(f), source: f.source, formula: f });
    });
    GLOSSARY.forEach(function (g) {
      idx.push({ type: "概念", id: g.term, title: g.term, text: g.def, chapter: chapterOf(g.chapter), source: [], glossary: g });
    });
    TEACHERS.forEach(function (t) {
      idx.push({ type: "老师重点", id: t.id, title: t.category + "：" + t.text.slice(0, 20), text: t.text, chapter: chapterOf(t.chapter), source: [{ type: "录音", file: t.source, loc: t.ts }], teacher: t });
    });
    TRANSCRIPT.segments.forEach(function (s, i) {
      idx.push({ type: "录音转写", id: "tx" + i, title: "录音 " + s.ts, text: s.text, chapter: "课堂录音", source: [{ type: "录音", file: TRANSCRIPT.meta.title, loc: s.ts }], tx: s });
    });
    TEXTBOOK.forEach(function (b) {
      idx.push({ type: "教材", id: b.id, title: b.title, text: b.text, chapter: b.chapterTitle, source: [{ type: "教材", file: "《激光原理及应用》第四版 陈家璧", loc: "p" + b.page }], tb: b });
    });
    HOMEWORK.items.forEach(function (h) {
      idx.push({ type: "作业题", id: "hw" + h.no, title: "作业" + h.no + "（" + h.type + "）", text: h.text, chapter: chapterOf(h.chapter), source: [{ type: "作业", file: HOMEWORK.file, loc: "课堂作业" }], hw: h });
    });
    return idx;
  }
  function chapterOf(cid) { var c = CHAPTERS.find(function (x) { return x.id === cid; }); return c ? c.title : "其他"; }
  function chapterOfFormula(f) { return chapterOf(f.chapter); }
  var INDEX = buildIndex();

  function tokenize(q) {
    var parts = q.toLowerCase().split(/[\s,，。、；;：:？?！!（）()/]+/).filter(Boolean);
    var grams = [];
    parts.forEach(function (k) {
      if (k.length > 1) {
        grams.push(k);
        for (var i = 0; i < k.length - 1; i++) grams.push(k.slice(i, i + 2));
      } else {
        grams.push(k);
      }
    });
    return Array.from(new Set(grams));
  }
  function searchIndex(q, filters) {
    if (!q) return [];
    var kws = tokenize(q);
    var res = [];
    INDEX.forEach(function (it) {
      if (filters && filters.chapter && filters.chapter !== "all" && it.chapter !== chapterTitleOf(filters.chapter)) return;
      if (filters && filters.type && filters.type !== "all" && it.type !== filters.type) return;
      var norm = function (s) { return s.replace(/\s+/g, ""); };
      var title = norm(it.title.toLowerCase()), hay = norm(it.title + " " + it.text).toLowerCase();
      var score = 0;
      kws.forEach(function (k) {
        k = norm(k);
        if (k.length < 2) { if (hay.indexOf(k) >= 0) score += 1; return; }
        if (title.indexOf(k) >= 0) score += 3;
        else if (hay.indexOf(k) >= 0) score += 1;
      });
      if (score > 0) res.push({ it: it, score: score });
    });
    res.sort(function (a, b) { return b.score - a.score; });
    return res.slice(0, 60);
  }
  function chapterTitleOf(id) { var c = CHAPTERS.find(function (x) { return x.id === id; }); return c ? c.title : id; }

  function renderSearch(preQ) {
    var q = preQ || "";
    var typeOpts = ["all", "知识点", "教材", "公式", "概念", "老师重点", "作业题", "录音转写"].map(function (t) { return '<option value="' + t + '">' + (t === "all" ? "全部来源" : t) + "</option>"; }).join("");
    var chapOpts = ["all"].concat(CHAPTERS.map(function (c) { return c.id; })).map(function (id) {
      return '<option value="' + id + '">' + (id === "all" ? "全部章节" : "第" + CHAPTERS.find(function (x) { return x.id === id; }).no + "章 " + chapterOf(id)) + "</option>";
    }).join("");

    content.innerHTML = '<h1>全局搜索</h1>' +
      '<div class="toolbar"><input id="q" placeholder="关键词 / 概念 / 公式名 / 章节" value="' + esc(q) + '">' +
      '<select id="fType">' + typeOpts + "</select><select id=\"fChap\">" + chapOpts + "</select></div>" +
      '<div id="srResults"></div>';

    var qInput = document.getElementById("q"), fType = document.getElementById("fType"), fChap = document.getElementById("fChap");
    function run() {
      var filters = { type: fType.value, chapter: fChap.value };
      var res = searchIndex(qInput.value.trim(), filters);
      var box = document.getElementById("srResults");
      if (!qInput.value.trim()) { box.innerHTML = '<div class="empty">输入关键词开始检索（支持子串模糊匹配，可按章节与来源类型筛选）。</div>'; return; }
      if (!res.length) { box.innerHTML = '<div class="empty">未检索到匹配内容。可更换关键词，或检查筛选条件。</div>'; return; }
      box.innerHTML = res.map(function (r) {
        var it = r.it;
        return '<div class="result" data-id="' + esc(it.id) + '" data-type="' + esc(it.type) + '">' +
          '<div class="point-title">[' + esc(it.type) + "] " + highlight(it.title, qInput.value) + "</div>" +
          '<div class="src">' + esc(it.chapter) + "</div>" +
          '<div>' + highlight(it.text.slice(0, 160), qInput.value) + (it.text.length > 160 ? "…" : "") + "</div>" +
          fmtSources(it.source) + "</div>";
      }).join("");
      box.querySelectorAll(".result").forEach(function (n) {
        n.onclick = function () {
          var id = n.dataset.id, type = n.dataset.type;
          if (type === "知识点") openPoint(id);
          else if (type === "公式") nav("formulas"), setTimeout(function () { var f = document.getElementById("f-" + id); if (f) f.scrollIntoView({ block: "center" }); }, 50);
          else if (type === "老师重点") nav("teacher");
          else if (type === "录音转写") nav("sources");
          else if (type === "教材" || type === "作业题") nav("knowledge");
          else nav("quick");
        };
      });
    }
    qInput.oninput = run; fType.onchange = run; fChap.onchange = run;
    if (q) run();
  }

  // ---------- 老师重点 ----------
  function renderTeacher() {
    var cats = ["考试提示", "强调重点", "反复讲解", "课堂例题", "易错点", "补充知识", "了解", "复习建议"];
    var html = '<h1>老师课堂重点</h1><div class="src">仅收录录音逐字稿与两份知识点整理中可核实的内容；“明确”为录音原话/直接表述，“归纳”为据资料整理。</div>';
    cats.forEach(function (c) {
      var items = TEACHERS.filter(function (t) { return t.category === c; });
      if (!items.length) return;
      html += '<h2>' + esc(c) + "</h2>";
      items.forEach(function (t) {
        var conf = t.confidence === "direct" ? '<span class="badge master">明确</span>' : '<span class="badge warn">归纳</span>';
        html += '<div class="point"><div class="point-head"><div class="point-title">' + esc(t.text) + "</div>" + conf + "</div>" +
          '<div class="src">' + esc(chapterOf(t.chapter)) + (t.ts ? " · 录音 " + esc(t.ts) : "") + " · " + esc(t.source) + "</div></div>";
      });
    });
    content.innerHTML = html;
  }

  // ---------- 公式速查 ----------
  function renderFormulas() {
    content.innerHTML = '<h1>公式速查</h1><div class="toolbar"><input id="fSearch" placeholder="按公式名/符号/含义搜索…"></div><div id="fList"></div>';
    var box = document.getElementById("fList");
    function draw(q) {
      var list = FORMULAS.filter(function (f) {
        if (!q) return true;
        return (f.name + f.expr + f.meaning + f.symbols.map(function (s) { return s.s + s.m; }).join(" ")).toLowerCase().indexOf(q.toLowerCase()) >= 0;
      });
      box.innerHTML = list.map(function (f) {
        return '<div class="point" id="f-' + f.id + '"><div class="point-head"><div class="point-title">' + esc(f.name) + "</div><span class='badge'>" + esc(chapterOf(f.chapter)) + "</span></div>" +
          '<div class="formula">' + esc(f.expr) + "</div>" +
          "<ul>" + f.symbols.map(function (s) { return "<li><b>" + esc(s.s) + "</b>：" + esc(s.m) + "</li>"; }).join("") + "</ul>" +
          (f.condition ? "<div class='src'>适用条件：" + esc(f.condition) + "</div>" : "") +
          (f.unit ? "<div class='src'>单位：" + esc(f.unit) + "</div>" : "") +
          (f.meaning ? "<div>" + esc(f.meaning) + "</div>" : "") +
          (f.derivation ? "<div class='src'>推导：" + esc(f.derivation) + "</div>" : "") +
          fmtSources(f.source) + "</div>";
      }).join("") || '<div class="empty">无匹配公式。</div>';
    }
    document.getElementById("fSearch").oninput = function () { draw(this.value.trim()); };
    draw("");
  }

  // ---------- 答题助手 ----------
  function renderAssistant() {
    content.innerHTML = '<h1>开卷考试答题助手</h1>' +
      '<div class="src">基于本机课程知识库检索相关条目与原始依据；不调用外部 AI，资料依据不足时会明确提示，不凭空编写结论。</div>' +
      '<div class="toolbar"><input id="aq" placeholder="输入题目，如：为什么四能级系统阈值更低？ / 调Q原理 / 纵模间隔计算" style="flex:1;">' +
      '<select id="aqType"><option>名词解释</option><option>简答题</option><option>论述题</option><option>计算题</option><option>原理分析题</option><option>综合应用题</option></select>' +
      '<button class="btn-ghost" id="aqBtn">检索并整理</button></div><div id="aqOut"></div>';

    function run() {
      var q = document.getElementById("aq").value.trim();
      var type = document.getElementById("aqType").value;
      var out = document.getElementById("aqOut");
      if (!q) { out.innerHTML = '<div class="empty">请先输入题目。</div>'; return; }
      var res = searchIndex(q, null).slice(0, 8);
      if (!res.length || res[0].score < 2) {
        out.innerHTML = '<div class="answer-box">⚠️ 本机知识库中未检索到足够依据，请回到原始资料（课件/课本/录音）核对后再作答。<div class="src">题目：' + esc(q) + "</div></div>";
        return;
      }
      var ev = res.map(function (r) {
        var it = r.it;
        return '<div class="evidence"><div class="point-title">[' + esc(it.type) + "] " + esc(it.title) + "</div>" +
          "<div>" + esc(it.text.slice(0, 220)) + "</div>" + fmtSources(it.source) + "</div>";
      }).join("");
      var points = res.filter(function (r) { return r.it.type === "知识点"; }).map(function (r) { return r.it.point; });
      var ans = "<h3>可参考的作答要点</h3><ul>" + points.slice(0, 5).map(function (p) {
        var lines = [];
        if (p.definition) lines.push(p.definition);
        (p.bullets || []).slice(0, 3).forEach(function (b) { lines.push(b); });
        return "<li><b>" + esc(p.title) + "</b>：" + lines.map(esc).join("；") + "</li>";
      }).join("") + "</ul>";
      out.innerHTML = '<div class="answer-box"><div class="src">题型：' + esc(type) + " ｜ 题目：" + esc(q) + "</div>" + ans +
        '<h3>资料依据（点击可定位）</h3>' + ev +
        '<div class="src" style="margin-top:8px;">提示：以上要点均来自本机资料；计算类题目请另核对公式速查与课件原件符号，简答/论述需结合分值展开完整原理。</div></div>';
      out.querySelectorAll(".evidence").forEach(function (n, i) {
        var r = res[i]; if (r && r.it.type === "知识点") n.style.cursor = "pointer", n.onclick = function () { openPoint(r.it.id); };
      });
    }
    document.getElementById("aqBtn").onclick = run;
    document.getElementById("aq").onkeydown = function (e) { if (e.key === "Enter") run(); };
  }

  // ---------- 资料中心 ----------
  function renderSources() {
    var byType = {};
    SOURCES.forEach(function (s) { (byType[s.type] = byType[s.type] || []).push(s); });
    var html = '<h1>原始资料中心</h1><div class="src">资料清单来自实际扫描本地课程目录；未提取到文本或不支持的格式已在状态中说明。</div>';
    Object.keys(byType).forEach(function (t) {
      html += '<h2>' + esc(t) + "（" + byType[t].length + "）</h2><table><tr><th>文件</th><th>大小/字数</th><th>处理状态</th><th>说明</th></tr>";
      byType[t].forEach(function (s) {
        html += "<tr><td>" + esc(s.file) + "</td><td>" + (s.char_count ? "文本 " + s.char_count : (s.size ? Math.round(s.size / 1024) + " KB" : "—")) + "</td><td>" + esc(s.status) + "</td><td>" + esc(s.reason || "—") + "</td></tr>";
      });
      html += "</table>";
    });
    html += '<h2>课堂作业题目</h2><div class="src">' + esc(HOMEWORK.file) + "：" + esc(HOMEWORK.note) + "</div>";
    HOMEWORK.items.forEach(function (h) {
      html += '<div class="point"><div class="point-head"><div class="point-title">作业' + h.no + "（" + esc(h.type) + "）</div><span class='badge'>" + esc(chapterOf(h.chapter)) + "</span></div><div>" + esc(h.text) + "</div></div>";
    });
    html += '<h2>教材章节索引（《激光原理及应用》第四版 陈家璧）</h2><div class="src">下列为课程覆盖的第 1–5 章小节与教材页码，搜索教材条目时可据此翻到对应页核对原文与公式。</div>';
    var tbByCh = {};
    TEXTBOOK.forEach(function (b) { (tbByCh[b.chapter] = tbByCh[b.chapter] || []).push(b); });
    CHAPTERS.forEach(function (c) {
      var arr = tbByCh[c.id] || [];
      if (!arr.length) return;
      html += '<details class="chapter-card"><summary>第' + c.no + "章 " + esc(c.title) + "（" + arr.length + " 节）</summary><ul>" +
        arr.map(function (b) { return "<li>" + esc(b.title) + ' <span class="src">p' + b.page + "</span></li>"; }).join("") + "</ul></details>";
    });
    html += '<h2>课堂录音逐字稿（含时间戳）</h2><div class="src">标题：' + esc(TRANSCRIPT.meta.title) + " ｜ " + esc(TRANSCRIPT.meta.date) + " ｜ 时长 " + esc(TRANSCRIPT.meta.duration) + "</div>";
    TRANSCRIPT.segments.forEach(function (s) {
      html += '<div class="tx-seg"><span class="tx-ts">' + esc(s.ts) + "</span><div>" + esc(s.text) + "</div></div>";
    });
    content.innerHTML = html;
  }

  // ---------- 考前速查 ----------
  function renderQuick() {
    var html = '<h1>考前速查（紧凑模式）</h1>';
    html += '<h2>核心概念</h2><table><tr><th>术语</th><th>定义</th></tr>' +
      GLOSSARY.map(function (g) { return "<tr><td><b>" + esc(g.term) + "</b></td><td>" + esc(g.def) + "</td></tr>"; }).join("") + "</table>";
    html += '<h2>高频公式</h2><div class="formula">' + FORMULAS.map(function (f) { return "<b>" + esc(f.name) + "</b>：" + esc(f.expr); }).join("<br>") + "</div>";
    html += '<h2>老师强调与易错</h2><ul>' + TEACHERS.filter(function (t) { return ["强调重点", "易错点", "考试提示", "复习建议"].indexOf(t.category) >= 0; }).map(function (t) { return "<li>[" + esc(t.category) + "] " + esc(t.text) + (t.ts ? "（" + esc(t.ts) + "）" : "") + "</li>"; }).join("") + "</ul>";
    html += '<h2>章节索引</h2><ul>' + CHAPTERS.map(function (c) { return "<li><b>第" + c.no + "章 " + esc(c.title) + "</b>：" + (c.sections || []).map(function (s) { return esc(s.title); }).join("、") + "</li>"; }).join("") + "</ul>";
    content.innerHTML = html;
  }

  // ---------- 我的复习 ----------
  function renderReview() {
    var mastered = state.mastered, favs = state.favs;
    var byCh = CHAPTERS.map(function (c) {
      var pts = POINTS.filter(function (p) { return p.chapterId === c.id; });
      var m = pts.filter(function (p) { return mastered.includes(p.id); }).length;
      return { c: c, total: pts.length, m: m };
    });
    var html = '<h1>我的复习</h1>';
    html += '<div class="grid stat-grid">' +
      '<div class="card stat"><div class="num">' + favs.length + '</div><div class="lbl">收藏</div></div>' +
      '<div class="card stat"><div class="num">' + mastered.length + '</div><div class="lbl">已掌握</div></div>' +
      '<div class="card stat"><div class="num">' + Math.max(0, POINTS.length - mastered.length) + '</div><div class="lbl">待复习</div></div>' +
      '<div class="card stat"><div class="num">' + Object.keys(state.notes).length + '</div><div class="lbl">个人笔记</div></div>' +
      '<div class="card stat"><div class="num">' + state.mistakes.length + '</div><div class="lbl">错题记录</div></div></div>';
    html += '<h2>各章掌握进度</h2><table><tr><th>章节</th><th>掌握/总数</th><th>进度</th></tr>' +
      byCh.map(function (x) {
        var pct = x.total ? Math.round(x.m / x.total * 100) : 0;
        return "<tr><td>" + esc(x.c.title) + "</td><td>" + x.m + "/" + x.total + "</td><td>" + pct + "%</td></tr>";
      }).join("") + "</table>";

    html += '<h2>收藏的知识点</h2>' + (favs.map(function (id) { var p = pointById(id); return p ? '<div class="result" data-point="' + p.id + '"><div class="point-title">' + esc(p.title) + '</div><div class="src">' + esc(p.chapterTitle) + "</div></div>" : ""; }).join("") || '<div class="empty">暂无收藏。</div>');
    html += '<h2>个人笔记</h2>' + Object.keys(state.notes).map(function (id) { var p = pointById(id); return '<div class="point"><div class="point-title">' + esc(p ? p.title : id) + '</div><div>' + esc(state.notes[id]) + "</div></div>"; }).join("") || '<div class="empty">暂无笔记。</div>';
    html += '<h2>错题记录</h2><div class="toolbar"><input id="mq" placeholder="题目"><input id="ma" placeholder="备注/错误原因"><button class="btn-ghost" id="mAdd">添加</button></div><div id="mList"></div>';
    html += '<h2>数据管理</h2><div class="actions"><button class="btn-ghost" id="expBtn">导出复习数据 (JSON)</button><button class="btn-ghost" id="impBtn">导入/恢复数据</button><input type="file" id="impFile" accept="application/json" hidden></div>';
    content.innerHTML = html;

    content.querySelectorAll("[data-point]").forEach(function (n) { n.onclick = function () { openPoint(n.dataset.point); }; });

    function drawMistakes() {
      var box = document.getElementById("mList");
      box.innerHTML = state.mistakes.map(function (m, i) {
        return '<div class="point"><div class="point-title">Q：' + esc(m.q) + '</div><div>' + esc(m.a || "") + '</div><div class="src">' + esc(m.ts) + ' <button class="btn-ghost" data-m="'+i+'">删除</button></div></div>';
      }).join("") || '<div class="empty">暂无错题。</div>';
      box.querySelectorAll("[data-m]").forEach(function (b) { b.onclick = function () { state.mistakes.splice(+b.dataset.m, 1); save(); drawMistakes(); }; });
    }
    drawMistakes();
    document.getElementById("mAdd").onclick = function () {
      var q = document.getElementById("mq").value.trim(), a = document.getElementById("ma").value.trim();
      if (!q) return;
      state.mistakes.push({ q: q, a: a, ts: new Date().toLocaleString() }); save(); drawMistakes();
      document.getElementById("mq").value = ""; document.getElementById("ma").value = "";
    };
    document.getElementById("expBtn").onclick = function () {
      var blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "激光原理复习数据.json"; a.click();
    };
    document.getElementById("impBtn").onclick = function () { document.getElementById("impFile").click(); };
    document.getElementById("impFile").onchange = function (e) {
      var f = e.target.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        try { var d = JSON.parse(r.result); state = Object.assign(state, d); save(); render(); } catch (err) { alert("文件格式不正确，恢复失败。"); }
      };
      r.readAsText(f, "utf-8");
    };
  }

  // ---------- 总渲染 ----------
  function render() {
    switch (current) {
      case "home": renderHome(); break;
      case "knowledge": renderKnowledge(); break;
      case "search": renderSearch(); break;
      case "teacher": renderTeacher(); break;
      case "formulas": renderFormulas(); break;
      case "assistant": renderAssistant(); break;
      case "sources": renderSources(); break;
      case "quick": renderQuick(); break;
      case "review": renderReview(); break;
      default: renderHome();
    }
  }

  // ---------- 事件绑定 ----------
  document.querySelectorAll(".nav-item").forEach(function (b) { b.onclick = function () { nav(b.dataset.view); }; });
  document.getElementById("themeToggle").onclick = toggleTheme;
  document.getElementById("themeToggleTop").onclick = toggleTheme;
  document.getElementById("menuBtn").onclick = function () { document.getElementById("sidebar").classList.toggle("open"); };
  var qk = document.getElementById("globalQuick");
  qk.onkeydown = function (e) { if (e.key === "Enter") { nav("search"); setTimeout(function () { renderSearch(qk.value.trim()); }, 10); } };

  applyTheme();
  render();
})();

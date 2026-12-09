/* ============================================================
   幻灯片引擎 · 零依赖
   内容来源：slides/lesson1.js + slides/lesson2.js（window.SLIDES）
   快捷键：← → / 空格 翻页 · N 讲稿 · T 计时 · O 目录
           F 全屏 · P 打印 · H 隐藏工具条 · Home/End 首末页
   ============================================================ */
(function () {
  'use strict';

  const STAGE_W = 1280, STAGE_H = 720;
  const stage = document.getElementById('stage');
  const notesEl = document.getElementById('notes');
  const overviewEl = document.getElementById('overview');
  const progressEl = document.getElementById('progress');
  const hud = {
    lesson: document.querySelector('.hud .lesson'),
    timer: document.querySelector('.hud .timer'),
    title: document.querySelector('.hud .title-now'),
    counter: document.querySelector('.hud .counter')
  };

  const slides = window.SLIDES || [];
  let index = 0;

  /* ---------------- 工具 ---------------- */
  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };
  const esc = (s) => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

  /* ---------------- 各类型渲染 ---------------- */
  function head(s) {
    const frag = document.createDocumentFragment();
    if (s.kicker) frag.appendChild(el('div', 'kicker', s.kicker));
    if (s.title) frag.appendChild(el('h2', null, s.title));
    if (s.lead) frag.appendChild(el('p', 'lead', s.lead));
    return frag;
  }

  function bulletList(items, small) {
    const ul = el('ul', 'bullets' + (small ? ' small' : ''));
    items.forEach(t => ul.appendChild(el('li', null, t)));
    return ul;
  }

  function buildSlide(s, no) {
    const node = el('div', 'slide' + (s.type === 'cover' || s.type === 'section' || s.type === 'quote' || s.type === 'end' ? ' dark' : ''));
    node.dataset.no = no;

    switch (s.type) {
      case 'cover': {
        node.classList.add('cover');
        node.appendChild(el('div', 'lesson-chip',
          `<span class="dot"></span>${esc(s.chip || '')}`));
        node.appendChild(el('h1', null, s.title));
        if (s.subtitle) node.appendChild(el('div', 'sub', s.subtitle));
        if (s.meta) {
          const row = el('div', 'meta-row');
          s.meta.forEach(m => row.appendChild(el('div', null, `<b>${m.v}</b>${m.k}`)));
          node.appendChild(row);
        }
        break;
      }
      case 'section': {
        node.style.justifyContent = 'center';
        node.classList.add('sec');
        node.appendChild(el('div', 'kicker', s.kicker || ''));
        if (s.big) node.appendChild(el('div', 'bignum', s.big));
        node.appendChild(el('h1', null, s.title));
        if (s.subtitle) node.appendChild(el('div', 'sub', s.subtitle));
        break;
      }
      case 'quote': {
        const q = el('div', 'quote');
        q.appendChild(el('div', 'q', s.title));
        if (s.by) q.appendChild(el('div', 'by', s.by));
        node.appendChild(q);
        break;
      }
      case 'bullets': {
        node.appendChild(head(s));
        node.appendChild(bulletList(s.items, s.small));
        break;
      }
      case 'steps': {
        node.appendChild(head(s));
        const box = el('div', 'steps' + (s.tight ? ' tight' : ''));
        s.steps.forEach((st, i) => {
          const row = el('div', 'step');
          row.appendChild(el('div', 'n', String(i + 1)));
          row.appendChild(el('div', 'body', st.text + (st.sub ? `<small>${st.sub}</small>` : '')));
          box.appendChild(row);
        });
        node.appendChild(box);
        break;
      }
      case 'cards': {
        node.appendChild(head(s));
        const grid = el('div', 'cards');
        s.cards.forEach(c => {
          const card = el('div', 'card');
          card.appendChild(el('div', 'top',
            `<span class="name">${c.name}</span><span class="star">★ ${esc(c.star || '')}</span>`));
          if (c.tag) card.appendChild(el('div', 'tagline', c.tag));
          card.appendChild(el('div', 'desc', c.desc));
          grid.appendChild(card);
        });
        node.appendChild(grid);
        break;
      }
      case 'table': {
        node.appendChild(head(s));
        const t = el('table', 'cmp');
        const thead = el('thead');
        const hr = el('tr');
        s.heads.forEach(h => hr.appendChild(el('th', null, h)));
        thead.appendChild(hr); t.appendChild(thead);
        const tb = el('tbody');
        s.rows.forEach(r => {
          const tr = el('tr');
          r.forEach((cell, i) => tr.appendChild(el('td', i === 0 ? null : null, cell)));
          tb.appendChild(tr);
        });
        t.appendChild(tb);
        node.appendChild(t);
        if (s.lab) {
          const link = document.createElement('a');
          link.className = 'lab-link';
          link.href = s.lab;
          link.target = '_blank';
          link.rel = 'noopener';
          link.textContent = s.labLabel || '↗ 打开离线演示';
          node.appendChild(link);
        }
        break;
      }
      case 'code': {
        node.appendChild(head(s));
        node.appendChild(el('pre', 'code' + (s.small ? ' sm' : ''), s.code));
        break;
      }
      case 'lab': {
        node.appendChild(head(s));
        const wrap = el('div', 'lab');
        const frame = el('div', 'lab-frame');
        const ifr = document.createElement('iframe');
        ifr.src = s.lab;
        ifr.title = s.title || '互动实验';
        frame.appendChild(ifr);
        wrap.appendChild(frame);
        const side = el('div', 'lab-side');
        if (s.side) s.side.forEach(t => side.appendChild(el('div', 'tip', t)));
        if (s.code) side.appendChild(el('pre', 'code sm', s.code));
        const link = el('div', 'tip');
        link.innerHTML = `<a href="${s.lab}" target="_blank" rel="noopener" style="color:#2f6df6;font-weight:700;text-decoration:none">↗ 在新窗口打开（实验时用）</a>`;
        side.appendChild(link);
        wrap.appendChild(side);
        node.appendChild(wrap);
        break;
      }
      case 'split': {
        node.appendChild(head(s));
        const grid = el('div', 'split' + (s.dense ? ' dense' : ''));
        const left = el('div', 'pane');
        if (s.items) left.appendChild(bulletList(s.items, s.small));
        if (s.code) left.appendChild(el('pre', 'code' + (s.small ? ' sm' : ''), s.code));
        grid.appendChild(left);
        const right = el('div', 'visual');
        right.innerHTML = s.html || '';
        grid.appendChild(right);
        node.appendChild(grid);
        break;
      }
      case 'end': {
        node.style.justifyContent = 'center';
        node.classList.add('sec');
        node.appendChild(el('div', 'kicker', s.kicker || '小结'));
        node.appendChild(el('h1', null, s.title));
        if (s.subtitle) node.appendChild(el('div', 'sub', s.subtitle));
        if (s.items) node.appendChild(bulletList(s.items, s.small));
        break;
      }
      default: {
        node.appendChild(el('h2', null, s.title || ''));
      }
    }
    return node;
  }

  /* ---------------- 渲染全部 ---------------- */
  const built = slides.map((s, i) => {
    const n = buildSlide(s, i + 1);
    stage.appendChild(n);
    return n;
  });

  /* ---------------- 总览 ---------------- */
  (function buildOverview() {
    overviewEl.appendChild(el('h3', null, '目录 · 点击跳转'));
    const grid = el('div', 'grid');
    let lastLesson = null;
    slides.forEach((s, i) => {
      if (s.lesson !== lastLesson) {
        lastLesson = s.lesson;
        grid.appendChild(el('div', 'sep', `课 ${s.lesson || 1}`));
      }
      const item = el('div', 'item',
        `<div class="no">${String(i + 1).padStart(2, '0')}</div><div>${esc(s.nav || s.title || '')}</div>`);
      item.addEventListener('click', () => { go(i); toggleOverview(false); });
      grid.appendChild(item);
    });
    overviewEl.appendChild(grid);
  })();

  /* ---------------- 导航 ---------------- */
  function go(i) {
    index = Math.max(0, Math.min(built.length - 1, i));
    built.forEach((n, k) => n.classList.toggle('active', k === index));
    const s = slides[index];

    hud.counter.textContent = `${index + 1} / ${built.length}`;
    hud.title.textContent = s.nav || s.title || '';
    hud.lesson.textContent = `课 ${s.lesson || 1}`;
    hud.lesson.classList.toggle('two', (s.lesson || 1) === 2);
    progressEl.style.width = ((index + 1) / built.length * 100) + '%';

    notesEl.innerHTML =
      `<h4>讲稿</h4>` +
      (s.minutes ? `<span class="time">建议 ${s.minutes} 分钟</span>` : '') +
      `<div class="nt">${esc(s.nav || s.title || '')}</div>` +
      (s.notes ? s.notes.split('\n').filter(Boolean).map(p => `<p>${p}</p>`).join('') : '<p>（本页无讲稿）</p>');

    try {
      if (location.hash !== '#' + (index + 1)) {
        history.replaceState(null, '', '#' + (index + 1));
      }
    } catch (e) { /* file:// 下 replaceState 会抛 SecurityError，忽略即可 */ }
    // 切课自动重置计时器
    if (s.lesson && s.lesson !== timer.lesson) {
      timer.lesson = s.lesson;
      timer.left = timer.total;
      timer.running = false;
      renderTimer();
    }
  }
  const next = () => go(index + 1);
  const prev = () => go(index - 1);

  /* ---------------- 计时器 ---------------- */
  const timer = { total: 40 * 60, left: 40 * 60, running: false, lesson: 1 };
  function renderTimer() {
    const m = Math.floor(timer.left / 60), s = timer.left % 60;
    hud.timer.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
    hud.timer.classList.toggle('idle', !timer.running && timer.left === timer.total);
    hud.timer.classList.toggle('warn', timer.left <= 300);
  }
  setInterval(() => {
    if (!timer.running) return;
    timer.left = Math.max(0, timer.left - 1);
    if (timer.left === 0) timer.running = false;
    renderTimer();
  }, 1000);
  hud.timer.addEventListener('click', () => {
    timer.running = !timer.running;
    renderTimer();
  });
  hud.timer.addEventListener('dblclick', () => {
    timer.left = timer.total; timer.running = false; renderTimer();
  });

  /* ---------------- 面板开关 ---------------- */
  function toggleNotes(force) {
    const on = force != null ? force : !notesEl.classList.contains('open');
    notesEl.classList.toggle('open', on);
    if (on) toggleOverview(false);
    resize();
  }
  function toggleOverview(force) {
    const on = force != null ? force : !overviewEl.classList.contains('open');
    overviewEl.classList.toggle('open', on);
    if (on) toggleNotes(false);
  }

  /* ---------------- 缩放适配 ---------------- */
  function resize() {
    const pad = 0;
    const availW = window.innerWidth - pad;
    const availH = window.innerHeight - 44 - 12;
    const scale = Math.min(availW / STAGE_W, availH / STAGE_H);
    stage.style.transform = `translate(-50%,-50%) scale(${scale})`;
  }
  window.addEventListener('resize', resize);

  /* ---------------- 键盘 / 点击 / 触摸 ---------------- */
  function onKey(e) {
    const k = e.key;
    if (k === 'Escape') { toggleNotes(false); toggleOverview(false); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    switch (k) {
      case 'ArrowRight': case ' ': case 'PageDown': case 'ArrowDown': e.preventDefault(); next(); break;
      case 'ArrowLeft': case 'PageUp': case 'ArrowUp': e.preventDefault(); prev(); break;
      case 'Home': e.preventDefault(); go(0); break;
      case 'End': e.preventDefault(); go(built.length - 1); break;
      case 'n': case 'N': toggleNotes(); break;
      case 'o': case 'O': toggleOverview(); break;
      case 't': case 'T': timer.running = !timer.running; renderTimer(); break;
      case 'p': case 'P': window.print(); break;
      case 'f': case 'F':
        if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
        else document.exitFullscreen?.();
        break;
      case 'h': case 'H': hud_parent_toggle(); break;
      default:
        if (/^[0-9]$/.test(k)) {
          // 输入页码快速跳转（两位数以内）
          const buf = (onKey._buf || '') + k;
          onKey._buf = buf;
          clearTimeout(onKey._t);
          onKey._t = setTimeout(() => {
            const n = parseInt(buf, 10);
            if (n >= 1 && n <= built.length) go(n - 1);
            onKey._buf = '';
          }, 450);
        }
    }
  }
  function hud_parent_toggle() {
    document.querySelector('.hud').style.display =
      document.querySelector('.hud').style.display === 'none' ? 'flex' : 'none';
  }
  document.addEventListener('keydown', onKey);

  stage.addEventListener('click', (e) => {
    if (e.target.closest('a,iframe,button,input,pre,code')) return;
    const r = stage.getBoundingClientRect();
    if (e.clientX - r.left > r.width * 0.55) next(); else prev();
  });

  let tx = 0, ty = 0;
  document.addEventListener('touchstart', e => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
  document.addEventListener('touchend', e => {
    const dx = e.changedTouches[0].clientX - tx;
    const dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy)) { dx < 0 ? next() : prev(); }
  }, { passive: true });

  /* ---------------- 启动 ---------------- */
  const start = parseInt((location.hash || '#1').slice(1), 10);
  go(Number.isFinite(start) && start >= 1 ? start - 1 : 0);
  renderTimer();
  resize();

  if (!slides.length) {
    stage.innerHTML = '<div class="slide active"><h2>没有找到幻灯片内容</h2><p class="lead">请检查 slides/lesson1.js 与 slides/lesson2.js 是否正确加载。</p></div>';
  }
})();

/*! itdice-design v1.0.0 | 생성 파일: scripts/build.py. 직접 고치지 않는다 */
/*
 * File        : src/js/itdice-design.js
 * Description : 선택 동작. 의존성 없음. CSS만 써도 화면은 정상이다.
 *               data-ids-theme-toggle, data-ids-toggle-group, data-ids-tip, data-ids-copy,
 *               data-ids-open / data-ids-close(dialog), popover 메뉴, data-ids-retry, form[data-ids-busy],
 *               Ctrl K 검색, canvas.ids-plexus,
 *               IDS.lineChart(), IDS.columnChart()
 * Created     : 2026-12-08
 * Last Updated: 2026-12-19
 */
(function () {
  "use strict";
  const root = document.documentElement;
  const KEY = "ids-theme";

  /* ---------- 테마 ---------- */
  function store(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* 저장 불가 환경 */ } }
  function saved() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  if (!root.dataset.theme && saved()) root.dataset.theme = saved();
  function isDark() {
    return root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function setTheme(theme) {
    root.dataset.theme = theme;
    store(theme);
    redraw();
  }

  /* ---------- 툴팁 ---------- */
  let tip, copied;
  function showTip(el, message) {
    if (!tip) {
      tip = document.createElement("div");
      tip.className = "ids-tooltip";
      tip.setAttribute("role", "status");
      document.body.appendChild(tip);
    }
    tip.replaceChildren();
    (message || el.dataset.idsTip).split("|").forEach(function (text, i) {
      const line = document.createElement(i ? "span" : "b");
      line.textContent = text;
      tip.appendChild(line);
    });
    tip.hidden = false;
    let anchor = (el.querySelector("i") || el).getBoundingClientRect(), w = tip.offsetWidth;
    tip.style.left = Math.max(8, Math.min(root.clientWidth - w - 8, anchor.left + anchor.width / 2 - w / 2)) + scrollX + "px";
    tip.style.top = anchor.top - tip.offsetHeight - 10 + scrollY + "px";
  }
  function hideTip() { if (tip) tip.hidden = true; }

  /* ---------- 로딩 상태 ---------- */
  function busy(button) {
    button.setAttribute("aria-busy", "true");
    if (button.dataset.idsBusyLabel) button.setAttribute("aria-label", button.dataset.idsBusyLabel);
    if (!button.querySelector(".ids-icon") && button.classList.contains("ids-btn--block")) {
      const spin = document.createElement("span");
      spin.className = "ids-spinner";
      spin.setAttribute("aria-hidden", "true");
      spin.append.apply(spin, [1, 2, 3, 4].map(function () { return document.createElement("i"); }));
      spin.dataset.idsAdded = "";
      button.prepend(spin);
    }
  }
  function idle() {
    document.querySelectorAll("[data-ids-retry][aria-busy], form[data-ids-busy] [aria-busy]").forEach(function (b) {
      b.removeAttribute("aria-busy");
      b.removeAttribute("aria-label");
      b.querySelectorAll("[data-ids-added]").forEach(function (s) { s.remove(); });
    });
  }
  /* 뒤로 가기로 돌아왔을 때 로딩 상태가 남지 않게 */
  addEventListener("pageshow", function (e) { if (e.persisted) idle(); });
  /* 로딩 중인 버튼은 마우스와 키보드 모두 다시 눌리지 않는다 */
  document.addEventListener("click", function (e) {
    if (e.target.closest('.ids-btn[aria-busy="true"]')) { e.preventDefault(); e.stopImmediatePropagation(); }
  }, true);
  document.addEventListener("submit", function (e) {
    const form = e.target;
    if (form.hasAttribute("data-ids-busy") && !e.defaultPrevented && e.submitter) busy(e.submitter);
  });
  document.addEventListener("click", function (e) {
    const retry = e.target.closest("[data-ids-retry]");
    if (retry) setTimeout(function () { busy(retry); }, 0);
    const item = e.target.closest(".ids-menu > button, .ids-menu > a");
    if (item && item.parentElement.matches(":popover-open")) item.parentElement.hidePopover();
  });

  /* ---------- 검색 단축키: Ctrl K / ⌘ K ---------- */
  const mac = /Mac|iPhone|iPad/.test(navigator.platform);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") hideTip();
    if ((e.key || "").toLowerCase() !== "k" || !(mac ? e.metaKey : e.ctrlKey) || e.altKey || e.shiftKey) return;
    const input = document.querySelector(".ids-search input");
    if (!input) return;
    e.preventDefault();
    input.focus();
    input.select();
  });

  /* 스크롤하면 떠 있는 것들은 닫는다 (버튼에서 떨어져 남지 않게) */
  addEventListener("scroll", function (e) {
    hideTip();
    if (e.target.classList && e.target.classList.contains("ids-menu")) return;
    document.querySelectorAll(".ids-menu:popover-open").forEach(function (m) { m.hidePopover(); });
  }, { capture: true, passive: true });

  /* ---------- 이벤트 위임: 나중에 추가한 요소도 동작한다 ---------- */
  document.addEventListener("click", function (e) {
    const t = e.target.closest("[data-ids-theme-toggle], [data-ids-toggle-group] > button, [data-ids-copy], [data-ids-open], [data-ids-close]");
    if (!t) return;
    if (t.hasAttribute("data-ids-theme-toggle")) setTheme(isDark() ? "light" : "dark");
    else if (t.parentElement.hasAttribute("data-ids-toggle-group")) {
      Array.prototype.forEach.call(t.parentElement.children, function (b) { b.setAttribute("aria-pressed", String(b === t)); });
      t.parentElement.dispatchEvent(new CustomEvent("ids-change", { bubbles: true, detail: { button: t } }));
    } else if (t.hasAttribute("data-ids-copy")) {
      const source = document.querySelector(t.dataset.idsCopy);
      if (source && navigator.clipboard) navigator.clipboard.writeText(source.textContent).then(function () {
        /* 버튼 글자를 바꾸면 폭이 변한다. 말풍선으로 알린다 */
        showTip(t, t.dataset.idsCopied || "복사됨");
        clearTimeout(copied);
        copied = setTimeout(hideTip, 1500);
      });
    } else if (t.hasAttribute("data-ids-open")) {
      const dialog = document.querySelector(t.dataset.idsOpen);
      if (dialog && dialog.showModal) dialog.showModal();
    } else {
      const open = t.closest("dialog");
      if (open) open.close();
    }
  });
  ["pointerover", "focusin"].forEach(function (name) {
    document.addEventListener(name, function (e) {
      const el = e.target.closest && e.target.closest("[data-ids-tip]");
      if (el) showTip(el);
    });
  });
  ["pointerout", "focusout"].forEach(function (name) {
    document.addEventListener(name, function (e) {
      const el = e.target.closest && e.target.closest("[data-ids-tip]");
      /* 터치는 손을 떼면 pointerout이 바로 오므로 툴팁을 남긴다 */
      if (el && e.pointerType !== "touch" && !el.contains(e.relatedTarget)) hideTip();
    });
  });
  /* popover 메뉴를 "누른" 버튼 아래에 놓는다. 여러 버튼이 메뉴 하나를 같이 쓸 수 있다 */
  let opener = null;
  document.addEventListener("click", function (e) {
    const button = e.target.closest("[popovertarget]");
    if (button) opener = button;
  }, true);
  /* 위치를 잡기 전에는 보이지 않게 해서 한 프레임 번쩍임을 막는다 */
  document.addEventListener("beforetoggle", function (e) {
    if (e.newState === "open" && e.target.classList && e.target.classList.contains("ids-menu")) e.target.style.visibility = "hidden";
  }, true);
  document.addEventListener("toggle", function (e) {
    const menu = e.target;
    if (e.newState !== "open" || !menu.classList || !menu.classList.contains("ids-menu")) return;
    const from = opener && opener.getAttribute("popovertarget") === menu.id ? opener : document.querySelector('[popovertarget="' + menu.id + '"]');
    menu.style.visibility = "";
    if (!from) return;
    const r = from.getBoundingClientRect();
    menu.style.position = "fixed";
    menu.style.margin = "0";
    menu.style.left = Math.max(8, Math.min(r.left, root.clientWidth - menu.offsetWidth - 8)) + "px";
    menu.style.top = (r.bottom + menu.offsetHeight + 12 > innerHeight ? r.top - menu.offsetHeight - 6 : r.bottom + 6) + "px";
  }, true);

  /* ---------- 차트 ---------- */
  const NS = "http://www.w3.org/2000/svg";
  function el(tag, cls, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function path(cls, d) {
    let p = document.createElementNS(NS, "path");
    p.setAttribute("class", cls);
    p.setAttribute("d", d);
    return p;
  }
  /** @type {Intl.NumberFormatOptions} */
  const COMPACT = { notation: "compact", maximumFractionDigits: 1 };
  function format(v) {
    return Math.abs(v) >= 10000 ? new Intl.NumberFormat("ko-KR", COMPACT).format(v) : String(+v.toFixed(2));
  }
  function noData(target) {
    const box = el("div", "ids-empty");
    box.appendChild(el("span", "", "표시할 데이터가 없어요"));
    target.replaceChildren(box);
  }
  function niceMax(v) {
    if (v <= 0) return 1;
    let unit = Math.pow(10, Math.floor(Math.log10(v)));
    return [1, 2, 2.5, 5, 10].map(function (m) { return m * unit; }).filter(function (m) { return m >= v; })[0];
  }

  /* opts: { labels: [], series: [{ name, values: [] }] (최대 3), unit, max, title } */
  function lineChart(target, opts) {
    if (opts.series.length > 3) throw new Error("IDS.lineChart: 시리즈는 3개까지. 나머지는 '기타'로 합치거나 차트를 나누세요.");
    let n = opts.labels.length, unit = opts.unit || "";
    if (!n || !opts.series.length) return noData(target);
    let max = opts.max || niceMax(Math.max.apply(null, opts.series.reduce(function (all, s) { return all.concat(s.values); }, [])));
    const X = function (i) { return n > 1 ? i / (n - 1) * 100 : 50; };
    const Y = function (v) { return 100 - v / max * 100; };
    let figure = el("figure", "ids-chart"), legend = el("div", "ids-legend");
    if (opts.series.length > 1) opts.series.forEach(function (s, i) { legend.appendChild(el("span", "s" + (i + 1), s.name)); });
    if (unit) legend.appendChild(el("em", "", unit));
    let plot = el("div", "ids-chart__plot"), grid = el("div", "ids-chart__grid");
    for (let g = 0; g <= 5; g++) {
      const line = el("span");
      line.style.top = Y(max / 5 * g) + "%";
      line.appendChild(el("b", "", format(max / 5 * g)));
      grid.appendChild(line);
    }
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 100 100");
    svg.setAttribute("preserveAspectRatio", "none");
    svg.setAttribute("aria-hidden", "true");
    opts.series.forEach(function (s, i) {
      let d = "M" + s.values.map(function (v, j) { return X(j) + "," + Y(v); }).join(" L");
      if (i === 0) svg.appendChild(path("ids-chart__area", d + " L100,100 L0,100Z"));
      svg.appendChild(path("ids-chart__line s" + (i + 1), d));
    });
    plot.append(grid, svg);
    let axis = el("div", "ids-chart__x"), step = Math.max(1, Math.ceil(n / 8));
    let table = el("table", "ids-table"), head = el("tr"), body = el("tbody"), thead = el("thead");
    head.appendChild(el("th", "", opts.title || "구간"));
    opts.series.forEach(function (s) { head.appendChild(el("th", "", s.name + (unit ? " (" + unit + ")" : ""))); });
    thead.appendChild(head);
    opts.labels.forEach(function (label, i) {
      const values = opts.series.map(function (s) { return s.name + " " + s.values[i] + (unit ? " " + unit : ""); });
      const hit = el("button", "ids-chart__hit");
      hit.type = "button";
      let half = 50 / Math.max(1, n - 1), left = Math.max(0, X(i) - half), width = Math.min(100, X(i) + half) - left;
      if (n === 1) { left = 0; width = 100; }
      hit.style.left = left + "%";
      hit.style.width = width + "%";
      hit.style.setProperty("--ids-at", (X(i) - left) / width * 100 + "%");
      hit.dataset.idsTip = [label, ...values].join("|");
      hit.setAttribute("aria-label", label + " " + values.join(", "));
      opts.series.forEach(function (s, k) {
        const dot = el("i", "s" + (k + 1));
        dot.style.top = Y(s.values[i]) + "%";
        hit.appendChild(dot);
      });
      plot.appendChild(hit);
      if (i % step === 0) {
        const tick = el("span", "", label);
        tick.style.left = X(i) + "%";
        axis.appendChild(tick);
      }
      const row = el("tr");
      row.appendChild(el("td", "", label));
      opts.series.forEach(function (s) { row.appendChild(el("td", "", String(s.values[i]))); });
      body.appendChild(row);
    });
    const details = el("details", "ids-chart__table");
    table.append(thead, body);
    details.append(el("summary", "", "표로 보기"), table);
    figure.append(legend, plot, axis, details);
    target.replaceChildren(figure);
  }

  /* opts: { labels: [], values: [], unit, max } — 단일 시리즈, 최댓값 강조 */
  function columnChart(target, opts) {
    if (!opts.values.length) return noData(target);
    const every = Math.ceil(opts.values.length / 12);
    let unit = opts.unit || "", peak = Math.max.apply(null, opts.values), max = opts.max || peak * 1.08 || 1;
    const box = el("div", "ids-columns");
    opts.values.forEach(function (v, i) {
      let col = el("button", "ids-col" + (v === peak ? " ids-col--peak" : ""));
      col.type = "button";
      col.dataset.idsTip = opts.labels[i] + "|" + v + unit;
      col.setAttribute("aria-label", opts.labels[i] + " " + v + unit);
      const bar = el("i");
      bar.style.height = v / max * 100 + "%";
      if (v === peak) bar.appendChild(el("b", "", v + unit));
      const label = el("span", "", opts.labels[i]);
      if (i % every) label.style.visibility = "hidden"; /* 칸이 많으면 라벨을 솎는다 */
      col.append(bar, label);
      box.appendChild(col);
    });
    target.replaceChildren(box);
  }

  /* ---------- plexus 배경 ---------- */
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let fields = [], running = false;
  function rng(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      let x = Math.imul(seed ^ seed >>> 15, 1 | seed);
      x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x;
      return ((x ^ x >>> 14) >>> 0) / 4294967296;
    };
  }
  function build(f) {
    let rc = f.canvas.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2), R = rng(7);
    f.w = rc.width; f.h = rc.height;
    f.canvas.width = Math.round(f.w * d); f.canvas.height = Math.round(f.h * d);
    f.ctx.setTransform(d, 0, 0, d, 0, 0);
    let mobile = f.w < 640, n = Math.max(60, Math.min(220, Math.round(f.w * f.h / (mobile ? 2000 : 3200)))), guard = 0;
    f.pts = [];
    while (f.w && f.pts.length < n && guard++ < n * 80) {
      let x = R() * f.w, y = R() * f.h, u = x / f.w, v = y / f.h;
      const c = mobile ? 0.30 + 0.25 * Math.sin(u * Math.PI) : 0.95 - 1.05 * u + 0.12 * Math.sin(u * Math.PI * 2.2);
      let dd = Math.abs(v - c) / 0.21, right = mobile ? 1 : Math.min(1, Math.max(0, (u - 0.22) / 0.35));
      if (R() < Math.exp(-dd * dd) * right * 0.95 + 0.02)
        f.pts.push({ ax: x, ay: y, x: x, y: y, ph: R() * 6.283, s: 0.25 + R() * 0.5, amp: 6 * (0.4 + R() * 0.8), r: 2.1 * (0.6 + R() * 0.8) });
    }
  }
  function draw(f, t) {
    if (!f.w) return;
    let ctx = f.ctx, L = f.w < 640 ? 74 : 88, i, j, a, p;
    ctx.clearRect(0, 0, f.w, f.h);
    ctx.strokeStyle = ctx.fillStyle = getComputedStyle(f.canvas).color;
    f.pts.forEach(function (p) {
      const m = reduce ? 0 : 1;
      p.x = p.ax + Math.sin(t * p.s + p.ph) * p.amp * m;
      p.y = p.ay + Math.cos(t * p.s * 0.8 + p.ph) * p.amp * m;
    });
    for (i = 0; i < f.pts.length; i++) {
      a = f.pts[i];
      for (j = i + 1; j < f.pts.length; j++) {
        p = f.pts[j];
        let d = Math.hypot(a.x - p.x, a.y - p.y);
        if (d < L) { ctx.globalAlpha = (1 - d / L) * 0.55; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(p.x, p.y); ctx.stroke(); }
      }
    }
    ctx.globalAlpha = 1;
    f.pts.forEach(function (p) { ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.2832); ctx.fill(); });
  }
  function redraw() { fields.forEach(function (f) { draw(f, performance.now() / 1000); }); }
  function loop(now) {
    let any = false;
    fields.forEach(function (f) { if (f.visible) { any = true; draw(f, now / 1000); } });
    running = any;
    if (any) requestAnimationFrame(loop);
  }
  function plexus(canvas) {
    const f = { canvas: canvas, ctx: canvas.getContext("2d"), visible: false };
    if (!f.ctx) return;
    fields.push(f);
    new ResizeObserver(function () { build(f); draw(f, performance.now() / 1000); }).observe(canvas);
    if (!reduce) new IntersectionObserver(function (entries) {
      f.visible = entries[0].isIntersecting;
      if (f.visible && !running) { running = true; requestAnimationFrame(loop); }
    }).observe(canvas);
  }

  function init() {
    document.querySelectorAll("canvas.ids-plexus").forEach(plexus);
    if (mac) document.querySelectorAll(".ids-search kbd").forEach(function (k) { k.textContent = "⌘ K"; });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", redraw);

  /* 서비스에서 부르는 공개 API */
  // noinspection JSUnusedGlobalSymbols
  window.IDS = { busy: busy, idle: idle, lineChart: lineChart, columnChart: columnChart, setTheme: setTheme, plexus: plexus };
})();

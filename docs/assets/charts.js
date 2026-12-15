/* 외부 라이브러리 없이 SVG 를 직접 그립니다. CDN 하나가 죽으면 사이트 전체가 빈 화면이
   되는데, 여기서 쓰는 도형은 점·선·사각형뿐이라 의존성을 질 이유가 없습니다. */
const NS = "http://www.w3.org/2000/svg";
const el = (n, a = {}) => { const e = document.createElementNS(NS, n);
  for (const k in a) if (a[k] !== undefined && a[k] !== null) e.setAttribute(k, a[k]); return e; };
const fmt = (v, d = 1) => v === null || v === undefined || Number.isNaN(v) ? "—"
  : (Math.abs(v) >= 1000 ? Math.round(v).toLocaleString() : v.toFixed(d).replace(/\.0$/, ""));

let tipEl;
function tip() {
  if (!tipEl) { tipEl = document.createElement("div"); tipEl.className = "tip"; document.body.append(tipEl); }
  return tipEl;
}
/* 적중 영역을 표식보다 크게 둡니다. 8px 점을 정확히 맞추라고 요구하면 손떨림이 있는
   사람이나 트랙패드 사용자에게는 사실상 읽을 수 없는 차트가 됩니다. */
function hover(node, html) {
  const t = tip();
  const show = (e) => { t.innerHTML = html; t.style.opacity = 1;
    const r = t.getBoundingClientRect();
    t.style.left = Math.min(e.clientX + 14, innerWidth - r.width - 10) + "px";
    t.style.top = Math.max(10, e.clientY - r.height - 12) + "px"; };
  node.addEventListener("pointerenter", show);
  node.addEventListener("pointermove", show);
  node.addEventListener("pointerleave", () => { t.style.opacity = 0; });
  node.setAttribute("tabindex", "0");
  node.addEventListener("focus", (e) => show({ clientX: node.getBoundingClientRect().x,
                                               clientY: node.getBoundingClientRect().y }));
  node.addEventListener("blur", () => { t.style.opacity = 0; });
}

function frame(host, w, h, m) {
  host.innerHTML = "";
  const svg = el("svg", { viewBox: `0 0 ${w} ${h}`, role: "img" });
  host.append(svg);
  return { svg, iw: w - m.l - m.r, ih: h - m.t - m.b,
           g: (() => { const g = el("g", { transform: `translate(${m.l},${m.t})` }); svg.append(g); return g; })() };
}

function axes(g, iw, ih, xs, ys, xLabel, yLabel, fmtX = (v) => fmt(v), fmtY = (v) => fmt(v)) {
  const ax = el("g", { class: "axis" }); g.append(ax);
  ys.ticks.forEach((t) => {
    ax.append(el("line", { class: "gridline", x1: 0, x2: iw, y1: ys.s(t), y2: ys.s(t) }));
    const lb = el("text", { x: -10, y: ys.s(t) + 4, "text-anchor": "end" });
    lb.textContent = fmtY(t); ax.append(lb);
  });
  xs.ticks.forEach((t) => {
    ax.append(el("line", { class: "gridline", y1: ih, y2: ih + 5, x1: xs.s(t), x2: xs.s(t) }));
    const lb = el("text", { x: xs.s(t), y: ih + 18, "text-anchor": "middle" });
    lb.textContent = fmtX(t); ax.append(lb);
  });
  const xt = el("text", { class: "axis-title", x: iw, y: ih + 38, "text-anchor": "end" });
  xt.textContent = xLabel; g.append(xt);
  const yt = el("text", { class: "axis-title", x: 0, y: -14, "text-anchor": "start" });
  yt.textContent = yLabel; g.append(yt);
}

/* 사람이 읽는 눈금으로 끊습니다. 균등 분할은 -6 이나 38.7 같은 값을 만들고,
   개수를 셀 수 없는 축에 음수 눈금이 나오면 그 자체가 틀린 정보입니다. */
const niceTicks = (lo, hi, n = 5) => {
  const raw = (hi - lo) / Math.max(1, n - 1);
  if (!(raw > 0)) return [lo];
  const mag = 10 ** Math.floor(Math.log10(raw));
  const q = raw / mag;
  const step = (q <= 1 ? 1 : q <= 2 ? 2 : q <= 5 ? 5 : 10) * mag;
  const out = [];
  for (let v = Math.ceil(lo / step) * step; v <= hi + step * 1e-9; v += step)
    out.push(Math.abs(v) < step * 1e-9 ? 0 : +v.toPrecision(12));
  return out.length > 1 ? out : [lo, hi];
};
const linScale = (min, max, a, b, opt = {}) => {
  const pad = (max - min) * 0.06 || Math.abs(max) * 0.06 || 1;
  const lo = opt.min !== undefined ? opt.min : min - pad;
  const hi = opt.max !== undefined ? opt.max : max + pad;
  const s = (v) => a + (v - lo) / (hi - lo) * (b - a);
  return { s, ticks: niceTicks(lo, hi, opt.n || 5), lo, hi };
};
const logScale = (min, max, a, b) => {
  const lo = Math.log10(Math.max(min, 1e-9)) - 0.08, hi = Math.log10(max) + 0.08;
  const s = (v) => a + (Math.log10(v) - lo) / (hi - lo) * (b - a);
  const ticks = [];
  for (let e = Math.floor(lo); e <= Math.ceil(hi); e++) { const v = 10 ** e; if (v >= 10 ** lo && v <= 10 ** hi) ticks.push(v); }
  return { s, ticks: ticks.length > 1 ? ticks : [10 ** lo, 10 ** hi], lo, hi };
};

/* 산점도. 표식은 10px, 표면색 2px 링으로 겹침을 분리합니다. */
export function scatter(host, o) {
  const m = { l: 56, r: 18, t: 28, b: 52 }, w = 860, h = o.height || 420;
  const { g, iw, ih } = frame(host, w, h, m);
  const xv = o.points.map((p) => p.x), yv = o.points.map((p) => p.y);
  const xs = o.logX ? logScale(Math.min(...xv), Math.max(...xv), 0, iw)
                    : linScale(Math.min(...xv), Math.max(...xv), 0, iw, o.xBounds);
  const ys = linScale(Math.min(...yv), Math.max(...yv), ih, 0, o.yBounds);
  axes(g, iw, ih, xs, ys, o.xLabel, o.yLabel, o.fmtX, o.fmtY);
  if (o.trend) {   /* 추세선은 그림 영역 안에서 끊습니다 — 축 밖으로 흘러나간 선은 데이터처럼 보입니다 */
    const cid = "clip" + Math.random().toString(36).slice(2, 8);
    const cp = el("clipPath", { id: cid });
    cp.append(el("rect", { x: 0, y: 0, width: iw, height: ih }));
    g.append(cp);
    const [p1, p2] = o.trend;
    g.append(el("line", { x1: xs.s(p1[0]), y1: ys.s(p1[1]), x2: xs.s(p2[0]), y2: ys.s(p2[1]),
      stroke: "var(--text-2)", "stroke-width": 2, "stroke-dasharray": "5 4", opacity: .55,
      "clip-path": `url(#${cid})` }));
  }
  o.points.forEach((p) => {
    const x = xs.s(p.x), y = ys.s(p.y), r = 5.5;
    let n;
    /* 상태를 색으로만 구분하지 않습니다 — 색각 이상이나 흑백 인쇄에서도 모양이 남습니다 */
    if (p.shape === "triangle") n = el("path", { class: "mark", fill: p.color,
      d: `M${x} ${y - r - 1}L${x + r + 1} ${y + r}L${x - r - 1} ${y + r}Z` });
    else if (p.shape === "square") n = el("rect", { class: "mark", fill: p.color,
      x: x - r, y: y - r, width: r * 2, height: r * 2, rx: 1.5 });
    else if (p.shape === "ring") n = el("circle", { class: "mark", cx: x, cy: y, r: r - 1,
      fill: "none", stroke: p.color, "stroke-width": 2.5 });
    else n = el("circle", { class: "mark", cx: x, cy: y, r, fill: p.color });
    hover(n, p.tip); g.append(n);
  });
  (o.callouts || []).forEach((p) => {   /* 라벨은 선별적으로만 — 모든 점에 숫자를 붙이지 않습니다 */
    const t = el("text", { x: xs.s(p.x) + 9, y: ys.s(p.y) + 4, fill: "var(--text-1)", "font-size": 11.5 });
    t.textContent = p.name; g.append(t);
  });
}

/* 점 도표. 막대 대신 점을 쓰는 이유: BT 강도는 0 이 기준점이 아니라서
   막대 길이로 읽으면 비율을 오해하게 됩니다. */
export function dotplot(host, o) {
  const row = 26, m = { l: o.labelWidth || 250, r: 54, t: 24, b: 44 }, w = 860;
  const h = m.t + m.b + o.rows.length * row;
  const { g, iw, ih } = frame(host, w, h, m);
  const vals = o.rows.map((r) => r.value);
  const xs = linScale(Math.min(0, ...vals), Math.max(...vals), 0, iw,
    { min: Math.min(0, ...vals) });
  const ax = el("g", { class: "axis" }); g.append(ax);
  xs.ticks.forEach((t) => {
    ax.append(el("line", { class: "gridline", x1: xs.s(t), x2: xs.s(t), y1: -6, y2: ih }));
    const lb = el("text", { x: xs.s(t), y: ih + 18, "text-anchor": "middle" }); lb.textContent = fmt(t, 1); ax.append(lb);
  });
  const xt = el("text", { class: "axis-title", x: iw, y: ih + 38, "text-anchor": "end" });
  xt.textContent = o.xLabel; g.append(xt);
  o.rows.forEach((r, i) => {
    const y = i * row + row / 2;
    g.append(el("line", { x1: 0, x2: iw, y1: y, y2: y, stroke: "var(--grid)", "stroke-width": 1 }));
    g.append(el("line", { x1: xs.s(Math.min(0, Math.min(...vals))), x2: xs.s(r.value), y1: y, y2: y,
      stroke: r.color, "stroke-width": 2, opacity: .35 }));
    const c = el("circle", { class: "mark", cx: xs.s(r.value), cy: y, r: r.r || 5.5, fill: r.color });
    hover(c, r.tip); g.append(c);
    const lb = el("text", { x: -12, y: y + 4, "text-anchor": "end", fill: "var(--text-1)", "font-size": 12 });
    lb.textContent = r.label; g.append(lb);
    const vl = el("text", { x: iw + 10, y: y + 4, fill: "var(--text-2)", "font-size": 11.5 });
    vl.textContent = r.right; g.append(vl);
  });
}

/* 가로 막대. 데이터 끝만 4px 둥글게, 기준선에 붙입니다. */
export function bars(host, o) {
  const row = 30, m = { l: o.labelWidth || 130, r: 60, t: 18, b: 40 }, w = 860;
  const h = m.t + m.b + o.rows.length * row;
  const { g, iw, ih } = frame(host, w, h, m);
  const xs = linScale(0, Math.max(...o.rows.map((r) => r.value)), 0, iw,
    { min: 0, max: Math.max(...o.rows.map((r) => r.value)) * 1.08 });
  const ax = el("g", { class: "axis" }); g.append(ax);
  xs.ticks.forEach((t) => {
    ax.append(el("line", { class: "gridline", x1: xs.s(t), x2: xs.s(t), y1: 0, y2: ih }));
    const lb = el("text", { x: xs.s(t), y: ih + 18, "text-anchor": "middle" });
    lb.textContent = o.fmtX ? o.fmtX(t) : fmt(t, 0); ax.append(lb);
  });
  const xt = el("text", { class: "axis-title", x: iw, y: ih + 34, "text-anchor": "end" });
  xt.textContent = o.xLabel; g.append(xt);
  o.rows.forEach((r, i) => {
    const y = i * row + 5, bh = row - 12, x0 = xs.s(0);
    const b = el("rect", { class: "mark", x: x0, y: y, width: Math.max(2, xs.s(r.value) - x0),
      height: bh, rx: 4, fill: r.color });
    hover(b, r.tip); g.append(b);
    const lb = el("text", { x: -12, y: y + bh / 2 + 4, "text-anchor": "end", fill: "var(--text-1)", "font-size": 12.5 });
    lb.textContent = r.label; g.append(lb);
    const vl = el("text", { x: xs.s(r.value) + 8, y: y + bh / 2 + 4, fill: "var(--text-2)", "font-size": 11.5 });
    vl.textContent = r.right; g.append(vl);
  });
}

/* 승률 히트맵. 0.5 를 기준으로 양극이라 발산 배색 — 두 색 + 중립 회색 중앙,
   무지개는 쓰지 않습니다. */
export function heatmap(host, o) {
  const cell = 26, m = { l: o.labelWidth || 190, r: 20, t: 190, b: 16 }, n = o.labels.length;
  const w = m.l + m.r + n * cell, h = m.t + m.b + n * cell;
  const { svg, g } = frame(host, w, h, m);
  svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
  svg.setAttribute("width", w);          /* 확대되면 글자만 커지고 칸은 성겨집니다 */
  svg.setAttribute("height", h);
  svg.style.width = w + "px"; svg.style.maxWidth = "none";
  o.labels.forEach((lab, i) => {
    const t = el("text", { x: -10, y: i * cell + cell / 2 + 4, "text-anchor": "end",
      fill: "var(--text-1)", "font-size": 11 });
    t.textContent = lab; g.append(t);
    const t2 = el("text", { x: i * cell + cell / 2 + 4, y: -8, fill: "var(--text-1)", "font-size": 11,
      transform: `rotate(-90 ${i * cell + cell / 2 + 4} -8)`, "text-anchor": "start" });
    t2.textContent = lab; g.append(t2);
  });
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    const v = o.value(r, c);
    const rect = el("rect", { x: c * cell + 1, y: r * cell + 1, width: cell - 2, height: cell - 2, rx: 3,
      fill: v === null ? "none" : o.color(v),
      stroke: v === null ? "var(--grid)" : "var(--surface-1)", "stroke-width": v === null ? 1 : 2,
      "stroke-dasharray": v === null ? "2 2" : null });
    if (v !== null) hover(rect, o.tip(r, c, v));
    g.append(rect);
  }
}

export function tableView(host, cols, rows) {
  const d = document.createElement("details"); d.className = "tv";
  d.innerHTML = `<summary>표로 보기 (${rows.length}행)</summary>`;
  const t = document.createElement("table");
  t.innerHTML = `<thead><tr>${cols.map((c) => `<th${c.num ? ' class="num"' : ""}>${c.k}</th>`).join("")}</tr></thead>`
    + `<tbody>${rows.map((r) => `<tr>${r.map((v, i) => `<td${cols[i].num ? ' class="num"' : ""}>${v}</td>`).join("")}</tr>`).join("")}</tbody>`;
  d.append(t); host.append(d);
}
export { fmt };

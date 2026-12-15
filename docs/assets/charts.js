/* 외부 라이브러리 없이 SVG 를 직접 그립니다. CDN 하나가 죽으면 사이트 전체가 빈 화면이
   되는데, 여기서 쓰는 도형은 점·선·사각형뿐이라 의존성을 질 이유가 없습니다. */
import { LOGOS } from "./logos.js";

const NS = "http://www.w3.org/2000/svg";
const el = (n, a = {}) => { const e = document.createElementNS(NS, n);
  for (const k in a) if (a[k] !== undefined && a[k] !== null) e.setAttribute(k, a[k]); return e; };
const fmt = (v, d = 1) => v === null || v === undefined || Number.isNaN(v) ? "—"
  : (Math.abs(v) >= 1000 ? Math.round(v).toLocaleString() : v.toFixed(d).replace(/\.0$/, ""));

/* 패밀리 마크. 전부 24x24 단색 실루엣이라 색은 여기서 정합니다 -- 브랜드 색을 그대로
   들이면 라이선스 상태를 나르는 색과 섞여 무엇이 무엇을 뜻하는지 알 수 없게 됩니다.
   마크가 없는 패밀리는 이름만 남습니다. 로고가 곧 정체성은 아니니까요. */
const parsed = new Map();
function logoMark(fam, size, x, y, fill = "var(--text-1)") {
  if (!fam || !LOGOS[fam]) return null;
  if (!parsed.has(fam))
    parsed.set(fam, new DOMParser()
      .parseFromString(`<svg xmlns="${NS}">${LOGOS[fam]}</svg>`, "image/svg+xml").documentElement);
  const g = el("g", { transform: `translate(${x} ${y}) scale(${size / 24})`,
    fill, stroke: "none", "fill-rule": "evenodd", "clip-rule": "evenodd" });
  for (const c of parsed.get(fam).children) g.append(c.cloneNode(true));
  return g;
}

/* 계열 원반: 계열 색 바탕에 그곳의 마크를 파냅니다. 마크가 없으면 머리글자입니다 --
   빈 자리를 남기지 않아야 모든 점이 같은 방식으로 읽힙니다. */
function discMark(x, y, r, fam, color) {
  const node = el("g");
  node.append(el("circle", { class: "mark", cx: x, cy: y, r, fill: color }));
  const lg = logoMark(fam, r * 1.28, x - r * 0.64, y - r * 0.64, "var(--surface-1)");
  if (lg) node.append(lg);
  else {
    const t = el("text", { x, y: y + r * 0.38, "text-anchor": "middle", stroke: "none",
      "font-size": r * 1.02, "font-weight": 700, fill: "var(--surface-1)" });
    t.textContent = (fam || "?").slice(0, 1);
    node.append(t);
  }
  return node;
}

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
  /* 표식은 계열 원반입니다 -- 계열 색 바탕에 그곳의 마크를 파냅니다.
     점 50개가 전부 같은 동그라미면 어느 모델인지 올려 봐야 알 수 있습니다. 색만으로
     가르면 색각 이상인 사람에게는 그 구분이 통째로 사라지므로, 모양(마크)이 먼저이고
     색은 거드는 쪽입니다. 마크가 없는 계열은 머리글자를 씁니다 -- 빈 자리를 남기지
     않아야 모든 점이 같은 방식으로 읽힙니다. */
  const R = o.r || 10;
  const disc = (x, y, p) => {
    const node = discMark(x, y, R, p.fam, p.color);
    /* 라이선스는 바깥 고리로 뺍니다 -- 안쪽은 "누가 만들었나", 바깥은 "쓸 수 있나" 로
       채널을 갈라 둡니다. 자유 라이선스는 고리를 그리지 않습니다: 흔한 쪽에 잉크를 쓰면
       정작 걸러야 할 조건부/제한이 묻힙니다. */
    if (p.ring) node.insertBefore(el("circle", { cx: x, cy: y, r: R + 3.5, fill: "none",
      stroke: p.ring, "stroke-width": 2.5, "stroke-dasharray": p.ringDash || null }), node.firstChild);
    return node;
  };
  const placed = [];
  const free = (b) => !placed.some((q) => b.x < q.x + q.w + 3 && b.x + b.w + 3 > q.x &&
                                          b.y < q.y + q.h + 3 && b.y + b.h + 3 > q.y);
  const ordered = o.points.map((p, i) => ({ p, i }))
    .sort((a, b) => (b.p.priority || 0) - (a.p.priority || 0) || b.p.y - a.p.y);
  const chips = [];
  for (const { p } of ordered) {
    const x = xs.s(p.x), y = ys.s(p.y);
    const node = disc(x, y, p);
    hover(node, p.tip);
    g.append(node);

    /* 이름표는 가려 뽑습니다 -- 모든 점에 글자를 달면 서로 겹쳐 아무것도 읽히지 않습니다.
       지금은 프런티어(그 속도대에서 가장 품질이 높은 조합)에만 답니다. 고를 때 실제로
       후보가 되는 점들이고, 나머지는 올리면 나옵니다. */
    const name = o.badge ? o.badge(p) : null;
    if (!name) continue;
    const w = name.length * 6.5 + 18, h = 20;
    /* 점 옆에 세웁니다. 겹쳐 놓으면 표식을 가리고, 가장자리에서 그림 안으로 밀어 넣으면
       이름표가 가리키는 점이 어느 것인지 알 수 없게 됩니다. 오른쪽에 자리가 없으면
       왼쪽으로 펴고, 양쪽 다 안 되면 이름표를 포기합니다. */
    const bx = x + R + 9 + w <= iw ? x + R + 9 : x - R - 9 - w;
    if (bx < 0) continue;
    const box = { x: bx, y: Math.min(Math.max(y - h / 2, 0), ih - h), w, h };
    if (!free(box)) continue;
    placed.push(box);

    const chip = el("g", { class: "chip" });
    chip.append(el("rect", { x: box.x, y: box.y, width: w, height: h, rx: 6,
      fill: "var(--surface-1)", stroke: p.color, "stroke-width": 2 }));
    const tx = el("text", { x: box.x + 9, y: box.y + 14, "font-size": 11.5, fill: "var(--text-1)" });
    tx.textContent = name;
    chip.append(tx);
    hover(chip, p.tip);
    chips.push(chip);
  }
  chips.forEach((c) => g.append(c));
  (o.callouts || []).forEach((p) => {   /* 라벨은 선별적으로만 — 모든 점에 숫자를 붙이지 않습니다 */
    const t = el("text", { x: xs.s(p.x) + 9, y: ys.s(p.y) + 4, fill: "var(--text-1)", "font-size": 11.5 });
    t.textContent = p.name; g.append(t);
  });
}

/* 점 도표. 막대 대신 점을 쓰는 이유: BT 강도는 0 이 기준점이 아니라서
   막대 길이로 읽으면 비율을 오해하게 됩니다. */
export function dotplot(host, o) {
  /* 오른쪽 여백은 실제로 들어갈 글자 폭만큼 잡습니다 -- 좁게 잡으면 `overflow: visible`
     때문에 글자가 그림 밖으로 흘러나가 카드 끝에서 잘립니다. */
  const row = 26, m = { l: o.labelWidth || 250, r: o.rightWidth || 54, t: 24, b: 44 }, w = 860;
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
    /* 마크는 이름 왼쪽 고정 열에 세웁니다 -- 줄마다 들쭉날쭉하면 훑어 내려가며 계열을
       세는 데 쓸 수 없습니다. 마크가 없는 패밀리는 그 칸이 빕니다. */
    if (r.mark) g.append(discMark(-m.l + 13, y, 10, r.mark, r.markColor || "var(--fam-0)"));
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
  /* 좁은 화면에서 표가 카드를 밀어내지 않도록 가로 스크롤 상자에 담습니다. */
  const box = document.createElement("div"); box.className = "tscroll";
  box.append(t); d.append(box); host.append(d);
}
/* 표 칸에 넣는 작은 마크. 그림과 표가 같은 표식을 써야 눈이 둘을 잇습니다. */
export function markSvg(fam, color, size = 18) {
  const k = size * 0.62;
  const inner = LOGOS[fam]
    ? `<g transform="translate(${(size - k) / 2} ${(size - k) / 2}) scale(${k / 24})"
         fill="var(--surface-1)" fill-rule="evenodd" clip-rule="evenodd">${LOGOS[fam]}</g>`
    : `<text x="${size / 2}" y="${size * 0.69}" text-anchor="middle" font-size="${size * 0.5}"
         font-weight="700" fill="var(--surface-1)">${(fam || "?")[0]}</text>`;
  /* 크기를 인라인으로 못박습니다 -- 전역 `svg { width:100% }` 가 그림을 반응형으로
     늘리는데, 표나 단추 안의 작은 마크까지 같이 부풀어 버립니다. */
  return `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" aria-hidden="true"`
    + ` style="width:${size}px;height:${size}px;display:inline-block;vertical-align:middle;flex:none">`
    + `<circle cx="${size / 2}" cy="${size / 2}" r="${size / 2}" fill="${color}"/>${inner}</svg>`;
}

export { fmt };

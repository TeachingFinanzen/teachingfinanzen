/* Bon: Kassenbon auf dünnen Beinen, ganz aus Zahlen gezeichnet (Länge, Breite, Mimik, Arme). */
const INK = "#0E1116", PAP = "#F4F1E8";
const NEUTRAL = { x: 0, y: 0, w: 224, L: 400, bend: 0, rot: 0, sq: 1, op: 1, sit: 0, b1: 0, b2: 0, ax1: -44, ay1: 110, ax2: 44, ay2: 110, heap: 0, hw: 900, sweat: 0, tilt: 0, kau: 0,
  ba: 0, bh: 0, bs: 0, lid: 0, low: 0, es: 1.1, gx: 0, gy: 0, mw: 22, mc: 9, mo: 0, ms: 0, zahn: 0 };
/* ba>0: Brauen innen hoch (Mitleid), ba<0: innen tief (Triumph) */
const M = {
  triumph: { ba: -0.42, bh: 4, bs: 8, lid: 0.22, low: 0.18, es: 1.25, mw: 40, mc: 20, mo: 26, ms: 5, zahn: 1, tilt: -4 },
  treu: { ba: 0.5, bh: 12, bs: 0, lid: 0, low: 0, es: 1.72, mw: 15, mc: 8, mo: 0, ms: 0, zahn: 0, tilt: 7 },
  gemuet: { ba: 0.06, bh: 2, bs: 0, lid: 0.58, low: 0.05, es: 1.3, mw: 32, mc: 15, mo: 0, ms: 4, zahn: 0, tilt: -6 },
  gierig: { ba: -0.18, bh: 10, bs: 0, lid: 0, low: 0.15, es: 1.35, mw: 30, mc: 10, mo: 30, ms: 0, zahn: 0, tilt: 0 },
  satt: { ba: 0.1, bh: 8, bs: 5, lid: 0.45, low: 0.3, es: 1.3, mw: 38, mc: 20, mo: 0, ms: 0, zahn: 0, tilt: 4 },
  mitleid: { ba: 0.62, bh: 10, bs: 0, lid: 0.3, low: 0, es: 1.35, mw: 22, mc: -9, mo: 0, ms: 3, zahn: 0, tilt: 5 },
  ertappt: { ba: 0.2, bh: 22, bs: 0, lid: 0, low: 0, es: 1.55, mw: 30, mc: -3, mo: 15, ms: 0, zahn: 1, tilt: 0 }
};
let bonNr = 0;
function macheBon(id) {
  const NS = "http://www.w3.org/2000/svg", g = document.getElementById(id), k = "bo" + bonNr++;
  const el = (n, a, p) => { const e = document.createElementNS(NS, n); for (const q in a) e.setAttribute(q, a[q]); (p || g).appendChild(e); return e; };
  const A = (e, o) => { for (const q in o) e.setAttribute(q, o[q]); };
  const strich = (w, c, p) => el("path", { fill: "none", stroke: c, "stroke-linecap": "round", "stroke-linejoin": "round", "stroke-width": w }, p);
  const schatten = el("ellipse", { fill: "#000", opacity: 0.28 });
  const bein = strich(9, PAP), koerper = el("path", { fill: PAP, stroke: INK, "stroke-width": 5, "stroke-linejoin": "round" }), rand = el("path", { fill: INK, opacity: 0.08 }), linien = strich(11, INK);
  linien.setAttribute("opacity", 0.62); linien.setAttribute("stroke-linecap", "butt");
  const kopf = el("g", {});
  const augen = [0, 1].map((i) => { const c = el("clipPath", { id: k + "c" + i }); const r = el("rect", {}, c); const e = el("ellipse", { fill: INK, "clip-path": `url(#${k}c${i})` }, kopf); return { r, e, g1: el("circle", { fill: "#fff" }, kopf), g2: el("circle", { fill: "#fff" }, kopf), lid: strich(5, INK, kopf), br: strich(7, INK, kopf) }; });
  const mc = el("clipPath", { id: k + "m" }), mcp = el("path", {}, mc);
  const mund = el("path", { fill: INK, stroke: INK, "stroke-width": 6, "stroke-linecap": "round", "stroke-linejoin": "round" }, kopf), zahn = el("path", { fill: "#fff", "clip-path": `url(#${k}m)` }, kopf), fuge = strich(3, INK, kopf);
  const tropfen = el("path", { fill: "#1E88D2", d: "M0 -22 Q16 2 0 12 Q-16 2 0 -22Z" }, kopf);
  const haufen = el("g", {}), lagen = Array.from({ length: 11 }, () => ({ f: el("path", { stroke: INK, "stroke-width": 5, "stroke-linejoin": "round" }, haufen), l: strich(9, INK, haufen) }));
  lagen.forEach((l) => l.l.setAttribute("opacity", 0.45));
  const arme = [0, 1].map(() => ({ a: strich(20, INK), b: strich(11, PAP), h: el("circle", { fill: PAP, stroke: INK, "stroke-width": 5 }) }));
  const n = (v) => v.toFixed(1);
  return { g, hand: (i) => arme[i].pos || [0, 0], zeichne(s, t) {
    const f = s.w / 224, fb = Math.min(f, 1.5), L = s.L * s.sq + Math.sin(t * 3.6) * 3 * f, bl = (t + bonNr * 0.3) % 2.3 < 0.13 ? 1 : 0;
    g.setAttribute("transform", `translate(${n(s.x)} ${n(s.y)}) rotate(${n(s.rot)})`); g.setAttribute("opacity", s.op);
    const lh = 96 * fb * (1 - s.sit), hh = s.heap > 0 ? Math.max(0, s.heap - 1) * 30 : 0, hip = lh + hh;
    A(schatten, { cx: 0, cy: s.sit > 0.5 ? -4 : 2, rx: n(s.w * 0.62), ry: n(14 * fb), opacity: s.heap > 0 || Math.abs(s.rot) > 20 ? 0 : 0.28 });
    const P = (d) => { const u = Math.max(0, 1 - d / L), a = Math.atan2(2 * s.bend * u, L); return [s.bend * u * u, -hip - L * u, a]; };
    const Q = (d, o) => { const p = P(d); return n(p[0] + o * Math.cos(p[2])) + " " + n(p[1] + o * Math.sin(p[2])); };
    const W = s.w / 2, N = 12, li = [], re = [], ob = [], un = [];
    for (let i = 0; i <= N; i++) { li.push(Q(L * i / N, -W)); re.push(Q(L * i / N, W)); }
    for (let i = 0; i <= 20; i++) { ob.push(Q(i % 2 ? -14 * f : 0, -W + s.w * i / 20)); un.push(Q(i % 2 ? L : L - 22 * f, W - s.w * i / 20)); }
    koerper.setAttribute("d", "M" + ob.join("L") + "L" + re.join("L") + "L" + un.join("L") + "L" + li.reverse().join("L") + "Z");
    const ri = []; for (let i = N; i >= 0; i--) ri.push(Q(Math.min(L * i / N, L - 24 * f), W - 28 * f));
    rand.setAttribute("d", "M" + re.slice(0, N).join("L") + "L" + Q(L - 24 * f, W) + "L" + ri.join("L") + "Z");
    let d = "";
    for (let k2 = 0, y = 196; y * f < L - 34 * f; k2++, y += 46) { const a = [96, 70, 112, 84][k2 % 4], b = [38, 46, 34, 42][k2 % 4]; d += "M" + Q(y * f, -84 * f) + "L" + Q(y * f, (-84 + a) * f) + "M" + Q(y * f, (84 - b) * f) + "L" + Q(y * f, 84 * f); }
    A(linien, { d: d || "M0 0", "stroke-width": n(11 * f) });
    /* Beine */
    const B = (sx, b, r) => { const hx = sx * 42 * fb; return s.sit > 0.5 ? `M${n(hx)} -6 Q${n(hx * 1.1)} 40 ${n(hx * 1.15 + r * 0.3)} ${n(96 * fb + b)} h${n(sx * 26 * fb)}` : `M${n(hx)} ${n(-hip)} L${n(hx * 1.1)} ${n(-6 - b)} h${n(sx * 26 * fb)}`; };
    A(bein, { d: B(-1, s.b1, 0) + B(1, s.b2, 0), "stroke-width": n(10 * fb), opacity: s.heap > 1 ? 0 : 1 });
    /* Gesicht */
    const p = P(84 * f); kopf.setAttribute("transform", `translate(${n(p[0])} ${n(p[1])}) rotate(${n(p[2] * 57.3 + s.tilt)}) scale(${n(f * 100) / 100})`);
    const ry = 17 * s.es, rx = 11 * s.es, lid = Math.max(s.lid, bl);
    augen.forEach((a, i) => {
      const sx = i ? 1 : -1, cx = sx * 38 + s.gx, cy = s.gy, o = -ry + 2 * ry * lid, un2 = ry - 2 * ry * s.low;
      A(a.r, { x: cx - 40, y: n(cy + o), width: 80, height: n(Math.max(0, un2 - o)) }); A(a.e, { cx: n(cx), cy: n(cy), rx: n(rx), ry: n(ry) });
      const sicht = lid < 0.3 ? 1 : 0; A(a.g1, { cx: n(cx + rx * 0.3), cy: n(cy - ry * 0.38), r: n(rx * 0.33), opacity: sicht }); A(a.g2, { cx: n(cx - rx * 0.35), cy: n(cy + ry * 0.4), r: n(rx * 0.18), opacity: s.es > 1.5 ? sicht : 0 });
      const lx = rx * 1.3; A(a.lid, { d: `M${n(cx - lx)} ${n(cy + o)} Q${n(cx)} ${n(cy + o - 3 + lid * 5)} ${n(cx + lx)} ${n(cy + o)}`, opacity: lid > 0.15 ? 1 : 0 });
      const by = -ry - 13 - s.bh - (i ? s.bs : 0), bw = 21, dy = s.ba * 21; /* innen = -sx */
      A(a.br, { d: `M${n(sx * 38 + sx * bw)} ${n(by + dy)} Q${n(sx * 38)} ${n(by - 7)} ${n(sx * 38 - sx * bw)} ${n(by - dy)}` });
    });
    const my = 50, k3 = s.kau ? Math.abs(Math.sin(t * 13)) * s.kau : 0, mo = s.mo * (1 - 0.8 * k3), e1 = -s.mc * 0.5 - s.ms, e2 = -s.mc * 0.5 + s.ms * 0.4;
    const md = `M${n(-s.mw)} ${n(my + e1)} Q0 ${n(my + s.mc)} ${n(s.mw)} ${n(my + e2)}` + (mo > 0.5 ? ` Q${n(s.mw * 0.7)} ${n(my + s.mc + mo * 1.3)} 0 ${n(my + s.mc + mo * 1.3)} Q${n(-s.mw * 0.7)} ${n(my + s.mc + mo * 1.3)} ${n(-s.mw)} ${n(my + e1)}Z` : "");
    A(mund, { d: md, fill: mo > 0.5 ? INK : "none" }); mcp.setAttribute("d", md);
    A(zahn, { d: `M${-s.mw} ${my - 30} H${s.mw} V${n(my + s.mc * 0.75 + mo * 0.42)} H${-s.mw}Z`, opacity: s.zahn > 0.5 && mo > 4 ? 1 : 0 });
    A(fuge, { d: [-0.4, 0, 0.4].map((q) => `M${n(q * s.mw)} ${n(my + s.mc * 0.4)}V${n(my + s.mc * 0.75 + mo * 0.4)}`).join(""), opacity: s.zahn > 0.5 && s.mc < 0 && mo > 4 ? 0.6 : 0 });
    const tr = (t * 0.9) % 1; A(tropfen, { transform: `translate(88 ${n(-30 + tr * 60)})`, opacity: s.sweat ? n(1 - tr * tr) : 0 });
    /* Papierhaufen */
    lagen.forEach((l, i) => {
      const q = Math.min(1, Math.max(0, s.heap - i)), sg = i % 2 ? 1 : -1, b = s.hw / 2 * (1 - i * 0.045) * (0.88 + 0.12 * q), y = -i * 30 * q, off = sg * (14 + (i * 37) % 22), t1 = sg * 9, wv = 12 + (i * 7) % 9;
      A(l.f, { d: `M${n(-b + off)} ${n(y - t1)} Q${n(-b + off - 26)} ${n(y - 22 - t1)} ${n(-b + off)} ${n(y - 44 - t1)} Q${n(-b * 0.3 + off)} ${n(y - 44 - t1 - wv)} ${n(off)} ${n(y - 44)} T${n(b + off)} ${n(y - 44 + t1)} Q${n(b + off + 26)} ${n(y - 22 + t1)} ${n(b + off)} ${n(y + t1)} Q${n(b * 0.3 + off)} ${n(y + t1 + wv)} ${n(off)} ${n(y)} T${n(-b + off)} ${n(y - t1)}Z`, fill: i % 2 ? PAP : "#DCD8CC", opacity: q > 0 ? 1 : 0 });
      let z = ""; for (let m = 0; m < 9; m++) { const x0 = -b * 0.9 + off + m * b * 0.205, u = (x0 - off) / b, yy = y - 22 + t1 * u - Math.sin(-u * 3.14) * wv * 0.5 * -1, ln = b * [0.13, 0.08, 0.04][m % 3]; z += `M${n(x0)} ${n(yy)}l${n(ln)} ${n(ln * 0.02)}`; }
      A(l.l, { d: z, opacity: q > 0.5 ? 0.42 : 0 });
    });
    /* Arme */
    const fa = Math.min(f, 1.9), ps = P(190 * f);
    arme.forEach((a, i) => {
      const sx = i ? 1 : -1, x0 = ps[0] + sx * (W - 5), y0 = ps[1], x1 = x0 + s["ax" + (i + 1)] * fa, y1 = y0 + s["ay" + (i + 1)] * fa, cx = x0 + (x1 - x0) * 0.5 + sx * 42 * fa, cy = y0 + (y1 - y0) * 0.45 + 14 * fa;
      const dd = `M${n(x0)} ${n(y0)}Q${n(cx)} ${n(cy)} ${n(x1)} ${n(y1)}`; A(a.a, { d: dd, "stroke-width": n(21 * fa) }); A(a.b, { d: dd, "stroke-width": n(12 * fa) }); A(a.h, { cx: n(x1), cy: n(y1), r: n(14 * fa) });
      a.pos = [x1, y1];
    });
  } };
}

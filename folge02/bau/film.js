window.__timelines = window.__timelines || {};
const TK = /*TAKT*/;
const V = TK.V, D = TK.D, W = (s, n) => TK.w[s][n][0], WE = (s, n) => TK.w[s][n][1];
const tl = gsap.timeline(); /* kommt unten in die pausierte Haupt-Zeitachse, damit die Uhr IMMER zuletzt zeichnet */
const S = (q, v) => gsap.set(q, v), $ = (q) => document.getElementById(q);
const F = (q, a, b, t) => tl.fromTo(q, a, Object.assign({ immediateRender: false }, b), t);
const P = (o, v, t, d, e) => tl.to(o, Object.assign({ duration: d, ease: e || "power2.inOut" }, v), t);
const B1 = macheBon("bon1"), B2 = macheBon("bon2"), B3 = macheBon("bon3"), B4 = macheBon("bon4");
const b = Object.assign({}, NEUTRAL, M.triumph, { op: 0 }), c = Object.assign({}, NEUTRAL, M.ertappt, { op: 1 }), e = Object.assign({}, NEUTRAL, M.ertappt, { op: 1 }), q = Object.assign({}, NEUTRAL, M.triumph, { op: 1 });
const cam = { x: 540, y: 960, s: 1, r: 0, ruck: 0 }, tag = { n: 1 };
/* ---------- Startzustände ---------- */
S("#tagraum,#ht,#tagfig", { opacity: 0 }); S("#dunkel", { opacity: 0.34 });
S("#hh", { x: 440, y: 1120, rotation: -3, svgOrigin: "0 400" }); S("#prueck", { opacity: 0 });
S("#h2", { x: 330, y: 2700, svgOrigin: "0 0" }); S("#blatt2", { opacity: 0, scaleX: 0.13, skewY: -3, svgOrigin: "1330 1120" }); S("#geb", { x: -700, y: 1500, svgOrigin: "0 0" }); S("#offen", { x: 1500, y: 1700, svgOrigin: "0 0" });
S(".pcoin", { opacity: 0 }); S("#wellen", { opacity: 0 }); S("#lichtkegel", { opacity: 0 });
S("#essen > g", { opacity: 0 }); S("#koffer", { opacity: 0, x: 1400, y: 1440 }); S("#fass", { y: 2000 });
S("#geraet", { svgOrigin: "0 0" }); S("#tischhandy", { opacity: 0 }); tl.set("#tischhandy", { opacity: 1 }, V[2] + 1);
/* ---------- 1 Handy, Hand dreht es um ---------- */
F("#hh", { y: 1120, rotation: -3, scale: 1.06 }, { y: 1085, rotation: 1, scale: 1, duration: 1.5, ease: "power2.out" }, 0);
P(cam, { s: 1.09 }, 0, 3.2, "none");
tl.fromTo("#schein", { opacity: 1 }, { opacity: 0.55, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);
const u = W(1, 5);
P("#hh", { rotation: -9, y: 1060 }, u - 0.1, 0.35);
F("#geraet", { scaleX: 1 }, { scaleX: 0.02, duration: 0.24, ease: "power2.in" }, u + 0.1);
tl.set("#pvorn", { opacity: 0 }, u + 0.34); tl.set("#prueck", { opacity: 1 }, u + 0.34);
tl.to("#geraet", { scaleX: 1, duration: 0.3, ease: "back.out(1.5)" }, u + 0.34);
P("#schein", { opacity: 0 }, u + 0.2, 0.25); P("#dunkel", { opacity: 0.55 }, u + 0.2, 0.3);
P("#hh", { rotation: 4, y: 1130 }, u + 0.5, 0.5); P("#hh", { rotation: 0 }, u + 1.0, 0.6, "sine.inOut");
/* ---------- 2 Es klingelt, Tür ---------- */
const k0 = V[2] - 0.34;
[k0, k0 + 0.53, W(2, 2) + 0.12].forEach((t) => {
  F("#klingel", { rotation: -9, svgOrigin: "1831 810" }, { rotation: 9, duration: 0.05, yoyo: true, repeat: 9, ease: "none" }, t); tl.set("#klingel", { rotation: 0 }, t + 0.52);
  F("#wellen", { opacity: 1, scale: 0.8, svgOrigin: "1831 870" }, { opacity: 0, scale: 1.25, duration: 0.55, ease: "power1.out" }, t);
});
P("#hh", { y: 2500, rotation: 14 }, k0 + 0.05, 0.42, "power2.in"); P("#dunkel", { opacity: 0.12 }, k0 + 0.1, 0.4);
P(cam, { x: 1620, s: 1.05 }, k0 + 0.02, 0.6, "power3.inOut");
const t0 = W(2, 2) + 0.12;
P(cam, { x: 1560, y: 1020, s: 1.16 }, t0, 0.7);
tl.set(b, { op: 1, x: 1510, y: 1446, w: 224, L: 400, ax1: -50, ay1: 100, ax2: 66, ay2: -130 }, t0 - 0.05); tl.set("#koffer", { opacity: 1, x: 1372, y: 1446 }, t0);
F("#blatt", { scaleX: 1, skewY: 0, svgOrigin: "1330 1120" }, { scaleX: 0.13, skewY: -3, duration: 0.5, ease: "power3.out" }, t0);
P("#lichtkegel", { opacity: 1 }, t0, 0.3);
P(b, { L: 440 }, t0 + 0.3, 0.25, "back.out(3)"); P(b, { ay2: -170, ax2: 50 }, t0 + 0.4, 0.2);
tl.to(b, { ax2: 84, duration: 0.16, yoyo: true, repeat: 5, ease: "sine.inOut" }, t0 + 0.6);
P(cam, { x: 1540, y: 1010, s: 1.3 }, W(2, 7), 0.55, "power3.inOut");
P(b, { bh: 14, bs: 14 }, W(2, 8), 0.15);
/* er tritt ein */
const e0 = W(2, 9) - 0.05;
tl.set("#blatt", { opacity: 0 }, e0 + 0.05); tl.set("#blatt2", { opacity: 1 }, e0 + 0.05);
const geh = (o, t, n, d, h) => { for (let i = 0; i < n; i++) { const k = i % 2 ? "b1" : "b2"; tl.to(o, { [k]: h || 34, duration: d / 2, yoyo: true, repeat: 1, ease: "sine.inOut" }, t + i * d); tl.to(o, { rot: i % 2 ? 4 : -4, duration: d, ease: "sine.inOut" }, t + i * d); } tl.to(o, { rot: 0, duration: 0.15 }, t + n * d); };
geh(b, e0, 5, 0.19);
P(b, { x: 1620, y: 1600, w: 290, L: 560 }, e0, 0.95, "power1.inOut"); P("#koffer", { x: 1400, y: 1600, scale: 1.25 }, e0, 0.95, "power1.inOut");
P(cam, { x: 1620, y: 960, s: 1 }, e0, 0.9); P(b, { ax2: 44, ay2: 110 }, e0, 0.4);
P("#koffer", { y: 1590 }, e0 + 0.95, 0.08, "power2.out"); P("#koffer", { y: 1604 }, e0 + 1.03, 0.1, "power2.in");
P(b, { sq: 0.94 }, e0 + 1.0, 0.1); P(b, { sq: 1 }, e0 + 1.1, 0.25, "back.out(3)");
/* ---------- 3 Er hält die Hand auf ---------- */
const d0 = V[3] - 0.15;
P(b, Object.assign({}, M.treu, { ax1: -124, ay1: 40 }), d0, 0.35, "back.out(1.4)"); tl.set(b, { zahn: 0 }, d0);
P(cam, { x: 1600, y: 1000, s: 1.1 }, d0, 1.2); P("#koffer", { x: 1850, y: 1640 }, d0, 0.5);
F("#geb", { x: -420, y: 1560, rotation: 0 }, { x: 130, y: 1010, duration: 0.55, ease: "power3.out" }, W(3, 2));
const mz = [0, 1, 2].map(() => ({ o: 0, f: 0, g: 0 }));
mz.forEach((m, i) => {
  const t = W(3, 3) + 0.15 + i * 0.3;
  tl.set(m, { o: 1 }, t); P(m, { f: 1 }, t, 0.3, "power2.in");
  tl.to("#geb", { rotation: 5, duration: 0.07, yoyo: true, repeat: 1 }, t); tl.to(b, { ay1: 54, duration: 0.07, yoyo: true, repeat: 1 }, t + 0.3);
});
P("#geb", { x: -560, y: 1600 }, W(3, 6), 0.45, "power2.in");
tl.to(b, { gx: -7, gy: 5, duration: 0.2 }, W(3, 3)); tl.to(b, { gx: 0, gy: 0, duration: 0.2 }, W(3, 7));
tl.to(b, { tilt: -9, duration: 0.45, ease: "sine.inOut" }, W(3, 7)); P(cam, { s: 1.2, x: 1610, y: 980 }, W(3, 7), 0.9);
const c0 = W(3, 9);
P(b, { lid: 0.15, mw: 26, mc: 14, ba: 0.3 }, c0 + 0.1, 0.25);
/* Münzen verschwinden im Papier */
mz.forEach((m, i) => P(m, { g: 1 }, c0 + 0.12 + i * 0.06, 0.28, "power2.in"));
P(b, { ax1: 30, ay1: 70 }, c0 + 0.12, 0.3); P(b, { L: 590 }, c0 + 0.45, 0.2, "back.out(3)");
/* ---------- 4 Sofa ---------- */
const s0 = V[4] - 0.18, hin = W(4, 5);
P(cam, { x: 540, y: 960, s: 1 }, s0, 0.95); 
geh(b, s0, 6, 0.15, 44);
P(b, { x: 420, y: 1500, w: 224, L: 440, ax1: -44, ay1: 90 }, s0, hin - s0 - 0.12, "power1.inOut"); P(b, { lid: 0.2, mw: 30, mc: 14, ba: -0.1, es: 1.3 }, s0, 0.3);
P("#koffer", { x: 960, y: 1480, scale: 1 }, s0, 0.9);
P(b, { y: 1275 }, hin - 0.12, 0.2, "power2.out"); tl.set(b, { sit: 1 }, hin + 0.06); P(b, { y: 1306, x: 330 }, hin + 0.08, 0.17, "power2.in");
F("#asofa", { scaleY: 1, svgOrigin: "480 1440" }, { scaleY: 0.93, duration: 0.08, yoyo: true, repeat: 1 }, hin + 0.24);
P(b, { sq: 0.82 }, hin + 0.25, 0.08); P(b, { sq: 1 }, hin + 0.33, 0.4, "elastic.out(1,0.5)");
P(b, Object.assign({}, M.gemuet, { ax1: -6, ay1: -96, ax2: 6, ay2: -96, bend: -46 }), hin + 0.5, 0.45);
P(cam, { x: 500, y: 1000, s: 1.16 }, hin + 0.35, 1.5); tl.to(b, { b2: -34, duration: 0.24, yoyo: true, repeat: 7, ease: "sine.inOut" }, hin + 0.7);
tl.set(tag, { n: 2 }, s0 + 0.3); tl.set(tag, { n: 182 }, V[6] - 0.1); tl.set(tag, { n: 365 }, V[7]); P(tag, { n: 29.99 }, W(4, 0) + 0.3, V[5] - 0.3 - W(4, 0) - 0.3, "power1.in");
/* ---------- 5 Kühlschrank ---------- */
const r0 = V[5] - 0.3;
P(cam, { x: -540, y: 960, s: 1 }, r0, 0.5, "power3.inOut");
tl.set(b, { x: -690, y: 1500, sit: 0, bend: 0, L: 440, w: 232, ax1: -44, ay1: 90, ax2: 90, ay2: -10, b2: 0 }, r0 + 0.2); tl.set(b, M.gierig, r0 + 0.2);
P(cam, { x: -580, y: 1000, s: 1.14 }, r0 + 0.5, 1.9, "none");
const fr = r0 + 0.5;
[[-400, 920], [-330, 1060], [-390, 1210], [-340, 1370]].forEach(([x, y], i) => {
  const t = fr + i * 0.36, id = "#e" + i, L = 440 + 50 * i;
  F(id, { opacity: 1, x: x, y: y, scale: 1, rotation: 0 }, { x: -560, y: 1060 - i * 50, rotation: -40, duration: 0.17, ease: "power1.out" }, t);
  tl.to(id, { x: -688, y: 1100 - 50 * i, scale: 0.3, rotation: -120, duration: 0.15, ease: "power1.in" }, t + 0.17); tl.to(id, { opacity: 0, duration: 0.03 }, t + 0.31);
  P(b, { ax2: 120, ay2: 10 }, t - 0.05, 0.12); P(b, { ax2: 26, ay2: -60 }, t + 0.14, 0.16);
  tl.set(b, { kau: 1 }, t + 0.32); P(b, { L: L + 50 }, t + 0.32, 0.22, "back.out(3.5)");
});
const sat = fr + 1.55; tl.set(b, { kau: 0, zahn: 0 }, sat); P(b, Object.assign({}, M.satt, { ax2: -40, ay2: 60, ax1: 40, ay1: 60 }), sat, 0.25);
tl.to(b, { sq: 0.95, duration: 0.14, yoyo: true, repeat: 1 }, sat + 0.1);
/* ---------- 6 halbes Sofa ---------- */
const h0 = V[6] - 0.28;
P(cam, { x: 540, y: 960, s: 1 }, h0, 0.5, "power3.inOut"); S("#abildrahmen", { svgOrigin: "235 770" });
tl.set(b, Object.assign({}, M.gemuet, { x: 330, y: 1310, sit: 1, w: 250, L: 460, bend: -50, ax1: -6, ay1: -90, ax2: 60, ay2: 60 }), h0 + 0.2); tl.set("#koffer", { opacity: 1 }, h0);
[[W(6, 2) - 0.05, 290, 485, 330], [W(6, 3) + 0.1, 330, 510, 345], [W(6, 6), 384, 535, 366]].forEach(([t, w, L, x]) => {
  P(b, { w: w, L: L, x: x }, t, 0.3, "back.out(2.4)"); F("#asofa", { scaleY: 1, svgOrigin: "480 1440" }, { scaleY: 0.95, duration: 0.09, yoyo: true, repeat: 1 }, t + 0.05);
});
P(b, { heap: 2, hw: 560 }, W(6, 6) + 0.2, 0.4, "power2.out"); P("#abildrahmen", { rotation: 12 }, W(6, 6) + 0.1, 0.4, "elastic.out(1,0.4)");
P(b, Object.assign({}, M.triumph, { ax2: 40, ay2: -80 }), W(6, 6) + 0.15, 0.3); P(cam, { s: 1.07, y: 990, x: 500 }, W(6, 4), 1.0);
/* ---------- 7 Der ganze Raum ---------- */
const g0 = V[7] - 0.05;
P(cam, { x: 540, y: 960, s: 1 }, g0, 0.5); P("#kal", { y: 1300, rotation: 60, svgOrigin: "697 840" }, g0 + 0.55, 0.7, "power2.in");
[[g0 + 0.05, 500, 560, 4, 760, 1380], [W(7, 2), 520, 625, 6, 980, 1500], [W(7, 3) + 0.05, 535, 700, 8, 1240, 1640], [W(7, 3) + 0.65, 550, 755, 11, 1440, 1780]].forEach(([t, w, L, hp, hw, y], i) => {
  P(b, { w: w, heap: hp, hw: hw, L: L, x: 464, y: y, mo: 8 }, t, 0.34, "back.out(1.7)");
  P(b, { bend: [-12, 0, 0, 0][i] }, t, 0.3); tl.to(cam, { ruck: 10, duration: 0.045, yoyo: true, repeat: 5 }, t + 0.12);
});
P("#alampe", { rotation: -38, svgOrigin: "930 690" }, W(7, 3), 0.5, "back.out(2)"); P("#abildrahmen", { y: 900, rotation: 70 }, W(7, 2), 0.7, "power2.in");
P("#koffer", { x: 1300, rotation: 50 }, W(7, 2), 0.5); P("#tisch", { y: 500 }, W(7, 2), 0.5, "power2.in");
P(b, { ax1: -30, ay1: 110, ax2: 30, ay2: 110 }, W(7, 1), 0.4);
const m0 = W(7, 5) - 0.1;
P(b, Object.assign({}, M.mitleid, { gx: -9 }), m0, 0.5); P(b, { x: 660, ax1: 30, ay1: 100, ax2: -40, ay2: 90 }, W(7, 7) - 0.1, 0.4); tl.set(b, { zahn: 0 }, m0 + 0.1); P(b, { mo: 0 }, m0, 0.1);
P("#dunkel", { opacity: 0.3 }, m0, 0.4);
F("#h2", { x: 312, y: 2500, scale: 0.9, rotation: 16 }, { x: 312, y: 1400, rotation: -3, duration: 0.55, ease: "power3.out" }, W(7, 7) - 0.05);
tl.fromTo("#schein2", { opacity: 0.3 }, { opacity: 1, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, W(7, 7));
P(b, { gy: 9 }, W(7, 8), 0.25); P("#h2", { y: 1385, scale: 0.96, rotation: 1 }, W(7, 10), 0.3, "back.out(2)"); tl.to("#h2", { rotation: -1, duration: 0.5, ease: "sine.inOut" }, W(7, 12));
P(b, { tilt: -6, mw: 28, mc: -12 }, W(7, 10), 0.4); tl.to(b, { tilt: 5, duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(7, 12));
/* ---------- 8 Alles steht Kopf ---------- */
const z0 = W(8, 1) - 0.12;
P("#h2", { y: 2700, rotation: 20 }, V[8] - 0.2, 0.4, "power2.in"); P(b, M.ertappt, V[8] - 0.15, 0.2); P(b, { gy: 0, gx: 6 }, V[8] - 0.1, 0.1);
P(cam, { r: 180, y: 1180 }, z0, 0.95, "power3.inOut"); tl.to(cam, { s: 1.16, duration: 0.47, yoyo: true, repeat: 1, ease: "sine.inOut" }, z0);
P(b, { w: 120, L: 200, heap: 0, hw: 200, y: 1400, x: 560 }, z0, 0.5, "power2.in"); tl.set(b, { op: 0 }, z0 + 0.5); tl.set("#koffer,#tisch", { opacity: 0 }, z0 + 0.45);
P("#tagraum,#ht", { opacity: 1 }, z0 + 0.3, 0.3, "none"); P("#dunkel", { opacity: 0 }, z0 + 0.25, 0.3); P("#kopfv", { opacity: 0 }, z0 + 0.3, 0.25); P("#schnee", { opacity: 0 }, z0 + 0.2, 0.2);
Object.assign(c, { x: 430, y: 1010, w: 112, L: 205, ax1: -60, ay1: -120, ax2: 60, ay2: -120, sweat: 0, rot: 0 });
tl.set("#tagfig", { opacity: 1 }, z0 + 0.58); P(c, { y: 1438, rot: 360 }, z0 + 0.58, 0.42, "power2.in"); tl.set(c, { rot: 0 }, z0 + 1.01);
P(c, { sq: 0.6 }, z0 + 1.0, 0.07); P(c, { sq: 1 }, z0 + 1.07, 0.45, "elastic.out(1,0.4)"); P(c, { ax1: -40, ay1: 90, ax2: 40, ay2: 90 }, z0 + 1.1, 0.3);
tl.set(c, { sweat: 1 }, z0 + 1.3); P(c, { w: 150, L: 270 }, z0 + 1.35, 0.45, "back.out(1.6)");
tl.to(c, { gx: -9, duration: 0.14 }, W(8, 5)); tl.to(c, { gx: 9, duration: 0.14 }, W(8, 6) + 0.1);
F("#offen", { x: 1400, y: 1900, rotation: 0 }, { x: 800, y: 1330, duration: 0.55, ease: "power3.out" }, W(8, 7));
P(c, { x: 360, ax2: 110, ay2: -20 }, W(8, 8), 0.3);
for (let i = 0; i < 5; i++) {
  const t = W(8, 9) + 0.1 + i * 0.3;
  F("#p" + i, { opacity: 1, x: 486, y: 1250, scale: 0.7 }, { y: 1130, duration: 0.15, ease: "power2.out" }, t);
  tl.to("#p" + i, { x: 660 + i * 40, scale: 1, rotation: 360, duration: 0.3, ease: "none" }, t); tl.to("#p" + i, { y: 1306 - (i % 2) * 26, duration: 0.15, ease: "power2.in" }, t + 0.15);
  tl.to("#offen", { y: 1340, duration: 0.05, yoyo: true, repeat: 1 }, t + 0.3); tl.to(c, { ay2: -44, duration: 0.07, yoyo: true, repeat: 1 }, t);
}
P(c, { ba: 0.5, mw: 24, mc: -10, mo: 0, gx: 8 }, W(8, 14), 0.3);
/* ---------- 9 Zwei Fenster ---------- */
const n0 = V[9] - 0.3;
P("#fass", { y: 0 }, n0, 0.5, "power3.inOut"); tl.set("#hn", { opacity: 1 }, n0); tl.set("#nachtraum", { opacity: 0 }, z0 + 1); P("#ht,#haus,#tagfig", { opacity: 0 }, V[9] - 0.08, 0.1, "none"); P("#kopfv", { opacity: 0.75 }, V[9] - 0.05, 0.1); P("#schnee", { opacity: 1 }, n0 + 0.2, 0.3);
Object.assign(e, { x: 659, y: 1306, w: 128, L: 200, sweat: 1, ax1: -20, ay1: 70, ax2: 20, ay2: 70, gx: 0 });
S(".rs", { opacity: 0 });
const ta = W(9, 1), te = W(9, 6);
for (let i = 0; i < 18; i++) { const t = ta + (te - ta) * i / 17; F("#rs" + i, { opacity: 1, y: -Math.max(10, Math.min(130, 430 - 25 * i)) }, { opacity: 1, y: 0, duration: 0.13, ease: "power2.in" }, t); }
F("#blaus", { y: -500, opacity: 1 }, { y: 0, opacity: 1, duration: 0.25, ease: "bounce.out" }, n0 + 0.5);
P(e, { gx: -9, gy: 6 }, ta, 0.15); P(e, { gy: -9 }, ta + 0.2, te - ta, "none"); tl.to("#turm", { x: 5, duration: 0.09, yoyo: true, repeat: 7, ease: "sine.inOut" }, te + 0.1);
P(e, { L: 170, ba: 0.6, mc: -10, mo: 0, mw: 20 }, te + 0.1, 0.25); tl.to("#blaus", { y: -34, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.out" }, W(9, 10)); tl.to(e, { y: 1272, gy: 8, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.out" }, W(9, 10));
/* ---------- 10 Klingelschilder ---------- */
const q0 = V[10] - 0.3;
P("#oben", { opacity: 0 }, q0, 0.2, "power1.out"); P("#fass", { y: -1920 }, q0, 0.65, "power3.inOut"); P("#kopfv", { opacity: 0.9 }, q0, 0.5);
Object.assign(q, { x: 935, y: 1740, w: 224, L: 700, ax1: -60, ay1: 100, ax2: 30, ay2: 110 });
const kd = W(10, 2); P(q, { L: 760 }, kd, 0.3, "back.out(3)"); P(q, Object.assign({}, M.treu, { bh: 18 }), kd, 0.2); tl.set(q, { zahn: 0 }, kd);
S("#zeileA,#zeileB,#zeileC", { opacity: 0, y: 0 });
const kn = { A: 0, B: 0, C: 0 };
[[3, "A", 791], [4, "B", 965], [5, "C", 1139]].forEach(([n, k, y]) => { const t = W(10, n) + 0.05; P(q, { ax1: 720 - (935 - 107) + 20, ay1: y - (1740 - 96 - 760 + 190) }, t - 0.16, 0.16); tl.to(kn, { [k]: 1, duration: 0.04 }, t); tl.to(kn, { [k]: 0, duration: 0.2 }, t + 0.1); });
P(q, { ax1: -50, ay1: 100, tilt: 6 }, W(10, 6), 0.3);
/* Hand drückt die Knöpfe: Knopfmitte x 720, y 791 / 965 / 1139 */
const zu = (y) => ({ ax1: 720 - (935 - 107) + 20, ay1: y - (1740 - 96 - 760 + 190) });
[["A", 9, 791], ["B", 11, 965], ["C", 14, 1139]].forEach(([k, n, y]) => {
  const t = W(10, n) - 0.08; P(q, { A: M.gemuet, B: M.satt, C: M.triumph }[k], t - 0.1, 0.25); P(q, zu(y), t - 0.25, 0.25); P(q, { gx: -9, gy: (y - 965) / 20 }, t - 0.25, 0.2);
  F("#zeile" + k, { opacity: 1, scaleX: 0, svgOrigin: "120 0" }, { opacity: 1, scaleX: 1, duration: 0.24, ease: "power3.out" }, t); tl.to(kn, { [k]: 1, duration: 0.05 }, t); tl.to(kn, { [k]: 0, duration: 0.5 }, t + 0.45);
});
P(q, Object.assign({}, M.treu, { ax1: -50, ay1: 100, gx: -6, gy: 0, lid: 0.1, es: 1.5 }), W(10, 16), 0.35); tl.set(q, { zahn: 0 }, W(10, 16) + 0.05);
const f0 = TK.f0;
/* ---------- 11 Kommentarblase ---------- */
S("#blase", { opacity: 0 });
F("#blase", { opacity: 1, scale: 0, svgOrigin: "206 1520" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V[11] - 0.05);
tl.to("#blase", { scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(11, 5) + 0.1);
for (let i = 0; i < 6; i++) { tl.set("#strich", { opacity: 0 }, V[11] + 0.7 + i * 0.6); tl.set("#strich", { opacity: 1 }, V[11] + 1.0 + i * 0.6); }
P(q, Object.assign({}, M.triumph, { ax1: 690 - (935 - 107), ay1: 1385 - (1740 - 96 - 760 + 190), gx: -9, gy: 9, tilt: -4 }), V[11] - 0.05, 0.35, "back.out(1.5)"); tl.set(q, { zahn: 1 }, V[11]);
P(q, { lid: 0, es: 1.5, bh: 18 }, f0 + 0.2, 0.3);
["A", "B", "C"].forEach((k, i) => [0, 1].forEach((r) => { const t = f0 + 0.1 + i * 0.35 + r * 1.3; if (t < D - 0.3) { tl.to(kn, { [k]: 1, duration: 0.06 }, t); tl.to(kn, { [k]: 0, duration: 0.25 }, t + 0.1); } }));
P(q, { tilt: -7 }, f0 + 0.2, 0.5, "sine.inOut"); P(q, { bh: 20, tilt: 2 }, f0 + 0.9, 0.5, "sine.inOut"); P(q, { bh: 8, tilt: -2, L: 740 }, f0 + 1.5, 0.4, "sine.inOut");
/* ---------- reiner Zustand aus der Zeit ---------- */
const hl = $("hudlabel"), hw = $("hudwert"), haus = $("haus"), kz = $("kalzahl"), fl = $("flap"), flo = document.querySelectorAll(".flocke"), wo = document.querySelectorAll(".wolke"), st = document.querySelectorAll(".stern"), sky = document.querySelectorAll(".sky"), dp = [$("dampf"), $("dampf2")];
const zahl = (n, k) => { const s = Math.abs(n).toFixed(k).split("."); s[0] = s[0].replace(/\B(?=(\d{3})+$)/g, "."); return s.join(",") + " €"; };
const lauf = (t, a, b, x, y) => { const p = Math.min(1, Math.max(0, (t - a) / (b - a))); return x + (y - x) * (1 - Math.pow(1 - p, 2.2)); };
const BL = "#8FD3FF", RO = "#FF4D4D", setT = (e, s) => { if (e.textContent !== s) e.textContent = s; };
const he = TK.hell;
function hud(t) {
  let l, s, f = RO;
  if (t < k0 + 0.3) { l = "Kontostand"; s = "-1.500 €"; }
  else if (t < W(3, 3) + 0.4) { l = "Tag 1: Bon bekommt"; s = "0,00 €"; f = "#DCE8F4"; }
  else if (t < W(4, 0) + 0.3) { l = "Kosten pro Tag"; s = zahl([0.2, 0.3, 0.4][Math.min(2, Math.floor((t - W(3, 3) - 0.4) / 0.3))], 2); }
  else if (t < r0 + 0.2) { const n = Math.floor(tag.n); l = "Tag " + n; s = zahl(n * 145.35 / 365, 2); }
  else if (t < h0 + 0.2) { l = "Nach 1 Monat"; s = zahl(lauf(t, r0 + 0.2, W(5, 7), 11.55, 11.95), 2); }
  else if (t < g0 + 0.1) { l = "Nach 6 Monaten"; s = zahl(lauf(t, h0 + 0.3, W(6, 6) + 0.3, 11.95, 72.68), 2); }
  else if (t < W(7, 6)) { l = "Nach 12 Monaten"; s = zahl(lauf(t, g0 + 0.2, W(7, 3) + 0.8, 72.68, 145.35), 2); }
  else if (t < he[0]) { l = "Kontostand, weiterhin"; s = "-1.500 €"; }
  else if (t < W(8, 9)) { l = "Kontostand"; s = "+1.500 €"; f = "#0F5F98"; }
  else if (t < he[1]) { l = "Zinsen in 12 Monaten"; s = "+" + zahl(lauf(t, W(8, 9), W(8, 14), 0, 8.1), 2); f = "#0F5F98"; }
  else if (t < q0 + 0.3) { l = "145,35 € : 8,10 € ="; s = "× " + lauf(t, ta, te, 1, 17.9).toFixed(1).replace(".", ","); }
  else if (t < W(10, 6)) { l = "Kosten pro Tag"; s = "? Cent"; }
  else { l = "3.500 € im Minus kosten pro Tag"; s = "? Cent"; }
  setT(hl, l); setT(hw, s); hw.style.color = f; hl.style.color = t >= he[0] && t < he[1] ? "#24384C" : "#C6D3E1";
}
function bildzustand(t) {
  const cy = cam.r < 1 ? Math.min(cam.y, 660 + 306 / cam.s) : cam.y, rx = cam.ruck * Math.sin(t * 90);
  haus.setAttribute("transform", `translate(${(540 + rx).toFixed(2)} 960) rotate(${cam.r.toFixed(2)}) scale(${cam.s.toFixed(4)}) translate(${(-cam.x).toFixed(2)} ${(-cy).toFixed(2)})`);
  const px = (540 - cam.x) * 0.12; sky.forEach((e) => e.setAttribute("transform", `translate(${px.toFixed(1)} 0)`));
  B1.zeichne(b, t);
  const scr = (x, y) => [540 + (x - cam.x) * cam.s, 960 + (y - cy) * cam.s], ha = B1.hand(0), h1 = scr(b.x + ha[0], b.y + ha[1] - 26), ma = scr(b.x, b.y - 300);
  mz.forEach((m, i) => { const ox = [0, 48, -42][i], oy = [-22, -62, -64][i]; let x = 262 + (h1[0] + ox - 262) * m.f, y = 1010 + (h1[1] + oy - 1010) * m.f; x += (ma[0] - x) * m.g; y += (ma[1] - y) * m.g; const el = $("c" + i); el.setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(360 * m.f).toFixed(1)}) scale(${(1 - 0.75 * m.g).toFixed(3)})`); el.setAttribute("opacity", m.g >= 0.99 ? 0 : m.o); });
  B2.zeichne(c, t); B3.zeichne(e, t); B4.zeichne(q, t);
  const n = Math.floor(tag.n), fr = tag.n - n; setT(kz, String(n)); kz.setAttribute("font-size", n > 99 ? 66 : 92); kz.setAttribute("y", n > 99 ? 884 : 894); fl.setAttribute("transform", `translate(0 ${(790 * fr).toFixed(1)}) scale(1 ${(1 - fr).toFixed(3)})`); fl.setAttribute("opacity", fr > 0.05 && n < 29 ? 0.95 : 0);
  flo.forEach((f, i) => { const v = 60 + (i * 37) % 60, y = (i * 173 + t * v) % 690 - 20, x = (i * 311) % 1120 - 20 + Math.sin(t * 1.3 + i) * 22 + px; f.setAttribute("cx", x.toFixed(1)); f.setAttribute("cy", y.toFixed(1)); f.style.opacity = x > 90 && x < 820 && y > 270 && y < 660 ? 0.12 : ""; });
  wo.forEach((w, i) => w.setAttribute("transform", `translate(${((t - V[8]) * (14 + i * 9) - 40).toFixed(1)} 0)`));
  st.forEach((s, i) => s.setAttribute("opacity", (0.5 + 0.45 * Math.sin(t * 2.2 + i * 1.7)).toFixed(2)));
  dp.forEach((d, i) => d.setAttribute("transform", `translate(${(Math.sin(t * 2.4 + i) * 7).toFixed(1)} ${(-((t * 26 + i * 9) % 20)).toFixed(1)})`));
  ["A", "B", "C"].forEach((k) => { const v = kn[k]; $("kn" + k).setAttribute("fill", v > 0.5 ? "#8FD3FF" : "#DCE8F4"); $("kn" + k).setAttribute("r", (42 + 12 * v).toFixed(1)); });
}
const haupt = gsap.timeline({ paused: true }), uhr = { t: 0 };
[W(1, 3), W(5, 6), W(6, 6), W(7, 3), W(7, 7), W(7, 13), W(9, 5)].forEach((t) => tl.fromTo("#hudwert", { x: 0 }, { x: 10, duration: 0.045, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t));
TK.cap.forEach((t, i) => { if (i) tl.fromTo("#capin" + i, { scale: 0.9, transformOrigin: "0% 50%" }, { scale: 1, duration: 0.12, ease: "power2.out" }, t); });
haupt.add(tl, 0);
haupt.to(uhr, { t: D, duration: D, ease: "none", onUpdate: () => { hud(uhr.t); bildzustand(uhr.t); } }, 0);
hud(0); bildzustand(0);
window.__timelines["main"] = haupt;

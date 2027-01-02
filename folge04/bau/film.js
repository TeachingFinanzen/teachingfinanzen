window.__timelines = window.__timelines || {};
const TK = /*TAKT*/;
const V = TK.V, D = TK.D, W = (s, n) => TK.w[s][n][0], WE = (s, n) => TK.w[s][n][1];
const tl = gsap.timeline(); /* kommt unten in die pausierte Haupt-Zeitachse, damit die Uhr IMMER zuletzt zeichnet */
const S = (q, v) => gsap.set(q, v), $ = (q) => document.getElementById(q);
const F = (q, a, b, t) => tl.fromTo(q, a, Object.assign({ immediateRender: false }, b), t);
const P = (o, v, t, d, e) => tl.to(o, Object.assign({ duration: d, ease: e || "power2.inOut" }, v), t);
const neu = (o) => Object.assign({}, NEUTRAL, o);
const ziel = (o, i, tx, ty) => { const f = o.w / 224, fa = Math.min(f, 1.9), fb = Math.min(f, 1.5), sx = i === 2 ? 1 : -1; return { ["ax" + i]: (tx - o.x - sx * (o.w / 2 - 5)) / fa, ["ay" + i]: (ty - (o.y - 96 * fb * (1 - o.sit) - o.L + 190 * f)) / fa }; };
const B = {}, O = {
  B: neu(Object.assign({}, M.triumph, { x: 780, y: -560, w: 230, L: 330 })),
  M: neu(Object.assign({}, M.gemuet, { x: 935, y: 1640, w: 230, L: 560 })),
  C: neu(Object.assign({}, M.ertappt, { x: 920, y: 1600, w: 220, L: 520, sweat: 1 })),
  P: neu(Object.assign({}, M.gierig, { x: 880, y: 1700, w: 250, L: 560 })),
  H: neu(Object.assign({}, M.ertappt, { x: 850, y: 1400, w: 250, L: 540 })),
  R: neu(Object.assign({}, M.gierig, { x: 945, y: 1650, w: 224, L: 690 }))
};
for (const k in O) B[k] = macheBon("bon" + k);
const SETS = ["see", "markt", "vergl", "viertel", "haken", "quiz"], cam = {};
SETS.forEach((s) => { cam[s] = { x: 540, y: 960, s: 1, ruck: 0 }; S("#" + s, { opacity: s === "see" ? 1 : 0 }); });
const g = { m: 0 };
/* ---------- Szenenwechsel: eine Welle schwappt durch ---------- */
S("#wisch", { y: 1990 });
let jetzt = "see";
const wechsel = (t, s) => { const alt = jetzt; F("#wisch", { y: 1950 }, { y: -3050, duration: 0.5, ease: "none" }, t); tl.set("#" + alt, { opacity: 0 }, t + 0.25); tl.set("#" + s, { opacity: 1 }, t + 0.25); jetzt = s; return t + 0.25; };
const zappeln = (c, t, n, r) => tl.to(c, { ruck: r || 11, duration: 0.05, yoyo: true, repeat: n || 5 }, t);
/* ---------- 1 Das Handy für einen Euro ---------- */
const se = cam.see; Object.assign(se, { y: 1010, s: 1.04 });
for (let m = 0; m < 24; m++) S("#tg" + m, { opacity: 0 });
S("#preis", { x: 680, y: 1010, rotation: 5 }); S("#ph", { scaleX: 0 }); S("#greif", { x: 860, y: 1780 });
F("#koeder", { rotation: 3, svgOrigin: "430 500" }, { rotation: -3, svgOrigin: "430 500", duration: 1.1, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);
F("#preis", { rotation: 5, scale: 1 }, { rotation: -4, scale: 1.1, duration: 0.7, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);
P("#greif", { x: 700, y: 1500 }, 0.1, W(1, 4) - 0.1, "power2.out"); P(se, { s: 1.1, y: 1030 }, 0, W(1, 9), "none");
const z1 = W(1, 9) - 0.15;
P("#pv", { scaleX: 0 }, z1, 0.13, "power2.in"); P("#ph", { scaleX: 1 }, z1 + 0.13, 0.26, "back.out(1.8)");
tl.set("#telg", { opacity: 0 }, W(1, 5)); tl.set("#telb", { opacity: 1 }, W(1, 5)); zappeln(se, z1 + 0.15, 7);
P("#greif", { x: 790, y: 1640 }, z1 + 0.1, 0.25, "back.out(2)"); P("#greif", { x: 690, y: 1470 }, z1 + 0.7, 0.45);
S("#kopf2", { opacity: 0 }); P("#kopf2", { opacity: 0.8 }, V[2] - 0.1, 0.2); P("#kopf2", { opacity: 0 }, V[2] + 0.55, 0.3); P("#kopf2", { opacity: 0.9 }, W(3, 4) + 0.1, 0.3); tl.set("#kopf2", { opacity: 0 }, V[4] - 0.1);
/* ---------- 2 Hoch zum Boot ---------- */
const c2 = V[2] - 0.2;
P("#preis", { opacity: 0 }, c2 + 0.1, 0.25); P(se, { y: -690, s: 1.08, x: 610 }, c2, 1.0, "power3.inOut");
Object.assign(O.B, ziel(O.B, 1, 575, -745)); tl.to(O.B, { ay2: -130, ax2: 70, duration: 0.3 }, c2 + 0.7); tl.to(O.B, { ax2: 100, duration: 0.18, yoyo: true, repeat: 5, ease: "sine.inOut" }, c2 + 1.0);
F("#boot", { y: 0 }, { y: 14, duration: 0.7, yoyo: true, repeat: 5, ease: "sine.inOut" }, 0);
P(se, { s: 1.2, y: -720, x: 640 }, W(2, 7) - 0.1, 0.5); P(O.B, { bh: 16, bs: 14, L: 350 }, W(2, 7), 0.2);
/* ---------- 3 24 Monatsraten an der Schnur ---------- */
const a3 = W(3, 4), e3 = WE(3, 12) + 0.1;
P(se, { s: 1.0, x: 480, y: -560 }, V[3] - 0.15, a3 - V[3] + 0.15);
P(se, { y: 860 }, a3, e3 - a3, "power1.inOut");
for (let m = 0; m < 24; m++) { const t = V[3] + 0.25 + (e3 - 0.35 - V[3] - 0.25) * Math.pow(m / 23, 0.8); F("#tg" + m, { opacity: 1, scale: 0, svgOrigin: "430 " + (-470 + m * 55) }, { opacity: 1, scale: 1, svgOrigin: "430 " + (-470 + m * 55), duration: 0.22, ease: "back.out(2)" }, t); tl.set(g, { m: m + 1 }, t + 0.1); }
P("#koeder,#greif", { y: "-=70" }, e3 - 0.05, 0.14, "power3.out"); zappeln(se, e3, 5);
/* ---------- 4 Beides getrennt ---------- */
const c4 = wechsel(V[4] - 0.35, "markt"), ma = cam.markt, r4 = W(4, 4);
S("#s646,#s899,#telm,#simm", { opacity: 0 }); P(ma, { s: 1.05, x: 480, y: 1000 }, c4, r4 - c4, "none");
P("#band", { scaleX: 1.15, svgOrigin: "400 1186" }, r4 - 0.15, 0.15); P("#band", { opacity: 0, scaleY: 3 }, r4, 0.14);
P("#ki1", { x: -45, rotation: -3, svgOrigin: "265 1330" }, r4, 0.25, "back.out(2)"); P("#ki2", { x: 65, rotation: 3, svgOrigin: "535 1330" }, r4, 0.25, "back.out(2)"); P("#ki1,#ki2", { rotation: 0 }, r4 + 0.28, 0.2);
P(O.M, M.ertappt, r4, 0.15); tl.set(O.M, { sweat: 1 }, r4 + 0.1); zappeln(ma, r4, 3, 8);
/* ---------- 5 Handy und Tarif einzeln ---------- */
const h5 = W(5, 2) - 0.1, t5 = W(5, 10) - 0.1;
P(ma, { s: 1.12, x: 400, y: 1010 }, V[5] - 0.1, 0.6);
tl.set("#telm", { opacity: 1 }, h5); F("#telm", { x: -45, y: 190 }, { x: -45, y: 0, duration: 0.4, ease: "back.out(1.6)" }, h5);
F("#s646", { opacity: 1, x: 220, y: 1280, scale: 0, rotation: -20 }, { opacity: 1, x: 220, y: 1280, scale: 1, rotation: -5, duration: 0.35, ease: "back.out(2)" }, W(5, 4));
P(ma, { x: 530 }, t5 - 0.3, 0.6); P(O.M, M.treu, W(5, 6), 0.3); tl.set(O.M, { zahn: 0 }, W(5, 6));
tl.set("#simm", { opacity: 1 }, t5); F("#simm", { x: 65, y: 190 }, { x: 65, y: -50, duration: 0.4, ease: "back.out(1.6)" }, t5);
F("#s899", { opacity: 1, x: 575, y: 1280, scale: 0, rotation: 15 }, { opacity: 1, x: 575, y: 1280, scale: 1, rotation: 4, duration: 0.35, ease: "back.out(2)" }, W(5, 12));
P("#telm", { rotation: 6, svgOrigin: "265 1010" }, W(5, 13), 0.25); P("#telm", { rotation: -4, svgOrigin: "265 1010" }, W(5, 13) + 0.3, 0.3); P(O.M, M.mitleid, W(5, 14), 0.3);
/* ---------- 6 Zwei Stapel im Vergleich ---------- */
const c6 = wechsel(V[6] - 0.38, "vergl"), ve = cam.vergl;
S("#t1,#t2,#t3,#luecke", { opacity: 0 }); const wa = { a: 0, b: 0 };
P(wa, { a: 1 }, c6 + 0.05, 0.55, "power2.out"); P(wa, { b: 1 }, W(6, 1), W(6, 3) + 0.3 - W(6, 1), "power1.inOut");
P("#t1", { opacity: 1 }, c6 + 0.4, 0.2); P("#t2", { opacity: 1 }, W(6, 2), 0.2); P("#t3", { opacity: 1 }, W(6, 3) + 0.3, 0.2);
P(ve, { s: 1.06, x: 500, y: 990 }, c6, W(6, 4) - c6, "none");
F("#luecke", { opacity: 1, scale: 1.25, svgOrigin: "590 910" }, { opacity: 1, scale: 1, svgOrigin: "590 910", duration: 0.35, ease: "back.out(2)" }, W(6, 7) - 0.1);
P(ve, { s: 1.12, x: 520, y: 985 }, W(6, 7) - 0.2, 0.5); P(O.C, Object.assign({}, M.mitleid, { L: 430, w: 200 }), W(6, 7), 0.35); tl.set(O.C, { zahn: 0 }, W(6, 7)); tl.to(O.C, { tilt: -7, duration: 0.3, yoyo: true, repeat: 2, ease: "sine.inOut" }, W(6, 9));
/* ---------- 7 Ein Viertel günstiger ---------- */
const c7 = wechsel(V[7] - 0.38, "viertel"), vi = cam.viertel, Pb = O.P;
Object.assign(Pb, ziel(Pb, 1, 640, 1010)); P(vi, { s: 1.05 }, c7, W(7, 7) - c7, "none");
F("#v1,#v2,#v3", { scale: 0.9 }, { scale: 1, duration: 0.3, ease: "back.out(2)" }, c7);
P("#v0", { x: 46, y: -46 }, W(7, 5), 0.2); P("#v0", { x: 78, y: -70, rotation: 7 }, W(7, 7), 0.3, "back.out(2.5)"); zappeln(vi, W(7, 7), 3, 8);
P(Pb, Object.assign({}, M.ertappt, { ax1: -40, ay1: 120 }), W(7, 7), 0.2); tl.set(Pb, { sweat: 1 }, W(7, 7)); P(Pb, { L: 460, x: 900 }, W(7, 7) + 0.1, 0.5); P(vi, { s: 1.12, x: 500, y: 990 }, W(7, 7), 1.0);
/* ---------- 8 Bon hängt selbst am Haken ---------- */
const c8 = wechsel(V[8] - 0.38, "haken"), hk = cam.haken, Hb = O.H;
S("#z1,#z2,#z3", { opacity: 0 }); Object.assign(Hb, { ax1: -60, ay1: -110, ax2: 60, ay2: -110 });
F("#haengt", { rotation: 7, svgOrigin: "850 200" }, { rotation: -5, svgOrigin: "850 200", duration: 0.9, yoyo: true, repeat: 6, ease: "sine.inOut" }, c8);
tl.to(Hb, { b1: 40, duration: 0.18, yoyo: true, repeat: 23, ease: "sine.inOut" }, c8); tl.to(Hb, { b2: 40, duration: 0.18, yoyo: true, repeat: 23, ease: "sine.inOut" }, c8 + 0.18);
F("#tafel", { y: 900 }, { y: 0, duration: 0.5, ease: "back.out(1.2)" }, W(8, 2)); S("#tafel", { y: 900 });
P(hk, { s: 1.05, x: 510 }, c8, V[9] - c8, "none");
F("#z1", { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.25 }, W(8, 7)); F("#z2", { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.25 }, W(8, 11)); F("#z3", { opacity: 1, scale: 1.4, svgOrigin: "560 1160" }, { opacity: 1, scale: 1, svgOrigin: "560 1160", duration: 0.25, ease: "back.out(2)" }, W(8, 13));
P(Hb, M.mitleid, W(8, 9), 0.3); tl.set(Hb, { zahn: 0 }, W(8, 9));
/* ---------- 9 Wegweiser mit A, B, C ---------- */
const c9 = wechsel(V[9] - 0.42, "quiz"), Rb = O.R, qu = cam.quiz;
S("#zeileA,#zeileB,#zeileC,#abo,#blase,#q1,#q2,#antw", { opacity: 0 }); P(qu, { s: 1.04, x: 510, y: 980 }, c9, 3, "none"); P(qu, { s: 1, x: 540, y: 960 }, W(9, 17) - 0.45, 0.35);
F("#q1", { opacity: 1, scale: 0, svgOrigin: "250 1000" }, { opacity: 1, scale: 1, svgOrigin: "250 1000", duration: 0.35, ease: "back.out(1.8)" }, W(9, 2) - 0.1); tl.to("#q1", { rotation: -5, svgOrigin: "250 1000", duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(9, 4));
F("#q2", { opacity: 1, scale: 0, svgOrigin: "595 965" }, { opacity: 1, scale: 1, svgOrigin: "595 965", duration: 0.35, ease: "back.out(1.8)" }, W(9, 7) - 0.1); tl.to("#q2", { y: -22, duration: 0.16, yoyo: true, repeat: 3, ease: "sine.out" }, W(9, 10));
P("#q1,#q2", { opacity: 0 }, W(9, 17) - 0.4, 0.2); P("#antw", { opacity: 1 }, W(9, 17) - 0.35, 0.2);
P(Rb, Object.assign({}, M.treu, { ax1: -50, ay1: 60 }), W(9, 6), 0.3); tl.set(Rb, { zahn: 0 }, W(9, 6)); P(Rb, { tilt: -6, bh: 18 }, W(9, 11), 0.4);
const RZ = neu({ x: 945, y: 1650, w: 224, L: 690 });
[["A", 17, 803, M.gemuet], ["B", 19, 971, M.satt], ["C", 22, 1139, M.triumph]].forEach(([k, n, y, m]) => {
  const t = W(9, n) - 0.08; P(Rb, Object.assign({}, m, ziel(RZ, 1, 765, y), { gx: -9, gy: (y - 976) / 20 }), t - 0.25, 0.25);
  F("#zeile" + k, { opacity: 1, scaleX: 0, svgOrigin: "430 " + y }, { opacity: 1, scaleX: 1, duration: 0.26, ease: "back.out(1.6)" }, t);
});
P(Rb, Object.assign({}, M.treu, { ax1: -50, ay1: 100, gx: -6, gy: 0, es: 1.5 }), WE(9, 24) - 0.1, 0.3); tl.set(Rb, { zahn: 0 }, WE(9, 24));
/* ---------- 10 Kommentarblase ---------- */
F("#blase", { opacity: 1, scale: 0, svgOrigin: "206 1520" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V[10] - 0.05);
tl.to("#blase", { scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(10, 5) + 0.1);
for (let i = 0; i < 4; i++) { tl.set("#strich", { opacity: 0 }, V[10] + 0.7 + i * 0.5); tl.set("#strich", { opacity: 1 }, V[10] + 0.95 + i * 0.5); }
P(Rb, Object.assign({}, M.triumph, ziel(RZ, 1, 690, 1385), { gx: -9, gy: 9 }), V[10] - 0.05, 0.35, "back.out(1.5)"); tl.set(Rb, { zahn: 1 }, V[10]);
/* ---------- 11 Abo und Daumen ---------- */
const a12 = V[11] - 0.25, tip = W(11, 1) + 0.35;
P("#antw", { opacity: 0 }, a12, 0.15); F("#abo", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.8)" }, a12 + 0.1);
S("#daumen", { opacity: 0, x: 420, y: 1090 }); S("#zeiger", { x: 900, y: 1300 });
P("#zeiger", { x: 540, y: 890 }, a12 + 0.2, tip - a12 - 0.25, "power2.out");
F("#aknopf", { scale: 1, svgOrigin: "425 880" }, { scale: 0.92, duration: 0.08, yoyo: true, repeat: 1 }, tip); tl.set("#aknopf rect", { attr: { fill: "#F4F1E8" } }, tip + 0.1);
P("#zeiger", { x: 640, y: 1400, opacity: 0 }, tip + 0.3, 0.35, "power2.in");
F("#daumen", { opacity: 1, scale: 0, rotation: -40 }, { opacity: 1, scale: 1.35, rotation: 0, duration: 0.4, ease: "back.out(2)" }, W(11, 4));
tl.to("#daumen", { rotation: -10, duration: 0.16, yoyo: true, repeat: 3, ease: "sine.inOut" }, WE(11, 6) - 0.2);
P(Rb, Object.assign({}, M.treu, ziel(RZ, 1, 790, 900)), a12, 0.3); tl.set(Rb, { zahn: 0 }, a12); P(Rb, Object.assign({}, M.triumph, ziel(RZ, 1, 570, 1090)), W(11, 4), 0.3, "back.out(1.4)"); tl.set(Rb, { zahn: 1 }, W(11, 4) + 0.05);
P(Rb, { tilt: 5 }, WE(11, 6), 0.4, "sine.inOut"); P(Rb, { tilt: -4, L: 715 }, WE(11, 6) + 0.45, 0.45, "sine.inOut");
/* ---------- reiner Zustand aus der Zeit ---------- */
const tgi = document.querySelectorAll(".tgi"), sn = $("schnur"), hl = $("hudlabel"), hw = $("hudwert"), abt = $("abotext"), blasen = document.querySelectorAll(".blase"), bl2 = document.querySelectorAll(".blase2"), fi = document.querySelectorAll(".fisch"), cr1 = $("cr1"), cr2 = $("cr2");
const zahl = (n) => { const s = n.toFixed(2).split("."); s[0] = s[0].replace(/\B(?=(\d{3})+$)/g, "."); return s.join(",") + " €"; };
const lauf = (t, a, b, x, y) => { const p = Math.min(1, Math.max(0, (t - a) / (b - a))); return x + (y - x) * (1 - Math.pow(1 - p, 2.2)); };
const BL = "#8FD3FF", RO = "#FF4D4D", setT = (e, s) => { if (e.textContent !== s) e.textContent = s; };
const R0 = 47.99, GV = 1 + 24 * R0, H0 = 646, GT = H0 + 24 * 8.99;
function hud(t) {
  let l, s, f = RO;
  if (t < c2 + 0.3) { l = "Handy „für 1 €“ (Beispiel)"; s = zahl(GV); }
  else if (t < V[3] + 0.3) { l = "Heute bezahlt"; s = "1,00 €"; f = BL; }
  else if (t < c4) { l = "Nach " + g.m + (g.m === 1 ? " Monat" : " Monaten"); s = zahl(1 + g.m * R0); }
  else if (t < W(5, 4)) { l = "Beides getrennt gekauft"; s = "? €"; f = BL; }
  else if (t < W(5, 12)) { l = "Handy allein"; s = zahl(H0); f = BL; }
  else if (t < c6) { l = "Handy + 24 Monate Tarif"; s = zahl(lauf(t, W(5, 12), W(5, 14), H0, GT)); f = BL; }
  else if (t < W(6, 7) - 0.1) { l = "Getrennt gekauft"; s = zahl(GT); f = BL; }
  else if (t < c7) { l = "Ersparnis in diesem Beispiel"; s = zahl(GV - GT); f = BL; }
  else if (t < c8) { l = "Getrennt im Schnitt günstiger"; s = "25 %"; f = BL; }
  else if (t < c9) { l = "1 € Anfang + 24 Monate"; s = zahl(t < W(8, 11) ? 1 : lauf(t, W(8, 11), W(8, 13) + 0.2, 1, GV)); }
  else if (t < a12 + 0.1) { l = "0 € Handy, 25 € im Monat, 2 Jahre"; s = "? €"; }
  else { l = "Dieses Abo"; s = "0,00 €"; f = BL; }
  setT(hl, l); setT(hw, s); hw.style.color = f;
}
function bildzustand(t) {
  SETS.forEach((k) => { const c = cam[k]; if (k === "markt") c.y = 690 + 262 / c.s; $(k).setAttribute("transform", `translate(${(540 + c.ruck * Math.sin(t * 90)).toFixed(2)} 960) scale(${c.s.toFixed(4)}) translate(${(-c.x).toFixed(2)} ${(-c.y).toFixed(2)})`); });
  for (const k in O) B[k].zeichne(O[k], t);
  const sy = (y) => 960 + (y - se.y) * se.s, oben = se.y + (700 - 960) / se.s; tgi.forEach((e, m) => e.setAttribute("opacity", Math.min(1, Math.max(0, (sy(-470 + m * 55) - 700) / 60)).toFixed(2)));
  sn.setAttribute("d", `M430 ${Math.max(-900, se.y > -450 ? oben : -900).toFixed(1)}V790`);
  const bub = (e, i, y0, h) => { const y = y0 + h - ((i * 211 + t * (70 + (i * 29) % 60)) % h); e.setAttribute("cx", ((i * 263) % 1180 - 50 + Math.sin(t * 1.6 + i) * 16).toFixed(1)); e.setAttribute("cy", y.toFixed(1)); e.setAttribute("opacity", 0.5); };
  blasen.forEach((e, i) => bub(e, i, -500, 2300)); bl2.forEach((e, i) => bub(e, i, 680, 1100));
  fi.forEach((e, i) => { const x = 1500 - ((i * 430 + t * (80 + i * 22)) % 2000), y = [1420, 560, 180, 1240, -200][i] + Math.sin(t * 2 + i) * 14; e.setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${1 + (i % 3) * 0.35})`); });
  const hh1 = 490 * wa.a, hh2 = 372 * wa.b; cr1.setAttribute("y", (1334 - hh1).toFixed(1)); cr1.setAttribute("height", hh1.toFixed(1)); cr2.setAttribute("y", (1334 - hh2).toFixed(1)); cr2.setAttribute("height", hh2.toFixed(1));
  setT(abt, t > tip + 0.1 ? "Abonniert ✓" : "Abonnieren");
}
const haupt = gsap.timeline({ paused: true }), uhr = { t: 0 };
[z1 + 0.15, e3, W(6, 9), W(9, 12)].forEach((t) => tl.fromTo("#hudwert", { x: 0 }, { x: 10, duration: 0.045, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t));
TK.cap.forEach((t, i) => { if (i) tl.fromTo("#capin" + i, { scale: 0.9, transformOrigin: "0% 50%" }, { scale: 1, duration: 0.12, ease: "power2.out" }, t); });
haupt.add(tl, 0);
haupt.to(uhr, { t: D, duration: D, ease: "none", onUpdate: () => { hud(uhr.t); bildzustand(uhr.t); } }, 0);
hud(0); bildzustand(0);
window.__timelines["main"] = haupt;

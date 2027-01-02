window.__timelines = window.__timelines || {};
const TK = /*TAKT*/;
const V = TK.V, D = TK.D, W = (s, n) => TK.w[s][n][0], WE = (s, n) => TK.w[s][n][1];
const tl = gsap.timeline(); /* kommt unten in die pausierte Haupt-Zeitachse, damit die Uhr IMMER zuletzt zeichnet */
const S = (q, v) => gsap.set(q, v), $ = (q) => document.getElementById(q);
const F = (q, a, b, t) => tl.fromTo(q, a, Object.assign({ immediateRender: false }, b), t);
const P = (o, v, t, d, e) => tl.to(o, Object.assign({ duration: d, ease: e || "power2.inOut" }, v), t);
const neu = (o) => Object.assign({}, NEUTRAL, o);
/* Arm i (1 links, 2 rechts) so, dass die Hand bei (tx, ty) liegt */
const ziel = (o, i, tx, ty) => { const f = o.w / 224, fa = Math.min(f, 1.9), fb = Math.min(f, 1.5), sx = i === 2 ? 1 : -1; return { ["ax" + i]: (tx - o.x - sx * (o.w / 2 - 5)) / fa, ["ay" + i]: (ty - (o.y - 96 * fb * (1 - o.sit) - o.L + 190 * f)) / fa }; };
const B = {}, O = {
  H: neu(Object.assign({}, M.triumph, { x: 660, y: 1560, w: 300, L: 640 })),
  F: neu(Object.assign({}, M.treu, { x: 1260, y: 1640, w: 230, L: 560 })),
  K: neu(Object.assign({}, M.gemuet, { x: 640, y: 1590, w: 290, L: 560 })),
  S: neu(Object.assign({}, M.gemuet, { x: 560, y: 1236, w: 74, L: 130, sit: 1 })),
  V: neu(Object.assign({}, M.triumph, { x: 840, y: 1640, w: 250, L: 560 })),
  A: neu(Object.assign({}, M.triumph, { x: 840, y: 1640, w: 220, L: 520 })),
  R: neu(Object.assign({}, M.gierig, { x: 945, y: 1640, w: 224, L: 690 }))
};
for (const k in O) B[k] = macheBon("bon" + k);
const SETS = ["saal", "foyer", "kasse", "strasse", "vorf", "ausg", "rekl"], cam = {};
SETS.forEach((s) => { cam[s] = { x: 540, y: 960, s: 1, ruck: 0 }; S("#" + s, { opacity: s === "saal" ? 1 : 0 }); });
const g = { monat: 1, film: 0, sp: 0, hz: 1 };
/* ---------- Szenenwechsel: ein Filmstreifen zieht durch ---------- */
S("#wisch", { y: 1990 });
let jetzt = "saal";
const wechsel = (t, s) => { const alt = jetzt; F("#wisch", { y: 1950 }, { y: -3050, duration: 0.5, ease: "none" }, t); tl.set("#" + alt, { opacity: 0 }, t + 0.25); tl.set("#" + s, { opacity: 1 }, t + 0.25); jetzt = s; return t + 0.25; };
/* ---------- 1 Gratis-Karte im Kinosaal ---------- */
const H = O.H, gk = { x: 400, y: 1160 };
S("#spot,#netz,#spinne,#sitzkarten,#schild", { opacity: 0 }); S("#popc", { opacity: 0, x: 540, y: 1500 });
S("#hh", { x: 60, y: 1560, rotation: -8 }); S("#gratis", { x: gk.x, y: gk.y, rotation: -7, scale: 1 });
Object.assign(H, ziel(H, 1, 500, 1170), { ax2: 60, ay2: -120 });
F("#gratis", { rotation: -7, scale: 1.0 }, { rotation: 5, scale: 1.1, duration: 0.7, ease: "sine.inOut" }, 0);
tl.to(H, { ax2: 100, duration: 0.2, yoyo: true, repeat: 5, ease: "sine.inOut" }, 0);
P("#hh", { x: 110, y: 1260, rotation: 0 }, 0, W(1, 2), "power2.out");
P(cam.saal, { s: 1.06 }, 0, W(1, 5), "none");
const n1 = W(1, 2) - 0.05;
S("#ghint", { scaleX: 0 });
P("#gratis", { x: 330, y: 1210, rotation: -10, scale: 0.95 }, n1, 0.4, "back.out(1.6)"); P("#hh", { rotation: -6 }, n1 + 0.3, 0.2);
P(H, { ax1: -30, ay1: 90 }, n1 + 0.3, 0.3);
/* Die Karte dreht sich in deiner Hand um: 455 € */
const n2 = W(1, 7) - 0.18;
P(H, Object.assign({}, M.gemuet, { bh: 14 }), W(1, 4) - 0.1, 0.25); P(H, { ax2: 40, ay2: 100 }, W(1, 4) - 0.1, 0.3);
P("#gratis", { y: 1150, scale: 1.2, rotation: 0 }, n2 - 0.1, 0.35); P("#gvorn", { scaleX: 0 }, n2, 0.14, "power2.in"); P("#ghint", { scaleX: 1 }, n2 + 0.14, 0.24, "back.out(1.8)");
P(H, Object.assign({}, M.triumph, { ax2: 60, ay2: -120 }), n2 + 0.05, 0.25);
tl.to(cam.saal, { ruck: 11, duration: 0.05, yoyo: true, repeat: 7 }, n2 + 0.2); P(cam.saal, { s: 1.13, y: 985, x: 560 }, n2, V[2] - n2, "power1.inOut");
tl.to("#gratis", { rotation: 4, duration: 0.14, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(1, 9));
P("#hh,#gratis", { y: "+=1700", rotation: -24 }, V[2] - 0.12, 0.5, "power2.in");
/* ---------- 2 Der leere Platz ---------- */
P(H, { y: 2500 }, V[2] + 0.1, 0.8, "power2.in"); tl.set(H, { op: 0 }, V[2] + 0.9); P(cam.saal, { s: 1, x: 540, y: 960 }, V[2], 1.0);
const n3 = W(2, 9) - 0.35;
tl.set("#schild", { opacity: 1 }, n3); F("#schild", { y: -60 }, { y: 0, duration: 0.5, ease: "bounce.out" }, n3);
P(cam.saal, { s: 1.5, x: 530, y: 1370 }, n3, 0.75, "power3.inOut"); P("#spot", { opacity: 1 }, n3 + 0.3, 0.3); P("#netz", { opacity: 1 }, n3 + 0.35, 0.3);
tl.set("#spinne", { opacity: 1, x: 620, y: 1040 }, n3); P("#spinne", { y: 1330 }, n3 + 0.3, 0.9, "back.out(1.4)");
P(cam.saal, { s: 1.62 }, n3 + 0.75, V[3] - n3, "none");
/* ---------- 3 Zwei falsche Verdächtige ---------- */
const c3 = wechsel(V[3] - 0.4, "foyer"), ca = cam.foyer;
S("#st1,#st2", { opacity: 0 }); Object.assign(ca, { x: 320, y: 1040, s: 1.28 });
P(ca, { s: 1.36 }, c3, W(3, 4) - c3, "none");
const stempeln = (q, t, x, c) => { F(q, { opacity: 1, scale: 2.6, rotation: -30, svgOrigin: x + " 1010" }, { opacity: 1, scale: 1, rotation: -12, svgOrigin: x + " 1010", duration: 0.16, ease: "power3.in" }, t - 0.06); tl.to(c, { ruck: 12, duration: 0.05, yoyo: true, repeat: 5 }, t + 0.1); };
stempeln("#st1", W(3, 4), 250, ca);
P(ca, { x: 580, s: 1.24 }, W(3, 5) - 0.3, 0.5, "power3.inOut"); P(ca, { s: 1.32 }, W(3, 5) + 0.2, W(3, 9) - W(3, 5) - 0.2, "none");
stempeln("#st2", W(3, 9), 620, ca);
P(ca, { x: 560, s: 1.06, y: 1000 }, WE(3, 9), 0.45);
P(O.F, { x: 935, tilt: -6 }, WE(3, 9), 0.4, "back.out(1.5)"); P(O.F, M.ertappt, WE(3, 10), 0.15);
/* ---------- 4 Bon reißt eine Karte ab ---------- */
const c4 = wechsel(V[4] - 0.3, "kasse"), K = O.K, kc = cam.kasse, r4 = W(4, 6) + 0.1;
S(".hk", { opacity: 0 }); S("#gl,#gr", { x: 0, rotation: 0 }); S("#gross", { x: 560, y: 1260 });
Object.assign(K, ziel(K, 1, 370, 1280), ziel(K, 2, 760, 1280)); Object.assign(kc, { s: 1.12, y: 1040, x: 540 });
P(K, Object.assign({}, M.ertappt), W(4, 3), 0.2); P(K, M.gemuet, W(4, 4), 0.25); P(kc, { s: 1.2, x: 560, y: 1080 }, c4, r4 - c4, "none");
P("#gl", { x: -14, rotation: 3 }, r4 - 0.3, 0.3); P("#gr", { x: 14, rotation: -3 }, r4 - 0.3, 0.3); P(K, M.triumph, r4 - 0.05, 0.15);
P("#gl", { x: -120, rotation: -14, y: -20 }, r4, 0.14, "power3.out"); P("#gr", { x: 120, rotation: 14, y: -20 }, r4, 0.14, "power3.out");
P(K, ziel(K, 1, 250, 1260), r4, 0.14, "power3.out"); P(K, ziel(K, 2, 880, 1260), r4, 0.14, "power3.out");
tl.to(kc, { ruck: 9, duration: 0.045, yoyo: true, repeat: 5 }, r4);
const f4 = W(4, 8) + 0.1;
P("#gl", { x: -420, y: 560, rotation: -70 }, f4, 0.45, "power2.in"); P("#gr", { x: 120, y: 620, rotation: 90 }, f4 + 0.06, 0.45, "power2.in");
P(K, Object.assign({}, M.treu, ziel(K, 2, 800, 1130)), f4 + 0.1, 0.35); tl.set(K, { zahn: 0 }, f4 + 0.1); P(K, { ax1: -40, ay1: 130 }, f4 + 0.1, 0.35); P(kc, { s: 1, x: 540, y: 960 }, f4 + 0.1, 0.8);
/* ---------- 5 und 6 Karten stapeln sich ---------- */
const fall = (k, t, d) => { const p = TK.pos[k]; F("#h" + k, { opacity: 1, x: 420 + (k % 3) * 120, y: 1180, rotation: (k % 2 ? 50 : -50), scale: 0.6 }, { opacity: 1, x: p[0], y: p[1], rotation: p[2], scale: 1, duration: d, ease: "power2.in" }, t); };
const k5 = V[5] - 0.1, e5 = W(5, 5) + 0.55;
tl.set(g, { monat: 2 }, V[4]);
for (let m = 2; m <= 12; m++) { const t = k5 + (e5 - k5) * (m - 2) / 10; fall(m - 2, t, 0.3); tl.set(g, { monat: m }, t + 0.25); tl.to(K, { ay1: m % 2 ? 40 : 130, duration: 0.11 }, t); tl.to(K, { ay2: m % 2 ? 130 : 0, duration: 0.11 }, t); }
P(K, M.gierig, k5, 0.2); P(K, M.satt, e5 + 0.3, 0.25); tl.set(K, { zahn: 0 }, e5 + 0.3); P(K, { L: 620 }, k5, e5 - k5, "none");
const k6 = V[6] - 0.15, e6 = W(6, 3) + 0.55;
for (let m = 13; m <= 36; m++) { const t = k6 + (e6 - k6) * (m - 13) / 23; fall(m - 2, t, 0.26); tl.set(g, { monat: m }, t + 0.2); if (m % 2) tl.to(K, { ay1: m % 4 === 1 ? -60 : 120, ay2: m % 4 === 1 ? 120 : -60, duration: 0.13 }, t); }
P(K, Object.assign({}, M.triumph, { w: 340, L: 740 }), k6, e6 - k6, "power1.in"); P(kc, { s: 1.08, y: 1020 }, k6, e6 - k6, "none");
tl.to(kc, { ruck: 12, duration: 0.05, yoyo: true, repeat: 7 }, e6 - 0.1);
/* zurück im Saal: Bon sitzt auf deinem Platz */
const c6 = wechsel(W(6, 4) - 0.42, "saal"), sc = cam.saal;
tl.set(H, Object.assign({}, M.gierig, { op: 1, x: 510, y: 1560, w: 250, L: 560, bend: 0, tilt: 0, ax1: -60, ay1: 90, ax2: 50, ay2: 60, rot: 0 }), c6 - 0.02);
tl.set("#sitzkarten", { opacity: 1 }, c6); tl.set("#netz,#spinne,#schild", { opacity: 0 }, c6);
tl.set(sc, { s: 1.2, x: 520, y: 1070 }, c6); P(sc, { s: 1.3, y: 1105 }, c6, V[7] - 0.3 - c6, "none");
tl.set("#popc", { opacity: 1, x: 765, y: 1290 }, c6);
const hx = 765;
for (let i = 0; i < 4; i++) { const t = c6 + 0.15 + i * 0.5; tl.to(H, { ax2: 88, ay2: 80, duration: 0.16 }, t); tl.to(H, { ax2: -26, ay2: -66, duration: 0.17 }, t + 0.18); tl.set(H, { kau: 1 }, t + 0.33); }
tl.set(H, { kau: 0, zahn: 0 }, W(6, 9)); P(H, Object.assign({}, M.mitleid, { ax2: 60, ay2: 70 }), W(6, 9), 0.3); P(H, { tilt: -7 }, W(6, 10), 0.4);
tl.set("#popc", { opacity: 0 }, V[7] - 0.05);
/* ---------- 7 Jeder fünfte Haushalt ---------- */
const c7 = wechsel(V[7] - 0.3, "strasse"), st = cam.strasse;
S("#nr0,#nr1,#nr2,#nr3,#nr4", { opacity: 0 }); S("#glut", { opacity: 0 }); Object.assign(st, { s: 1, y: 960 }); P(st, { s: 1.08, y: 990 }, c7, 2.0, "none");
[0, 1, 3, 4, 2].forEach((k, i) => { const t = W(7, 0) + 0.12 + i * 0.27, x = [85, 281, 515, 749, 950][k]; F("#nr" + k, { opacity: 1, scale: 0, svgOrigin: x + " 1590" }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.5)" }, t); if (k !== 2) P(".fe" + k, { attr: { fill: "#6F9CC2" } }, t, 0.15); });
P("#glut", { opacity: 1 }, W(7, 0) + 1.2, 0.25);
P(st, { s: 2.05, x: 530, y: 1130 }, W(7, 4) - 0.05, 0.9, "power3.inOut"); P(st, { s: 2.2 }, W(7, 7), 1.6, "none");
P(O.S, M.treu, W(7, 9), 0.2); P(O.S, { tilt: -10 }, W(7, 10), 0.3);
/* ---------- 8 Der Film läuft endlos weiter ---------- */
const c8 = wechsel(V[8] - 0.38, "vorf"), vo = cam.vorf, Vb = O.V;
S("#stumm", { opacity: 0 }); Object.assign(vo, { s: 1.1, x: 500, y: 980 });
P(g, { film: 1 }, c8, V[9] - c8, "none"); P(vo, { s: 1.0, x: 540, y: 960 }, c8, 1.2);
Object.assign(Vb, ziel(Vb, 1, 690, 1010)); tl.to(Vb, { ay1: "+=46", duration: 0.25, yoyo: true, repeat: 7, ease: "sine.inOut" }, c8);
F("#streifen", { y: 1500 }, { y: 1200, duration: 0.45, ease: "back.out(1.4)" }, W(8, 2)); S("#streifen", { y: 2100 });
const p8 = W(8, 5) - 0.1; P("#streifen", { y: 1262 }, p8, 0.3);
P(Vb, Object.assign({}, M.gemuet, { es: 1.4, lid: 0.2, mw: 9, mc: 6, bh: 14 }), p8, 0.25); tl.set(Vb, { zahn: 0 }, p8);
P(Vb, ziel(neu({ x: 840, y: 1640, w: 250, L: 560 }), 1, 846, 1122), p8, 0.35);
F("#stumm", { opacity: 1, scale: 0, svgOrigin: "180 1760" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, W(8, 6) - 0.1);
P(vo, { s: 1.08, x: 560, y: 1010 }, p8, 2.0, "none");
P(Vb, Object.assign({}, M.triumph, { ax1: -60, ay1: 60, ax2: 50, ay2: -110 }), W(8, 8), 0.3); tl.to(Vb, { ax2: 84, duration: 0.17, yoyo: true, repeat: 5, ease: "sine.inOut" }, W(8, 9));
/* ---------- 9 Der Ausgang ---------- */
const c9 = wechsel(V[9] - 0.38, "ausg"), au = cam.ausg, Ab = O.A, q9 = W(9, 3) + 0.1;
S("#tkegel", { opacity: 0 }); S("#tuerl", { svgOrigin: "290 1100" }); S("#tuerr", { svgOrigin: "630 1100" }); S("#brief", { x: 300, y: 2500 });
Object.assign(au, { s: 1.0, x: 540, y: 960 }); P(au, { s: 1.07, x: 500, y: 1000 }, c9, 2.8, "none");
Object.assign(Ab, ziel(Ab, 1, 600, 1230)); 
F("#brief", { x: 300, y: 2400 }, { x: 330, y: 1640, duration: 0.6, ease: "power3.out" }, W(9, 1));
P(Ab, Object.assign({}, M.ertappt, { ax1: -30, ay1: 110, ax2: 30, ay2: 110 }), q9 - 0.1, 0.2); tl.set(Ab, { sweat: 1 }, q9);
P("#tuerl", { scaleX: 0.12, skewY: 4 }, q9, 0.45, "power3.out"); P("#tuerr", { scaleX: 0.12, skewY: -4 }, q9, 0.45, "power3.out"); P("#tkegel", { opacity: 1 }, q9, 0.35);
P(Ab, { x: 880, L: 440, w: 200 }, W(9, 5), 0.5); P("#brief", { x: 350, y: 1560, rotation: 3 }, W(9, 8), 0.3, "back.out(2)"); P(Ab, M.mitleid, W(9, 9), 0.3); tl.set(Ab, { zahn: 0 }, W(9, 9)); tl.to(Ab, { tilt: -6, duration: 0.3, yoyo: true, repeat: 2, ease: "sine.inOut" }, W(9, 10));
/* ---------- 10 Leuchtreklame ---------- */
const c10 = wechsel(V[10] - 0.42, "rekl"), R = O.R, re = cam.rekl;
S("#zeileA,#zeileB,#zeileC,#abo,#blase", { opacity: 0 }); Object.assign(re, { s: 1, x: 540, y: 960 });
Object.assign(R, ziel(R, 1, 780, 800)); tl.to(R, { ay1: "+=40", duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }, c10);
P(re, { s: 1.05, x: 500, y: 980 }, c10, 2.6, "none"); P(re, { s: 1, x: 540, y: 960 }, W(10, 12) - 0.3, 0.3);
P(R, M.treu, W(10, 9), 0.25); tl.set(R, { zahn: 0 }, W(10, 9)); P(R, { tilt: -6 }, W(10, 10), 0.4);
S(".dk", { scale: 0 }); S("#jahre", { opacity: 0 });
[0, 1, 2].forEach((k) => F("#dk" + k, { scale: 0 }, { scale: 1, duration: 0.28, ease: "back.out(2)" }, W(10, 3) + k * 0.18));
tl.to(".dk", { rotation: 8, duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut", stagger: 0.05 }, W(10, 7));
F("#jahre", { opacity: 1, scale: 0, svgOrigin: "445 1100" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, W(10, 9)); P("#drei", { opacity: 0 }, W(10, 12) - 0.35, 0.2);
const RZ = neu({ x: 945, y: 1640, w: 224, L: 690 });
[["A", 12, 813, M.gemuet], ["B", 14, 976, M.satt], ["C", 17, 1139, M.triumph]].forEach(([k, n, y, m]) => {
  const t = W(10, n) - 0.08; P(R, Object.assign({}, m, ziel(RZ, 1, 745, y), { gx: -9, gy: (y - 976) / 20 }), t - 0.25, 0.25);
  F("#zeile" + k, { opacity: 1, scaleY: 0, svgOrigin: "445 " + y }, { opacity: 1, scaleY: 1, duration: 0.26, ease: "back.out(1.6)" }, t);
});
P(R, Object.assign({}, M.treu, { ax1: -50, ay1: 100, gx: -6, gy: 0, es: 1.5 }), WE(10, 19) - 0.1, 0.3); tl.set(R, { zahn: 0 }, WE(10, 19));
/* ---------- 11 Kommentarblase ---------- */
F("#blase", { opacity: 1, scale: 0, svgOrigin: "206 1520" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V[11] - 0.05);
tl.to("#blase", { scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(11, 5) + 0.1);
for (let i = 0; i < 4; i++) { tl.set("#strich", { opacity: 0 }, V[11] + 0.7 + i * 0.5); tl.set("#strich", { opacity: 1 }, V[11] + 0.95 + i * 0.5); }
P(R, Object.assign({}, M.triumph, ziel(RZ, 1, 690, 1385), { gx: -9, gy: 9 }), V[11] - 0.05, 0.35, "back.out(1.5)"); tl.set(R, { zahn: 1 }, V[11]);
/* ---------- 12 Abo und Daumen ---------- */
const a12 = V[12] - 0.25, tip = W(12, 2) + 0.15;
P("#antw", { opacity: 0 }, a12, 0.15); F("#abo", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.8)" }, a12 + 0.1);
S("#daumen", { opacity: 0, x: 440, y: 1070 }); S("#zeiger", { x: 900, y: 1300 });
P("#zeiger", { x: 560, y: 870 }, a12 + 0.25, tip - a12 - 0.3, "power2.out");
F("#aknopf", { scale: 1, svgOrigin: "445 850" }, { scale: 0.92, duration: 0.08, yoyo: true, repeat: 1 }, tip); tl.set("#aknopf rect", { attr: { fill: "#F4F1E8" } }, tip + 0.1);
P("#zeiger", { x: 640, y: 1400, opacity: 0 }, tip + 0.35, 0.4, "power2.in");
F("#daumen", { opacity: 1, scale: 0, rotation: -40 }, { opacity: 1, scale: 1.35, rotation: 0, duration: 0.4, ease: "back.out(2)" }, W(12, 4));
tl.to("#daumen", { rotation: -10, duration: 0.16, yoyo: true, repeat: 3, ease: "sine.inOut" }, WE(12, 5));
P(R, Object.assign({}, M.treu, ziel(RZ, 1, 800, 940)), a12, 0.3); tl.set(R, { zahn: 0 }, a12); P(R, Object.assign({}, M.triumph, ziel(RZ, 1, 590, 1090)), W(12, 4), 0.3, "back.out(1.4)"); tl.set(R, { zahn: 1 }, W(12, 4) + 0.05);
P(R, { tilt: 5 }, WE(12, 5) + 0.1, 0.4, "sine.inOut"); P(R, { tilt: -4, L: 715 }, WE(12, 5) + 0.6, 0.5, "sine.inOut");
/* ---------- reiner Zustand aus der Zeit ---------- */
const hl = $("hudlabel"), hw = $("hudwert"), kz = $("kalzahl"), fk = $("flacker"), tv = $("tvlicht"), lk = $("lkegel"), abt = $("abotext"), sf = $("streifen").children;
const al = (c) => document.querySelectorAll(c), staub = al(".staub"), lbb = al(".lb"), bi = al(".bi"), pkt = al(".pkt"), sps = [$("sp1"), $("sp2")];
const zahl = (n) => { const s = n.toFixed(2).split("."); return s.join(",") + " €"; };
const BL = "#8FD3FF", RO = "#FF4D4D", setT = (e, s) => { if (e.textContent !== s) e.textContent = s; };
const PR = 12.99;
function hud(t) {
  let l, s, f = RO;
  if (t < V[2]) { l = "Gratis-Probemonat (Beispiel)"; s = zahl(35 * PR); }
  else if (t < c3) { l = "In drei Jahren abgebucht"; s = zahl(35 * PR); }
  else if (t < c4) { l = "Wer hat das abgebucht?"; s = zahl(35 * PR); }
  else if (t < k5) { l = "Abgebucht im 2. Monat"; s = zahl(t < r4 ? 0 : PR); }
  else if (t < k6) { l = "Nach " + Math.floor(g.monat) + " Monaten"; s = zahl((Math.floor(g.monat) - 1) * PR); }
  else if (t < c6) { l = "Nach " + Math.floor(g.monat) + " Monaten"; s = zahl((Math.floor(g.monat) - 1) * PR); }
  else if (t < c7) { l = "Bezahlt für 0 Filme"; s = zahl(35 * PR); }
  else if (t < c8) { l = "Haushalte mit ungenutztem Dienst"; s = Math.round(19 * Math.min(1, Math.max(0, (t - W(7, 0)) / 1.3))) + " %"; }
  else if (t < c9) { const m = 36 + Math.min(4, Math.floor(Math.max(0, t - W(8, 1)) / 0.95)); l = "Nach " + m + " Monaten"; s = zahl((m - 1) * PR); }
  else if (t < c10) { l = "Kündigungsfrist, meist höchstens"; s = "1 Monat"; f = BL; }
  else if (t < a12 + 0.1) { l = "3 Abos je 5 € im Monat, 2 Jahre"; s = "? €"; }
  else { l = "Dieses Abo"; s = "0,00 €"; f = BL; }
  setT(hl, l); setT(hw, s); hw.style.color = f;
}
function bildzustand(t) {
  SETS.forEach((k) => { const c = cam[k]; if (k === "foyer" || k === "kasse" || k === "ausg") c.y = 700 + 262 / c.s; $(k).setAttribute("transform", `translate(${(540 + c.ruck * Math.sin(t * 90)).toFixed(2)} 960) scale(${c.s.toFixed(4)}) translate(${(-c.x).toFixed(2)} ${(-c.y).toFixed(2)})`); });
  for (const k in O) B[k].zeichne(O[k], t);
  setT(kz, String(Math.floor(g.monat)));
  fk.setAttribute("opacity", (0.05 + 0.045 * Math.sin(t * 17) * Math.sin(t * 7.3)).toFixed(3));
  tv.setAttribute("fill", ["#1D4D78", "#2A6A9E", "#173F63", "#3A82B8"][Math.floor(t * 7) % 4]);
  lk.setAttribute("opacity", (0.8 + 0.2 * Math.sin(t * 40)).toFixed(2));
  staub.forEach((e, i) => { e.setAttribute("cx", ((i * 197 + t * (9 + i % 7)) % 1080).toFixed(1)); e.setAttribute("cy", (730 + (i * 131 + t * (14 + i % 9)) % 620).toFixed(1)); e.setAttribute("opacity", (0.18 + 0.18 * Math.sin(t * 2 + i)).toFixed(2)); });
  const lauf = Math.floor(t * 6); lbb.forEach((e, i) => e.setAttribute("fill", (i + lauf) % 3 ? "#48607C" : "#CBEBFF")); bi.forEach((e, i) => e.setAttribute("fill", (i + lauf) % 3 ? "#DCE8F4" : "#0F5F98"));
  sps.forEach((e, i) => e.setAttribute("transform", `rotate(${(t * 150 + i * 30).toFixed(1)})`));
  const fx = -((t - c8) * 330); for (let i = 0; i < sf.length; i++) sf[i].setAttribute("transform", `translate(${(((i * 250 + fx) % 5500 + 5500) % 5500 - 700).toFixed(1)} 0)`);
  pkt.forEach((e, i) => e.setAttribute("opacity", (0.35 + 0.65 * Math.max(0, Math.sin(t * 7 - i * 0.9))).toFixed(2)));
  setT(abt, t > tip + 0.1 ? "Abonniert ✓" : "Abonnieren");
}
const haupt = gsap.timeline({ paused: true }), uhr = { t: 0 };
[n2 + 0.2, W(2, 13), r4 + 0.05, e6, W(6, 9), W(10, 2)].forEach((t) => tl.fromTo("#hudwert", { x: 0 }, { x: 10, duration: 0.045, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t));
TK.cap.forEach((t, i) => { if (i) tl.fromTo("#capin" + i, { scale: 0.9, transformOrigin: "0% 50%" }, { scale: 1, duration: 0.12, ease: "power2.out" }, t); });
haupt.add(tl, 0);
haupt.to(uhr, { t: D, duration: D, ease: "none", onUpdate: () => { hud(uhr.t); bildzustand(uhr.t); } }, 0);
hud(0); bildzustand(0);
window.__timelines["main"] = haupt;

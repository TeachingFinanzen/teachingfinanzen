window.__timelines = window.__timelines || {};
const TK = /*TAKT*/;
const V = TK.V, D = TK.D, W = (s, n) => TK.w[s][n][0], WE = (s, n) => TK.w[s][n][1];
const tl = gsap.timeline({ paused: true });
const S = (sel, v) => gsap.set(sel, v);
const F = (sel, a, b, t) => tl.fromTo(sel, a, Object.assign({ immediateRender: false }, b), t);
const CAM = "450 1300";
/* ---------- Startzustände (Bild 0 ist fertig komponiert) ---------- */
S("#adeckel", { y: -420, opacity: 0 }); S("#cdeckel", { y: 0 }); S(".cschein, #cscheine, #cklappen, #cklappe2", { opacity: 0 });
S("#astaub", { scaleY: 0, svgOrigin: "0 -250" });
S(".geist", { opacity: 0 });
S("#netz0,#netz1,#netz2", { strokeDasharray: 1700, strokeDashoffset: 1700 });
S(".motte", { opacity: 0 });
S("#dunkel1", { opacity: 0 });
S("#dieb", { x: 1150 }); S("#lampe", { rotation: 0, svgOrigin: "700 1330" });
S("#handl", { y: 1000 }); S("#handr", { y: 1000 });
S("#st1,#st2", { opacity: 0, scale: 2.2, svgOrigin: "450 920" });
S("#cam1", { svgOrigin: CAM, scale: 1.06 });
S("#verd", { opacity: 0 });
/* ---------- 1 Bett ---------- */
tl.to("#cam1", { scale: 1, duration: V[2] - 0.1, ease: "power1.out" }, 0);
gsap.utils.toArray(".aschein").forEach((e, i) => {
  tl.fromTo(e, { y: 0 }, { y: -26, duration: 0.45, ease: "power2.out", yoyo: true, repeat: 5 }, 0.05 + i * 0.13);
});
const kt = [0.2, 0.7, 1.2, 1.7, 2.2];
kt.forEach((t, i) => tl.to("#kal" + (2020 + i), { y: 190, rotation: i % 2 ? 24 : -20, opacity: 0, duration: 0.3, ease: "power2.in" }, t));
tl.to("#netz0", { strokeDashoffset: 0, duration: 1.4, ease: "power1.inOut" }, W(1, 5));
[[-470, 0, 0.75], [-640, 0.35, 1.0], [-640, 1.0, 1.0], [-640, 1.7, 1.0]].forEach(([y, t, d], i) => {
  const r = "#regen" + i, b = i % 2 ? 1 : -1;
  S(r, { y: y, opacity: i ? 0 : 1 });
  tl.set(r, { opacity: 1 }, t);
  tl.to(r, { y: -95, duration: d, ease: "sine.in" }, t);
  tl.fromTo(r, { x: 0, rotation: 0 }, { x: 46 * b, rotation: 22 * b, transformOrigin: "50% 50%", duration: d / 4, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, t);
  tl.set(r, { opacity: 0 }, t + d);
});
tl.to("#capin0", { scale: 1.06, transformOrigin: "0% 50%", duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(1, 5));
/* ---------- 2 Karton zu, Verlust ---------- */
const z = V[2] - 0.12;
tl.to("#ascheine", { y: 210, duration: 0.2, ease: "power2.in" }, z);
tl.to("#aklappen,#aklappe2", { opacity: 0, duration: 0.05 }, z + 0.2);
tl.to("#ascheine", { opacity: 0, duration: 0.03 }, z + 0.2);
F("#adeckel", { y: -420, opacity: 1 }, { y: 0, opacity: 1, duration: 0.24, ease: "power3.in" }, z);
F("#akarton", { scaleY: 0.93, scaleX: 1.03, svgOrigin: "0 0" }, { scaleY: 1, scaleX: 1, duration: 0.4, ease: "elastic.out(1,0.5)" }, z + 0.24);
tl.to("#kalender", { opacity: 0, duration: 0.2 }, z + 0.1);
tl.to("#cam1", { scale: 1.32, duration: 0.5, ease: "power3.inOut" }, W(2, 0) + 0.3);
tl.to("#aschimmer", { opacity: 0.25, duration: 0.5 }, z + 0.2);
const v = WE(2, 2) - 0.04;
gsap.utils.toArray(".geist").forEach((e, i) => {
  F(e, { y: 150, opacity: 1, scale: 0.5 }, { y: -40, opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, v + i * 0.18);
  tl.to(e, { y: -330, x: i ? 130 : -130, rotation: i ? 25 : -25, opacity: 0, duration: 0.75, ease: "power2.in" }, v + 0.55 + i * 0.18);
});
tl.to("#akarton", { x: 9, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }, v);
/* ---------- 3 Einbrecher ---------- */
const e0 = V[3] - 0.16;
tl.to("#cam1", { scale: 1, duration: 0.45, ease: "power3.inOut" }, e0);
tl.to("#dunkel1", { opacity: 0.42, duration: 0.3 }, e0);
tl.to("#dieb", { x: 0, duration: 0.65, ease: "power3.out" }, e0 + 0.05);
F("#lampe", { rotation: 14 }, { rotation: -7, duration: 0.8, ease: "power2.inOut" }, e0 + 0.35);
tl.to("#lampe", { rotation: 2, duration: 0.5, ease: "power2.inOut" }, e0 + 1.2);
tl.to("#diebaugen", { scaleY: 0.1, svgOrigin: "0 -752", duration: 0.07, yoyo: true, repeat: 1 }, W(3, 2));
const stamp = (id, t, out) => {
  tl.set(id, { opacity: 1 }, t - 0.13);
  F(id, { scale: 2.2 }, { scale: 1, duration: 0.13, ease: "power3.in" }, t - 0.13);
  tl.to(id, { scale: 1.05, duration: 0.05, yoyo: true, repeat: 1 }, t);
  tl.to(id, { opacity: 0, scale: 0.92, duration: 0.14, ease: "power2.in" }, out);
};
stamp("#st1", W(3, 4) + 0.06, W(3, 5) + 0.4);
tl.to("#dieb", { x: 1150, duration: 0.5, ease: "power3.in" }, W(3, 5) + 0.1);
tl.to("#dunkel1", { opacity: 0, duration: 0.3 }, W(3, 5) + 0.3);
tl.to("#cam1", { scale: 1.42, duration: 0.6, ease: "power3.inOut" }, W(3, 5) + 0.25);
tl.to("#astaub", { scaleY: 1.5, duration: 0.5, ease: "power2.out" }, W(3, 5) + 0.35);
tl.to("#astaub", { scaleY: 1, duration: 0.25, ease: "power2.inOut" }, W(3, 8) + 0.2);
gsap.utils.toArray(".motte").forEach((m, i) => {
  F(m, { opacity: 0, x: 0, y: 40 }, { opacity: 0.95, y: -20 - (i % 5) * 14, x: (i % 2 ? 1 : -1) * (10 + i * 3), duration: 0.35, ease: "power2.out" }, W(3, 8) + 0.05 + (i % 4) * 0.03);
  tl.to(m, { opacity: 0, y: 60, duration: 0.6, ease: "power1.in" }, W(3, 8) + 0.5 + (i % 4) * 0.04);
});
/* ---------- 4 Hände ---------- */
const h0 = V[4] - 0.12;
tl.to("#cam1", { scale: 1.12, duration: 0.4, ease: "power3.inOut" }, h0);
F("#handl", { y: 1000, rotation: 0, svgOrigin: "215 1900" }, { y: 0, duration: 0.5, ease: "back.out(1.3)" }, h0 + 0.05);
F("#handr", { y: 1000, rotation: 0, svgOrigin: "865 1900" }, { y: 0, duration: 0.5, ease: "back.out(1.3)" }, h0 + 0.16);
tl.to("#handl", { rotation: -5, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(4, 2));
tl.to("#handr", { rotation: 5, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(4, 2));
stamp("#st2", W(4, 4) + 0.06, W(4, 6) + 0.3);
tl.to("#handl", { y: 1050, duration: 0.4, ease: "power2.in" }, W(4, 6) + 0.05);
tl.to("#handr", { y: 1050, duration: 0.4, ease: "power2.in" }, W(4, 6) + 0.12);
tl.to("#netz1,#netz2", { strokeDashoffset: 0, duration: 0.8, ease: "power1.inOut" }, W(4, 7));
tl.to("#cam1", { scale: 1.5, duration: 0.7, ease: "power2.inOut" }, W(4, 6) + 0.2);
/* ---------- 5 Fächer ---------- */
const f0 = V[5] - 0.12;
S("#cam5", { x: 0 });
S(".fb", { rotation: 0, y: 330, svgOrigin: "0 0" }); S("#haken", { opacity: 0 }); S("#hakenp", { strokeDasharray: 260, strokeDashoffset: 260 });
F("#cam5", { scale: 0.12, opacity: 0, svgOrigin: "450 1300" }, { scale: 1, opacity: 1, duration: 0.32, ease: "power3.out" }, f0);
tl.to(".fb", { y: 0, duration: 0.35, ease: "power3.out" }, f0 + 0.12);
const f1 = W(5, 1), f2 = W(5, 4) + 0.35;
for (let k = 0; k < 11; k++) tl.to("#fb" + k, { rotation: -60 + 12 * k, duration: f2 - f1, ease: "power2.inOut" }, f1);
F(".stap", { y: 380 }, { y: 0, duration: 0.45, stagger: 0.14, ease: "back.out(1.2)" }, f0 + 0.3);
const h = W(5, 8);
for (let k = 0; k < 11; k++) tl.to("#fb" + k, { y: -26, duration: 0.12, yoyo: true, repeat: 1, ease: "sine.inOut" }, W(5, 5) + k * 0.045);
F("#haken", { opacity: 1, scale: 0.2, svgOrigin: "540 1100" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }, h - 0.12);
tl.to("#hakenp", { strokeDashoffset: 0, duration: 0.22, ease: "power2.out" }, h + 0.02);
/* ---------- 6 Kasse ---------- */
const k0 = V[6] - 0.14;
tl.to("#cam5", { x: -1100, duration: 0.42, ease: "power3.inOut" }, k0);
F("#cam6", { x: 1100 }, { x: 0, duration: 0.42, ease: "power3.inOut" }, k0);
F("#ware", { x: -640 }, { x: 60, duration: W(6, 4) - k0, ease: "none" }, k0);
F("#band", { x: -420 }, { x: 0, duration: V[7] - k0, ease: "none" }, k0);
tl.to("#ware", { x: 700, opacity: 1, duration: 0.55, ease: "power2.in" }, W(6, 4) - 0.02);
S("#bonpos", { x: 445, y: 240 });
S("#bbein", { opacity: 0 });
tl.to("#bonpos", { y: 10, duration: 0.6, ease: "steps(6)" }, W(6, 5));
const b1 = W(6, 8);
tl.set("#bbein", { opacity: 1 }, b1 - 0.05);
tl.to("#bonpos", { y: -150, duration: 0.17, ease: "power2.out" }, b1);
tl.to("#bonpos", { x: 0, duration: 0.36, ease: "sine.inOut" }, b1);
tl.to("#bonpos", { y: 0, duration: 0.19, ease: "power2.in" }, b1 + 0.17);
F("#brumpf", { scaleY: 0.88, scaleX: 1.06, svgOrigin: "0 -100" }, { scaleY: 1, scaleX: 1, duration: 0.35, ease: "elastic.out(1,0.5)" }, b1 + 0.36);
tl.to("#bpapier", { y: -250, duration: 0.8, ease: "steps(10)" }, b1 + 0.42);
tl.to("#baugen", { scaleY: 0.1, svgOrigin: "0 -372", duration: 0.07, yoyo: true, repeat: 1 }, b1 + 0.75);
/* ---------- 7 Balken ---------- */
const p0 = V[7] - 0.2;
F("#grund7", { opacity: 0 }, { opacity: 1, duration: 0.3 }, p0 + 0.05);
F("#papier7", { y: 1300 }, { y: 0, duration: 0.5, ease: "power3.out" }, p0);
S("#bar1,#bar2", { scaleY: 0, svgOrigin: "0 1180" }); S("#bar3", { scaleY: 0, svgOrigin: "0 860" });
S("#v1,#v2,#plus,#j1,#j2,#korb1,#korb2", { opacity: 0 });
const pop = (s, t, o) => F(s, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.22, ease: o || "back.out(1.6)" }, t);
pop("#j1", W(7, 1)); pop("#korb1", W(7, 1) + 0.3);
tl.to("#bar1", { scaleY: 1, duration: 0.45, ease: "power3.out" }, W(7, 4)); pop("#v1", W(7, 4) + 0.25);
pop("#korb2", W(7, 8)); pop("#j2", W(7, 9));
tl.to("#bar2", { scaleY: 1, duration: 0.45, ease: "power2.out" }, W(7, 9) + 0.35);
tl.to("#bar3", { scaleY: 1, duration: 0.4, ease: "back.out(1.5)" }, W(7, 10)); pop("#plus", W(7, 10) + 0.25); pop("#v2", W(7, 11));
tl.to("#korb2", { y: -16, duration: 0.13, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(7, 11) + 0.55);
/* ---------- 8 Rechnung ---------- */
const r0 = V[8] - 0.2;
S("#z1,#z2,#z3,#quelle", { opacity: 0 }); S("#zstrich", { scaleX: 0, svgOrigin: "130 0" }); S("#rot8,#rot9", { opacity: 0 });
tl.to("#papier7", { y: -1500, duration: 0.6, ease: "power3.inOut" }, r0);
const druck = (s, t) => F(s, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.16, ease: "steps(3)" }, t);
druck("#z1", W(8, 1)); druck("#z2", W(8, 2) + 0.1); druck("#quelle", W(8, 3));
tl.to("#zstrich", { scaleX: 1, duration: 0.35, ease: "power2.inOut" }, W(8, 4));
const rr = W(8, 7);
tl.to("#rot8,#rot9", { opacity: 1, duration: 0.12 }, rr);
tl.set("#rb9", { opacity: 0 }, rr + 0.12);
tl.to("#rot9", { y: 330, x: 60, rotation: 24, transformOrigin: "50% 50%", duration: 0.8, ease: "power2.in" }, rr + 0.5);
F("#z3", { opacity: 0, scale: 0.7, svgOrigin: "450 2560" }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.6)" }, W(8, 9) + 0.1);
/* ---------- 9 Inflation ---------- */
const n0 = V[9] - 0.3;
tl.to("#papier7", { y: -3500, duration: 0.5, ease: "power2.in" }, n0);
tl.to("#grund7", { opacity: 0, duration: 0.3 }, n0 + 0.15);
S("#dunkel9", { opacity: 0.45 }); S("#buehne", { opacity: 0 }); S("#bonpos9", { svgOrigin: "450 1650", x: 0, y: 1100 }); S("#bank0", { opacity: 0, y: 700 }); S("#schild", { opacity: 0 }); S("#karteA,#karteB,#karteC", { x: -900 });
S("#cam9", { svgOrigin: CAM, scale: 1 }); S("#cschimmer", { opacity: 0.25 });
F("#such", { x: 260, y: 900 }, { x: 830, y: 1240, duration: 0.7, ease: "power2.inOut" }, n0 + 0.3);
tl.to("#such", { x: 450, y: 1290, duration: 0.7, ease: "power2.inOut" }, n0 + 1.05);
F("#cam9", { scale: 1.12 }, { scale: 1, duration: 1.9, ease: "power1.out" }, n0 + 0.1);
const i0 = W(9, 7) - 0.1;
tl.to("#buehne", { opacity: 1, duration: 0.12 }, i0); tl.to("#such", { opacity: 0, duration: 0.1 }, i0);
tl.to("#bonpos9", { y: 0, duration: 0.42, ease: "back.out(1.25)" }, i0 + 0.02);
tl.to("#dpapier", { y: -70, duration: 0.4, ease: "steps(5)" }, i0 + 0.42);
const bow = W(9, 9) + 0.12;
tl.to("#drumpf", { rotation: 27, svgOrigin: "0 -104", duration: 0.38, ease: "power2.inOut" }, bow);
tl.to("#daugen", { scaleY: 0.12, svgOrigin: "0 -372", duration: 0.12 }, bow + 0.12);
tl.to("#darmv", { rotation: -52, svgOrigin: "-106 -262", duration: 0.35, ease: "power2.inOut" }, bow);
tl.to("#darmh", { rotation: -40, svgOrigin: "106 -262", duration: 0.35, ease: "power2.inOut" }, bow);
tl.to("#drumpf", { rotation: 0, duration: 0.4, ease: "back.out(1.3)" }, bow + 0.95);
tl.to("#daugen", { scaleY: 1, duration: 0.12 }, bow + 1.05);
tl.to("#darmv,#darmh", { rotation: 0, duration: 0.35 }, bow + 0.95);
/* ---------- 10 Frage ---------- */
const q0 = V[10] - 0.1;
tl.to("#kegel", { opacity: 0, duration: 0.3 }, q0);
tl.to("#bonpos9", { x: 462, y: 150, scale: 0.72, duration: 0.5, ease: "power3.inOut" }, q0);
tl.to("#dpapier", { y: 0, duration: 0.4 }, q0);
tl.set("#bank0", { opacity: 1 }, q0);
S("#bank", { svgOrigin: "450 1252", y: 452, scale: 1.45 });
tl.to("#bank0", { y: 0, duration: 0.5, ease: "power3.out" }, q0 + 0.02);
F("#schild", { opacity: 1, scale: 0.4, rotation: -8, svgOrigin: "450 1165" }, { opacity: 1, scale: 1, rotation: -4, duration: 0.28, ease: "back.out(1.8)" }, W(10, 4));
const a0 = W(10, 6) - 0.28;
tl.to("#schild", { opacity: 0, scale: 0.6, duration: 0.16 }, a0);
tl.to("#bank", { scale: 1, duration: 0.45, ease: "power3.inOut" }, a0);
[["A", 6], ["B", 9], ["C", 12]].forEach(([b, n]) => tl.to("#karte" + b, { x: 0, duration: 0.3, ease: "back.out(1.1)" }, W(10, n) - 0.12));
["A", "B", "C"].forEach((b, i) => tl.to("#karte" + b, { x: 22, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut" }, TK.cap[TK.cap.length - 1] + 0.15 + i * 0.2));
tl.to("#darmv", { rotation: 95, svgOrigin: "-106 -262", duration: 0.35, ease: "back.out(1.4)" }, W(10, 6));
tl.to("#daugen", { x: -9, duration: 0.2 }, W(10, 6));
tl.to("#daugen", { scaleY: 0.1, duration: 0.07, yoyo: true, repeat: 1 }, D - 1.5);
tl.to("#drumpf", { rotation: -6, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }, D - 1.9);
tl.to("#darmv", { rotation: 72, duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut" }, W(10, 9) + 0.35);
tl.to("#daugen", { scaleY: 0.1, duration: 0.07, yoyo: true, repeat: 1 }, W(10, 9) + 0.75);
tl.to("#daugen", { scaleY: 0.1, duration: 0.07, yoyo: true, repeat: 1 }, D - 0.6);
/* ---------- HUD: reiner Zustand aus der Zeit ---------- */
const hl = document.getElementById("hudlabel"), hw = document.getElementById("hudwert"), vd = document.getElementById("verd");
const zahl = (n, k) => { const s = Math.abs(n).toFixed(k).split("."); s[0] = s[0].replace(/\B(?=(\d{3})+$)/g, "."); return s.join(",") + " €"; };
const lauf = (t, a, b, x, y) => { const p = Math.min(1, Math.max(0, (t - a) / (b - a))), q = 1 - Math.pow(1 - p, 2.2); return x + (y - x) * q; };
const BL = "#8FD3FF", RO = "#FF4D4D";
const setT = (e, s) => { if (e.textContent !== s) e.textContent = s; };
function hud(t) {
  let l, s, c = BL, u = 0;
  if (t < v) { l = "Was passiert, wenn …"; s = zahl(10000, 0); }
  else if (t < f1 - 0.1) { l = "Es fehlen"; s = "-" + zahl(lauf(t, v - 0.05, v + 0.35, 0, 1797), 0); c = RO; }
  else if (t < k0 + 0.2) { l = "Gezählt"; s = zahl(Math.round(lauf(t, f1, f2, 0, 100)) * 100, 0); }
  else if (t < p0 + 0.2) { l = "An der Kasse"; s = zahl(lauf(t, W(6, 3), b1 + 0.3, 0, 100), 2); }
  else if (t < W(7, 9)) { l = "Preis im Jahr 2020"; s = zahl(100, 2); }
  else if (t < r0 + 0.3) { l = "Preis im Jahr 2025"; s = zahl(lauf(t, W(7, 9) + 0.1, W(7, 11) + 0.5, 100, 121.9), 2); c = t > W(7, 10) ? RO : BL; }
  else if (t < n0 + 0.25) { l = "Kaufkraft"; s = zahl(lauf(t, W(8, 2), W(8, 9) + 0.6, 10000, 8203), 0); }
  else if (t < V[10]) { l = "Es fehlen"; s = "-" + zahl(lauf(t, n0 + 0.25, W(9, 3), 0, 1797), 0); c = RO; }
  else { l = "Unterm Bett fehlen"; s = "-" + zahl(1797, 0); c = RO; }
  setT(hl, l); setT(hw, s); hw.style.color = c;
  if (t >= V[3] - 0.1 && t < V[4] - 0.1) u = 1; else if (t >= V[4] - 0.1 && t < f0) u = 2; else if (t >= b1 && t < p0 + 0.2) u = 3; 
  vd.style.opacity = u ? 1 : 0; if (u) setT(vd, "Verdächtiger " + u + " von 3");
}
const uhr = { t: 0 };
tl.to(uhr, { t: D, duration: D, ease: "none", onUpdate: () => hud(uhr.t) }, 0);
[v, W(2, 7), W(3, 4) + 0.06, W(4, 4) + 0.06, W(9, 9)].forEach((t) => tl.fromTo("#hudwert", { x: 0 }, { x: 10, duration: 0.045, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t));
TK.cap.forEach((t, i) => { if (i) tl.fromTo("#capin" + i, { scale: 0.9, transformOrigin: "0% 50%" }, { scale: 1, duration: 0.12, ease: "power2.out" }, t); });
hud(0);
window.__timelines["main"] = tl;

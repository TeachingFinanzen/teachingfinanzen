"""Folge 4: baut index.html (und das Vorschaubild-Projekt) aus zeiten.json, film.js und bon.js. Schauplatz: See, Angelboot, Steg."""
import json, math, random, os, shutil
Z=json.load(open('zeiten.json')); N=11
GAP={1:.45,2:.45,3:.5,4:.45,5:.45,6:.5,7:.5,8:.5,9:.5,10:.45}
V={};t=.1
for i in range(1,N+1):
    V[i]=round(t,3); t+=Z[f'{i:02d}']['dauer']+GAP.get(i,0)
w=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][0],3)
we=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][1],3)
D=round(math.ceil((we(11,6)+1.0)*30)/30,3)
# (Zahl der gesprochenen Wörter, Text)
CAP={1:[(2,'Dieses <b>Handy</b>'),(3,'kostet <b>1 Euro.</b>'),(4,'Am Ende<br>zahlst du'),(1,'<i>1.153 Euro.</i>')],
2:[(4,'Denn der<br>eine Euro'),(4,'ist nur<br>der <i>Köder.</i>')],
3:[(3,'An der Schnur'),(3,'hängt ein<br><b>Vertrag:</b>'),(4,'<i>48 Euro</i><br>im Monat,'),(3,'<i>zwei Jahre</i> lang.')],
4:[(3,'Und wenn du'),(3,'beides <b>getrennt</b><br>kaufst?')],
5:[(3,'Das Handy allein'),(3,'kostet <b>646 Euro.</b>'),(5,'Dazu kommt ein<br>kleiner <b>Tarif</b>'),(5,'für <b>9 Euro</b><br>im Monat.')],
6:[(3,'Das macht<br>zusammen'),(1,'<b>862 Euro.</b>'),(3,'Du sparst also'),(3,'<b>fast 300 Euro.</b>')],
7:[(5,'Im Schnitt ist<br>getrennt kaufen'),(4,'rund <b>ein Viertel</b><br><b>günstiger.</b>')],
8:[(3,'Schau deshalb<br>immer'),(3,'auf die<br><b>Gesamtkosten:</b>'),(4,'den Preis<br>am Anfang'),(4,'und <b>alle Monate</b><br>zusammen.')],
9:[(6,'Und ein Handy<br>für <b>null Euro,</b>'),(5,'mit <b>25 Euro</b><br>im Monat?'),(3,'Was zahlst du'),(3,'in <b>zwei Jahren?</b>'),(2,'<b>A:</b> 300 Euro'),(2,'<b>B:</b> 600 Euro'),(4,'oder <b>C:</b><br>900 Euro?')],
10:[(3,'Schreib<br>deinen <b>Tipp</b>'),(3,'in die<br><b>Kommentare.</b>')],
11:[(2,'Und <b>abonnier,</b>'),(5,'bevor der nächste<br><i>Köder</i> kommt.')]}
caps=[]
for i,l in CAP.items():
    n=0
    for c,h in l: caps.append([w(i,n),h]); n+=c
    assert n==len(Z[f'{i:02d}']['woerter']),i
caps[0][0]=0
C=''
for k,(s,h) in enumerate(caps):
    e=caps[k+1][0] if k+1<len(caps) else D
    C+=f'<div class="clip cap" id="cap{k}" data-start="{s}" data-duration="{round(e-s,3)}" data-track-index="20" data-track-kind="captions"><div class="capin" id="capin{k}">{h}</div></div>\n'
NOTE=[('n3',w(3,1),V[4]-.25,1480,'Annahme: 47,99 € im Monat,<br>24 Monate, 1 € am Anfang'),
('n5',w(5,3),V[6]-.3,1450,'646 €: Durchschnittspreis 2026, Bitkom.<br>Tarif 8,99 €, oft weniger Daten: Annahme'),
('n7',w(7,1),V[8]-.3,1290,'Verivox-Vergleich, Januar 2026: 4 Anbieter,<br>2 Handys. Einzelne Angebote weichen ab.')]
for id,s,e,y,h in NOTE:
    C+=f'<div class="clip note" id="{id}" style="top:{y}px" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="21"><div id="{id}in"><span>{h}</span></div></div>\n'
A=''.join(f'<audio id="stimme{i:02d}" src="assets/satz{i:02d}.wav" data-start="{V[i]}" data-duration="{Z[f"{i:02d}"]["dauer"]-.01:.3f}" data-track-index="30" data-volume="1"></audio>\n' for i in V)
A+=f'<audio id="geraeusche" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="31" data-volume="1"></audio>\n'
INK='#0E1116';BLAU='#8FD3FF';ROT='#FF4D4D';PAP='#F4F1E8';HAUT='#C9D3DF'
R=random.Random(11)
# ---------- Bausteine ----------
def karte(id,tx,b=230,h=108,cl='karte',fs=46):
    q=h*.17;x=b/2;y=h/2
    return f'<g id="{id}" class="{cl}"><path d="M{-x} {-y}H{x}V{-q}A{q} {q} 0 0 0 {x} {q}V{y}H{-x}V{q}A{q} {q} 0 0 0 {-x} {-q}Z" fill="{PAP}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{-x+b*.2} {-y+6}V{y-6}" stroke="{INK}" stroke-width="4" stroke-dasharray="9 9" opacity=".55"/><path d="M{-x+b*.27} {y-h*.16}H{x-b*.1}" stroke="#1E88D2" stroke-width="{h*.07:.0f}"/><text x="{b*.1:.0f}" y="{fs*.2:.0f}" text-anchor="middle" class="ab" font-size="{fs}" fill="{INK}">{tx}</text></g>'
def fing(x,y,b,h,r=0): return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{min(b,h)/2}" fill="{HAUT}" stroke="{INK}" stroke-width="5" transform="rotate({r} {x+b/2} {y+h/2})"/>'
hand=f'''<path d="M150 60 L760 520 L600 760 L40 150Z" fill="#48607C"/><path d="M130 100L640 620" stroke="#5C7695" stroke-width="14"/><path d="M90 20 L200 110 L120 210 L20 120Z" fill="#6F8BAC"/>{fing(-300,-30,190,46,6)}{fing(-312,6,200,48,0)}{fing(-290,44,190,46,-7)}<path d="M-160 -40 Q-60 -4 90 20 Q150 90 60 150 Q-60 160 -150 84Z" fill="{HAUT}"/><path d="M-130 20 Q-40 60 60 64" stroke="#8D9BAC" stroke-width="6" fill="none" stroke-linecap="round"/>{fing(-120,-44,150,50,20)}'''
def falten(x,y,b,h,n,c1,c2): return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{c1}"/>'+''.join(f'<rect x="{x+b/n*k+b/n*.55:.0f}" y="{y}" width="{b/n*.3:.0f}" height="{h}" fill="{c2}"/>' for k in range(n))
def popcorn(s=1): return f'<g transform="scale({s})"><path d="M-58 -96 L58 -96 L42 30 H-42Z" fill="{PAP}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-34 -94L-25 28M34 -94L25 28M0 -94V28" stroke="#1E88D2" stroke-width="15"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF8E0" stroke="{INK}" stroke-width="4"/>' for x,y,r in [(-40,-106,20),(-8,-114,23),(28,-108,22),(-22,-132,19),(12,-138,20)])+'</g>'
# ---------- Wasser und Requisiten ----------
def strahl(x): return f'<path d="M{x} -560H{x+110}L{x-220} 2400H{x-560}Z" fill="#CBEBFF" opacity=".06"/>'
haken_svg='<path d="M0 -8V70Q0 112 -36 112Q-70 112 -70 78" stroke="#DCE8F4" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M-70 78L-88 102M-70 78L-52 100" stroke="#DCE8F4" stroke-width="10" stroke-linecap="round"/><circle cy="-14" r="12" fill="none" stroke="#DCE8F4" stroke-width="8"/>'
def telefon(id,boese=0):
    gut='' if boese else ''
    return f'<g id="{id}"><rect x="-106" y="-200" width="212" height="400" rx="34" fill="#0B0F15" stroke="#DCE8F4" stroke-width="7"/><rect x="-90" y="-182" width="180" height="364" rx="22" fill="#1E88D2"/><path d="M-90 -40L66 -182H-68Q-90 -182 -90 -160Z" fill="#8FD3FF" opacity=".28"/><rect x="-30" y="-172" width="60" height="14" rx="7" fill="#0B0F15"/><g id="{id}g" opacity="{0 if boese else 1}"><ellipse cx="-36" cy="-20" rx="13" ry="20" fill="#fff"/><ellipse cx="36" cy="-20" rx="13" ry="20" fill="#fff"/><path d="M-36 36Q0 72 36 36" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g><g id="{id}b" opacity="{1 if boese else 0}"><path d="M-64 -56L-16 -32M64 -56L16 -32" stroke="#fff" stroke-width="12" stroke-linecap="round"/><ellipse cx="-36" cy="-8" rx="14" ry="17" fill="#fff"/><ellipse cx="36" cy="-8" rx="14" ry="17" fill="#fff"/><path d="M-58 32H58Q50 92 0 92T-58 32Z" fill="#fff"/><path d="M-30 34V74M0 34V90M30 34V74" stroke="#1E88D2" stroke-width="5"/></g></g>'
def schild_svg(id,tx,b=300,h=150,fs=92,c='#0E1116',bg=None):
    x=b/2;y=h/2
    return f'<g id="{id}"><path d="M{-x+44} {-y}H{x-16}Q{x} {-y} {x} {-y+16}V{y-16}Q{x} {y} {x-16} {y}H{-x+44}L{-x} {y-46}V{-y+46}Z" fill="{bg or PAP}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="{-x+38}" r="12" fill="{INK}"/><text x="26" y="{fs*.36:.0f}" text-anchor="middle" class="ab" font-size="{fs}" fill="{c}">{tx}</text></g>'
def fisch(c): return f'<path d="M-46 0Q-10 -34 34 -6L62 -28V28L34 6Q-10 34 -46 0Z" fill="{c}"/><circle cx="-22" cy="-5" r="5" fill="#0E1116"/>'
def bretter(x,y,b,h,n,c='#48607C',c2='#3A5270'): return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{c}"/>'+''.join(f'<path d="M{x} {y+h/n*k:.0f}H{x+b}" stroke="{c2}" stroke-width="6"/>' for k in range(1,n))
welle=lambda y,c,o=1,a=18: f'<path d="M-700 {y} '+' '.join(f'q40 {-a} 80 0 t80 0' for _ in range(16))+f' V{y+90} H-700Z" fill="{c}" opacity="{o}"/>'
himmel=lambda y0,y1: f'<rect x="-700" y="{y0}" width="2500" height="{y1-y0}" fill="url(#abend)"/>'
# ---------- See: Boot oben, Köder unten ----------
SX=430
tags=''.join(f'<g id="tg{m}"><g class="tgi"><path d="M{SX} {-470+m*55}h{(-1 if m%2 else 1)*34}" stroke="#DCE8F4" stroke-width="5"/><g transform="translate({SX+(-1 if m%2 else 1)*122} {-470+m*55})"><rect x="-88" y="-36" width="176" height="72" rx="10" fill="{PAP}" stroke="{INK}" stroke-width="5"/><text y="15" text-anchor="middle" class="ab" font-size="40" fill="{INK}">47,99 €</text></g></g></g>' for m in range(24))
see=f'''<g id="see">{himmel(-2600,-540)}<circle cx="210" cy="-1000" r="120" fill="#CBEBFF" opacity=".25"/><circle cx="210" cy="-1000" r="76" fill="#DCE8F4"/>
<path d="M-700 -560L-500 -700L-330 -610L-80 -760L160 -590L400 -690L640 -590L900 -740L1180 -600L1400 -690L1800 -560Z" fill="#1D3E5E"/>
<rect x="-700" y="-560" width="2500" height="4000" fill="url(#wasser2)"/>{''.join(strahl(x) for x in (-250,80,420,760,1100))}
<path d="M-700 1790Q-300 1730 100 1780T900 1770T1800 1790V2700H-700Z" fill="#14324D"/>{''.join(f'<path d="M{x} 1810q-30 -70 0 -140t0 -{h}" stroke="#1E6A8E" stroke-width="20" fill="none" stroke-linecap="round"/>' for x,h in ((70,110),(120,60),(900,130),(960,70),(1010,110)))}
{''.join(f'<circle class="blase" r="{R.choice([5,8,11,14])}" fill="none" stroke="#CBEBFF" stroke-width="4"/>' for _ in range(22))}{''.join(f'<g class="fisch">{fisch(c)}</g>' for c in ('#5FA9D8','#3F7FB0','#8FC9EC','#3F7FB0','#5FA9D8'))}
<g id="boot"><path d="M560 -742L{SX} -900" stroke="#C4B08B" stroke-width="16" stroke-linecap="round"/><g id="bonB"></g><path d="M470 -640H1010L940 -520H540Z" fill="#1E88D2" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M482 -610H996" stroke="#8FD3FF" stroke-width="12"/><text x="740" y="-562" text-anchor="middle" class="ab" font-size="38" fill="#fff">1-€-HANDYS</text></g>{welle(-536,'#2F7FAE')}<path id="schnur" d="M{SX} -900V790" stroke="#DCE8F4" stroke-width="6"/>{tags}
<g id="koeder"><g transform="translate({SX} 790)">{haken_svg}</g><g transform="translate({SX-60} 1090)">{telefon('tel')}</g></g>
<g id="preis"><g id="pv">{schild_svg('pv1','1 €',300,170,108)}</g><g id="ph">{schild_svg('ph1','1.153 €',450,180,90,'#fff','#D92B2B')}</g></g><g id="greif"><g transform="rotate(38)">{hand}</g></g></g>'''
# ---------- Marktstand ----------
kiste=lambda id,x,tx: f'<g id="{id}"><rect x="{x}" y="1040" width="270" height="290" rx="8" fill="#6F8BAC" stroke="{INK}" stroke-width="6"/><path d="M{x} 1136H{x+270}M{x} 1234H{x+270}" stroke="#48607C" stroke-width="8"/><rect x="{x+35}" y="1146" width="200" height="78" rx="8" fill="{PAP}"/><text x="{x+135}" y="1202" text-anchor="middle" class="ab" font-size="46" fill="{INK}">{tx}</text></g>'
sim=f'<g id="sim"><path d="M-80 -110H40L84 -66V110H-80Z" fill="#8FD3FF" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><rect x="-46" y="-34" width="96" height="100" rx="14" fill="#F4F1E8" stroke="{INK}" stroke-width="6"/><path d="M-46 0H50M-46 32H50M2 -34V66" stroke="{INK}" stroke-width="5"/></g>'
markt=f'''<g id="markt">{himmel(-700,1120)}<path d="M-700 1120L-400 960L0 1080L320 940L640 1070L1000 950L1400 1080L1800 960V1200H-700Z" fill="#1D3E5E"/><rect x="-700" y="1110" width="2500" height="300" fill="#1F6C9A"/>{welle(1118,'#2F7FAE')}
{bretter(-700,1400,2500,900,7)}<path d="M40 700V1400M850 700V1400" stroke="#8CA0B8" stroke-width="22"/>
<path d="M10 700H880L850 690H40Z" fill="#48607C"/>{''.join(f'<path d="M{10+k*87} 690H{97+k*87}V770Q{53.5+k*87} 830 {10+k*87} 770Z" fill="{"#1E88D2" if k%2 else "#F4F1E8"}"/>' for k in range(10))}
<g id="telm"><g transform="translate(265 1010) scale(.62)">{telefon('tel2')}</g></g><g id="simm"><g transform="translate(595 1000)">{sim}</g></g>{kiste('ki1',130,'Handy')}{kiste('ki2',400,'Tarif')}<g id="band"><path d="M130 1186H670" stroke="{ROT}" stroke-width="26"/><path d="M400 1186L340 1120M400 1186L460 1120" stroke="{ROT}" stroke-width="20" stroke-linecap="round"/><circle cx="400" cy="1186" r="26" fill="{ROT}" stroke="{INK}" stroke-width="5"/></g>
<rect x="20" y="1330" width="850" height="60" rx="8" fill="#8CA0B8"/><rect x="40" y="1390" width="810" height="250" fill="#48607C"/><path d="M40 1470H850M40 1556H850" stroke="#3A5270" stroke-width="6"/>
<g id="s646">{schild_svg('s646i','646 €',320,140,72)}</g><g id="s899">{schild_svg('s899i','24 × 8,99 €',430,140,52)}</g><g id="bonM"></g></g>'''
# ---------- Zwei Stapel, maßstäblich (0,42 px je Euro) ----------
M=.42; B0=1330
def stapel(id,x,b,h,y0,c,c2): return f'<g id="{id}"><rect x="{x}" y="{y0-h:.0f}" width="{b}" height="{h:.0f}" fill="{c}" stroke="{INK}" stroke-width="6"/>'+''.join(f'<path d="M{x+6} {y0-k*40}H{x+b-6}" stroke="{c2}" stroke-width="5"/>' for k in range(1,int(h//40)+1))+'</g>'
h1=1152.76*M;h2=646*M;h3=215.76*M
vergl=f'''<g id="vergl">{himmel(-700,1120)}<rect x="-700" y="1110" width="2500" height="300" fill="#1F6C9A"/>{welle(1118,'#2F7FAE')}{bretter(-700,1330,2500,1000,8)}
<clipPath id="cs1"><rect id="cr1" x="100" y="800" width="300" height="534"/></clipPath><clipPath id="cs2"><rect id="cr2" x="440" y="800" width="300" height="534"/></clipPath>
<g clip-path="url(#cs1)">{stapel('st1',120,260,h1,B0,ROT,'#B92F2F')}</g><g clip-path="url(#cs2)">{stapel('st2',460,260,h2,B0,'#1E88D2','#0F5F98')}{stapel('st3',460,260,h3,B0-h2,BLAU,'#5FA9D8')}</g>
<text x="250" y="1120" text-anchor="middle" class="ab" font-size="58" fill="#fff" id="t1">1.153 €</text><text x="590" y="1240" text-anchor="middle" class="ab" font-size="54" fill="#fff" id="t2">646 €</text><text x="590" y="{B0-h2-30:.0f}" text-anchor="middle" class="ab" font-size="46" fill="{INK}" id="t3">216 €</text>
<rect x="110" y="1352" width="280" height="62" rx="10" fill="{PAP}"/><text x="250" y="1396" text-anchor="middle" class="in" font-size="38" fill="{INK}">Mit Vertrag</text><rect x="450" y="1352" width="280" height="62" rx="10" fill="{PAP}"/><text x="590" y="1396" text-anchor="middle" class="in" font-size="38" fill="{INK}">Getrennt</text>
<g id="luecke"><rect x="463" y="{B0-h1:.0f}" width="254" height="{h1-h2-h3:.0f}" rx="8" fill="#0E1116" fill-opacity=".55" stroke="{BLAU}" stroke-width="7" stroke-dasharray="18 14"/><text x="590" y="{B0-h1+(h1-h2-h3)/2+20:.0f}" text-anchor="middle" class="ab" font-size="56" fill="{BLAU}">291 €</text></g><g id="bonC"></g></g>'''
# ---------- Ein Viertel ----------
def viertel_svg(k,c,tx=''):
    a=[(0,-1,1,0),(1,0,0,1),(0,1,-1,0),(-1,0,0,-1)][k];r=250
    return f'<g id="v{k}"><path d="M0 0L{a[0]*r} {a[1]*r}A{r} {r} 0 0 1 {a[2]*r} {a[3]*r}Z" fill="{c}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>{tx}</g>'
viertel=f'''<g id="viertel"><rect x="-700" y="-700" width="2500" height="3400" fill="url(#wasser2b)"/>{''.join(strahl(x) for x in (0,420,900))}{''.join(f'<circle class="blase2" r="{R.choice([6,9,13])}" fill="none" stroke="#CBEBFF" stroke-width="4"/>' for _ in range(16))}
<g transform="translate(400 1010)">{viertel_svg(1,'#C4D3E2')}{viertel_svg(2,'#C4D3E2')}{viertel_svg(3,'#C4D3E2')}<text x="-100" y="-62" text-anchor="middle" class="ab" font-size="130" fill="{INK}">€</text>{viertel_svg(0,BLAU,f'<text x="104" y="-80" text-anchor="middle" class="ab" font-size="76" fill="{INK}">25 %</text>')}</g>
<path d="M-700 1620Q-300 1560 100 1610T900 1600T1800 1620V2700H-700Z" fill="#14324D"/><g id="bonP"></g></g>'''
# ---------- Bon hängt selbst am Haken ----------
haken=f'''<g id="haken">{himmel(-700,1330)}<circle cx="200" cy="520" r="150" fill="#CBEBFF" opacity=".16"/><path d="M-700 1330L-420 1180L0 1290L320 1160L640 1280L1000 1170L1400 1290L1800 1190V1400H-700Z" fill="#1D3E5E"/><rect x="-700" y="1320" width="2500" height="1400" fill="url(#wasser3)"/>{welle(1326,'#2F7FAE')}
<g id="haengt"><path d="M850 200L868 640" stroke="#DCE8F4" stroke-width="7"/><g id="bonH"></g><g transform="translate(870 655) scale(.9)">{haken_svg}</g></g>
<g id="tafel"><path d="M150 1250V1560M590 1250V1560" stroke="#C4B08B" stroke-width="26"/><rect x="96" y="780" width="560" height="480" rx="18" fill="{PAP}" stroke="{INK}" stroke-width="8"/><rect x="96" y="780" width="560" height="96" rx="18" fill="#1E88D2"/><text x="376" y="848" text-anchor="middle" class="ab" font-size="56" fill="#fff">Gesamtkosten</text>
<g id="z1"><text x="130" y="952" class="in" font-size="42" fill="{INK}">Anfang</text><text x="626" y="954" text-anchor="end" class="ab" font-size="50" fill="{INK}">1,00 €</text></g><g id="z2"><text x="122" y="1044" class="in" font-size="36" fill="{INK}">24 × 47,99 €</text><text x="634" y="1046" text-anchor="end" class="ab" font-size="45" fill="{INK}">1.151,76 €</text></g><g id="z3"><path d="M126 1088H626" stroke="{INK}" stroke-width="8"/><text x="626" y="1194" text-anchor="end" class="ab" font-size="88" fill="#C81E1E">1.152,76 €</text></g></g></g>'''
# ---------- Steg mit Wegweiser ----------
def brett(b,y,tx): return f'<path d="M110 {y}H752L796 {y+73}L752 {y+146}H110Z" fill="#48607C" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><g id="zeile{b}"><path d="M110 {y}H752L796 {y+73}L752 {y+146}H110Z" fill="{PAP}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M110 {y}H264V{y+146}H110Z" fill="{BLAU}" stroke="{INK}" stroke-width="6"/><text x="187" y="{y+108}" text-anchor="middle" class="ab" font-size="100" fill="{INK}">{b}</text><text x="316" y="{y+105}" class="ab" font-size="92" fill="{INK}">{tx}</text></g>'
quiz=f'''<g id="quiz">{himmel(-700,1420)}<circle cx="880" cy="170" r="70" fill="#DCE8F4" opacity=".9"/><path d="M-700 1420L-420 1280L0 1390L320 1260L640 1380L1000 1270L1400 1390L1800 1290V1500H-700Z" fill="#1D3E5E"/><rect x="-700" y="1410" width="2500" height="1200" fill="url(#wasser3)"/>{welle(1416,'#2F7FAE')}
{bretter(-700,1640,2500,90,2,'#6F8BAC','#48607C')}<path d="M100 1730V2300M500 1730V2300M940 1730V2300" stroke="#3A5270" stroke-width="44"/><path d="M430 690V1644" stroke="#C4B08B" stroke-width="40"/><path d="M418 700V1640" stroke="#A8946F" stroke-width="8"/>
<g id="antw">{brett('A',730,'300 €')}{brett('B',898,'600 €')}{brett('C',1066,'900 €')}</g>
<g id="drei"><g id="q1"><g transform="translate(250 960) rotate(-6) scale(.74)">{telefon('tel3')}</g><g transform="translate(300 1120)">{schild_svg('q0','0 €',260,130,80)}</g></g><g id="q2"><rect x="430" y="800" width="330" height="330" rx="18" fill="{PAP}" stroke="{INK}" stroke-width="7"/><rect x="430" y="800" width="330" height="84" rx="18" fill="#1E88D2"/><text x="595" y="860" text-anchor="middle" class="in" font-size="48" fill="#fff">Monat</text><text x="595" y="1038" text-anchor="middle" class="ab" font-size="118" fill="{INK}">25 €</text></g></g>
<g id="abo"><path d="M110 760H740V1230H110Z" fill="#33506E" stroke="{INK}" stroke-width="7"/><g id="aknopf"><rect x="140" y="800" width="570" height="160" rx="80" fill="{BLAU}"/><text id="abotext" x="425" y="902" text-anchor="middle" class="ab" font-size="66" fill="{INK}">Abonnieren</text></g><g id="daumen"><path d="M-64 -14H-30V74H-64ZM-18 -14L16 -84Q46 -84 38 -44L32 -16H78Q98 -12 92 8L76 62Q72 74 58 74H-18Z" fill="{PAP}"/></g><g id="zeiger"><path d="M0 0L0 92L24 70L42 108L62 98L44 62L76 60Z" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>
<g id="bonR"></g><g id="blase"><path d="M150 1292H660Q692 1292 692 1324V1434Q692 1466 660 1466H270L206 1524L214 1466H150Q118 1466 118 1434V1324Q118 1292 150 1292Z" fill="{PAP}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><circle cx="196" cy="1379" r="44" fill="#1E88D2"/><circle cx="196" cy="1366" r="15" fill="{PAP}"/><path d="M168 1404Q196 1376 224 1404" fill="{PAP}"/><text x="262" y="1398" class="ab" font-size="56" fill="{INK}">Mein Tipp:</text><rect id="strich" x="612" y="1346" width="9" height="64" rx="3" fill="#1E88D2"/></g></g>'''
wisch='<g id="wisch"><path d="M-40 60 '+' '.join('q70 -90 140 0 t140 0' for _ in range(5))+' V2900 H-40Z" fill="#8FD3FF"/><path d="M-90 130 '+' '.join('q70 -90 140 0 t140 0' for _ in range(5))+' V2900 H-90Z" fill="#1E88D2"/><path d="M-40 260 '+' '.join('q70 -90 140 0 t140 0' for _ in range(5))+' V2900 H-40Z" fill="#0F5F98"/>'+''.join(f'<circle cx="{R.randint(40,1040)}" cy="{R.randint(360,2800)}" r="{R.choice([12,20,30])}" fill="none" stroke="#8FD3FF" stroke-width="6" opacity=".6"/>' for _ in range(40))+'</g>'
defs=f'''<defs><linearGradient id="abend" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0E1B2B"/><stop offset=".55" stop-color="#1B3A5E"/><stop offset="1" stop-color="#3F7FB0"/></linearGradient><linearGradient id="wasser" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#17598A"/><stop offset="1" stop-color="#0C3152"/></linearGradient><linearGradient id="wasser2" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2878A8"/><stop offset=".35" stop-color="#1B5F8E"/><stop offset=".62" stop-color="#103F64"/><stop offset="1" stop-color="#0A2740"/></linearGradient><linearGradient id="wasser2b" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1B5F8E"/><stop offset="1" stop-color="#0C3152"/></linearGradient><linearGradient id="wasser3" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1F6C9A"/><stop offset="1" stop-color="#103F64"/></linearGradient>
<linearGradient id="kopfg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity=".35"/><stop offset=".85" stop-color="{INK}" stop-opacity=".6"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient><linearGradient id="k2g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0E1B2B"/><stop offset=".84" stop-color="#0E1B2B"/><stop offset="1" stop-color="#0E1B2B" stop-opacity="0"/></linearGradient></defs>'''
bild=f'''<div class="clip szene" id="buehne" data-start="0" data-duration="{D}" data-track-index="1"><svg viewBox="0 0 1080 1920">{defs}
{see}{markt}{vergl}{viertel}{haken}{quiz}<rect id="kopf2" width="1080" height="770" fill="url(#k2g)" opacity="0"/><rect id="kopfv" width="1080" height="700" fill="url(#kopfg)"/>{wisch}</svg></div>'''
CSS=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{INK};font-family:"Inter"}}
.szene{{position:absolute;inset:0;overflow:hidden;z-index:1}} .szene svg{{display:block;width:1080px;height:1920px}}
.ab{{font-family:"Archivo Black";font-weight:400}} .in{{font-family:"Inter";font-weight:700}}'''
T={'V':V,'D':D,'w':{i:[[w(i,n),we(i,n)] for n in range(len(Z[f'{i:02d}']['woerter']))] for i in V},'cap':[c[0] for c in caps]}
json.dump(T,open('takt.json','w'))
bonjs=open('bon.js').read()
js=bonjs+open('film.js').read().replace('/*TAKT*/',json.dumps(T,separators=(',',':')))
open('../index.html','w').write(f'''<!doctype html>
<html lang="de" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
{CSS}
#hud{{position:absolute;left:120px;top:272px;width:768px;height:176px;z-index:12}}
#hudlabel{{position:absolute;left:4px;top:0;font:700 38px/44px "Inter";color:#C6D3E1;white-space:nowrap}}
#hudwert{{position:absolute;left:0;top:46px;font:400 120px/124px "Archivo Black";letter-spacing:-.02em;color:{BLAU};white-space:nowrap}}
.cap{{position:absolute;left:120px;top:458px;width:768px;height:172px;z-index:12}}
.capin{{font:400 80px/84px "Archivo Black";letter-spacing:-.015em;color:{PAP};white-space:nowrap}}
.capin b{{font-weight:400;color:{BLAU}}} .capin i{{font-style:normal;color:{ROT}}} .capin .k{{font-size:74px;letter-spacing:-.03em}}
.note{{position:absolute;left:120px;width:768px;height:110px;z-index:13}} .note span{{display:inline-block;font:700 32px/42px "Inter";letter-spacing:-.02em;color:{PAP};background:rgba(14,17,22,.92);border-radius:16px;padding:8px 20px;white-space:nowrap}}
#n7 span{{font-size:31px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{bild}
<div id="hud" class="clip" data-start="0" data-duration="{D}" data-track-index="10"><div id="hudlabel">Handy „für 1 €“ (Beispiel)</div><div id="hudwert">1.152,76 €</div></div>
{C}{A}</div>
<script>
{js}
</script></body></html>''')
print('Dauer',D,V)
# ---------- Vorschaubild (eigenes Standbild-Projekt in /tmp) ----------
os.makedirs('/tmp/thumb4/assets',exist_ok=True)
for f in ('hyperframes.json','package.json','meta.json'): shutil.copy('../'+f,'/tmp/thumb4/'+f)
shutil.copy('../assets/gsap.min.js','/tmp/thumb4/assets/')
open('/tmp/thumb4/index.html','w').write(f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920"><div id="b" class="clip szene" data-start="0" data-duration="1" data-track-index="0"><svg viewBox="0 0 1080 1920">{defs}
<rect width="1080" height="1920" fill="url(#wasser)"/>{''.join(strahl(x) for x in (100,420,800))}
<path d="M300 560V900" stroke="#DCE8F4" stroke-width="10"/><g transform="translate(300 900) scale(1.5)">{haken_svg}</g><g transform="translate(300 1330) rotate(-6) scale(1.45)">{telefon('tp',1)}</g><g id="bt"></g><g transform="translate(330 1690) rotate(-8)">{schild_svg('ts','1 €',430,210,120)}</g>
<text x="540" y="270" text-anchor="middle" class="ab" font-size="150" fill="{PAP}" letter-spacing="-3">1 EURO?</text><text x="540" y="490" text-anchor="middle" class="ab" font-size="200" fill="{ROT}" letter-spacing="-8">1.153 €</text>
</svg></div></div><script>{bonjs}
const B=macheBon("bt");B.zeichne(Object.assign({{}},NEUTRAL,M.triumph,{{x:800,y:2200,w:520,L:1290,ax1:-10,ay1:120,ax2:30,ay2:90,tilt:-3}}),0.5);
window.__timelines={{main:gsap.timeline({{paused:true}})}};window.__timelines.main.to("#bt",{{opacity:1,duration:1}},0);</script></body></html>''')

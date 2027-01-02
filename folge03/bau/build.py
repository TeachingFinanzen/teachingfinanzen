"""Folge 3: baut index.html (und das Vorschaubild-Projekt) aus zeiten.json, film.js und bon.js. Schauplatz: ein leeres Kino."""
import json, math, random, os, shutil
Z=json.load(open('zeiten.json')); N=12
GAP={1:.45,2:.45,3:.45,4:.45,5:.4,6:.45,7:.45,8:.45,9:.5,10:.5,11:.45}
V={};t=.1
for i in range(1,N+1):
    V[i]=round(t,3); t+=Z[f'{i:02d}']['dauer']+GAP.get(i,0)
w=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][0],3)
we=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][1],3)
D=round(math.ceil((we(12,5)+1.0)*30)/30,3)
# (Zahl der gesprochenen Wörter, Text)
CAP={1:[(4,'Dieser Probemonat<br>war <b>gratis.</b>'),(3,'Er hat dich'),(3,'<i>455 Euro</i><br>gekostet.')],
2:[(3,'Seit <b>drei Jahren</b>'),(3,'läuft der Film'),(3,'<b>nur für dich.</b>'),(3,'Aber dein Platz'),(2,'ist <i>leer.</i>')],
3:[(4,'War das<br>ein <b>Hacker?</b>'),(1,'<i>Nein.</i>'),(4,'Wurde es<br>heimlich <b>teurer?</b>'),(2,'<i>Auch nicht.</i>')],
4:[(4,'Es war der<br><b>Kassenzettel.</b>'),(4,'Jeden Monat<br>reißt er'),(3,'eine <b>Karte ab.</b>')],
5:[(3,'Nach einem<br><b>Jahr</b>'),(2,'sind es'),(2,'<i>so viel.</i>')],
6:[(3,'Nach <b>drei Jahren</b>'),(1,'<i>so viel!</i>'),(4,'Und du hast<br>keinen'),(3,'<i>einzigen Film</i><br>gesehen.')],
7:[(4,'Fast <b>jeder fünfte</b><br>Haushalt'),(3,'zahlt für<br><b>Streaming,</b>'),(4,'das gerade<br><i>niemand nutzt.</i>')],
8:[(3,'Das nennt man'),(2,'<b class="k">stillschweigende</b><br><b>Verlängerung.</b>'),(3,'Du sagst <b>nichts,</b>'),(4,'also läuft es<br><i>weiter.</i>')],
9:[(4,'Nach der ersten<br>Laufzeit'),(4,'kommst du<br>aber meist'),(5,'mit <b>einem Monat</b><br>Frist heraus.')],
10:[(3,'Und was kosten'),(2,'<b>drei Abos</b>'),(4,'für je <b>5 Euro</b>'),(3,'in <b>zwei Jahren?</b>'),(2,'<b>A:</b> 360 Euro'),(2,'<b>B:</b> 180 Euro'),(4,'oder <b>C:</b><br>120 Euro?')],
11:[(3,'Schreib<br>deinen <b>Tipp</b>'),(3,'in die<br><b>Kommentare.</b>')],
12:[(3,'Und <b>dieses Abo</b>'),(3,'kostet wirklich<br><b>nichts.</b>')]}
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
NOTE=[('n4',V[4]+.1,w(5,5),704,'Annahme: 12,99 € im Monat,<br>der erste Monat ist gratis'),
('n6',w(6,1),w(6,4)-.1,704,'Annahme: Preis bleibt gleich.<br>35 × 12,99 € = 454,65 €'),
('n7',w(7,2),V[8]-.3,1190,'19 % in den letzten vier Wochen.<br>Quelle: Finanztip-Umfrage, November 2026'),
('n9',w(9,1),V[10]-.3,1120,'§ 309 Nr. 9 BGB, Verträge ab März 2022.<br>Gilt nicht für Versicherungen.')]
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
# ---------- Kinosaal ----------
def sitz(x,y,s,hell=0,nr=''):
    a,b,c=('#3F7FB0','#5FA9D8','#2F6690') if hell else ('#2F4964','#3B5B7C','#253B52')
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-112" y="92" width="36" height="190" rx="14" fill="{c}"/><rect x="76" y="92" width="36" height="190" rx="14" fill="{c}"/><rect x="-92" y="-6" width="184" height="290" rx="44" fill="{c}"/><rect x="-92" y="-14" width="184" height="270" rx="44" fill="{a}"/><path d="M-60 6 Q0 -14 60 6" stroke="{b}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-62 60V222M62 60V222" stroke="{b}" stroke-width="7" stroke-linecap="round" opacity=".6"/><rect x="-26" y="30" width="52" height="30" rx="7" fill="{b}"/><text y="53" text-anchor="middle" class="ab" font-size="22" fill="{INK}">{nr}</text></g>'
def reihe(y,s,x0,n,frei=None,nr=1): return f'<rect x="-400" y="{y+190*s:.0f}" width="1900" height="{150*s:.0f}" fill="#141D2A"/>'+''.join(sitz(x0+k*232*s,y,s,frei==k,nr+k) for k in range(n))
netz='<g stroke="#DCE8F4" stroke-width="4" fill="none" opacity=".85"><path d="M0 0L150 26M0 0L128 92M0 0L74 142M0 0L14 160"/><path d="M52 9Q40 24 45 32Q30 36 26 50Q16 46 5 56M98 17Q76 42 84 60Q56 66 48 93Q28 88 9 104M150 26Q118 66 128 92Q88 102 74 142Q46 134 14 160"/></g>'
saal=f'''<g id="saal"><rect x="-500" y="-400" width="2100" height="2900" fill="#111926"/>
{falten(-500,720,2100,420,26,'#16233A','#1B2C47')}
<rect x="36" y="222" width="1008" height="498" rx="10" fill="#070A0F"/><rect x="54" y="240" width="972" height="462" fill="url(#lein)"/><rect id="flacker" x="54" y="240" width="972" height="462" fill="{BLAU}" opacity=".06"/>
{falten(-500,-400,2100,600,30,'#1B3A5E','#244B77')}<path d="M-500 200 {' '.join('q35 44 70 0' for _ in range(30))} V180H-500Z" fill="#1B3A5E"/><path d="M-500 200 {' '.join('q35 44 70 0' for _ in range(30))}" stroke="{BLAU}" stroke-width="7" fill="none" opacity=".55"/>
{falten(-500,200,536,720,8,'#1B3A5E','#244B77')}{falten(1044,200,536,720,8,'#1B3A5E','#244B77')}
<rect x="-500" y="1010" width="2100" height="900" fill="#1A2535"/><rect x="-500" y="996" width="2100" height="22" fill="#3A5270"/>
<path id="strahl" d="M54 702H1026L1500 1960H-420Z" fill="url(#lichtb)"/>
{''.join(f'<circle class="staub" r="{R.choice([3,4,5])}" fill="#DCE8F4"/>' for _ in range(26))}
{reihe(1130,.78,-60,8,None,1)}<g id="bonH"></g>{reihe(1330,1.0,46,5,2,11)}
<g id="platz"><g id="spot"><ellipse cx="510" cy="1400" rx="330" ry="300" fill="url(#spotg)"/></g><g id="netz"><g transform="translate(422 1322)">{netz}</g><g transform="translate(602 1322) scale(-.8 .8)">{netz}</g></g><g id="schild"><path d="M450 1386L510 1350L570 1386" stroke="#DCE8F4" stroke-width="5" fill="none"/><rect x="424" y="1384" width="172" height="112" rx="10" fill="{PAP}" stroke="{INK}" stroke-width="5"/><text x="510" y="1422" text-anchor="middle" class="in" font-size="27" fill="{INK}">Reserviert</text><text x="510" y="1476" text-anchor="middle" class="ab" font-size="50" fill="#0F5F98">DU</text></g>
<g id="spinne"><path d="M0 -300V0" stroke="#DCE8F4" stroke-width="3"/><circle r="17" fill="{INK}" stroke="#DCE8F4" stroke-width="4"/><path d="M-14 -8l-20 -12M-16 2l-22 2M-13 11l-18 14M14 -8l20 -12M16 2l22 2M13 11l18 14" stroke="#DCE8F4" stroke-width="4" stroke-linecap="round"/><circle cx="-6" cy="-2" r="4" fill="#fff"/><circle cx="6" cy="-2" r="4" fill="#fff"/></g></g>
<g id="sitzkarten">{''.join(f'<g transform="translate({510+R.randint(-170,170)} {1330-(k//4)*26+R.randint(-8,8)}) rotate({R.randint(-28,28)})">{karte("sk%d"%k,"12,99",150,72,"",30)}</g>' for k in range(14))}</g>
{reihe(1620,1.3,-90,5,None,21)}</g>'''
# ---------- Foyer mit zwei Filmplakaten ----------
def plakat(x,t1,bild,id): return f'''<g id="{id}"><rect x="{x-14}" y="706" width="368" height="588" rx="8" fill="#8CA0B8"/><rect x="{x}" y="720" width="340" height="560" fill="#0B1119"/>{bild}<rect x="{x}" y="1176" width="340" height="104" fill="{PAP}"/><text x="{x+170}" y="1246" text-anchor="middle" class="ab" font-size="50" fill="{INK}">{t1}</text><path d="M{x+110} 690h120l-26 -34h-68Z" fill="#DCE8F4"/><path d="M{x+110} 692L{x-10} 1290H{x+350}L{x+230} 692Z" fill="{BLAU}" opacity=".08"/></g>'''
def stempel(id,x,y): return f'<g id="{id}"><g transform="translate({x} {y})"><rect x="-150" y="-66" width="300" height="132" rx="16" fill="#0E1116" fill-opacity=".82" stroke="{ROT}" stroke-width="13"/><text y="36" text-anchor="middle" class="ab" font-size="98" fill="{ROT}">NEIN</text></g></g>'
hacker=f'''<rect x="80" y="720" width="340" height="456" fill="#16304A"/><g fill="#8FD3FF" opacity=".28" class="in" font-size="30">{''.join(f'<text x="{92+k*42}" y="{762+j*44}">{R.choice("01")}</text>' for k in range(8) for j in range(10))}</g><path d="M108 1176 Q112 1010 196 980 Q150 800 250 776 Q350 800 304 980 Q388 1010 392 1176Z" fill="#33506E" stroke="{INK}" stroke-width="5"/><path d="M196 960 Q178 830 250 816 Q322 830 304 960 Q250 1000 196 960Z" fill="{INK}"/><path d="M216 892l28 12M284 892l-28 12" stroke="{BLAU}" stroke-width="11" stroke-linecap="round"/><path d="M160 1176L176 1064H324L340 1176Z" fill="#8CA0B8" stroke="{INK}" stroke-width="5"/><circle cx="250" cy="1120" r="14" fill="{INK}"/>'''
teurer=f'''<rect x="450" y="720" width="340" height="456" fill="#1D3E5E"/>{''.join(f'<path d="M620 1000L{620+700*math.cos(a):.0f} {1000+700*math.sin(a):.0f}L{620+700*math.cos(a+.14):.0f} {1000+700*math.sin(a+.14):.0f}Z" fill="#24507A" clip-path="url(#pl2)"/>' for a in [k*math.pi/10 for k in range(20)])}<path d="M482 1110L566 1010L622 1062L724 850" stroke="{PAP}" stroke-width="30" fill="none" stroke-linejoin="round"/><path d="M764 786L772 896L674 852Z" fill="{PAP}"/><circle cx="546" cy="850" r="58" fill="{BLAU}" stroke="{INK}" stroke-width="5"/><text x="546" y="880" text-anchor="middle" class="ab" font-size="84" fill="{INK}">€</text>'''
foyer=f'''<g id="foyer"><rect x="-500" y="-400" width="2100" height="2900" fill="#16202E"/>{''.join(f'<rect x="{x}" y="660" width="70" height="800" fill="#1B2838"/>' for x in range(-490,1600,140))}<rect x="-500" y="640" width="2100" height="22" fill="#3A5270"/><rect x="-500" y="1450" width="2100" height="1000" fill="#1B3A5E"/>{''.join(f'<path d="M{540+(a-540)*.9:.0f} 1470L{540+(a-540)*2:.0f} 2100" stroke="#244B77" stroke-width="16"/>' for a in range(-900,2100,150))}<rect x="-500" y="1436" width="2100" height="34" fill="#48607C"/>
{plakat(80,'Der Hacker',hacker,'p1')}{plakat(450,'Teurer',teurer,'p2')}<g id="bonF"></g>{stempel('st1',250,1010)}{stempel('st2',620,1010)}
{''.join(f'<path d="M{x} 1530V1790" stroke="#8CA0B8" stroke-width="20"/><circle cx="{x}" cy="1520" r="24" fill="#DCE8F4"/><ellipse cx="{x}" cy="1796" rx="70" ry="18" fill="#6F8BAC"/>' for x in (-90,300,690,1080))}{''.join(f'<path d="M{x} 1560Q{x+195} 1720 {x+390} 1560" stroke="#1E88D2" stroke-width="28" fill="none"/>' for x in (-90,300,690))}</g>'''
# ---------- Kasse ----------
kal=f'<g id="kal" transform="translate(0 84)"><rect x="110" y="846" width="220" height="226" rx="12" fill="#DAD6CA"/><rect x="110" y="838" width="220" height="226" rx="12" fill="{PAP}"/><rect x="110" y="838" width="220" height="62" rx="12" fill="#1E88D2"/><text x="220" y="884" text-anchor="middle" class="in" font-size="40" fill="#fff">Monat</text><text id="kalzahl" x="220" y="1024" text-anchor="middle" class="ab" font-size="118" fill="{INK}">2</text><path d="M160 824v28M280 824v28" stroke="#9DB4CC" stroke-width="10" stroke-linecap="round"/></g>'
pos=[]
for k in range(35):
    r=0;q=k
    while r<7 and q>=7-r: q-=7-r; r+=1
    if r>=7: r=7;q=0
    # Haufen: breite Reihen unten, schmale oben
    pos.append((int(170+(r*52)+q*118+R.randint(-16,16)),int(1830-r*72-R.randint(0,14)),R.randint(-20,20)))
pos=pos[:28]+[(int(200+k*105),int(1500-R.randint(0,60)),R.randint(-25,25)) for k in range(7)]
kasse=f'''<g id="kasse"><rect x="-500" y="-400" width="2100" height="2900" fill="#16202E"/><rect x="40" y="690" width="1000" height="760" rx="20" fill="#22405F"/><rect x="66" y="716" width="948" height="734" fill="#1A2F47"/><path d="M66 716h300L130 1450H66Z" fill="#CBEBFF" opacity=".06"/><path d="M520 716h110L400 1450H290Z" fill="#CBEBFF" opacity=".05"/>
{''.join(f'<circle class="lb" cx="{x}" cy="690" r="13" fill="#DCE8F4"/>' for x in range(60,1060,60))}{kal}<g id="bonK"></g>
<rect x="-500" y="1420" width="2100" height="60" rx="10" fill="#6F8BAC"/><rect x="-500" y="1474" width="2100" height="900" fill="#2C4561"/>{''.join(f'<rect x="{x}" y="1520" width="220" height="460" rx="14" fill="#34506F"/>' for x in range(-180,1300,260))}
<g id="rolle"><ellipse cx="200" cy="1420" rx="100" ry="18" fill="#0E1116" opacity=".4"/><circle cx="200" cy="1334" r="88" fill="{PAP}" stroke="{INK}" stroke-width="6"/><circle cx="200" cy="1334" r="62" fill="none" stroke="#C9C4B4" stroke-width="5"/><circle cx="200" cy="1334" r="40" fill="none" stroke="#C9C4B4" stroke-width="5"/><circle cx="200" cy="1334" r="20" fill="#1E88D2" stroke="{INK}" stroke-width="5"/></g>
<g id="gross"><g id="gl"><clipPath id="cl"><path d="M-400 -200H-10L10 -110L-12 -60L12 0L-10 50L10 100L-6 200H-400Z"/></clipPath><g clip-path="url(#cl)">{karte('g1','12,99 €',430,200,'',68)}</g></g><g id="gr"><clipPath id="cr"><path d="M400 -200H-10L10 -110L-12 -60L12 0L-10 50L10 100L-6 200H400Z"/></clipPath><g clip-path="url(#cr)">{karte('g2','12,99 €',430,200,'',68)}</g></g></g>
<g id="haufen">{''.join(f'<g id="h{k}" class="hk">{karte("hk%d"%k,"12,99",210,100,"",42)}</g>' for k in range(35))}</g></g>'''
# ---------- Fünf Häuser ----------
def haus(k,x,b,h,dach,c):
    y=1480-h; f='#8FC9EC' if k==2 else '#31475F'
    d=f'<path d="M{x-18} {y+4}L{x+b/2} {y-dach}L{x+b+18} {y+4}Z" fill="#48607C"/>' if dach else f'<rect x="{x-12}" y="{y-16}" width="{b+24}" height="26" fill="#48607C"/>'
    s=f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{c}"/>{d}'
    if k!=2: s+=''.join(f'<rect class="fe{k}" x="{x+24+j*(b-48-52)}" y="{y+50+i*120}" width="52" height="66" rx="5" fill="#33475E"/>' for i in range((h-180)//120) for j in range(2))
    return s+f'<rect x="{x+b/2-26}" y="1390" width="52" height="92" rx="6" fill="#16202E"/>'
haeuser=''.join(haus(*a) for a in [(0,-10,190,430,110,'#26384E'),(1,196,170,540,0,'#2C4159'),(3,664,170,500,90,'#2C4159'),(4,850,200,420,0,'#26384E')])
haeuser+=f'''<rect x="380" y="930" width="270" height="550" fill="#35506D"/><path d="M356 936L515 800L674 936Z" fill="#5C7695"/><rect x="398" y="980" width="234" height="250" rx="8" fill="#DCE8F4"/><rect id="tvlicht" x="410" y="992" width="210" height="226" fill="#1D4D78"/><clipPath id="fens"><rect x="410" y="992" width="210" height="226"/></clipPath><g clip-path="url(#fens)"><path d="M410 1080L470 1040V1180L410 1218Z" fill="{BLAU}" opacity=".3"/><rect x="494" y="1120" width="130" height="80" rx="18" fill="#3F7FB0"/><g id="bonS"></g><rect x="484" y="1164" width="150" height="60" rx="16" fill="#5FA9D8"/><rect x="414" y="1064" width="16" height="92" rx="4" fill="#DCE8F4"/><path d="M406 1160h40v60h-40Z" fill="#33475E"/></g><rect x="488" y="1390" width="54" height="92" rx="6" fill="#16202E"/><path d="M452 1290h126" stroke="#48607C" stroke-width="12"/>'''
strasse=f'''<g id="strasse"><rect x="-500" y="-400" width="2100" height="2900" fill="url(#nacht)"/>{''.join(f'<circle cx="{R.randint(-100,1180)}" cy="{R.randint(20,760)}" r="{R.choice([3,3,4,5])}" fill="#DCE8F4" opacity=".55"/>' for _ in range(40))}<circle cx="930" cy="170" r="64" fill="#DCE8F4"/><circle cx="956" cy="152" r="56" fill="#101A28"/>
<ellipse id="glut" cx="515" cy="1110" rx="330" ry="300" fill="url(#schein)"/>{haeuser}
<rect x="-500" y="1476" width="2100" height="1000" fill="#1C2838"/><rect x="-500" y="1476" width="2100" height="26" fill="#48607C"/>{''.join(f'<rect x="{x}" y="1700" width="130" height="18" rx="9" fill="#48607C"/>' for x in range(-470,1500,230))}
{''.join(f'<g id="nr{k}"><circle cx="{x}" cy="1590" r="42" fill="{ROT if k==2 else "#33506E"}"/><text x="{x}" y="1608" text-anchor="middle" class="ab" font-size="50" fill="{INK if k==2 else PAP}">{k+1}</text></g>' for k,x in enumerate((85,281,515,749,950)))}</g>'''
# ---------- Vorführraum ----------
def spule(id,x,y,r): return f'<g transform="translate({x} {y})"><g id="{id}"><circle r="{r}" fill="#6F8BAC" stroke="{INK}" stroke-width="6"/>'+''.join(f'<circle cx="{r*.56*math.cos(a):.0f}" cy="{r*.56*math.sin(a):.0f}" r="{r*.23:.0f}" fill="#16202E"/>' for a in [k*math.tau/5 for k in range(5)])+f'<circle r="{r*.14:.0f}" fill="#DCE8F4"/></g></g>'
streifen=''.join(f'<g transform="translate({k*250} 0)"><rect x="0" y="0" width="251" height="210" fill="#0B0F15"/>'+''.join(f'<rect x="{12+j*42}" y="{yy}" width="22" height="18" rx="4" fill="#8CA0B8"/>' for j in range(6) for yy in (10,182))+f'<rect x="12" y="40" width="226" height="130" rx="8" fill="#8FD3FF"/><text x="125" y="94" text-anchor="middle" class="ab" font-size="46" fill="{INK}">+1</text><text x="125" y="146" text-anchor="middle" class="ab" font-size="44" fill="{INK}">Monat</text></g>' for k in range(22))
vorf=f'''<g id="vorf"><rect x="-500" y="-400" width="2100" height="2900" fill="#131C29"/>{''.join(f'<rect x="{x}" y="660" width="226" height="116" rx="4" fill="#182333"/>' for x in range(-490,1500,240))}{''.join(f'<rect x="{x}" y="{y}" width="226" height="116" rx="4" fill="#182333"/>' for y,o in ((790,120),(920,0),(1050,120),(1180,0),(1310,120)) for x in range(-490+o,1500,240))}
<rect x="-500" y="1440" width="2100" height="1000" fill="#26384E"/><path d="M300 950L-500 700V1260L300 1010Z" fill="url(#lichtl)" id="lkegel"/>
<path d="M460 1130L380 1460M560 1130L640 1460M510 1130V1460" stroke="#48607C" stroke-width="24" stroke-linecap="round"/>{spule('sp1',400,812,92)}{spule('sp2',610,812,92)}<rect x="360" y="900" width="320" height="236" rx="24" fill="#48607C" stroke="{INK}" stroke-width="6"/><rect x="296" y="940" width="76" height="84" rx="10" fill="#8CA0B8" stroke="{INK}" stroke-width="6"/><circle cx="520" cy="1018" r="52" fill="#1E88D2" stroke="{INK}" stroke-width="6"/><circle cx="520" cy="1018" r="20" fill="#CBEBFF"/><path d="M600 944h50M600 976h50M600 1008h50" stroke="#8CA0B8" stroke-width="10" stroke-linecap="round"/>
<g id="bonV"></g><g id="streifen" >{streifen}</g>
<g id="stumm"><path d="M150 1530H470Q504 1530 504 1564V1690Q504 1724 470 1724H250L176 1790L190 1724H150Q116 1724 116 1690V1564Q116 1530 150 1530Z" fill="{PAP}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><circle class="pkt" cx="230" cy="1628" r="20" fill="{INK}"/><circle class="pkt" cx="310" cy="1628" r="20" fill="{INK}"/><circle class="pkt" cx="390" cy="1628" r="20" fill="{INK}"/></g></g>'''
# ---------- Ausgang ----------
ausg=f'''<g id="ausg"><rect x="-500" y="-400" width="2100" height="2900" fill="#16202E"/>{falten(-500,660,2100,820,24,'#16233A','#1B2C47')}<rect x="-500" y="1470" width="2100" height="1000" fill="#22344A"/><rect x="-500" y="1456" width="2100" height="22" fill="#48607C"/>
<rect x="250" y="700" width="420" height="112" rx="14" fill="#1E88D2"/><text x="460" y="778" text-anchor="middle" class="ab" font-size="66" fill="#fff">AUSGANG</text><ellipse cx="460" cy="756" rx="420" ry="150" fill="url(#schein)" opacity=".6"/>
<rect x="266" y="836" width="388" height="634" fill="#8CA0B8"/><rect x="290" y="860" width="340" height="610" fill="url(#licht)"/><path id="tkegel" d="M290 1470H630L960 2300H-60Z" fill="url(#kegel)"/>
<g id="tuerl"><rect x="290" y="860" width="170" height="610" fill="#3F5D7E"/><rect x="314" y="890" width="122" height="220" rx="6" fill="#CBEBFF" opacity=".35"/><rect x="424" y="1150" width="22" height="90" rx="8" fill="#DCE8F4"/></g><g id="tuerr"><rect x="460" y="860" width="170" height="610" fill="#3F5D7E"/><rect x="484" y="890" width="122" height="220" rx="6" fill="#CBEBFF" opacity=".35"/><rect x="474" y="1150" width="22" height="90" rx="8" fill="#DCE8F4"/></g>
<g id="bonA"></g><g id="brief"><g transform="rotate(-6)"><rect x="-170" y="-250" width="360" height="330" rx="8" fill="{PAP}" stroke="{INK}" stroke-width="6"/><text x="10" y="-180" text-anchor="middle" class="ab" font-size="52" fill="{INK}">Kündigung</text><path d="M-130 -130H150M-130 -90H150M-130 -50H60" stroke="#9DB4CC" stroke-width="12"/></g><g transform="translate(-190 110) scale(-1 1)"><g transform="translate(0 0)">{hand}</g></g></g></g>'''
# ---------- Leuchtreklame ----------
def zeile(b,y,tx): return f'<rect x="130" y="{y}" width="630" height="146" rx="8" fill="#22405F"/><g id="zeile{b}"><rect x="130" y="{y}" width="630" height="146" rx="8" fill="{PAP}"/><path d="M130 {y+73}H760" stroke="#D5D0C2" stroke-width="4"/><rect x="130" y="{y}" width="150" height="146" rx="8" fill="{BLAU}"/><text x="205" y="{y+108}" text-anchor="middle" class="ab" font-size="100" fill="{INK}">{b}</text><text x="330" y="{y+104}" class="ab" font-size="90" fill="{INK}">{tx}</text></g>'
lb=[(x,706) for x in range(106,800,45)]+[(788,y) for y in range(751,1240,45)]+[(x,1246) for x in range(781,100,-45)]+[(102,y) for y in range(1201,720,-45)]
rekl=f'''<g id="rekl"><rect x="-500" y="-400" width="2100" height="2900" fill="#172231"/>{''.join(f'<rect x="{R.randint(-300,1300)}" y="{R.randint(560,1750)}" width="64" height="22" rx="4" fill="#1E2C3F"/>' for _ in range(90))}<rect x="-500" y="1750" width="2100" height="700" fill="#2C3848"/><rect x="-500" y="1742" width="2100" height="22" fill="#48607C"/>
<rect x="196" y="1560" width="440" height="190" fill="url(#licht)" opacity=".75"/><path d="M416 1560V1750" stroke="#172231" stroke-width="16"/><rect x="176" y="1540" width="480" height="26" fill="#48607C"/>
<path d="M850 720L820 1770M1040 720L1070 1770" stroke="#8CA0B8" stroke-width="20" stroke-linecap="round"/>{''.join(f'<path d="M{850-30*(y-720)/1050:.0f} {y}H{1040+30*(y-720)/1050:.0f}" stroke="#6F8BAC" stroke-width="16"/>' for y in range(800,1760,120))}
<rect x="78" y="682" width="734" height="588" rx="26" fill="#1E88D2"/><rect x="118" y="722" width="654" height="508" rx="12" fill="#0B1119"/>{''.join(f'<circle class="bi" cx="{x}" cy="{y}" r="11" fill="#DCE8F4"/>' for x,y in lb)}
<g id="antw">{zeile('A',740,'360 €')}{zeile('B',903,'180 €')}{zeile('C',1066,'120 €')}</g>
<g id="drei">{''.join(f'<g transform="translate({x} 905) rotate({a})">{karte("dk%d"%k,"5 €",196,120,"dk",54)}</g>' for k,(x,a) in enumerate(((242,-7),(445,4),(648,-4))))}<g id="jahre"><rect x="215" y="1030" width="460" height="140" rx="14" fill="{BLAU}"/><text x="445" y="1130" text-anchor="middle" class="ab" font-size="88" fill="{INK}">2 Jahre</text></g></g>
<g id="abo"><g id="aknopf"><rect x="150" y="770" width="590" height="160" rx="80" fill="{BLAU}"/><text id="abotext" x="445" y="872" text-anchor="middle" class="ab" font-size="68" fill="{INK}">Abonnieren</text></g><g id="daumen"><path d="M-64 -14H-30V74H-64ZM-18 -14L16 -84Q46 -84 38 -44L32 -16H78Q98 -12 92 8L76 62Q72 74 58 74H-18Z" fill="{PAP}"/></g><g id="zeiger"><path d="M0 0L0 92L24 70L42 108L62 98L44 62L76 60Z" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>
<g id="bonR"></g><g id="blase"><path d="M150 1292H660Q692 1292 692 1324V1434Q692 1466 660 1466H270L206 1524L214 1466H150Q118 1466 118 1434V1324Q118 1292 150 1292Z" fill="{PAP}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><circle cx="196" cy="1379" r="44" fill="#1E88D2"/><circle cx="196" cy="1366" r="15" fill="{PAP}"/><path d="M168 1404Q196 1376 224 1404" fill="{PAP}"/><text x="262" y="1398" class="ab" font-size="56" fill="{INK}">Mein Tipp:</text><rect id="strich" x="612" y="1346" width="9" height="64" rx="3" fill="#1E88D2"/></g></g>'''
wisch=f'<g id="wisch"><rect x="-10" y="0" width="1100" height="3000" fill="#05080D"/>'+''.join(f'<rect x="{x}" y="{k*100+24}" width="56" height="52" rx="10" fill="#8CA0B8"/>' for x in (22,1002) for k in range(30))+''.join(f'<rect x="110" y="{k*500+20}" width="860" height="460" rx="14" fill="#1A2F47"/>' for k in range(6))+'</g>'
defs=f'''<defs><linearGradient id="lein" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1B2E46"/><stop offset="1" stop-color="#15243A"/></linearGradient><linearGradient id="nacht" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0B1119"/><stop offset=".6" stop-color="#1A2A40"/><stop offset="1" stop-color="#1A2A40"/></linearGradient>
<linearGradient id="lichtb" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{BLAU}" stop-opacity=".26"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></linearGradient><linearGradient id="lichtl" x1="1" x2="0" y1="0" y2="0"><stop offset="0" stop-color="#CBEBFF" stop-opacity=".7"/><stop offset="1" stop-color="#CBEBFF" stop-opacity=".05"/></linearGradient>
<radialGradient id="spotg"><stop offset="0" stop-color="#CBEBFF" stop-opacity=".42"/><stop offset="1" stop-color="#CBEBFF" stop-opacity="0"/></radialGradient><radialGradient id="schein"><stop offset=".2" stop-color="{BLAU}" stop-opacity=".5"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></radialGradient>
<linearGradient id="licht" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#D9F0FE"/><stop offset="1" stop-color="{BLAU}"/></linearGradient><linearGradient id="kegel" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{BLAU}" stop-opacity=".6"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></linearGradient>
<linearGradient id="kopfg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity=".3"/><stop offset=".85" stop-color="{INK}" stop-opacity=".62"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient><clipPath id="pl2"><rect x="450" y="720" width="340" height="456"/></clipPath></defs>'''
bild=f'''<div class="clip szene" id="buehne" data-start="0" data-duration="{D}" data-track-index="1"><svg viewBox="0 0 1080 1920">{defs}
{saal}{foyer}{kasse}{strasse}{vorf}{ausg}{rekl}<rect id="kopfv" width="1080" height="700" fill="url(#kopfg)"/><g id="hh"><g transform="scale(-1 1)">{hand}</g></g><g id="gratis"><g id="gvorn">{karte('gk','GRATIS',430,200,'',66)}</g><g id="ghint">{karte('gk2','455 €',430,200,'',76).replace('font-size="76" fill="'+INK,'font-size="76" fill="#C81E1E').replace('#1E88D2',ROT)}</g></g><g id="popc">{popcorn(1.25)}</g>{wisch}</svg></div>'''
CSS=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{INK};font-family:"Inter"}}
.szene{{position:absolute;inset:0;overflow:hidden;z-index:1}} .szene svg{{display:block;width:1080px;height:1920px}}
.ab{{font-family:"Archivo Black";font-weight:400}} .in{{font-family:"Inter";font-weight:700}}'''
T={'V':V,'D':D,'w':{i:[[w(i,n),we(i,n)] for n in range(len(Z[f'{i:02d}']['woerter']))] for i in V},'cap':[c[0] for c in caps],'pos':pos}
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
#n9 span{{font-size:30px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{bild}
<div id="hud" class="clip" data-start="0" data-duration="{D}" data-track-index="10"><div id="hudlabel">Gratis-Probemonat (Beispiel)</div><div id="hudwert">454,65 €</div></div>
{C}{A}</div>
<script>
{js}
</script></body></html>''')
print('Dauer',D,V)
# ---------- Vorschaubild (eigenes Standbild-Projekt in /tmp) ----------
os.makedirs('/tmp/thumb3/assets',exist_ok=True)
for f in ('hyperframes.json','package.json','meta.json'): shutil.copy('../'+f,'/tmp/thumb3/'+f)
shutil.copy('../assets/gsap.min.js','/tmp/thumb3/assets/')
open('/tmp/thumb3/index.html','w').write(f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920"><div id="b" class="clip szene" data-start="0" data-duration="1" data-track-index="0"><svg viewBox="0 0 1080 1920">{defs}
<rect width="1080" height="1920" fill="#111926"/>{falten(0,0,1080,1920,12,'#16304D','#1B3A5E')}<ellipse cx="560" cy="1150" rx="760" ry="760" fill="url(#spotg)"/>
<g id="bt"></g><g transform="translate(350 1560) rotate(-9)">{karte('tk','GRATIS',640,300,'',90)}</g>
<text x="540" y="300" text-anchor="middle" class="ab" font-size="150" fill="{PAP}" letter-spacing="-3">GRATIS?</text><text x="540" y="530" text-anchor="middle" class="ab" font-size="232" fill="{ROT}" letter-spacing="-8">455 €</text>
</svg></div></div><script>{bonjs}
const B=macheBon("bt");B.zeichne(Object.assign({{}},NEUTRAL,M.triumph,{{x:620,y:2250,w:620,L:1420,ax1:-20,ay1:170,ax2:40,ay2:90,tilt:-3}}),0.5);
window.__timelines={{main:gsap.timeline({{paused:true}})}};window.__timelines.main.to("#bt",{{opacity:1,duration:1}},0);</script></body></html>''')

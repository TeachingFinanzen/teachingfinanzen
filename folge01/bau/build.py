"""Baut index.html aus zeiten.json (echte Sprachzeiten) und den Szenen unten."""
import json, math, random
Z=json.load(open('zeiten.json'))
GAP={1:.2,2:.42,3:.32,4:.32,5:.32,6:.8,7:.35,8:.4,9:.75}
V={};t=.12
for i in range(1,11):
    V[i]=round(t,3); t+=Z[f'{i:02d}']['dauer']+GAP.get(i,0)
def w(i,n): return round(V[i]+Z[f'{i:02d}']['woerter'][n][0],3)
def we(i,n): return round(V[i]+Z[f'{i:02d}']['woerter'][n][1],3)
D=round(math.ceil((w(10,17)+3.1)*30)/30,3)
CAP={1:[(11,'fünf Jahre<br>unterm <b>Bett</b>')],
2:[(3,'Niemand war dran.'),(2,'Aber es'),(4,'fehlen fast <i>1.800 €</i>')],
3:[(3,'Der erste<br>Verdächtige:'),(2,'ein <b>Einbrecher.</b>'),(2,'Nein, denn'),(3,'auf dem Karton'),(3,'liegt dicker <b>Staub.</b>')],
4:[(3,'Der zweite<br>Verdächtige:'),(3,'<b>Das bist du.</b>'),(2,'Auch nicht.'),(4,'Du hattest<br>den Karton'),(3,'schon lange<br><b>vergessen.</b>')],
5:[(6,'Also <b>zählst</b> du nach.'),(5,'Jeder Schein<br>ist <b>noch da.</b>')],
6:[(4,'Dann gehst du <b>einkaufen.</b>'),(4,'Und dort wartet'),(2,'der <b>Kassenbon.</b>')],
7:[(5,'Dein <b>Einkauf</b>'),(4,'kostet fünf<br>Jahre später'),(2,'im <b>Schnitt</b>'),(3,'fast <i>122 €.</i>')],
8:[(4,'Für dein <b>Geld</b>'),(3,'bekommst du also'),(4,'nur noch so viel'),(4,'wie früher für <b>8.200 €.</b>')],
9:[(4,'Im Haus war nie'),(2,'ein Dieb.'),(3,'Der Täter heißt'),(1,'<i class="gross">INFLATION</i>')],
10:[(3,'Und was passiert'),(5,'auf einem <b>Konto</b><br>ohne Zinsen?'),(3,'Fehlt dir dort'),(2,'<b>A:</b> weniger?'),(3,'<b>B:</b> genauso viel?'),(3,'<b>C:</b> mehr?')]}
# Alte Animationsanker (Wortnummern der 2. Fassung) auf die neuen Wörter
MAP={1:[0,1,2,3,4,5,6,7,9],2:[0,1,2,3,4,5,6,7],3:[0,2,3,4,5,7,8,9,10,12],4:[0,2,3,5,6,7,8,9,10,14],5:[0,1,2,3,4,6,7,8,10],6:list(range(10)),7:[0,1,2,2,3,4,4,4,5,8,11,12],8:[1,2,4,7,8,9,10,11,12,14],9:[0,1,2,3,4,5,5,6,8,9],10:[0,3,4,5,6,7,11,12,12,13,14,15,17,18]}
caps=[]
for i,l in CAP.items():
    n=0
    for c,h in l: caps.append([w(i,n),h]); n+=c
    assert n==len(Z[f'{i:02d}']['woerter']),i
caps[0][0]=0
caps.append([round(we(10,18)+.35,3),'Und du?<br><b>A, B</b> oder <b>C?</b>'])
C=''
for k,(s,h) in enumerate(caps):
    e=caps[k+1][0] if k+1<len(caps) else D
    C+=f'<div class="clip cap" id="cap{k}" data-start="{s}" data-duration="{round(e-s,3)}" data-track-index="20" data-track-kind="captions"><div class="capin" id="capin{k}">{h}</div></div>\n'
A=''.join(f'<audio id="stimme{i:02d}" src="assets/satz{i:02d}.wav" data-start="{V[i]}" data-duration="{Z[f"{i:02d}"]["dauer"]-.01:.3f}" data-track-index="30" data-volume="1"></audio>\n' for i in V)
A+=f'<audio id="geraeusche" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="31" data-volume="1"></audio>\n'

INK='#0E1116';BLAU='#8FD3FF';ROT='#FF4D4D';PAP='#F4F1E8'
def bill(x,y,s=1,extra='',cls='',col=BLAU):
    return f'<g transform="translate({x} {y}) scale({s}) {extra}"><g class="{cls}"><rect x="-130" y="-65" width="260" height="130" rx="9" fill="{col}"/><rect x="-118" y="-53" width="236" height="106" rx="5" fill="none" stroke="{INK}" stroke-opacity=".35" stroke-width="4"/><circle r="36" cx="58" fill="{INK}" fill-opacity=".16"/><path d="M34 0h48M58 -24v48" stroke="{INK}" stroke-opacity=".3" stroke-width="5"/><text x="-104" y="20" class="ab" font-size="54" fill="{INK}">100</text></g></g>'
def bund(x,y,col=BLAU,c2='#6DB9EA'):
    return f'<g transform="translate({x} {y})">'+''.join(f'<rect x="-66" y="{22-15*k}" width="132" height="13" rx="4" fill="{col if k%2 else c2}"/>' for k in range(6))+f'<rect x="-16" y="-53" width="32" height="88" fill="{INK}"/></g>'
def zig(x0,x1,y,h,n):
    st=(x1-x0)/n
    return ' '.join(f'L{x0+st*(k+.5):.1f} {y+h} L{x0+st*(k+1):.1f} {y}' for k in range(n))
def bon(p):
    L=''
    for k in range(16):
        y=-282+k*46; a=[96,70,112,84][k%4]; b=[38,46,34,42][k%4]
        L+=f'<rect x="-84" y="{y}" width="{a}" height="11" rx="3" fill="{INK}" opacity=".72"/><rect x="{84-b}" y="{y}" width="{b}" height="11" rx="3" fill="{INK}" opacity=".72"/>'
    top='M-112 700 L-112 -440 '+zig(-112,112,-440,-14,10)+' L112 700Z'
    hem='M-112 -114 L112 -114 L112 -108 '+' '.join(f'L{112-22.4*(k+.5):.1f} -84 L{112-22.4*(k+1):.1f} -108' for k in range(10))+'Z'
    return f'''<g id="{p}"><g id="{p}bein" stroke="{PAP}" stroke-width="9" stroke-linecap="round" fill="none"><path d="M-42 -100 L-46 -6 h-26"/><path d="M42 -100 L46 -6 h26"/></g>
<g id="{p}rumpf"><g id="{p}armh" fill="none" stroke-linecap="round"><path d="M106 -262 C160 -240 168 -190 140 -150" stroke="{INK}" stroke-width="19"/><path d="M106 -262 C160 -240 168 -190 140 -150" stroke="{PAP}" stroke-width="10"/></g>
<g clip-path="url(#bonclip)"><g id="{p}papier"><path d="{top}" fill="{PAP}"/><path d="M84 -440 h28 V700 h-28Z" fill="{INK}" opacity=".07"/>
<g id="{p}augen"><ellipse cx="-36" cy="-372" rx="11" ry="17" fill="{INK}"/><ellipse cx="36" cy="-372" rx="11" ry="17" fill="{INK}"/></g>
<path d="M-54 -404 q18 -12 36 -3 M18 -407 q18 -9 36 3" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-15 -330 q15 11 30 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>{L}</g></g>
<path d="{hem}" fill="{PAP}"/><g id="{p}armv" fill="none" stroke-linecap="round"><path d="M-106 -262 C-162 -238 -168 -190 -138 -150" stroke="{INK}" stroke-width="19"/><path d="M-106 -262 C-162 -238 -168 -190 -138 -150" stroke="{PAP}" stroke-width="10"/></g></g></g>'''
def web(id,x,y,s,flip=1):
    d=''
    for a in (0,22,45,68,90):
        r=math.radians(a); d+=f'M0 0 L{150*math.cos(r):.0f} {150*math.sin(r):.0f} '
    for R in (50,95,135):
        P=[(R*math.cos(math.radians(a)),R*math.sin(math.radians(a))) for a in (0,22,45,68,90)]
        d+=f'M{P[0][0]:.0f} {P[0][1]:.0f} '+' '.join(f'Q{(P[k][0]+P[k+1][0])*.45:.0f} {(P[k][1]+P[k+1][1])*.45:.0f} {P[k+1][0]:.0f} {P[k+1][1]:.0f}' for k in range(4))
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path id="{id}" d="{d}" stroke="#A9B6C6" stroke-width="3" fill="none"/></g>'
def karton(p,offen=True):
    b=''.join(bill(x,y,.72,f'rotate({r})',f'{p}schein') for x,y,r in [(-95,-262,-74),(-28,-285,-94),(45,-275,-84),(112,-255,-104)])
    regen=''.join(f'<g id="regen{k}">{bill(x,0,.72,f"rotate({r})")}</g>' for k,(x,r) in enumerate([(30,-16),(-70,14),(60,-10),(-30,18)])) if p=='a' else ''
    return f'''<g id="{p}karton"><ellipse cx="0" cy="2" rx="235" ry="14" fill="#000" opacity=".45"/>
<g id="{p}klappen"><path d="M-200 -200 L-165 -245 H165 L200 -200Z" fill="#3B3428"/><path d="M-200 -200 L-292 -238 L-258 -286 L-165 -245Z" fill="#A08F70"/></g>
<g id="{p}scheine">{b}{regen}</g>
<g id="{p}klappe2"><path d="M200 -200 L292 -238 L258 -286 L165 -245Z" fill="#A08F70"/></g>
<rect x="-200" y="-200" width="400" height="200" fill="#C4B08B"/><rect x="-200" y="-200" width="400" height="22" fill="#000" opacity=".12"/><rect x="-30" y="-200" width="60" height="84" fill="#DDCDAE"/><path d="M110 -62v-36m-16 14 16-16 16 16M156 -62v-36m-16 14 16-16 16 16" stroke="#7d6d50" stroke-width="6" fill="none"/>
<g id="{p}deckel"><rect x="-214" y="-252" width="428" height="62" rx="5" fill="#D5C29D"/><rect x="-214" y="-202" width="428" height="12" fill="#000" opacity=".14"/><rect x="-30" y="-252" width="60" height="62" fill="#E8DABB"/></g>
<g id="{p}staub"><path d="M-212 -250 Q-190 -270 -160 -260 Q-130 -278 -95 -262 Q-60 -276 -30 -261 Q10 -280 50 -262 Q85 -275 120 -261 Q160 -276 185 -262 Q206 -264 212 -250Z" fill="#8894A3"/></g></g>'''
def zimmer(p):
    dielen=''.join(f'<path d="M{x} 1420 L{540+(x-540)*2.1:.0f} 1920" stroke="#0E1116" stroke-width="5"/>' for x in range(-300,1400,130))
    falten=''.join(f'<path d="M{x} 1000 v{h}" stroke="#4C5B70" stroke-width="6" stroke-linecap="round"/>' for x,h in [(300,60),(430,80),(585,55),(720,84),(880,62),(1010,76)])
    return f'''<rect x="-500" y="400" width="2100" height="1020" fill="#1A212B"/>
<g fill="#1F2732">{''.join(f'<rect x="{x}" y="400" width="60" height="1020"/>' for x in range(-440,1500,120))}</g>
<rect x="-500" y="1392" width="2100" height="28" fill="#2B3543"/>
<rect x="-500" y="1420" width="2100" height="1100" fill="#28313E"/>{dielen}<path d="M-500 1570H1600M-500 1760H1600" stroke="#0E1116" stroke-width="4" opacity=".6"/>
<rect x="150" y="1050" width="1500" height="370" fill="#0B0E13"/>
<ellipse id="{p}schimmer" cx="450" cy="1440" rx="420" ry="70" fill="url(#gblau)"/>
<rect x="150" y="985" width="1500" height="72" fill="#3D4A5C"/><rect x="150" y="1044" width="1500" height="13" fill="#2A3441"/>
<rect x="150" y="868" width="1500" height="124" rx="30" fill="#93A3B7"/>
<path d="M330 850 H1650 V1078 Q1590 1100 1530 1078 T1410 1078 T1290 1078 T1170 1078 T1050 1078 T930 1078 T810 1078 T690 1078 T570 1078 T450 1078 T330 1078Z" fill="#64758C"/><rect x="330" y="850" width="1320" height="46" rx="14" fill="#7F90A7"/>{falten}
<rect x="172" y="796" width="220" height="88" rx="38" fill="#D3DBE5"/><path d="M200 850 q80 22 160 0" stroke="#A3B0C0" stroke-width="5" fill="none"/>
<rect x="96" y="716" width="62" height="712" rx="16" fill="#4C5B70"/><rect x="96" y="716" width="18" height="712" rx="9" fill="#5E6F87"/>'''
def pantoffel(x): return f'<g transform="translate({x} 1640)"><ellipse cx="0" cy="26" rx="104" ry="14" fill="#000" opacity=".35"/><path d="M-96 20 Q-100 -14 -50 -16 L30 -40 Q92 -40 98 4 Q98 22 70 22Z" fill="#64758C"/><path d="M6 -32 Q-22 -4 -4 21 H70 Q98 22 98 4 Q92 -40 30 -40Z" fill="#93A3B7"/></g>'
def stempel(id,y,r): return f'<g id="{id}"><g transform="rotate({r} 450 {y})"><rect x="128" y="{y-78}" width="644" height="156" rx="16" fill="{PAP}"/><rect x="142" y="{y-64}" width="616" height="128" rx="9" fill="none" stroke="{INK}" stroke-width="7"/><text x="450" y="{y+29}" text-anchor="middle" class="ab" font-size="80" fill="{INK}">UNSCHULDIG</text></g></g>'
def hand(id,x,flip):
    f=''.join(f'<rect x="{fx}" y="{-150-l}" width="40" height="{l+70}" rx="20" fill="#C9D3DF" stroke="{INK}" stroke-width="5" transform="rotate({r} {fx+20} -100)"/>' for fx,l,r in [(-88,112,-9),(-42,146,-3),(4,136,3),(50,98,10)])
    return f'''<g id="{id}"><g transform="translate({x} 1330) scale({1.25*flip} 1.25)"><path d="M-62 40 L-84 760 H84 L62 40Z" fill="#4C5B70"/><path d="M-46 130 L-60 760M0 130V760M46 130L60 760" stroke="#64758C" stroke-width="12"/>
<rect x="-112" y="-86" width="44" height="118" rx="22" fill="#C9D3DF" stroke="{INK}" stroke-width="5" transform="translate(176 40) rotate(38 -90 -20)"/>{f}<path d="M-88 -110 Q-94 40 -52 66 H52 Q96 40 90 -110 Q0 -132 -88 -110Z" fill="#C9D3DF"/><path d="M-56 -30 Q-10 -62 46 -46M-50 10 Q0 -20 30 34" stroke="#8D9BAC" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="-78" y="52" width="156" height="66" rx="16" fill="#7F90A7"/></g></g>'''
einbrecher=f'''<g id="dieb"><g transform="translate(850 1800)" ><g stroke="#4A586B" stroke-width="7" fill="#07090D" stroke-linejoin="round">
<path d="M60 -720 Q230 -760 262 -600 Q290 -440 170 -400 Q60 -400 40 -520Z"/><path d="M120 -735 l28 -44 l26 38"/>
<path d="M-130 -640 Q0 -720 130 -640 L150 -330 L120 0 H30 L0 -280 L-30 0 H-120 L-140 -330Z"/>
<path d="M-122 0 Q-190 -8 -190 26 H-28 V-6ZM28 0 Q-34 -8 -34 26 H122 V-6Z"/><path d="M-92 -770 Q-96 -900 0 -904 Q96 -900 92 -770 Q88 -664 0 -662 Q-88 -664 -92 -770Z"/><path d="M-104 -800 Q-104 -930 0 -934 Q104 -930 104 -800Z"/></g>
<rect x="-86" y="-778" width="172" height="52" rx="24" fill="#4A586B"/><g id="diebaugen"><ellipse cx="-44" cy="-752" rx="17" ry="19" fill="{PAP}"/><ellipse cx="22" cy="-752" rx="17" ry="19" fill="{PAP}"/><circle cx="-51" cy="-748" r="8" fill="{INK}"/><circle cx="15" cy="-748" r="8" fill="{INK}"/></g></g>
<g id="lampe"><path d="M585 1290 L40 1270 L150 1600 L585 1326Z" fill="url(#strahl)"/><path d="M770 1215 L700 1330 L655 1322" stroke="#4A586B" stroke-width="66" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M770 1215 L700 1330 L655 1322" stroke="#07090D" stroke-width="54" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M585 1276 h36 l14 12 h76 v40 h-76 l-14 12 h-36Z" fill="#8595A9"/><rect x="577" y="1274" width="12" height="68" rx="5" fill="{PAP}"/></g></g>'''
random.seed(4)
motten=''.join(f'<circle class="motte" cx="{random.randint(240,660)}" cy="{random.randint(1080,1160)}" r="{random.choice([4,5,7])}" fill="#A9B6C6"/>' for _ in range(16))
kal=''.join(f'<g class="kalblatt" id="kal{j}"><rect x="640" y="700" width="230" height="136" rx="8" fill="{PAP}"/><rect x="640" y="700" width="230" height="30" rx="8" fill="#64758C"/><text data-layout-allow-overlap="true" x="755" y="812" text-anchor="middle" class="ab" font-size="76" fill="{INK}">{j}</text></g>' for j in range(2025,2019,-1))
S1=f'''<div class="clip szene" id="s1" data-start="0" data-duration="{V[5]+.12:.3f}" data-track-index="1" style="z-index:1"><svg viewBox="0 0 1080 1920"><g id="cam1">{zimmer('a')}
<g id="kalender" transform="translate(-105 26)">{kal}</g>{pantoffel(740)}{pantoffel(930)}
{web('netz0',158,1057,1.1)}
<g transform="translate(450 1420) scale(1.12)">{karton('a')}<g id="geist">{bill(-90,-300,.8,'rotate(-14)','geist',ROT)}{bill(80,-330,.8,'rotate(12)','geist',ROT)}</g></g>
{web('netz1',240,1150,.95)}{web('netz2',664,1150,.8,-1)}{motten}</g>
<rect id="dunkel1" width="1080" height="1920" fill="#05070A"/>
{einbrecher}{hand('handl',215,1)}{hand('handr',865,-1)}{stempel('st1',930,-7)}{stempel('st2',900,6)}</svg></div>'''
fan=''
for k in range(11):
    fan+=f'<g class="fb" id="fb{k}"><rect x="-122" y="-660" width="244" height="520" rx="14" fill="{BLAU}" stroke="{INK}" stroke-width="5"/><rect x="-102" y="-640" width="204" height="480" rx="8" fill="none" stroke="#4E9BC8" stroke-width="5"/><circle cx="0" cy="-400" r="66" fill="#4E9BC8" opacity=".5"/><text data-layout-allow-overlap="true" x="-94" y="-582" class="ab" font-size="50" fill="{INK}">100</text></g>'
stapel=''.join(f'<g class="stap" id="stap{k}">'+''.join(f'<rect x="{x}" y="{1560-18*j}" width="230" height="15" rx="4" fill="{"#8FD3FF" if j%2 else "#6DB9EA"}"/>' for j in range(n))+f'<rect x="{x+95}" y="{1560-18*(n-1)}" width="40" height="{18*n-3}" fill="{PAP}"/></g>' for k,(x,n) in enumerate([(30,9),(820,11)]))
S5=f'''<div class="clip szene" id="s5" data-start="{V[5]-.12:.3f}" data-duration="{V[6]-V[5]+.45:.3f}" data-track-index="2" style="z-index:2"><svg viewBox="0 0 1080 1920"><g id="cam5"><rect x="-20" width="1120" height="1920" fill="#141A22"/><circle cx="540" cy="1400" r="860" fill="#1A212B"/><circle cx="540" cy="1400" r="640" fill="#212A36"/>
<rect x="-20" y="1575" width="1120" height="345" fill="#3D4A5C"/><rect x="-20" y="1575" width="1120" height="22" fill="#5E6F87"/><path d="M0 1690H1080M0 1810H1080" stroke="#334050" stroke-width="5"/>{stapel}
<g transform="translate(540 1480)">{fan}</g>
<g id="faust"><path d="M455 1540 L420 1920 H660 L625 1540Z" fill="#4C5B70"/><path d="M500 1600 L480 1920M580 1600L600 1920" stroke="#64758C" stroke-width="14"/><rect x="438" y="1534" width="204" height="70" rx="18" fill="#7F90A7"/><rect x="430" y="1390" width="220" height="160" rx="54" fill="#C9D3DF"/>{''.join(f'<rect x="{432+k*54}" y="1372" width="54" height="116" rx="26" fill="#C9D3DF" stroke="{INK}" stroke-width="5"/>' for k in range(4))}<rect x="404" y="1470" width="190" height="56" rx="28" fill="#C9D3DF" stroke="{INK}" stroke-width="5" transform="rotate(-8 500 1498)"/></g>
<g id="haken"><circle cx="540" cy="1100" r="150" fill="{INK}"/><circle cx="540" cy="1100" r="150" fill="none" stroke="{PAP}" stroke-width="12"/><path id="hakenp" d="M470 1104 L522 1156 L618 1046" stroke="{PAP}" stroke-width="32" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g></svg></div>'''
def milch(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-48 0V-150L-30 -190H30L48 -150V0Z" fill="#D3DBE5"/><path d="M-48 -150L-30 -190H30L48 -150Z" fill="#93A3B7"/><rect x="-48" y="-100" width="96" height="50" fill="#64758C"/><rect x="-24" y="-206" width="48" height="18" fill="#7F90A7"/></g>'
def brot(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-95 0 Q-112 -84 -58 -98 Q0 -122 58 -98 Q112 -84 95 0Z" fill="#C4B08B"/><path d="M-50 -88l16 34M-6 -100l16 36M38 -94l16 34" stroke="#8F7D5B" stroke-width="9" stroke-linecap="round"/></g>'
def apfel(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -84 Q-62 -106 -58 -44 Q-50 4 -18 0 Q0 -6 18 0 Q50 4 58 -44 Q62 -106 0 -84Z" fill="#7F90A7"/><path d="M0 -84 Q4 -110 18 -118" stroke="#C4B08B" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
def dose(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-44" y="-116" width="88" height="116" rx="8" fill="#93A3B7"/><rect x="-44" y="-86" width="88" height="54" fill="{PAP}"/><rect x="-26" y="-66" width="52" height="12" fill="{INK}" opacity=".6"/></g>'
regal=''
random.seed(9)
for y in (900,1130,1360):
    x=-20
    while x<1100:
        ww=random.choice([50,64,80]); hh=random.randint(80,160); regal+=f'<rect x="{x}" y="{y-hh}" width="{ww}" height="{hh}" rx="8" fill="{random.choice(["#242D39","#2A3441","#202833"])}"/>'; x+=ww+random.choice([10,14,30])
    regal+=f'<rect x="-20" y="{y}" width="1130" height="16" fill="#334050"/>'
S6=f'''<div class="clip szene" id="s6" data-start="{V[6]-.14:.3f}" data-duration="{V[7]-V[6]+.6:.3f}" data-track-index="3" style="z-index:3"><svg viewBox="0 0 1080 1920"><g id="cam6"><rect x="-20" width="1120" height="1920" fill="#171D26"/>{regal}
<g id="bonpos"><g transform="translate(370 1420)">{bon('b')}</g></g>
<rect x="-20" y="1420" width="1120" height="500" fill="#3D4A5C"/><rect x="-20" y="1420" width="1120" height="64" fill="#0B0E13"/><g id="band">{''.join(f'<rect x="{x}" y="1420" width="10" height="64" fill="#2B3543"/>' for x in range(-20,1500,70))}</g><rect x="-20" y="1484" width="1120" height="18" fill="#7F90A7"/><path d="M0 1600H1080" stroke="#334050" stroke-width="6"/><rect x="60" y="1660" width="420" height="200" rx="16" fill="#334050"/><rect x="560" y="1660" width="460" height="200" rx="16" fill="#334050"/>
<g id="ware">{milch(130,1420)}{brot(290,1420)}{apfel(430,1420)}{dose(540,1420)}</g>
<g id="kasse"><rect x="650" y="1200" width="390" height="222" rx="20" fill="#64758C"/><rect x="650" y="1360" width="390" height="62" rx="12" fill="#4C5B70"/><rect x="800" y="1378" width="90" height="14" rx="7" fill="#2B3543"/><rect x="690" y="1186" width="250" height="24" rx="8" fill="#2B3543"/>{''.join(f'<rect x="{690+46*(k%5)}" y="{1236+36*(k//5)}" width="34" height="24" rx="5" fill="#93A3B7"/>' for k in range(15))}<rect x="946" y="1070" width="16" height="140" fill="#4C5B70"/><rect x="880" y="1010" width="160" height="96" rx="12" fill="#2B3543"/><rect x="896" y="1026" width="128" height="64" rx="6" fill="{BLAU}"/><path d="M912 1048h60M912 1068h94" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>
</g></svg></div>'''
def korb(x,y): return f'<g transform="translate({x} {y})">{milch(-52,-40,.72)}{brot(34,-64,.62)}{apfel(6,-44,.6)}{dose(66,-40,.66)}<path d="M-112 -72 H112 L92 34 H-92Z" fill="#64758C"/><path d="M-70 -72l12 106M-24 -72l4 106M24 -72l-4 106M70 -72l-12 106M-106 -38H106M-98 0H98" stroke="{PAP}" stroke-width="5"/></g>'
barcode='';x=150
random.seed(2)
while x<770:
    b=random.choice([6,6,10,16]); barcode+=f'<rect x="{x}" y="0" width="{b}" height="150" fill="{INK}"/>'; x+=b+random.choice([7,10,14])
posten=''.join(f'<rect x="140" y="{y}" width="{a}" height="16" rx="4" fill="{INK}" opacity=".5"/><rect x="{940-b}" y="{y}" width="{b}" height="16" rx="4" fill="{INK}" opacity=".5"/>' for y,a,b in [(1560,300,110),(1600,380,90),(1640,250,120)])
P2=1500 # Versatz zweite Haelfte
reihe=''
for k in range(10):
    bx=232+(k%5)*154; by=P2+1385+(k//5)*118
    reihe+=f'<g class="rb" id="rb{k}">'+bund(bx,by)+'</g>'
    if k==8:
        reihe+=f'<g id="rot8" clip-path="url(#teil8)">'+bund(bx,by,ROT,'#E03A3A')+'</g>'
    if k==9: reihe+=f'<g id="rot9">'+bund(bx,by,ROT,'#E03A3A')+'</g>'
S7=f'''<div class="clip szene" id="s7" data-start="{V[7]-.2:.3f}" data-duration="{V[9]-V[7]+.5:.3f}" data-track-index="4" style="z-index:4"><svg viewBox="0 0 1080 1920"><rect id="grund7" x="-20" width="1120" height="1920" fill="#141A22"/><g id="papier7"><path d="M60 700 {zig(60,1020,700,-22,24)} L1020 4000 H60Z" fill="{PAP}"/><path d="M990 700H1020V4000H990Z" fill="{INK}" opacity=".06"/>
<path d="M130 1180H790" stroke="{INK}" stroke-width="8"/>
<g id="bar1"><rect x="160" y="860" width="250" height="320" fill="{BLAU}" stroke="{INK}" stroke-width="6"/></g><g id="bar2"><rect x="490" y="860" width="250" height="320" fill="{BLAU}" stroke="{INK}" stroke-width="6"/></g><g id="bar3"><rect x="490" y="790" width="250" height="70" fill="{ROT}" stroke="{INK}" stroke-width="6"/></g>
<text id="plus" x="615" y="841" text-anchor="middle" class="ab" font-size="44" fill="{INK}">+21,90</text>
<text id="v1" x="285" y="842" text-anchor="middle" class="ab" font-size="60" fill="{INK}">100 €</text><text id="v2" x="615" y="772" text-anchor="middle" class="ab" font-size="60" fill="{INK}">121,90 €</text>
<text id="j1" x="285" y="1236" text-anchor="middle" class="ab" font-size="48" fill="{INK}">2020</text><text id="j2" x="615" y="1236" text-anchor="middle" class="ab" font-size="48" fill="{INK}">2025</text>
<g id="korb1">{korb(285,1448)}</g><g id="korb2">{korb(615,1448)}</g>
<path d="M130 1510H950" stroke="{INK}" stroke-width="5" stroke-dasharray="18 14"/>{posten}<g transform="translate(0 1720)">{barcode}</g>
<g><path d="M130 {P2+620}H950" stroke="{INK}" stroke-width="5" stroke-dasharray="18 14"/>
<g id="z1"><text x="780" y="{P2+800}" text-anchor="end" class="ab" font-size="104" fill="{INK}">10.000 €</text></g>
<g id="z2"><text x="130" y="{P2+930}" class="ab" font-size="104" fill="{INK}">:</text><text x="780" y="{P2+930}" text-anchor="end" class="ab" font-size="104" fill="{INK}">1,219</text></g>
<path id="zstrich" d="M130 {P2+968}H780" stroke="{INK}" stroke-width="10"/>
<g id="z3"><rect x="118" y="{P2+992}" width="668" height="132" rx="10" fill="{BLAU}"/><text x="140" y="{P2+1096}" class="ab" font-size="104" fill="{INK}">=</text><text x="768" y="{P2+1096}" text-anchor="end" class="ab" font-size="104" fill="{INK}">8.203 €</text></g>
<text id="quelle" x="130" y="{P2+1196}" class="in" font-size="35" fill="{INK}">Quelle: Destatis, VPI 2020 bis 2025</text>
{reihe}<path d="M130 {P2+1620}H950" stroke="{INK}" stroke-width="5" stroke-dasharray="18 14"/><g transform="translate(0 {P2+1680})">{barcode}</g></g></g></svg></div>'''
karten=''
for k,(b,tx) in enumerate([('A','weniger'),('B','genauso viel'),('C','mehr')]):
    y=690+k*188
    karten+=f'<g id="karte{b}"><path d="M120 {y} H764 '+' '.join(f'L{780 if j%2==0 else 764} {y+168*(j+1)/12:.0f}' for j in range(12))+f' H120Z" fill="{PAP}"/><rect x="120" y="{y}" width="150" height="168" fill="{BLAU}"/><text x="195" y="{y+121}" text-anchor="middle" class="ab" font-size="104" fill="{INK}">{b}</text><text x="304" y="{y+105}" class="ab" font-size="60" fill="{INK}">{tx}</text></g>'
bank=f'''<g id="bank"><rect x="110" y="1218" width="680" height="34" fill="#93A3B7"/><rect x="140" y="1186" width="620" height="34" fill="#7F90A7"/><rect x="180" y="930" width="540" height="258" fill="#2B3543"/>{''.join(f'<rect x="{x}" y="930" width="62" height="258" fill="#93A3B7"/><rect x="{x+42}" y="930" width="20" height="258" fill="#7F90A7"/><rect x="{x-10}" y="930" width="82" height="20" fill="#AEBBCB"/><rect x="{x-10}" y="1168" width="82" height="20" fill="#AEBBCB"/>' for x in (190,342,496,648))}<rect x="418" y="1010" width="64" height="178" fill="#0B0E13"/><rect x="140" y="888" width="620" height="44" fill="#AEBBCB"/><path d="M130 890 L450 710 L770 890Z" fill="#93A3B7"/><path d="M200 876 L450 736 L700 876Z" fill="#64758C"/><circle cx="450" cy="826" r="40" fill="{BLAU}"/><circle cx="450" cy="826" r="28" fill="none" stroke="{INK}" stroke-width="5"/></g>
<g id="schild"><rect x="205" y="1100" width="490" height="130" rx="14" fill="{PAP}" stroke="{INK}" stroke-width="8"/><text x="450" y="1190" text-anchor="middle" class="ab" font-size="72" fill="{INK}">0 % Zinsen</text></g>'''
S9=f'''<div class="clip szene" id="s9" data-start="{V[9]-.3:.3f}" data-duration="{D-V[9]+.3:.3f}" data-track-index="5" style="z-index:3"><svg viewBox="0 0 1080 1920"><g id="cam9">{zimmer('c')}{pantoffel(740)}{pantoffel(930)}<g transform="translate(450 1420) scale(1.12)">{karton('c')}</g></g><rect id="dunkel9" width="1080" height="1920" fill="#05070A"/>
<g id="such"><circle cx="0" cy="0" r="230" fill="{PAP}" opacity=".2"/><circle cx="0" cy="0" r="180" fill="{PAP}" opacity=".1"/></g>
<g id="buehne"><rect x="-20" width="1120" height="1920" fill="#10141B"/><g id="kegel"><path d="M390 600 H510 L880 1640 H20Z" fill="url(#kegelg)"/><ellipse cx="450" cy="1640" rx="430" ry="76" fill="#3D4A5C"/></g></g>
<g id="bank0"><g fill="#1A212B">{''.join(f'<rect x="{x}" y="{y}" width="{b}" height="{1720-y}"/>' for x,y,b in [(-10,1390,120),(120,1270,110),(700,1240,120),(830,1120,130),(970,1300,130)])}</g><g fill="#2B3543">{''.join(f'<rect x="{x}" y="{y}" width="20" height="28"/>' for x in (850,890,930) for y in range(1150,1400,56))}</g><rect id="boden10" x="-20" y="1700" width="1120" height="240" fill="#28313E"/>{bank}</g>
<g id="bonpos9"><g transform="translate(450 1650) scale(1.32)">{bon('d')}</g></g>{karten}</svg></div>'''
T={'V':V,'D':D,'w':{i:[[w(i,n),we(i,n)] for n in MAP[i]] for i in V},'cap':[c[0] for c in caps]}
json.dump(T,open('takt.json','w'))
js=open('film.js').read().replace('/*TAKT*/',json.dumps(T,separators=(',',':')))
html=f'''<!doctype html>
<html lang="de" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{INK};font-family:"Inter"}}
.szene{{position:absolute;inset:0;overflow:hidden}} .szene svg{{display:block;width:1080px;height:1920px}}
.ab{{font-family:"Archivo Black";font-weight:400}} .in{{font-family:"Inter";font-weight:700}}
#kopf{{position:absolute;left:0;top:0;width:1080px;height:680px;z-index:10;background:linear-gradient(180deg,{INK} 0,{INK} 648px,rgba(14,17,22,0) 680px)}}
#hud{{position:absolute;left:120px;top:292px;width:768px;height:176px;z-index:12}}
#hudlabel{{position:absolute;left:4px;top:0;font:700 38px/44px "Inter";color:#B4C1D0;white-space:nowrap}}
#hudwert{{position:absolute;left:0;top:46px;font:400 120px/124px "Archivo Black";letter-spacing:-.02em;color:{BLAU};white-space:nowrap}}
#verd{{position:absolute;right:0;top:0;height:46px;font:700 34px/46px "Inter";color:{INK};background:{PAP};border-radius:8px;padding:0 14px;white-space:nowrap}}
.cap{{position:absolute;left:120px;top:474px;width:768px;height:172px;z-index:12}}
.capin{{font:400 82px/84px "Archivo Black";letter-spacing:-.015em;color:{PAP}}}
.capin b{{font-weight:400;color:{BLAU};white-space:nowrap}} .capin i{{font-style:normal;color:{ROT};white-space:nowrap}} .capin .gross{{font-size:122px;line-height:150px;letter-spacing:-.03em}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<svg width="0" height="0" style="position:absolute"><defs><clipPath id="bonclip"><rect x="-140" y="-1400" width="280" height="1288"/></clipPath><clipPath id="teil8"><rect x="{232+3*154-70+.2*140:.0f}" y="{P2+1400}" width="140" height="200"/></clipPath>
<radialGradient id="gblau"><stop offset="0" stop-color="{BLAU}" stop-opacity=".55"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></radialGradient>
<linearGradient id="strahl" x1="1" x2="0" y1="0" y2="0"><stop offset="0" stop-color="{PAP}" stop-opacity=".75"/><stop offset="1" stop-color="{PAP}" stop-opacity=".12"/></linearGradient>
<linearGradient id="kegelg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{PAP}" stop-opacity=".34"/><stop offset="1" stop-color="{PAP}" stop-opacity=".08"/></linearGradient></defs></svg>
{S1}
{S5}
{S6}
{S7}
{S9}
<div id="kopf"></div>
<div id="hud" class="clip" data-start="0" data-duration="{D}" data-track-index="10"><div id="hudlabel">Was passiert, wenn …</div><div id="hudwert">10.000 €</div><div id="verd">Verdächtiger 1 von 3</div></div>
{C}{A}</div>
<script>
{js}
</script></body></html>'''
open('../index.html','w').write(html)
print('Dauer',D,V)
# ---------- Thumbnail (eigenes Standbild-Projekt in /tmp) ----------
import os,shutil
os.makedirs('/tmp/thumb/assets',exist_ok=True)
for f in ('hyperframes.json','package.json','meta.json'): shutil.copy('../'+f,'/tmp/thumb/'+f)
shutil.copy('../assets/gsap.min.js','/tmp/thumb/assets/')
k=karton('t').split('<g id="tdeckel">')[0]+'</g>'
th=f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><script src="assets/gsap.min.js"></script><style>*{{margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK}}}.ab{{font-family:"Archivo Black";font-weight:400}}svg{{display:block}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920"><div id="b" class="clip" data-start="0" data-duration="1" data-track-index="0"><svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs><linearGradient id="oben" x1="0" x2="0" y1="0" y2="1"><stop offset=".62" stop-color="{INK}"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient><radialGradient id="gblau"><stop offset="0" stop-color="{BLAU}" stop-opacity=".9"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1920" fill="#1A212B"/><g transform="translate(0 190)">{zimmer('t')}<ellipse cx="540" cy="1190" rx="560" ry="330" fill="url(#gblau)" opacity=".45"/><g transform="translate(540 1440) scale(1.62)">{k}</g></g>
<rect width="1080" height="1000" fill="url(#oben)"/>
<text x="540" y="470" text-anchor="middle" class="ab" font-size="172" letter-spacing="-5" fill="{BLAU}">10.000 €</text><text x="540" y="580" text-anchor="middle" class="ab" font-size="80" fill="{PAP}">unterm Bett</text><text x="540" y="775" text-anchor="middle" class="ab" font-size="172" letter-spacing="-5" fill="{ROT}">-1.797 €</text></svg></div></div>
<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>'''
open('/tmp/thumb/index.html','w').write(th)

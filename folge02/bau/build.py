"""Folge 2: baut index.html (und das Vorschaubild-Projekt) aus zeiten.json, film.js und bon.js."""
import json, math, random, os, shutil
Z=json.load(open('zeiten.json'))
GAP={1:.5,2:.5,3:.5,4:.55,5:.55,6:.55,7:.7,8:.6,9:.6,10:.65}
V={};t=.1
for i in range(1,12):
    V[i]=round(t,3); t+=Z[f'{i:02d}']['dauer']+GAP.get(i,0)
w=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][0],3)
we=lambda i,n:round(V[i]+Z[f'{i:02d}']['woerter'][n][1],3)
D=round(math.ceil((we(11,5)+2.2)*30)/30,3)
# (Zahl der gesprochenen Wörter, Text, hell?)
CAP={1:[(4,'<i>Im Minus.</i>'),(3,'Und du schaust'),(3,'lieber <b>nicht hin.</b>')],
2:[(3,'Da <b>klingelt</b> es.'),(3,'Vor der Tür'),(3,'steht der<br><b>Kassenbon.</b>'),(3,'Ab heute wohnt'),(3,'er <b>bei dir.</b>')],
3:[(3,'Er will nur'),(2,'ein paar Cent'),(2,'<b>pro Tag.</b>'),(3,'Das klingt<br><b>harmlos.</b>')],
4:[(4,'Also setzt er sich'),(3,'auf dein <b>Sofa.</b>'),(3,'Und er <b>bleibt.</b>')],
5:[(3,'Nach einem<br><b>Monat</b>'),(2,'hat er schon'),(3,'<i>so viel.</i>')],
6:[(4,'Nach einem<br><b>halben Jahr</b>'),(2,'sind es'),(1,'<i>so viel.</i>')],
7:[(3,'Nach einem<br><b>Jahr</b>'),(2,'<i>so viel!</i>'),(5,'Und deine<br><i>Schulden?</i>'),(3,'Die sind alle'),(2,'<i>noch da.</i>')],
8:[(3,'Jetzt drehen wir'),(2,'es <b>um.</b>'),(4,'Mit Geld <b>im Plus</b>'),(2,'bekommst du'),(2,'im Schnitt'),(5,'nur <b>so viel</b><br>im Jahr.')],
9:[(4,'Das <i>Minus</i><br>kostet also'),(2,'fast <i>18-mal</i>'),(2,'so viel,'),(4,'wie das <b>Plus</b><br>bringt.')],
10:[(4,'Und bei <i>3.500 €</i>'),(2,'im Minus?'),(3,'Kostet ein Tag'),(2,'<b>A:</b> 40 Cent'),(2,'<b>B:</b> 67 Cent'),(4,'oder <b>C:</b><br>93 Cent?')],
11:[(3,'Schreib<br>deinen <b>Tipp</b>'),(3,'in die<br><b>Kommentare.</b>')]}
caps=[]
for i,l in CAP.items():
    n=0
    for c,h in l: caps.append([w(i,n),h,'']); n+=c
    assert n==len(Z[f'{i:02d}']['woerter']),i
caps[0][0]=0
HELL=(round(w(8,1)+.38,3),round(V[9]-.03,3))   # Zeitraum mit hellem Hintergrund
for c in caps:
    if HELL[0]-.2<=c[0]<HELL[1]-.3: c[2]=' hell'
C=''
for k,(s,h,cl) in enumerate(caps):
    e=caps[k+1][0] if k+1<len(caps) else D
    C+=f'<div class="clip cap{cl}" id="cap{k}" data-start="{s}" data-duration="{round(e-s,3)}" data-track-index="20" data-track-kind="captions"><div class="capin" id="capin{k}">{h}</div></div>\n'
NOTE=[('n3',V[3]+.1,V[4]-.15,704,'9,69 % im Schnitt.<br>Quelle: Bundesbank, Oktober 2026',''),
('n7',w(7,1)+.1,w(7,7)-.1,1150,'Annahme: Zins bleibt gleich,<br>ohne Zinseszins',''),
('n8',w(8,5),V[9]-.1,714,'0,54 % auf täglich verfügbares Geld.<br>Bundesbank, Oktober 2026',' hell')]
for id,s,e,y,h,cl in NOTE:
    C+=f'<div class="clip note{cl}" id="{id}" style="top:{y}px{";left:237px" if id=="n7" else ""}" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="21"><div id="{id}in"><span>{h}</span></div></div>\n'
A=''.join(f'<audio id="stimme{i:02d}" src="assets/satz{i:02d}.wav" data-start="{V[i]}" data-duration="{Z[f"{i:02d}"]["dauer"]-.01:.3f}" data-track-index="30" data-volume="1"></audio>\n' for i in V)
A+=f'<audio id="geraeusche" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="31" data-volume="1"></audio>\n'
INK='#0E1116';BLAU='#8FD3FF';ROT='#FF4D4D';PAP='#F4F1E8'
R=random.Random(5)
NACHT=dict(w1='#1E2938',w2='#243244',sockel='#33435A',boden='#2C3848',fuge='#1B2431',slab='#3A4A60',slab2='#4D607A',sofa='#5C7695',sofa2='#6F8BAC',sofa3='#48607C',kissen='#9DB4CC',holz='#4A586C',rahmen='#8CA0B8',bild='#33465E',teppich='#3A4C63',teppich2='#4A607C',schnee='#DCE8F4')
TAG=dict(w1='#BDE4FB',w2='#AEDBF7',sockel='#F4FAFE',boden='#DDF1FD',fuge='#C4E3F6',slab='#F4FAFE',slab2='#8FC9EC',sofa='#5FA9D8',sofa2='#7CC0EA',sofa3='#4590C2',kissen='#F4F1E8',holz='#86B6D3',rahmen='#F4F1E8',bild='#7CC0EA',teppich='#CDE9FA',teppich2='#BBDFF5',schnee='#FFFFFF')
def raum(x,p,muster=True):
    s=f'<rect x="{x}" y="690" width="1084" height="754" fill="{p["w1"]}"/>'
    if muster: s+=''.join(f'<rect x="{x+k*120+30}" y="690" width="60" height="754" fill="{p["w2"]}"/>' for k in range(9))
    return s
def boden(p,y1=1920):
    d=''.join(f'<path d="M{a} 1444 L{540+(a-540)*1.9:.0f} 2000" stroke="{p["fuge"]}" stroke-width="5"/>' for a in range(-2300,3400,135))
    return f'<rect x="-2400" y="1440" width="6000" height="2200" fill="{p["boden"]}"/>{d}<path d="M-2400 1580H3600M-2400 1760H3600" stroke="{p["fuge"]}" stroke-width="4"/><rect x="-2400" y="1412" width="6000" height="30" fill="{p["sockel"]}"/>'
def dach(p):
    return f'<rect x="-2400" y="660" width="6000" height="40" fill="{p["slab"]}"/><rect x="-2400" y="692" width="6000" height="10" fill="{p["slab2"]}"/><path d="M-2400 664 '+' '.join(f'q75 {-22-(k%3)*7} 150 0' for k in range(40))+f' V672 H-2400Z" fill="{p["schnee"]}"/>'
def sofa(p,i):
    return f'''<g id="{i}sofa"><rect x="128" y="1052" width="704" height="300" rx="46" fill="{p['sofa3']}"/><rect x="150" y="1072" width="326" height="250" rx="34" fill="{p['sofa']}"/><rect x="484" y="1072" width="326" height="250" rx="34" fill="{p['sofa']}"/>
<rect x="140" y="1276" width="680" height="120" rx="26" fill="{p['sofa3']}"/><rect x="152" y="1264" width="330" height="82" rx="26" fill="{p['sofa2']}"/><rect x="480" y="1264" width="330" height="82" rx="26" fill="{p['sofa2']}"/>
<rect x="84" y="1150" width="92" height="250" rx="40" fill="{p['sofa2']}"/><rect x="784" y="1150" width="92" height="250" rx="40" fill="{p['sofa2']}"/><path d="M120 1396v42M840 1396v42" stroke="{p['holz']}" stroke-width="20" stroke-linecap="round"/></g>'''
def wohn(p,i):
    return f'''{raum(0,p)}<g id="{i}bildrahmen"><rect x="120" y="770" width="230" height="176" rx="6" fill="{p['rahmen']}"/><rect x="138" y="788" width="194" height="140" fill="{p['bild']}"/><path d="M138 928 L200 846 L244 896 L282 830 L332 928Z" fill="{p['sofa']}"/><circle cx="176" cy="822" r="15" fill="{p['kissen']}"/></g>
<g id="{i}lampe"><path d="M930 690V850" stroke="{p['holz']}" stroke-width="8"/><path d="M860 940 Q868 850 930 846 Q992 850 1000 940Z" fill="{p['rahmen']}"/><ellipse cx="930" cy="940" rx="70" ry="12" fill="{PAP}"/></g>'''
def himmel_nacht():
    s='<rect x="-100" y="0" width="1280" height="1920" fill="url(#nacht)"/><circle cx="930" cy="190" r="150" fill="#8FD3FF" opacity=".08"/><circle cx="930" cy="190" r="70" fill="#DCE8F4"/><circle cx="958" cy="170" r="60" fill="#121C2B"/>'
    s+=''.join(f'<circle class="stern" cx="{R.randint(0,1080)}" cy="{R.randint(20,280)}" r="{R.choice([3,3,4,5])}" fill="#DCE8F4"/>' for _ in range(26))
    x=-400;
    while x<1700:
        b=R.choice([120,150,190]);h=R.randint(120,330)
        s+=f'<rect class="sky" x="{x}" y="{680-h}" width="{b}" height="{h+20}" fill="{R.choice(["#151F2E","#172334","#131C29"])}"/>'
        s+=''.join(f'<rect class="sky" x="{x+22+34*c}" y="{680-h+26+44*r}" width="16" height="22" fill="#5D7894" opacity=".35"/>' for r in range((h-20)//44) for c in range((b-30)//34) if R.random()<.3)
        x+=b+R.choice([0,10,30])
    return s
def wolke(x,y,s): return f'<g class="wolke"><path transform="translate({x} {y}) scale({s})" d="M-120 30 Q-150 -20 -90 -30 Q-80 -90 -10 -76 Q40 -110 76 -50 Q140 -50 126 30Z" fill="#fff"/></g>'
# Küche x -1080..0
def essen(id,k):
    g={'apfel':'<path d="M0 -38 Q-34 -50 -32 -12 Q-28 30 -10 28 Q0 24 10 28 Q28 30 32 -12 Q34 -50 0 -38Z" fill="#7CC0EA"/><path d="M0 -36 Q2 -54 12 -58" stroke="#C4B08B" stroke-width="6" fill="none" stroke-linecap="round"/>',
    'milch':'<path d="M-30 46V-26L-18 -52H18L30 -26V46Z" fill="#F4F1E8"/><rect x="-30" y="-8" width="60" height="30" fill="#1E88D2"/>',
    'brot':'<path d="M-56 28 Q-66 -22 -34 -30 Q0 -44 34 -30 Q66 -22 56 28Z" fill="#C4B08B"/><path d="M-28 -24l9 20M0 -30l9 20M26 -26l9 20" stroke="#8F7D5B" stroke-width="6" stroke-linecap="round"/>',
    'kaese':'<path d="M-50 26 L-50 -4 L44 -32 L50 26Z" fill="#DDE7F2"/><circle cx="-14" cy="10" r="8" fill="#9DB4CC"/><circle cx="22" cy="-4" r="7" fill="#9DB4CC"/>'}[k]
    return f'<g id="{id}">{g}</g>'
fach=lambda x,y:''.join([f'<rect x="{x}" y="{y-h}" width="{b}" height="{h}" rx="8" fill="{c}"/>' for x,b,h,c in [(x,44,80,'#F4F1E8'),(x+54,54,56,'#1E88D2'),(x+118,40,94,'#9DB4CC'),(x+168,60,44,'#F4F1E8')]])
kueche=f'''{raum(-1080,NACHT,False)}<g stroke="#2B3B50" stroke-width="4">{''.join(f'<path d="M-1080 {y}H0"/>' for y in range(1000,1420,70))}{''.join(f'<path d="M{x} 1000V1412"/>' for x in range(-1060,0,90))}</g>
<rect x="-1080" y="730" width="420" height="230" rx="8" fill="#48607C"/><path d="M-870 730V960" stroke="{INK}" stroke-width="5"/><path d="M-900 900v34M-840 900v34" stroke="#9DB4CC" stroke-width="9" stroke-linecap="round"/>
<rect x="-1080" y="1160" width="330" height="284" fill="#48607C"/><rect x="-1080" y="1136" width="350" height="34" rx="6" fill="#9DB4CC"/><path d="M-920 1190V1430" stroke="{INK}" stroke-width="5"/><path d="M-1010 1136V1040Q-1010 1010 -980 1010T-950 1040" stroke="#DCE8F4" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M-860 1136 v-60 h70 v60Z" fill="#6F8BAC"/><path id="dampf" d="M-826 1060 q-16 -24 0 -46 t0 -46" stroke="#DCE8F4" stroke-width="7" fill="none" stroke-linecap="round" opacity=".5"/>
<ellipse cx="-420" cy="1470" rx="470" ry="90" fill="url(#glanz)"/>
<rect x="-470" y="790" width="330" height="650" rx="22" fill="#6F8BAC"/><rect x="-446" y="814" width="282" height="600" rx="10" fill="#CBEBFF"/><g fill="#8FC9EC"><rect x="-446" y="956" width="282" height="10"/><rect x="-446" y="1106" width="282" height="10"/><rect x="-446" y="1256" width="282" height="10"/></g>{fach(-434,956)}{fach(-420,1106)}{fach(-430,1256)}{fach(-424,1414)}
<path d="M-140 790 L-40 830 V1480 L-140 1440Z" fill="#86A3C2"/><path d="M-62 1050V1200" stroke="#DCE8F4" stroke-width="12" stroke-linecap="round"/><path d="M-446 814 L-900 760 V1470 L-446 1414Z" fill="url(#strahl)" opacity=".5"/>'''
# Flur x 1080..2160, Tür 1300..1660
T0,T1=1330,1690
flur=f'''{raum(1080,NACHT)}<rect x="{T0-34}" y="764" width="{T1-T0+68}" height="680" rx="6" fill="#8CA0B8"/><rect x="{T0}" y="798" width="{T1-T0}" height="642" fill="url(#licht)"/><path d="M{T0} 1440 L{T0+60} 1330 H{T1-60} L{T1} 1440Z" fill="#DCE8F4"/><path d="M{T0+60} 1330 V798M{T1-60} 1330V798" stroke="#6FB8E6" stroke-width="5"/>
<g id="lichtkegel"><path d="M{T0} 1440 L{T0-170} 1940 H{T1+200} L{T1} 1440Z" fill="url(#kegel)"/></g>
<g id="klingel"><rect x="1776" y="806" width="110" height="130" rx="16" fill="#F4F1E8"/><path d="M1795 896 Q1800 830 1831 830 Q1862 830 1867 896Z" fill="#1E88D2"/><rect x="1788" y="892" width="86" height="12" rx="6" fill="#1E88D2"/><circle cx="1831" cy="912" r="9" fill="#1E88D2"/></g>
<g id="wellen" fill="none" stroke="{BLAU}" stroke-width="10" stroke-linecap="round"><path d="M1752 826 Q1728 870 1752 914M1724 806 Q1686 870 1724 934"/><path d="M1910 826 Q1934 870 1910 914M1938 806 Q1976 870 1938 934"/></g>
<path d="M1810 1030H2090" stroke="#8CA0B8" stroke-width="18" stroke-linecap="round"/><path d="M1860 1036 q-50 40 -46 270 h130 q6 -230 -40 -270Z" fill="#48607C"/><path d="M1980 1036 q-36 30 -30 200 h110 q0 -170 -36 -200Z" fill="#5C7695"/>
<path d="M1120 1000h150v210h-150Z" fill="#8CA0B8"/><path d="M1134 1014h122v182h-122Z" fill="#33465E"/><path d="M1150 1180l70 -140" stroke="#5C7695" stroke-width="10"/>
<rect x="1310" y="1470" width="420" height="76" rx="14" fill="#48607C"/><rect x="1330" y="1484" width="380" height="48" rx="8" fill="none" stroke="#6F8BAC" stroke-width="5"/>'''
blatt=f'''<g id="blatt"><rect x="{T0}" y="798" width="{T1-T0}" height="642" fill="#48607C"/><rect x="{T0+44}" y="840" width="{T1-T0-88}" height="240" rx="8" fill="#3C526B"/><rect x="{T0+44}" y="1130" width="{T1-T0-88}" height="260" rx="8" fill="#3C526B"/><circle cx="{T1-96}" cy="1106" r="0"/><circle cx="{(T0+T1)//2}" cy="900" r="14" fill="{BLAU}"/><path d="M{T1-28} 1090v60" stroke="#DCE8F4" stroke-width="14" stroke-linecap="round"/></g>'''
koffer=lambda id:f'''<g id="{id}"><path d="M-34 -122 v-26 q0 -14 14 -14 h40 q14 0 14 14 v26" stroke="#DCE8F4" stroke-width="11" fill="none"/><rect x="-92" y="-124" width="184" height="124" rx="16" fill="#1E88D2" stroke="{INK}" stroke-width="5"/><path d="M-50 -122V-2M50 -122V-2" stroke="#0F5F98" stroke-width="12"/><circle cx="0" cy="-62" r="22" fill="#F4F1E8"/><path d="M-9 -62h18M0 -71v18" stroke="#1E88D2" stroke-width="6"/></g>'''
kalender=f'''<g id="kal"><rect x="612" y="748" width="170" height="196" rx="10" fill="#DAD6CA"/><rect x="612" y="742" width="170" height="196" rx="10" fill="{PAP}"/><rect x="612" y="742" width="170" height="46" rx="10" fill="#1E88D2"/><text x="697" y="777" text-anchor="middle" class="in" font-size="34" fill="#fff">Tag</text><text id="kalzahl" x="697" y="894" text-anchor="middle" class="ab" font-size="92" fill="{INK}">2</text><path id="flap" d="M614 790H780V936H614Z" fill="#E6E2D6"/><path d="M650 730v26M744 730v26" stroke="#9DB4CC" stroke-width="9" stroke-linecap="round"/></g>'''
tisch=f'''<g id="tisch"><ellipse cx="820" cy="1790" rx="330" ry="26" fill="#000" opacity=".3"/><path d="M600 1660V1800M1040 1660V1800" stroke="#33435A" stroke-width="26" stroke-linecap="round"/><rect x="540" y="1620" width="620" height="46" rx="18" fill="#6F8BAC"/><rect x="540" y="1650" width="620" height="16" rx="8" fill="#48607C"/><g id="tischhandy"><rect x="640" y="1600" width="190" height="20" rx="9" fill="{INK}" stroke="#9DB4CC" stroke-width="4"/></g><path d="M930 1620v-76h74v76Z" fill="{PAP}"/><path d="M1004 1560q34 4 30 26t-32 18" stroke="{PAP}" stroke-width="10" fill="none"/><path id="dampf2" d="M955 1530q-14 -20 0 -40t0 -40M982 1530q-14 -20 0 -40t0 -40" stroke="#DCE8F4" stroke-width="6" fill="none" stroke-linecap="round" opacity=".45"/></g>'''
teppich=lambda p:f'<ellipse cx="480" cy="1560" rx="520" ry="86" fill="{p["teppich"]}"/><ellipse cx="480" cy="1560" rx="450" ry="66" fill="none" stroke="{p["teppich2"]}" stroke-width="10"/>'
waende=''.join(f'<rect x="{x-16}" y="690" width="32" height="752" fill="#3A4A60"/><rect x="{x-16}" y="690" width="8" height="752" fill="#4D607A"/>' for x in (-1080,2160))
def durchgang(x): return f'<rect x="{x-70}" y="690" width="140" height="754" fill="#172230"/><rect x="{x-84}" y="690" width="16" height="754" fill="#8CA0B8"/><rect x="{x+68}" y="690" width="16" height="754" fill="#8CA0B8"/>'
haus=f'''<g id="nachtraum">{boden(NACHT)}{kueche}{flur}{wohn(NACHT,'a')}{durchgang(0)}{durchgang(1080)}{waende}{teppich(NACHT)}{kalender}{sofa(NACHT,'a')}{dach(NACHT)}</g>
<g id="tagraum">{boden(TAG)}{raum(-1080,TAG)}{raum(1080,TAG)}{wohn(TAG,'b')}{sofa(TAG,'b')}{dach(TAG)}</g>
{blatt.replace('"blatt"','"blatt2"')}{koffer('koffer')}<g id="bon1"></g>{blatt}<g id="essen">{essen('e0','apfel')}{essen('e1','milch')}{essen('e2','brot')}{essen('e3','kaese')}</g>{tisch}'''
# Handy
HAUT='#C9D3DF'
def fing(x,y,b,h,r=0): return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{min(b,h)/2}" fill="{HAUT}" stroke="{INK}" stroke-width="5" transform="rotate({r} {x+b/2} {y+h/2})"/>'
def handy(p,oben=False):
    zeilen=''.join(f'<circle cx="-142" cy="{y}" r="22" fill="#33465E"/><rect x="-104" y="{y-16}" width="{a}" height="12" rx="6" fill="#6F8BAC"/><rect x="-104" y="{y+6}" width="{a*.6:.0f}" height="10" rx="5" fill="#3F536C"/><rect x="{168-b}" y="{y-7}" width="{b}" height="14" rx="7" fill="#9DB4CC"/>' for y,a,b in [(100,130,70),(176,100,54),(252,150,82),(328,90,60)])
    return f'''<g id="{p}vorn"><rect x="-205" y="-420" width="410" height="850" rx="54" fill="#0A0D12" stroke="#9DB4CC" stroke-width="7"/><rect x="-186" y="-400" width="372" height="810" rx="38" fill="#16202E"/><rect x="-186" y="-400" width="372" height="330" rx="38" fill="#1D2C40"/><rect x="-50" y="-384" width="100" height="22" rx="11" fill="#0A0D12"/>
{'' if oben else '<text x="-156" y="-286" class="in" font-size="36" fill="#DCE8F4">Mein Konto</text>'}<circle cx="138" cy="-298" r="22" fill="#33465E"/><circle cx="138" cy="-304" r="7" fill="#9DB4CC"/><path d="M124 -286q14 -14 28 0" stroke="#9DB4CC" stroke-width="6" fill="none"/>
<text x="-156" y="{-286 if oben else -214}" class="in" font-size="{38 if oben else 34}" fill="#9DB4CC">Kontostand</text><text x="-160" y="{-180 if oben else -134}" class="ab" font-size="50" fill="{ROT}" letter-spacing="-1">-1.500,00 €</text>
<rect x="-160" y="-46" width="150" height="62" rx="31" fill="#33465E"/><rect x="10" y="-46" width="150" height="62" rx="31" fill="#33465E"/><path d="M-120 -15h70M50 -15h70" stroke="#9DB4CC" stroke-width="10" stroke-linecap="round"/>{zeilen}</g>'''
def rueck(p): return f'''<g id="{p}rueck"><rect x="-205" y="-420" width="410" height="850" rx="54" fill="#33435A" stroke="#9DB4CC" stroke-width="7"/><path d="M-205 250 L205 -150 V376 Q205 430 151 430 H-151 Q-205 430 -205 376Z" fill="#3A4C66"/><rect x="-170" y="-386" width="150" height="160" rx="36" fill="#243244"/><circle cx="-124" cy="-340" r="26" fill="#0A0D12" stroke="#6F8BAC" stroke-width="5"/><circle cx="-66" cy="-274" r="26" fill="#0A0D12" stroke="#6F8BAC" stroke-width="5"/><circle cx="-60" cy="-342" r="10" fill="#DCE8F4"/></g>'''
def arm(): return f'<path d="M40 420 Q60 620 90 1100 H420 Q380 700 330 440Z" fill="#48607C"/><path d="M150 560L190 1100M260 540L330 1100" stroke="#5C7695" stroke-width="14"/><path d="M20 300 Q10 470 70 530 H330 Q352 420 300 250Z" fill="{HAUT}"/><rect x="28" y="500" width="330" height="74" rx="24" fill="#6F8BAC"/>'
handyhand=f'''<g id="hh"><ellipse id="schein" cx="0" cy="0" rx="560" ry="620" fill="url(#schein)"/><g id="hhhinten">{arm()}{fing(-236,40,90,58,-4)}{fing(-240,112,96,58,-2)}{fing(-238,184,92,58,2)}{fing(-228,254,80,52,6)}</g><g id="geraet">{handy('p')}{rueck('p')}</g>{fing(-250,46,62,50,-4)}{fing(-254,118,64,50,-2)}{fing(-252,190,62,50,2)}{fing(-240,258,56,46,6)}<path d="M330 470 Q350 330 262 210 Q226 120 176 96 Q134 92 142 142 Q150 190 190 240 Q196 330 190 470Z" fill="{HAUT}" stroke="{INK}" stroke-width="5"/><path d="M150 118q16 -14 34 4" stroke="#8D9BAC" stroke-width="5" fill="none"/></g>'''
handy2=f'<g id="h2"><ellipse id="schein2" cx="0" cy="-180" rx="520" ry="420" fill="url(#schein)"/>{arm()}{handy("q",True)}{fing(-250,46,62,50,-4)}{fing(-254,118,64,50,-2)}{fing(-252,190,62,50,2)}<path d="M330 470 Q350 330 262 210 Q226 120 176 96 Q134 92 142 142 Q150 190 190 240 Q196 330 190 470Z" fill="{HAUT}" stroke="{INK}" stroke-width="5"/></g>'
def coin(id,zahl,r=40,c=BLAU,cl='coin'): return f'<g id="{id}" class="{cl}"><circle r="{r}" fill="{c}" stroke="{INK}" stroke-width="5"/><circle r="{r-10}" fill="none" stroke="{INK}" stroke-opacity=".3" stroke-width="4"/><text y="{r*.3:.0f}" text-anchor="middle" class="ab" font-size="{r*.8:.0f}" fill="{INK}">{zahl}</text></g>'
# gebende Hand (von links unten), Zeigefinger und Daumen halten Münzen
gebend=f'''<g id="geb"><path d="M-520 420 L-150 60 L-40 170 L-360 620Z" fill="#48607C"/><path d="M-470 470L-110 110" stroke="#5C7695" stroke-width="14"/><g transform="rotate(-45 -90 110)"><rect x="-130" y="76" width="60" height="0"/></g><path d="M-170 50 L-20 200 L30 150 L-120 0Z" fill="#6F8BAC"/><path d="M-130 20 Q-90 -80 10 -84 Q90 -60 84 20 Q60 120 -6 156Z" fill="{HAUT}"/>{fing(0,-90,150,46,8)}{fing(10,-46,146,46,18)}{fing(0,4,124,44,30)}{fing(-30,-122,150,46,-8)}</g>'''
# offene Hand (Szene 8)
offen=f'''<g id="offen"><path d="M150 60 L560 380 L400 620 L40 150Z" fill="#48607C"/><path d="M130 100L470 500" stroke="#5C7695" stroke-width="14"/><path d="M90 20 L200 110 L120 210 L20 120Z" fill="#6F8BAC"/>{fing(-70,-34,150,50,26)}{fing(-300,-30,190,46,6)}{fing(-312,6,200,48,0)}{fing(-290,44,190,46,-7)}<path d="M-160 -40 Q-60 -4 90 20 Q150 90 60 150 Q-60 160 -150 84Z" fill="{HAUT}"/><path d="M-130 20 Q-40 60 60 64" stroke="#8D9BAC" stroke-width="6" fill="none" stroke-linecap="round"/></g>'''
# Hausfassade (Szene 9 und 10), lokale Koordinaten; Szene 10 liegt 1920 tiefer
def scheibe(x,y,c,c2,b=190,h=27): return f'<rect x="{x-b/2}" y="{y-h}" width="{b}" height="{h-2}" rx="11" fill="{c}" stroke="{INK}" stroke-width="4"/>'+''.join(f'<rect x="{x-b/2+18+k*26}" y="{y-h+5}" width="6" height="{h-12}" fill="{c2}"/>' for k in range(6))
turm=''.join(f'<g class="rs" id="rs{k}">{scheibe(285,1330-k*25,ROT,"#B92F2F")}</g>' for k in range(18))
ziegel=''.join(f'<rect x="{R.randint(-20,1060)}" y="{R.randint(700,3800)}" width="64" height="22" rx="4" fill="#2A384B"/>' for _ in range(150))
fenster2=''.join(f'<rect x="{x}" y="1530" width="{b}" height="330" rx="8" fill="#8CA0B8"/><rect x="{x+18}" y="1548" width="{b-36}" height="294" fill="{c}"/><path d="M{x+b/2} 1548V1842M{x+18} 1660H{x+b-18}" stroke="#8CA0B8" stroke-width="12"/><rect x="{x-20}" y="1858" width="{b+40}" height="26" rx="6" fill="#6F8BAC"/><path d="M{x-20} 1860 q{b/4+10} -26 {b/2+20} 0 t{b/2+20} 0Z" fill="#DCE8F4"/>' for x,b,c in [(100,360,'#33506E'),(510,280,'#15202F')])
def taste(b,y,tx): return f'''<rect x="120" y="{y}" width="520" height="150" rx="6" fill="#48607C"/><rect x="290" y="{y+62}" width="250" height="26" rx="13" fill="#5C7695"/><g id="zeile{b}"><path d="M120 {y}H640V{y+150}H120Z" fill="{PAP}"/><rect x="120" y="{y}" width="140" height="150" fill="{BLAU}"/><text x="190" y="{y+110}" text-anchor="middle" class="ab" font-size="98" fill="{INK}">{b}</text><text x="290" y="{y+101}" class="ab" font-size="74" fill="{INK}">{tx}</text></g><g id="knopf{b}"><circle cx="720" cy="{y+75}" r="58" fill="#48607C"/><circle class="kn" id="kn{b}" cx="720" cy="{y+75}" r="42" fill="#DCE8F4"/><path d="M705 {y+90}q2 -38 15 -38t15 38Z" fill="{INK}" opacity=".55"/></g>'''
fass=f'''<g id="fass"><rect x="-20" y="690" width="1120" height="3300" fill="#223043"/>{ziegel}{''.join(f'<path d="M-20 {y}H1100" stroke="#1B2635" stroke-width="5"/>' for y in (1480,1920,3640))}
<rect x="-20" y="656" width="1120" height="46" fill="#4D607A"/><path d="M-20 662 {' '.join(f'q70 {-24-(k%3)*8} 140 0' for k in range(8))} V676H-20Z" fill="#DCE8F4"/>
<path d="M985 700V1920" stroke="#4D607A" stroke-width="26"/><path d="M965 900h40M965 1300h40M965 1700h40" stroke="#6F8BAC" stroke-width="12"/>
<g id="oben"><rect x="86" y="716" width="398" height="650" rx="10" fill="#8CA0B8"/><rect x="104" y="734" width="362" height="614" fill="#131C29"/><rect x="104" y="734" width="362" height="614" fill="url(#rotglut)"/>
<rect x="510" y="716" width="298" height="650" rx="10" fill="#F4FAFE"/><rect x="528" y="734" width="262" height="614" fill="#BDE4FB"/><rect x="528" y="1040" width="262" height="308" fill="#AEDBF7"/>
<text x="285" y="784" text-anchor="middle" class="in" font-size="36" fill="#DCE8F4">Minus kostet</text><text x="285" y="852" text-anchor="middle" class="ab" font-size="66" fill="{ROT}">145,35 €</text>
<text x="659" y="784" text-anchor="middle" class="in" font-size="36" fill="{INK}">Plus bringt</text><text x="659" y="852" text-anchor="middle" class="ab" font-size="60" fill="#0F5F98">8,10 €</text>
<g id="turm">{turm}</g><g id="bon3"></g><g id="blaus">{scheibe(659,1330,"#1E88D2","#0F5F98",150)}</g></g>
<rect x="66" y="1348" width="438" height="34" rx="8" fill="#6F8BAC"/><rect x="494" y="1348" width="330" height="34" rx="8" fill="#6F8BAC"/><path d="M66 1352 q110 -30 219 0 t219 0Z M494 1352 q80 -26 165 0 t165 0Z" fill="#DCE8F4"/>{fenster2}
<g transform="translate(0 1920)"><rect x="836" y="760" width="300" height="960" fill="#8CA0B8"/><rect x="862" y="786" width="300" height="934" fill="#33465E"/><rect x="890" y="820" width="220" height="330" fill="#8FC9EC" opacity=".45"/><path d="M790 740 H1100 V700 H770Z" fill="#4D607A"/><path d="M768 704 q80 -34 170 0 t170 0Z" fill="#DCE8F4"/>
<rect x="84" y="690" width="724" height="572" rx="26" fill="#0B0F15" opacity=".5"/><rect x="84" y="680" width="724" height="572" rx="26" fill="#6F8BAC"/><rect x="98" y="694" width="696" height="544" rx="18" fill="#5C7695"/>
{taste('A',716,'40 Cent')}{taste('B',890,'67 Cent')}{taste('C',1064,'93 Cent')}
{''.join(f'<rect x="{x}" y="1330" width="216" height="250" rx="12" fill="#48607C"/><rect x="{x+30}" y="1364" width="156" height="20" rx="10" fill="{INK}"/><rect x="{x+50}" y="1420" width="116" height="34" rx="6" fill="#8CA0B8"/><circle cx="{x+108}" cy="1510" r="12" fill="{INK}"/>' for x in (100,338,576))}<path d="M640 1374 l96 -60 l30 44 l-96 24Z" fill="{PAP}"/>
<rect x="-20" y="1716" width="1120" height="300" fill="#3A4A60"/><path d="M-20 1722 q140 -40 280 0 t280 0 t280 0 t280 0 V1752H-20Z" fill="#DCE8F4"/><path d="M0 1830H1080" stroke="#2B394B" stroke-width="6"/><g transform="translate(700 1738) scale(1.1)">{koffer('koffer3')}</g><g id="bon4"></g></g></g>'''
schnee=''.join(f'<circle class="flocke" r="{R.choice([3,4,5,6])}" fill="#DCE8F4" opacity="{R.choice([.35,.5,.7])}"/>' for _ in range(34))
defs=f'''<defs><linearGradient id="nacht" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0B1119"/><stop offset=".36" stop-color="#1A2A40"/><stop offset="1" stop-color="#1A2A40"/></linearGradient>
<linearGradient id="tag" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#BDE4FB"/><stop offset=".75" stop-color="#8FD3FF"/><stop offset="1" stop-color="#D9F0FE"/></linearGradient>
<radialGradient id="glanz"><stop offset="0" stop-color="{BLAU}" stop-opacity=".5"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></radialGradient><radialGradient id="schein"><stop offset=".25" stop-color="{BLAU}" stop-opacity=".42"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></radialGradient>
<linearGradient id="strahl" x1="1" x2="0" y1="0" y2="0"><stop offset="0" stop-color="#CBEBFF" stop-opacity=".6"/><stop offset="1" stop-color="#CBEBFF" stop-opacity="0"/></linearGradient>
<linearGradient id="licht" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#BFE6FF"/><stop offset="1" stop-color="{BLAU}"/></linearGradient><linearGradient id="kegel" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{BLAU}" stop-opacity=".55"/><stop offset="1" stop-color="{BLAU}" stop-opacity="0"/></linearGradient>
<linearGradient id="kopfg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity=".25"/><stop offset=".8" stop-color="{INK}" stop-opacity=".5"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient>
<radialGradient id="rotglut" cy=".8"><stop offset="0" stop-color="{ROT}" stop-opacity=".3"/><stop offset="1" stop-color="{ROT}" stop-opacity="0"/></radialGradient></defs>'''
bild=f'''<div class="clip szene" id="buehne" data-start="0" data-duration="{D}" data-track-index="1"><svg viewBox="0 0 1080 1920">{defs}
<g id="hn">{himmel_nacht()}</g><g id="ht"><rect width="1080" height="1920" fill="url(#tag)"/><circle cx="880" cy="1660" r="90" fill="#FFFFFF" opacity=".5"/><circle cx="880" cy="1660" r="62" fill="#FFFFFF"/>{wolke(250,1700,1.1)}{wolke(700,1830,1.3)}{wolke(60,1860,.9)}{wolke(960,1560,.7)}</g><g id="schnee">{schnee}</g>
<g id="haus">{haus}</g><rect id="dunkel" width="1080" height="1920" fill="#05080D"/><g id="tagfig"><g id="bon2"></g>{offen}{''.join(coin('p%d'%k,'1',34,'#1E88D2','pcoin') for k in range(5))}</g>
{''.join([coin('c0','20',42),coin('c1','10',33),coin('c2','10',33)])}{gebend}{fass}<rect id="kopfv" width="1080" height="720" fill="url(#kopfg)"/><g id="blase"><path d="M150 1292 H660 Q692 1292 692 1324 V1434 Q692 1466 660 1466 H270 L206 1524 L214 1466 H150 Q118 1466 118 1434 V1324 Q118 1292 150 1292Z" fill="{PAP}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><circle cx="196" cy="1379" r="44" fill="#1E88D2"/><circle cx="196" cy="1366" r="15" fill="{PAP}"/><path d="M168 1404 Q196 1376 224 1404" fill="{PAP}"/><text x="262" y="1398" class="ab" font-size="56" fill="{INK}">Mein Tipp:</text><rect id="strich" x="612" y="1346" width="9" height="64" rx="3" fill="#1E88D2"/></g>{handyhand}{handy2}</svg></div>'''
CSS=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{INK};font-family:"Inter"}}
.szene{{position:absolute;inset:0;overflow:hidden;z-index:1}} .szene svg{{display:block;width:1080px;height:1920px}}
.ab{{font-family:"Archivo Black";font-weight:400}} .in{{font-family:"Inter";font-weight:700}}'''
T={'V':V,'D':D,'w':{i:[[w(i,n),we(i,n)] for n in range(len(Z[f'{i:02d}']['woerter']))] for i in V},'cap':[c[0] for c in caps],'hell':HELL,'f0':round(we(11,5)+.15,3)}
json.dump(T,open('takt.json','w'))
bonjs=open('bon.js').read()
js=bonjs+open('film.js').read().replace('/*TAKT*/',json.dumps(T,separators=(',',':')))
open('../index.html','w').write(f'''<!doctype html>
<html lang="de" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
{CSS}
#hud{{position:absolute;left:120px;top:292px;width:768px;height:176px;z-index:12}}
#hudlabel{{position:absolute;left:4px;top:0;font:700 38px/44px "Inter";color:#C6D3E1;white-space:nowrap}}
#hudwert{{position:absolute;left:0;top:46px;font:400 120px/124px "Archivo Black";letter-spacing:-.02em;color:{ROT};white-space:nowrap}}
.cap{{position:absolute;left:120px;top:474px;width:768px;height:172px;z-index:12}}
.capin{{font:400 80px/84px "Archivo Black";letter-spacing:-.015em;color:{PAP}}}
.capin b{{font-weight:400;color:{BLAU};white-space:nowrap}} .capin i{{font-style:normal;color:{ROT};white-space:nowrap}}
.cap.hell .capin{{color:{INK}}} .cap.hell .capin b{{color:#0F5F98}}
.note{{position:absolute;left:120px;width:768px;height:110px;z-index:13}} .note span{{display:inline-block;margin-left:-22px;font:700 34px/42px "Inter";letter-spacing:-.02em;color:{PAP};background:rgba(14,17,22,.9);border-radius:16px;padding:8px 22px;white-space:nowrap}}
.note.hell span{{color:{INK};background:rgba(244,250,254,.95)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{bild}
<div id="hud" class="clip" data-start="0" data-duration="{D}" data-track-index="10"><div id="hudlabel">Kontostand</div><div id="hudwert">-1.500 €</div></div>
{C}{A}</div>
<script>
{js}
</script></body></html>''')
print('Dauer',D,V)
# ---------- Vorschaubild (eigenes Standbild-Projekt in /tmp) ----------
os.makedirs('/tmp/thumb2/assets',exist_ok=True)
for f in ('hyperframes.json','package.json','meta.json'): shutil.copy('../'+f,'/tmp/thumb2/'+f)
shutil.copy('../assets/gsap.min.js','/tmp/thumb2/assets/')
open('/tmp/thumb2/index.html','w').write(f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920"><div id="b" class="clip szene" data-start="0" data-duration="1" data-track-index="0"><svg viewBox="0 0 1080 1920">{defs}
<rect width="1080" height="1920" fill="#16202E"/>{''.join(f'<rect x="{x}" width="60" height="1920" fill="#1B2737"/>' for x in range(0,1080,120))}
<rect x="40" y="590" width="1000" height="1400" fill="#8CA0B8"/><rect x="100" y="650" width="880" height="1300" fill="url(#licht)"/><path d="M100 650 L-60 560 V2000 L100 1930Z" fill="#48607C"/><path d="M70 1240v110" stroke="#DCE8F4" stroke-width="22" stroke-linecap="round"/>
<g id="bt"></g>
<text x="540" y="275" text-anchor="middle" class="ab" font-size="176" fill="{ROT}" letter-spacing="-3">MINUS</text><text x="540" y="475" text-anchor="middle" class="ab" font-size="206" fill="{ROT}" letter-spacing="-6">1.500 €</text>
</svg></div></div><script>{bonjs}
const B=macheBon("bt");B.zeichne(Object.assign({{}},NEUTRAL,M.triumph,{{x:540,y:2300,w:660,L:1420,ax1:-40,ay1:90,ax2:40,ay2:90,tilt:-3}}),0.5);
window.__timelines={{main:gsap.timeline({{paused:true}})}};window.__timelines.main.to("#bt",{{opacity:1,duration:1}},0);</script></body></html>''')

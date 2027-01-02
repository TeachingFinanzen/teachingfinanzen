s=open('../../folge03/bau/build.py').read()
kopf='''"""Folge 4: baut index.html (und das Vorschaubild-Projekt) aus zeiten.json, film.js und bon.js. Schauplatz: See, Angelboot, Steg."""
import json, math, random, os, shutil
Z=json.load(open('zeiten.json')); N=11
GAP={1:.45,2:.45,3:.5,4:.45,5:.45,6:.5,7:.5,8:.5,9:.5,10:.45}
'''
a=s.index('V={};t=.1'); b=s.index('# (Zahl der gesprochenen'); mid=s[a:b].replace('we(12,5)','we(11,6)')
caps='''# (Zahl der gesprochenen Wörter, Text)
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
'''
c=s.index('caps=[]\n'); d=s.index('NOTE=['); capscode=s[c:d]
note='''NOTE=[('n3',w(3,1),V[4]-.25,1480,'Annahme: 47,99 € im Monat,<br>24 Monate, 1 € am Anfang'),
('n5',w(5,3),V[6]-.3,1450,'646 €: Durchschnittspreis 2026, Bitkom.<br>Tarif 8,99 €, oft weniger Daten: Annahme'),
('n7',w(7,1),V[8]-.3,1290,'Verivox-Vergleich, Januar 2026: 4 Anbieter,<br>2 Handys. Einzelne Angebote weichen ab.')]
'''
e=s.index('for id,s,e,y,h in NOTE'); f=s.index('# ---------- Kinosaal'); bau=s[e:f]
art=open('szenen.py').read()
g=s.index("bild=f'''<div class"); 
rest=s[g:]
i=rest.index('{saal}{foyer}'); j=rest.index("{wisch}</svg>")
rest=rest[:i]+'{see}{markt}{vergl}{viertel}{haken}{quiz}<rect id="kopf2" width="1080" height="770" fill="url(#k2g)" opacity="0"/><rect id="kopfv" width="1080" height="700" fill="url(#kopfg)"/>'+rest[j:]
rest=rest.replace('#n9 span{{font-size:30px}}','#n7 span{{font-size:31px}}').replace("'cap':[c[0] for c in caps],'pos':pos","'cap':[c[0] for c in caps]").replace('Gratis-Probemonat (Beispiel)','Handy „für 1 €“ (Beispiel)').replace('454,65 €','1.152,76 €').replace('thumb3','thumb4')
k=rest.index('<rect width="1080" height="1920" fill="#111926"/>'); l=rest.index('</svg></div></div><script>{bonjs}')
rest=rest[:k]+'''<rect width="1080" height="1920" fill="url(#wasser)"/>{''.join(strahl(x) for x in (100,420,800))}
<path d="M300 560V900" stroke="#DCE8F4" stroke-width="10"/><g transform="translate(300 900) scale(1.5)">{haken_svg}</g><g transform="translate(300 1330) rotate(-6) scale(1.45)">{telefon('tp',1)}</g><g id="bt"></g><g transform="translate(330 1690) rotate(-8)">{schild_svg('ts','1 €',430,210,120)}</g>
<text x="540" y="270" text-anchor="middle" class="ab" font-size="150" fill="{PAP}" letter-spacing="-3">1 EURO?</text><text x="540" y="490" text-anchor="middle" class="ab" font-size="200" fill="{ROT}" letter-spacing="-8">1.153 €</text>
'''+rest[l:]
rest=rest.replace('x:620,y:2250,w:620,L:1420,ax1:-20,ay1:170,ax2:40,ay2:90,tilt:-3','x:800,y:2200,w:520,L:1290,ax1:-10,ay1:120,ax2:30,ay2:90,tilt:-3')
open('build.py','w').write(kopf+mid+caps+capscode+note+bau+art+rest)

"""Setzt Sprechpausen nach Sinn: kurz im Satz, laenger nach Satzende, am laengsten vor Pointen.
Ausgang: assets/roh/satzNN.wav und zeiten_roh.json (Aufnahmen ohne Korrektur). Mehrfach ausfuehrbar."""
import json,os,shutil,numpy as np,soundfile as sf
R='../assets/roh/'
if not os.path.exists(R):
    os.makedirs(R); [shutil.copy(f'../assets/satz{i:02d}.wav',R) for i in range(1,12)]; shutil.copy('zeiten.json','zeiten_roh.json')
# Satz: {nach Wort Nr. (ab 1): Zielpause in Sekunden}
P={1:{4:.38},2:{3:.45,9:.48},3:{7:.45},4:{7:.55},7:{5:.6,10:.6},8:{5:.5,9:.2},9:{4:.16,8:.2},
10:{6:.5,9:.26,10:.2,11:.5,12:.2,13:.47,15:.2}}
Z=json.load(open('zeiten_roh.json'))
for i in range(1,12):
    k=f'{i:02d}'; a,sr=sf.read(f'{R}satz{k}.wav'); W=Z[k]['woerter']; h=int(.005*sr)
    e=np.array([np.sqrt(np.mean(a[j:j+2*h]**2)) for j in range(0,len(a),h)]); still=e<10**(-38/20)
    for n in sorted(P.get(i,{}),reverse=True):
        ziel=P[i][n]; lo=int(max(0,W[n-1][1]-.12)*sr/h); hi=int((W[n][0]+.12)*sr/h); best=(0,0); j=lo
        while j<hi:
            if still[j]:
                b=j
                while b<len(still) and still[b]: b+=1
                if b-j>best[1]-best[0]: best=(j,b)
                j=b
            j+=1
        if best[1]>best[0]: s,t=best[0]*h,best[1]*h
        else: m=lo+int(np.argmin(e[lo:hi])); s=t=m*h+h
        ist=(t-s)/sr; d=ziel-ist; f=int(.012*sr); print(k,'nach Wort',n,f'{ist:.2f} -> {ziel:.2f}','' if ist else '(eingefuegt)')
        m=(s+t)//2; l,r=a[:m].copy(),a[m:].copy()
        if d<0: c=int(-d*sr/2); l,r=l[:-c],r[c:]
        l[-f:]*=np.linspace(1,0,f); r[:f]*=np.linspace(0,1,f)
        a=np.concatenate([l,np.zeros(max(0,int(d*sr))),r])
        for x in W[n:]: x[0]+=d; x[1]+=d
    Z[k]['woerter']=[[round(x,3),round(y,3)] for x,y in W]; Z[k]['dauer']=round(len(a)/sr,3)
    sf.write(f'../assets/satz{k}.wav',a,sr,subtype='PCM_16')
json.dump(Z,open('zeiten.json','w'),indent=0)

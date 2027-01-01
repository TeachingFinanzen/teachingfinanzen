"""Selbst synthetisierte Geräusche (numpy), eine Spur sfx.wav."""
import json,wave,numpy as np
T=json.load(open('takt.json'));V=T['V'];D=T['D'];w=lambda s,n:T['w'][str(s)][n][0];we=lambda s,n:T['w'][str(s)][n][1]
SR=48000;rng=np.random.default_rng(7);mix=np.zeros(int(D*SR)+3*SR)
def lp(x,f):
    X=np.fft.rfft(x);fr=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(fr/f)**4)**.5,len(x))
hp=lambda x,f:x-lp(x,f)
def put(x,t,g):
    i=int(t*SR);x=x/abs(x).max()*g;mix[i:i+len(x)]+=x[:len(mix)-i]
n=lambda d:np.arange(int(d*SR))/SR
def glocke(t,f,g=.1,d=.7):
    q=n(d);x=sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*k) for m,a,k in [(1,1,6),(2.01,.45,9),(3.02,.2,14),(4.2,.1,22)])*np.minimum(1,q/.003);put(x,t,g)
def bums(t,g=.2,f=120):
    q=n(.24);put(np.sin(2*np.pi*(f*q-f*.9*q*q))*np.exp(-q*20)+.35*lp(rng.normal(size=len(q)),1200)*np.exp(-q*60),t,g)
def whoosh(t,d=.4,g=.07):
    q=n(d);put(hp(lp(rng.normal(size=len(q)),2400),300)*np.sin(np.pi*q/d)**2,t,g)
def papier(t,d=.1,g=.06):
    q=n(d);put(hp(lp(rng.normal(size=len(q)),6500),1500)*np.exp(-q*24)*(.4+.6*(rng.random(len(q)//240+1).repeat(240)[:len(q)])),t,g)
def muenze(t,g=.06,f=3100):
    q=n(.3);put(sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*k) for m,a,k in [(1,1,18),(1.48,.7,22),(2.3,.4,30)])*np.minimum(1,q/.001),t,g)
def sofa(t,g=.16):
    q=n(.45);put(lp(rng.normal(size=len(q)),420)*np.exp(-q*9)*np.minimum(1,q/.02)+.25*np.sin(2*np.pi*(95*q-60*q*q))*np.exp(-q*12),t,g)
def wachs(t,g=.05):
    q=n(.28);f=180+260*q/.28;put(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*q/.28)**2,t,g); papier(t,.18,g*.8)
# 1
whoosh(w(1,5)+.05,.45,.05)
# 2 Klingel: in den Sprechpausen
k0=V['2']-.34; glocke(k0,1320,.3,.34); glocke(k0+.17,1047,.27,.5)
t0=w(2,2)+.12; glocke(we(2,2)+.02,1320,.13,.3); whoosh(t0+.15,.5,.05); bums(w(2,14)+.28,.1,90)
# 3 Münzen nach dem Betrag leise
for i in range(3): muenze(w(3,3)+.45+.3*i,.022,[2500,3000,3500][i])
papier(w(3,9)+.5,.2,.04)
# 4
for i in range(5): bums(V['4']-.1+.15*i,.035,160)
sofa(w(4,5)+.25,.1)
a=w(4,0)+.3;dur=V['5']-.3-a-.3
for k in range(3,30):
    papier(a+dur*((k-2)/27.99)**.5,.05,.022)
whoosh(V['5']-.3,.45,.06)
fr=V['5']+.2
for i in range(4): papier(fr+i*.36+.32,.09,.04); wachs(fr+i*.36+.34,.018)
whoosh(V['6']-.28,.45,.06); wachs(w(6,3)+.1,.02); sofa(w(6,6)+.55,.08)
for t,g in ((V['7'],.03),(w(7,2),.03),(w(7,4)+.35,.04)): wachs(t,g)
bums(we(7,4)+.05,.16,80); whoosh(w(7,7)-.1,.4,.04)
# 8
whoosh(w(8,1)-.1,1.0,.09); q=n(.9); put(np.sin(2*np.pi*np.cumsum(260+300*(q/.9)**2)/SR)*np.sin(np.pi*q/.9)**2,w(8,1)-.1,.02)
bums(we(8,4)+.05,.09,200)
for i in range(5): muenze(w(8,9)+.4+i*.3,.022,2400+i*180)
# 9
whoosh(V['9']-.3,.5,.06)
for i in range(18): bums(w(9,1)+(w(9,6)-w(9,1))*i/17+.11,.022+.001*i,230+i*12)
bums(we(9,11)+.03,.07,90); whoosh(V['10']-.25,.5,.06)
# 10 drei Klingeltöne, vor dem Buchstaben und leise
for k,f in ((9,1047),(11,1175),(14,1320)): glocke(w(10,k)-(.25 if k==9 else .4),f,.014,.25)
papier(V['11']-.05,.12,.05); f0=T['f0']
for i,f in enumerate((1047,1175,1320)): glocke(f0+.1+i*.35,f,.06,.6)
glocke(f0+1.3,1320,.04,.35); glocke(f0+1.47,1047,.045,.55)
mix=mix[:int(D*SR)]
raum=lp(rng.normal(size=len(mix)),320);raum=raum/raum.std()*.002;f=SR//4;raum[:f]*=np.linspace(0,1,f)
mix=mix+raum; f=int(.12*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.clip(mix,-.9,.9)
with wave.open('../assets/sfx.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype('<i2').tobytes())

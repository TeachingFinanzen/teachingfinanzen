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
def stempel(t,g=.16): bums(t,g,150); papier(t,.07,g*.35)
def riss(t,g=.07):
    q=n(.3);put(hp(lp(rng.normal(size=len(q)),7000),900)*(.3+.7*(rng.random(len(q)//400+1).repeat(400)[:len(q)]))*np.minimum(1,q/.02)*np.exp(-q*9),t,g)
def klack(t,g=.02): papier(t,.03,g)
c=lambda k:V[str(k)]
wisch=lambda t:whoosh(t,.5,.06)
# 1 und 2 Saal
papier(w(1,2)+.3,.1,.03); papier(we(1,6),.1,.04); bums(we(1,9)+.08,.12,80); whoosh(c(2)-.2,.45,.045); whoosh(w(2,9)-.4,.55,.06); bums(we(2,13)+.05,.1,80)
# 3 Plakate: Stempel sitzt direkt vor dem Wort
wisch(c(3)-.4); stempel(w(3,4)-.02-.06,.13); whoosh(w(3,5)-.3,.4,.045); stempel(w(3,9)-.08,.13)
# 4 Abreißen
wisch(c(4)-.3); riss(w(4,6)+.1,.03); papier(w(4,10)+.35,.12,.05)
# 5 und 6 Kartenregen
k5=c(5)-.1;e5=w(5,5)+.55
for m in range(11): papier(k5+(e5-k5)*m/10+.28,.05,.025)
k6=c(6)-.15;e6=w(6,3)+.55
for m in range(24): papier(k6+(e6-k6)*m/23+.24,.05,.02+.0005*m)
bums(we(6,3)+.06,.15,75); wisch(w(6,4)-.42)
for i in range(3): papier(w(6,4)+.1+i*.5,.06,.018)
# 7 Häuser
wisch(c(7)-.3)
for i,f in enumerate((700,784,880,988,660)): glocke(w(7,0)+.12+i*.27,f,.018 if i<4 else .04,.3)
whoosh(w(7,4)-.05,.8,.035)
# 8 Projektor rattert leise
wisch(c(8)-.38); t=c(8)-.1
while t<c(9)-.3: klack(t,.011); t+=.083
# 9 Tür
wisch(c(9)-.38); glocke(we(9,3)+.0,880,.03,.5); whoosh(w(9,3)+.15,.5,.04)
# 10 Leuchtreklame
wisch(c(10)-.42)
for k,f in ((12,1047),(14,1175),(17,1320)): glocke(w(10,k)-.24,f,.016,.25)
papier(c(11)-.05,.12,.05)
# 12 Klick und Schlussklang
klack(w(12,2)+.15,.05); z=we(12,5)
for i,f in enumerate((1047,1320,1568)): glocke(z+.12+i*.13,f,.06,.7)
mix=mix[:int(D*SR)]
raum=lp(rng.normal(size=len(mix)),320);raum=raum/raum.std()*.002;f=SR//4;raum[:f]*=np.linspace(0,1,f)
mix=mix+raum; f=int(.12*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.clip(mix,-.9,.9)
with wave.open('../assets/sfx.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype('<i2').tobytes())

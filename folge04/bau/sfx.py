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
def blubb(t,g=.03,f=420):
    q=n(.12);ff=f+900*q/.12;put(np.sin(2*np.pi*np.cumsum(ff)/SR)*np.sin(np.pi*q/.12)**2,t,g)
def platsch(t,g=.07):
    q=n(.55);put(lp(hp(rng.normal(size=len(q)),350),2600)*np.exp(-q*8)*np.minimum(1,q/.015),t,g)
# 1 Köder
for i,t in enumerate((.25,.9,1.5)): blubb(t,.02,380+60*i)
bums(we(1,9)+.05,.13,80); papier(we(1,8),.08,.03)
# 2 Boot
whoosh(c(2)-.2,.8,.06); platsch(c(2)+.25,.045); bums(we(2,7)+.05,.09,90)
# 3 Karten an der Schnur
e3=we(3,12)+.1
for m in range(24): klack(c(3)+.25+(e3-.35-c(3)-.25)*(m/23)**.8,.02)
bums(e3+.03,.12,80)
# 4 und 5 Stand
wisch(c(4)-.35); platsch(c(4)-.3,.04); stempel(we(4,5)+.06,.07)
glocke(we(5,5)+.06,1320,.03,.35); papier(w(5,10)-.1,.1,.02); glocke(we(5,15)+.05,1175,.03,.35)
# 6 und 7
wisch(c(6)-.38); platsch(c(6)-.33,.04); bums(we(6,3)+.08,.1,110); glocke(we(6,9)+.05,1568,.035,.5)
wisch(c(7)-.38); platsch(c(7)-.33,.04); bums(we(7,8)+.05,.08,140)
# 8
wisch(c(8)-.38); platsch(c(8)-.33,.04); klack(w(8,7)-.05,.03); klack(w(8,11)-.03,.03); stempel(we(8,13)+.04,.09)
# 9
wisch(c(9)-.42); platsch(c(9)-.37,.04)
for k,f in ((17,1047),(19,1175),(22,1320)): glocke(w(9,k)-.24,f,.016,.25)
papier(c(10)-.05,.12,.05)
klack(we(11,1)+.1,.05); z=we(11,6)
for i,f in enumerate((1047,1320,1568)): glocke(z+.1+i*.13,f,.06,.7)
mix=mix[:int(D*SR)]
raum=lp(rng.normal(size=len(mix)),320);raum=raum/raum.std()*.002;f=SR//4;raum[:f]*=np.linspace(0,1,f)
mix=mix+raum; f=int(.12*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.clip(mix,-.9,.9)
with wave.open('../assets/sfx.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype('<i2').tobytes())

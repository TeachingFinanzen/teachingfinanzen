"""Selbst synthetisierte Geraeusche (numpy), eine Spur sfx.wav."""
import json,wave,numpy as np
T=json.load(open('takt.json'));V=T['V'];D=T['D'];w=lambda s,n:T['w'][str(s)][n][0]
SR=48000;rng=np.random.default_rng(7);mix=np.zeros(int(D*SR)+SR)
def lp(x,f):
    X=np.fft.rfft(x);fr=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(fr/f)**4)**.5,len(x))
def hp(x,f): return x-lp(x,f)
def put(x,t,g):
    i=int(t*SR);x=x/abs(x).max()*g;mix[i:i+len(x)]+=x[:len(mix)-i]
n=lambda d:np.arange(int(d*SR))/SR
def stempel(t,g=.34):
    q=n(.22);x=np.sin(2*np.pi*(150*q-160*q*q))*np.exp(-q*26)+.5*lp(rng.normal(size=len(q)),1800)*np.exp(-q*70);put(x,t,g)
def whoosh(t,d=.4,g=.12):
    q=n(d);x=hp(lp(rng.normal(size=len(q)),2600),350)*np.sin(np.pi*q/d)**2;put(x,t,g)
def papier(t,d=.12,g=.12):
    q=n(d);x=hp(lp(rng.normal(size=len(q)),6500),1500)*np.exp(-q*22)*(.4+.6*(rng.random(len(q)//240+1).repeat(240)[:len(q)]));put(x,t,g)
def piep(t,g=.07):
    q=n(.085);x=(np.sin(2*np.pi*1850*q)+.2*np.sin(2*np.pi*3700*q))*np.minimum(1,np.minimum(q,.085-q)/.006);put(x,t,g)
def drucker(t,d,g=.08):
    for k in range(int(d/.07)): papier(t+k*.07,.05,g)
for k in range(5): papier(.2+k*.5,.12,.11)
stempel(V['2']+.12,.3)
q=n(.5);put(np.sin(2*np.pi*(190*q-130*q*q))*np.exp(-q*5),T['w']['2'][2][1]-.04,.13)
whoosh(V['3']-.16,.5);stempel(w(3,4)+.06);papier(w(3,9)+.75,.2,.04)
whoosh(V['4']-.1,.4,.09);stempel(w(4,4)+.06)
whoosh(V['5']-.2,.4,.12)
for k in range(11): papier(w(5,1)+.1+k*(w(5,4)+.2-w(5,1))/11,.08,.1)
stempel(w(5,8)-.02,.2)
whoosh(V['6']-.14,.42,.13)
for t in (w(6,2),w(6,3)+.25,w(6,4)+.2): piep(t)
drucker(w(6,5),.5,.025);drucker(w(6,9)+.8,.5,.05)
whoosh(V['7']-.2,.45,.12)
for t in (w(7,4)+.25,w(7,11)): piep(t,.055)
whoosh(V['8']-.2,.55,.12);drucker(w(8,1),.16);drucker(w(8,2)+.1,.16);stempel(w(8,9)+.2,.18)
whoosh(V['9']-.3,.5,.12)
stempel(w(9,7)+.28,.18);stempel(w(9,9)+.02,.3)
whoosh(V['10']-.1,.45,.1)
for k in (6,9,12): papier(w(10,k)-.1,.16,.15)
mix=mix[:int(D*SR)]
raum=lp(rng.normal(size=len(mix)),320);raum=raum/raum.std()*.0022;f=SR//4;raum[:f]*=np.linspace(0,1,f);raum[-f:]*=np.linspace(1,0,f)
mix=np.clip(mix+raum,-.9,.9)
with wave.open('../assets/sfx.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype('<i2').tobytes())

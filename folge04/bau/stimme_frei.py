"""Freie Stimme (Coqui Thorsten VITS): WAV je Satz plus Wortzeiten aus den Modelldauern. Mehrere Aufnahmen, beste per Spracherkennung."""
import json,sys,re,subprocess,difflib,warnings,torch,numpy as np,soundfile as sf
warnings.filterwarnings('ignore')
from TTS.utils.synthesizer import Synthesizer
d='/home/claude/kanal/werkzeuge/stimmen/coqui-thorsten-vits/'
syn=Synthesizer(tts_checkpoint=d+'model_file.pth',tts_config_path=d+'config.json',use_cuda=False); m=syn.tts_model; m.eval(); tk=m.tokenizer; SR=22050
_ph=tk.phonemizer.phonemize
tk.phonemizer.phonemize=lambda *a,**k:_ph(*a,**k).replace('bəh','beː').replace('ʔa,','ʔaː,').replace('taːk ʔa','taːk ʔaː').replace('ʔaːː','ʔaː').replace('ʃtʁeːamɪŋ','ʃtʁiːmɪŋ').replace('ʔapoːs','ʔaboːs').replace('ʁaeːzst','ʁaeːst').replace('kaszɛnbɔŋ','kasənbɔŋ').replace('bəʔiːdəs','baɪdəs').replace('zɛçsʊ','zɛksʊ')
_p2=tk.phonemizer.phonemize
import re as _re
tk.phonemizer.phonemize=lambda *a,**k:_re.sub(r'ʃtɪl+\S*?ɡɛndə','ʃtɪlʃvaeːɡəndə',_p2(*a,**k))  # Buchstaben A und B lang sprechen
A=subprocess.Popen(['/home/claude/kanal/werkzeuge/piper-venv/bin/python','-c','''
import sys
exec(open("asr.py").read().split("if len(sys.argv)")[0])
print("ok",flush=True)
for l in sys.stdin: print("T:"+h(l.strip()),flush=True)
'''],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
def asr(f):
    A.stdin.write(f+'\n');A.stdin.flush()
    while True:
        l=A.stdout.readline()
        if l.startswith('T:'): return l[2:].strip()
def sp(text,ls):
    ids=tk.text_to_ids(text,language=None); m.length_scale=ls; m.noise_scale=.5; m.inference_noise_scale=.5; m.inference_noise_scale_dp=.6
    with torch.no_grad(): o=m.inference(torch.LongTensor(ids)[None])
    a=o['model_outputs'][0,0].numpy(); du=o['durations'][0,0].numpy()
    ch=[tk.characters.id_to_char(i) for i in ids]; pos=0;cur=None;ws=[]
    f=len(a)/max(1,du.sum())
    for c,n in zip(ch,du):
        n=n*f
        if c==' ':
            if cur: ws.append(cur);cur=None
        elif c not in ('<BLNK>','<PAD>','.',',','?',':','!',';'):
            if cur is None: cur=[pos,pos]
            cur[1]=pos+n
        pos+=n
    if cur: ws.append(cur)
    i=np.where(np.abs(a)>.012)[0]; lo=max(0,i[0]-int(.02*SR)); hi=min(len(a),i[-1]+int(.05*SR))
    return a[lo:hi].copy(),[[max(0,(x-lo)/SR),min((y-lo)/SR,(hi-lo)/SR)] for x,y in ws],''.join(c for c in ch if c not in('<BLNK>','<PAD>'))
Z={'01': 'dieses handy kostet einen euro am ende zahlst du 1153', '02': 'denn der eine euro ist nur der köder', '03': 'an der schnur hängt ein vertrag 48 euro im monat zwei jahre lang', '04': 'und wenn du beides getrennt kaufst', '05': 'das handy allein kostet 646 euro dazu kommt ein kleiner tarif für neun euro im monat', '06': 'das macht zusammen 862 du sparst also fast 300 euro', '07': 'im schnitt ist getrennt kaufen rund ein viertel günstiger', '08': 'schau deshalb immer auf die gesamtkosten den preis am anfang und alle monate zusammen', '09': 'und ein handy für 0 euro mit 25 euro im monat was zahlst du in zwei jahren a 300 b 600 oder c 900 euro', '10': 'schreib deinen tipp in die kommentare', '11': 'und abonnier bevor der nächste köder kommt'}
norm=lambda t:' '.join(re.sub(r'[^\wäöüß ]','',t.lower().replace('.','').replace('bong','bon').replace('genau so','genauso').replace('tausend euro','1000 euro').replace('8 euro','acht euro').replace(' 5 ',' fünf ').replace('achtzehnmal','18 mal').replace('18mal','18 mal').replace('hundertfünfundvierzig','145').replace('12 euro','zwölf euro').replace('fünfzehnhundert','1500').replace('€',' euro').replace('null euro','0 euro').replace('elfhundertdreiundfünfzig','1153').replace('sechshundertsechsundvierzig','646').replace('achthundertzweiundsechzig','862').replace('9 euro','neun euro').replace('2 jahre','zwei jahre').replace('fünfundzwanzig','25').replace('dreihundert','300').replace('sechshundert','600').replace('neunhundert','900').replace('1 euro','einen euro').replace('3 jahren','drei jahren').replace('3 abos','drei abos').replace('2 jahren','zwei jahren').replace('5 euro','fünf euro').replace('hundertdreiundvierzig','143').replace('vierhundertfünfundfünfzig','455').replace('dreihundertsechzig','360').replace('hundertachtzig','180').replace('hundertzwanzig','120').replace('dreiundsiebzig','73').replace('siebenundsechzig','67').replace('dreiundneunzig','93').replace('vierzig','40').replace('siebenundzwanzig','27').replace('achtundvierzig','48').replace('siebenundneunzig','97').replace('dreiundfünfzig','53').replace('achtzig','80')).split())
S=json.load(open('saetze_frei.json')); out=json.load(open('zeiten.json'))
for k,s in S.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    best=None
    for v in range(16):
        parts=[];w=[];t=0;ph=[]
        for text,pause,ls in s:
            a,ws,p=sp(text,ls); w+=[[round(t+x,3),round(t+y,3)] for x,y in ws]; ph.append(p)
            f=int(.008*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); parts+=[a,np.zeros(int(pause*SR),np.float32)]; t+=len(a)/SR+int(pause*SR)/SR
        full=np.concatenate(parts[:-1]); sf.write('/tmp/r.wav',full/abs(full).max()*.9,SR); h=asr('/tmp/r.wav'); n=len(' '.join(x[0] for x in s).split())
        q=difflib.SequenceMatcher(None,norm(h),Z[k]).ratio()
        if k=='09':  # Buchstaben auch ohne den ersten Satz prüfen
            sf.write('/tmp/r2.wav',np.concatenate([np.zeros(SR//2,np.float32)]+parts[2:-1])*.8,SR); h2=asr('/tmp/r2.wav'); print('#',v,h2,flush=True); q-=.1*(', B' not in h2 and ' B ' not in h2)
        if len(w)!=n: q-=1
        if best is None or q>best[0]: best=(q,h,full,w,n,ph)
        if q>.995 or (k=='09' and q>.95 and v>4): break
    q,h,full,w,n,ph=best; sf.write('/tmp/r.wav',full/abs(full).max()*.9,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/r.wav','-af','highpass=f=70,ebur128','-f','null','-'],capture_output=True,text=True).stderr; g=-16-float(r.rsplit('I:',1)[1].split()[0])
    subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/r.wav','-af',f'highpass=f=70,volume={g}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=2:release=60,aresample=48000','-ar','48000','-ac','1',f'../assets/satz{k}.wav'],check=True)
    out[k]={'dauer':round(len(full)/SR,3),'woerter':w,'n':n,'ok':len(w)==n}; print('##',k,round(q,3),v+1,out[k]['dauer'],n,len(w),h,'|',' / '.join(ph),flush=True)
json.dump(out,open('zeiten.json','w'),indent=0); print('## Summe',sum(o['dauer'] for o in out.values()))

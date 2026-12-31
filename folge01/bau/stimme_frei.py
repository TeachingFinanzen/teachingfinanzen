"""Freie Stimme (Coqui Thorsten VITS): WAV je Satz plus Wortzeiten aus den Modelldauern. Mehrere Aufnahmen, beste per Spracherkennung."""
import json,sys,re,subprocess,difflib,warnings,torch,numpy as np,soundfile as sf
warnings.filterwarnings('ignore')
from TTS.utils.synthesizer import Synthesizer
d='/home/claude/kanal/werkzeuge/stimmen/coqui-thorsten-vits/'
syn=Synthesizer(tts_checkpoint=d+'model_file.pth',tts_config_path=d+'config.json',use_cuda=False); m=syn.tts_model; m.eval(); tk=m.tokenizer; SR=22050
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
Z={"01":"was passiert wenn 10000 euro fünf jahre unter deinem bett liegen","02":"niemand war dran aber es fehlen fast 1800 euro","03":"der erste verdächtige ein einbrecher nein denn auf dem karton liegt dicker staub","04":"der zweite verdächtige das bist du auch nicht du hattest den karton schon lange vergessen","05":"also zählst du nach 10000 euro jeder schein ist noch da","06":"dann gehst du einkaufen und dort wartet schon der kassenbon","07":"ein einkauf für 100 euro kostet fünf jahre später im schnitt fast 122 euro","08":"für deine 10000 euro bekommst du also nur noch so viel wie früher für 8200","09":"im haus war nie ein dieb der täter heißt inflation","10":"und was passiert auf einem konto ohne zinsen fehlt dir dort a weniger b genauso viel oder c mehr"}
norm=lambda t:' '.join(re.sub(r'[^\wäöüß ]','',t.lower().replace('.','').replace('bong','bon').replace('genau so','genauso').replace(' 5 ',' fünf ')).split())
S=json.load(open('saetze_frei.json')); out=json.load(open('zeiten.json'))
for k,s in S.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    best=None
    for v in range(12):
        parts=[];w=[];t=0;ph=[]
        for text,pause,ls in s:
            a,ws,p=sp(text,ls); w+=[[round(t+x,3),round(t+y,3)] for x,y in ws]; ph.append(p)
            f=int(.008*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); parts+=[a,np.zeros(int(pause*SR),np.float32)]; t+=len(a)/SR+int(pause*SR)/SR
        full=np.concatenate(parts[:-1]); sf.write('/tmp/r.wav',full/abs(full).max()*.9,SR); h=asr('/tmp/r.wav'); n=len(' '.join(x[0] for x in s).split())
        q=difflib.SequenceMatcher(None,norm(h),Z[k]).ratio()
        if len(w)!=n: q-=1
        if best is None or q>best[0]: best=(q,h,full,w,n,ph)
        if q>.995: break
    q,h,full,w,n,ph=best; sf.write('/tmp/r.wav',full/abs(full).max()*.9,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/r.wav','-af','highpass=f=70,ebur128','-f','null','-'],capture_output=True,text=True).stderr; g=-16-float(r.rsplit('I:',1)[1].split()[0])
    subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/r.wav','-af',f'highpass=f=70,volume={g}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=2:release=60,aresample=48000','-ar','48000','-ac','1',f'../assets/satz{k}.wav'],check=True)
    out[k]={'dauer':round(len(full)/SR,3),'woerter':w,'n':n,'ok':len(w)==n}; print('##',k,round(q,3),v+1,out[k]['dauer'],n,len(w),h,'|',' / '.join(ph),flush=True)
json.dump(out,open('zeiten.json','w'),indent=0); print('## Summe',sum(o['dauer'] for o in out.values()))

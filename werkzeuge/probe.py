import json,sys
from TTS.utils.synthesizer import Synthesizer
d='/home/claude/kanal/werkzeuge/stimmen/coqui-thorsten-vits/'
s=Synthesizer(tts_checkpoint=d+'model_file.pth',tts_config_path=d+'config.json',use_cuda=False)
S=json.load(open('/home/claude/kanal/folge01/bau/saetze.json'))
import numpy as np,soundfile as sf
for k,v in S.items():
    p=[]
    for t,pause,_ in v:
        t=t.replace('Kassenbong','Kassenbon'); p+=[np.array(s.tts(t,split_sentences=False),dtype=np.float32),np.zeros(int(22050*(pause or .3)),np.float32)]
    sf.write(f'/tmp/cq/n{k}.wav',np.concatenate(p),22050)

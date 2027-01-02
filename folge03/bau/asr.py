import sys,wave,subprocess,numpy as np,sherpa_onnx
m='/tmp/asr/m/sherpa-onnx-whisper-small/small-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',language='de',num_threads=4)
def h(f,ss=0,d=28):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    s=r.create_stream();s.accept_waveform(16000,np.frombuffer(b,np.float32));r.decode_stream(s);return s.result.text
if len(sys.argv)>1:
    for a in (0,14,28): print(a,h(sys.argv[1],a,15.5))
else:
    for i in range(1,13): print(i,h(f'../assets/satz{i:02d}.wav'))

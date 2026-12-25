import sys,glob,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8",cpu_threads=4)
for f in sorted(glob.glob(sys.argv[1]+"/*.wav")):
    s,_=m.transcribe(np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(np.float32)/32768,language="fr",vad_filter=True,beam_size=1)
    print(f[-8:-4],[(round(x.start,1),round(x.end,1),x.text) for x in s],flush=True)

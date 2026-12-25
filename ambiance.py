import os,subprocess,glob,numpy as np,sys
A=[("7260",0,3.0),("7276",.1,1.3),("7275",.3,1.4),("7275",1.8,2.7),("7273",15.6,3.1),("7275",4.6,2.9),("7253",0,2.9),("7256",.1,1.5),("7257",.7,2.5),("7259",3.7,1.6),("7261",.9,1.4),("7268",.4,1.6),("7269",3.6,1.7),("7260",2.9,1.7),("7257",15.4,2.4),("7260",1.8,3.2)]
R=48000;X=.2;T=sum(a[2] for a in A);out=np.zeros((int((T+1)*R),2));t=0
for id,s,d in A:
    f=glob.glob(os.environ.get("RUSHES","rushes")+f"/*IMG_{id}.*")[0]
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(s),"-t",str(d+X),"-i",f,"-map","0:a:0","-af","highpass=f=90","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True,check=True).stdout
    a=np.frombuffer(p,np.float32).reshape(-1,2).copy();db=20*np.log10(np.sqrt((a**2).mean())+1e-9)
    a*=10**(min(-33-db,8)/20);n=int(X*R);r=np.linspace(0,1,n)[:,None]
    a[:n]*=r**.5;a[-n:]*=r[::-1]**.5
    i=int(t*R);e=min(len(out),i+len(a));out[i:e]+=a[:e-i];t+=d
out=out[:int(T*R)];n=int(.6*R);out[-n:]*=np.linspace(1,0,n)[:,None]
out=np.clip(out,-.18,.18)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(R),"-ac","2","-i","-","build/amb.wav"],input=out.astype(np.float32).tobytes(),check=True);print(T)

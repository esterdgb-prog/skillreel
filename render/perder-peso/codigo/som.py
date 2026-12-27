"""aproxima a voz da abertura (timbre + volume) da voz da segunda parte e nivela os trechos"""
import numpy as np
from scipy.io import wavfile
from scipy.signal import stft,firwin2,fftconvolve,butter,sosfiltfilt
from scipy.ndimage import gaussian_filter1d
import subprocess
subprocess.run('ffmpeg -v error -y -i v.bin -ar 48000 -c:a pcm_f32le st.wav',shell=True,check=True)
sr,x=wavfile.read('st.wav');J=133/30;j=int(J*sr);f=np.fft.rfftfreq(4096,1/sr)
bp=butter(4,[180,3800],'band',fs=sr,output='sos')
def espectro(y):
    _,t,Z=stft(y.mean(1),sr,nperseg=4096);P=np.abs(Z)**2;e=P[(f>180)&(f<3800)].sum(0);P=P[:,e>np.quantile(e,.5)];return P.mean(1)
def suave(P):   # 1/2 oitava
    o=np.logspace(np.log10(60),np.log10(16000),160);return o,10*np.log10(np.array([P[(f>=c/1.19)&(f<=c*1.19)].mean() for c in o])+1e-14)
o,A=suave(espectro(x[int(.05*sr):j-int(.05*sr)]));_,B=suave(np.mean([espectro(x[int(a*sr):int(b*sr)]) for a,b in((5.3,14),(17.3,23),(23,34.5),(35,43))],0))
d=B-A;d-=np.average(d[(o>250)&(o<1000)])
g=np.where(o<200,0,d);g=np.where(o>3200,np.interp(np.log(o),np.log([3200,7000]),[4.5,-3]),g);g=np.clip(gaussian_filter1d(np.clip(g,-5,9),5),-5,8)
print('timbre dB:',{int(k):round(float(np.interp(k,o,g)),1) for k in(100,200,300,500,700,1000,1500,2000,3000,4000,6000,10000)})
h=firwin2(4097,np.r_[0,o,sr/2]/(sr/2),10**(np.r_[0,g,g[-1]]/20))
y=x.copy();a=np.pad(x[:j],((2048,2048),(0,0)));y[:j]=np.stack([fftconvolve(a[:,c],h,'same') for c in range(x.shape[1])],1)[2048:2048+j]
def nivel(s):
    v=sosfiltfilt(bp,s.mean(1));w=int(.05*sr);r=np.sqrt((v[:len(v)//w*w].reshape(-1,w)**2).mean(1));return 20*np.log10(np.sqrt((r[r>np.quantile(r,.4)]**2).mean()))
C=[0,J,7.73,10.63,14.07,17.93,22.95,25.37,31.33,34.67,40.2,len(x)/sr];N=[nivel(y[int(p*sr):int(q*sr)]) for p,q in zip(C,C[1:])]
alvo=np.median(N[1:])+.8;G=[np.clip(alvo-n,-3,9 if k==0 else 3) for k,n in enumerate(N)];G=[G[0]]+[v*.7 for v in G[1:]]
print('voz por trecho antes',np.round([nivel(x[:j])]+N[1:],1),'\nganho',np.round(G,1))
e=np.zeros(len(x));
for p,q,v in zip(C,C[1:],G):e[int(p*sr):int(q*sr)]=v
r=e.copy();r[j:]=gaussian_filter1d(np.r_[np.full(sr,e[j]),e[j:]][::48],120).repeat(48)[sr:][:len(e)-j] if 1 else e[j:]
n=int(.012*sr);r[j-n:j]=np.linspace(e[0],r[j],n)
y=y*10**(r[:,None]/20);print('depois',np.round([nivel(y[int(p*sr):int(q*sr)]) for p,q in zip(C,C[1:])],1))
wavfile.write('s1.wav',sr,y.astype(np.float32))

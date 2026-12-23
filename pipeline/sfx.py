import numpy as np,wave
sr=44100;o=np.zeros(int(22.7*sr))
def add(t,x):i=int(t*sr);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]
def tone(f,d,dec,v):t=np.arange(int(d*sr))/sr;return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
for t in [.35,1.55,5.8,6.6,9.48,10.67,12]:add(t,tone(700,.12,35,.18))
for t in [4.72,8.0,13.18,15.9,19.68]:
    n=int(.3*sr);x=np.convolve(np.random.default_rng(1).standard_normal(n),np.ones(12)/12,'same');add(t,x*np.sin(np.linspace(0,np.pi,n))**2*.22)
for f in [1047,1568]:add(18.3,tone(f,.8,6,.12))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

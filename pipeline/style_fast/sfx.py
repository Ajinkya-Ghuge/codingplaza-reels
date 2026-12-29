import numpy as np,wave
sr=44100;N=int(1376/30*sr);o=np.zeros(N);rng=np.random.default_rng(5);SP=1.33
def add(t,x):
    i=int(t/SP*sr);n=min(len(x),N-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
def boom(v):x=T(.6);return v*np.sin(2*np.pi*(50*x+2.5*(1-np.exp(-x*20))))*np.exp(-x*7)
for b in [5.2,12.9,17.7,21.25,26.4,30.75,34.85,39.4,42.9,48,55.15]:
    n=int(.35*sr);add(b-.22,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3);add(b,boom(.22))
for t in [0,3.1,4.2,16,18.9,58.1]:add(t,boom(.55))
for a,b in [(1,3),(31.2,32.3),(27.4,28.7),(55.9,56.4)]:
    for t in np.arange(a,b,.09):add(t,.08*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
for t in [7.4,7.85,8.3,8.75,10,10.45,10.9,11.35,14,14.6,23.6,24.4,25.3,36.6,36.8,50.6,51.3,52,57.3]:add(t,tone(760,.12,32,.15))
for t in [32.5,16.05]:add(t,tone(180,.35,8,.3))
for t in [3.6,33.45,37.2,58.5]:
    for f in [1047,1568]:add(t,tone(f,.6,7,.09))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

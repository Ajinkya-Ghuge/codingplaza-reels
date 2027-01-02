import numpy as np,wave
sr=44100;N=int(1137/30*sr);o=np.zeros(N);rng=np.random.default_rng(5);SP=1.25
def add(t,x):
    i=int(t/SP*sr);n=min(len(x),N-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
def boom(v):x=T(.6);return v*np.sin(2*np.pi*(50*x+2.5*(1-np.exp(-x*20))))*np.exp(-x*7)
for b in [3.4,7.48,11.35,16.66,21.22,27.38,31.14,34.7,36.42,41.62]:
    n=int(.35*sr);add(b-.22,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3);add(b,boom(.22))
for t in [0,3.44,6.35,9.25,15,19.9,30.4,33.75,44.75]:add(t,boom(.55))
for i in range(20):add(17.2+i*.08,tone(450+i*30,.07,45,.09))
for i in range(25):add(i*.045,.07*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
for t in [2.1,12.2,14.6,21.9,23.85,24.8,25.5,26,28.2,32,32.45,32.9,38.25,38.95,39.8,43.3]:add(t,tone(760,.12,32,.15))
for f in [1047,1568]:add(44.5,tone(f,.6,7,.1))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

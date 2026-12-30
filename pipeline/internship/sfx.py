import numpy as np,wave
sr=44100;N=int(1130/30*sr);o=np.zeros(N);rng=np.random.default_rng(5);SP=1.2
def add(t,x):
    i=int(t/SP*sr);n=min(len(x),N-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
def boom(v):x=T(.6);return v*np.sin(2*np.pi*(50*x+2.5*(1-np.exp(-x*20))))*np.exp(-x*7)
for b in [4.92,10.6,12.6,16.6,20,23.65,28,30.7,34.3,39.6]:
    n=int(.35*sr);add(b-.22,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3);add(b,boom(.22))
for t in [0,2.12,7.44,11.4,30.75,33.4,42.8]:add(t,boom(.55))
for i in range(14):add(6.5+i*.13,tone(420+i*35,.08,45,.11))
for t in [1.56,3.5,9.3,15.72,18.9,21.6,21.95,22.3,24.5,25.6,27,29.85,32.2,36.5,37.5,38.3,41.4]:add(t,tone(760,.12,32,.15))
for k in range(6):add(40.2+k*.12,.1*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
for f in [1047,1568]:add(42.6,tone(f,.6,7,.1))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

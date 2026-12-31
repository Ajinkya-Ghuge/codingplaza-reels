import numpy as np,wave
sr=44100;N=int(1130/30*sr);o=np.zeros(N);rng=np.random.default_rng(5);SP=1.2
def add(t,x):
    i=int(t/SP*sr);n=min(len(x),N-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
def boom(v):x=T(.6);return v*np.sin(2*np.pi*(50*x+2.5*(1-np.exp(-x*20))))*np.exp(-x*7)
for b in [3.78,8.4,13.45,16.35,20.45,23.22,26.98,30.55,34,39.7]:
    n=int(.35*sr);add(b-.22,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3);add(b,boom(.22))
for t in [0,1.52,3.8,7.36,13.5,32.7,42.6]:add(t,boom(.55))
for t in [1.55,2.0,3.85,4.4,4.7]:add(t,.16*rng.standard_normal(22000)*np.exp(-np.arange(22000)/5000))
for i in range(6):add(8.6+i*.6,tone(520,.1,40,.14))
for i in range(12):add(14.6+i*.08,tone(500+i*50,.08,45,.1))
for t in [17.9,18.9,21.76,22.36,24.6,25.35,26.2,28.55,29.5,37.2,37.9,38.6,41.2]:add(t,tone(760,.12,32,.15))
for f in [1047,1568]:add(42.4,tone(f,.6,7,.1))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

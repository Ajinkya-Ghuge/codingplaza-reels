import numpy as np,wave
sr=44100;N=int(1262/30*sr);o=np.zeros(N);rng=np.random.default_rng(3);SP=1.22
def add(t,x):
    i=int(t/SP*sr);n=min(len(x),N-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
for b in [7.32,10.56,19.36,26.92,36.08,43.48,47.76]:
    n=int(.3*sr);add(b-.18,np.convolve(rng.standard_normal(n),np.ones(10)/10,'same')*np.sin(np.linspace(0,np.pi,n))**2*.28)
for t in [1.32,2.95,3.3,3.65,4,8.8,9.05,9.3,9.55,11.4,14.2,14.6,21.36,21.76,22.16,29.2,30,30.96,38.04,39.5,45.5,46.1,46.7]:add(t,tone(740,.12,32,.14))
for t in [5.84,7.32,31.76,42.48,42.88,50.9]:add(t,tone(75,.4,10,.4))
for t in [15.7,48.9]:add(t,tone(2200,.05,90,.2))
for i in range(36):add(23.8+i*.055,.07*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
for f in [1047,1568]:add(49.1,tone(f,.6,7,.1))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

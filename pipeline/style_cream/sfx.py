import numpy as np,wave
sr=44100;o=np.zeros(32*sr);rng=np.random.default_rng(1)
def add(t,x):
    i=int(t*sr);n=min(len(x),len(o)-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
for i in range(int(32/.23)):
    t=i*.234
    if i%2==0:
        x=T(.14);add(t,.09*np.sin(2*np.pi*(45*x+2.2*(1-np.exp(-x*30))))*np.exp(-x*22))
    else:add(t,.022*rng.standard_normal(1500)*np.exp(-np.arange(1500)/300))
for b in [3.36,5.08,9.38,13.08,17.86,21.95,25.66,27.64]:
    n=int(.32*sr);add(b-.17,np.convolve(rng.standard_normal(n),np.ones(10)/10,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3)
for t in [.55,1,1.45,4.05,4.23,4.41,10,10.92,11.56,12.24,16.56,16.76,16.96,19.68,20.16,21.12,28,28.7]:add(t,tone(760,.12,32,.17))
for a in [5.8,6.52,7.2,8.36,13.84,14.4,15.36]:
    for k in range(10):add(a+k*.04,.08*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
add(2.24,tone(70,.5,9,.5))
for t in [23.32,23.9,24.4,24.96,25.2]:add(t,tone(1320,.25,14,.12))
for t in [25.75,26.05,26.35]:add(t,tone(980,.22,12,.16))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

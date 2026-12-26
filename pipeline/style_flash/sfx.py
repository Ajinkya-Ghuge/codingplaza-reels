import numpy as np,wave
sr=44100;o=np.zeros(28*sr);rng=np.random.default_rng(1)
def add(t,x):
    i=int(t*sr);n=min(len(x),len(o)-i)
    if n>0:o[i:i+n]+=x[:n]
def T(d):return np.arange(int(d*sr))/sr
def tone(f,d,dec,v):t=T(d);return v*np.sin(2*np.pi*f*t)*np.exp(-t*dec)
for i in range(int(28/.23)):
    t=i*.234
    if i%2==0:
        x=T(.14);add(t,.09*np.sin(2*np.pi*(45*x+2.2*(1-np.exp(-x*30))))*np.exp(-x*22))
    else:add(t,.022*rng.standard_normal(1500)*np.exp(-np.arange(1500)/300))
for b in [3.5,6.3,8.08,10.32,12.93,14.64,16.8,19.34]:
    n=int(.28*sr);add(b-.17,np.convolve(rng.standard_normal(n),np.ones(10)/10,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3)
for t in [1.96,5.0,6.32,7.16,21.36,23.84]:add(t,tone(720,.14,28,.2))
add(2.9,tone(65,.7,6,.6));add(2.9,.3*rng.standard_normal(20000)*np.exp(-np.arange(20000)/4000))
for k in range(14):add(3.55+k*.17,tone(500+k*40,.08,45,.12))
for k in range(7):add(22.85+k*.07,.12*rng.standard_normal(300)*np.exp(-np.arange(300)/60))
for f in [1047,1568]:add(23.84,tone(f,.6,7,.1))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())

import json,subprocess,numpy as np
L="""0.2 3.24 *50 jagah apply kiya, aur ek bhi *reply nahi?
3.44 3.96 *Ruko!
4.24 7.44 Dikkat shayad tum nahi, tumhara *resume hai!
7.52 8.88 *3rd aur *4th year wale,
8.96 11.28 ye *paanch *galtiyan abhi check karo.
11.4 14.08 Ek: do column wala *fancy design,
14.12 16.64 jise software theek se padh hi na paaye.
16.68 18.96 Do: skills me *bees naam,
19.0 21.2 par samjha *ek bhi nahi sakte.
21.24 23.64 Teen: *“Website banayi”, bas.
23.84 27.36 Kya banaya, kis se, kya fayda, *kuch nahi.
27.4 31.12 Chaar: project ka *link nahi, ya link khulta hi nahi.
31.16 34.64 Paanch: har company ko wahi *same resume.
34.76 36.4 *Aaj raat hi inhe theek karo.
36.44 38.16 Maine *resume *kit banayi hai,
38.2 41.6 template, checklist aur before-after examples ke saath.
41.64 43.2 Comment me *RESUME likho.
43.28 45.36 Aur haan, *follow karna mat bhoolna,
45.4 46.96 warna *DM nahi aayega!"""
out=[]
for l in L.split('\n'):
    a,z,t=l.split(' ',2);a=float(a);z=float(z);ws=t.split();tot=sum(len(w)+2 for w in ws);c=[];x=a
    for w in ws:
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":round(x,2)});x+=(z-a)*(len(w)+2)/tot
    out.append(c)
p=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(p[i:i+1000]**2))) for i in range(0,len(p),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,v/m),2) for v in e])))

import json,subprocess,numpy as np
L="""0.08 0.48 *Ruko!
0.96 3.76 Aaj *2026 ki *aakhri *raat hai.
3.8 6.72 Agle saal isi din haath me *offer *letter chahiye,
6.8 7.92 ya wahi *pachtawa?
8.48 11.28 Har saal hum bolte hain, *kal se pakka.
11.36 13.44 Aur wo kal kabhi *aata hi nahi.
13.48 16.12 Is baar bas *12 mahine ka ye *plan pakad lo.
16.4 17.84 *January se *March:
17.88 20.4 ek language aur *DSA ke basics.
20.48 21.68 *April se *June:
21.76 23.2 do *live projects.
23.24 24.48 *July se *September:
24.56 26.96 resume, *internship aur *referral.
27.0 28.48 *October se *December:
28.52 30.4 core subject aur *mock interview.
30.64 32.0 *Resolution mat banao,
32.08 33.68 roz ka *ek *ghanta banao.
34.08 37.12 Maine poora *2027 ka *planner banaya hai,
37.2 39.56 mahine ke hisaab se, *free link ke saath.
39.76 41.12 Comment me *PLAN likho.
41.2 43.2 Aur haan, *follow karna mat bhoolna,
43.24 44.7 warna *DM nahi aayega!"""
out=[]
for l in L.split('\n'):
    a,z,t=l.split(' ',2);a=float(a);z=float(z);ws=t.split();tot=sum(len(w)+2 for w in ws);c=[];x=a
    for w in ws:
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":round(x,2)});x+=(z-a)*(len(w)+2)/tot
    out.append(c)
p=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(p[i:i+1000]**2))) for i in range(0,len(p),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,v/m),2) for v in e])))

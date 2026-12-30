import json,subprocess,numpy as np
L="""0.08 2.64 *3rd *year ho aur abhi tak *internship nahi?
2.68 4.88 Toh ye reel *skip mat karna!
4.96 6.4 Sabse *badi *galti:
6.48 8.56 ek hi resume *100 jagah bhejna,
8.64 10.56 aur bas *intezaar karna.
10.64 12.56 Aaj se ye *paanch *kaam karo.
12.6 15.04 Pehla: ek mazboot *live project,
15.08 16.56 jiska *link khulta ho.
16.64 18.72 Doosra: *ek *page ka resume,
18.8 20.0 *role ke hisaab se.
20.04 22.56 Teesra: har hafte *10 application,
22.6 23.6 aur ek *tracker.
23.68 26.16 Chautha: *seniors ko chhota sa message,
26.2 28.0 apne kaam ke *link ke saath.
28.04 30.64 Paanchva: *7 din baad *follow *up.
30.72 32.8 Aur jo internship ke liye *paise maange,
32.84 34.24 usse *door raho!
34.32 36.4 Maine poori *internship *kit banayi hai,
36.48 39.6 email template, tracker aur *free sites ke saath.
39.64 41.36 Comment me *INTERN likho.
41.4 43.36 Aur haan, *follow karna mat bhoolna,
43.44 44.9 warna *DM nahi aayega!"""
out=[]
for l in L.split('\n'):
    a,z,t=l.split(' ',2);a=float(a);z=float(z);ws=t.split();tot=sum(len(w)+2 for w in ws);c=[];x=a
    for w in ws:
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":round(x,2)});x+=(z-a)*(len(w)+2)/tot
    out.append(c)
p=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(p[i:i+1000]**2))) for i in range(0,len(p),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,v/m),2) for v in e])))

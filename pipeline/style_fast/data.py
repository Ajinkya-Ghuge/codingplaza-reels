import json,subprocess,numpy as np
L="""0 .43 *Ruko!
.88 2.78 Jo code tum *3 *din me likhte ho,
3.08 4.8 *AI kuch *minute me likh sakta hai!
5.3 6.6 Toh company tumhe *kyun rakhe?
7.26 8.67 Ye sawaal *daraavna hai,
9.13 12.43 kyunki fresher wale kai aasaan kaam ab *AI kar raha hai.
13 15.72 Aur agar tum sirf tutorial dekhkar *copy kar rahe ho,
15.99 17.17 toh *khatra tumhe hi hai.
17.78 18.38 Ghabrao mat,
18.85 20.72 aaj se ye *paanch *kaam pakad lo.
21.31 21.59 *Pehla:
22.02 23.15 basics pakke karo.
23.56 26.07 *DSA, *DBMS aur *OS.
26.5 26.91 *Doosra:
27.38 28.58 AI se code likhwao,
28.84 30.31 par har *line khud samjho.
30.84 31.16 *Teesra:
31.64 33.09 uski *galti pakadna seekho,
33.41 34.43 yahi asli *skill hai.
34.94 35.29 *Chautha:
35.73 37.71 poora project banao aur *live daalo,
38.05 38.99 sirf clone nahi.
39.48 39.83 *Paanchva:
40.3 42.39 apna kaam bolkar *samjhana seekho.
42.97 43.54 Yaad rakho,
43.97 45.47 khatra sirf AI se nahi,
45.91 47.48 *AI *chalane *wale se bhi hai.
48.02 50.4 Maine ek *complete *roadmap banaya hai,
50.4 53.03 jisme *free tutorial playlist aur poori guide di hai,
53.33 54.64 taaki ye problem na aaye.
55.2 56.83 Comment me bas *AI likho.
57.29 57.64 Aur haan,
58.06 59.11 *follow karna mat bhoolna,
59.42 60.9 warna *DM nahi aayega!"""
out=[]
for l in L.split('\n'):
    a,z,t=l.split(' ',2);a=float(a);z=float(z);ws=t.split();tot=sum(len(w)+2 for w in ws);c=[];x=a
    for w in ws:
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":round(x,2)});x+=(z-a)*(len(w)+2)/tot
    out.append(c)
p=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(p[i:i+1000]**2))) for i in range(0,len(p),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,v/m),2) for v in e])))

import json,subprocess,numpy as np
S="0 .4 .56 .72 1.32 1.84 2.08 2.28 2.92 3.28 3.76 3.92 4.12 4.6 4.8 5.12 5.4 5.84 6.16 6.32 6.52 7.32 8.08 8.32 8.56 8.88 9.16 9.36 9.64 9.92 10.56 10.88 11.56 12.52 12.88 13.12 13.8 14.04 14.24 14.8 15.2 15.44 15.8 16.44 16.6 16.92 17.28 17.48 18.04 18.28 18.56 19.36 19.76 20.52 21.36 21.76 22.16 22.56 23 23.56 23.8 24.28 24.48 24.92 25.12 25.44 25.76 26.12 26.92 27.28 28.04 28.32 29.2 30 30.72 30.96 31.76 32.08 32.72 32.96 33.44 33.64 34.12 34.32 34.64 35.08 36.08 36.44 37.16 38.04 38.4 38.64 38.76 39.12 39.52 39.76 40.03 40.16 40.48 41.04 41.28 41.6 41.76 42.24 42.48 42.76 43.48 43.84 44.12 44.48 44.68 44.88 45.04 45.48 46.04 46.24 46.6 46.91 47.04 47.76 48.28 48.44 48.8 49.08 49.6 49.84 50.2 50.48 50.72"
S=list(map(float,S.split()))
G="*Fourth *year aa gaya.|*Placement sar par hai.|Dost taiyari kar rahe hain,|aur tumhe samajh nahi|kahan se *shuru karein?|*Ruko!|Bas ye *chaar *hafte|ka plan pakad lo.|Pehla hafta: *resume.|Sirf *ek *page,|aur do project|jinka *link khulta ho.|Jo skill samjha nahi sakte,|use *hata do.|Doosra hafta: *coding.|Purane *DSA sawaal|dobara karo,|aur *SQL me *JOIN|aur *GROUP *BY pakka karo.|Teesra hafta: *core *subject.|*OOPs, *DBMS aur *OS.|*Ratto *mat,|har topic ek example|ke saath bolkar samjhao.|Chautha hafta: *interview.|'Apne baare me batao'|ka *ek *minute ka jawab banao,|aur dost ke saath|do *mock do.|Maine poori *interview *kit|bana di hai,|template aur sample jawab|ke saath.|Chahiye toh pehle *follow karo,|phir comment me *KIT likho."
out=[];i=0
for g in G.split('|'):
    c=[]
    for w in g.split():
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":S[i]});i+=1
    out.append(c)
print(i,len(S)); assert i==len(S)
a=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(a[i:i+1000]**2))) for i in range(0,len(a),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,x/m),2) for x in e])))

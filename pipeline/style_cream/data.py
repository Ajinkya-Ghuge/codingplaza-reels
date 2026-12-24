import json,subprocess,numpy as np
S=[.16,.56,1.12,1.36,1.92,2.24,2.6,3.44,3.92,4.08,4.32,5.12,5.76,6.52,7.2,7.44,8.08,8.36,9.4,10,10.92,11.56,12,12.24,13.12,13.84,14.24,14.4,15.08,15.36,16.08,16.32,16.56,17.04,17.16,17.88,18.24,19.68,20.16,20.8,21.12,21.96,22.4,22.72,23.32,23.6,23.8,24.4,24.72,24.96,25.68,25.96,26.24,26.48,26.76,26.92,27.68,27.96,28.44,28.72,29.04,29.36,29.6,29.88]
G="Seedha *AWS shuru kiya?|Toh pakka *atkoge!|Pehle ye *teen *cheezein.|Ek, *Linux:|Terminal, *file *permission|aur *SSH.|Do, *Networking:|IP, *Port aur *DNS.|Teen, *Git aur *Docker:|Code *sambhalo,|app ko *container me daalo.|Ab *AWS:|EC2, *S3 aur *IAM.|Phir *CI *CD:|code *push karo,|app khud *deploy.|Aur *billing *alert|lagana mat *bhoolna!|*Save karo,|aur *Coding *Plaza ko follow karo."
i=0;out=[]
for g in G.split('|'):
    c=[]
    for w in g.split():
        c.append({"w":w.lstrip('*'),"h":w[0]=='*',"s":S[i]});i+=1
    out.append(c)
assert i==len(S),(i,len(S))
a=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
e=[float(np.sqrt(np.mean(a[i:i+1000]**2))) for i in range(0,len(a),1000)];m=np.percentile(e,95)
open('data.js','w').write("const CAPS=%s,ENV=%s;"%(json.dumps(out),json.dumps([round(min(1,x/m),2) for x in e])))

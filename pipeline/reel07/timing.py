import json,subprocess,numpy as np
T="रुको! सीधे एडब्ल्यूएस सीखने बैठे, तो सब सर के ऊपर जाएगा। पहले ये तीन चीज़ें सीखो। एक, लिनक्स और उसकी बेसिक कमांड्स। दो, नेटवर्किंग: आईपी, पोर्ट और डीएनएस। तीन, गिट और डॉकर। अब एडब्ल्यूएस पर एक ऐप डिप्लॉय करो, फिर सीआई सीडी लगाओ। इस रील को सेव करो, और कोडिंग प्लाज़ा को फ़ॉलो करो।".split()
S=[0,1.04,1.52,2.12,2.48,3.12,3.36,3.68,3.88,4.04,4.28,5.24,5.68,5.92,6.16,6.44,7.36,8.16,8.72,8.85,9.24,9.56,10.64,11.36,12.36,13.08,13.56,13.76,14.84,15.6,16.08,16.24,17.2,17.6,18.2,18.44,18.68,18.91,19.24,19.84,20.16,20.52,20.76,21.52,21.72,21.96,22.2,22.48,23.04,23.28,23.62,24,24.24,24.48]
assert len(S)==len(T),(len(S),len(T))
W=[{"w":w,"s":s,"e":S[i+1]-.04 if i+1<len(S) else 25} for i,(w,s) in enumerate(zip(T,S))]
G=[[]]
for w in W:
    G[-1].append(w)
    if len(G[-1])==3 or w["w"][-1] in "!,।:":G.append([])
a=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 30000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(float)
env=[float(np.sqrt(np.mean(a[i:i+1000]**2))) for i in range(0,len(a),1000)]
m=np.percentile(env,95);env=[round(min(1,e/m),2) for e in env]
open('timing.js','w').write("const CUE={three:5.24,one:7.36,two:10.64,tri:14.84,aws:17.2,cicd:19.84,save:21.52},ENV=%s,GROUPS=%s;"%(json.dumps(env),json.dumps([g for g in G if g],ensure_ascii=False)))

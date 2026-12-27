import cv2,numpy as np,json
c=cv2.VideoCapture('sdr/CLIP.mp4');p=None;d=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(135,240)).astype(float)
    d.append(0 if p is None else abs(g-p).mean());p=g
o=np.argsort(d)[::-1][:6];print([(int(i),round(d[i],1)) for i in o],len(d))
cuts=sorted(int(i) for i in np.where(np.array(d)>18)[0]);b=[0]+cuts+[len(d)]
json.dump(b,open('cuts.json','w'));print(b)
c=cv2.VideoCapture('sdr/CLIP.mp4')
for k,(a,e) in enumerate(zip(b[:-1],b[1:])):
    w=cv2.VideoWriter(f'sdr/S{k}.avi',cv2.VideoWriter_fourcc(*'FFV1'),30,(1080,1920))
    for _ in range(a,e): w.write(c.read()[1])
    w.release()

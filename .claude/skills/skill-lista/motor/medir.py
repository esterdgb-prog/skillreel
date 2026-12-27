"""confere se todo texto cabe na zona segura do Instagram (máscara do cliente): x 50-1027, y 211-1550; x<=919 de y 1118 para baixo"""
import cv2,numpy as np,importlib,sys
for c in sys.argv[1:]:
    G=importlib.import_module(c)
    for i,t in enumerate(G.TX):
        a=cv2.imread(f'{G.DIR}/t{i}.png',-1)[...,3]>40;y,x=np.nonzero(a);b=[int(v) for v in(x.min()+t[2]-14,y.min()+t[3]-14,x.max()+t[2]-14,y.max()+t[3]-14)]
        ok=b[0]>=50 and b[1]>=211 and b[3]<=1550 and b[2]<=(1027 if b[3]<1118 else 919);print(c,'ok  ' if ok else 'FORA',b,t[0][-28:])

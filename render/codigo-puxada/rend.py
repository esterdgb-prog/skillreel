import sys,json; from arm import *
cv2.setNumThreads(1); q=int(sys.argv[1]); b=json.load(open('cuts.json')); A={}
for F in range(*[int(sys.argv[2])+x*(206-int(sys.argv[2]))//4 for x in (q,q+1)]):
    k=max(i for i in range(3) if b[i]<=F); A.setdefault(k,None)
    if A[k] is None: A[k]=Arm(k)
    cv2.imwrite(f'out/{F:04d}.png',A[k].render(F-b[k]),[cv2.IMWRITE_PNG_COMPRESSION,1])

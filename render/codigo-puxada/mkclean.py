import sys,cv2; from ov import clean
k=int(sys.argv[1]); c=cv2.VideoCapture(f'sdr/S{k}.avi'); w=cv2.VideoWriter(f'sdr/C{k}.avi',cv2.VideoWriter_fourcc(*'FFV1'),30,(1080,1920))
while 1:
    ok,f=c.read()
    if not ok: break
    w.write(clean(f,k))
w.release()

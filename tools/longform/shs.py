import cv2,sys,numpy as np
wk,c=sys.argv[1],int(sys.argv[2]); T=int(sys.argv[3]); v=[]
for k in sys.argv[4].split(','):
    x=cv2.imread(f'{wk}/prev/{k}.jpg'); x=cv2.resize(x,(T,T*x.shape[0]//x.shape[1]),interpolation=cv2.INTER_AREA); cv2.putText(x,k,(4,30),0,1,(0,255,255),3); v.append(x)
while len(v)%c: v.append(v[0]*0)
cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(v[i:i+c]) for i in range(0,len(v),c)]),[1,88])

import cv2,sys,numpy as np
wk,a,b,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T=1920//c; v=[]
for k in range(a,b): 
    x=cv2.imread(f'{wk}/prev/i{k}.jpg'); 
    if x is None: continue
    x=cv2.resize(x,(T,T*9//16),interpolation=cv2.INTER_AREA); cv2.putText(x,str(k),(4,34),0,1,(0,255,255),3); v.append(x)
while len(v)%c: v.append(v[0]*0)
cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(v[i:i+c]) for i in range(0,len(v),c)]),[1,88])

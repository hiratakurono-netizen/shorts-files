import os,cv2,sys,numpy as np
n=int(sys.argv[1]);im=[]
for s in sys.argv[3].split(','):
    a=cv2.imread(f'{os.environ["WORK"]}/prev/{s}.jpg'); a=cv2.resize(a,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(a,s,(6,24),0,.7,(0,255,0),2); im.append(a)
while len(im)%n: im.append(np.zeros_like(im[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,88])

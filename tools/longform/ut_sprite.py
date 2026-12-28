# 公式映像のコマを、元のドットの大きさにそろえて読み直す（にじみ取り）
import cv2,numpy as np
a=cv2.imread('/tmp/f_30.png').astype(np.float32); g=a.mean(2)
def fit(ax):
    d=np.abs(np.diff(g[130:460,130:290] if 1 else g,axis=ax)).sum(1-ax); b=(0,)
    for p in np.arange(4.4,4.8,.005):
        for ph in np.arange(0,p,.1):
            v=np.interp(np.arange(ph,len(d)-1,p),range(len(d)),d).mean(); b=max(b,(v,p,ph))
    return b[1],b[2]+(130)
px,ox=fit(1); py,oy=fit(0); print(px,ox,py,oy)
X=np.arange(ox+.5-20*px,a.shape[1],px); Y=np.arange(oy+.5-20*py,a.shape[0],py); X=X[X>0]; Y=Y[Y>0]
m=np.zeros((len(Y)-1,len(X)-1,3),np.float32)
for i in range(len(Y)-1):
    for j in range(len(X)-1):
        y0,y1,x0,x1=Y[i]+1.2,Y[i+1]-1.0,X[j]+1.2,X[j+1]-1.0; m[i,j]=a[int(round(y0)):int(round(y1))+1,int(round(x0)):int(round(x1))+1].reshape(-1,3).mean(0)
PAL=np.float32([(0,0,0),(255,255,255),(20,69,255),(200,130,60),(195,195,195),(80,230,255),(214,160,134),(175,130,117)])  # BGR: 最後の2つが背景
d=((m[:,:,None]-PAL)**2).sum(-1).argmin(-1); q=PAL[d].astype(np.uint8); al=np.where(d>=6,0,255).astype(np.uint8)
cv2.imwrite('/tmp/a.png',cv2.resize(np.vstack([m.astype(np.uint8),q]),None,fx=10,fy=10,interpolation=cv2.INTER_NEAREST)); np.save('/tmp/d.npy',d)
M=np.clip(m,0,255).astype(np.uint8)
for n,(r0,r1,c0,c1) in dict(sans=(18,50,11,44),pap=(49,92,8,49),pair=(14,92,3,53)).items(): cv2.imwrite(f'img/ut/hi_{n}.png',M[r0:r1,c0:c1]); print(n,r1-r0,c1-c0)

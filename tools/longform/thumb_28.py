import boards_28 as b
from boards_28 import *
C.SZ[:]=[1920,1080]; b7.C.SZ[:]=[1920,1080]
a=raw('mk3'); g=cv2.warpAffine(a,np.float32([[1.16,0,280],[0,1.16,-110]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
L=shape('thl',1300,H,lambda c:[(c.rectangle(x,0,4,H),rgb(c,(20,4,14),.96*(1-max(0,x-460)/840)**1.2),c.fill()) for x in range(0,1300,4)]); blend(g,L,0,0)
band(g,40,250,50,BLK,.97,-10,1330); stripes(g,250,284,50,PK)
put(g,txt('あの テーマ曲','gothic',180,WHITE),620,138,1,-1.6)
put(g,txt('締め切り当日','gothic',176,YEL,INK,34,(0,0,0)),640,420,1,-3)
put(g,txt('0小節','gothic',330,WHITE,(200,10,50),52,(0,0,0)),600,690,1,-4)
put(g,txt('→ 20分で完成！？','gothic',150,WHITE,INK,32,(0,0,0)),760,960,1,-2)
cv2.imwrite('thumb_28.jpg',cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA),[1,92])

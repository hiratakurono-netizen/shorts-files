import boards_27 as b
from boards_27 import *
a=raw('mk3'); g=cv2.warpAffine(a,np.float32([[1.12,0,250],[0,1.12,-90]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
L=shape('thl',1200,H,lambda c:[(c.rectangle(x,0,4,H),rgb(c,(20,4,14),.95*(1-max(0,x-420)/780)**1.2),c.fill()) for x in range(0,1200,4)]); blend(g,L,0,0)
put(g,txt('初代','gothic',200,YEL,INK,36,(0,0,0)),330,150,1,-3)
put(g,txt('ツッコミ','gothic',270,WHITE,INK,46,(0,0,0)),640,400,1,-3)
put(g,txt('どころ','gothic',270,WHITE,INK,46,(0,0,0)),560,670,1,-3)
put(g,txt('多すぎ裁判','gothic',230,WHITE,(200,16,50),44,(0,0,0)),770,930,1,-3)
cv2.imwrite('thumb_27.jpg',cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA),[1,92])

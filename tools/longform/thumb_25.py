import boards_25 as b
from boards_25 import *
g=cv2.resize(raw('n/beach'),(W,H)); g=dark(cv2.GaussianBlur(g,(0,0),14),.35)
L=raw('n/c1_15'); R=raw('n/c2_10')
put(g,panel('n/c1_15',(.52,.0,.985,.80),900,980,LIME,18),420,560,1,-2); put(g,panel('n/c2_10',(.52,.0,.985,.80),900,980,ROSE_,18),1500,560,1,2)
bar=lambda y0,h,up: shape(('br',y0),W,h,lambda c:[(c.rectangle(0,y,W,4),rgb(c,(8,6,16),.93*((1-y/h) if up else y/h)**.7),c.fill()) for y in range(0,h,4)])
blend(g,bar(0,330,True),0,0); blend(g,bar(1,420,False),0,H-420)
put(g,txt('千','mincho',560,YEL,INK,60,(0,0,0)),960,560,1,-3)
put(g,txt('作者が【こだわった】','gothic',170,WHITE,INK,34,(0,0,0)),960,125,1,-1)
put(g,txt('この1文字の《正体》','gothic',190,WHITE,INK,36,(0,0,0)),960,935,1,-1)
cv2.imwrite('thumb_25.jpg',cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA),[1,92])

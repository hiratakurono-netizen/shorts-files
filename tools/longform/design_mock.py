import sys; sys.path.insert(0,'/home/claude/re')
from hqlib import *
import math
VW,VH=1080,1920; R3=(255,72,84); PKM=(255,40,130)
def ch(w,e,m='h',s=1.):
    n=f"hq/{'zun' if w=='Z' else 'met'}/{e}_{m}0.png"; a=cv2.imread(n,-1)
    if a is None: a=cv2.imread(f"hq/{'zun' if w=='Z' else 'met'}/{e}_c0.png",-1)
    if w=='M': a=a[:,::-1].copy()
    return cv2.resize(a,None,fx=.95*s,fy=.95*s,interpolation=cv2.INTER_AREA)
c13=cv2.imread('img/dr1/c13.jpg'); H0,W0=c13.shape[:2]
def crop(bx): return c13[int(bx[1]*H0):int(bx[3]*H0),int(bx[0]*W0):int(bx[2]*W0)]
def fit(a,w,h):
    s=max(w/a.shape[1],h/a.shape[0]); b=cv2.resize(a,None,fx=s*1.001,fy=s*1.001,interpolation=cv2.INTER_CUBIC); x=(b.shape[1]-w)//2; y=(b.shape[0]-h)//2; return b[y:y+h,x:x+w].copy()
def al(a): return np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
def blank(c): return np.full((VH,VW,3),c[::-1],np.uint8)
def gr(key,fn): return shape(key,VW,VH,fn)
FACE=(.55,.0,.99,.615); BODY=(.02,.06,.50,.74)
CR='画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'
def cr(g,y=1885,x=20,ax=0): put(g,txt(CR,'round',24,(230,230,240),INK,5),x,y,ax=ax)
def shad(g,s,x,y,rot=0,d=16,a=.45,sc=1,ay=.5):
    k=s.copy(); k[:,:,:3]=0; k[:,:,3]=cv2.GaussianBlur(k[:,:,3],(0,0),9); put(g,k,x+d,y+d,sc,rot,a,ay=ay); put(g,s,x,y,sc,rot,ay=ay)
# ===== A：画像を画面いっぱい（映画ポスター風） =====
def A(cover):
    g=blank((14,6,12)); a=fit(crop(FACE),1300,1240); a=cv2.convertScaleAbs(a,alpha=1.06,beta=2); y0=250 if cover else 215
    x0=110; g[y0:y0+1240]=a[:, x0:x0+1080]
    up=cv2.flip(a[:y0,x0:x0+1080],0); g[:y0]=cv2.GaussianBlur(up,(0,0),14)
    def f(c):
        for y in range(0,520,4): c.rectangle(0,y,VW,4); rgb(c,(12,4,10),.96*(1-y/520)**.75); c.fill()
        for y in range(820,VH,4): c.rectangle(0,y,VW,4); rgb(c,(40,4,16) if y<1500 else (24,4,12),min(1,((y-820)/560)**1.1)); c.fill()
    blend(g,gr('Ag',f),0,0)
    g=np.ascontiguousarray(g)
    blend(g,gr('Al',lambda c:[(c.save(),c.move_to(-40,y),c.line_to(1120,y-150),c.set_line_width(w),rgb(c,(255,50,80),.85),c.stroke(),c.restore()) for y,w in ((1500,10),(1522,4))]),0,0)
    if cover:
        put(g,txt('体験版だけ','gothic',120,WHITE,INK,18),VW/2,150,1,-3); put(g,txt('毎回やられる','gothic',178,R3,INK,28,(0,0,0)),VW/2,330,1,-3); put(g,txt('男がいる','gothic',150,WHITE,INK,24,(0,0,0)),390,1270,1,-3); shad(g,ch('Z','shock','h',1.06)[:760],815,1570,0); 
    else:
        put(g,txt('2回目','mincho',150,YEL,INK,22,(0,0,0)),270,140,1,-3); put(g,txt('『V3』の 体験版','gothic',92,WHITE,INK,18,(0,0,0)),420,290,1,-3)
        put(g,txt('被害者','mincho',250,WHITE,(200,10,40),38,(0,0,0)),690,880,1,-8)
        shad(g,ch('M','smile','h',1.12),185,1075,ay=0.); shad(g,ch('Z','jito','c',1.02),915,1190,ay=0.)
        put(g,txt('登場人物じゃ^ないのに…【葉隠】','round',92,WHITE,INK,22,(0,0,0),1.2),VW/2,1450)
    cr(g); return g
# ===== B：マンガのコマ＋ふきだし =====
def tone(c,col,a,x0,y0,x1,y1,g=30,f=lambda x,y:8):
    for j,y in enumerate(range(y0,y1,g//2)):
        for x in range(x0+(j%2)*g//2,x1,g):
            r=f(x,y)
            if r>.6: c.arc(x,y,r,0,7); c.close_path()
    rgb(c,col,a); c.fill()
def sun(c,cx,cy,col,n=22):
    for i in range(n): a=i*2*math.pi/n; b=a+math.pi/n; c.move_to(cx,cy); c.line_to(cx+2400*math.cos(a),cy+2400*math.sin(a)); c.line_to(cx+2400*math.cos(b),cy+2400*math.sin(b)); c.close_path()
    fill(c,col)
def spike(w,h,n,col,ol=INK,lw=14,seed=1,j=.76):
    def f(c):
        r=np.random.default_rng(seed); p=[]
        for i in range(n*2): a=i*math.pi/n; k=1 if i%2==0 else j*r.uniform(.94,1.05); k*=r.uniform(.93,1) if i%2==0 else 1; p.append((w/2+(w/2-16)*k*math.cos(a),h/2+(h/2-16)*k*math.sin(a)))
        poly(c,p); fill(c,col,1,ol,lw)
    return shape(('spk',w,h,n,col,seed),w,h,f)
def bub(w,h,tx,ty):
    def f(c):
        c.save(); c.translate(w/2,h/2); c.scale(1,(h-24)/(w-24)); c.arc(0,0,(w-24)/2,0,7); c.restore(); c.close_path(); p=c.copy_path(); c.set_line_width(20); rgb(c,INK); c.stroke(); poly(c,[(w/2+tx*70-46,h*.72),(w/2+tx*70+46,h*.72),(w/2+tx*230,h+ty)]); fill(c,WHITE,1,INK,20); c.append_path(p); fill(c,WHITE)
    return shape(('bub',w,h,tx,ty),w,h+ty+20,f)
def panelpoly(g,img,pts):
    m=np.zeros((VH,VW),np.uint8); cv2.fillPoly(m,[np.int32(pts)],255,cv2.LINE_AA); a=m[:,:,None]/255.; g[:]=(img*a+g*(1-a)).astype(np.uint8); cv2.polylines(g,[np.int32(pts)],True,INK[::-1],18,cv2.LINE_AA)
def B(cover):
    g=blank((250,248,240)); 
    if cover:
        bgp=blank((255,214,40)); blend(bgp,gr('Bs',lambda c:sun(c,560,980,(255,190,0))),0,0); blend(bgp,gr('Bt',lambda c:tone(c,(230,60,40),.9,0,0,VW,VH,34,lambda x,y:max(0,(y-1150)/60))),0,0); g=bgp
        a=fit(crop(FACE),900,900); panelpoly(g,cv2.copyMakeBorder(a,620,400,110,70,cv2.BORDER_REPLICATE)[:VH,:VW],[(100,700),(990,620),(960,1500),(130,1440)])
        put(g,txt('体験版だけ','gothic',134,WHITE,INK,26),VW/2,170,1,-4); put(g,txt('毎回やられる','gothic',178,R3,WHITE,26),VW/2+4,372,1,-4); put(g,txt('毎回やられる','gothic',178,R3,WHITE,18),VW/2,368,1,-4); put(g,txt('男がいる！','gothic',134,WHITE,INK,26),700,560,1,-4)
        shad(g,ch('Z','shock','h',.95)[:700],250,1620); put(g,spike(640,380,15,WHITE),745,1560,1,4); put(g,txt('だれなのだ！？','gothic',62,INK),745,1560,1,4)
    else:
        top=blank((255,120,150)); blend(top,gr('Bs2',lambda c:sun(c,560,640,(255,96,130))),0,0); blend(top,gr('Bt2',lambda c:tone(c,(150,10,50),.75,0,0,VW,VH,32,lambda x,y:max(0,(620-y)/50))),0,0)
        a=fit(crop(FACE),760,860); im=al(a); put(top,im,630,700,1,3); 
        q=np.float32([[-380,-430],[380,-430],[380,430],[-380,430]]); th=math.radians(3); rr=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]]); pp=(q@rr.T)+[630,700]; cv2.polylines(top,[np.int32(pp)],True,WHITE,34,cv2.LINE_AA); cv2.polylines(top,[np.int32(pp)],True,INK[::-1],12,cv2.LINE_AA)
        panelpoly(g,top,[(28,28),(1052,28),(1052,1130),(28,1230)])
        bt=blank((120,214,255)); blend(bt,gr('Bt3',lambda c:tone(c,(255,255,255),.8,0,1150,VW,VH,34,lambda x,y:max(0,(y-1150)/62))),0,0); put(bt,ch('M','smile','h',1.05)[:700],235,1600); put(bt,ch('Z','jito','c',.72)[:560],880,1760); panelpoly(g,bt,[(28,1262),(1052,1162),(1052,1892),(28,1892)])
        put(g,shape('bx2',470,150,lambda c:(c.rectangle(8,8,454,134),fill(c,YEL,1,INK,14))),280,120,1,-3); put(g,txt('2回目','gothic',104,INK),280,114,1,-3); put(g,txt('『V3』の 体験版','gothic',82,WHITE,INK,20),430,240,1,-3)
        put(g,spike(640,400,16,YEL),360,1010,1,-6); put(g,txt('被害者！','gothic',134,R3,WHITE,18),360,1008,1,-6)
        pass
        blend(g,gr('Bfr',lambda c:(c.rectangle(19,1883,1042,18),fill(c,INK),c.rectangle(0,1901,1080,30),fill(c,(250,248,240)))),0,0)
        put(g,bub(700,330,-1,50),690,1430); put(g,txt('登場人物じゃ^ないのに…【葉隠】'.replace('【葉隠】','《葉隠》'),'round',68,INK,None,0,None,1.22),690,1402)
    cr(g,1862 if not cover else 1885,40); return g
# ===== C：捜査ボード =====
def photo(a,w,h,cap,col=INK,stampt=None):
    k=f'{cap}{w}'
    f=shape(('ph',w,h),w+60,h+150,lambda c:(c.rectangle(4,4,w+52,h+142),fill(c,(250,246,236),1,(200,190,170),4))).copy(); b=al(fit(a,w,h)); f[30:30+h,30:30+w]=b; put_(f,txt(cap,'hand',74,col),(w+60)/2,h+86); return f
def put_(d,s,cx,cy):  # 透明つきの上に重ねる
    q=d[:,:,:3].copy(); put(q,s,cx,cy); d[:,:,:3]=q
def pin(g,x,y,col=(230,40,50)): cv2.circle(g,(int(x+7),int(y+9)),20,(20,20,30),-1,cv2.LINE_AA); cv2.circle(g,(int(x),int(y)),21,col[::-1],-1,cv2.LINE_AA); cv2.circle(g,(int(x-6),int(y-7)),7,(230,230,255),-1,cv2.LINE_AA)
def cork():
    r=np.random.default_rng(3); n=r.normal(0,1,(VH//2,VW//2)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.1)*2.2,(VW,VH)); b=np.float32((38,58,92)); g=np.clip(b*(1+.17*n[:,:,None]),0,255).astype(np.uint8)
    yy,xx=np.mgrid[0:VH,0:VW]; v=np.clip(1.32-((xx-540)/900.)**2*.8-((yy-760)/1150.)**2*.9,.25,1.35)[:,:,None]; return np.clip(g*v,0,255).astype(np.uint8)
def string(g,p,q,sag=26):
    t=np.linspace(0,1,40); x=p[0]+(q[0]-p[0])*t; y=p[1]+(q[1]-p[1])*t+sag*np.sin(np.pi*t); P_=np.int32(np.stack([x,y],1)); cv2.polylines(g,[P_+[5,9]],False,(14,14,24),9,cv2.LINE_AA); cv2.polylines(g,[P_],False,(50,40,225),8,cv2.LINE_AA)
def note(w,h,col): return shape(('nt',w,h,col),w,h,lambda c:(c.rectangle(4,4,w-8,h-8),fill(c,col)))
def C(cover):
    g=cork()
    if cover:
        shad(g,photo(crop(FACE),800,860,'葉隠 康比呂'),540,930,-3,22); pin(g,520,440)
        shad(g,note(980,190,(255,232,120)),540,140,-2); put(g,txt('体験版だけ','gothic',124,INK),540,134,1,-2)
        put(g,txt('毎回やられる','gothic',172,WHITE,(200,16,44),36,(0,0,0)),540,330,1,-3)
        put(g,txt('男がいる','gothic',150,WHITE,(200,16,44),34,(0,0,0)),380,1330,1,-3); shad(g,ch('Z','shock','h',1.0)[:740],840,1600); 
    else:
        shad(g,note(560,150,(255,232,120)),330,120,-3); put(g,txt('2回目','gothic',106,INK),330,114,1,-3)
        sm=photo(crop(BODY),300,300,'初代'); shad(g,sm,215,440,-6,12); shad(g,note(330,300,(240,240,236)),900,300,5,12); put(g,txt('？','gothic',210,(190,30,50)),900,296,1,5)
        bigp=photo(crop(FACE),600,600,'『V3』体験版',(20,60,160)); shad(g,bigp,610,830,3,22)
        string(g,(215,262),(600,500)); string(g,(600,500),(900,180)); pin(g,215,262); pin(g,600,500); pin(g,900,180)
        s=shape('stp',560,230,lambda c:(rrect(c,14,14,532,202,20),c.set_line_width(18),rgb(c,(214,20,40)),c.stroke())); put(g,s,370,985,1,-10,.96); put(g,txt('被害者','gothic',150,(214,20,40)),370,983,1,-10,.96)
        blend(g,gr('Cs',lambda c:[(c.rectangle(0,y,VW,4),rgb(c,(10,6,10),min(.9,((y-1200)/330)**1.0*.9)),c.fill()) for y in range(1204,VH,4)]),0,0)
        shad(g,ch('M','smile','h',1.12),200,1090,ay=0.); shad(g,ch('Z','jito','c',1.0),905,1195,ay=0.)
        put(g,shape('dlg',1060,270,lambda c:(poly(c,[(40,14),(1046,14),(1016,256),(14,256)]),fill(c,(20,14,22),.94,(255,60,90),10))),540,1535); put(g,txt('登場人物じゃないのに…','round',78,WHITE),540,1485); put(g,txt('【葉隠】','round',92,WHITE),540,1592)
    cr(g,1885); return g
for n,f in (('A',A),('B',B),('C',C)):
    a,b=f(True),f(False); cv2.imwrite(f'mock/{n}.jpg',np.hstack([a,np.full((VH,40,3),255,np.uint8),b]),[1,92])
v=[cv2.resize(cv2.imread(f'mock/{n}.jpg'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA) for n in 'ABC']; cv2.imwrite('/tmp/a.jpg',np.hstack(v))

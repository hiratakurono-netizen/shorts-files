import sys,types; sys.argv=['x']; sys.path.insert(0,'/home/claude/re/mock'); sys.path.insert(0,'/home/claude/re')
src=open('/home/claude/re/mock/design.py').read().split("for n,f in (('A',A)")[0]; exec(src)
import hqlib; hqlib.FN['dot']='fonts/DotGothic16-Regular.ttf'
import court as C, boards_ct as ct
def chara(w,e,m,b): return memo(('mch',w,e,m,b),lambda: ch(w,e,m) )
C.SZ[:]=[VW,VH]; C.FR=0; C.RM=types.SimpleNamespace(chara=chara,mouth=['a'],its=[dict(who='-',vs=0,dur=0)],idx=[0],blinkZ=[0],blinkM=[0],sc=types.SimpleNamespace())
PK=(255,30,130)
# ===== ダンガンロンパ：学級裁判（自作の法廷）＋ななめの帯 =====
def quadimg(g,img,pts,col=WHITE,lw=16):
    h,w=img.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(pts)); a=cv2.warpPerspective(img,M,(VW,VH),flags=cv2.INTER_AREA); m=np.zeros((VH,VW),np.uint8); cv2.fillPoly(m,[np.int32(pts)],255,cv2.LINE_AA); k=m[:,:,None]/255.; g[:]=(a*k+g*(1-k)).astype(np.uint8); cv2.polylines(g,[np.int32(pts)],True,INK[::-1],lw+14,cv2.LINE_AA); cv2.polylines(g,[np.int32(pts)],True,col[::-1],lw,cv2.LINE_AA)
def band(g,y0,y1,dy,col,a=1.):
    def f(c): poly(c,[(-10,y0),(1090,y0-dy),(1090,y1-dy),(-10,y1)]); fill(c,col,a)
    blend(g,gr(('bd',y0,y1,dy,col),f),0,0)
def stripes(g,y0,y1,dy,col):  # ななめの帯の中の、しま模様
    def f(c):
        poly(c,[(-10,y0),(1090,y0-dy),(1090,y1-dy),(-10,y1)]); c.clip()
        for x in range(-300,1400,64): poly(c,[(x,y1+40),(x+32,y1+40),(x+32+260,y0-dy-60),(x+260,y0-dy-60)]); fill(c,col)
    blend(g,gr(('st',y0,y1,col),f),0,0)
def DR(k):
    if k==0:
        cam=C.around(1.9,2.6,1.7,1.3,0,-7,1,10); g=np.ascontiguousarray(cv2.convertScaleAbs(C.court(cam,.4,'normal','normal',''),alpha=.72)); C.speed(g,.4,PK,.55,.5,.5)
        quadimg(g,fit(crop(FACE),900,980),[(70,640),(1030,540),(985,1420),(120,1480)],PK,20)
        band(g,60,250,60,INK); band(g,250,520,60,PK); stripes(g,520,552,60,WHITE); put(g,txt('体験版だけ','gothic',122,WHITE),470,128,1,-3); put(g,txt('毎回やられる','gothic',172,WHITE,INK,20),VW/2,354,1,-3)
        band(g,1290,1480,60,INK); put(g,txt('男がいる','mincho',150,R3,WHITE,12),320,1372,1,-3); shad(g,ch('Z','shock','h',1.12),850,1180,ay=0.)
    else:
        cam=ct.look('M',.5,2.25,1.15,1.05,0.42,-6,1,14); g=np.ascontiguousarray(C.court(cam,.5,'jito','smile','M'))
        quadimg(g,fit(crop(FACE),640,620),[(430,330),(1040,262),(1010,900),(470,930)],PK,16)
        band(g,70,235,50,INK); stripes(g,235,262,50,PK); put(g,txt('2回目','mincho',130,YEL),215,136,1,-3); put(g,txt('『V3』の体験版','gothic',80,WHITE),690,122,1,-3)
        C.ptxt(g,C.word('被害者',230,WHITE,(24,6,34),(255,30,90)),600,1010,1,-14,0,-6)
        band(g,1395,1650,36,INK,.95); stripes(g,1650,1676,36,PK); band(g,1330,1395,36,PK); put(g,txt('四国めたん','round',46,WHITE),170,1356,1,-2); put(g,txt('登場人物じゃないのに…','round',80,WHITE),VW/2,1450,1,-2); put(g,txt('【葉隠】','round',104,WHITE),VW/2,1562,1,-2)
    cr(g); return g
# ===== UNDERTALE：黒い画面・白い枠の窓・ドットの字 =====
def px(a,h,k):  # 立ち絵をドット絵ふうに
    s=h/a.shape[0]; b=cv2.resize(a,(int(a.shape[1]*s),h),interpolation=cv2.INTER_AREA); al_=(b[:,:,3]>120).astype(np.uint8)*255; q=np.clip((b[:,:,:3].astype(int)//32)*32+20,0,255); e=cv2.dilate(al_,np.ones((3,3),np.uint8)); o=np.dstack([np.where(al_[:,:,None]>0,q,255).astype(np.uint8),e]); return cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST)
def dwin(g,x0,y0,x1,y1,lw=14): cv2.rectangle(g,(x0,y0),(x1,y1),(0,0,0),-1); cv2.rectangle(g,(x0,y0),(x1,y1),(255,255,255),lw)
def dl(g,s,x,y,p=88,col=WHITE,ax=0.): put(g,txt(s,'dot',p,col,None,0,None,1.35,'l'),x,y,ax=ax)
def pic(n,w): a=cv2.imread(f'img/ut/hi_{n}.png'); k=w//a.shape[1]; return al(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST))
def UT(k):
    g=blank((0,0,0))
    if k==0:
        dl(g,'サンズの 名前は',VW/2,150,118,ax=.5); dl(g,'いたずら',VW/2,335,240,YEL,ax=.5); dl(g,'だった！？',VW/2,510,118,ax=.5)
        p=pic('pair',520); p=p[70:-10]; put(g,p,VW/2,990); cv2.rectangle(g,(VW//2-p.shape[1]//2,990-p.shape[0]//2),(VW//2+p.shape[1]//2,990+p.shape[0]//2),(255,255,255),14); dwin(g,50,1420,1030,1720); put(g,px(ch('Z','shock','h')[:500],56,5),205,1572); dl(g,'* ええーっ！？',390,1510,86); dl(g,'* どういうことなのだ',390,1630,58)
    else:
        dl(g,'どっち派？',VW/2,150,150,YEL,ax=.5)
        for n,x,w,s in (('sans',290,470,'サンズ'),('pap',800,440,'パピルス')): p=pic(n,w); p=p[:460]; put(g,p,x,520); cv2.rectangle(g,(x-p.shape[1]//2,520-p.shape[0]//2),(x+p.shape[1]//2,520+p.shape[0]//2),(255,255,255),12)
        dwin(g,50,810,1030,1010); cv2.fillPoly(g,[np.int32([(110,868),(168,908),(110,948)])],YEL[::-1]); dl(g,'サンズ',200,908,92,YEL); dl(g,'パピルス',600,908,92)
        dwin(g,50,1060,1030,1480); put(g,px(ch('Z','smug','h')[:560],84,5),215,1265); dl(g,'* えらぶのも',395,1160,76); dl(g,'骨が折れるのだ',470,1270,70); dl(g,'* ガイコツだけに',395,1385,72)
    put(g,txt('UNDERTALE © Toby Fox 2015-2017　※個人の非公式チャンネルです','round',24,(200,200,210)),20,1885,ax=0); return g
for n,f in (('ダンガンロンパ用デザイン',DR),('UNDERTALE用デザイン',UT)): cv2.imwrite(f'mock/{n}.jpg',np.hstack([f(0),np.full((VH,40,3),255,np.uint8),f(1)]),[1,93])
v=[cv2.resize(cv2.imread(f'mock/{n}.jpg'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for n in ('ダンガンロンパ用デザイン','UNDERTALE用デザイン')]; cv2.imwrite('/tmp/a.jpg',np.hstack(v))

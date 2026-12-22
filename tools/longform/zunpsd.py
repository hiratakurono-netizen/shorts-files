from psd_tools import PSDImage
import sys
P=PSDImage.open('ずんだもん立ち絵素材2.3/ずんだもん立ち絵素材2.3.psd')
def find(path):
    cur=P
    for n in path.split('/'):
        cur=[x for x in cur if x.name==n][0]
    return cur
def radio(gpath,name):
    g=find(gpath)
    for x in g:
        if x.name.startswith('*'): x.visible=(x.name==name)
def setv(path,v): find(path).visible=v
BASE={'!目':'*目セット','!眉':'*普通眉','!口':'*ほあ','!顔色':'*ほっぺ','!枝豆':'*枝豆通常',
      '*服装1/!左腕':'*基本','*服装1/!右腕':'*基本'}
EXPR={
 'normal':{},
 'happy':{'!目':'*にっこり','!口':'*ほあー','*服装1/!右腕':'*手を挙げる'},
 'smug':{'!目':'*ジト目','!口':'*むふ','*服装1/!左腕':'*腰','*服装1/!右腕':'*腰'},
 'shock':{'!眉':'*困り眉1','!口':'*お','!顔色':'*青ざめ','sweat':'汗1','!目/*目セット':'*見開き白目'},
 'sad':{'!目':'*UU','!眉':'*困り眉2','!口':'*むー','!枝豆':'*枝豆萎え','tear':'涙'},
 'think':{'!眉':'*困り眉1','!口':'*んー','*服装1/!左腕':'*考える'},
 'point':{'!眉':'*上がり眉','!口':'*ほあー','*服装1/!右腕':'*指差し'},
 'angry':{'!眉':'*怒り眉','!目':'*><','!口':'*むー','*服装1/!左腕':'*腰','*服装1/!右腕':'*腰'},
}
OPEN={'*ほあ':'*ほあー','*むふ':'*ほあ','*お':'*お','*むー':'*ほあ','*んー':'*ほあ','*ほあー':'*ほあー'}
CLOSE={'*ほあー':'*むふ','*ほあ':'*むふ','*お':'*んー','*むー':'*むー','*んー':'*んー','*むふ':'*むふ'}
for name,e in EXPR.items():
    for mouth in ('o','c'):
        for x in find('記号など'): x.visible=False
        radio('!目/*目セット','*普通白目')
        cfg=dict(BASE);cfg.update({k:v for k,v in e.items() if k not in('sweat','tear')})
        m=cfg['!口']; cfg['!口']=(OPEN if mouth=='o' else CLOSE)[m]
        for k,v in cfg.items(): radio(k,v)
        if 'sweat' in e: setv('記号など/'+e['sweat'],True)
        if 'tear' in e: setv('記号など/'+e['tear'],True)
        im=P.composite(force=True)
        im=im.crop((150,0,1000,1500)) if False else im
        im.save(f'zun/{name}_{mouth}.png')
        print(name,mouth,im.size)

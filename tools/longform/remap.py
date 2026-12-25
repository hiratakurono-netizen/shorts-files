# 声の長さが変わったとき、行の中の合図（ev/se/z/m@秒）を、同じ言葉の位置へ移す
import sys,re,json,bisect
f,old,new=sys.argv[1:4]; O={d['i']:d for d in json.load(open(old))}; N={d['i']:d for d in json.load(open(new))}
L=open(f).read().split('\n'); s0=next(i for i,l in enumerate(L) if l.startswith('L = [')); i=-1; ch=0
def pts(d): return [m[0] for m in d['mora'] if m[1]!='pau']+[d['dur']]
for k in range(s0+1,len(L)):
    if not L[k].startswith("['"): continue
    i+=1; o,n=O[i],N[i]
    if not o['mora'] or abs(o['dur']-n['dur'])<.02: continue
    a,b=pts(o),pts(n)
    def mp(x):
        if x<=.05: return x
        if x>=o['dur']: return x-o['dur']+n['dur']
        j=max(0,bisect.bisect_right(a,x)-1); fr=(x-a[j])/max(.01,(a[min(j+1,len(a)-1)]-a[j])); q=(j+min(fr,1))*(len(b)-1)/(len(a)-1); u=int(q); return b[u]+(q-u)*(b[min(u+1,len(b)-1)]-b[u])
    def r(m):
        global ch; ch+=1; x=float(m[2]); y=max(0,mp(x)); s=f"'{m[1]}@{y:.2f}"
        if m[3]: s+='@%.2f'%max(.5,mp(x+float(m[3][1:]))-y)
        return s+"'"
    L[k]=re.sub(r"'((?:ev|se|z|m):\w+)@([\d.]+)(@[\d.]+)?'",r,L[k])
open(f,'w').write('\n'.join(L)); print('moved',ch)

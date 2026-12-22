import json,importlib.util,sys
def tl(script,work):
    sp=importlib.util.spec_from_file_location('s',script);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    D=json.load(open(work+'/voice_durs.json'));t=0;T=[]
    for r,d in zip(m.L,D):
        t+=1.3 if any(c.startswith('chap:') and not c.startswith('chap:0|') for c in r[3:]) else 0
        T.append((t,t+d['dur'])); t+=d['dur']+.32+sum(float(c[5:]) for c in r[3:] if c.startswith('hold:'))
    return m,T,t+2

import re,html,sys,glob
for f in sys.argv[1:]:
    s=open(f,errors='ignore').read(); s=re.sub(r'(?s)<(script|style).*?</\1>','',s); s=re.sub(r'<br ?/?>|</p>|</h\d>|</div>|</li>','\n',s); t=html.unescape(re.sub(r'<[^>]+>','',s)); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t); open(f[:-5]+'.txt','w').write(t); print(f,len(t))

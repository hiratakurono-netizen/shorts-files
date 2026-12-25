import sys,re,subprocess,os
f,url=sys.argv[1:3]; url=re.sub(r'\\0(\d{3})',lambda m:chr(int(m[1],8)),url); n=os.path.getsize(f)
h=subprocess.run(['curl','-sS','-g','-o','/dev/null','-D','-','-X','POST','-H','x-goog-resumable: start','-H','x-upload-content-type: video/mp4','-H',f'x-upload-content-length: {n}','-H','Content-Length: 0',url],capture_output=True,text=True).stdout
loc=re.search(r'(?im)^location: *(\S+)',h); print(h.split('\n')[0])
print(subprocess.run(['curl','-sS','-g','-o','/dev/null','-w','%{http_code}','-X','PUT','-T',f,loc[1]],capture_output=True,text=True).stdout)

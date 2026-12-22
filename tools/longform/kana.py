import glob,urllib.request,urllib.parse,json,sys
for f in sorted(glob.glob(sys.argv[1]+'/voice/*.txt')):
    w,t=open(f).read().split('|',1)
    k=json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:50021/audio_query?'+urllib.parse.urlencode({'text':t,'speaker':3}),method='POST')).read())['kana']
    print(f[-7:-4],k.replace("'",'').replace('/','').replace('_',''))

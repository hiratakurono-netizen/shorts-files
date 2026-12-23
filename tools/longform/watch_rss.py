"""競合チャンネルの再生数を、YouTube公式RSSから無料で記録する（vidIQクレジット不使用）。
使い方: python3 watch_rss.py            … watch_channels.txt の全chを記録し、前回からの増加を表示
RSSは各chの新しい15本だけ。1本ごとの再生数つき。"""
import csv,re,html,time,datetime,urllib.request,pathlib
D=pathlib.Path(__file__).parent; LOG=D/'watch_log.csv'
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).replace(microsecond=0)
last={}
if LOG.exists():
    for r in csv.reader(LOG.open(encoding='utf8')): last[r[1]]=(datetime.datetime.fromisoformat(r[0]),int(r[2]))
out=[]
for line in (D/'watch_channels.txt').read_text(encoding='utf8').splitlines():
    if not line.strip() or line[0]=='#': continue
    cid,name=line.split(None,1)
    try: t=urllib.request.urlopen(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}',timeout=20).read().decode()
    except Exception as e: print('取得失敗',name,e); continue
    for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
        g=lambda p:(re.search(p,e,re.S) or [0,''])[1]
        v=g(r'<yt:videoId>(.*?)<'); n=g(r'views="(\d+)"')
        if n: out.append((v,int(n),name,html.unescape(g(r'<title>(.*?)<')),g(r'<published>(.*?)<')[:10]))
    time.sleep(1)
rows=[]
for v,n,name,ti,pub in out:
    p=last.get(v); h=(now-p[0]).total_seconds()/3600 if p else 0
    rows.append((( n-p[1])/h if h>=1 else -1,n-p[1] if p else None,h,n,v,pub,name,ti))
for r in sorted(rows,key=lambda r:(-r[0],-r[3]))[:40]:
    print(f"{'+%d/%.0f時間'%(r[1],r[2]) if r[1] is not None else '初回':>16} {r[3]:>9,} {r[5]} {r[4]} [{r[6]}] {r[7][:45]}")
with LOG.open('a',newline='',encoding='utf8') as f:
    csv.writer(f).writerows([now.isoformat(),v,n] for v,n,*_ in out)

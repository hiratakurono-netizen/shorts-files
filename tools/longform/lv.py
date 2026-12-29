import subprocess,re,sys
def L(f,a,b,pre=''):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-ss',str(a),'-t',str(b-a),'-i',f,'-vn','-af',pre+'ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
for f,w in ((sys.argv[1],((3.8,8.1),(11.4,17.3),(.2,1.6),(2,3.6),(8.3,11.1),(21.1,23.4),(23.7,26.7),(29.1,32.7),(36.7,41))),(sys.argv[2],((3.8,7.0),(9.9,16),(.2,1.6),(2,3.6)))):
    print(f); print('  全体',[L(f,a,b) for a,b in w]); print('  スマホ帯(400Hz〜)',[L(f,a,b,'highpass=f=400,highpass=f=400,') for a,b in w])

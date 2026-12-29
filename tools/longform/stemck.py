import numpy as np
from scipy.signal import butter,sosfilt
v,b,s=[np.load(f'/tmp/{k}.npy').mean(1) for k in('vo','bg','se')]
sos=butter(2,[400,5000],'bandpass',fs=48000,output='sos'); v2,b2=sosfilt(sos,v),sosfilt(sos,b); r=lambda x,a,c:20*np.log10(np.sqrt(np.mean(x[int(a*48000):int(c*48000)]**2))+1e-9)
for n,a,c in(('0',.2,1.6),('1',2,3.6),('5',19.1,20.8),('6',21.1,23.4),('7',23.7,26.7),('9',29.1,32.7),('11',36.7,41),('12',41.6,43.1),('13',43.4,44.7),('14',45,46.7),('15',47,50.3)):print(n,'スマホ帯の差%.1f 全体の差%.1f'%(r(v2,a,c)-r(b2,a,c),r(v,a,c)-r(b,a,c)))

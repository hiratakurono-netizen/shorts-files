import os; os.environ.setdefault('RANGE','0-0')
import render_hq as R
for it in R.its: print(f"{it['i']:2d} {it['t0']:6.2f} vs{it['vs']:6.2f} e{it['vs']+it['dur']:6.2f} {it['t1']:6.2f} {it['who']} {it['text'][:30]}")
print(R.TOTAL)

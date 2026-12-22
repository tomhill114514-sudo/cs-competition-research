# 03 中 LuaBench trace 的静态复算（只读 JSON）。用法：python3 本脚本 <trace 目录>
import json,glob,os,sys,statistics as st
d=sys.argv[1]
for v in ['Ours','Ours-CCG','Ours-DTG','ReAct']:
    fs=glob.glob(os.path.join(d,v+'__*.json')); ok=0; cost=[]; costok=[]; tm=[]; tok=0; bad=0
    for f in fs:
        try: j=json.load(open(f))
        except Exception: bad+=1; continue
        s=bool(j.get('success')); ok+=s
        c=j.get('cost_cny') or 0; cost.append(c); tok+=j.get('total_tokens') or 0
        if s: costok.append(c); tm.append(j.get('total_time_seconds') or 0)
    print(v,'n=',len(fs),'bad=',bad,'success=',ok, 'SR=%.1f%%'%(100*ok/max(1,len(fs))),'total_cny=%.2f'%sum(cost),'median_cny_success=%.3f'%(st.median(costok) if costok else 0),'median_min_success=%.1f'%(st.median(tm)/60 if tm else 0),'tokens=%d'%tok)

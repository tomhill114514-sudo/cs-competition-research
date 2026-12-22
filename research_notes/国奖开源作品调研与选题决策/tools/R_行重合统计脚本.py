# 03 中 Phoenix 等作品的行重合统计脚本（只读文本，不运行被测代码）
# usage: overlap.py <target_dir> <ext> <ref_dir>... ; set-based line overlap (stripped lines >=25 chars)
import os,sys,collections
def lines(root,ext):
    out={}
    for dp,dn,fn in os.walk(root):
        if '/vendor' in dp or '/.git' in dp or '/target' in dp: continue
        for f in fn:
            if f.endswith(ext):
                p=os.path.join(dp,f)
                try: L=[l.strip() for l in open(p,encoding='utf-8',errors='ignore')]
                except: continue
                out[p]=[l for l in L if len(l)>=25 and not l.startswith('//')]
    return out
tgt=lines(sys.argv[1],sys.argv[2])
total=sum(len(v) for v in tgt.values())
print('target files',len(tgt),'qualifying lines',total)
for ref in sys.argv[3:]:
    R=lines(ref,sys.argv[2]); S=set(l for v in R.values() for l in v)
    hit=sum(1 for v in tgt.values() for l in v if l in S)
    print(f'{ref}: {hit}/{total} = {hit/total:.1%}')
    per=[(sum(1 for l in v if l in S),len(v),p) for p,v in tgt.items() if v]
    per=[x for x in per if x[1]>=30 and x[0]/x[1]>=0.5]
    per.sort(key=lambda x:-x[0])
    for h,n,p in per[:12]: print(f'   {h}/{n} {p.replace(sys.argv[1],"")}')

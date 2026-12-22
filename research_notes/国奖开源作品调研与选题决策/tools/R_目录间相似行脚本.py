# R3 问题二、03 中作品与基础代码的相似行统计（只读文本）。用法：python3 本脚本 <基础代码目录> <作品目录> [列出前几个文件]
import os,sys,difflib,re
a,b=sys.argv[1],sys.argv[2]
FILL=re.compile(r'static LONG_STRING')
def files(root):
    out={}
    for d,_,fs in os.walk(root):
        for f in fs:
            if f.endswith(('.rs','.S','.s','.c','.h')):
                p=os.path.join(d,f); out[os.path.relpath(p,root)]=p
    return out
def lines(p):
    L=[l for l in open(p,errors='ignore').read().splitlines() if l.strip() and not FILL.search(l)]
    return L
fa,fb=files(a),files(b)
tot=0;m_same=0;new_files=0;new_lines=0;cnt=0
rows=[]
for rel,pb in fb.items():
    lb=lines(pb)
    if len(lb)>20000 or (lb and len(set(lb))<5 and len(lb)>1000): continue
    tot+=len(lb);cnt+=1
    if rel in fa:
        la=lines(fa[rel])
        sm=difflib.SequenceMatcher(None,la,lb,autojunk=False)
        m=sum(x.size for x in sm.get_matching_blocks()); m_same+=m
        rows.append((rel,len(la),len(lb),m))
    else:
        new_files+=1;new_lines+=len(lb);rows.append((rel,0,len(lb),0))
print(f"target files={cnt} nonblank_lines(excl filler)={tot} matched_with_base={m_same} ({100*m_same/max(tot,1):.1f}%) new_files={new_files} new_file_lines={new_lines}")
if len(sys.argv)>3:
    for r in sorted(rows,key=lambda x:-(x[2]-x[3]))[:int(sys.argv[3])]: print("  ",r, "added~",r[2]-r[3])

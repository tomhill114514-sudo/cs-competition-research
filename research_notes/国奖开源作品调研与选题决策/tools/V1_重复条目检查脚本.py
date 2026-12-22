# V1 重复条目检查。在仓库根目录运行
import csv,re,collections,json
rows=[]
for f,tag in [('交付成果/02_获奖项目与仓库证据.csv','02'),('交付成果/02b_待核实及排除样本表.csv','02b')]:
    for i,x in enumerate(csv.DictReader(open(f,encoding='utf-8-sig'))):
        x['_src']=tag; x['_line']=i+2; rows.append(x)
def nname(s):
    s=re.sub(r'[（(【\[].*?[）)】\]]','',s)
    return re.sub(r'[^0-9a-z\u4e00-\u9fff]','',s.lower())
def nrepo(u):
    u=u.strip().lower()
    if not u or u in ('—','-','无'): return ''
    u=re.sub(r'^http://','https://',u); u=re.sub(r'\.git/?$','',u); u=u.rstrip('/')
    return u
def ywid(x):
    m=re.search(r'(20\d\d)',x['年份届次']); y=m.group(1) if m else ''
    w=x['赛题号或作品编号']
    m2=re.search(r'(T?20\d{8,}|proj\d+|\b\d{7,}\b)',w)
    if not m2: return ''
    return f"{x['赛事ID']}|{y}|{m2.group(1)}"
keys={'name':lambda x:nname(x['作品名']) if len(nname(x['作品名']))>=4 else '', 'repo':lambda x:nrepo(x['仓库链接']), 'cid':ywid}
groups=collections.defaultdict(list)
for x in rows:
    for k,fn in keys.items():
        v=fn(x)
        if v: groups[(k,v)].append(x)
# related repos cross-check: main repo of one == related repo of another
rel=collections.defaultdict(list)
for x in rows:
    for u in re.split(r'[;；,，\s]+',x['关联仓库']):
        if u.startswith('http'): rel[nrepo(u)].append(x)
out=[]
for (k,v),g in sorted(groups.items()):
    ps=sorted(set(y['P编号'] for y in g))
    if len(g)>1: out.append((k,v,[(y['P编号'],y['_src'],y['_line'],y['作品名'][:30],y['原始奖名'][:20],y['年份届次'][:12]) for y in g]))
for x in rows:
    r=nrepo(x['仓库链接'])
    if r and r in rel:
        for y in rel[r]:
            if y['P编号']!=x['P编号']: out.append(('repo-as-related',r,[(x['P编号'],x['_src'],x['_line'],x['作品名'][:30],x['原始奖名'][:20],x['年份届次'][:12]),(y['P编号'],y['_src'],y['_line'],y['作品名'][:30],y['原始奖名'][:20],y['年份届次'][:12])]))
pc=collections.Counter((x['P编号']) for x in rows)
print('rows',len(rows),'dup P numbers:',[(p,c) for p,c in pc.items() if c>1])
for o in out: print(o[0],'|',o[1][:90]); [print('    ',t) for t in o[2]]
json.dump(out,open('/tmp/dups.json','w'),ensure_ascii=False)

# 排名稳健性模拟（F2）。用法：在研究笔记目录下运行 python3 tools/F2_排名稳健性模拟脚本.py
# 假设：各维度分数在评分线给出的区间内独立均匀分布；权重扰动为每项 ×U(0.7,1.3) 后归一化到 100。
# 这两种假设都是研究者设定，不是事实；结果只说明“在给定不确定性下名次有多稳”，不预测获奖。
import csv,random,statistics,re
R={}
for f in ['F1a_评分.csv','F1b_评分.csv']:
    for r in csv.DictReader(open(f,encoding='utf-8-sig')): R[r['候选ID']]=r
dims=['需求','赛道','差异','技术','数据','交付','验证','演示','后续']
W=[15,15,15,10,10,15,10,5,5]
def rng(s,v):
    m=re.findall(r'\d+(?:\.\d+)?',s)
    return (float(m[0]),float(m[1])) if len(m)>=2 else (v,v)
ids=list(R)
tot=lambda k,ww,get: sum(get(k,d)/5*w for d,w in zip(dims,ww))
base={k:tot(k,W,lambda k,d:float(R[k][d])) for k in ids}
lo={k:tot(k,W,lambda k,d:rng(R[k][d+'区间'],float(R[k][d]))[0]) for k in ids}
hi={k:tot(k,W,lambda k,d:rng(R[k][d+'区间'],float(R[k][d]))[1]) for k in ids}
random.seed(20261220); N=5000
t10={k:0 for k in ids}; t50=dict(t10); w10=dict(t10); w50=dict(t10); ranks={k:[] for k in ids}
for _ in range(N):
    s={k:tot(k,W,lambda k,d:random.uniform(*rng(R[k][d+'区间'],float(R[k][d])))) for k in ids}
    for i,k in enumerate(sorted(ids,key=lambda k:-s[k])):
        ranks[k].append(i+1); t10[k]+=i<10; t50[k]+=i<50
    ww=[w*random.uniform(0.7,1.3) for w in W]; t=sum(ww); ww=[x/t*100 for x in ww]
    s2={k:tot(k,ww,lambda k,d:float(R[k][d])) for k in ids}
    for i,k in enumerate(sorted(ids,key=lambda k:(-s2[k],-float(R[k]['交付']),-float(R[k]['数据'])))):
        w10[k]+=i<10; w50[k]+=i<50
S={r['候选ID']:int(r['主榜名次']) for r in csv.DictReader(open('../../交付成果/05a_排名快照（由05公式计算导出）.csv',encoding='utf-8-sig'))}
out=[]
for k in sorted(ids,key=lambda k:S[k]):
    rs=sorted(ranks[k])
    out.append([S[k],k,R[k]['项目名'],round(base[k],1),round(lo[k],1),round(hi[k],1),statistics.median(rs),rs[int(.1*N)],rs[int(.9*N)],round(t10[k]/N,3),round(t50[k]/N,3),round(w10[k]/N,3),round(w50[k]/N,3)])
with open('F2_排名稳健性模拟.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(['主榜名次','候选ID','项目名','保守总分','区间下限总分','区间上限总分','模拟名次中位数','模拟名次P10','模拟名次P90','区间抽样进前10概率','区间抽样进前50概率','权重扰动进前10比例','权重扰动进前50比例']); w.writerows(out)

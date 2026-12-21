# 重建 05 后：校验总分、名次唯一、比较旧 05a，输出变动，并重写 05a
import openpyxl,csv,sys
N='research_notes/国奖开源作品调研与选题决策/'
R={}
for f in ['F1a_评分.csv','F1b_评分.csv']:
    for r in csv.DictReader(open(N+f,encoding='utf-8-sig')): R[r['候选ID']]=r
dims=['需求','赛道','差异','技术','数据','交付','验证','演示','后续']
W={'主':[15,15,15,10,10,15,10,5,5],'创新':[15,10,22,13,10,10,10,5,5],'按时':[15,15,8,5,12,25,10,5,5]}
def tot(r,w,over=None):
    over=over or {}
    return sum(float(r[over.get(d,d)])/5*wi for d,wi in zip(dims,w))
wb=openpyxl.load_workbook('交付成果/05_五十项排名与分项评分.xlsx',data_only=True)
ws=wb['全部评分']; hdr=[c.value for c in ws[1]]; ix={h:i for i,h in enumerate(hdr)}
mism=0;data=[]
for row in ws.iter_rows(min_row=2,values_only=True):
    if row[0] not in R: continue
    r=R[row[0]]
    for k,v in {'主榜总分':tot(r,W['主']),'S-创新总分':tot(r,W['创新']),'S-按时总分':tot(r,W['按时']),'S-单人总分':tot(r,W['主'],{'交付':'交付_单人','赛道':'赛道_单人','数据':'数据_单人'}),'S-实验室总分':tot(r,W['主'],{'交付':'交付_实验室','数据':'数据_实验室','技术':'技术_实验室'})}.items():
        if abs(row[ix[k]]-v)>1e-6: mism+=1
    data.append(row)
print('mismatches',mism,'unique',sorted(r[ix['主榜名次']] for r in data)==list(range(1,len(R)+1)))
P='交付成果/05a_排名快照（由05公式计算导出）.csv'
old={r['候选ID']:int(r['主榜名次']) for r in csv.DictReader(open(P,encoding='utf-8-sig'))}
data.sort(key=lambda r:r[ix['主榜名次']])
print('moved',[(r[0],old[r[0]],r[ix['主榜名次']],r[ix['主榜总分']]) for r in data if old[r[0]]!=r[ix['主榜名次']]])
print('top10',[r[0] for r in data[:10]])
in50=sorted(r[0] for r in data if r[ix['主榜名次']]<=50); o50=sorted(k for k,v in old.items() if v<=50)
print('top50 same',in50==o50,'in',set(in50)-set(o50),'out',set(o50)-set(in50))
keep=['主榜名次','候选ID','项目名','一级方向','二级方向','需求','赛道','差异','技术','数据','交付','验证','演示','后续','主榜总分','S-创新名次','S-按时名次','S-单人名次','S-实验室名次','是否入选前50','证据置信度']
with open(P,'w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(keep)
    for r in data: w.writerow([round(r[ix[k]],2) if isinstance(r[ix[k]],float) else r[ix[k]] for k in keep])
ws=wb['情景比较']
for row in ws.iter_rows(values_only=True):
    v=[x for x in row if x is not None]
    if v and isinstance(v[0],int): print(' '.join(str(x)[:5] for x in v[:11]))

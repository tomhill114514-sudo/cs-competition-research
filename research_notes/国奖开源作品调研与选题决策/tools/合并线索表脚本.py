import csv, re, sys, collections
B='/home/user/cs-competition-research/research_notes/国奖开源作品调研与选题决策/'
O='/home/user/cs-competition-research/交付成果/'
remap={'C21b':'C21j','C21d':'C21k','C21e':'C21d','C21h':'C21l','C25':'C39'}  # R6 only
lines={'R2':'C01 计算机设计大赛','R3':'C04 系统能力大赛','R4':'C02 软件杯/C03 服创','R5':'C05-C18 高校计算机大赛/挑战杯等','R6':'AI/智能体/开源/鸿蒙/信安/软测'}
allrows=[]
for r in ['R2','R3','R4','R5','R6']:
    for row in csv.DictReader(open(B+f'{r}_leads.csv',encoding='utf-8-sig')):
        row={k.strip():(v or '').strip() for k,v in row.items() if k}
        row['研究线']=r
        if r=='R6':
            cid=row.get('赛事ID','')
            for old,new in remap.items():
                if re.fullmatch(old+r'(\b.*)?',cid) or cid==old:
                    row['赛事ID']=cid.replace(old,new,1); row['备注']=(row.get('备注','')+f'；赛事ID由{old}统一为{new}').strip('；')
        core=row.get('核心样本(是/否/待定)','')
        row['核心样本归类']='是' if core.startswith('是') else ('待定' if core.startswith('待定') else '否')
        ev=row.get('获奖证据等级','')
        row['证据等级归类']='A' if ev=='A' else ('A*' if ev.startswith('A*') else ('A（反向）' if '反向' in ev else ev[:1]))
        st=row.get('严格开源子集(是/否)','')
        row['严格开源归类']='是' if st.startswith('是') else ('待定' if st.startswith('待定') else '否')
        allrows.append(row)
cols=['P编号','研究线','核心样本归类','证据等级归类','严格开源归类']
base=list(csv.DictReader(open(B+'R2_leads.csv',encoding='utf-8-sig')).fieldnames)
base=[c.strip() for c in base]
cols+= [c for c in base if c not in cols]
core=[x for x in allrows if x['核心样本归类']=='是']
rest=[x for x in allrows if x['核心样本归类']!='是']
def w(path,rows):
    with open(path,'w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); wr.writeheader(); wr.writerows(rows)
core.sort(key=lambda x:x['P编号']); rest.sort(key=lambda x:x['P编号'])
w(O+'02_获奖项目与仓库证据.csv',core)
w(O+'02b_待核实及排除样本表.csv',rest)
ids=collections.Counter(x['P编号'] for x in allrows)
print('total',len(allrows),'core',len(core),'rest',len(rest),'dupIDs',[k for k,v in ids.items() if v>1])
c=collections.Counter((x['研究线'],x['证据等级归类']) for x in core); print('core by line/ev',dict(c))
print('strict in core',sum(1 for x in core if x['严格开源归类']=='是'))
print('core by 赛事', collections.Counter(x['赛事ID'][:4] for x in core))

# ---- 应用人工修订（tools/人工修订.csv）并重写交付文件 ----
import fnmatch
ov=list(csv.DictReader(open(B+'tools/人工修订.csv',encoding='utf-8')))
log=[]
for o in ov:
    for x in allrows:
        pid=x['P编号']
        if o['P编号'].endswith('*'):
            if not (x.get('赛事ID','').startswith(o['P编号'][:-1]) and (x['证据等级归类']=='A' or x['证据等级归类'].startswith('A†'))): continue
        elif pid!=o['P编号']: continue
        if o['操作']=='替换AIpro':
            for k in list(x.keys()):
                if isinstance(x[k],str) and 'AIpro' in x[k]: x[k]=x[k].replace('AIpro',o['新值']); log.append((pid,k))
        elif o['操作']=='设置': x[o['字段']]=o['新值']; log.append((pid,o['字段']))
        elif o['操作']=='追加': x[o['字段']]=(x.get(o['字段'],'')+'；'+o['新值']).strip('；'); log.append((pid,o['字段']))
core=[x for x in allrows if x['核心样本归类']=='是']; rest=[x for x in allrows if x['核心样本归类']!='是']
core.sort(key=lambda x:x['P编号']); rest.sort(key=lambda x:x['P编号'])
w(O+'02_获奖项目与仓库证据.csv',core); w(O+'02b_待核实及排除样本表.csv',rest)
print('applied',len(log),'| core',len(core),'rest',len(rest))
print('core ev',collections.Counter(x['证据等级归类'] for x in core))
print('strict in core',sum(1 for x in core if x['严格开源归类']=='是'))

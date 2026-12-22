# 汇编 06_五十个原创项目详卡.md（协调者）。名次/总分/情景名次一律以 05a 为准；评分修订过的卡插入修订说明。
import csv,re,glob,sys
N='research_notes/国奖开源作品调研与选题决策/'
O='交付成果/'
S={r['候选ID']:r for r in csv.DictReader(open(O+'05a_排名快照（由05公式计算导出）.csv',encoding='utf-8-sig'))}
dims=['需求','赛道','差异','技术','数据','交付','验证','演示','后续']
# 修订记录：从 F3 表格中抽取 “| # | 日期 | ID | 维度 | 原分 | 新分 |”
rev={}
for line in open(N+'F3_评分修订记录.md',encoding='utf-8'):
    m=re.match(r'\|\s*(\d+)\s*\|\s*([\d-]+)\s*\|\s*(K\d{3})\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|',line)
    if m: rev.setdefault(m.group(3),[]).append((m.group(1),m.group(4).strip(),m.group(5).strip(),m.group(6).strip()))
cards={}; summaries=[]
for f in sorted(glob.glob(N+'J[1-9]_项目卡_*.md')):
    s=open(f,encoding='utf-8').read()
    body=s.split('\n## 本批小结')[0] if '\n## 本批小结' in s else s
    m=re.search(r'\n## 本批小结.*',s,re.S)
    if m: summaries.append((f.split('/')[-1],m.group(0).strip()))
    parts=re.split(r'\n(?=### 第\d+名 K\d{3})',body)
    for p in parts[1:]:
        k=re.match(r'### 第\d+名 (K\d{3})',p).group(1)
        cards[k]=(f.split('/')[-1],p.rstrip())
top=[r for r in sorted(S.values(),key=lambda r:int(r['主榜名次'])) if int(r['主榜名次'])<=50]
missing=[r['候选ID'] for r in top if r['候选ID'] not in cards]
if missing: print('MISSING CARDS',missing)
def fix(k,txt):
    r=S[k]; n=int(r['主榜名次'])
    lines=txt.split('\n')
    lines[0]=f"### 第{n:02d}名 {k} {r['项目名']}"
    t='\n'.join(lines)
    # 表头数据行：以“| 名次 | 候选 ID”表的第三行为数据行
    row=f"| {n} | {k} | {r['一级方向']} | {r['二级方向']} | {float(r['主榜总分']):g} | {r['证据置信度']} | {r['S-创新名次']} / {r['S-按时名次']} / {r['S-单人名次']} / {r['S-实验室名次']} |"
    t,c=re.subn(r'(\| 名次 \| 候选 ID[^\n]*\n\|[-| ]+\|\n)\|[^\n]*\|',lambda m:m.group(1)+row,t,count=1)
    if c==0: print('HEADER TABLE NOT FOUND',k)
    note='> 【协调者合并注】表头的名次、总分与情景名次已按最新 05 表（F3 修订后）更新；卡内“转向 Kxxx（第 N 名）”等指引的名次也已同步；其余正文提到的名次与模拟频率以写卡时版本为准，最新值见 `F2_排名解读与稳健性.md` 与 `F2_排名稳健性模拟.csv`。'
    if k in rev:
        items='；'.join(f"#{a} {d}：{o} → {nn}" for a,d,o,nn in rev[k])
        sc='、'.join(f"{d}{r[d]}" for d in dims)
        note+=f"\n> 【评分修订】本项在写卡后经协调者裁定改分（{items}；详见 `F3_评分修订记录.md`）。**第 12 部分分项分表若与此不同，以此为准**：{sc}，主榜总分 {float(r['主榜总分']):g}。"
    # 卡内“Kxxx（…第 N 名…）”形式的转向/并入指引，名次同步为最新 05a（历史叙述不带括号，不改）
    def sync(m):
        q=m.group(1)
        return m.group(0) if q not in S else m.group(1)+m.group(2)+'（'+m.group(3)+'第 '+S[q]['主榜名次']+' 名'
    t=re.sub(r'(K\d{3})([^K（\n|]{0,30})（([^（）\n|]*?)第 ?\d+ ?名',sync,t)
    t=re.sub(r'(\| 名次 \| 候选 ID[^\n]*\n\|[-| ]+\|\n\|[^\n]*\|\n)',lambda m:m.group(1)+'\n'+note+'\n',t,count=1)
    return t
L=['# 06 五十个原创项目详卡','',
'> 版本：2026-12-21（第四批汇编）。研究截止日 2026-12-19；评分以 `05_五十项排名与分项评分.xlsx` 为准（含 `research_notes/国奖开源作品调研与选题决策/F3_评分修订记录.md` 中全部已采纳修订）。',
'> 结构：第一部分“排名解读与稳健性”（第 1 vs 第 2、第 10 vs 第 11、第 50 名为何保留、四个情景、差异分 ≤1.5 的项目）→ 第二部分“50 张项目卡”（按主榜名次，每张 12 部分：一句话、场景与痛点、国奖案例借鉴、最接近现有方案、赛事与赛道、技术路线、数据、范围与资源、验证设计、90 秒演示、风险与决策、评分）→ 附录一“因评分修订移出前 50 的项目卡”→ 附录二“各批复核意见与重叠分析”。',
'> 读法：已观测值一律为“无（尚未实验）”，目标值均为“目标（待验证）”；无用户调研的场景一律标【假设·待验证需求】。本排名只反映用户设定的资源与目标（3 人×10 小时/周×12 周≈360 人时，约 2000 元，普通笔记本），不是官方评分，不预测获奖概率。',
'> 标签：【事实】已打开原始材料核实；【声称】作者/README 自述；【推断（置信度）】；【建议】；【假设·待验证】；【未核实】。','',
'## 五十项速查表','',
'| 名次 | ID | 项目 | 一级方向 | 主榜总分 | 置信度 | 情景名次（创新/按时/单人/实验室） |','|---:|---|---|---|---:|---|---|']
for r in top:
    L.append(f"| {r['主榜名次']} | {r['候选ID']} | {r['项目名']} | {r['一级方向']} | {float(r['主榜总分']):g} | {r['证据置信度']} | {r['S-创新名次']}/{r['S-按时名次']}/{r['S-单人名次']}/{r['S-实验室名次']} |")
L+=['','---','','# 第一部分　排名解读与稳健性（原 F2）','']
f2=open(N+'F2_排名解读与稳健性.md',encoding='utf-8').read()
f2=re.sub(r'^# .*\n','',f2,count=1)
L.append(f2.strip())
L+=['','---','','# 第二部分　50 张项目卡','']
for r in top:
    k=r['候选ID']
    if k in cards: L+=[fix(k,cards[k][1]),'','---','']
extra=[k for k in cards if int(S[k]['主榜名次'])>50]
if extra:
    L+=['# 附录一　因评分修订移出前 50 的项目卡（参考）','','以下项目写卡时在前 50，之后经 F3 修订移出。保留原卡供对照，名次与总分已按最新 05 表更新。','']
    for k in sorted(extra,key=lambda k:int(S[k]['主榜名次'])):
        t=fix(k,cards[k][1]); t=t.replace(f"### 第{int(S[k]['主榜名次']):02d}名 ",f"### （已移出前 50，现第 {S[k]['主榜名次']} 名）",1)
        L+=[t,'','---','']
L+=['# 附录二　各批复核意见与重叠分析（项目卡代理原文，改分建议的裁定见 F3）','']
for fn,sm in summaries:
    L+=[f'## {fn.replace(".md","")}','',re.sub(r'^## 本批小结\s*','',sm).replace('\n### ','\n### '),'']
open(O+'06_五十个原创项目详卡.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('cards',sum(1 for r in top if r['候选ID'] in cards),'missing',len(missing),'extra',[k for k in cards if int(S[k]['主榜名次'])>50])

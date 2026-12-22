# 汇编 04_方向地图与选题推导.md 与 04a_全部候选表与去留理由.csv（协调者，2026-12-20）
import csv,re,collections,os
N='research_notes/国奖开源作品调研与选题决策/'
O='交付成果/'
E2=list(csv.DictReader(open(N+'E2_候选池.csv',encoding='utf-8-sig')))
S={r['候选ID']:r for r in csv.DictReader(open(O+'05a_排名快照（由05公式计算导出）.csv',encoding='utf-8-sig'))}
F={}
for f in ['F1a_评分.csv','F1b_评分.csv']:
    for r in csv.DictReader(open(N+f,encoding='utf-8-sig')): F[r['候选ID']]=r
dims=['需求','赛道','差异','技术','数据','交付','验证','演示','后续']
# ---- 04a csv
hdr=list(E2[0].keys())+['评分阶段','主榜名次','主榜总分','最终去留','评分后未入选或淘汰的重考条件']
rows=[]
for r in E2:
    k=r['候选ID']; c=r['粗筛结论']
    if k in S:
        n=int(S[k]['主榜名次'])
        fin='入选前50' if n<=50 else '评分后未入选（第%d名）'%n
        rows.append(list(r.values())+['已评分',n,S[k]['主榜总分'],fin,'' if n<=50 else F[k]['会改变排名的新证据']])
    elif c.startswith('合并'):
        rows.append(list(r.values())+['未单独评分','','',c+'（合并后随主候选去留）',''])
    else:
        rows.append(list(r.values())+['未评分','','','粗筛淘汰',''])
with open(O+'04a_全部候选表与去留理由.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(hdr); w.writerows(rows)
# ---- per-direction stats
dname={}
e1=open(N+'E1_方向地图与推导.md',encoding='utf-8').read()
for m in re.finditer(r'^### (D\d\d) (.+)$',e1,re.M): dname[m.group(1)]=m.group(2).strip()
d=collections.defaultdict(lambda:[0,0,0,0,0,[]])
for r in E2:
    D=r['一级方向']; d[D][0]+=1
    if not r['粗筛结论'].startswith('合并'): d[D][1]+=1
    k=r['候选ID']
    if k in S:
        d[D][2]+=1; n=int(S[k]['主榜名次'])
        if n<=50: d[D][3]+=1
        if n<=10: d[D][4]+=1; d[D][5].append((n,f"{k}（第{n}）"))
def demote(text):
    out=[]
    for line in text.split('\n'):
        m=re.match(r'^(#{1,5}) ',line)
        out.append('#'+line if m else line)
    return '\n'.join(out)
def body(path):
    t=open(path,encoding='utf-8').read()
    t=re.sub(r'^# .*\n','',t,count=1)   # drop H1 title
    return demote(t)
not50=[S[k] for k in S if int(S[k]['主榜名次'])>50]
not50.sort(key=lambda r:int(r['主榜名次']))
L=[]
L.append('# 04 方向地图与选题推导\n')
L.append('> 版本：2026-12-22（第三批完成后汇编，之后随评分修订和名单核对更新）。研究截止日 2026-12-19；名单核对与追加核查做到 2026-12-22。')
L.append('> 本文件展示选题如何一步步推导出来：第〇部分“推导总览”（漏斗与各方向去向）→ 第一部分“方向地图”（17 个一级方向、44 个二级方向、拥挤度、数据入口，原 E1）→ 第二部分“候选池与粗筛”（183 个初始候选、去重、可行性审查、65 项短名单、10 个看似热门但淘汰的题，原 E2）→ 第三部分“评分后的去留”（65 → 50）。')
L.append('> 配套数据：`04a_全部候选表与去留理由.csv`（183 行，每行含一句话任务、主要技术贡献、验证方式、粗筛结论与理由、合并去向、评分名次与最终去留）；`05_五十项排名与分项评分.xlsx`（评分）。方向推导的中间数据 `E1_国奖主题频次.csv`、`E1_数据入口清单.csv`（DE01–DE58）在 `research_notes/国奖开源作品调研与选题决策/`。')
L.append('> 标签：【事实】已打开原始材料核实；【声称】作者/宣传自述；【推断（置信度）】研究推理；【建议】；【假设·待验证】；【未核实】。获奖样本只有获奖者，计数只说明“拥挤”，不说明获奖概率；检索结果少 ≠ 空白市场。\n')
L.append('---\n\n# 第〇部分　推导总览\n')
L.append('## 1. 漏斗\n')
L.append('| 层级 | 数量 | 做法 | 详见 |\n|---|---:|---|---|')
L.append('| 一级方向 | 17 | 服务人群 × 高频任务 × 能拿到的数据 × 可验证的改善，四轴交叉；以 4C 2022–2023 官方名单 4,923 行的主题频次、服创 A 类命题、R3/R5/R6 研究线聚类和现实需求证据为输入 | 第一部分 §1–§4 |')
L.append('| 二级方向 | 44 | 每个一级方向展开 2–3 个可落到具体任务的子方向 | 第一部分 §5 |')
L.append('| 初始候选 | 183 | 每个子方向用生成算子（换任务类型、换验证方式、换服务人群等）产生候选，固定编号 K001–K183 | 第二部分 §1 |')
L.append('| 去重后 | 133 | 合并只换行业名、换模型、换界面而流程与指标实质相同的题（合并 50 项） | 第二部分 §2 |')
L.append('| 进入评分 | 65 | 可行性审查（私有数据、不可负担设备、授权、超学期试验、赛道不接受）淘汰 68 项 | 第二部分 §3–§4 |')
L.append('| 主榜前 50 | 50 | 九维评分（0–5 分 × 权重，满分 100）公式计分；同分优先更快验证、资源风险更低 | 第三部分、05 表 |')
L.append('| 前 10 / 前 3 | 10 / 3 | 前 10 写开题方案，前 3 写开工计划 | 07 |\n')
L.append('## 2. 各一级方向的去向\n')
L.append('| 方向 | 名称 | 初始候选 | 去重后 | 进入评分 | 前 50 | 前 10 |\n|---|---|---:|---:|---:|---:|---|')
tot=[0]*5
for D in sorted(d):
    v=d[D]; L.append(f"| {D} | {dname.get(D,'')} | {v[0]} | {v[1]} | {v[2]} | {v[3]} | {'、'.join(x[1] for x in sorted(v[5])) if v[5] else '—'} |")
    for i in range(5): tot[i]+=v[i]
L.append(f"| 合计 | | {tot[0]} | {tot[1]} | {tot[2]} | {tot[3]} | {tot[4]} |\n")
n50=sum(1 for D in d if d[D][3]>0); t10={D:d[D][4] for D in d if d[D][4]>0}
desc='，'.join(f"{D} {dname.get(D,'').split('（')[0]} {n} 项" for D,n in sorted(t10.items(),key=lambda x:(-x[1],x[0])))
L.append(f"【事实·计算】前 50 覆盖 {n50} 个一级方向（共 17 个）；前 10 分布在 {len(t10)} 个方向（{desc}），没有一项是通用聊天助手。名次以修订后的 05 表为准（评分修订见 `research_notes/国奖开源作品调研与选题决策/F3_评分修订记录.md`）。")
L.append('【推断·中】前 10 集中在“有公开基准或确定性校验器”的题（如编程测试、SQL 执行结果、跨域公开数据集、eBPF 可复现负载）。这是评分模型中“效果可验证性”“数据、授权与环境”“学期内交付能力”三项合计 35 分的直接结果，不说明其他方向价值更低；用户能接触真实用户（如校园、社区、农技站）时，需求分会上升，排名随之变化（见 `research_notes/国奖开源作品调研与选题决策/F2_排名解读与稳健性.md`）。\n')
L.append('---\n\n# 第一部分　方向地图（原 E1）\n')
L.append(body(N+'E1_方向地图与推导.md'))
L.append('\n---\n\n# 第二部分　候选池与粗筛（原 E2）\n')
L.append(body(N+'E2_候选池与粗筛.md'))
L.append('\n---\n\n# 第三部分　评分后的去留（65 → 50）\n')
L.append('评分方法、权重、四个情景与稳健性模拟见 05 表与 `F2_排名解读与稳健性.md`；逐项评分理由见 `research_notes/国奖开源作品调研与选题决策/F1a_评分依据.md`、`F1b_评分依据.md`。\n')
L.append('## 1. 评分后未入选前 50 的 15 项\n')
L.append('| 主榜名次 | ID | 项目 | 总分 | 最低的维度（≤2 分） | 未入选的主因 | 会让它重新入选的新证据 |\n|---:|---|---|---:|---|---|---|')
for r in not50:
    k=r['候选ID']; f=F[k]
    low='、'.join(f"{dd}{f[dd]}" for dd in dims if float(f[dd])<=2) or '无（各项均 >2，总分不足）'
    reason=f['评分理由摘要'].replace('|','/').replace('\n',' ')
    L.append(f"| {r['主榜名次']} | {k} | {r['项目名']} | {r['主榜总分']} | {low} | {reason} | {f['会改变排名的新证据'].replace('|','/').replace(chr(10),' ')} |")
import re as _re
_nl2=sum(1 for r in not50 if float(F[r['候选ID']]['差异'])<=2); _nl15=sum(1 for r in not50 if float(F[r['候选ID']]['差异'])<=1.5)
_in50=[r for r in S.values() if r['是否入选前50']=='入选']; _m15=sum(1 for r in _in50 if float(r['差异'])<=1.5)
_sc=lambda a,b:[float(r['主榜总分']) for r in S.values() if a<=int(r['主榜名次'])<=b]
_hi=max(_sc(45,50)); _lo=min(_sc(51,57)); _gap=_hi-_lo
_f3=open(N+'F3_评分修订记录.md',encoding='utf-8').read(); _nrev=len(set(_re.findall(r'^\| (\d+) \| 2026', _f3, flags=_re.M)))
L.append(f'\n【事实·计算】{len(not50)} 项中 {_nl2} 项的差异分 ≤2（其中 {_nl15} 项 ≤1.5）；评分线或项目卡为这些项核实到近乎相同的开源工具或产品（如 K170 对 promptfoo、K173 对多个 LLM 评审校准仓库、K064 对参考文献核验工具 bibtex-verifier 与中文 research-citation-auditor、K150 对化验单解读开源实现 report-interpreter、K160 对碳核算开源实现 CarbonFlow）。'+'唯一差异分 >2 的 K020 卡在数据（2 分：须教师授权的真实答案，尚未取得；公开备选 ASAP-SAS 为英文且未标许可）与交付（3 分）；K118（数据 2，政府开放数据平台在本研究环境打不开）、K108（交付 2.5）、K084（交付 3）也同时受数据或交付拖累。'+f'【推断·中】第 51–57 名与第 45–50 名的分差 ≤{_gap:.1f} 分，远小于单项区间带来的总分不确定性（约 ±10 分），具体见 F2 §4。\n')
L.append('## 2. 去留的三条硬规则（回顾）\n')
L.append('1. 不先定排名再倒推分数：所有分数由两条评分线（F1a 33 项、F1b 32 项）逐项打出后，再由 05 表公式求和排序；协调者不手工调整名次；分数只在项目卡与开题阶段按亲自打开的新证据修订，共 '+str(_nrev)+' 次，逐条记在 `F3_评分修订记录.md`，每次修订后重建 05 表。')
L.append('2. 已有近乎相同工具的题不手工删除，而是让差异分压低总分；仍留在前 50 的 '+str(_m15)+' 项差异分 ≤1.5 的题在项目卡中写“第一周必须证明的增量”和停止条件（F2 §6）。')
L.append('3. 全部 183 个候选（含合并与淘汰）保留在 `04a_全部候选表与去留理由.csv`，可回查任何一题为何未进入主榜。')
open(O+'04_方向地图与选题推导.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('ok',len(rows))

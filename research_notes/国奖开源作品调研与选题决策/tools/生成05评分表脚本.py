# 生成 05_五十项排名与分项评分.xlsx（公式驱动）
import csv, sys, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.comments import Comment

N='/home/user/cs-competition-research/research_notes/国奖开源作品调研与选题决策/'
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/user/cs-competition-research/交付成果/05_五十项排名与分项评分.xlsx'
SRC=sys.argv[2:] if len(sys.argv)>2 else [N+'F1a_评分.csv',N+'F1b_评分.csv']
DIMS=['需求','赛道','差异','技术','数据','交付','验证','演示','后续']
DIMNAME=['需求价值与用户可接触性','赛道匹配','差异化与原创空间','技术贡献','数据、授权与环境','学期内交付能力','效果可验证性','现场演示与答辩','后续发展价值']
SC=['主榜','S-创新','S-按时','S-单人','S-实验室']
W={'主榜':[15,15,15,10,10,15,10,5,5],'S-创新':[15,10,22,13,10,10,10,5,5],'S-按时':[15,15,8,5,12,25,10,5,5],'S-单人':[15,15,15,10,10,15,10,5,5],'S-实验室':[15,15,15,10,10,15,10,5,5]}
EXTRA=['交付_单人','赛道_单人','数据_单人','交付_实验室','数据_实验室','技术_实验室']
rows=[]
for p in SRC:
    for r in csv.DictReader(open(p,encoding='utf-8-sig')):
        r={k.strip():(v or '').strip() for k,v in r.items() if k}
        if not r.get('候选ID'): continue
        r['_src']=p.split('/')[-1]
        rows.append(r)
def num(x):
    try: return float(x)
    except: 
        m=re.search(r'\d+(\.\d+)?',x or ''); return float(m.group()) if m else None
def rng(x,base):
    m=re.findall(r'\d+(?:\.\d+)?',x or '')
    if len(m)>=2: return float(m[0]),float(m[1])
    return base,base
F=Font(name='Arial',size=10); FB=Font(name='Arial',size=10,bold=True); FIN=Font(name='Arial',size=10,color='0000FF'); FL=Font(name='Arial',size=10,color='008000')
HF=PatternFill('solid',fgColor='D9E1F2'); YF=PatternFill('solid',fgColor='FFF2CC')
thin=Side(style='thin',color='BFBFBF'); BD=Border(left=thin,right=thin,top=thin,bottom=thin)
wb=Workbook()
# ---------- 说明 ----------
ws=wb.active; ws.title='说明与来源'
info=[
('05 五十项排名与分项评分（选题决策模型）',''),
('性质','本表只反映用户设定的资源与目标（3 人×10 小时/周×12 周≈360 人时，新增预算约 2000 元，普通笔记本），不是任何赛事的官方评分，也不能用来预测获奖概率。'),
('计算方法','每个维度 0–5 分；总分 = Σ（单项得分 ÷ 5 × 权重），满分 100。权重见“权重”表；总分、名次、前 50、情景比较全部由公式计算，修改蓝色输入格后自动重算（需在 Excel/LibreOffice 中打开以重算）。'),
('打分规则','先逐项打分再算总分，禁止先定排名再倒推分数；未知项不机械给 0 或 5，用保守分进入总分，另在“分数区间”表给出低–高区间；“证据置信度”另列。细则见 research_notes/国奖开源作品调研与选题决策/00_研究规范与共享约定.md 第 12 节。'),
('同分规则','用户规定：同分优先能更快验证且资源风险低的项目。实现为排序键 = 总分 + 学期内交付能力/1000 + 数据授权与环境/10000 + 行号/10^7（最后一项仅为保证名次唯一，不改变实质排序）。'),
('情景调整','S-创新、S-按时：只改权重（见权重表）。S-单人（1 人、约 500 元、120 人时）与 S-实验室（5 人、有实验室 GPU/硬件/导师）：权重同主榜，但用重打的“交付/赛道/数据”（单人）或“交付/数据/技术”（实验室）分数替换对应维度。'),
('颜色约定','蓝色字 = 手工输入（分数、权重）；黑色字 = 公式；绿色字 = 跨表引用；黄色底 = 关键假设或需用户确认的格。'),
('数据来源','评分输入来自 '+'、'.join(sorted(set(r['_src'] for r in rows)))+'（评分线逐项核查最接近现有方案、数据入口与赛道规则后打分），评分依据全文见同名 *_评分依据.md；项目卡阶段依新证据所做的改分记在 F3_评分修订记录.md，并已写回上述 CSV（该行“评分理由摘要”末尾注明“协调者修订”）；候选来源 E2_候选池.csv；方向来源 E1_方向地图与推导.md；赛事规则来源 01_赛事与赛道地图.csv。'),
('局限','分数是研究者基于公开资料的判断，置信度“低”的项目分数波动大；需求价值多为待验证需求（未做用户调研）；赛道规则以最新已发布规则为准，2027 届规则截至 2026-12-19 均未发布。'),
]
for i,(a,b) in enumerate(info,1):
    ws.cell(i,1,a).font=FB; c=ws.cell(i,2,b); c.font=F; c.alignment=Alignment(wrap_text=True,vertical='top')
ws.column_dimensions['A'].width=14; ws.column_dimensions['B'].width=110
ws.cell(1,1).font=Font(name='Arial',size=13,bold=True)
# ---------- 权重 ----------
wsw=wb.create_sheet('权重')
wsw.cell(1,1,'维度').font=FB
for j,s in enumerate(SC):
    c=wsw.cell(1,2+j,s); c.font=FB; c.fill=HF
for i,d in enumerate(DIMNAME):
    wsw.cell(2+i,1,d).font=F
    for j,s in enumerate(SC):
        c=wsw.cell(2+i,2+j,W[s][i]); c.font=FIN; c.border=BD
wsw.cell(11,1,'合计（应为 100）').font=FB
for j in range(len(SC)):
    c=wsw.cell(11,2+j,f'=SUM({L(2+j)}2:{L(2+j)}10)'); c.font=FB
wsw.cell(13,1,'说明').font=FB
wsw.cell(13,2,'主榜权重由用户在任务书中给定；S-创新/S-按时为研究者公开的调整方案；S-单人/S-实验室权重不变、改用重打分数。').font=F
wsw.column_dimensions['A'].width=26
for j in range(len(SC)): wsw.column_dimensions[L(2+j)].width=11
# ---------- 全部评分 ----------
wa=wb.create_sheet('全部评分')
hdr=['候选ID','项目名','一级方向','二级方向']+DIMS+EXTRA+['主榜总分','排序键','主榜名次','S-创新总分','S-创新名次','S-按时总分','S-按时名次','S-单人总分','S-单人名次','S-实验室总分','S-实验室名次','是否入选前50','证据置信度','关键假设','最接近现有方案','最接近现有方案链接','关键差异与被质疑点','最接近国奖案例','适配赛事与条款','数据入口与许可','数据核实状态','评分理由摘要','会改变排名的新证据','评分来源']
for j,h in enumerate(hdr,1):
    c=wa.cell(1,j,h); c.font=FB; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=BD
n=len(rows); last=1+n
col={h:L(j) for j,h in enumerate(hdr,1)}
def wref(sc,i): return f"权重!${L(2+SC.index(sc))}${2+i}"
for k,r in enumerate(rows):
    i=2+k
    for h in ['候选ID','项目名','一级方向','二级方向']: wa[f"{col[h]}{i}"]=r.get(h,''); wa[f"{col[h]}{i}"].font=F
    for h in DIMS+EXTRA:
        v=num(r.get(h,''))
        if v is None and h in EXTRA: v=num(r.get(h.split('_')[0],''))
        c=wa[f"{col[h]}{i}"]; c.value=v; c.font=FIN; c.number_format='0.0'
    def tot(sc,subs):
        terms=[]
        for d_i,d in enumerate(DIMS):
            cc=subs.get(d,d)
            terms.append(f"{col[cc]}{i}*{wref(sc,d_i)}")
        return '=('+'+'.join(terms)+')/5'
    wa[f"{col['主榜总分']}{i}"]=tot('主榜',{})
    wa[f"{col['排序键']}{i}"]=f"={col['主榜总分']}{i}+{col['交付']}{i}/1000+{col['数据']}{i}/10000+ROW()/10000000"
    wa[f"{col['主榜名次']}{i}"]=f"=RANK({col['排序键']}{i},${col['排序键']}$2:${col['排序键']}${last},0)"
    for sc,subs in [('S-创新',{}),('S-按时',{}),('S-单人',{'交付':'交付_单人','赛道':'赛道_单人','数据':'数据_单人'}),('S-实验室',{'交付':'交付_实验室','数据':'数据_实验室','技术':'技术_实验室'})]:
        wa[f"{col[sc+'总分']}{i}"]=tot(sc,subs)
        key=f"{col[sc+'总分']}{i}+{col[subs.get('交付','交付')]}{i}/1000+{col[subs.get('数据','数据')]}{i}/10000+ROW()/10000000"
        rngk=f"${col[sc+'总分']}$2:${col[sc+'总分']}${last}"
        # 名次：总分降序；同分按交付、数据
        wa[f"{col[sc+'名次']}{i}"]=f"=SUMPRODUCT(--(({rngk}+${col[subs.get('交付','交付')]}$2:${col[subs.get('交付','交付')]}${last}/1000+${col[subs.get('数据','数据')]}$2:${col[subs.get('数据','数据')]}${last}/10000+ROW({rngk})/10000000)>({key})))+1"
    wa[f"{col['是否入选前50']}{i}"]=f'=IF({col["主榜名次"]}{i}<=50,"入选","未入选")'
    for h in ['主榜总分','S-创新总分','S-按时总分','S-单人总分','S-实验室总分']: wa[f"{col[h]}{i}"].number_format='0.0'
    wa[f"{col['排序键']}{i}"].number_format='0.0000'
    for h in hdr[hdr.index('证据置信度'):]:
        key={'评分来源':'_src'}.get(h,h); c=wa[f"{col[h]}{i}"]; c.value=r.get(key,''); c.font=F
    for h in ['主榜总分','排序键','主榜名次','S-创新总分','S-创新名次','S-按时总分','S-按时名次','S-单人总分','S-单人名次','S-实验室总分','S-实验室名次','是否入选前50']:
        wa[f"{col[h]}{i}"].font=F
wa.freeze_panes='E2'
for j,h in enumerate(hdr,1):
    wa.column_dimensions[L(j)].width=8 if (h in DIMS+EXTRA or '名次' in h) else (10 if '总分' in h or h=='排序键' else (28 if h=='项目名' else 16))
wa.cell(last+2,1,'注：蓝色分数为评分线输入（0–5，可 0.5）；总分与名次为公式。名次用排序键（含同分规则）计算。').font=F
# ---------- 分数区间 ----------
wr=wb.create_sheet('分数区间')
h2=['候选ID','项目名']+[d+'_低' for d in DIMS]+[d+'_高' for d in DIMS]+['主榜总分_低','主榜总分(保守)','主榜总分_高']
for j,h in enumerate(h2,1):
    c=wr.cell(1,j,h); c.font=FB; c.fill=HF; c.border=BD
for k,r in enumerate(rows):
    i=2+k
    wr.cell(i,1,f"=全部评分!A{i}").font=FL; wr.cell(i,2,f"=全部评分!B{i}").font=FL
    for d_i,d in enumerate(DIMS):
        base=num(r.get(d,'')) or 0
        lo,hi=rng(r.get(d+'区间',''),base)
        wr.cell(i,3+d_i,min(lo,base)).font=FIN; wr.cell(i,12+d_i,max(hi,base)).font=FIN
    lo_terms='+'.join(f"{L(3+d)}{i}*{wref('主榜',d)}" for d in range(9))
    hi_terms='+'.join(f"{L(12+d)}{i}*{wref('主榜',d)}" for d in range(9))
    wr.cell(i,21,f"=({lo_terms})/5").number_format='0.0'
    wr.cell(i,22,f"=全部评分!{col['主榜总分']}{i}").number_format='0.0'; wr.cell(i,22).font=FL
    wr.cell(i,23,f"=({hi_terms})/5").number_format='0.0'
wr.freeze_panes='C2'
wr.cell(last+2,1,'注：区间来自评分线给出的“X区间”字段；未给区间的维度视为与保守分相同。区间不进入主榜排序，只用于看排名对假设的敏感度。').font=F
# ---------- 前50排名 ----------
wt=wb.create_sheet('前50排名')
h3=['名次','候选ID','项目名','一级方向','二级方向']+DIMNAME+['主榜总分','总分区间(低–高)','证据置信度','评分理由摘要','会改变排名的新证据']
for j,h in enumerate(h3,1):
    c=wt.cell(1,j,h); c.font=FB; c.fill=HF; c.alignment=Alignment(wrap_text=True); c.border=BD
R=f"全部评分!${col['主榜名次']}$2:${col['主榜名次']}${last}"
def idx(colname,rank_cell,txt=False): return f"=INDEX(全部评分!${col[colname]}$2:${col[colname]}${last},MATCH({rank_cell},{R},0))"+('&""' if txt else '')
for rk in range(1,min(50,n)+1):
    i=1+rk
    wt.cell(i,1,rk).font=F
    for j,h in enumerate(['候选ID','项目名','一级方向','二级方向'],2): wt.cell(i,j,idx(h,f"$A{i}",True)).font=FL
    for d_i,d in enumerate(DIMS): 
        c=wt.cell(i,6+d_i,idx(d,f"$A{i}")); c.font=FL; c.number_format='0.0'
    c=wt.cell(i,15,idx('主榜总分',f"$A{i}")); c.font=FL; c.number_format='0.0'
    wt.cell(i,16,f'=TEXT(INDEX(分数区间!$U$2:$U${last},MATCH(B{i},分数区间!$A$2:$A${last},0)),"0.0")&"–"&TEXT(INDEX(分数区间!$W$2:$W${last},MATCH(B{i},分数区间!$A$2:$A${last},0)),"0.0")').font=FL
    for j,h in enumerate(['证据置信度','评分理由摘要','会改变排名的新证据'],17): wt.cell(i,j,idx(h,f"$A{i}",True)).font=FL
wt.freeze_panes='C2'
for j,wd in enumerate([6,9,30,14,14]+[9]*9+[9,14,10,60,50],1): wt.column_dimensions[L(j)].width=wd
# ---------- 情景比较 ----------
wc=wb.create_sheet('情景比较')
wc.cell(1,1,'各情景前 10 名（公式自动随分数与权重更新）').font=Font(name='Arial',size=12,bold=True)
for s_i,sc in enumerate(SC):
    c0=1+s_i*3
    wc.cell(3,c0,sc).font=FB; wc.cell(3,c0).fill=HF
    wc.cell(4,c0,'名次').font=FB; wc.cell(4,c0+1,'候选ID｜项目名').font=FB
    rcol=col['主榜名次'] if sc=='主榜' else col[sc+'名次']
    RR=f"全部评分!${rcol}$2:${rcol}${last}"
    for rk in range(1,11):
        wc.cell(4+rk,c0,rk).font=F
        wc.cell(4+rk,c0+1,f'=INDEX(全部评分!$A$2:$A${last},MATCH({rk},{RR},0))&"｜"&INDEX(全部评分!$B$2:$B${last},MATCH({rk},{RR},0))').font=FL
base=17
wc.cell(base,1,'主榜前 15 名在各情景下的名次与稳定性').font=Font(name='Arial',size=12,bold=True)
hh=['主榜名次','候选ID','项目名']+[s+'名次' for s in SC[1:]]+['进入前10的情景数(共5)','判断']
for j,h in enumerate(hh,1):
    c=wc.cell(base+1,j,h); c.font=FB; c.fill=HF
for rk in range(1,16):
    i=base+1+rk
    wc.cell(i,1,rk).font=F
    wc.cell(i,2,f"=INDEX(全部评分!$A$2:$A${last},MATCH(A{i},{R},0))").font=FL
    wc.cell(i,3,f"=INDEX(全部评分!$B$2:$B${last},MATCH(A{i},{R},0))").font=FL
    for s_i,sc in enumerate(SC[1:]):
        wc.cell(i,4+s_i,f"=INDEX(全部评分!${col[sc+'名次']}$2:${col[sc+'名次']}${last},MATCH(B{i},全部评分!$A$2:$A${last},0))").font=FL
    wc.cell(i,8,f"=(A{i}<=10)+COUNTIF(D{i}:G{i},\"<=10\")").font=F
    wc.cell(i,9,f'=IF(H{i}>=4,"稳定",IF(H{i}>=2,"依赖假设","不稳定"))').font=F
wc.cell(base+18,1,'判断规则：在 5 个情景中进入前 10 的次数 ≥4 为“稳定”，2–3 为“依赖假设”，≤1 为“不稳定”。').font=F
for j in range(1,16): wc.column_dimensions[L(j)].width=12 if j%3!=2 else 34
wb.save(OUT)
print('saved',OUT,'rows',n)

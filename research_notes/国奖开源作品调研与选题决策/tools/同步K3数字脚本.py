# 把 K3（前三开工作战计划）中引用的名次、情景名次与稳健性数字同步为最新 05a 与 F2 模拟表。可重复运行。
# 在研究笔记目录运行：python3 tools/同步K3数字脚本.py
import csv, re
P = 'K3_前三开工作战计划.md'
A = {r['候选ID']: r for r in csv.DictReader(open('../../交付成果/05a_排名快照（由05公式计算导出）.csv', encoding='utf-8-sig'))}
M = {r['候选ID']: r for r in csv.DictReader(open('F2_排名稳健性模拟.csv', encoding='utf-8-sig'))}
sc = ['主榜名次', 'S-创新名次', 'S-按时名次', 'S-单人名次', 'S-实验室名次']
def g(x): return f'{float(x):g}'
def v(k):
    a, m = A[k], M[k]
    return dict(rank=a['主榜名次'], q='/'.join(a[c] for c in sc[1:]), n=sum(int(a[c]) <= 10 for c in sc),
                med=g(m['模拟名次中位数']), p10=g(m['模拟名次P10']), p90=g(m['模拟名次P90']),
                pf=f"{float(m['区间抽样进前10概率'])*100:.1f}%", wf=f"{float(m['权重扰动进前10比例'])*100:.0f}%")
s = open(P, encoding='utf-8').read(); n = 0
def sub(pat, rep, s):
    global n
    s, c = re.subn(pat, rep, s); n += c
    if not c: print('未匹配', pat[:70])
    return s
DIM = ['需求', '赛道', '差异', '技术', '数据', '交付', '验证', '演示', '后续']
for k in ('K017', 'K083', 'K028', 'K134'):
    d = v(k)
    tot = f"{float(A[k]['主榜总分']):.1f}（{float(M[k]['区间下限总分']):.1f}–{float(M[k]['区间上限总分']):.1f}）"
    if k != 'K134':   # 各计划表头
        s = sub(r'(?m)^\| \d+ (\| %s \|[^|\n]*\|)[^|\n]*\|[^|\n]*\| \d+/\d+/\d+/\d+ \| [^|]*｜[^|]*｜[^|]* \|' % k,
                lambda m: f"| {d['rank']} {m.group(1)} {tot} | {'/'.join(g(A[k][x]) for x in DIM)} | {d['q']} | {d['med']}（{d['p10']}–{d['p90']}）｜{d['pf']}｜{d['wf']} |", s)
    drop = [c.split('名')[0].replace('S-', '') for c in sc[1:] if int(A[k][c]) > 10]
    cnt = f"{d['n']}" + (f"（只在{'、'.join(drop)}情景跌出）" if drop else '')
    s = sub(r'(?m)^\| %s \| (\d+)，[^|]*\| [^|]* \| [^|]* \| [^|]* \| \d+/\d+/\d+/\d+ \| [^|]* \|' % k,
            lambda m: f"| {k} | {d['rank']}，{tot} | {d['med']}（{d['p10']}–{d['p90']}） | {d['pf']} | {d['wf']} | {d['q']} | {cnt} |", s)
d = v('K017')

s = sub(r'区间抽样中位数 \d+，进前 10 频率 [\d.]+%', f"区间抽样中位数 {d['med']}，进前 10 频率 {d['pf']}", s)

s = sub(r'K017 因 4C 须 2 人以上降到第 \d+', f"K017 因 4C 须 2 人以上降到第 {A['K017']['S-单人名次']}", s)
s = s.replace('数字照抄 F3 #15–#16 后重建的 05a 与 F2 模拟表', '数字由 `tools/同步K3数字脚本.py` 按最新 05a 与 F2 模拟表同步').replace('（照抄 F3 #15–#16 后重建的 05a 与 F2 模拟表', '（名次与稳健性数字已同步为最新 05a 与 F2 模拟表').replace('按 F3 #15–#16 后重建的 05a 与 F2 模拟表更新全部数字', '数字按最新 05a 与 F2 模拟表同步')
open(P, 'w', encoding='utf-8').write(s); print('替换', n, '处')

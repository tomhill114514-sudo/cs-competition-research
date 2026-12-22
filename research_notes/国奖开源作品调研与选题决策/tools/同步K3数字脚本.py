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
for k in ('K017', 'K083', 'K028', 'K134'):
    d = v(k)
    if k != 'K134':   # 各计划表头
        s = sub(r'(?m)^(\| \d+ \| %s \|(?:[^|\n]*\|){3}) \d+/\d+/\d+/\d+ \| [^|]*｜[^|]*｜[^|]* \|' % k,
                lambda m: f"{m.group(1)} {d['q']} | {d['med']}（{d['p10']}–{d['p90']}）｜{d['pf']}｜{d['wf']} |", s)
    drop = [c.split('名')[0].replace('S-', '') for c in sc[1:] if int(A[k][c]) > 10]
    cnt = f"{d['n']}" + (f"（只在{'、'.join(drop)}情景跌出）" if drop else '')
    s = sub(r'(?m)^\| %s \| (\d+)，([^|]*)\| [^|]* \| [^|]* \| [^|]* \| \d+/\d+/\d+/\d+ \| [^|]* \|' % k,
            lambda m: f"| {k} | {d['rank']}，{m.group(2)}| {d['med']}（{d['p10']}–{d['p90']}） | {d['pf']} | {d['wf']} | {d['q']} | {cnt} |", s)
d = v('K017')
s = sub(r'进前 10 的频率 [\d.]+%，四者最高', f"进前 10 的频率 {d['pf']}，四者最高", s)
s = sub(r'区间抽样中位数 1，进前 10 频率 [\d.]+%', f"区间抽样中位数 {d['med']}，进前 10 频率 {d['pf']}", s)
s = sub(r'区间抽样中位数 3，进前 10 的频率 [\d.]+%', f"区间抽样中位数 {v('K083')['med']}，进前 10 的频率 {v('K083')['pf']}", s)
s = sub(r'区间抽样进前 10 的频率 [\d.]+%，是第一梯队最低', f"区间抽样进前 10 的频率 {v('K134')['pf']}，是第一梯队最低", s)
s = sub(r'K017 因 4C 须 2 人以上降到第 \d+', f"K017 因 4C 须 2 人以上降到第 {A['K017']['S-单人名次']}", s)
s = sub(r'K053 (?:降到|为)第 \d+ 名（差异 2\.5）', f"K053 为第 {A['K053']['主榜名次']} 名（差异 2.5）", s)
s = sub(r'K076 (?:降到|为)第 \d+ 名（差异 1）', f"K076 为第 {A['K076']['主榜名次']} 名（差异 1）", s)
s = sub(r'差异由 3 降到 2\.5，K053 现为第 \d+ 名', f"差异由 3 降到 2.5，K053 现为第 {A['K053']['主榜名次']} 名", s)
s = s.replace('数字照抄 F3 #15–#16 后重建的 05a 与 F2 模拟表', '数字由 `tools/同步K3数字脚本.py` 按最新 05a 与 F2 模拟表同步').replace('（照抄 F3 #15–#16 后重建的 05a 与 F2 模拟表', '（名次与稳健性数字已同步为最新 05a 与 F2 模拟表').replace('按 F3 #15–#16 后重建的 05a 与 F2 模拟表更新全部数字', '数字按最新 05a 与 F2 模拟表同步')
open(P, 'w', encoding='utf-8').write(s); print('替换', n, '处')

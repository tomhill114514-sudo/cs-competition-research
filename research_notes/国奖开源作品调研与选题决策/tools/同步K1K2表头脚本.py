# 把十份开题方案小表头中的名次、总分、分项与情景名次同步为最新 05a。可重复运行。在研究笔记目录运行。
import csv, re, glob
A = {r['候选ID']: r for r in csv.DictReader(open('../../交付成果/05a_排名快照（由05公式计算导出）.csv', encoding='utf-8-sig'))}
DIM = ['需求', '赛道', '差异', '技术', '数据', '交付', '验证', '演示', '后续']
SC = ['S-创新名次', 'S-按时名次', 'S-单人名次', 'S-实验室名次']
g = lambda x: f'{float(x):g}'
n = 0
for f in sorted(glob.glob('K[12]_前十开题方案_*.md')):
    s = open(f, encoding='utf-8', newline='').read()
    def row(m):
        global n
        a = A[m.group(1)]; n += 1
        return f"| {a['主榜名次']} | {m.group(1)} |{m.group(2)}| {g(a['主榜总分'])} | {'/'.join(g(a[d]) for d in DIM)} | {'/'.join(a[c] for c in SC)} |"
    s = re.sub(r'(?m)^\| \d+ \| (K\d{3}) \|([^|\n]*)\| [\d.]+ \| [\d.]+(?:/[\d.]+){8} \| \d+(?:/\d+){3} \|', row, s)
    # 表头下方说明：去掉已过时的旧值对照
    s = re.sub(r'（(?:分数(?:与情景名次)?)?照抄 05a[^\n]*?((?:场景、国奖借鉴|场景)[^\n]*）)', r'（分数与情景名次已按最新 05a 同步。\1', s)
    s = s.replace('（照抄 05a。J1 卡表头的第 08 名、67.5 分是 F3 #2 之前的旧值。）', '（分数与情景名次已按最新 05a 同步。）')
    open(f, 'w', encoding='utf-8', newline='').write(s)
print('同步表头', n, '处')

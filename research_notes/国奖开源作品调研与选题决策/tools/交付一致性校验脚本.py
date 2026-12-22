# 第五批独立复核的机械部分：交付文件之间的一致性校验（只读，不改任何文件）。
# 在仓库根目录运行：python3 research_notes/国奖开源作品调研与选题决策/tools/交付一致性校验脚本.py
# 输出每项检查的“通过/问题”与问题明细；返回码 0 表示全部通过。
import csv, re, os, sys, openpyxl

N = 'research_notes/国奖开源作品调研与选题决策/'
O = '交付成果/'
dims = ['需求', '赛道', '差异', '技术', '数据', '交付', '验证', '演示', '后续']
W = {'主': [15, 15, 15, 10, 10, 15, 10, 5, 5], '创新': [15, 10, 22, 13, 10, 10, 10, 5, 5], '按时': [15, 15, 8, 5, 12, 25, 10, 5, 5]}
problems = {}


def check(name, issues):
    problems[name] = issues
    print(('通过  ' if not issues else '问题  ') + name + ('' if not issues else f'（{len(issues)} 处）'))
    for x in issues[:15]:
        print('      -', x)


def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8-sig')))


# 1. 评分算术：F1a/F1b → 05a 主榜总分；05a 名次唯一、入选恰为 50
F = {}
for f in ['F1a_评分.csv', 'F1b_评分.csv']:
    for r in rd(N + f):
        F[r['候选ID']] = r
A = rd(O + '05a_排名快照（由05公式计算导出）.csv')
S = {r['候选ID']: r for r in A}
iss = []
for k, r in S.items():
    t = sum(float(F[k][d]) / 5 * w for d, w in zip(dims, W['主']))
    if abs(t - float(r['主榜总分'])) > 1e-6:
        iss.append(f'{k} 05a 总分 {r["主榜总分"]} ≠ 复算 {t}')
    for d in dims:
        if float(F[k][d]) != float(r[d]):
            iss.append(f'{k} {d}：F1 {F[k][d]} ≠ 05a {r[d]}')
ranks = [int(r['主榜名次']) for r in A]
if sorted(ranks) != list(range(1, len(A) + 1)):
    iss.append('05a 名次不是 1..N 连续唯一')
n50 = sum(1 for r in A if r['是否入选前50'] == '入选')
if n50 != 50:
    iss.append(f'05a 入选数 {n50} ≠ 50')
if set(F) != set(S):
    iss.append(f'F1 与 05a 候选集合不一致：{sorted(set(F) ^ set(S))}')
check('评分算术与前 50 计数（F1a/F1b ↔ 05a）', iss)

# 2. 05 表缓存值与 05a 一致
iss = []
try:
    wb = openpyxl.load_workbook(O + '05_五十项排名与分项评分.xlsx', data_only=True)
    ws = wb['全部评分']
    hdr = [c.value for c in ws[1]]
    ix = {h: i for i, h in enumerate(hdr)}
    seen = 0
    for row in ws.iter_rows(min_row=2, values_only=True):
        k = row[ix['候选ID']] if '候选ID' in ix else None
        if k in S:
            seen += 1
            for col in [c for c in hdr if c and ('总分' in c and '主' in c)]:
                v = row[ix[col]]
                if v is None or abs(float(v) - float(S[k]['主榜总分'])) > 1e-6:
                    iss.append(f'{k} 05 表“{col}”={v} ≠ 05a {S[k]["主榜总分"]}')
    if seen != len(S):
        iss.append(f'05 表全部评分页候选数 {seen} ≠ 05a {len(S)}')
except Exception as e:
    iss.append(f'读取 05 表失败：{e}')
check('05 表缓存值 ↔ 05a', iss)

# 3. 04a 与 05a 的去留、名次、总分一致
iss = []
C = {r['候选ID']: r for r in rd(O + '04a_全部候选表与去留理由.csv')}
for k, r in S.items():
    if k not in C:
        iss.append(f'{k} 不在 04a')
        continue
    c = C[k]
    if c['主榜名次'] and int(float(c['主榜名次'])) != int(r['主榜名次']):
        iss.append(f'{k} 04a 名次 {c["主榜名次"]} ≠ 05a {r["主榜名次"]}')
    if c['主榜总分'] and abs(float(c['主榜总分']) - float(r['主榜总分'])) > 1e-6:
        iss.append(f'{k} 04a 总分 {c["主榜总分"]} ≠ 05a {r["主榜总分"]}')
    want = '入选' in r['是否入选前50'] and '未' not in r['是否入选前50']
    got = c['最终去留']
    if want and '前50' not in got and '入选' not in got:
        iss.append(f'{k} 04a 最终去留“{got}”与 05a 入选不符')
    if not want and ('入选前50' in got and '未' not in got):
        iss.append(f'{k} 04a 最终去留“{got}”与 05a 未入选不符')
if len(C) < 120:
    iss.append(f'04a 候选数 {len(C)} < 120')
check('04a ↔ 05a（去留、名次、总分；候选 ≥120）', iss)

# 4. 06：50 张卡、每张 12 部分、表头与 05a 一致
iss = []
s6 = open(O + '06_五十个原创项目详卡.md', encoding='utf-8').read()
main = s6.split('# 附录一')[0]
cards = re.split(r'\n(?=### 第\d+名 K\d{3})', main)[1:]
ids6 = []
for c in cards:
    m = re.match(r'### 第(\d+)名 (K\d{3})', c)
    n, k = int(m.group(1)), m.group(2)
    ids6.append(k)
    if int(S[k]['主榜名次']) != n:
        iss.append(f'{k} 卡标题名次 {n} ≠ 05a {S[k]["主榜名次"]}')
    for i in range(1, 13):
        if not re.search(rf'(\*\*{i}\.|#### {i}\.|^{i}\. \*\*)', c, re.M):
            iss.append(f'{k} 缺第 {i} 部分')
    hm = re.search(r'\| 名次 \| 候选 ID[^\n]*\n\|[-| ]+\|\n\| (\d+) \| (K\d{3}) \|[^|]*\|[^|]*\| ([\d.]+) \|', c)
    if not hm or int(hm.group(1)) != n or abs(float(hm.group(3)) - float(S[k]['主榜总分'])) > 1e-6:
        iss.append(f'{k} 表头表缺失或与 05a 不一致')
top50 = {k for k, r in S.items() if int(r['主榜名次']) <= 50}
if set(ids6) != top50 or len(ids6) != 50:
    iss.append(f'06 卡集合与前 50 不一致：多 {sorted(set(ids6) - top50)} 缺 {sorted(top50 - set(ids6))}；共 {len(ids6)} 张')
check('06（50 张卡 × 12 部分，表头 ↔ 05a）', iss)

# 5. 07：前十 10 份开题方案 × 10 部分；前三作战计划 × 13 部分；最终选择一节
iss = []
p7 = O + '07_前十开题方案与前三开工计划.md'
if not os.path.exists(p7):
    iss.append('07 尚未生成')
else:
    s7 = open(p7, encoding='utf-8').read()
    up = s7.split('# 下篇')[0]
    down = s7.split('# 下篇')[1].split('# 附录')[0] if '# 下篇' in s7 else ''
    top10 = sorted([r for r in A if int(r['主榜名次']) <= 10], key=lambda r: int(r['主榜名次']))
    secs = {re.match(r'### 第\d+名 (K\d{3})', x).group(1): x for x in re.split(r'\n(?=### 第\d+名 K\d{3})', up)[1:]}
    for r in top10:
        k = r['候选ID']
        if k not in secs:
            iss.append(f'缺 {k} 开题方案')
            continue
        for i in range(1, 11):
            if not re.search(rf'^#### {i}\.', secs[k], re.M):
                iss.append(f'{k} 开题方案缺第 {i} 部分')
    plans = {re.match(r'### 第\d+名 (K\d{3})', x).group(1): x for x in re.split(r'\n(?=### 第\d+名 K\d{3})', down)[1:]}
    for r in top10[:3]:
        k = r['候选ID']
        if k not in plans:
            iss.append(f'缺 {k} 作战计划')
            continue
        for i in range(1, 14):
            if not re.search(rf'^#### {i}\.', plans[k], re.M):
                iss.append(f'{k} 作战计划缺第 {i} 部分')
    if '## 最终选择' not in s7:
        iss.append('缺“最终选择”一节')
check('07（前十 × 10 部分；前三 × 13 部分；最终选择）', iss)

# 6. 跨文件编号：06/07/08/00 中引用的 K 编号都在 04a；P 编号都在 02 或 02b（或 03 正文）
iss = []
P = {r['P编号'] for r in rd(O + '02_获奖项目与仓库证据.csv')} | {r['P编号'] for r in rd(O + '02b_待核实及排除样本表.csv')}
s3 = open(O + '03_国奖作品深拆与对照研究.md', encoding='utf-8').read()
for fn in sorted(os.listdir(O)):
    if not fn.endswith('.md') or fn.startswith('进度'):
        continue
    t = open(O + fn, encoding='utf-8').read()
    for k in sorted(set(re.findall(r'\bK\d{3}\b', t))):
        if k not in C:
            iss.append(f'{fn}：{k} 不在 04a')
    for p in sorted(set(re.findall(r'\bP\d{3}\b', t))):
        if p not in P and p not in s3:
            iss.append(f'{fn}：{p} 不在 02/02b/03')
check('跨文件编号（K ↔ 04a，P ↔ 02/02b/03）', iss)

# 7. 规模指标（任务原文要求）
iss = []
R1 = rd(O + '01_赛事与赛道地图.csv')
if len(R1) < 20:
    iss.append(f'01 赛事 {len(R1)} < 20')
if len(P) < 150:
    iss.append(f'02+02b 线索 {len(P)} < 150')
print(f'      规模：01 赛事 {len(R1)} 行；02 线索 {len(P)} 条（02 {len(rd(O + "02_获奖项目与仓库证据.csv"))} + 02b）；04a 候选 {len(C)}；05a 评分 {len(A)}；前 50 = {n50}')
check('规模指标（赛事 ≥20、线索 ≥150）', iss)

bad = [k for k, v in problems.items() if v]
print('\n全部通过' if not bad else f'\n未通过 {len(bad)} 项：' + '；'.join(bad))
sys.exit(0 if not bad else 1)

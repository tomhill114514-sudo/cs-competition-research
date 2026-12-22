# 汇编 08_完整调查报告.md（协调者）。
# 正文来自 research_notes/国奖开源作品调研与选题决策/L_完整报告正文.md，其中的占位符 {{表:xxx}} / {{数:xxx}}
# 由本脚本从数据文件计算后填入，保证报告中的表格和计数与 01、02、02a、02b、04a、05a、F3 一致。
# 在仓库根目录运行：python3 research_notes/国奖开源作品调研与选题决策/tools/汇编08脚本.py
import csv, re, os, sys
from collections import Counter

N = 'research_notes/国奖开源作品调研与选题决策/'
O = '交付成果/'


def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8-sig')))


def cut(s, n):
    s = (s or '').replace('|', '/').replace('\n', ' ').strip()
    return s if len(s) <= n else s[:n] + '…'


R01 = rd(O + '01_赛事与赛道地图.csv')
R02 = rd(O + '02_获奖项目与仓库证据.csv')
R02b = rd(O + '02b_待核实及排除样本表.csv')
R02a = rd(O + '02a_多奖项对应表.csv') if os.path.exists(O + '02a_多奖项对应表.csv') else []
A = sorted(rd(O + '05a_排名快照（由05公式计算导出）.csv'), key=lambda r: int(r['主榜名次']))
C = rd(O + '04a_全部候选表与去留理由.csv')
dims = ['需求', '赛道', '差异', '技术', '数据', '交付', '验证', '演示', '后续']
W = [15, 15, 15, 10, 10, 15, 10, 5, 5]


def stab(r):
    n = sum(1 for c in ['主榜名次', 'S-创新名次', 'S-按时名次', 'S-单人名次', 'S-实验室名次'] if int(r[c]) <= 10)
    return n, ('稳定' if n >= 4 else '依赖假设' if n >= 2 else '不稳定')


def t_saishi():
    L = ['| 赛事ID | 正式名称 | 类别 | 适合本科生的赛道（节选） | 参赛资格和人数（节选） | AI 工具限制（节选） | 重点研究 |', '|---|---|---|---|---|---|---|']
    for r in R01:
        L.append(f"| {r['赛事ID']} | {cut(r['正式名称'], 40)} | {cut(r['类别'], 30)} | {cut(r['适合本科生的具体赛道'], 60)} | {cut(r['参赛资格和人数'], 50)} | {cut(r['AI工具限制'], 50)} | {cut(r['重点研究'], 12)} |")
    return '\n'.join(L)


def t_hexin():
    by = Counter(r['赛事ID'] for r in R02)
    strict = Counter(r['赛事ID'] for r in R02 if r['严格开源子集(是/否)'].startswith('是'))
    lev = Counter((r['赛事ID'], r['获奖证据等级']) for r in R02)
    names = {r['赛事ID']: r['正式名称'] for r in R01}
    L = ['| 赛事ID | 赛事 | 核心样本数 | 其中 A | 其中 A\\* | 其中 A† | 严格开源子集（许可明确） |', '|---|---|---:|---:|---:|---:|---:|']
    for k, n in by.most_common():
        L.append(f"| {k} | {cut(names.get(k, ''), 30)} | {n} | {lev[(k, 'A')]} | {lev[(k, 'A*')]} | {lev[(k, 'A†')]} | {strict[k]} |")
    L.append(f"| 合计 | | {len(R02)} | {sum(v for (a, b), v in lev.items() if b == 'A')} | {sum(v for (a, b), v in lev.items() if b == 'A*')} | {sum(v for (a, b), v in lev.items() if b == 'A†')} | {sum(strict.values())} |")
    return '\n'.join(L)


def t_daihe():
    lev = Counter(r['获奖证据等级'] for r in R02b)
    core = Counter(r['核心样本归类'] for r in R02b)
    L = ['| 分类 | 条数 |', '|---|---:|']
    for k, v in lev.most_common():
        L.append(f'| 获奖证据等级 {k} | {v} |')
    for k, v in core.most_common():
        L.append(f'| 核心样本归类：{k} | {v} |')
    return '\n'.join(L)


def t_hexin_list():
    L = ['| P编号 | 作品名 | 赛事ID | 年份届次 | 原始奖名 | 证据 | 匹配 | 许可 | 核验深度 |', '|---|---|---|---|---|---|---|---|---|']
    for r in R02:
        L.append(f"| {r['P编号']} | {cut(r['作品名'], 28)} | {r['赛事ID']} | {cut(r['年份届次'], 14)} | {cut(r['原始奖名'], 18)} | {r['获奖证据等级']} | {cut(r['匹配强度'], 6)} | {cut(r['许可'], 18)} | {cut(r['核验深度'], 16)} |")
    return '\n'.join(L)


def t_duojiang():
    if not R02a:
        return '（02a 多奖项对应表尚未生成。）'
    ps = Counter(r['P编号'] for r in R02a)
    lev = Counter(r['该奖证据等级(A/B/C/D)'] for r in R02a)
    L = [f'02a 共 {len(R02a)} 行，涉及 {len(ps)} 个作品（P 编号）；各奖项证据等级分布：' + '、'.join(f'{k} {v}' for k, v in sorted(lev.items())) + '。', '',
         '| P编号 | 作品名 | 奖项数 | 各奖项（赛事·年份·奖名·等级） |', '|---|---|---:|---|']
    for p, n in ps.most_common():
        rows = [r for r in R02a if r['P编号'] == p]
        L.append(f"| {p} | {cut(rows[0]['作品名'], 24)} | {n} | " + '；'.join(cut(f"{r['赛事ID']}·{r['年份届次']}·{r['原始奖名']}·{r['该奖证据等级(A/B/C/D)']}", 50) for r in rows) + ' |')
    return '\n'.join(L)


def t_quan():
    L = ['| 维度 | 主榜权重 | S-创新 | S-按时 |', '|---|---:|---:|---:|']
    for d, a, b, c in zip(dims, W, [15, 10, 22, 13, 10, 10, 10, 5, 5], [15, 15, 8, 5, 12, 25, 10, 5, 5]):
        L.append(f'| {d} | {a} | {b} | {c} |')
    return '\n'.join(L)


def t_top50():
    L = ['| 名次 | ID | 项目 | 一级方向 | 总分 | 置信度 | 创新/按时/单人/实验室 | 5 情景进前 10 | 判定 |', '|---:|---|---|---|---:|---|---|---:|---|']
    for r in A[:50]:
        n, lab = stab(r)
        L.append(f"| {r['主榜名次']} | {r['候选ID']} | {r['项目名']} | {r['一级方向']} | {float(r['主榜总分']):g} | {r['证据置信度']} | {r['S-创新名次']}/{r['S-按时名次']}/{r['S-单人名次']}/{r['S-实验室名次']} | {n} | {lab} |")
    return '\n'.join(L)


def t_top10():
    L = ['| 名次 | ID | 项目 | 总分 | ' + ' | '.join(dims) + ' | 判定 |', '|---:|---|---|---:|' + '---:|' * 9 + '---|']
    for r in A[:10]:
        L.append(f"| {r['主榜名次']} | {r['候选ID']} | {r['项目名']} | {float(r['主榜总分']):g} | " + ' | '.join(f'{float(r[d]):g}' for d in dims) + f' | {stab(r)[1]} |')
    return '\n'.join(L)


def t_qingjing():
    L = ['| 情景 | 前 10（按情景名次） |', '|---|---|']
    for col, name in [('主榜名次', '主榜'), ('S-创新名次', 'S-创新'), ('S-按时名次', 'S-按时'), ('S-单人名次', 'S-单人'), ('S-实验室名次', 'S-实验室')]:
        top = sorted(A, key=lambda r: int(r[col]))[:10]
        L.append(f'| {name} | ' + '、'.join(r['候选ID'] for r in top) + ' |')
    return '\n'.join(L)


def t_xiuding():
    rows = []
    for line in open(N + 'F3_评分修订记录.md', encoding='utf-8'):
        m = re.match(r'\|\s*(\d+)\s*\|\s*([\d-]+)\s*\|\s*(K\d{3})\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|[^|]*\|\s*([^|]+)\|[^|]*\|\s*([^|]+)\|', line)
        if m:
            rows.append(m)
    L = ['| # | ID | 维度 | 原分 → 新分 | 建议者 | 对名次的影响 |', '|---:|---|---|---|---|---|']
    for m in rows:
        L.append(f'| {m.group(1)} | {m.group(3)} | {m.group(4).strip()} | {cut(m.group(5), 20)} → {cut(m.group(6), 20)} | {m.group(7).strip()} | {cut(m.group(8), 80)} |')
    return '\n'.join(L)


def t_weiruxuan():
    L = ['| 名次 | ID | 项目 | 总分 | 差异 | 最弱维度（≤2） |', '|---:|---|---|---:|---:|---|']
    for r in A[50:]:
        low = '、'.join(f'{d}{float(r[d]):g}' for d in dims if float(r[d]) <= 2) or '—'
        L.append(f"| {r['主榜名次']} | {r['候选ID']} | {r['项目名']} | {float(r['主榜总分']):g} | {float(r['差异']):g} | {low} |")
    return '\n'.join(L)


def t_fangxiang():
    names = {}
    for line in open(N + 'E1_方向地图与推导.md', encoding='utf-8'):
        m = re.match(r'#{2,5} (D\d\d) (.+)', line)
        if m:
            names.setdefault(m.group(1), m.group(2).strip())
    L = ['| 编号 | 一级方向 | 候选数 | 进入评分 | 前 50 | 前 10 |', '|---|---|---:|---:|---:|---|']
    for d in sorted(names):
        rs = [r for r in A if r['一级方向'] == d]
        c = sum(1 for r in C if r.get('一级方向', '').startswith(d))
        t = '、'.join(f"{r['候选ID']}（第 {r['主榜名次']}）" for r in rs if int(r['主榜名次']) <= 10) or '—'
        L.append(f"| {d} | {names[d]} | {c} | {len(rs)} | {sum(1 for r in rs if int(r['主榜名次']) <= 50)} | {t} |")
    return '\n'.join(L)


def _part(b, n):
    m = re.search(r'(?ms)^\*\*%d\. ?[^*]*\*\*(.*?)(?=^\*\*%d\. ?|\Z)' % (n, n + 1), b)
    return m.group(1).strip() if m else ''


def _field(txt, pat):
    """取卡片中“标签：内容”一行；内容为空时取其下级条目。"""
    ls = txt.split('\n')
    for i, l in enumerate(ls):
        m = re.match(r'^(\s*)[-*]?\s*(?:\*\*)?(?:%s)[^：:\n]{0,40}[：:](?:\*\*)?\s*(.*)$' % pat, l)
        if not m:
            continue
        ind, v, sub = len(m.group(1)), m.group(2).strip(), []
        for l2 in ls[i + 1:]:
            if not l2.strip():
                if sub or v:
                    break
                continue
            bullet = re.match(r'^\s*([-*]|\d+\.)\s', l2)
            if bullet and len(l2) - len(l2.lstrip()) > ind:
                sub.append(re.sub(r'^\s*([-*]|\d+\.)\s+', '', l2))
            elif not v and not sub and not bullet:
                sub.append(l2.strip())
            else:
                break
        out = ((v + ' ') if v else '') + '；'.join(x.strip().rstrip('。；;') for x in sub)
        if len(out.strip()) >= 8:
            return out.strip()
    return ''


CARD_MISS = []


def t_kapian():
    s = open(O + '06_五十个原创项目详卡.md', encoding='utf-8').read()
    ps = re.split(r'(?m)^### (第\d+名 K\d{3} .*)$', s)
    body = {re.search(r'K\d{3}', ps[i]).group(): ps[i + 1] for i in range(1, len(ps), 2)}
    F = [('两周最小版本', 8, '两周 ?MVP|两周最小可用版本|两周最小版本|MVP'), ('最强基线', 9, '强基线|基线'),
         ('第一周验证', 11, '第一周最小验证|第一周'), ('停止或转向', 11, '停止/转向条件|停止或转向条件|停止条件|停止')]
    L = []
    for r in A[:50]:
        k = r['候选ID']
        b = body[k]
        L += [f"#### 第 {r['主榜名次']} 名　{k} {r['项目名']}（{float(r['主榜总分']):g} 分）", '',
              '- **谁在什么情况下做什么**：' + _part(b, 1).lstrip('：: ').split('\n')[0]]
        for name, n, pat in F:
            v = _field(_part(b, n), pat)
            if not v:
                CARD_MISS.append((k, name))
            L.append(f'- **{name}**：{v or "见 06 对应卡片"}')
        L.append('')
    return '\n'.join(L)


fc = Counter(r['最终去留'].split('（')[0] for r in C)
NUM = {
    '赛事数': len(R01),
    '重点研究数': sum(1 for r in R01 if r['重点研究'].startswith('是')),
    '线索总数': len(R02) + len(R02b),
    '核心样本数': len(R02),
    '待核排除数': len(R02b),
    '严格开源数': sum(1 for r in R02 if r['严格开源子集(是/否)'].startswith('是')),
    '核心样本赛事数': len(set(r['赛事ID'] for r in R02)),
    'C04占比': f"{sum(1 for r in R02 if r['赛事ID'] == 'C04')}/{len(R02)}",
    '候选总数': len(C),
    '粗筛淘汰数': fc.get('粗筛淘汰', 0),
    '合并数': sum(v for k, v in fc.items() if k.startswith('合并到')),
    '评分数': len(A),
    '前50数': sum(1 for r in A if r['是否入选前50'] == '入选'),
    '多奖行数': len(R02a),
    '多奖作品数': len(set(r['P编号'] for r in R02a)),
    '修订次数': len(set(re.findall(r'^\| (\d+) \| 2026', open(N + 'F3_评分修订记录.md', encoding='utf-8').read(), flags=re.M))),
}
TAB = {'赛事地图': t_saishi, '核心样本按赛事': t_hexin, '待核排除分类': t_daihe, '核心样本清单': t_hexin_list,
       '多奖项': t_duojiang, '权重': t_quan, '前50': t_top50, '前十分项': t_top10, '情景前十': t_qingjing,
       '评分修订': t_xiuding, '未入选': t_weiruxuan, '方向去向': t_fangxiang, '项目卡摘要': t_kapian}

src = N + 'L_完整报告正文.md'
if not os.path.exists(src):
    print('正文尚未写出：', src)
    print('可用占位符：', ['{{表:%s}}' % k for k in TAB], ['{{数:%s}}' % k for k in NUM])
    print({k: v for k, v in NUM.items()})
    sys.exit(0)
s = open(src, encoding='utf-8').read()
bad = []


def sub(m):
    kind, key = m.group(1), m.group(2)
    if kind == '表' and key in TAB:
        return TAB[key]()
    if kind == '块':
        p = N + f'L_{key}.md'
        if os.path.exists(p):
            return open(p, encoding='utf-8').read().strip()
    if kind == '数' and key in NUM:
        return str(NUM[key])
    bad.append(m.group(0))
    return m.group(0)


out = re.sub(r'\{\{(表|数|块):([^}]+)\}\}', sub, s)
open(O + '08_完整调查报告.md', 'w', encoding='utf-8').write(out)
print('写出 08，字符数', len(out), '未识别占位符', bad, '卡片缺字段', CARD_MISS)

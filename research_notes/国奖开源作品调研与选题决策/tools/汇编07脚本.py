# 汇编 07_前十开题方案与前三开工计划.md（协调者）。
# 名次、总分、情景名次一律以 05a 为准；写方案后经 F3 改分的项目插入修订说明。
# 在仓库根目录运行：python3 research_notes/国奖开源作品调研与选题决策/tools/汇编07脚本.py
import csv, re, glob

N = 'research_notes/国奖开源作品调研与选题决策/'
O = '交付成果/'
S = {r['候选ID']: r for r in csv.DictReader(open(O + '05a_排名快照（由05公式计算导出）.csv', encoding='utf-8-sig'))}
dims = ['需求', '赛道', '差异', '技术', '数据', '交付', '验证', '演示', '后续']

rev = {}
for line in open(N + 'F3_评分修订记录.md', encoding='utf-8'):
    m = re.match(r'\|\s*(\d+)\s*\|\s*([\d-]+)\s*\|\s*(K\d{3})\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|', line)
    if m:
        rev.setdefault(m.group(3), []).append((m.group(1), m.group(4).strip(), m.group(5).strip(), m.group(6).strip()))


def stability(r):
    n = sum(1 for c in ['主榜名次', 'S-创新名次', 'S-按时名次', 'S-单人名次', 'S-实验室名次'] if int(r[c]) <= 10)
    return n, ('稳定' if n >= 4 else '依赖假设' if n >= 2 else '不稳定')


def split_sections(path, kind):
    s = open(path, encoding='utf-8').read()
    body = s.split('\n## 本批小结')[0]
    m = re.search(r'\n## 本批小结.*', s, re.S)
    summary = m.group(0).strip() if m else ''
    # 下篇可能另有“最终选择”一节，位于各作战计划之后、本批小结之前
    final = ''
    fm = re.search(r'\n## 最终选择.*', body, re.S)
    if fm:
        final = fm.group(0).strip()
        body = body[:fm.start()]
    out = {}
    for p in re.split(r'\n(?=### 第\d+名 K\d{3})', body)[1:]:
        k = re.match(r'### 第\d+名 (K\d{3})', p).group(1)
        out[k] = p.rstrip()
    return out, summary, final


def fix(k, txt, kind, written_rank):
    r = S[k]
    n = int(r['主榜名次'])
    lines = txt.split('\n')
    title = re.sub(r'^### 第\d+名 K\d{3}\s*', '', lines[0])
    lines[0] = f'### 第{n}名 {k} {title}' if not title.startswith('：') else f'### 第{n}名 {k}{title}'
    note = []
    if written_rank != n:
        note.append(f'> 【协调者合并注】本{kind}写于第 {written_rank} 名时；F3 修订后现为第 {n} 名（主榜 {float(r["主榜总分"]):g} 分）。正文提到的名次与模拟频率以写作时版本为准，最新值见 `F2_排名解读与稳健性.md`。')
    if k in rev:
        items = '；'.join(f'#{a} {d}：{o} → {nn}' for a, d, o, nn in rev[k])
        sc = '、'.join(f'{d}{r[d]}' for d in dims)
        note.append(f'> 【评分修订】本项经协调者裁定改分（{items}；详见 `F3_评分修订记录.md`）。当前分项：{sc}，主榜总分 {float(r["主榜总分"]):g}。')
    if note:
        lines.insert(1, '\n' + '\n'.join(note))
    t = '\n'.join(lines)

    # “转向 Kxxx（…第 N 名…）”形式的指引，名次同步为最新 05a
    def sync(m):
        q = m.group(1)
        return m.group(0) if q not in S else f"{q}{m.group(2)}（{m.group(3)}第 {S[q]['主榜名次']} 名"
    return re.sub(r'(K\d{3})([^K（\n|]{0,30})（([^（）\n|]*?)第 ?\d+ ?名', sync, t)


props, prop_sums = {}, []
for f in sorted(glob.glob(N + 'K[12]_前十开题方案_*.md')):
    secs, sm, _ = split_sections(f, '开题方案')
    raw = open(f, encoding='utf-8').read()
    for k, t in secs.items():
        wr = int(re.match(r'### 第(\d+)名', t).group(1))
        props[k] = (wr, t)
    if sm:
        prop_sums.append((f.split('/')[-1], sm))

plans, plan_sum, final = {}, '', ''
for f in sorted(glob.glob(N + 'K3_前三开工作战计划*.md')):
    secs, plan_sum, final = split_sections(f, '作战计划')
    for k, t in secs.items():
        wr = int(re.match(r'### 第(\d+)名', t).group(1))
        plans[k] = (wr, t)

top10 = [r for r in sorted(S.values(), key=lambda r: int(r['主榜名次'])) if int(r['主榜名次']) <= 10]
top3 = top10[:3]
ALT = ['K125']            # 替代 2 不在前三，计划仍放正文
main_plans = top3 + [S[k] for k in ALT if S[k] not in top3]
miss_p = [r['候选ID'] for r in top10 if r['候选ID'] not in props]
miss_b = [r['候选ID'] for r in top3 if r['候选ID'] not in plans]

L = ['# 07 前十开题方案与前三开工计划', '',
     '> 版本：2026-12-22（第四批汇编）。研究截止日 2026-12-19；名次与分数以 `05_五十项排名与分项评分.xlsx` 为准（含 `research_notes/国奖开源作品调研与选题决策/F3_评分修订记录.md` 中全部已采纳修订）。',
     '> 结构：前十速查 → 上篇“前十开题方案”（每份 10 部分：开题摘要、现有方案对比、核心数据入口核实、模块架构图、一次完整数据流、关键接口示例、测试与消融、12 周里程碑与人时、评委追问、待做证据清单）→ 下篇“前三与替代 2（K125）的开工作战计划”（每份 13 部分）与最终选择 → 附录一（因评分修订移出前 10 的开题方案）→ 附录二（已停用的开工计划）→ 附录三（各批小结：可共用组件、改分建议、待核实事项；名次为写作时旧值）。',
     '> 读法：所有已观测值为“无（尚未实验）”；目标值为“目标（待验证）”；数据流与接口中的样例均为“虚构样例”。本文件不预测获奖概率，也不代替学校认定竞赛级别或推免加分。',
     '> 正文若提到 4C 的“AI 工具白名单 / 附件 4”，按用户 2026-12-22 的要求不再考虑，跳过即可。',
     '> 标签：【事实】已打开原始材料核实；【声称】作者/README 自述；【推断】；【建议】；【假设·待验证】；【未核实】。', '',
     '## 前十速查', '',
     '| 名次 | ID | 项目 | 主榜总分 | 情景名次（创新/按时/单人/实验室） | 5 情景进前 10 次数 | 05 表判定 | 差异分 | 本文件内容 |',
     '|---:|---|---|---:|---|---:|---|---:|---|']
for r in top10:
    k = r['候选ID']
    n, lab = stability(r)
    what = '开题方案' + ('＋开工作战计划' if r in main_plans else '')
    L.append(f"| {r['主榜名次']} | {k} | {r['项目名']} | {float(r['主榜总分']):g} | {r['S-创新名次']}/{r['S-按时名次']}/{r['S-单人名次']}/{r['S-实验室名次']} | {n} | {lab} | {float(r['差异']):g} | {what} |")
from itertools import groupby as _gb
_ties = [list(g) for _, g in _gb(top10, key=lambda r: r['主榜总分'])]
_ties = [g for g in _ties if len(g) > 1]
_tie_txt = '；'.join('第 ' + '、'.join(g2['主榜名次'] for g2 in g) + ' 名 ' + '、'.join(g2['候选ID'] for g2 in g) + f" 同为 {float(g[0]['主榜总分']):g} 分" for g in _ties)
L += ['', ('同分说明：' + _tie_txt + '，按同分规则（先比学期内交付能力，再比数据授权与环境）排序。' if _ties else '前十无同分。') + '详见 `F2_排名解读与稳健性.md` §1、§3。', '',
      '---', '', '# 上篇　前十开题方案', '']
for r in top10:
    k = r['候选ID']
    if k in props:
        wr, t = props[k]
        L += [fix(k, t, '开题方案', wr), '', '---', '']
L += ['# 下篇　前三与替代 2 的开工作战计划', '']
for r in main_plans:
    k = r['候选ID']
    if k in plans:
        wr, t = plans[k]
        L += [fix(k, t, '作战计划', wr), '', '---', '']
if final:
    L += [final, '', '---', '']
extra = sorted([k for k in props if int(S[k]['主榜名次']) > 10], key=lambda k: int(S[k]['主榜名次']))
if extra:
    L += ['# 附录一　因评分修订移出前 10 的开题方案（参考）', '', '以下项目写开题方案时在前 10，之后经 F3 修订移出。保留原方案供对照（团队条件变化时可直接启用），标题名次已按最新 05 表更新。', '']
    for k in extra:
        wr, t = props[k]
        t = fix(k, t, '开题方案', wr)
        t = re.sub(r'^### 第\d+名 ', f"### （已移出前 10，现第 {S[k]['主榜名次']} 名）", t, count=1)
        L += [t, '', '---', '']
old_plans = [k for k in plans if k not in [r['候选ID'] for r in main_plans]]
if old_plans:
    L += ['# 附录二　已停用的开工作战计划（参考）', '']
    for k in old_plans:
        wr, t = plans[k]
        L += [re.sub(r'^### 第\d+名 ', f"### （已停用，现第 {S[k]['主榜名次']} 名）", fix(k, t, '作战计划', wr), count=1), '', '---', '']
L += ['# 附录' + ('三' if old_plans else '二' if extra else '') + '　各批小结（代理原文；改分建议的裁定见 F3）', '']
for fn, sm in prop_sums:
    L += [f'## {fn.replace(".md", "")}', '', re.sub(r'^## 本批小结\s*', '', sm), '']
if plan_sum:
    L += ['## K3_前三开工作战计划', '', re.sub(r'^## 本批小结\s*', '', plan_sum), '']
open(O + '07_前十开题方案与前三开工计划.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('proposals', len([r for r in top10 if r['候选ID'] in props]), 'missing', miss_p,
      '| plans', len([r for r in top3 if r['候选ID'] in plans]), 'missing', miss_b,
      '| extra proposals', [k for k in props if int(S[k]['主榜名次']) > 10], '| final section', bool(final))

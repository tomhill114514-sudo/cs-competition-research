# 生成 09_来源索引与检索日志.csv（协调者）。
# 来源：01（规则与名单直链）、02/02b（获奖证据与仓库）、E1 数据入口清单、全部研究笔记与交付 Markdown 中的链接、R1–R6 与 T1 检索日志。
# 在仓库根目录运行：python3 research_notes/国奖开源作品调研与选题决策/tools/生成09脚本.py
import csv, re, glob, os
from collections import OrderedDict, Counter
from urllib.parse import urlparse, unquote

N = 'research_notes/国奖开源作品调研与选题决策/'
O = '交付成果/'
COL = ['序号', '记录类型', '关联编号', '发布者或平台', '页面标题或检索式', '年份或日期', '链接', '打开状态', '查阅日期', '出现位置', '备注']
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig')))
URL = re.compile(r'https?://[^\s<>"\'|，。；、（）【】《》「」“”：`]+')


def clean(u):
    u = u.rstrip('.,;:*')
    d = 0
    for i, c in enumerate(u):   # 截到第一个不配对的右括号
        d += (c == '(') - (c == ')')
        if d < 0:
            u = u[:i]
            break
    return u.rstrip('.,;:*]')


def pub(u):
    p = urlparse(u)
    h = p.netloc.lower()
    seg = [x for x in unquote(p.path).split('/') if x]
    if h in ('github.com', 'raw.githubusercontent.com', 'gitee.com', 'huggingface.co', 'www.modelscope.cn') and seg:
        if h == 'huggingface.co' and seg[0] in ('datasets', 'spaces') and len(seg) > 1:
            return f'{seg[1]}（{h}）'
        return f'{seg[0]}（{h}）'
    return h


src = OrderedDict()   # url -> dict


def add(u, typ, ids='', title='', date='', state='', seen='', where='', note=''):
    u = clean(u)
    if len(u) < 12 or '{' in u or '...' in u or '…' in u:
        return
    r = src.get(u)
    if r is None:
        src[u] = r = dict(typ=typ, ids=OrderedDict(), title='', date='', state='', seen='', where=OrderedDict(), note='')
    for x in re.findall(r'[A-Z]{1,2}\d{2,3}[a-z]?', ids or ''):
        r['ids'][x] = 1
    for k, v in (('title', title), ('date', date), ('state', state), ('seen', seen), ('note', note)):
        if v and not r[k]:
            r[k] = v
    if where:
        r['where'][where] = 1


for r in rd(O + '01_赛事与赛道地图.csv'):
    for c, t in (('获奖名单原文直链', '赛事名单'), ('规则原文直链', '赛事规则')):
        for m in URL.finditer(r[c]):
            tail = re.match(r'\s*（([^（）]{2,60})）', r[c][m.end():])
            add(m.group(0), t, r['赛事ID'], f"{r['正式名称'][:40]}：{tail.group(1) if tail else t}", r['最新已发布规则年份'][:4] if t == '赛事规则' else r['最近有结果的届次'][:30],
                r['证据打开状态'][:120], r['查阅日期'], '01')
for f, tag in (('02_获奖项目与仓库证据.csv', '02'), ('02b_待核实及排除样本表.csv', '02b')):
    for r in rd(O + f):
        for m in URL.finditer(r['获奖证据链接']):
            add(m.group(0), '获奖证据', r['P编号'] + ' ' + r['赛事ID'], f"{r['作品名'][:40]}·{r['原始奖名'][:24]}（证据 {r['获奖证据等级']}；{r['证据定位'][:40]}）", r['年份届次'][:24], r['证据是否已亲自打开'][:60], '2026-12-19', tag)
        for c in ('仓库链接', '关联仓库'):
            for m in URL.finditer(r[c]):
                add(m.group(0), '作品仓库', r['P编号'], f"{r['作品名'][:50]}", r['版本(提交哈希+日期)'][:60], r['核验深度'][:60], '2026-12-19', tag, f"许可：{r['许可'][:60]}")
E1 = rd(N + 'E1_数据入口清单.csv')
for r in E1:
    vals = list(r.values())
    for v in vals:
        for m in URL.finditer(v or ''):
            add(m.group(0), '数据入口', vals[0], vals[1][:60], '', next((r[k] for k in r if '打开' in k or '状态' in k), '')[:60], '2026-12-20', 'E1', next((f'许可：{r[k][:60]}' for k in r if '许可' in k), ''))

files = sorted(glob.glob(N + '[A-Z]*.md')) + [O + f for f in ('03_国奖作品深拆与对照研究.md', '04_方向地图与选题推导.md', '06_五十个原创项目详卡.md', '07_前十开题方案与前三开工计划.md', '08_完整调查报告.md') if os.path.exists(O + f)]
STAGE = {'R': '2026-12-19', 'D': '2026-12-19/20', 'S': '2026-12-20', 'E': '2026-12-20', 'F': '2026-12-20/21', 'J': '2026-12-20/21', 'K': '2026-12-21/22', 'T': '2026-12-22', 'V': '2026-12-22', 'L': '2026-12-22'}
for f in files:
    b = os.path.basename(f)
    tag = b.split('_')[0]
    day = STAGE.get(b[0], '')
    head = ''
    for line in open(f, encoding='utf-8'):
        h = re.match(r'#{2,4} .*?((?:P|K|D|G)\d{1,3})', line)
        if h:
            head = h.group(1)
        links = [(m.group(2), m.group(1)) for m in re.finditer(r'\[([^\]\[]{2,120})\]\((https?://[^\s]+?)\)(?!\))', line)]
        known = {clean(u) for u, _ in links}
        links += [(m.group(0), '') for m in URL.finditer(line) if clean(m.group(0)) not in known]
        if not links:
            continue
        st = ''
        if re.search(r'未打开|仅搜索摘要|被拒|打不开|未能打开|无法访问', line):
            st = '所在行注明未打开或仅搜索摘要，以原文为准'
        if re.search(r'已打开|本轮打开|已克隆|克隆|静读|亲自打开|重新打开', line):
            st = '已打开' if not st else '所在行同时含已打开与未打开标注，以原文为准'
        for u, t in links:
            if re.match(r'https?://\d|https?://(localhost|127|example)', u):
                continue
            ids = head if head[:1] in 'PK' else ''
            typ = '开源仓库' if 'github.com' in u or 'gitee.com' in u or 'gitlab' in u else '数据或模型' if 'huggingface' in u or 'modelscope' in u else '网页或文献'
            hx = re.search(r'`([0-9a-f]{7,40})`', line)
            add(u, typ, ids, t.strip('`* '), ('提交 ' + hx.group(1)) if hx and typ == '开源仓库' else '', st, day, tag)

rows = []
for u, r in src.items():
    title = r['title'] or unquote(urlparse(u).path).strip('/')[:80] or urlparse(u).netloc
    rows.append([r['typ'], '；'.join(list(r['ids'])[:12]), pub(u), title, r['date'], u, r['state'] or '未单独标注，见所在文件', r['seen'], '；'.join(r['where']), r['note']])
order = {'赛事规则': 0, '赛事名单': 1, '获奖证据': 2, '作品仓库': 3, '数据入口': 4, '开源仓库': 5, '数据或模型': 6, '网页或文献': 7}
rows.sort(key=lambda x: order.get(x[0], 9))

DAY = '2026-12-19'
for i in ('R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'T1'):
    for r in rd(N + f'{i}_检索日志.csv'):
        fail = (r.get('无法访问的链接') or '').strip()
        note = '；'.join(x for x in ('排除：' + r['排除的典型案例'] if (r.get('排除的典型案例') or '').strip(' —') else '', '无法访问：' + fail if fail.strip(' —') else '', r.get('备注') or '') if x)
        rows.append(['检索记录' if not fail.strip(' —') else '检索记录（含无法访问）', r['研究线'], r['平台'], r['检索式'], '', '', f"命中：{r['命中范围']}；有效：{r['有效线索']}", '2026-12-22' if i == 'T1' else DAY, f'{i}_检索日志', note])

FAIL = [
 ('www.cnsoftbei.com', '中国软件杯历届名单与规则', 'TLS 重置或 503，官方名单一页未打开', '软件杯核心样本为 0；不代表作品未获奖'),
 ('pan.baidu.com / 验证码附件', '4C 2024–2026 最终名单、2026 AI 工具白名单（附件 4）、作品提交模板', '网盘与验证码附件无法自动下载', '近三届 4C 线索最高记 C；大模型类选题的赛道分存在不确定性'),
 ('arxiv.org', 'One Step at a Time（2410.09268）、ACH、ReLayTracer、VeryTrace 等论文全文', '网络策略拒绝；改从公开数据集存储桶读取的请求被权限规则拒绝', 'K017、K076、K091、K024 的差异分依赖摘要级证据'),
 ('www.researchsquare.com', '田间病害选择性预测预印本 rs-11847600', '不在网络允许范围内，未打开', '若已做过同协议比较，K134 差异降到 1'),
 ('www.educg.net / www.preprints.org', '希冀平台更新说明；编程提示泄露论文', '网络策略拒绝', 'K017 的国内同类与编程场景泄露率未核实'),
 ('gitcode.com / atomgit.com', '开放原子、开源鸿蒙作品提交平台', '返回 418 或单页空壳', 'C14、C15 部分作品无法对应'),
 ('web.moocollege.com（c4best.cn 数据源）', '中国高校计算机大赛规则与名单', '网络策略拒绝', 'C05 规则多为搜索摘要'),
 ('www.nscscc.com', '龙芯杯历届名单', 'HTTP 403', 'CPU 设计赛样本不全'),
 ('iot.sjtu.edu.cn', '物联网设计竞赛', '站点 WAF 拦截', 'C08 只有搜索摘要'),
 ('gitlab.eduxiji.net（2024–2025 作品库）', '系统能力大赛部分作品仓库', '需要登录', '部分作品只见镜像或名单'),
 ('其余 *.edu.cn', '高校新闻与教务处通知', '网络策略拒绝', 'B 级证据为 0'),
 ('*.gov.cn', '政策原文、统计公报', '网络策略拒绝', 'K123、K125 的政策原文须在本地网络取得'),
 ('国产大模型官方价目页', 'API 单价', '网络策略拒绝', '费用估算标为假设'),
]
for h, t, st, nt in FAIL:
    rows.append(['不可访问来源', '', h, t, '', '', st, '2026-12-19 至 12-22', '进度记录', nt])

with open(O + '09_来源索引与检索日志.csv', 'w', encoding='utf-8-sig', newline='') as fo:
    w = csv.writer(fo)
    w.writerow(COL)
    for i, r in enumerate(rows, 1):
        w.writerow([i] + [str(x).replace('\n', ' ').strip() for x in r])
print('写出 09，行数', len(rows), Counter(r[0] for r in rows))

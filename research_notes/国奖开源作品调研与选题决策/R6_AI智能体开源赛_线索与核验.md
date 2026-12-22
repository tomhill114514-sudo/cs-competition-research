# R6 AI/大模型/智能体应用赛、开源赛、鸿蒙赛、信安作品赛（C09）、软件测试赛（C11）：国奖作品与公开源码对应核验

> 状态：已完成（本批次）｜最后更新：2026-12-19（续做批次，吸收第一批 R6 中断记录后重新核验）
> 编号段：P401–P451（51 行，见 `R6_leads.csv`）；检索过程见 `R6_检索日志.csv`。
> 证据规则见 `00_研究规范与共享约定.md`。所有代码核验均为**目录检查或源码静读**，**未运行、未安装依赖、未构建**。
> 标签：【事实】=本批或上一批实际打开的原始材料（GitHub 仓库文件、主办方网站源码仓库、承办方博客源码等）；【声称】=作者 README/仓库描述自述；【推断】附置信度；【未核实】=仅搜索摘要。
> 赛事 ID：企业/平台赛统一放在 C21 子号（C21a–C21i）；非企业新赛事暂编 C23–C25（R1 赛事地图尚未使用 C23+；若冲突以协调者统一编号为准）。

---

## 一、问题 1：哪些赛事真实存在、面向全国本科生开放，性质与规则如何？哪些公开带代码链接的结果？

### Takeaway
本研究线能确认存在、且 2023–2026 有完赛届次的赛事约 20 个（下表），但**只有少数赛项的正式结果能在可访问的主办方材料中读到，且其中带代码链接的更少**：开放原子大赛的部分赛项（OpenTenBase、PaddleOCR、飞桨贡献赛）通过承办方网站源码仓库公布了队名/奖级，飞桨两篇还直接给出 AtomGit 代码地址；腾讯云智能渗透/攻防挑战赛有一个自称官方的 GitHub 资源仓逐队链接开源仓库。C09、C11、C13、C15 与各企业 AI 赛的正式名单都在本环境打不开的官网或公众号上。

### Cited Findings

**1.1 赛事刻画总表**（“规则来源”一列已打开的标【事实】，仅搜索摘要的标【未核实】）

| ID | 赛事（最新已完赛届次） | 主办/承办 | 性质 | 赛道/赛项（与本线相关） | 交付物与评分（已见原文） | 开源要求 | 结果公开与代码链接 |
|---|---|---|---|---|---|---|---|
| C14 | 开放原子大赛（第三届 2025–2026；第一届 2023 名为“开放原子开源大赛”） | 开放原子开源基金会主办；各赛项由企业/社区承办 | 基金会全国赛，多数赛项面向全社会（企业、师生、个人），部分为“学习赛” | OpenTenBase-TXSQL SQL 改写优化、OpenTenBase 多模态分析、Higress AI 网关、PaddleOCR 算法模型、飞桨开源贡献、OS Copilot 学习赛、ModelEngine AI 创新应用学习赛、智能 Agent 创新大赛（狼人杀）、基于 OpenHarmony 的智慧校园、OpenRank、面向 RISC-V 的 AI 框架（openKylin）等 | TXSQL：初赛提交优化方案与量化成果，决赛路演；一等奖须≥90 分、三等奖及以上须≥60 分【事实】；Higress：初赛交方案文档+**托管于 AtomGit 的源代码**+演示视频，决赛交 PPT+**可完整复现运行的源代码**并现场运行；方向一含 GAIA 测试集 15 分；一/二/三等奖分别须≥90/85/80 分【事实】 | 代码托管 AtomGit 是硬要求（Higress 原文）【事实】 | OpenTenBase 两赛项获奖表（队名+奖级）【事实】；PaddleOCR、飞桨贡献赛获奖表含 AtomGit 仓库地址【事实】；Higress 名单仅图片 |
| C13 | CCF 开源创新大赛（第八届 2026；曾称“中国软件开源创新大赛”） | CCF 开源发展技术委员会；GitLink 平台 | 学会主办全国赛 | 开源任务挑战赛道（小米 openvela、飞桨、星绽 Asterinas、MindSpore、Mooncake 等赛题） | 第八届赛程：7-10 作品提交截止、8-04~8-10 决赛评审【未核实】 | 赛题多为向上游开源项目提交代码 | 飞桨赛题方博客列出第六届（2023）获奖者 GitHub 账号【事实】；GitLink 结果页为前端渲染/503 |
| C15 | 首届 OpenHarmony 竞赛训练营（2023）→ 2026 开源鸿蒙大学生创新大赛 | 开源鸿蒙项目群技术指导委员会主办、AtomGit 承办（2026）【未核实】 | 社区全国学生赛 | 2026：系统与技术创新、PC 专项积分、校园与创新应用三赛道；奖金池 176 万、200+ 高校 700+ 队【未核实】 | 校园赛道作品须上架鸿蒙应用市场【未核实】 | 是（AtomGit） | 结果公示仅在 gitcode.csdn.net（不在白名单） |
| C09 | 全国大学生信息安全竞赛·作品赛（第十九届 2026，暨第三届“长城杯”作品赛） | 教育部高教司指导等（未核） | 全国学生赛 | 作品赛 | 第十九届决赛哈尔滨，164 校 457 队【未核实】；“每组前 4 为一等奖”【声称，P429】 | 无 | 官方名单未能打开 |
| C11 | 全国大学生软件测试大赛（2026） | 慕测平台（未核） | 全国学生赛 | 开发者测试、Web 测试、嵌入式、**微信小微 AI 助手测评专项赛** | AI 测评专项：官方隐藏验证集打分；“归因分占 55%”【声称，P435】 | 无 | 官方名单未能打开 |
| C21a | 飞桨黑客松 PaddlePaddle Hackathon（第十期 2026）及飞桨启航计划 | 百度飞桨 | 企业开源贡献活动 | 任务认领制 | 完成任务获奖金/结项证书 | 是（PR 进上游） | 任务制，无“国奖” |
| C21b | 百度商业 AI 技术创新大赛（2024） | 中国人工智能学会主办、百度商业联合主办【未核实】 | 企业/学会全国赛 | 赛道一：基于大模型的广告检索 | 策略指标:推理效率 = 7:3【声称，P438 README】 | 否 | 榜单在 aistudio（未能打开） |
| C21c | 科大讯飞 AI 开发者大赛 / “星火杯”（2026） | 科大讯飞 | 企业全国/全球赛 | 大模型应用 | 未读到 | 否 | 未读到；GitHub 同名“星火杯”多为高校校内赛 |
| C21d | Create@AI 创客松第四季 Multi-Agent for X（2024-04） | 阿里云/魔搭社区/Datawhale | 企业黑客松（面向创业者与开发者） | 基于 AgentScope 的多智能体应用 | 25 队入围 Demo Day（2024-04-13）【未核实】 | 作品为魔搭创空间（可 git clone）【事实】 | 第三方聚合仓称官方复盘逐项公布【D】 |
| C21e | 昇腾 AI 创新大赛·算子挑战赛（S7/S8 赛季、2024 年度冠军赛） | 华为昇腾 | 企业赛 | AscendC 算子性能 | 未读到 | 否 | 未读到 |
| C21f | 火山引擎/扣子：Vibe Coze AI 挑战赛（2025-11~12）、AI 智能体挑战赛（2024）、火山杯 Agent 创新大赛 2026 | 字节跳动火山引擎/扣子 | 企业赛 | 企业 AI 应用等 | 12 个获奖作品，作品链接多为飞书文档【D，聚合仓转述】 | 否 | 作品非源码 |
| C21g | 腾讯云黑客松智能渗透挑战赛（首届 2025-11、第二届 2026）→ 第三届腾讯云智能攻防挑战赛（2026-10） | 腾讯云鼎实验室 | 企业全国公开赛（企业队、个人、高校混赛） | 第三届：王座协议主赛场、线下安全智子专项、智能漏洞挖掘 | 首届奖励：一等奖第 1 名 6 万、二等奖第 2~3 名 4 万、三等奖第 4~6 名 2 万、优秀奖第 7~10 名 5 千、前 20 名开源贡献者获证书奖杯【事实，资源仓】；公开模型网关日志与“战队模型使用情况分析报表” | 鼓励开源（前 20 开源贡献奖） | 资源仓逐届列排名+开源仓库【事实】 |
| C21h | 腾讯开悟人工智能公开赛（2026） | 腾讯 | 企业全国赛（面向高校） | 王者荣耀 AI、四足机器人、无人机 | 未读到 | 否 | 官方页未能打开 |
| C21i | ZTE 星匠师智能体开发大赛（2026） | 中兴 | 企业赛 | 智能体 | — | — | 仅见区域赛自述 |
| C23 | 全国人工智能应用创新大赛（第二届 2026；总决赛 2026-12-25~27，晚于截止日，**无已完赛国赛结果**） | 主办方未核（官网 ai-race.com.cn） | 全国学生赛 | 通用赛道（校赛→区域赛→总决赛）、专项赛道（区域→总决赛） | 队员 1–3 人+指导老师 0–2 人；报名费 80 元/人；“5 道常规赛题+1 道开放赛题+指定开发平台”；六项评分；**必须提供 Agent 可访问网址，至少 3 个提示词示例**【声称，参赛队整理的官网规则二手稿】 | 否 | 未读到 |
| C24 | 睿抗机器人开发者大赛 RAICOM（2026） | 未核 | 全国学生赛 | 金融反诈赛道等 | 仓库内附规则 PDF | 否 | 未读到 |
| C25 | “兴智杯”全国人工智能创新应用大赛（第二届 2025） | 未核 | 全国赛 | — | — | — | 仅搜索摘要【未核实】 |

**1.2 逐条证据**
- 【事实】TXSQL 赛项奖金 30 万（基金会 20 万+腾讯追加 10 万），一等奖 1 名税前 8 万、二等奖 2 名各 4 万、三等奖 6 名各 2 万、优秀奖 10 名各 0.2 万；一等奖作品得分须≥90 分否则轮空；时间节点 08-26 报名、10-22 初赛提交、11-08 决赛提交；代码贡献走 AtomGit — [OpenTenBase｜攻坚 SQL 性能瓶颈！OpenTenBase-TXSQL SQL 改写挑战赛启动｜2025-08-29](https://github.com/OpenTenBase/website/blob/659bddcaca2af45a26b3f598b44f8555b4b84ee6/content/chinese/news/news-post-40.md)（查阅 2026-12-19）
- 【事实】两 OpenTenBase 赛项共 357 支队伍报名，2025-12-19 在深圳决赛路演；TXSQL 赛项：IDSM-DB 一等奖，深藏blue队、DSEG 二等奖，竞界智能、TXoptimize 三等奖；多模态赛项：竞界智能一等奖，Programmer、老D 二等奖，另 6 队三等奖 — [OpenTenBase｜OpenTenBase两大赛项圆满落幕，获奖名单荣耀揭晓！｜2025-12-22](https://github.com/OpenTenBase/website/blob/659bddcaca2af45a26b3f598b44f8555b4b84ee6/content/chinese/news/news-post-55.md)（查阅 2026-12-19）
- 【事实】Higress AI 网关开发挑战赛：开放原子开源基金会主办，参赛对象“面向全球范围内的企业开发者、在校师生、科研人员及个人开发者”；初赛须提交“托管于AtomGit平台上的项目源代码”；决赛须“可完整复现运行的源代码”并现场运行；一/二/三等奖分别须 ≥90/85/80 分；奖金池 20 万 — [Higress｜一等奖6万，Higress AI 网关开发挑战赛正式上线｜2025-10-10](https://github.com/higress-group/higress-group.github.io)（站点源码 `src/content/blog/Higress-gvr7dx_awbbpb_kpl5gekk8dhpr2sr.md`，查阅 2026-12-19）
- 【事实】Higress 赛 77 支团队报名、11 支进决赛，2025-12-24 落幕；获奖名单以图片发布（img.alicdn.com 不可访问）— 同站 `Higress-gvr7dx_awbbpb_ra13rhoba09uz5ys.md`（2025-12-30）
- 【事实】PaddleOCR 算法模型挑战赛：211 支团队、671 人报名，10 支提交、8 支过代码审查、5 支进决赛（2024-04-12 苏州）；获奖表直接给出 `atomgit.com/paddleocr_competition/*` 仓库；赛题二二等奖为天水师范大学老师带 3 名本科生、“只有几张消费级显卡” — [飞桨社区｜PaddleOCR 算法模型挑战赛圆满落幕｜2024-04-17](https://github.com/PFCCLab/blog/blob/0bdcb37eb3bb812ad5b6b402fa2d19b019c5f5a8/src/posts/suzhou-kaifangyuanzi.md)（查阅 2026-12-19）
- 【事实】第一届开放原子开源大赛·飞桨开源贡献挑战赛 2023-12-15 决赛，2 支一等奖（IDEA 研究院、浙江大学 FAIR Mesh），获奖表含 AtomGit 代码与 PR/RFC 地址 — [飞桨社区｜飞桨开源社区参加开放原子开源大赛 & 开发者大会｜2023-12-26](https://github.com/PFCCLab/blog/blob/0bdcb37eb3bb812ad5b6b402fa2d19b019c5f5a8/src/posts/wuxi-kaifangyuanzi.md)
- 【事实】第六届 CCF 开源创新大赛飞桨赛题：一等奖 @megemini，二等奖 @qiuwenbogdut、@co63oc、@zrr1999，并链接“第六届 CCF 开源创新大赛决赛结果通知”（微信，未打开）— [飞桨社区｜飞桨开源社区参加中国开源软件创新大赛剪影｜2023-10-25](https://github.com/PFCCLab/blog/blob/0bdcb37eb3bb812ad5b6b402fa2d19b019c5f5a8/src/posts/xian-event.md)
- 【事实】腾讯云智能攻防挑战赛资源仓：自述“官方赛事资源仓”，三届累计 1500+ 队；第三届 634 支战队、三条赛道；第三届主赛场一等奖四川大学 alkaerr，二等奖 whatcanisay（顺丰成文实验室）与 Cruiser（香港城市大学（东莞）等）；安全智子专项一等奖金银湖队（华中科技大学网络安全学院等）；首届前 20、第二届前 20 逐行给出开源仓库 — [Yeti-791｜Tsec-Hackathon README](https://github.com/Yeti-791/Tsec-Hackathon)（查阅 2026-12-19；维护者身份为【推断·中】：README 自称官方并留云鼎实验室负责人联系方式，zc.tencent.com 未能打开）
- 【事实】openKylin 承办的“面向RISC-V架构的AI开发框架构建与优化大赛”（开放原子开源大赛赛道）：148 家企业、180 所高校、378 组，20 组进决赛；仓库“获奖作品”目录全是空 `.keep`，无代码 — [openkylin/competition README](https://github.com/openkylin/competition)（gitee 镜像同内容）
- 【事实】OpenHarmony SIG 仓库收集“OpenHarmony 开源开发者成长计划·解决方案学生挑战赛”约 58 件学生作品（目录名=作品名_姓名），README 设一等奖 3 名（1.2 万）、二等奖 10 名、三等奖 50 名，但不标注每件作品奖级 — [gitee｜openharmony-sig/online_event/solution_student_challenge](https://gitee.com/openharmony-sig/online_event/tree/master/solution_student_challenge)（WebFetch，查阅 2026-12-19；届次年份未核）
- 【事实】第二届开放原子大赛 OS Copilot 学习赛获奖名单文章存在（龙蜥社区，2025-03-20），正文仅“恭喜。”、名单为图片 — [阿里云开发者社区｜荣耀时刻！第二届开放原子大赛-OS Copilot 学习赛获奖名单新鲜出炉](https://developer.aliyun.com/article/1657773)
- 【事实】“CCF 开源创新大赛 Mooncake 赛题获奖名单揭晓”（2026-09-11）存在，正文无名单 — [阿里云开发者社区](https://developer.aliyun.com/article/1762781)
- 【声称】全国人工智能应用创新大赛（第二届）规则二手整理（官网 ai-race.com.cn，整理于 2026-10-31）— [yukiiiii777/anxun-agent docs/01-赛事信息.md](https://github.com/yukiiiii777/anxun-agent/blob/63d8d40/docs/01-赛事信息.md)
- 【未核实】第三届开放原子大赛 ModelEngine AI 创新应用学习赛：武汉学院“量子工坊”队基于 Nexent 的病理智能体获全国总决赛一等奖；赛事要求基于 AppPlatform 或 Nexent 开发行业智能体 — 搜索摘要转述 [武汉学院新闻](https://www.whxy.edu.cn/info/1011/19001.htm)（未能打开）
- 【未核实】首届 OpenHarmony 竞赛训练营一等奖为华中科技大学“名称暂定队”病床巡检终端，二等奖金陵科技学院“我是个rapper”（轻量级图表组件库）、上海交大“Almony” — 搜索摘要转述 [OpenHarmony 官方 CSDN](https://blog.csdn.net/openharmony/article/details/134271366)（521，未能打开）；华科俱乐部荣誉页亦称“全场唯一一等奖” — [hust-open-atom-club 奖项与荣誉](https://github.com/hust-open-atom-club/OpenAtomClub/blob/HEAD/pages/_wiki/award_honors.md)【声称】

### Inferences
- 【推断·高】“开源赛”与“企业 AI 赛”中，**带代码链接的正式结果**主要出现在**赛项承办方自己的网站/博客源码仓库**（OpenTenBase、飞桨、Higress），而不是基金会总站或学会官网；Path A 的高效入口是 GitHub 上承办社区的 `website`/`blog` 仓库，而不是搜索引擎。
- 【推断·高】开放原子大赛把“代码托管 AtomGit”写进提交规则，意味着获奖作品**大多存在公开源码**，但本环境 gitcode/atomgit 返回 HTTP 418，导致 P404–P407 等“证据 A+官方链接”的作品代码无法核验——这是本线核心样本偏少的最大单一原因，而不是作品不开源。
- 【推断·中】C21g 腾讯赛虽有最完整的“排名→仓库”链路，但它是企业公开赛（企业安全团队同场），不应与学生赛奖级等同；其“二等奖/三等奖/优秀奖”多由排名+奖励规则推出。
- 【推断·中】适合 3 人本科队+笔记本+约 2000 元按量 API 的：C14 中的 SQL 改写类、学习赛类赛项（LLM API+本地 MySQL 即可）；C13 开源任务挑战赛（贡献型任务，openvela 有 Goldfish 模拟器，真机可选）；C23（规则限 1–3 人、80 元/人、重“可访问 Agent 链接”）；C11 AI 测评专项（比赛提供模型接口别名 `deepseek-flash`【声称】）。PaddleOCR 赛题二的“天水师范 3 名本科生+消费级显卡获二等奖”是低资源可行的直接案例【事实】。不太适合：C21g（对手含企业团队，token 消耗数量级为 10 亿–45 亿【声称，sapper-v2 README】）、C21e（需昇腾 NPU）、C21h（需平台训练资源）。

### Gaps
- C09、C11、C13（第七/八届）、C15（2026 开源鸿蒙大学生创新大赛）、C21b/c/e/h、C23、C24 的**正式获奖名单均未能打开**（官网不在白名单、CSDN 521、gitlink 503/前端渲染、公众号不可达），对应作品只能停在证据 C/D。
- 开放原子大赛第二、三届**总名单**未见；Higress、OS Copilot 学习赛名单是图片。
- 讯飞、智谱、腾讯元器、通义/天池等是否在 2023–2026 有“面向高校、有国赛结果”的 AI 应用赛，本批未找到可打开的官方材料，**不能据此判断不存在**。
- C23 主办单位、首届（2025）结果未核实。

---

## 二、问题 2：国奖/决赛获奖作品能否可靠对应到真实公开源码？（Path A + Path B）

### Takeaway
共整理 **51 条线索（P401–P451）**，其中约 38 条带有全国/决赛级奖项口径；按四项核验，**核心国奖源码样本 7 个（全部为证据 A），严格开源子集 7 个**，远低于 40 的目标。另有 5 条“证据 A+官方直链”因 AtomGit 不可访问或代码在子模块而“待定”。C09/C11 的 9 条线索全部停在证据 C（作者自述）。

### Cited Findings

**2.1 计数（分母均为 51 行线索）**

| 指标 | 数量 | 说明 |
|---|---|---|
| 线索总数 | 51 | 含全国/决赛级获奖口径线索 38 条；普通名次/参赛/任务制对照 11 条；区域奖或非奖级口径 2 条（P447、P426） |
| 证据 A | 22 / 51 | 承办方网站/博客源码仓库 8 行（OpenTenBase 3、飞桨·开放原子 5）；第六届 CCF 飞桨赛题 1 行；腾讯赛资源仓 13 行（维护者身份为推断） |
| 证据 B | 0 / 51 | 高校新闻（*.edu.cn）均不可打开 |
| 证据 C | 21 / 51 | README/仓库描述自述（含 C09 7 条、C11 2 条、C13 3 条、C14 5 条等） |
| 证据 D | 8 / 51 | 第三方聚合、搜索摘要、参赛仓 |
| 匹配强度 强/较强 | 27 / 51 | 其中“强”17（多为官方/资源仓直链），“较强”10 |
| 核心国奖源码样本 | **7 / 51**（A=7，B=0） | P401、P403、P408、P409、P410、P413、P416 |
| 严格开源子集 | **7 / 7 核心** | Apache-2.0×3（P401、P403、P408）、AGPL-3.0×2（P409、P416）、MIT×2（P410、P413） |
| 其中学生/学会赛（C13/C14） | 3 | P401（2025 一等奖）、P403（2024 一等奖）、P408（2023 一等奖） |
| 其中企业公开赛（C21g） | 4 | P409（首届第 3）、P410（第三届线上赛冠军）、P413（首届第 9）、P416（第二届第 3，唯一 AK） |
| 待定（A+官方直链但代码未核） | 5 | P404–P407（AtomGit 418）、P412（主仓仅子模块） |

**2.2 核心样本与重要线索（详见 CSV）**
- 【事实】P401 SQLoptimize ↔ 第三届开放原子大赛 TXSQL 赛项一等奖（IDSM-DB）：官方名单只有队名，README 写“团队 IDSM-DB，华中科技大学…本项目荣获一等奖”；首提交 2025-09-09，功能提交止于 2025-11-19（21b15a8），2026-05-27 补 LICENSE（Apache-2.0）与异步重构 — [SQLoptimize@dff661a](https://github.com/xjdysq/SQLoptimize/tree/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985)。匹配“较强”（队名+赛项+奖级三项独立吻合，时间合理）；疑点：学校仅自述。
- 【事实】P403 OpenOCR ↔ PaddleOCR 挑战赛赛题一一等奖（openocr，复旦）：官方表给 `atomgit.com/paddleocr_competition/openocr`（418）；GitHub Topdu/OpenOCR README 写“由复旦 FVL OCR 团队开发”“在 OCR competition leaderboard 上超 PP-OCRv4 基线 4.5%”并链接 aistudio 竞赛榜 — [Topdu/OpenOCR](https://github.com/Topdu/OpenOCR)。GitHub 版为持续演进的研究工具箱，参赛版本未定位。
- 【事实】P408 xdoctest 引入飞桨工作流 ↔ 第六届 CCF 开源创新大赛飞桨赛题一等奖：Tracking Issue #54705 由同一账号 megemini 于 2023-06-16 创建，题目一致 — [PaddlePaddle/Paddle#54705](https://github.com/PaddlePaddle/Paddle/issues/54705)。属“贡献型作品”，代码已合入上游（Apache-2.0）。
- 【事实】P409 LuaN1aoAgent（广州大学 BinX，首届第 3）、P410 sapper-v2（第三届线上赛冠军，tag `v18-champion` = 240e4f8，2026-11-01）、P413 CHYing-agent（首届第 9）均由腾讯赛资源仓直接链接 — [Tsec-Hackathon](https://github.com/Yeti-791/Tsec-Hackathon)。P416 Cairn（第二届最终第 3、54/54 唯一 AK）由资源仓表与仓库 README Results 两处独立吻合 — [oritera/Cairn@8e7e0ea](https://github.com/oritera/Cairn/tree/8e7e0ea67552383851dfcabfba0c4e9c8d007878)。注意：sapper-v2 的“冠军”是**线上赛**口径，第三届**决赛**一等奖是四川大学 alkaerr（GitHub 搜索未找到其仓库）。
- 【事实】P404–P407：PaddleOCR 赛题二一等奖（北京交通大学）、二等奖（天水师范大学）、飞桨贡献赛一等奖（浙大 FAIR Mesh）、二等奖（上交 SOTAFinder），官方表均有 AtomGit 仓库地址，但本环境 `git ls-remote https://gitcode.com/...` 与 WebFetch 均返回 HTTP 418。
- 【声称】C09：P429 音落留痕（第十八届全国二等奖，Apache-2.0）、P430 MiniSentry（第十八届三等奖，仅静态分析子模块）、P431 国密生物特征智能锁（第十七届国家三等奖，Apache-2.0）、P432 ERASER 隐私遗忘（第十七届二等奖，无许可）、P433/P434 为 2018/约 2019 老项目 — 见 CSV 各行仓库链接。
- 【声称】C11：P435 微信小微 AI 助手测评 Team 084（2026，全国第 16 名·国家级三等奖，V6.9 隐藏验证集 88.3954 分）— [xiaowei_team084](https://github.com/GuoQiZhan/xiaowei_team084)；P436 为赛后经验 Skill，不是参赛作品。
- 【声称】C13：P419/P420 openvela 音频事件检测（一等奖）与智能家居智能体（二等奖），同一账号上传、均含“决赛增量文档”“评委问答”等过程材料 — [openvela-smart-home@e8a86bd](https://github.com/ARongvv/openvela-smart-home/tree/e8a86bdadccc2086c494989c5c69497072ac60f8)。
- 【事实】排除/降级的典型：P447 NexaSight 仅“区域赛一等奖”；P426“星火杯全球总决赛 20 强”不是奖名（作者自己也注明）；P436 非作品；P441、P442、P402、P451 有奖无仓库；P439/P440 魔搭创空间代码可读但奖项只来自第三方聚合仓（D）。

**2.3 可比案例（同届同题不同名次，且多为公开代码）**
- 【事实】C21g 首届：第 3（P409）、第 4（P411，企业队）、第 7 优秀奖（P412）、第 9（P413）对照第 15（P414）、16（P444）、17（P418）、18（P445）、25（P446）、35（P415）——同一赛题、同一评测平台、名次由主办方资源仓给出，是本线**最完整的同题多名次组**。
- 【事实】C14 TXSQL：一等奖 P401 有代码，二/三等奖 4 队（P451）无仓库——可比组缺对照代码。
- 【事实】C14 PaddleOCR 赛题二：一/二/三等奖与 3 个开源贡献奖均有官方 AtomGit 地址（P404、P405 等）——若 AtomGit 可访问，即可成组对比。
- 【声称】C14 狼人杀赛题：P425 三等奖 vs P443 参赛方案（奖级未知，不能当未获奖）。

### Inferences
- 【推断·高】在本线范围内，“证据 A”几乎只来自承办方/资源仓，“证据 B”为 0 是网络限制（*.edu.cn 不可开）造成的，不代表学校没有报道；C09/C11 若能打开 isclab/mooctest 或学校新闻，至少 P429、P431、P435 有望升为 A/B。
- 【推断·中】企业/开源赛获奖仓库普遍**在赛后补许可证并继续开发**（P401 赛后 6 个月补 Apache-2.0；P422 赛后 17 个月补许可；P419 赛后改许可），因此“获奖时版本”需要按提交日期切分，sapper-v2 的比赛标签是少见的好做法。
- 【推断·中】高星≠高奖：CyberStrikeAI（约 9k 星）首届仅第 17 名；LuaN1aoAgent 1.5k 星为第 3 名。

### Gaps
- 未达“≥40 个核心样本”目标：实得 7 个（学生/学会赛仅 3 个）。主要缺口：AtomGit/gitcode（418）、gitcode.csdn.net、CSDN（521）、gitlink（503）、ciscn/isclab、mooctest、aistudio、zc.tencent.com、各校新闻站。若协调者开放 atomgit.com/gitcode.com 的浏览器式访问或 api.gitcode.com，P404–P407 可立即复核并大概率进入核心样本。
- 腾讯赛资源仓维护者身份未独立核实；若被否认，P409/P410/P413 及 C21g 其余行的证据应降为 C。
- P412 子模块未克隆；P418 元数据被 GitHub search 拒绝（422）。

---

## 三、问题 3：智能体/大模型作品的代码里能看到什么（工具调用、状态/记忆、任务分解、权限/人工确认、失败恢复、评测）？

### Takeaway
已静读的 10 个智能体/LLM 仓库中，**工具调用与多步编排普遍存在，失败重试普遍但粗糙，权限/人工确认只有 3 个有实际代码，系统化的准确率/延迟/成本评测只有 2–3 个有可复核脚本或数据**；最成熟的是企业公开赛（C21g）作品，学生赛作品中 SQLoptimize 的“形式化等价校验+有限重试”最有方法论价值。

### Cited Findings

| P | 作品 | 工具调用 | 状态/记忆 | 任务分解 | 权限/人工确认 | 失败恢复 | 准确率/延迟/成本评测 |
|---|---|---|---|---|---|---|---|
| P401 | SQLoptimize | MySQL EXPLAIN、统计采集、Z3/SQLSolver 等价校验作为图节点 | LangGraph `SQLState`（iteration_count、多方案队列） | 固定流水线：计划→统计→LLM 生成多方案→等价校验→成本→报告 | 无 | 等价失败→`fix_equivalence` 回环；EXPLAIN 失败→`fix_sql`；`max_iterations` 默认 2 | 仓库内无基准集结果；表名白名单限 TPC-H/TPC-DS |
| P410 | sapper-v2 | 以 `claude -p` CLI 为执行引擎（可换 `SAPPER_BIN`） | 事实图 Store，JSON 原子写入 | 指挥官/将军/士兵/侦察兵分层；intent 由 worker 认领 | intent `requires_confirmation` 未确认则拒绝写结论；但默认可传 `--dangerously-skip-permissions` | 指数退避（≤120s）+ key 池轮换；士兵上下文饱和（约 26 万 token）即换人并留手册 | README 给比赛分数与 token 对比（10 亿 vs 45 亿）【声称】，赛后自测 82.55【声称】 |
| P409 | LuaN1aoAgent | 每任务独立 Docker 执行器+网关；技能目录 | 因果图投影、会话持久化、`--resume` | planner 命令、任务/路由/连接分层 | 证据引用强制：已证实漏洞/成功利用节点无 evidence 引用不得写入；连接变更需管理员 capability | projector 重试调度；资源回收器 | `run-report.ts`、`epoch-budget-clock.ts`（预算时钟）；未见公开准确率数据 |
| P420 | openvela 智能家居（cAGENT，C） | 本地细粒度工具+Node 动态工具+MCP tools-only | Session、Skill 按需读取 | ReAct 单循环 | 策略回调 ALLOW/DENY/REQUIRE_CONFIRM，**MVP 中确认等同拒绝** | `max_steps=4`、预算重试 | README 给代码体积口径，无准确率 |
| P413 | CHYing-agent | Claude Agent SDK+MCP | agent-work 目录 | — | 少量 | 多处 retry | **自带 `benchmark/`、`benchmark-results/report_*.json`、`run_benchmark.py`** |
| P414 | newmapta | CrewAI 工具 878 行 | `LongTermMemory`、`memory=True` | `Process.hierarchical` | 无 | `max_iter=8/25` | 无 |
| P426 | GradLoop（C） | RAG/文档解析 | LangGraph | 计划决策 | 隐私分级 `requires_confirmation` | LLM 评分非法 JSON 重试一次后回退确定性 baseline | `data/public_eval` 10 条合成集+双评分策略文档 |
| P425 | WolfAgent（C） | AgentScope | Qdrant 跨局累积记忆 | — | 无 | 少量 | 无 |
| P423 | museum.ai（C） | LangChain/LangGraph | 多轮历史 | 意图识别 | 无 | 无 | README 称 RAG 脚本含性能测试 |
| P439 | BedtimeStory（D） | AgentScope 群聊+TTS | 配置化角色 | 多角色串联 | 无 | 无 | 无 |

- 【事实】SQLoptimize 状态图与重试上限：[graph.py#L233-L314](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L233-L314)
- 【事实】sapper-v2 结论权限检查与引擎重试：[lib/sapper.py#L741-L750](https://github.com/N1nEmAn/sapper-v2/blob/d6641ea5720e80b302d3224f8ece11e3c0a067af/lib/sapper.py#L741-L750)、[#L1427-L1490](https://github.com/N1nEmAn/sapper-v2/blob/d6641ea5720e80b302d3224f8ece11e3c0a067af/lib/sapper.py#L1427-L1490)
- 【事实】cAGENT 确认策略与步数上限：[policy.h#L36](https://github.com/ARongvv/openvela-smart-home/blob/e8a86bdadccc2086c494989c5c69497072ac60f8/packages/cAGENT/include/cagent/policy.h#L36)、[agent_core.c#L43](https://github.com/ARongvv/openvela-smart-home/blob/e8a86bdadccc2086c494989c5c69497072ac60f8/packages/cAGENT/src/core/agent_core.c#L43)
- 【事实】LuaN1ao 证据强制与权限边界见 README（“Enforced provenance…cannot be written without evidence references”“connectivity:manage capability”）— [LuaN1aoAgent@78c1d38](https://github.com/SanMuzZzZz/LuaN1aoAgent/tree/78c1d38948c77788a89a8a49923bd200d0c6789c)
- 【事实】GradLoop 双评分与回退策略 — [docs/grading-evaluation.md@07871dd](https://github.com/Iroha-P/gradloop-ragsdk-omni/blob/07871dddbe2dd079fbf970be45b3a0add86003d5/docs/grading-evaluation.md)
- 【事实】赛事侧评测：Higress 方向一用 GAIA 测试集计 15 分；百度商业 AI 大赛把推理时延计 30%【声称】；腾讯赛公开全部战队模型网关对话日志与 token 使用报表（资源仓链接到 challenge.zc.tencent.com 与 docs.qq.com，未打开）。

### Inferences
- 【推断·高】“人工确认/权限”是学生作品的普遍短板：10 个仓库里只有 sapper-v2、LuaN1ao、cAGENT 有实际拦截代码，且 cAGENT 把“需确认”直接当拒绝；这是 3 人队可以做出差异化的点（可审计的确认协议+回放）。
- 【推断·高】把**确定性校验器**（Z3/SQLSolver、证据引用约束、Pydantic 量表）放在 LLM 输出之后、并设硬上限重试，是本线获奖作品里最可迁移的工程模式。
- 【推断·中】成本/延迟评测在赛事规则里出现（GAIA、推理效率 30%、token 报表），但作品仓库很少自带可复跑脚本；带 benchmark 目录的 CHYing-agent 是例外。

### Gaps
- 未运行任何代码，所有“评测”只到“有无脚本/数据文件”层面；sapper-v2、CHYing 的分数与 token 数为自述或主办方报表，未复核。
- Cairn（P416）只做了目录检查（约 9k 行 Python，README 自述最终第 3、54/54 AK），未读核心调度代码。

---

## 四、建议深拆候选（4–6 个）

| 优先 | P | 作品 | 年份/赛事/奖 | 证据·匹配·许可 | 推荐理由 |
|---|---|---|---|---|---|
| 1 | P401 | SQLoptimize | 2025 C14 OpenTenBase-TXSQL 一等奖 | A·较强·Apache-2.0 | 学生赛一等奖、LLM 智能体+形式化校验，API 费用低、笔记本可复现；有官方同题二/三等奖队名可做可比 |
| 2 | P409 | LuaN1aoAgent | 2025 C21g 首届第 3 | A*·强·AGPL-3.0 | 高校队（广州大学），证据约束图谱、沙箱、预算、会话恢复齐全；同题多名次可比组 |
| 3 | P410 | sapper-v2 | 2026 C21g 第三届线上赛冠军 | A*·强·MIT（有比赛 tag） | 唯一有比赛版本标签；多智能体分层、换人、key 轮换、确认门；成本口径可讨论 |
| 4 | P408 | xdoctest 引入飞桨 | 2023 C13 飞桨赛题一等奖 | A·强·Apache-2.0 | 贡献型国奖样本，几乎零算力成本，适合 3 人队路线对照 |
| 5 | P403 | OpenOCR | 2024 C14 PaddleOCR 赛题一一等奖 | A·强(AtomGit)/较强(GitHub)·Apache-2.0 | 模型类反例/对照：实验室团队，资源需求远超 2000 元 |
| 备选 | P420 | openvela 智能家居 cAGENT | 2026 C13 二等奖 | C·较强·Apache-2.0 | 端侧 C 语言智能体+确认策略，需补官方名单 |

（A* = 腾讯赛资源仓口径，维护者身份为推断）

---

## 五、无法访问的关键链接（待协调者开放后复核）
- competition.atomgit.com（ENOTFOUND）；gitcode.com / atomgit.com 仓库（HTTP 418，含 P402、P404–P407、P422 官方组织仓库）
- gitcode.csdn.net（ENOTFOUND；2026 开源鸿蒙大学生创新大赛结果公示）
- blog.csdn.net/OpenAtomFund/article/details/135036144、blog.csdn.net/openharmony/article/details/134271366（HTTP 521）
- www.gitlink.org.cn/competitions/2026（503，且为前端渲染）
- img.alicdn.com（Higress 获奖名单图片，403）；higress.ai（ENOTFOUND）
- jwc.hznu.edu.cn 两个 PDF（404/无响应）；www.whxy.edu.cn、startup.aliyun.com、zc.tencent.com、aistudio.baidu.com、mp.weixin.qq.com（未在白名单）

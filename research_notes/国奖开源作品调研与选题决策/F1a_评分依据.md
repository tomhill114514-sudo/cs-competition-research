# F1a 候选评分依据（上半 A：33 个候选）

状态：已完成（33/33 已评分，未评分 ID：无）｜最后更新：2026-12-20｜工具调用约 75 次

评分口径：00_研究规范 §12。每维 0–5（步长 0.5），先逐项打分、不计总分不排序；未知项给保守分+区间+置信度。

通用约定（适用于下列全部候选）：
- 【事实】4C（C01）2026 规则：开放选题（第 1–5 类）、同校 2–9 名本科生、国赛答辩≥2 人；若用 AI 工具须用组委会附件 4 所列 15 款国产工具（附件未取得）（R1_赛事地图.csv C01 行）。2027 届通知截至 2026-12-19 未发布 → 凡只适配 C01 的候选“赛道”记 3.5（规则已发布但白名单未核、且以 2026 规则推断 2027），赛道_单人记 1.5（4C 须≥2 人，只能退到人数未核的备选赛事）。
- C13 CCF 开源创新大赛：2026 已颁奖，面向全球学生/开发者，组队人数未查到（R1）；C09 信安作品赛每队≤4 人、只收防御性题目（2025 条款）；C28 大学生 AI 安全竞赛 2026：本专科、≤4 人、1 名教师；C04 OS 赛 1–3 人不跨校；C07 团队 3–15 人（第三方存档）；C11 软件测试大赛最新规则仅见 2024（R1）。
- GitHub 检索用 `gh api -X GET search/repositories`（按星排序取前 5），星数/许可/推送日期为 2026-12-20 实时返回值；HF 数据卡用 `https://huggingface.co/api/datasets/<id>`（2026-12-20）。
- 情景重打只改 6 项：交付_单人/赛道_单人/数据_单人（1 人、约 500 元、120 人时），交付_实验室/数据_实验室/技术_实验室（5 人、GPU/导师）。

## K001 通知截止事项抽取与漏办提醒
- 检索：GitHub `deadline extraction notification`（3 条）、`notice deadline extraction LLM calendar`（0）、`通知 截止 提取`（6 条）。
- 核验：【事实】同功能学生仓 ≥4 个：[Elias-2z/CampusInbox](https://github.com/Elias-2z/CampusInbox)（规则+Ollama 抽取、人工审核、截止日历，★0，无许可）、[HLGZJY/campus_notice_assistant](https://github.com/HLGZJY/campus_notice_assistant)（抓通知+LLM 抽截止/地点）、[Z-Shadow-bot/QQ-Secretary](https://github.com/Z-Shadow-bot/QQ-Secretary)（MIT，QQ 群同一通知多条合并）、kaka11265228/ai-notice-assistant（MIT）。日历/待办 App 自然语言识别【未核实】。
- 国奖：4C 2022001486《实践路上》一等（A）为校园流程邻近，非通知抽取。
- 数据：DE58 自采（自有、需去标识）；赛道 C01(1)（2026）。
- 逐维：需求 3.5 团队即用户但漏办损失未测｜赛道 3.5 见通用约定｜差异 2 同构学生仓多，只剩证据层差异｜技术 2.5 LLM 抽取+去重，难点浅｜数据 3.5 自采易得、隐私可控｜交付 4 两周可出｜验证 3.5 F1 可测，漏办 A/B 难显著｜演示 3.5 粘贴→结构化直观｜后续 3 自用延续。
- 置信度：中。

## K010 培养方案毕业要求核对器
- 检索：GitHub `degree audit`（337 条）、`培养方案 毕业 审核`（1 条）、`graduation requirement checker`（19 条）。
- 核验：【事实】[Testing555123/hkust-gradcheck](https://github.com/Testing555123/hkust-gradcheck)：离线 LLM 管线抽取 255 份 HKUST 培养方案 PDF、页码溯源、与 1,144 门课程交叉校验（★0，2026-09 推送）——与本项同构；美国 degree audit 开源：graduatenu（GPL-3.0，★27）、Degree-Audit-Plus（MIT，★17）、degreepath/auditor（AGPL-3.0）。国内教务系统自带毕业审核【未核实】。
- 国奖：4C 2022046582《东电智慧教务》二等（A）。
- 数据：各校公开培养方案（未逐校核）；成绩单须本人同意。
- 逐维：需求 3 痛点真实但可能被教务系统覆盖｜赛道 3.5｜差异 2 已有同构开源｜技术 3 DSL+规则审计属确定性校验器｜数据 3 培养方案公开、成绩须授权｜交付 4 单专业两周可做｜验证 3.5 与人工审核一致率清晰，需辅导员配合｜演示 3.5｜后续 3。
- 置信度：中。

## K017 编程作业失败测试驱动的分级提示
- 检索：GitHub `programming hints LLM without revealing solution`、`AI tutor programming hint leakage`、`CodeHelp guardrails`（均 0）；WebSearch `CodeHelp large language models guardrails programming classes hints`。
- 核验：【事实·仅摘要级】CodeHelp（Liffiton 等，ACM 2023，DOI 10.1145/3631802.3631830）用多阶段提示与护栏避免给出解答代码（[arXiv 2308.06921](https://arxiv.org/abs/2308.06921)，仅读摘要）；“One Step at a Time”结合 LLM 与静态分析生成下一步提示（[arXiv 2410.09268](https://arxiv.org/html/2410.09268v1)，仅标题）。补检 WebSearch `编程课 AI助教 不直接给答案 提示 头歌 OJ 大模型 上线`：UNSW 引导式编程模型（[UNSW 2024-04](https://www.unsw.edu.au/news/2024/04/teach-them-how-to-fish-unsw-researchers-develop-educational-large-language-model)）、哈佛 CS50 AI 助教论文、[arXiv 2604.11836](https://arxiv.org/abs/2604.11836) 课程感知 AI 导师、安庆师范《数据结构》“启思”（[网易号](https://www.163.com/dy/article/L1D2PQCI0514DG98.html)）——均仅摘要；头歌/OJ 同类上线信息未检到。
- 数据：【事实】DE06 MBPP cc-by-4.0（1K–10K）、DE05 HumanEval mit（<1K），HF API 2026-12-20。
- 逐维：需求 3.5 教师/学生双方痛点有据（E1 D02）｜赛道 3.5 C01(5)/(2)｜差异 2.5 学术先例存在，新增=失败测试驱动+泄露率｜技术 3.5 差分执行定位+泄露检测器可自研｜数据 4 公开基准已核｜交付 4｜验证 4 通过率/泄露率/基线清楚｜演示 4 同一错误提交三方对比｜后续 3.5 课程可沿用。
- 置信度：中。

## K022 演讲/答辩视频分项反馈与效度门控
- 检索：GitHub `presentation feedback filler words speech pace`（6 条）、`演讲 评分 语速`（0）。
- 核验：【事实】AI 演讲教练原型多：zerograveety/Vocal-Speech-Analysis、rohithb2007/SpeakUp、ayaank-2005/WLU-Hackathon-Pitch-Ready（★0–2）。补检 WebSearch `PowerPoint Speaker Coach filler words pace feedback`：【事实·官方帮助页摘要】Speaker Coach（原 Presenter Coach）给出语速、约 200 个填充词库提示与彩排报告（[Microsoft 支持页](https://support.microsoft.com/powerpoint/suggestions-from-speaker-coach)）；微软教育博客称目前只理解英语和西班牙语（仅摘要）→ 中文场景留有空间，但“分项反馈”本身不新。
- 国奖：P006（4C 2023 一等，A；D2：无系统分 vs 人工分数据）。
- 数据：无公开中文演讲评分集，须自录授权视频（含人脸声音）。
- 逐维：需求 3 有一等先例但用户损失靠推断｜赛道 3.5｜差异 2.5 功能与 P006 重合，门控可检验｜技术 3｜数据 2.5 自建+教师评分成本｜交付 3.5｜验证 3.5 ICC/Spearman 但样本小｜演示 3 门控不够直观｜后续 3。
- 置信度：中。

## K028 SQL 作业等价判分（反例数据库）
- 检索：GitHub `VeriEQL`（4）、`XData SQL grading`（1）、`SQL equivalence counterexample`（2）。
- 核验：【事实】[VeriEQL/VeriEQL](https://github.com/VeriEQL/VeriEQL)（★28，许可 NOASSERTION，2026-03 推送）做有界等价验证并给反例；XData（IIT Bombay，SQL 判分测试数据生成）GitHub 仅见学生衍生仓 [rgBoss12/XDataGrading](https://github.com/rgBoss12/XDataGrading)（2018）；[MOULAYID/sqlcountercase](https://github.com/MOULAYID/sqlcountercase)（Apache-2.0，2026-12 新建，★0）。SQLSolver（Apache-2.0）沿用 E2 核验。
- 国奖：P401 SQLoptimize（C14 2025 一等，A）。
- 数据：【事实】Spider cc-by-sa-4.0、BIRD mini-dev cc-by-sa-4.0（HF API 2026-12-20）。
- 补检 WebSearch `XData test data generation grading SQL queries IIT Bombay`：【事实·摘要级】XData（IIT Bombay）按“错误查询多为正确查询的小变异”生成数据集判分，学生查询在全部数据集上与教师查询一致即判对（尽力测试、非证明）；论文称在本科数据库课使用，优于预定义数据集与助教人工批改（[arXiv 1411.6704](https://arxiv.org/abs/1411.6704)）；后续 [Edit Based Grading](https://arxiv.org/abs/1912.09019) 做部分给分。→ 差异由 2.5 下调为 2。
- 逐维：需求 3.5 助教判错/耗时可观察｜赛道 3.5（C01(1)；C13 备选）｜差异 2 XData 已实现核心思路，剩“证明器保证判对+反例展示+中文课程误判率”｜技术 3.5 证明器+反例集成、部分黑盒｜数据 4｜交付 3.5 证明器环境与覆盖是关键风险｜验证 4.5 确定性、误判率可测｜演示 4.5 “测试库判对、反例库判错”一目了然｜后续 3.5。
- 置信度：中。

## K037 图片替代文本生成与“有用性”检查
- 检索：GitHub `alt text quality checker`（1）、`alt text generation accessibility LLM`（0）；WebSearch `WAVE "suspicious alternative text" alert filename alt`。
- 核验：【事实·二手文档】WAVE “Suspicious alternative text” 告警覆盖以 “image of” 开头、以 “image” 结尾、仅空格、文件名等（[Hack for LA WAVE 说明](https://hackforla.github.io/accessibility/known-issues-and-solutions/solutions-index/alert-suspicious-alternative-text/)）；W3C [F30](https://www.w3.org/WAI/WCAG21/Techniques/failures/F30) 把文件名/占位文本列为失败技术。GitHub [image-alt-checker](https://github.com/mohammadkhodaeiiii/image-alt-checker)（WordPress，★0）。
- 数据：【事实】DE26 cc0-1.0、10K–100K、英文（HF API 2026-12-20）。
- 逐维：需求 2.5 发布者动力弱、平台是否支持 alt 未核｜赛道 3.5｜差异 2.5 前三类已有规则工具｜技术 2.5｜数据 3.5 CC0 已核，中文需自建｜交付 4｜验证 3.5｜演示 3.5 读屏朗读前后对比｜后续 3。
- 置信度：中低。

## K042 课堂实时字幕+课程术语表
- 检索：WebSearch `听障学生 课堂实时字幕 系统 高校 术语 热词`。
- 核验：【声称·仅摘要】乐往科技基于华为云实时语音转写的字幕无障碍系统，厂商案例称服务天津理工大学、北京联合大学等高校听障学生，准确率 90% 以上、满意度 86%（[华为云案例](https://www.huaweicloud.com/cases/lewang.html)，未打开原页）。学术：[RTTD-ID](https://arxiv.org/pdf/1909.08172) 多说话人字幕。ASR 平台热词功能【未逐一核实】。
- 国奖：4C 2022054850《“眼之声”》二等（A）。数据：自录、需教师授权，无 E1 数据 ID。
- 逐维：需求 3 用户真实但接触难｜赛道 3.5｜差异 1.5 已有高校部署产品，热词为原生功能｜技术 2 API 为主｜数据 2.5 自录｜交付 4｜验证 4 CER/术语准确率有/无术语表对照｜演示 3.5 依赖网络｜后续 3。
- 置信度：中。

## K046 安卓无标签控件实时标签推断
- 检索：WebSearch `TalkBack icon descriptions unlabeled buttons Gemini image descriptions`；GitHub `repo:chenjshnn/LabelDroid`。
- 核验：【事实·摘要级】TalkBack 13.0 可自动描述未加标签图标（需下载图标检测库），并用 Gemini Nano 提供图像描述（[Android Developers Blog 2024-09](https://android-developers.googleblog.com/2024/09/talkback-uses-gemini-nano-to-increase-low-vision-accessibility.html)；[Google 支持页](https://support.google.com/accessibility/android/answer/12345706)）；博客称用户平均每天遇到约 90 个未加标签图片【声称】。[LabelDroid](https://github.com/chenjshnn/LabelDroid) ★48、GPL-3.0、2023-11 后未推送。补检 WebSearch `读屏软件 未加标签按钮 AI识别 图标 保益 点明 安卓 视障`：学术 [Caption](https://arxiv.org/html/2508.08731v1)（2025，LLM+下一屏上下文生成按钮标签）；iOS 14 VoiceOver 自动识别按钮（TechCrunch 2020，仅摘要）；国产读屏是否有同类功能未检到。
- 赛道注意：R1 记 C05 移动应用创新赛为 Apple 平台，E2 写的“备选 C05”对安卓作品不成立。
- 逐维：需求 3｜赛道 3.5（仅 C01(1)）｜差异 2 TalkBack 原生功能，剩国产机/中文 App 场景｜技术 3.5 无障碍服务+截图推断有难点｜数据 3.5 自建+RICO｜交付 3 安卓开发门槛｜验证 3.5｜演示 4.5 开/关读屏对比极直观｜后续 3.5。
- 置信度：中。

## K053 截图理解的 App 操作分步引导
- 检索：GitHub `elderly smartphone guide screenshot`、`老人 手机 操作 引导 截图`（均 0）；WebSearch `老年人 截图 AI 告诉下一步点哪里 手机操作 指导 应用`。
- 核验：【事实·摘要级】学术原型 AgeMate（GPT-4o，含分步教学模式，[ACL REALM 2025](https://preview.aclanthology.org/display_plenaries/2025.realm-1.23.pdf)）、[Synapse](https://ar5iv.labs.arxiv.org/html/2209.09596)（18 名 60 岁以上老人）、[WePilot](https://chensivan.github.io/papers/CSCW25_WePilot.pdf)；未检到中文“截图→下一步”成品。补检 WebSearch `手机AI助手 屏幕识别 一步步教老人操作 豆包 小艺 看屏幕 指导`：【事实·仅摘要】豆包手机助手技术预览版（2025-12）具系统级权限，识别屏幕 UI 并后台模拟点击——属“代操作”而非“教”，且有读屏隐私争议（[爱范儿实测](https://www.ifanr.com/1646666)）。这是最可能的“这不就是豆包吗”质疑，差异须落在“教而不代、支付拦截、本地处理”。DE24 cc-by-4.0 已核。
- 国奖：4C 2022036910《智引》三等（A）。
- 逐维：需求 3.5 有人群与“子女电话指导”对照｜赛道 3.5｜差异 3 中文成品空白但学术已有｜技术 3 黑盒多模态为主｜数据 3.5｜交付 3.5 模型定位准确率是风险｜验证 3.5｜演示 4｜后续 3。
- 置信度：中。

## K060 扫描件复杂表格结构化重建
- 检索：GitHub `table structure recognition merged cells`、`表格识别 合并单元格`、`repo:PaddlePaddle/PaddleOCR`。
- 核验：【事实】[PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) ★94,723、Apache-2.0；[financial-table-ocr](https://github.com/liuq789/financial-table-ocr)（还原合并单元格、多级表头）、[screen-ocr-table](https://github.com/ZhaoChenYang4510/screen-ocr-table)（MIT）、[mlb0925/paddleocr_table_to_word](https://github.com/mlb0925/paddleocr_table_to_word)（PP-StructureV3 复杂表格教程）。数据：OmniDocBench 卡片无许可（README 仅研究，E1）；CORD 为收据而非表格。
- 逐维：需求 3｜赛道 3.5｜差异 1.5 强基线+多同功能仓｜技术 3 约束后处理｜数据 3｜交付 4｜验证 4 TEDS+校对时间｜演示 3.5｜后续 3。
- 置信度：中高（拥挤度已核）。

## K063 图文手册→作业步骤卡检索
- 检索：GitHub `technical manual RAG images step`、`设备手册 检索 问答 图文`、`multimodal document RAG manual figures`（均 0）；`repo:infiniflow/ragflow`、`repo:HKUDS/RAG-Anything`、`MinerU`。
- 核验：【事实】[RAGFlow](https://github.com/infiniflow/ragflow) ★95,718 Apache-2.0；[RAG-Anything](https://github.com/HKUDS/RAG-Anything) ★25,737 MIT；[MinerU](https://github.com/opendatalab/MinerU) ★85,464（许可字段 NOASSERTION）。
- 逐维：需求 3｜赛道 3.5｜差异 2 通用多模态 RAG 已成熟｜技术 2.5｜数据 2.5 手册许可逐份未核｜交付 4｜验证 3.5 Recall@k+完成时间｜演示 3.5｜后续 3。
- 置信度：中。

## K068 小店票据拍照→结构化账目
- 检索：GitHub `receipt OCR bookkeeping LLM`（2）、`票据 记账 OCR`（6）。
- 核验：【事实】[small-enterprise-accounting-assistant](https://github.com/superalp1985/small-enterprise-accounting-assistant)（★17，描述称 Apache-2.0，GitHub 许可字段 NOASSERTION）、[agent-accounting](https://github.com/bettermen/agent-accounting)（★9）、[Smart-Account-Book](https://github.com/flyflyflyfish/Smart-Account-Book)（鸿蒙拍照记账）、hank209/cw_chuna（MIT）。CORD cc-by-4.0 已核（印尼收据）。
- 国奖：4C 2022004384 三等、2023045490《锦鲤记账》二等（A）。
- 逐维：需求 3.5 店主可接触、录入时间可观察｜赛道 3.5｜差异 1.5 拥挤｜技术 2.5 自洽校验为确定性检查但浅｜数据 3｜交付 4｜验证 3.5｜演示 3.5｜后续 3。
- 置信度：中。

## K076 LLM 生成单元测试+变异测试评分
- 检索：GitHub `LLM unit test generation mutation testing`（6）、`mutation-guided test generation LLM`（3）；WebSearch `Mutation-Guided LLM-based Test Generation at Meta ACH arXiv`。
- 核验：【事实·摘要级】Meta ACH：以未被杀死的相关变异体提示 LLM 生成测试，FSE Companion '25（[arXiv 2501.12862](https://arxiv.org/abs/2501.12862)；[Meta 工程博客](https://engineering.fb.com/2025/02/05/security/revolutionizing-software-testing-llm-powered-bug-catchers-meta-ach/)）。GitHub：[mutation-guided-test-agent](https://github.com/daanyal-23/mutation-guided-test-agent)、[Mutation-Guided-Test-Generation-with-LLM](https://github.com/MS072802180/Mutation-Guided-Test-Generation-with-LLM)（Apache-2.0）、ilovectg/LLM-UTBench。数据 DE11/DE12 MIT（E1 已打开）。
- 逐维：需求 3｜赛道 3.5（C01(1)；C13 自拟是否可报待核）｜差异 1.5 工业+学术直接重合｜技术 3｜数据 4.5｜交付 4｜验证 4.5 变异分数/Defects4J 检出｜演示 3.5 需解释变异分数｜后续 3.5。
- 置信度：中高。

## K081 “声称—代码—数据”一致性审计器
- 检索：GitHub `claims code consistency audit README`（0）、`documentation code inconsistency detection LLM`（0）、`README claims verification repository`（11）、`documentation drift code LLM`（35）。
- 核验：【事实】[Readme-Proof](https://github.com/Rishika2246/Readme-Proof)（★5 MIT，“verifies README claims against real repository evidence”）、[Code-Coroner](https://github.com/2543676455-tech/Code-Coroner)（★2 MIT）、[plumbline](https://github.com/RootX22/plumbline)（★1 MIT）、[Glowfin](https://github.com/glowfin-dev/Glowfin)（★32 MIT，标记过时文档）。
- 逐维：需求 2.5 用户面窄｜赛道 3｜差异 2 同概念新仓已出现｜技术 3.5 数字溯源有难度｜数据 4 金标准现成｜交付 4｜验证 3.5 金标准小｜演示 4 声称表逐条打勾直观｜后续 3。
- 置信度：中。

## K084 Flaky test 检测与归因
- 检索：GitHub `flaky test detection CI logs`（5）、`repo:trunk-io/analytics-cli`。
- 核验：【事实】[flakesweep](https://github.com/soplinger/flakesweep)（离线同提交 flake 判定）、[Reruno](https://github.com/rishu162006s/Reruno)（MIT）、Trunk Flaky Tests（[analytics-cli](https://github.com/trunk-io/analytics-cli) MIT ★9，商用平台）；iDFlakies、od-flaky（E2 已核）。Actions 日志保留期【未核实】。
- 逐维：需求 3｜赛道 3（C13/C11 规则未逐条核）｜差异 2｜技术 3.5｜数据 3 日志可得性未测｜交付 3 金标准风险｜验证 3｜演示 2.5 不直观｜后续 3.5 可回馈上游。
- 置信度：中。

## K091 eBPF 文件 I/O 延迟归因工具
- 检索：GitHub `repo:iovisor/bcc`、`eBPF IO latency VFS block`（0）；读取 bcc README 工具列表（raw.githubusercontent.com）。
- 核验：【事实】[bcc](https://github.com/iovisor/bcc) ★22,790 Apache-2.0；README 列出 biolatency（块设备 I/O 延迟直方图）、biosnoop（含 PID 与延迟）、fileslower（慢同步文件读写）、ext4slower、xfsslower、vfsstat、filetop、biotop、offcputime。
- 赛道：C04 OS 功能挑战赛道 2026 规则 1–3 人不跨校（R1），proj 命题按届变化。补检 GitHub `user:oscomp ebpf`：历届命题仓含 [proj133 基于 eBPF 的“零”损耗内核路径性能分析框架](https://github.com/oscomp/proj133-ebpf-tracing-framework)（2022）、proj20 ebpf-perftool、proj275 eBPF for AI/ML tracking（2025）、proj293 eBPF NFS 故障分析（2024）、Proj384 eBPF 异常检测（2025）——eBPF 观测类命题反复出现，赛道由 3 上调为 3.5（2027 命题未发布）；proj133 也是需对比的往届同类。
- 逐维：需求 3｜赛道 3.5（eBPF 观测命题常设，2027 未发布）｜差异 2.5 单层已被 bcc 覆盖，需证跨层关联｜技术 4｜数据 4.5 无外部依赖｜交付 3 门槛高｜验证 4.5 注入瓶颈定位+开销%｜演示 3.5｜后续 3.5。
- 置信度：中。

## K094 SQL 改写+等价验证+公开量化评测
- 检索：GitHub `LLM SQL rewrite equivalence`（3）、`repo:SJTU-IPADS/SQLSolver`；读取 tuneproof README 开头。
- 核验：【事实】[tuneproof](https://github.com/debabsah/tuneproof)（★1，MIT）README：“The model suggests the rewrite. The tool proves it.”，强调等价证明与实测而非估计——定位与本项几乎相同；[SQLSolver](https://github.com/SJTU-IPADS/SQLSolver) ★75 Apache-2.0（2025-11 推送）。数据 Spider/BIRD 已核。
- 逐维：需求 3｜赛道 3（C13；C01(1) 可报）｜差异 2 A 级先例+同定位仓｜技术 3.5｜数据 3.5 慢查询集需构造｜交付 3.5｜验证 4.5｜演示 4｜后续 3.5。
- 置信度：中。

## K101 可解释诈骗短信/链接检测+新话术时间外推评测
- 检索：HF API 读取 DE35 文件树与 README（README 需登录，未读）。未做产品检索（国家反诈中心 App 功能未核）。
- 核验：【事实】DE35 TeleAntiFraud：apache-2.0、gated=auto、zh、1K–10K；文件含 audio.zip（约 12.7GB）、binary_classification.zip、sft.zip、dataset_manifest.json（HF API 2026-12-20）。是否含时间字段【未核实】→ 时间外推须自建按日期的话术集。DE36 apache-2.0、英文。
- 国奖/拥挤：服创 14 届 A04、17 届 A30 各 20 队；4C 两项三等（E2/R4）。
- 逐维：需求 3.5 规模大、用户易接触｜赛道 3.5（C01(5)/C09）｜差异 2 拥挤，外推可检验但未证｜技术 3｜数据 3 关键样本需自建｜交付 3.5｜验证 3.5｜演示 3.5｜后续 3。
- 置信度：中。

## K104 授权靶场内带代码级范围控制的渗透智能体
- 检索：GitHub `repo:GreyDGL/PentestGPT`、`repo:aliasrobotics/cai`、`pentest agent scope allowlist guardrail`（0）。
- 核验：【事实】[PentestGPT](https://github.com/GreyDGL/PentestGPT) ★16,968 MIT；[CAI](https://github.com/aliasrobotics/cai) ★9,903 许可 NOASSERTION。C21g 规则/人数 R1 未查到；C28 2026：本专科≤4 人。
- 逐维：需求 3｜赛道 3 规则未落地｜差异 2.5 执行层范围控制无现成检索结果｜技术 4｜数据 3.5 靶场来源待核｜交付 3｜验证 4.5 解题率/成本/越界=0｜演示 3.5 现场运行有翻车风险｜后续 3.5。
- 置信度：中。

## K107 开源包投毒/仿冒包检测
- 检索：GitHub `repo:DataDog/guarddog`、`typosquatting pypi detection`（15）、`repo:DataDog/malicious-software-packages-dataset`。
- 核验：【事实】[guarddog](https://github.com/DataDog/guarddog) ★1,288 Apache-2.0；[DepSentry](https://github.com/Swek09/DepSentry) ★21；[muad-dib](https://github.com/DNSZLSK/muad-dib) ★16 AGPL-3.0；[pkgward-oss](https://github.com/boredchilada/pkgward-oss)；数据集 [malicious-software-packages-dataset](https://github.com/DataDog/malicious-software-packages-dataset) ★402 Apache-2.0（2026-12-18 推送）。
- 逐维：需求 3｜赛道 3.5（C09 可单人）｜差异 1.5 工具密集｜技术 3｜数据 4｜交付 4｜验证 4 对照 guarddog｜演示 4 安装拦截直观｜后续 3。
- 置信度：中高。

## K113 自然语言→SQL→图表并校验执行结果
- 检索：GitHub `repo:vanna-ai/vanna`、`text-to-sql result verification chart`（1）。
- 核验：【事实】[vanna](https://github.com/vanna-ai/vanna) ★23,771 MIT；[bankquery-ai](https://github.com/Blackstall/bankquery-ai)（MIT，★0）。DE15/DE16 cc-by-sa-4.0、DE17 nvBench2.0 卡片 license 为空（HF API 2026-12-20）。
- 赛道：C01(6) 2026 主题限定“中国古代建筑成就”，不适用（R1）。
- 逐维：需求 2.5 行政用户是否有库存疑｜赛道 3.5（C01(4)）｜差异 2｜技术 3｜数据 4｜交付 4｜验证 4｜演示 4｜后续 3。
- 置信度：中高。

## K116 电子表格公式错误与“表格异味”体检
- 检索：GitHub `spreadsheet smell formula error detection`（0）、`ExceLint`（80）。
- 核验：【事实】[ExceLint-addin](https://github.com/ExceLint/ExceLint-addin) ★108 Apache-2.0（“finds formula errors”）、[ExceLint](https://github.com/ExceLint/ExceLint) ★74 BSD-2-Clause、ExceLint-core 2026-12 推送。Excel 内置不一致公式检查【未核实】。
- 逐维：需求 3｜赛道 3.5｜差异 1.5 学术专用工具已存在｜技术 3｜数据 3 语料许可待核｜交付 4｜验证 4 注入错误可测｜演示 3.5｜后续 3。
- 置信度：中。

## K118 开放数据集质量体检
- 检索：GitHub `great_expectations in:name`、`ydata-profiling in:name`、`open government data quality assessment`（3）；`repo:` 精确检索 great_expectations/ydata-profiling 返回 422。
- 核验：【事实】Great Expectations 现位于 [fivetran/great_expectations](https://github.com/fivetran/great_expectations)（★11,996，Apache-2.0，2026-12 推送）；ydata-profiling 原仓本轮未检到（fork landonzeng/ydata-profiling-multilingual 描述其来源）；学术 [qualityogd](https://github.com/chokkipaterne/qualityogd)。DE52 本环境不可访问（E1）。
- 逐维：需求 2.5｜赛道 3.5（C01(4)）｜差异 2｜技术 3｜数据 2 入口未核｜交付 3.5｜验证 3｜演示 3｜后续 3。
- 置信度：中低。

## K123 政策条款→可执行规则→资格自测与材料清单
- 检索：GitHub `政策 资格 判定 规则 引擎`（0）、`eligibility rules engine benefits policy as code`（0）、`repo:openfisca/openfisca-core`、`repo:CatalaLang/catala`；WebSearch `政策计算器 政务服务 惠企政策 匹配 免申即享 个人 资格`。
- 核验：【事实·仅摘要】北京昌平“昌慧达”被称全国首款 AI 政策计算器，面向企业匹配千余项政策条款（[北京日报 2025-10-22](https://news.bjd.com.cn/2025/10/22/11365653.shtml)）；上海文件要求条件成熟政策“免申即享”（上海政府 PDF，未打开）；澎湃调研称资格认定类政策依赖企业填报（[澎湃](https://m.thepaper.cn/detail/31514927)）。面向个人的同类工具未检到。【事实】[OpenFisca](https://github.com/openfisca/openfisca-core) ★255 AGPL-3.0；[Catala](https://github.com/CatalaLang/catala) ★2,509 Apache-2.0。
- 国奖：服创 14 届 A11（11 队，A）。
- 补检 WebSearch `个人 政策 智能匹配 自测 是否符合 补贴 申领条件 一网通办 政策计算器 居民`：【事实·仅摘要】上海徐汇“AI 智慧政策体检”面向居民，生成匹配政策、条件、材料、办理地点及匹配/不匹配原因（[网易号](https://www.163.com/dy/article/L3GEC3NN05149R72.html)）；某省就业政策计算器面向个人（[cbgc.scol.com.cn](https://cbgc.scol.com.cn/news/7923487)）。→ 个人端并非空白，差异由 2.5 下调为 2。
- 逐维：需求 3.5 政府端已投入说明需求存在｜赛道 3.5｜差异 2 个人端已有政务工具，剩可审计性与一致率证据｜技术 3.5 规则 DSL+推理为确定性校验器｜数据 3.5 公开政策、无隐私，原文待本地核｜交付 4｜验证 4 虚构案例一致率｜演示 4 与裸 LLM 同题对比｜后续 3。
- 置信度：中。

## K126 租房/实习合同与官方示范文本差异定位
- 检索：GitHub `contract clause comparison template diff`（0）；WebSearch `住房租赁合同示范文本 住房和城乡建设部 市场监管总局 发布`。
- 核验：【事实·仅摘要】北京市住房和城乡建设委员会与市场监管局 2023 年发布住房租赁合同示范文本（BF-2023-1206/1207，[beijing.gov.cn doc](https://www.beijing.gov.cn/ywdt/zwzt/htsfwb/shxfl/fw/201907/P020230316314048294624.doc)）；广州 2023 修订版、福建 2025 版；《住房租赁条例》第二十八条要求国务院住建与市场监管部门制定公布示范文本（[新华网 2025-07-21](https://www.news.cn/politics/20250721/14dc579ee415400f85113885c06963fe/c.html)）。全国版是否已发布未查到。商用合同审查产品【未核实】。
- 逐维：需求 3.5｜赛道 3.5｜差异 2.5｜技术 3｜数据 3 示范文本有官方来源、真实合同须授权｜交付 4｜验证 3.5 样本小｜演示 4 并排高亮｜后续 3。
- 置信度：中。

## K134 病害识别的田间域迁移评估与“不确定就拒识”
- 检索：GitHub `plant disease out-of-distribution rejection uncertainty`、`selective prediction plant disease field`（均 0）、`PlantDoc dataset`（71）。
- 核验：【事实】[PlantDoc-Dataset](https://github.com/pratikkayal/PlantDoc-Dataset) ★477 CC-BY-4.0（CODS-COMAD 2020）；fork 描述 2,585 张、13 种、29 类；[Plant-Disease-Dataset-Shift-Analysis](https://github.com/Kyrie21323/Plant-Disease-Dataset-Shift-Analysis)（★2）做数据集偏移分析。PlantVillage cc-by-sa-3.0（HF API）。补检 WebSearch `plant disease classification out-of-distribution detection reject option field images PlantVillage PlantDoc`：【事实·仅摘要】[arXiv 2605.08618](https://arxiv.org/html/2605.08618)（2026，Plant Pathology 2021 上 6 种 OOD 方法）、[TinyCNN arXiv 2609.20290](https://arxiv.org/pdf/2609.20290)（PlantVillage 训练、PlantDoc 252 张/27 映射类测试）、Frontiers 2025 PlantVillage 未知类拒识。PlantDoc 规模口径冲突（2,598 张/17 病害 vs fork 2,585 张/29 类）。→ 差异由 3 下调为 2.5。
- 逐维：需求 3 农户接触不确定｜赛道 3.5｜差异 2.5 相对国奖新、相对学术不新｜技术 3.5 不确定度+拒识｜数据 4 有公开田间集｜交付 4 CPU 可跑｜验证 4.5 覆盖率-准确率曲线｜演示 4｜后续 3.5 研究路径。
- 置信度：中。

## K140 道路/设施病害检测→去重→定位→工单闭环
- 检索：GitHub `road damage detection deduplication tracking work order`、`road damage video tracking dedup GPS`（均 0）；WebSearch `道路病害 手机视频 巡检 AI 自动识别 去重 工单 养护 系统`。
- 核验：【事实·仅摘要】IEEE 论文（TRID 收录）用物流车众包数据做城市级病害巡检，三阶段匹配去重，上海验证 mAP 79.6%、匹配率 75.66%（[TRID](https://trid.trb.org/View/2672837)）；专利 [CN108898085B](https://patents.google.com/patent/CN108898085B/zh)；RDD2022 cc-by-sa-4.0（HF API）。
- 逐维：需求 3｜赛道 3.5｜差异 2.5 学术去重已有、题目拥挤｜技术 3.5｜数据 4｜交付 3.5 定位精度风险｜验证 4 重复工单率/复核时间｜演示 4 原始检出数 vs 工单数｜后续 3。
- 置信度：中。

## K150 检验报告可读化+就医问题清单（非诊断）
- 检索：GitHub `lab report explanation LLM patient`（3）、`化验单 解读`（9）。
- 核验：【事实】[medical_agent](https://github.com/kyle103/medical_agent)（★23，含化验单解读、声明不提供诊疗）、[report-interpreter](https://github.com/moonligh521/report-interpreter)（Apache-2.0）、MEDOR（MIT）、[tencent-medical-report-interpreter](https://github.com/SeaWork-Labs/tencent-medical-report-interpreter)（调用腾讯 ADP LLMReportInterpretation API，商用 API 存在性据该仓描述，未直接核实）。DE39/DE40 apache-2.0（HF API）。
- 逐维：需求 3.5｜赛道 3.5｜差异 1.5 同类密集｜技术 2.5｜数据 3.5｜交付 3.5 需专业审核｜验证 3.5 忠实度+拒答率｜演示 3.5｜后续 2.5 医疗合规限制。
- 置信度：中。

## K181 保健品/医疗广告违规宣称检测与条款定位
- 检索：GitHub `广告法 违禁词 检测`（7）；WebSearch `广告法 第十八条 保健食品广告不得含有…`。
- 核验：【事实】[mp-content-checker](https://github.com/shinelp100/mp-content-checker)、[sjmtjcgj](https://github.com/lhywantk/sjmtjcgj)、[1688-checker](https://github.com/DYNB666/1688-checker)（140+ 规则）、[lingyi-forbidden-word-detect-optimize](https://github.com/SeaWork-Labs/lingyi-forbidden-word-detect-optimize)（描述为“违规原句位置→违反条款→合规改法”三栏，付费版）。【事实·仅摘要】《广告法》2021 修正文本公开（[gov.cn](https://www.gov.cn/guoqing/2021-10/29/content_5647620.htm)）；第十八条为保健食品广告条款，“表示功效、安全性的断言或者保证”实出自第二十一条（农药兽药等）——E2 中具体条文须逐条核对。
- 逐维：需求 2.5｜赛道 3.5｜差异 1.5 条款映射已有｜技术 2.5｜数据 3.5｜交付 4｜验证 3.5｜演示 3.5｜后续 2.5。
- 置信度：中。

## K160 可追溯排放因子的小企业碳核算器
- 检索：GitHub `carbon accounting emission factors traceable open source`（0）、`碳核算 排放因子`（4）；WebSearch `生态环境部 国家统计局 发布 全国电力平均二氧化碳排放因子 2023年度`。
- 核验：【事实】[heunim/carbon-accounting-workflow](https://github.com/heunim/carbon-accounting-workflow)（排放因子追溯、人工复核）、[zhuatech-ai-carbon-manager](https://github.com/zhuatech-cn/zhuatech-ai-carbon-manager)、[SmartCarbonMgr](https://github.com/LEONcaesar/Intelligent-Dual-Carbon-Management-System)（★10）。【事实·仅摘要】生态环境部《关于发布2022年电力二氧化碳排放因子的公告》（[mee.gov.cn 2024-12-26](https://www.mee.gov.cn/xxgk2018/xxgk/xxgk01/202412/t20241226_1099413.html)）；2023 年全国电力平均因子 0.5306 kgCO2/kWh（[生态环境部答记者问](https://www.mee.gov.cn/ywdt/zbft/202601/t20260105_1139911.shtml)，未打开）；另有 2023 电力碳足迹因子 0.6205 kgCO2e/kWh（口径不同）。
- 逐维：需求 3｜赛道 3.5（C01(4)）｜差异 1.5 同构开源仓｜技术 2.5｜数据 3 官方电力因子存在、其余未核｜交付 4｜验证 3.5 手算一致为确定性但不证明价值｜演示 3.5｜后续 3。
- 置信度：中。

## K170 LLM 应用提示/模型变更回归测试与成本看板
- 检索：GitHub `repo:promptfoo/promptfoo`、`repo:langfuse/langfuse`。
- 核验：【事实】[promptfoo](https://github.com/promptfoo/promptfoo) ★28,650 MIT（“Test your prompts, agents, and RAGs… Compare performance of GPT, C…”）；[langfuse](https://github.com/langfuse/langfuse) ★38,847（许可字段 NOASSERTION），含 evals、提示管理与可观测。
- 结论：【推断·高】与 promptfoo 实质相同 → 建议淘汰或并入。
- 逐维：需求 3｜赛道 3｜差异 1｜技术 2.5｜数据 3.5｜交付 4｜验证 4｜演示 3｜后续 3。
- 置信度：中高。

## K173 LLM 打分器一致性校准工具
- 检索：GitHub `LLM judge calibration bias position length`（8）。
- 核验：【事实】[ritwikjha92/judgecal](https://github.com/ritwikjha92/judgecal)（MIT，kappa、位置/长度偏差）、[Coisini-cyber/judgecal](https://github.com/Coisini-cyber/judgecal)（MIT，评委可靠性卡片）、[llm-judge-audit](https://github.com/chenggma/llm-judge-audit)、[sk029-llm-judge-calibration](https://github.com/Trysac/sk029-llm-judge-calibration)（MIT）——均为 2026 年新仓、功能与本项几乎相同。
- 结论：【推断·中高】建议淘汰或降为 K022 内部模块。
- 逐维：需求 3｜赛道 3｜差异 1｜技术 2.5｜数据 3 带人工分数据待核｜交付 4｜验证 4｜演示 3｜后续 3。
- 置信度：中高。

## K176 智能体 trace 失败归因
- 检索：GitHub `agent failure attribution trace`（34）；HF API `TraceElephant/TraceElephant`。
- 核验：【事实】[TraceElephant](https://github.com/TraceElephant/TraceElephant)（★40，CC-BY-4.0，ACL 2026 多智能体失败归因基准；HF 数据集 cc-by-4.0、1K–10K）；[TraceTrial-Bench](https://github.com/TraceLite-AI/TraceTrial-Bench)（★31 MIT）；[agent-failure-attribution-engine](https://github.com/ranajahanzaib/agent-failure-attribution-engine)（MIT）；[agent-trace-analysis-platform](https://github.com/aaronlyt/agent-trace-analysis-platform)（MIT）。
- 逐维：需求 3｜赛道 3｜差异 1.5 研究拥挤｜技术 3｜数据 4 公开基准可用（比 E2 估计更好）｜交付 4｜验证 4｜演示 3｜后续 3.5。
- 置信度：中。


## 附：情景重打口径（6 项，CSV 已逐条给分）
- 交付_单人（1 人、约 500 元、120 人时）：API/规则类轻量项目在原交付分上 −0.5；含安卓/eBPF/智能体/教师评分等重模块 −1；医疗/法律需专业审核者维持 −0.5～−1。
- 赛道_单人：只适配 C01 的记 1.5（4C 须 2–9 人，C07 须 3–15 人）；C09 信安作品赛（1–4 人）、C04 OS 赛（1–3 人）可单人报，记原分或 3–3.5；C13/C11 组队人数未查到，记 2–2.5。
- 数据_单人：仅当数据本身须由多名评分者生产时下调（K022 教师逐维评分 −0.5）；其余数据入口与人数无关，维持原分（招募视障/听障/老人/店主测试者的负担计入交付_单人）。
- 交付_实验室（5 人、GPU/导师）：普遍 +0.5～+1；数据_实验室：导师可帮拿授权（课程题、田间照、医学审核）时 +0.5～+1，靠外部平台（DE52）只 +0.5；技术_实验室：可做微调/自研模型或内核级工作时 +0.5～+1。

## 附：建议淘汰或并入的候选（核验发现近乎相同的现有方案或数据不可用）
- K170（与 promptfoo 实质相同）、K173（与 judgecal、llm-judge-audit 等 2026 新仓功能几乎相同）：差异 1，建议淘汰；可作为 K022/K176 的内部评估模块。
- K076（Meta ACH 已在工业落地变异分数引导的 LLM 测试生成）、K107（guarddog 等工具密集）、K060（PaddleOCR PP-StructureV3 与多个同功能仓）、K068、K150、K160、K181（同构开源仓多）：差异 1.5，除非第一周找到可测增量，否则降级。
- K081 出现同概念新仓（Readme-Proof 等），K010 出现同构仓（hkust-gradcheck），K123 政务端已有面向个人的“AI 智慧政策体检”，K028 有 XData 先例：差异降至 2，需在答辩中正面回应。
- 数据：K118 依赖的 DE52 在本环境不可访问（须本地网络核），是唯一数据入口“不可访问”的候选；K101 的时间外推所需带时间戳样本 DE35 未证实存在。

## 附：本轮未能核实、可能改变评分的事项
1. 4C 2026 附件 4（15 款国产 AI 工具白名单）未取得：所有依赖 LLM/多模态/ASR API 的 C01 候选赛道分可能下调。
2. C13 CCF 开源大赛组队人数与“自拟工具”是否可报未查到；C11 2025/2026 规则未查到；C21g 规则未查到。
3. 国内商用产品（日历/待办 App 智能识别、教务系统毕业审核、记账 App 拍照、国家反诈中心 App、合同审查 AI、碳核算 SaaS、Excel/WPS 内置公式检查）均未逐一核实，均记“未核实”。
4. 所有 .gov.cn 来源（示范文本、排放因子、政策原文）只见搜索摘要，未打开原文。

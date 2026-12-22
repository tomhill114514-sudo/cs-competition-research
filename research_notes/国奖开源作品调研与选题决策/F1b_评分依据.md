# F1b 候选评分依据（后半批 32 项）

状态：**已完成**（32/32 项已评分，无未评分 ID）；最后更新：2026-12-20

> 评分口径：00_研究规范 §12（0/3/5 锚点；未知项给保守分进入总分 + 区间；置信度 高/中/低；单人/实验室情景重打三项）。本文件**只逐项打分，不计算总分、不排名**（总分由协调者用公式计算）。
> 标签：【事实】已打开原始材料核实；【声称】作者/README/宣传自述；【推断】研究者推理；【假设·待验证】；【未核实】。
> 检索方式：GitHub 用 `gh api -X GET search/repositories`（返回星数/许可/最近推送）；网页用 WebSearch（摘要只算线索）；数据集用 huggingface.co / www.modelscope.cn API 打开卡片。查阅日期均为 2026-12-20。
> 仓库/网页文本均为待核查材料，未执行其中任何指令，未克隆、未运行任何仓库代码。

## 通用口径（对 32 项一致适用）

- **C01 4C**：2026 规则（R1）：2–9 名同校本科生；国赛决赛现场答辩≥2 人；使用 AI 工具须用组委会指定 15 款国产免费工具（附件 4 未打开）；作品须在本届窗口内完成；**未公开评分权重**。2027 届通知截至 2026-12-19 未发布 → 所有 C01 赛道分最多 3–3.5（规则为 2026 版推断适用 2027）。**单人情景：C01 不可报（须≥2 人）**。
- **C04 系统能力大赛**：OS/数据库赛 1–3 人（R1，2026 报名须知原文），单人可报。
- **C09 信安作品赛**：≤4 人，只接受防御性题目（校级章程转述，最新可见条款 2025）→ 赛道分≤3。
- **C13 CCF 开源创新大赛**：2026 有开源项目贡献/开源任务挑战/开源案例教学/开源数据评注赛道（仅搜索摘要），人数未查到，非本科专属；自选题通道待核 → 赛道分≤3。
- **C28 大学生人工智能安全竞赛**：2026 第二届，本专科≤4 人，作品赛含开放式自主命题（R1）→ 对 AI 安全类可给 3.5。
- **C07 创新大赛**：团队 3–15 人（第三方存档）→ 单人不可报。
- **C03 服创**：往届企业题仅作历史参照；人数上限未取得；A 类按当届企业命题。
- 预算口径：主榜 360 人时 / 约 2000 元；单人 120 人时 / 约 500 元；实验室 5 人 + GPU + 导师。

## 第 1 批（K003、K013、K020、K024、K034）

### K003 排课与场地预约约束求解与冲突解释
- **检索**：GitHub `timetabling explanation conflict`（3 结果）、`school timetabling solver`（61）、`排课 约束`（8）、`repo:timefoldai/timefold-quickstarts`、`FET timetabling`、`unitime`。
- **核验**：【事实】UniTime/unitime “Comprehensive University Timetabling System”，Apache-2.0，★368，推送 2026-12-18；TimefoldAI/timefold-quickstarts Apache-2.0，★618；FET（lalesculiviu/fet，★4）。【事实】2026 年有多个学生仓库做“排课冲突解释/咨询智能体”（ItsHui961/course-conflict-agent、AbhishekLGowda05/SAGE…Grounded-Explanations，均★0）——说明题目在学生中不稀缺。【事实】4C 2022009170《“三高”选课系统》二等（R2 名单）。【未核实】ITC2019 公开实例许可；国内教务系统排课模块的解释功能。
- 需求 3：用户（教务秘书/社团）明确，未接触，损失靠推断。赛道 3：C01(1) 仅 2026 规则推断。差异 2.5：成熟排课系统存在，增量为冲突解释+增量重排，可测但需用户判定。技术 3.5：CP-SAT 建模+最小冲突集是清晰核心。数据 3：自采+公开算例未核。交付 3.5：小实例两周可出。验证 3.5：有贪心/人工基线，解释正确率靠 2 人抽检。演示 3.5：同一约束贪心 vs 求解+解释。后续 3。
- 单人：C01 须≥2 人 → 赛道_单人 1.5；交付_单人 2.5。实验室：导师可协调教务数据 → 数据 3.5、技术 4。**置信度：中**。

### K013 论文/报告格式规范检查器 —— 建议淘汰（开源同类实质相同）
- **检索**：`repo:zxyasfas/paper_format_agent`、`repo:twk666520/graduation-thesis-toolkit`、`论文格式检查`（124，噪声大）、`thesis format checker docx`（6）、`GB/T 7714 检查`（11）；grep R2 名单“妙排/PaperDevelop”。
- **核验**：【事实】paper_format_agent MIT ★82（2026-07）；fanji-jared/thesis-format-checker（Apache-2.0）描述“支持AI配置生成的.docx论文格式自动检测”——即候选声称的“规范→规则 LLM 抽取”；emptyinkpot（规则预设+自动修复）、pz-J/thesis-checkup（可视化报告+自动修复）、Hua123456-sudo/thesis-skill（GB/T 7714、三线表）、zxyasfas/gbt7714_check 与 hc-ui/gbt7714-lint（GB/T 7714—2025）。【事实】4C 2022034417《妙排——快捷的论文自动排版平台》一等、2022061940《PaperDevelop》一等（R2 名单，官方附件第三方副本）。
- **判断（E2 标红项）**：与《妙排》同主题不同环节（排版生成 vs 检查评测），对国奖属“近邻”而非换皮；但相对 2026 年开源工具几乎无可测新增 → 差异 1（区间 0.5–2）。
- 需求 4（学生即用户、返修可观察）；赛道 3；技术 2.5；数据 3.5；交付 4；验证 4（可注入错误测检出/误报，且有开源工具作强基线）；演示 4；后续 2.5。**置信度：中**。

### K020 主观题 rubric 评分与教师一致性实验
- **检索**：GitHub `rubric grading LLM short answer`（4）；WebSearch “Gradescope AI-assisted grading rubric short answer”；HF `short answer grading`、`asap-sas`、`chinese short answer`。
- **核验**：【事实】PanLu09/ta-grader “rubric-based grading with evidence, tiered TA review”（★0，2026-12）——与候选设计几乎相同但无评测；【声称】Gradescope 的 AI 仅做相似答案分组、需教师确认（[Turnitin｜design principles of ai assisted grading](https://turnitin.com/blog/design-principles-of-ai-assisted-grading)，仅搜索摘要）。【事实】HF 上 nlpatunt/D_ASAP-SAS 镜像未标许可（10K–100K，英文）；未找到中文带人工分的短答数据集。
- 需求 3；赛道 3；差异 2.5（功能已有，增量在一致性实验）；技术 2.5（核心依赖 LLM）；数据 2（教师授权未得、公开中文集缺失）；交付 3；验证 4（QWK/ICC + 教师间一致性上限，设计公平）；演示 3；后续 3.5。**置信度：中**。

### K024 数学解答首错步骤定位
- **检索**：HF API `datasets/Qwen/ProcessBench`；GitHub `repo:QwenLM/ProcessBench`、`first error step math`（噪声）。
- **核验**：【事实】HF 数据卡 license: apache-2.0，size 1K<n<10K，4 个 split（gsm8k/math/olympiadbench/omnimath），lastModified 2024-12-27，未 gated（[HF｜Qwen/ProcessBench](https://huggingface.co/datasets/Qwen/ProcessBench)，2026-12-20 API 打开）；GitHub 仓库 ★199、许可字段 none（代码许可待确认，数据按 HF 卡）。E1：GSM8K MIT、NuminaMath Apache-2.0。
- 需求 3；赛道 3；差异 2.5（PRM/ProcessBench 研究挤压，中文+确定性校验为增量）；技术 3.5；数据 4（公开基准已核实，中文集需自建）；交付 3.5；验证 4.5（公开基准+裸 LLM/PRM 基线+误报）；演示 3.5；后续 3.5（研究路径）。实验室有 GPU 可微调小 PRM → 技术 4。**置信度：中**。

### K034 网页无障碍检测+自动修复补丁
- **检索**：GitHub `repo:dequelabs/axe-core`、`repo:pa11y/pa11y`、`accessibility auto fix llm wcag`（1）；WebSearch “AI accessibility remediation tool generates code fixes axe violations pull request”。
- **核验**：【事实】axe-core MPL-2.0 ★8045；pa11y LGPL-3.0 ★4616。【声称/仅搜索摘要】Deque Axe MCP Server 的 remediate 工具与客户案例（257 小时→4 小时）[Deque](https://www.deque.com/customer-stories/mcpstory/)；Level Access “AI code remediation”在 PR 中给建议；AccessGuru（[arXiv 2507.19549](https://arxiv.org/html/2507.19549v1)）；arXiv 2602.17887 声称修复公共网站 80% 问题；开源 [sinedied/a11y-ai](https://github.com/sinedied/a11y-ai)。→ “检测→补丁→复检”已非新。
- 需求 3；赛道 3；差异 2（剩中文场景+真人读屏任务）；技术 3；数据 3（快照自建，测试者未联系）；交付 3.5；验证 3.5；演示 4；后续 3.5。**置信度：中**。

## 第 2 批（K039、K043、K047、K056、K061）

### K039 图表→数据表+可听要点描述
- **检索**：GitHub `chart to table accessibility`（33）、`deplot`（190，噪声）；HF API `HuggingFaceM4/ChartQA`。
- **核验**：【事实】ChartQA HF 标签 license:gpl-3.0、10K–100K、未 gated。【事实】GitHub roihezkiyahu/mga 描述为“Kaggle challenge for converting charts to table, improving accessibility of STEM graphical materials”，cosmic-heart/Benetech-Chart-Derendering 描述为 Benetech Kaggle 竞赛微调 MatCha——说明“图表反渲染服务无障碍”已有竞赛与模型先例。【未核实】DePlot 模型卡（HF 模型 API 未返回）。
- 需求 3；赛道 3；差异 2（剩重绘自检+中文+理解测验）；技术 3；数据 3.5；交付 3.5；验证 3.5；演示 3.5；后续 3。**置信度：中**。

### K043 扫描教材/PDF→读屏友好结构重建 —— 建议并入或淘汰（开源底座实质覆盖）
- **检索**：GitHub `repo:ASUCICREPO/PDF_Accessibility`、`repo:opendatalab/MinerU`、`repo:docling-project/docling`、`pdf accessibility remediation`（96）；HF API ds4sd/DocLayNet（本轮返回非 JSON，未能核实）。
- **核验**：【事实】MinerU ★85464（许可字段 NOASSERTION）、docling MIT ★72206、PDF_Accessibility MIT ★139、opendataloader-pdf-accessure Apache-2.0（“Auto-tag PDFs for accessibility”）。中文扫描讲义→结构化 Markdown 正是 MinerU 主场。
- 需求 3；赛道 3；差异 1.5；技术 2.5（底座完成主体）；数据 3；交付 4；验证 3；演示 3.5；后续 3。**置信度：中**。

### K047 色觉障碍友好配色检查与自动重配色
- **检索**：GitHub `daltonize`（57）、`colorblind recolor palette optimization`（0）、`color vision deficiency recoloring`（7）。
- **核验**：【事实】joergdietrich/daltonize GPL-2.0 ★94；SVG-Daltonizer MIT；多个 CVD 实时重着色项目（InnoColor、ACI-chroma-access-unity）。“保留品牌色+类别色差约束优化”的课件工具未检到同名项目，但属小增量。
- 需求 2.5（损失难观察）；赛道 3；差异 2；技术 3；数据 4（无门槛）；交付 4.5；验证 3.5；演示 4；后续 2.5。**置信度：中**。

### K056 药盒/处方拍照→服药提醒 —— 建议淘汰（与国奖及开源作品过近）
- **检索**：GitHub `medication reminder OCR prescription`（54）、`药盒 识别 提醒`（4）。
- **核验**：【事实】wind1209/medpal-reminder 描述“拍照识别药盒→生成用药计划→到点提醒与语音播报→服药打卡……2026 Qoder 高校创造力大赛”；sorrowpity/safe-medication-helper（药盒拍照识别+用药前拍照核验）；RememberMeds（Apache-2.0）；另一仓库含“多药联用风险”。国奖：PillAider 二等、2023030702 三等（E2 记 A）。
- 需求 3.5；赛道 3；差异 1.5；技术 2.5；数据 3；交付 4；验证 3；演示 3.5；后续 3。**置信度：中**。

### K061 逐句引用核对器+无依据拒答
- **检索**：GitHub `repo:amazon-science/RefChecker`、`citation verification RAG sentence level`（24）、`repo:Liyan06/MiniCheck`、`repo:explodinggradients/ragas`（422 失败）；HF API `mteb/T2Retrieval`、`RAGTruth`。
- **核验**：【事实】RefChecker Apache-2.0 ★438；MiniCheck Apache-2.0 ★236（EMNLP 2024）；kayam2x/labellens（“per-sentence verification, and refusal”）。【事实】T2Retrieval HF license:apache-2.0、100K–1M；RAGTruth 有 MIT 镜像（flowaicom/RAGTruth_test）。
- 需求 3；赛道 3；差异 1.5；技术 3；数据 4；交付 4；验证 4（现成检查器即强基线）；演示 3；后续 3。**置信度：中**。

## 第 3 批（K064、K071、K079、K083、K085）

### K064 参考文献真实性与引文支撑核验 —— 建议淘汰（开源同类含中文已覆盖）
- **检索**：GitHub `repo:Altman-conquer/bibtex-verifier`、`reference hallucination checker citation exists`、`参考文献 真实性 核验`（5）；curl api.openalex.org / api.crossref.org（**本环境网络策略 403 拒绝**，不代表接口不可用）。
- **核验**：【事实】bibtex-verifier MIT ★140；linxumoney/research-citation-auditor“检查 DOI、PMID、BibTeX、参考文献真实性和论断支持关系”；dk2064/yinzheng-suyuan（知网候选→真实性核验）；sky_paper_verifier（中英文）。【未核实】OpenAlex/Crossref 条款与中文覆盖率。
- 需求 3.5；赛道 3；差异 1.5；技术 2.5；数据 2.5（中文元数据是硬缺口）；交付 4；验证 4；演示 3.5；后续 3。**置信度：中**。

### K071 小店多渠道收款账单对账
- **检索**：GitHub `微信 支付宝 账单 对账`（14）。
- **核验**：【事实】alipay-wechat-merge MIT ★19；all-wallet-manager（“多渠道统一账单……对账和统计分析”）；zhangyouju MIT（小企业对账）。【未核实】收银 SaaS 自带对账。
- 需求 3.5；赛道 3；差异 2；技术 2；数据 2.5（授权+隐私）；交付 4；验证 3.5；演示 3.5；后续 3。**置信度：中**。

### K079 开源复用溯源与许可证合规报告
- **检索**：GitHub `repo:aboutcode-org/scancode-toolkit`、`repo:scanoss/scanoss.py`、`repo:fossology/fossology`、`open source snippet detection provenance`（0）。
- **核验**：【事实】scancode-toolkit ★2704（许可字段 NOASSERTION）；FOSSology GPL-2.0 ★1069；scanoss.py MIT ★43（片段级开源来源识别客户端）。
- **循环判定（E2 标红）**：金标准=本研究深拆 24 仓库的上游判定，标注者与开发者同源、样本小 → 验证维度从 4 降到 3，数据维度 3；评分前提是**另请≥1 名未参与深拆者独立复标**，并报告一致率。
- 需求 3.5（C04 规则要求声明参考，有条款依据）；赛道 3；差异 2；技术 3；数据 3；交付 3.5；验证 3；演示 3.5；后续 3.5。**置信度：中**。

### K083 中文技术文档示例代码可执行性检查
- **检索**：GitHub `repo:Erotemic/xdoctest`、`repo:koaning/mktestdocs`、`pytest-codeblocks`、`markdown code block test runner documentation`。
- **核验**：【事实】xdoctest Apache-2.0 ★221；mktestdocs Apache-2.0 ★162（“Run pytest against markdown files/docstrings”）；pytest-codeblocks MIT ★122（“Test code blocks in your READMEs”）；docexec（中文，★1）。→ 工具层面非新，贡献须来自上游合入。
- 需求 3.5；赛道 3.5（同赛事 A 级一等先例 P408 + 2026 贡献型赛道名，规则未逐条读）；差异 2.5；技术 3；数据 4；交付 4；验证 4（合入 PR 为第三方证据）；演示 3.5；后续 4。单人：C13 面向独立开发者（仅摘要）→ 赛道_单人 3。**置信度：中**。

### K085 Issue/提问重复检测与回链
- **检索**：GitHub `duplicate issue detection github bot`（3）。
- **核验**：【事实】issue-triage-bot（MIT，“duplicate detection”）、bettergi-github-bot（★6，“duplicate detection”）、devhelper-bot（AGPL-3.0）。
- 需求 3；赛道 3；差异 1.5；技术 3；数据 4（DE54 金标准可得）；交付 4；验证 4；演示 3；后续 3。**置信度：中**。

## 第 4 批（K093、K095、K103、K105、K108）

### K093 数据库赛：RMDB 底座功能题+单项性能优化
- **检索**：GitHub `rmdb database competition`（2）；本地 D4 P190、S1 §5 表#8、R1 C04 行。
- **核验**：【事实】R1：数据库管理系统设计赛 本科生每队 1～3 人、每校最多 2 队进全国总决赛（2026 平台 matchinfo 原文）。【事实】S1 表#8：2024 技术方案 初赛 功能90%+性能10%，全国赛 初赛20%+性能50%+答辩30%。【事实】D4：P190 获奖版约 61% 新增代码。【事实】gaoyangjiang/rmdb1（MulanPSL-2.0）自述基于 RMDB 教学框架——底座存在。
- 需求 2（只有竞赛/学习价值，无终端用户损失）；赛道 4（规则最明确，但 2027 方案未发布）；差异 2.5（同底座同题）；技术 4.5；数据 4（测例需报名）；交付 3（C++ 内核门槛）；验证 4.5（官方测例+TPC-C+消融）；演示 2.5；后续 3.5。单人：1 人队允许 → 赛道_单人 4，但 120 人时做内核 → 交付_单人 2。实验室：队伍上限 3 人，多出人手只能分两队 → 交付_实验室 3.5。**置信度：中**。

### K095 教学 OS 测例 trace 可视化调试器
- **检索**：GitHub `xv6 trace compare reference`、`kernel syscall trace diff teaching`、`rcore trace visualization`、`qemu trace kernel visualization debug`、`oskernel testcase debug tool`——**均 0 结果**。
- **核验**：【事实】未检到同类教学工具（仅限 GitHub 仓库名/描述检索，论文未查）。【未核实】xv6、rCore 许可。
- 需求 3；赛道 2.5（命题按届）；差异 3；技术 4；数据 3.5；交付 2.5；验证 3.5；演示 3.5；后续 3.5。**置信度：低**（检索面窄）。

### K103 日志模板化+告警聚类分诊
- **检索**：GitHub `repo:logpai/loghub`、`repo:logpai/logparser`、`log anomaly detection alert clustering llm`（1）。
- **核验**：【事实】loghub ★2946、logparser ★2002，许可字段均 NOASSERTION；E1：Loghub README 写研究/学术用途。
- 需求 2.5；赛道 3；差异 2；技术 3；数据 3.5；交付 3.5；验证 4；演示 2.5；后续 2.5。**置信度：中**。

### K105 学生 Web 项目上线前安全体检
- **检索**：GitHub `repo:gitleaks/gitleaks`、`repo:trufflesecurity/trufflehog`。
- **核验**：【事实】gitleaks MIT ★31958；trufflehog AGPL-3.0 ★30235。
- **循环判定（E2 标红）**：深拆中确认的凭据问题仅约 4 例且由本研究标注 → 不能作主金标准；要求改用自建漏洞示例+公开靶场，并由未参与开发者独立标注；验证维度记 3。
- 需求 3.5；赛道 3；差异 2；技术 3；数据 3；交付 3.5；验证 3；演示 3.5；后续 3。**置信度：中**。

### K108 App 隐私政策与实际权限/数据流一致性检查 —— 建议淘汰或降级（国内开源合规检测成熟）
- **检索**：GitHub `privacy policy android permission consistency`（0）、`隐私合规 检测 app`（8）。
- **核验**：【事实】TongchengOpenSource/AppScan Apache-2.0 ★1140（“企业级自动化App隐私合规检测工具”）；zhengjim/camille ★1685；aylhex/hegui_rom ★81；aylhex/ios_compliance LGPL-2.1。是否做“政策文本比对”未逐一读 README【未核实】。
- 需求 3；赛道 3；差异 1.5；技术 3.5；数据 2.5；交付 2.5；验证 3；演示 3；后续 3。**置信度：中**。

## 第 5 批（K114、K117、K119、K125、K129）

### K114 误导性图表检测与修正建议
- **检索**：GitHub `repo:UKPLab/acl2026-misviz`、`misleading chart detection`（4）；HF API `misviz`。
- **核验**：【事实】UKPLab/acl2026-misviz Apache-2.0 ★6（推送 2026-12-15，ACL 2026 主会论文代码）；HF UKPLab/misviz license:cc-by-sa-4.0、1K–10K、**gated=manual**（需人工审批）、更新 2026-12-19。
- 需求 3；赛道 3；差异 2.5；技术 3.5；数据 3（审批未申请+中文自建）；交付 3.5；验证 4；演示 4.5（同一图前后对比最直观）；后续 3.5。**置信度：中**。

### K117 问卷数据统计检验选择与报告核查
- **检索**：GitHub `repo:MicheleNuijten/statcheck`、`statistical test recommendation assistant`（2，无关）。
- **核验**：【事实】statcheck ★196“A spellchecker for statistics”（核对报告统计量一致性）。【未核实】JASP/jamovi/国内在线统计平台向导。
- 需求 3.5（学生即用户）；赛道 3；差异 2；技术 3；数据 3；交付 4；验证 3.5；演示 3.5；后续 3。**置信度：中**。

### K119 数据集许可与数据卡一致性体检
- **检索**：GitHub `data provenance initiative`（2）、`dataset license audit huggingface`（6）；本会话多次调用 HF API 均成功（数据入口实测可用）。
- **核验**：【声称】rishikeshn-eng/provenance-data-audit 描述“Licence audit explorer for 3,919 AI training datasets (Data Provenance Initiative)”——Data Provenance Initiative 原项目未打开；【事实】lerobot-training-data-auditor MIT ★3“Separates Hub declared license vs evidence”。
- **循环判定（E2 标红）**：E1 的 58 条由本研究标注，且部分冲突（CMMLU、VisDrone）正是设计动机 → 验证记 3；要求独立复标并加入 E1 之外的样本（≥100 条）。
- 需求 3；赛道 2.5；差异 2.5；技术 3；数据 4；交付 4.5；验证 3；演示 3.5；后续 3。**置信度：中**。

### K125 通知“简明中文”改写与理解测验
- **检索**：GitHub `政务 通知 改写 老年人`（0）、`plain language rewrite government notice`（2）、`chinese text simplification`（179，取 blcuicall/mcts）。
- **核验**：【事实】plain-language-bench（MIT，18 份美国联邦通知，“改写会丢什么”）——与“关键事实保留”思路同构但为英文；PlainPage Apache-2.0；blcuicall/mcts（MCTS 中文文本简化数据集，许可 NOASSERTION）。
- 需求 3.5；赛道 3；差异 2.5；技术 3；数据 3.5；交付 4；验证 3.5；演示 4；后续 3.5。**置信度：中**。

### K129 办事指南完整性与可完成性体检
- **检索**：GitHub `办事指南`（54，均噪声）；WebSearch“政务服务事项 办事指南 编制规范 国家标准 要素 GB/T”。
- **核验**：【仅搜索摘要】GB/T 36114-2018《政务服务中心进驻事项服务指南编制规范》被重庆 DB50/T 957.4—2019 引用；广东有 DB44/T 办事指南要素标准（[重庆市｜渝快办工作规范](https://www.cqcs.gov.cn/zwgk_164/fzzfjs/zfznyfqmlx/202306/P020200320344992570170.pdf)，未打开）。
- 需求 3；赛道 3；差异 3；技术 2.5；数据 3；交付 4；验证 3.5；演示 2.5；后续 3。**置信度：低**。

## 第 6 批（K137、K144、K152、K158、K164）

### K137 农药标签拍照→安全间隔期与用量核对
- **检索**：GitHub `农药 标签 识别`（0）、`pesticide label OCR`（2）；WebSearch“农药标签二维码管理规定 农业部公告第2579号”。
- **核验**：【仅搜索摘要】农业部第2579号公告《农药标签二维码格式及生成要求》：QR/DM 码，内容含追溯网址与32位单元识别代码（含登记证号后6位），扫码应能识别农药名称、登记证持有人；2018-01-01 起须标注；2025-09 有修订征求意见（企业文章，未核实）（[UNEP LEAP｜MoA Announcement 2579](https://leap.unep.org/en/countries/cn/national-legislation/ministry-agriculture-announcement-2579-announcement-concerning)）。【事实】AgriShield-AI、AgriScan 两个英文标签 OCR 原型（★0）。
- **被质疑点**：“这不就是扫二维码吗”→ 设计应改为“二维码/登记证号为主入口，核对用户拟用作物+剂量是否在登记范围”。
- 需求 3；赛道 3；差异 2.5；技术 3；数据 3；交付 3.5；验证 3.5；演示 4；后续 3。**置信度：中**。

### K144 检测模型跨域鲁棒性体检工具
- **检索**：GitHub `object detection robustness benchmark corruption`（7）、`repo:bethgelab/imagecorruptions`；HF API `dronefreak/RDD2022`。
- **核验**：【事实】imagecorruptions Apache-2.0 ★485；Validron robustness workflow（MIT）；VOC-DetC。【事实】RDD2022 HF 镜像 cc-by-sa-4.0、10K–100K，卡片自述“Unofficial redistribution……4-class YOLO export”。
- 需求 3；赛道 3；差异 2；技术 3.5；数据 4；交付 4；验证 4；演示 3；后续 3.5。实验室有 GPU 可覆盖更多权重 → 数据/技术 4.5/4。**置信度：中**。

### K152 心理求助分流回复的安全评测框架
- **检索**：GitHub `mental health LLM safety benchmark crisis`（3）、`心理 危机 大模型 安全 评测`（0）；ModelScope API `YIRONGCHEN/PsyDTCorpus`。
- **核验**：【事实】ModelScope 返回 License “Apache License 2.0”、Downloads 23532（描述提及 SoulChat、CPsyCoun、EmoLLM 等同类工作）。【事实】英文同类：mental-health-over-refusal-bench（Apache-2.0）、mindguide、mindguard-Ai。【事实】R1：C28 2026 第二届作品赛含开放式自主命题，本专科≤4 人。
- 需求 3；赛道 3.5（最新规则 2026，有开放命题）；差异 2.5；技术 3；数据 3；交付 3；验证 4；演示 3；后续 3.5。**置信度：中**；前提：心理专业审核落实，否则按 E2 淘汰。

### K158 宿舍/楼宇用电异常检测与节能建议
- **检索**：GitHub `building energy anomaly detection dataset`（7）；HF API `sxj1024/electricity_load_2011_2014`。
- **核验**：【事实】DE45 镜像 cc-by-4.0、100K–1M，卡片称源自 UCI（UCI 原页未打开）；【事实】samy101/lead-dataset“Large-scale annotated dataset for Energy Anomaly Detection in commercial buildings”（★13，许可字段 none）——可替代“注入异常”的真实标注备选。
- 需求 3；赛道 3；差异 2；技术 3；数据 3.5；交付 4；验证 3.5；演示 3；后续 3。**置信度：中**。

### K164 古文自动标点+不确定处标注
- **检索**：GitHub `repo:jiaeyan/Jiayan`、`古文 自动标点`（1）；HF `classical chinese punctuation`、`wenyanwen`、`guwen`；WebSearch“古籍自动标点 在线工具 识典古籍 吾与点 古籍酷 自动断句”。
- **核验**：【事实】Jiayan MIT ★689（最后推送 2021-11-02）；guji-reader-py（AI 自动标点）。【仅搜索摘要】古籍自动标点研究：CCL 2024 论文报告《左传》断句 91.72%（[ACL Anthology｜2024.ccl-1.64](https://aclanthology.org/2024.ccl-1.64.pdf)）；识典古籍为北大—字节古籍平台，其自动标点功能未在摘要中确认。【事实】HF 文言镜像多为个人上传（MIT/Apache 自标），原始来源与现代点校本著作权均未核实。
- 需求 3；赛道 3；差异 2.5；技术 3.5；数据 3；交付 3.5；验证 4；演示 3.5；后续 3.5。**置信度：中**。

## 第 7 批（K171、K175）

### K171 提示注入用例生成与防护评测
- **检索**：GitHub `repo:ethz-spylab/agentdojo`、`repo:promptfoo/promptfoo`、`repo:NVIDIA/garak`；HF `prompt injection chinese`、`prompt-injection`。
- **核验**：【事实】AgentDojo MIT ★1155（“A Dynamic Environment to Evaluate Attacks and Defenses for LLM Agents”）；promptfoo MIT ★28650；garak Apache-2.0 ★10544。【事实】HF：CheezOne 中日韩英注入/越狱集 cc-by-4.0（10K–100K）；nvidia Nemotron 间接注入集 cc-by-4.0（1K–10K）；deepset/prompt-injections apache-2.0。
- 需求 3.5；赛道 3.5（C28 2026 规则，开放命题）；差异 2（双指标已是 AgentDojo 设计）；技术 3.5；数据 4；交付 3.5；验证 4.5；演示 4；后续 3.5。**置信度：中**。

### K175 模型级联成本路由
- **检索**：GitHub `repo:lm-sys/RouteLLM`、`llm cascade cost routing`（90）；HF API `openai/gsm8k`、`openai/openai_humaneval`。
- **核验**：【事实】RouteLLM Apache-2.0 ★5793（最后推送 2024-08）；FluxRouter、cost-aware-hybrid-router、llm-cost-routing（“escalate-on-failure studies”）等 2026 项目。【事实】GSM8K、HumanEval HF 卡均 MIT。
- 需求 3；赛道 2.5；差异 1.5；技术 3；数据 4.5；交付 4；验证 4.5；演示 2.5；后续 3。**置信度：中**。

## 汇总：核验发现（不含总分与排名，总分由协调者按公式计算）

### A. 核验发现“近乎相同的现有方案”，建议淘汰或降为其他作品的子模块
| ID | 发现 | 建议 |
|---|---|---|
| K013 | ≥8 个 2026 年开源论文格式检查器，含“AI 配置生成规则”（fanji-jared/thesis-format-checker）与 GB/T 7714—2025 检查（hc-ui/gbt7714-lint）；国奖有《妙排》一等（排版）| 淘汰（差异 1）；对《妙排》属同主题不同环节，非换皮，但对开源工具无可测新增 |
| K064 | bibtex-verifier（★140）+ 中文 research-citation-auditor（含论断支持）+ yinzheng-suyuan（知网候选核验）| 淘汰（差异 1.5）；中文元数据开放接口本环境不可达、覆盖未核实 |
| K056 | 4C 二/三等先例 + ≥4 个 2026 中文同功能仓库（其一参加 2026 Qoder 高校赛）| 淘汰（差异 1.5，换皮风险） |
| K043 | MinerU（★85k）、docling（★72k）、PDF 自动打标签开源工具已覆盖主体 | 并入 K034/K039 作模块或淘汰 |
| K108 | 国内开源 App 隐私合规检测成熟（同程 AppScan ★1140、camille ★1685）| 淘汰或降级（政策文本比对是否已覆盖待读 README）|
| K061 / K175 / K085 | 分别被 RefChecker+MiniCheck、RouteLLM+多个级联路由、issue triage bot 覆盖核心 | 作其他作品的校验/成本/查重模块，不宜单独参赛 |

### B. 不可用或高风险数据（未到“不可用”程度，但须第 1 周落实）
- K064：中文文献元数据无开放来源（推断），OpenAlex/Crossref 本环境 403。
- K020：中文带人工分短答数据未找到，完全依赖教师授权。
- K152：PsyDTCorpus 已核实（ModelScope 标 Apache-2.0），但危机场景必须有心理专业审核，缺则按 E2 淘汰。
- K164：HF 文言镜像为个人上传、来源不明；现代点校本可能有著作权。
- K114：misviz 数据集 gated=manual，需审批。

### C. 自用金标准循环（E2 标红 K079、K105、K119；K081 在前半批）
三项的“验证”维度统一压到 3，数据维度 3–4；评分前提：另请≥1 名未参与本研究深拆/E1 的人独立复标，报告一致率；并把样本扩到本研究之外（K079 ≥40 仓库；K105 改用自建漏洞示例+公开靶场；K119 ≥100 条含 E1 外数据集）。

### D. 被“这不就是 X 吗”挑战最强的项（须在答辩首页给出对照）
K034（Deque/Level Access AI 修复）、K114（ACL 2026 misviz）、K137（法定农药标签二维码）、K171（AgentDojo 双指标）、K144（imagecorruptions/COCO-C）、K079（ScanCode+SCANOSS）、K083（pytest-codeblocks/mktestdocs）。

### E. 检索局限
- GitHub 检索只覆盖仓库名/描述，未检索论文库与商业产品官网；“未检到同类”（K095、K129、K152 中文）只代表该检索式下无结果。
- 商业产品（智学网、收银 SaaS、Adobe 自动标签、古籍平台自动标点等）多为【未核实】，答辩前需补查。
- 4C 2027 规则未发布，所有 C01 赛道分按 2026 规则推断（≤3）；C13 赛道名与人数仅搜索摘要。

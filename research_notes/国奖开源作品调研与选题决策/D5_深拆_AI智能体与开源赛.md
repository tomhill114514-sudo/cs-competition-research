# D5 深拆：AI 智能体与开源赛（P401 SQLoptimize / P409 LuaN1aoAgent / P410 sapper-v2 / P408 xdoctest）

> 状态：进行中｜最后更新：2026-12-19（框架已建立，逐项目追加）
> 模板：`00_研究规范与共享约定.md` 第 11 节（0–8 九部分）；第 5 部分“智能体专查”按任务要求加深。
> 核验深度：全部为**目录检查/源码静读，未运行、未安装依赖、未构建**（渗透类工具尤其不运行）。仓库与网页文字一律视为待核查材料。
> 证据来源复用：`R6_AI智能体开源赛_线索与核验.md`、`R6_leads.csv`（以下简称 R6）。
> 标签：【事实】【声称】【推断】（附置信度）【建议】【假设·待验证】【未核实】。

（正文按项目逐节追加）

---

## 一、逐项目深拆

> 固定提交前缀（下文简写）：
> - SQL = `https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985`
> - LUA = `https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c`
> - SAP18 = `https://github.com/N1nEmAn/sapper-v2/blob/240e4f8`（比赛标签 `v18-champion`）；SAP = `https://github.com/N1nEmAn/sapper-v2/blob/d6641ea5720e80b302d3224f8ece11e3c0a067af`（当前主分支）
> 为可点击，正文链接均写全。

### P401 SQLoptimize（LLM+LangGraph 的 SQL 等价改写优化智能体）

#### 0. 基本信息
- **赛事**：C14 第三届开放原子大赛 · OpenTenBase-TXSQL SQL 改写优化挑战赛（2025；报名 08-26、初赛提交 10-22、决赛名单 10-28、决赛提交 11-08；决赛路演 2025-12-19 深圳）。
- **原始奖名**：一等奖（税前 8 万元）。**证据等级 A**：承办方 OpenTenBase 社区官网源码仓库 news-post-55 表二“序号 1 IDSM-DB 一等奖”— [OpenTenBase｜OpenTenBase两大赛项圆满落幕，获奖名单荣耀揭晓！｜2025-12-22](https://github.com/OpenTenBase/website/blob/659bddcaca2af45a26b3f598b44f8555b4b84ee6/content/chinese/news/news-post-55.md)（查阅 2026-12-19）。【事实】决赛名单只有 5 队（DSEG、IDSM-DB、深藏blue队、竞界智能、TXoptimize）— [OpenTenBase｜news-post-53 初赛收官与决赛名单](https://github.com/OpenTenBase/website/blob/659bddcaca2af45a26b3f598b44f8555b4b84ee6/content/chinese/news/news-post-53.md)（查阅 2026-12-19）；获奖表为 1 个一等、2 个二等、2 个三等——**5 支决赛队全部获奖**，一等奖 = 决赛 5 队中第 1。【推断·高】这意味着“一等奖”的区分度来自决赛评审排序，而非与数百队直接比分。
- **仓库**：[xjdysq/SQLoptimize](https://github.com/xjdysq/SQLoptimize)，匹配**较强**（官方唯一队名 IDSM-DB + 赛项名 + “一等奖”与 README 三项吻合，开发时间与赛程吻合；疑点：学校“华中科技大学”仅 README 自述，官方 AtomGit 提交仓库打不开（gitcode/atomgit 返回 418））。
- **许可**：Apache-2.0，**赛后**于 2026-05-27（a70c086）补加。
- **版本**：当前 `dff661a`（2026-05-29）。决赛提交截止日附近版本 `564d0d7`（2025-11-08）；最后功能提交 `21b15a8`（2025-11-19）。【事实】核心编排文件 `graph.py` 最后修改于 `8310ebe`（2025-10-23，“新增重试机制”），`equiv.py` 最后修改于 2025-10-21，因此下文引用的 `graph.py`/`equiv.py` 与决赛提交版一致；`llm_nodes.py` 在 11-08 之后仍有提示词修改（至 2025-11-14），2026-05 的赛后提交只改 repository 层为异步、补 README/LICENSE（`git log` 本地核对）。
- **核验深度**：源码静读，**未运行**（未装 Java/Z3/MySQL，未调用 LLM）。

#### 1. 用户与问题
- **用户**：DBA/后端开发者，面对 TXSQL（腾讯 MySQL 分支）上的慢 SQL（多表关联、嵌套子查询、CTE）。
- **过去怎么做**：人工读 EXPLAIN、凭经验改写（子查询展开、谓词下推、连接顺序），或优化器内置规则（赛题称“传统改写”路线）。
- **最难/最贵的一步**：**证明改写前后语义等价**。赛题原文要求“自动转化为等价的高效查询，同时 100% 保证语义不变”，并要求“以 TPC-DS 等主流 benchmark 的复杂查询为示例，用数据量化覆盖场景与加速比例”— [OpenTenBase｜攻坚 SQL 性能瓶颈！OpenTenBase-TXSQL SQL 改写挑战赛启动｜2025-08-29](https://github.com/OpenTenBase/website/blob/659bddcaca2af45a26b3f598b44f8555b4b84ee6/content/chinese/news/news-post-40.md)（查阅 2026-12-19）【事实】。
- **契合度**：赛题明确允许两条路线：“针对某类具体场景做精准突破（如特定子查询的改写规则）”或“结合大模型等 AI 手段做智能升级”【事实，同上】。本作品走第二条，并用形式化等价证明器补 LLM 的正确性短板，正中“100% 保证语义不变”这一痛点。
- **一句话**：让大模型给慢 SQL 想两种改法，再用数学证明器检查改完结果是否不变，最后用数据库的成本估算挑出更省的那个。

#### 2. 端到端链路
用户在 Web 前端（Next.js）配置模型连接、数据库连接、Schema → 输入 SQL → FastAPI SSE 流式调用 LangGraph 图：`input → get_plan(EXPLAIN FORMAT=JSON) → get_stats(表统计；表名由 LLM+EXPLAIN 解析) → generate_plans(LLM 生成 2 个方案) → check_equivalence(SQLSolver/Z3；失败则 LLM 判) →[不等价: fix_equivalence 回环，每方案≤max_iterations 次] → get_costs(EXPLAIN query_cost 前后对比) →[EXPLAIN 报错: fix_sql] → next_plan → report(LLM 写 Markdown 报告)`。
- **可被采用的结果**：优化后 SQL 文本、等价性结论、EXPLAIN 成本前后值、Markdown 报告；前端另有“运行 SQL”对话框（仅 SELECT/WITH，带分页与耗时显示），用户可手动跑原/新 SQL 比较。
- **停在展示层的**：不会自动替换生产 SQL，不会自动建索引（虽然提示词允许“基于索引优化”的方案，但图中无执行 DDL 的节点）；“加速比例”依赖 EXPLAIN 估算成本，而不是真实执行时间（见第 4 部分）。

#### 3. 源码证据（固定提交 dff661a）
1. **入口/编排**：`build_sqlopt_graph()` 定义全部节点与条件边，`fix_equivalence → check_equivalence` 回环、`fix_sql → get_costs` 回环 — [graph.py#L247-L313](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L247-L313)；流式入口 `execute_pipeline_stream()` 过滤 `get_stats`/`check_equivalence` 节点的 token 流 — [pipelines.py#L89-L113](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/pipelines.py#L89-L113)。团队自研（LangGraph 为第三方框架）。
2. **状态**：`SQLState` 继承 `MessagesState`，记录 `optimization_plans`（每方案含 `equivalence`、`cost`、`eq_fix_attempts`）、`iteration_count/max_iterations`、`explain_error/need_fix_sql`、`equivalence_reason/need_fix_equivalence` — [sqlstate.py#L31-L74](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/state/sqlstate.py#L31-L74)。
3. **LLM 生成节点**：`generate_optimization_plans()` 固定要求“两种不同思路的方案”，以 `query_block.cost_info.query_cost` 为首要目标，并**要求 Calcite/ANSI 可解析**（禁 LIMIT、反引号、Hint）——这是为下游证明器能解析而反向约束生成器；用正则从 Markdown 抽取方案 — [llm_nodes.py#L128-L240](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/agent/llm_nodes.py#L128-L240)。
4. **确定性校验器**：`verify_sql_equivalence()` 以 `subprocess.run([java, -jar, sqlsolver-v1.1.0.jar, -sql1, -sql2, -schema], timeout=60)` 调用，解析 stdout 中“SQL等价性验证结果: EQ/NEQ” — [sql_equality/test.py#L6-L104](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/sql_equality/test.py#L6-L104)；包装层 `run_equivalence_checker()` 在未给 schema 时从 MySQL `information_schema` 拼 DDL，失败再退到内置 TPC-H 表名且**所有列一律 `VARCHAR(255)`** — [equiv.py#L6-L167](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/tools/equiv.py#L6-L167)（TPC-H 后备在 #L123-L142）。【事实】jar 的 `MANIFEST.MF` 为 `Main-Class: sqlsolver.api.Entry`，内含 `sqlsolver/`、`wtune/` 包（`unzip -l` 静态查看），即第三方 **SQLSolver**（[SJTU-IPADS/SQLSolver](https://github.com/SJTU-IPADS/SQLSolver)，Apache-2.0，“An automated prover that verifies the equivalence of SQL queries”，GitHub 搜索 API 元数据，查阅 2026-12-19）；仓库直接提交了 jar 与 `libz3.so`（二进制，第三方）。
5. **校验失败的降级路径**：`equivalence_check_node()` 当证明器返回 `success=False`（无法解析、超时、Java 缺失、输出无法解析）时，**改由 `llm_equivalence_check()` 让 LLM 判等价** — [graph.py#L42-L92](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L42-L92)、[llm_nodes.py#L9-L50](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/agent/llm_nodes.py#L9-L50)。最终报告只写“等价性: 通过/未通过”，**不区分是证明器通过还是 LLM 认为通过** — [llm_nodes.py#L52-L125](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/agent/llm_nodes.py#L52-L125)（#L75-L77）。
6. **重试上限**：`route_after_equivalence()` 按每方案 `eq_fix_attempts < max_iterations`（默认 2）决定修复/换方案/出报告 — [graph.py#L94-L116](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L94-L116)；`fix_sql_with_equivalence_reason()` 把证明器/LLM 给出的不等价原因回喂 LLM — [llm_nodes.py#L324-L399](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/agent/llm_nodes.py#L324-L399)。
7. **成本评估**：`get_costs_node()` 对原/新 SQL 各跑 `EXPLAIN` 取 `query_cost`，取不到则记 `explain_error` 并置 `need_fix_sql` — [graph.py#L119-L183](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L119-L183)；`fix_sql_with_explain_error()` — [llm_nodes.py#L251-L321](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/agent/llm_nodes.py#L251-L321)。
8. **统计采集里的 LLM 用法**：`fetch_db_stats()` 内 `ask_llm_for_tables()` 让 LLM（temperature=0）从 SQL+EXPLAIN 中抽表名，并以 TPC-H/TPC-DS 表名**白名单**过滤 — [db_tools.py#L129-L221](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/tools/db_tools.py#L129-L221)。
9. **测试**：`backend/tests/` 只有 `test_mysql_utils.py`（MySQL 工具类单测）；**无等价性、无改写效果、无 TPC-DS 基准脚本或结果**；`test_sql.sql` 仅 1 条 TPC-H Q22 样例；`rules.json`（改写规则描述）在 Python 代码中**未被引用**（`grep` 核对）。

#### 4. 技术贡献证实
| 方案 | 做法 | 等价性保证 | 本仓库证据 |
|---|---|---|---|
| 朴素 | 人工按经验改写 + EXPLAIN 对比 | 人工判断 | — |
| 成熟开源/学术 | 优化器规则改写（Calcite 规则、MySQL 优化器）；学术上 LLM-R²、LLM 改写 + SQLSolver/QED 类证明器验证【推断，非本仓库材料】 | 规则保证正确 / 证明器 | SQLSolver 本身来自 SJTU-IPADS（第三方） |
| 团队 | LangGraph 编排：统计→LLM 两方案→证明器→回喂原因修复→EXPLAIN 成本→报告 | 证明器优先，失败退 LLM | 见第 3 部分 |

- **团队真正的增量**【推断·中】：(1) 把第三方证明器接成图中的“闸门”并把 NEQ 原因回喂给 LLM 修复；(2) 反向约束生成格式（Calcite 可解析）以提高证明器可判定率；(3) 完整产品化（多用户、模型/库/Schema 管理、SSE 流式、Docker）。证明器、Z3、LangGraph 均为第三方。
- **测量**：**仓库内未见任何测量**——没有 TPC-DS/TPC-H 批量结果、没有加速比、没有证明器覆盖率（多少比例的改写能被 SQLSolver 判定）、没有 LLM 调用次数/费用/时延统计。赛题要求的“量化覆盖场景与加速比例”应已在初赛/决赛材料中提交，但**未公开**。【事实·缺失】
- **度量口径风险**【推断·高】：优化目标与报告用的是 EXPLAIN 的**估算** `query_cost`（[graph.py#L119-L183](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L119-L183)），而赛题示例是“执行时间缩短 50%”；估算成本下降不必然等于实测加速。
- **可补做实验**【建议】：① TPC-H 22 条 + TPC-DS 99 条，各跑 N=3 次：记录“证明器可判定率 / EQ 率 / LLM 兜底率 / 改写后 EXPLAIN 成本降幅 / 实测执行时间中位数加速比 / 单条 LLM 调用数与 token”；② 消融：去掉证明器（只用 LLM 判）→ 用小数据实例差分执行抽查假阳性；去掉回喂修复（max_iterations=0）→ 看 EQ 率下降多少；只生成 1 个方案 vs 2 个；③ 与“纯规则”基线（Calcite HepPlanner 规则集或 MySQL 优化器自身）比较。

#### 5. 智能体专查
- **工具与调用方式**：工具不是 LLM function-calling 自主选择，而是**图节点固定调用**：MySQL `EXPLAIN FORMAT=JSON` / `information_schema` 统计（`MySQLUtils`）、SQLSolver（Java 子进程，60s 超时）、LLM（OpenAI 兼容客户端，支持 DeepSeek/阿里云等渠道与 thinking 开关，见 `backend/src/llm/`）。LLM 只负责“生成方案、修复 SQL、抽表名、兜底判等价、写报告”五类文本任务。【事实】
- **状态/记忆**：单次请求内的 `SQLState`（LangGraph 状态）；无跨会话记忆、无检索；方案级记录尝试次数。【事实】
- **任务分解**：**固定流水线**（人工写死的状态机），不是 LLM 规划。【事实】
- **权限与人工确认**：无“人工确认”节点；改写结果只展示不落库。运行 SQL 接口用字符串前缀检查只允许 `SELECT`/`WITH`（[sql_utils.py#L5-L45](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/api/utils/sql_utils.py#L5-L45)），并包一层分页子查询；有 JWT 鉴权。【推断·中】前缀检查不等于只读权限，生产使用应配只读数据库账号。
- **失败恢复**：① NEQ → 回喂原因修复，每方案 ≤ `max_iterations`（默认 2）次，超限换下一方案或出报告；② 证明器异常 → **LLM 兜底判等价**；③ EXPLAIN 失败 → `fix_sql` 修复，**没有计数上限**（`fix_sql → get_costs → should_process_next_plan → fix_sql` 可循环，[graph.py#L207-L217](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L207-L217)、[#L307](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/graph.py#L307)），只能靠 LangGraph 自身递归上限终止【推断·中：源码未设 `recursion_limit`，依赖框架默认值】；④ `fix_equivalence` 抛异常时不累加 `eq_fix_attempts`，同样可能空转到框架上限【推断·中】。
- **一个正确性漏洞**【推断·高，源码静读】：`fix_sql` 修复后的 SQL 直接回到 `get_costs`，**不再回到 `check_equivalence`**；`get_costs_node` 只看 `state["equivalence"]`（仍是修复前的 True）。因此“为通过 EXPLAIN 而被 LLM 改过”的 SQL 会带着“等价性: 通过”进入报告，确定性校验在这条路径上被绕过。修复成本很低：把边改为 `fix_sql → check_equivalence`。
- **准确率/时延/成本**：**均未见测量**。按图结构推算单条 SQL 的 LLM 调用数【推断·中】：最少 3 次（抽表名、生成方案、报告），NEQ 每方案最多再 +2 次修复，证明器失败时每次校验 +1 次 LLM 判等价，EXPLAIN 失败再 +k 次——典型 3–11 次调用；证明器每次 ≤60s。按 DeepSeek 类价格单条估计在几分钱级【假设·待验证，未计 token】。
- **与简单方案比较**：
  - *规则流水线*（Calcite/优化器规则）：正确性有保证、零 API 成本、可批量；但覆盖面限于已有规则。本作品没有给出“LLM 改写发现了规则覆盖不到的改写”的例子或统计——**收益证据缺失**。
  - *单次 LLM 调用*（直接让模型改写）：无法保证等价，这正是赛题“100% 语义不变”所禁止的；本作品的增量在于证明器闸门 + 回喂修复，而这部分**不是“智能体”带来的，是“LLM + 确定性校验器”带来的**。
  - *单智能体 vs 多智能体*：本作品本身就是**单流程（非多智能体）**，没有角色分工；说它是“智能体”主要指 LangGraph 状态机 + 工具节点 + 回环。
  - **去掉 LLM 会损失什么**：失去“针对具体 SQL 生成新改写”的能力，只剩 EXPLAIN 展示与证明器；**去掉证明器会损失什么**：失去唯一的正确性保证（只剩 LLM 自评）。后者损失更大。
  - **结论**：找不到“智能体结构优于规则/单次调用”的公开测量；可证实的价值点是“LLM 生成 + 形式化校验 + 有界重试”的工程组合。

#### 6. 演示与答辩
- **视频中确实看到的**：未找到公开演示视频（未观看）。
- **README 宣称的**：“LLM + Z3/SQLSolver 双重校验，确保改写正确性”“支持多表关联、嵌套子查询、CTE 等复杂场景”【声称】；README 架构图写“Z3 / SQLSolver / LLM 三重校验”【声称】——源码实际是“证明器优先、失败才用 LLM”，并非三重都跑。
- **源码可支持的**：SSE 流式展示每个节点的 LLM 输出（方案、修复原因、报告），前端显示 thinking 链与 SQL 运行耗时（提交 e2601fa、9c02ddd）。
- **开场让评委看懂**：TPC-H Q22 这类相关子查询（`test_sql.sql`）→ 展示 EXPLAIN 成本 → 两种改写 → 证明器 EQ → 成本下降。
- **最显差异的一步**：证明器给出 NEQ 后自动回喂修复再证明通过（“AI 改写 + 数学证明”）。
- **断网/脏数据/错误输入**：LLM 断网 → 生成节点异常被吞（`optimization_plans` 为空）→ 直接到报告节点再失败，前端收到错误消息；证明器不支持的语法 → 静默降级到 LLM 判等价（见上）；非 TPC 表名在 LLM 抽表名时被白名单过滤，但 EXPLAIN JSON 解析与正则抽取仍可补充（[db_tools.py#L222-L316](https://github.com/xjdysq/SQLoptimize/blob/dff661a542e0d3b6b1ba728f5f764fe7b7f3c985/backend/src/graph/tools/db_tools.py#L222-L316)）【推断·中】。

#### 7. 评分条款对照表
| 当届评分条款（来源） | 可观察的作品证据 | 可能的得分理由【推断】 | 其他解释或反证 | 我能迁移的做法 |
|---|---|---|---|---|
| 等价改写且“100% 保证语义不变”（官方赛题 news-post-40） | SQLSolver 闸门 + NEQ 回喂修复 | 对“正确性”给出可检查机制，评委（数据库学者）易认可 | 证明器失败时退 LLM；fix_sql 路径绕过校验 | 任何“LLM 产出”后接确定性校验器，并在报告中标注“由谁验证” |
| 以 TPC-DS 等 benchmark 量化覆盖场景与加速比（官方赛题） | 仓库无结果；仅 EXPLAIN 成本对比 | 量化材料应在提交文档中（未公开） | 若只报估算成本，可能被追问实测 | 准备“覆盖率×加速比”二维表 + 实测时间 |
| 技术创新性、实用性、落地价值（结果公告 news-post-55 “评审团从…多个维度”） | 完整 Web 产品、多模型渠道、Docker 部署 | 产品完成度高，便于现场演示 | 评审细则与分值未公开 | 演示用真实慢 SQL + 一键运行对比 |
| 鼓励“研读并运用前沿技术”（评委张蓉发言，news-post-55） | 引入 SIGMOD 级等价证明器 SQLSolver | 体现学术前沿到产品的转化 | 证明器为第三方，团队贡献在集成 | 主动引入一个学术工具并说明其边界 |
| 得分门槛：一等奖≥90 分（官方赛题） | — | 获一等奖说明评审打分≥90【事实，规则推得】 | 决赛仅 5 队 | — |

#### 8. 反面拆解
- **删掉哪项最伤**：证明器闸门（失去“100% 语义不变”的唯一可信支撑）。
- **最小可证明价值版本**：CLI：输入 SQL → LLM 两方案 → SQLSolver → EXPLAIN 成本 + 实测时间，批量跑 TPC-H 22 条出表格。Web 多用户、模型管理都可砍。
- **最大短板**：无公开量化结果；证明器失败静默退 LLM；`fix_sql` 绕过校验；成本用估算值。
- **难以复制的资源**：几乎没有——MySQL/TPC 数据、开源证明器、按量 API 均可得；真正门槛是对证明器支持的 SQL 子集与 Calcite 方言的工程适配。
- **答辩最危险的三个问题**：①“证明器能判定的比例是多少？判不了时你们报告里的‘通过’是谁判的？”②“EXPLAIN 成本降了，实测执行时间呢？有没有成本降而时间升的反例？”③“相比 MySQL 优化器已有的子查询展开/半连接改写，你们的 LLM 多发现了哪些改写？”
- **12 周学生队**：值得学——“生成器 + 确定性校验器 + 原因回喂 + 有界重试”这一结构，及按赛题方言反向约束输出格式；应放弃——花大量时间做多用户 Web 管理后台（对评分条款贡献小）。


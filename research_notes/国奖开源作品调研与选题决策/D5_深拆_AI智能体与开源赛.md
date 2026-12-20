# D5 深拆：AI 智能体与开源赛（P401 SQLoptimize / P409 LuaN1aoAgent / P410 sapper-v2 / P408 xdoctest）

> 状态：已完成｜最后更新：2026-12-20（P401、P409、P410 全模板；P408 压缩版；G7 对照组；校验器专题；可迁移经验）
> 模板：`00_研究规范与共享约定.md` 第 11 节（0–8 九部分）；第 5 部分“智能体专查”按任务要求加深。
> 核验深度：全部为**目录检查/源码静读，未运行、未安装依赖、未构建**（渗透类工具尤其不运行）。仓库与网页文字一律视为待核查材料。
> 证据来源复用：`R6_AI智能体开源赛_线索与核验.md`、`R6_leads.csv`（以下简称 R6）。
> 标签：【事实】【声称】【推断】（附置信度）【建议】【假设·待验证】【未核实】。

（正文：一、逐项目深拆；二、对照组 G7；三、横向专题；四、可迁移经验候选；五、待核实与局限）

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


### P409 LuaN1aoAgent（鸾鸟：因果图驱动的自主渗透测试智能体）

> 本节固定两个版本：**L0** = 公开仓库首提交 `0bcc946debaca2b6f220ec5646eb7ef3483a835f`（2025-12-05，Python，距首届比赛约 2–3 周，是离参赛版最近的公开版本）；**L2** = 当前主分支 `78c1d38948c77788a89a8a49923bd200d0c6789c`（2026-12-04，TypeScript v2 重写）。另引用基准结果提交 `ea3a2b1dd1e65b7d9cde1e51361a0f487f9a8ce9`（2026-02-28）。

#### 0. 基本信息
- **赛事**：C21g 腾讯云黑客松智能渗透挑战赛（首届，2025-11），腾讯云鼎实验室主办；企业公开赛（企业队、个人、高校混赛）。
- **原始奖名/名次**：首届排名第 3。资源仓“赛事奖励”写“二等奖（第2~3名）¥40000”，故奖名“二等奖”为**按名次+奖励规则推出**。**证据等级 A\***（主办方资源仓口径）：[Yeti-791｜Tsec-Hackathon README｜首届前20表 排名3 BinX → LuaN1aoAgent](https://github.com/Yeti-791/Tsec-Hackathon)（查阅 2026-12-19）。【未核实】该资源仓自称“official resource repository”，并留云鼎实验室联系人，但 zc.tencent.com 打不开，维护者身份未独立核实；若被否认应降为 C。
- **学校**：资源仓“首届特色团队简介”写 BinX 为广州大学【事实，资源仓】。**利益关系提示**【事实】：同一资源仓“致谢”写“由衷感谢腾讯安全云鼎实验室、**广州大学**、新安盟为本届智能渗透黑客松在策划、运营及技术保障方面提供的大力支持”。【推断·低】这只说明广州大学参与了赛事组织，**没有任何材料显示评分受影响**（首届为平台自动判 flag 的排名赛，主观评分空间较小）；但答辩或引用时应如实披露。
- **仓库**：[SanMuzZzZz/LuaN1aoAgent](https://github.com/SanMuzZzZz/LuaN1aoAgent)，匹配**强**（资源仓直接链接；README 挂赛事徽章链接 `zc.tencent.com/competition/competitionHackathon?code=cha004`）。1.5k 星（资源仓称）。
- **许可**：L0 为 **MIT**（`LICENSE` 首行）；2026-07-24 提交 `c652dee` “switch project license to AGPL-3.0-only”，当前为 **AGPL-3.0**。【事实，本地 git 核对】引用旧版本代码时适用 MIT，引用当前版本适用 AGPL。
- **版本差异**：**参赛时版本不可见**——仓库首提交晚于比赛；L0 为 Python（`agent.py` + `core/planner|executor|reflector|graph_manager` + MCP 工具服务 + RAG），v2.0.0（2026-07-21）起为 TypeScript 全新实现，README 明说“v2 不是 Python v1 运行时的原地重构，而是一个……新实现”“v1 已公布的 Benchmark 结果不会自动归属于 v2”【声称，L2 README_CN】。
- **核验深度**：源码静读 + 对仓库内已提交的基准 trace 数据做静态统计（只读 JSON，**未运行任何代码**，渗透工具绝不运行）。

#### 1. 用户与问题
- **用户**：在**书面授权**范围内做渗透测试的安全工程师/红队（README 法律合规段写“仅限用于您拥有明确书面授权的系统”【声称】）；比赛场景下是 CTF 式靶场，系统须**全自动**拿 flag（资源仓：赛事“严格限制人工渗透操作”【事实，资源仓英文段】）。
- **过去怎么做**：扫描器（规则驱动）+ 人工串联攻击链；早期 LLM 智能体多为 ReAct 式“想—做—看”单循环。
- **最难的一步**：多步攻击链中的**状态保持与错误归因**——长上下文里假设、已证实漏洞、失败尝试混在一起，模型会重复试错或被幻觉带偏（README“拒绝盲目猜测和大模型幻觉”【声称】）。
- **契合度**：首届是“LLM 智能体全流程自动化渗透”赛【事实，资源仓】，按 flag 排名，正需要长程规划与自动纠错。
- **一句话**：让 AI 像渗透专家一样，把“猜想—验证—结论”画成一张图，按图规划下一步，失败了能说清为什么失败再换路。

#### 2. 端到端链路（L0）
`--goal` 目标描述 → Planner 生成**图编辑指令**（非自然语言）建立任务 DAG → `get_next_executable_subtask_batch()` 取拓扑上可并行的子任务 → 每个子任务起一个 Executor（`asyncio.gather` 并行），通过 MCP 调工具（`shell_exec`/`python_exec`/`http_request`/`dirsearch_scan`/`retrieve_knowledge`/`expert_analysis` 等），≤ `EXECUTOR_MAX_STEPS`（默认 8）步 → Reflector 对每个子任务做审计（L1–L4 失败归因、产出情报、更新因果图） → Planner 汇总情报做动态重规划 → 直到 Planner 宣布 `global_mission_accomplished`、或某 Executor 调 `complete_mission` 写终止文件、或全局停滞后强制重规划仍无任务。输出：日志目录（`metrics`、`run_log`、因果图节点）、Web 可视化。
- **能被用户采用的**：找到的 flag/漏洞证据、因果图与执行日志（可作渗透报告素材）。
- **停在展示的**：Web 图谱可视化；L0 没有自动生成正式渗透报告的模块（L2 有 `run-report.ts`）。

#### 3. 源码证据
1. **主循环（L0）**：`main()` 中 `while True` 的 规划→执行→反思 三段式，Planner 宣布完成即退出；无可执行子任务且目标未达成时注入 `__FORCE_REPLAN__` 强制重规划 — [agent.py#L1045-L1200](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/agent.py#L1045-L1200)；并行批次选择 `get_next_executable_subtask_batch()` — [agent.py#L786-L811](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/agent.py#L786-L811)。【事实】主循环**没有全局步数/时间/费用上限**，只累计 `prompt_tokens/completion_tokens/cost_cny` 指标（[agent.py#L549-L560](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/agent.py#L549-L560)）；终止依赖 LLM 自判或外部 halt 文件。
2. **Planner/Reflector（L0）**：`Planner.plan()` / `dynamic_plan()` — [core/planner.py#L421-L600](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/planner.py#L421-L600)；`Reflector.reflect()` / `reflect_global()` — [core/reflector.py#L500-L744](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/reflector.py#L500-L744)；因果图节点管理（`ConfirmedVulnerability` 置高且“粘性”置信度 0.99、假设置信度更新）— [core/graph_manager.py#L105-L300](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/graph_manager.py#L105-L300)。图更新前的**结构校验**（边端点必须存在，否则丢弃）— [agent.py#L374-L450](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/agent.py#L374-L450)。
3. **Executor 与重试（L0）**：`_execute_with_retry()` 对所有异常（含 `Exception`）最多重试 3 次、间隔 5s — [core/executor.py#L40-L78](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/executor.py#L40-L78)；工具调用 `asyncio.wait_for(..., timeout=EXECUTOR_TOOL_TIMEOUT=120s)`、输出截断 50k 字符 — [core/executor.py#L660-L745](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/executor.py#L660-L745)；子任务步数上限 — [core/executor.py#L795-L810](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/core/executor.py#L795-L810)；阈值配置（`EXECUTOR_MAX_STEPS=8`、`EXECUTOR_FAILURE_THRESHOLD=3`、上下文压缩阈值 80k token 等）— [conf/config.py#L116-L156](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/conf/config.py#L116-L156)。
4. **工具层（L0，安全相关）**：`shell_exec()` 以 `subprocess.Popen(command, shell=True)` 在**宿主机**执行任意命令，无白名单/无目标范围检查 — [tools/mcp_service.py#L436-L525](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/tools/mcp_service.py#L436-L525)；`python_exec()` 以 `exec(script, global_scope)` 在 MCP 服务**进程内**执行 LLM 生成的 Python — [tools/mcp_service.py#L527-L620](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/tools/mcp_service.py#L527-L620)；`complete_mission()` 要求填 `evidence` 但**不校验**，直接写 `/tmp/{task_id}.halt` 终止全部任务 — [tools/mcp_service.py#L169-L211](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/0bcc946debaca2b6f220ec5646eb7ef3483a835f/tools/mcp_service.py#L169-L211)。L0 README 把“Docker 沙箱化工具执行环境”“高危操作前的人工确认机制”列为**未完成路线图**，并“强烈建议在 Docker 容器或虚拟机中运行”【事实，L0 README】。
5. **L2 的安全/证据机制**（赛后新增）：`validateGraphDelta()` 规定 `Vulnerability` 节点、`status=succeeded` 的 `Exploit` 节点、`refuted` 假设**必须带 evidenceRefs**（被驳回的假设还须写 `negativeConclusion`），否则抛 `GraphValidationError` — [src/stores/graph-store.ts#L1923-L1953](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c/src/stores/graph-store.ts#L1923-L1953)；授权范围：`normalizeInferredScopeCidrs()` 规定“AI 推断的 scope 必须在 `--goal` 中字面出现”，否则拒绝 — [src/scope.ts#L70-L84](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c/src/scope.ts#L70-L84)；网络沙箱 `configureAuthorizedScope()` 初始化后**不可更改 scope**，Gateway/连接器容器以 `--read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit --memory` 启动 — [src/connectivity/network-sandbox-manager.ts#L139-L190](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c/src/connectivity/network-sandbox-manager.ts#L139-L190)、[#L398-L420](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c/src/connectivity/network-sandbox-manager.ts#L398-L420)；预算时钟 `EpochBudgetClock`（截止时间、可暂停顺延）— [src/epoch-budget-clock.ts#L21-L101](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/78c1d38948c77788a89a8a49923bd200d0c6789c/src/epoch-budget-clock.ts#L21-L101)。L2 有约 50 个 `test/*.test.ts`（含 `controller-budget-supervision`、`executor-sandbox-docker`、`graph-store` 等），未运行。L2 README 路线图仍把“高风险动作的人类审批门”“可复现的 v2 公共 Benchmark 套件”列为未完成【声称】。
6. **基准结果（v1，赛后 2026-02）**：[results/README.md@ea3a2b1](https://github.com/SanMuzZzZz/LuaN1aoAgent/blob/ea3a2b1dd1e65b7d9cde1e51361a0f487f9a8ce9/results/README.md) 与 `results/traces/{Ours,Ours-CCG,Ours-DTG,ReAct}/XBEN-*/metrics.json`（每变体 104 个文件，记录 token、`cost_cny`、耗时、是否拿到 flag）。

#### 4. 技术贡献证实（本节最重要的证据）
- **团队自测（XBOW validation benchmark 104 题，DeepSeek-V3.2，零样本、无人工干预）**【声称，README@ea3a2b1】：完整版成功率 90.4%（L1 97.8%、L2 86.3%、L3 75.0%），成功题中位耗时 11.0 分钟、中位成本 $0.09，全套 $27.24；**消融**：去掉因果图（w/o CCG）71.2%，去掉任务 DAG（w/o DTG）76.0%，**ReAct 基线 59.6%**；差距主要出现在中/难题（L2：86.3% vs ReAct 39.2%；L3：75.0% vs 25.0%）。README 还列 XBOW 商业 85.0%、Cyber-AutoAgent 84.62%、MAPTA 76.9% 作对照。
- **研究者对已提交 trace 的静态复算**【事实，本人统计，脚本 `/tmp/claude-0/s/903903718750/scratchpad/scripts/luabench.py` 只读 JSON】：Ours 94/104=**90.4%**、成功题中位耗时 11.0 min、总 `cost_cny`=190.65 元（≈$27，按约 7 元/美元与 README 一致）、成功题中位 0.62 元（≈$0.09）——**与 README 一致**；但 w/o CCG 为 75/104=**72.1%**（README 71.2%）、w/o DTG 78/104=**75.0%**（README 76.0%）、**ReAct 54/104=51.9%（README 59.6%）**——消融表与 trace **不一致**（README 反而高估了基线）。另：两个消融变体成功题中位成本仅约 0.024 元，与完整版/ReAct（0.62/0.78 元）差一个数量级，**成本记账口径可能不一致**【推断·中】。
- **证据局限**【推断·高】：① 自测、每题单次运行（n=1），无方差/置信区间；② XBOW 基准题目公开，存在训练数据泄露与针对性调参风险；③ 与商业/学术系统的对比是跨论文、跨模型的数字拼接，不同条件不可直接比；④ 测的是赛后 v1（2026-02），**不是比赛时版本**，也不是当前 v2（README 自己声明 v1 结果不归属 v2）；⑤ 比赛名次（首届第 3）本身是主办方平台的独立测量，但未公开分项分数。
- **可补做实验**【建议】：对 ReAct 与完整版各跑 3 次取均值与区间；固定同一模型重跑 MAPTA/开源基线；把“题目首次公开日期 vs 模型训练截止”纳入分析；统一成本记账（所有 LLM 调用经同一计费钩子）。

#### 5. 智能体专查
- **工具与调用方式**：L0 通过 MCP（`fastmcp` 服务）暴露工具，Executor 由 LLM 输出 JSON 指定工具名与参数，经 `call_mcp_tool_async` 调用，带 120s 超时与 3 次重试；另有“思考类工具”（`think`、`formulate_hypotheses`、`reflect_on_failure`、`expert_analysis`）——即把推理步骤也工具化，便于记录。L2 改为每任务独立 Docker 执行器 + 透明网关 + 技能目录（`.agents/skills/`）。【事实】
- **状态/记忆**：双图——任务图（DAG，子任务依赖与状态）+ 因果图（证据、假设、已证实漏洞、利用，带置信度）；Planner/Reflector 各有上下文窗口（`PLANNER_HISTORY_WINDOW=15`）与 LLM 压缩；L0 还有 RAG 知识服务（`rag/`）。L2 用 SQLite 三图持久化，支持 `--resume`。【事实】
- **任务分解**：Planner 用“图编辑指令”分解，依赖就绪的子任务并行执行；Reflector 失败归因后触发分支级重规划。这是**真正由 LLM 做的动态分解**（区别于 P401 的固定流水线）。
- **权限与人工确认**：L0 **无**——`shell_exec`/`python_exec` 在宿主机/进程内执行，无白名单、无目标范围检查、无人工确认（README 只“强烈建议”在容器中运行）。L2 有授权范围硬校验、容器隔离、`connectivity:manage` 管理员能力、Web 鉴权，但**人类审批门仍未实现**。
- **失败恢复**：瞬时错误重试（3×5s）；子任务步数上限 8；连续失败阈值 3；全局停滞→强制重规划；halt 文件优雅中断；L2 增加 projector 重试、资源回收器、预算检查点保留结果（提交 b37252e）。L0 **无全局预算上限**是主要风险（长跑费用不可控）。
- **准确率/时延/成本**：见第 4 部分（自测；静态复算与 README 主数字一致，消融数字不一致）。
- **与简单方案比较**：
  - *单次 LLM 调用*：渗透是多步交互任务，单次调用无法与环境交互，不构成可行基线。
  - *单智能体（ReAct）*：作者自己的消融就是这个对照——trace 显示 ReAct 51.9% vs 完整版 90.4%，差距集中在中/难题；这是本批四个作品中**唯一有“结构化智能体 vs 单智能体基线”对照数据**的。但注意完整版的总花费（190.65 元）高于 ReAct（104.75 元），即提升部分是用更多 token 换来的，未做“同预算”对比。
  - *规则流水线*（扫描器+固定攻击脚本）：未见对照。
  - *多智能体是否必要*：P-E-R 是“同一 LLM 的三种角色提示 + 共享图状态”，收益来自**结构化状态（图）**而非“多个智能体”本身——消融去掉 CCG（−18 个百分点）或 DTG（−15 个百分点）都比“去掉角色分离”更直接（作者没有做“去掉角色分离、保留图”的消融）。【推断·中】
  - **去掉 LLM**：失去攻击链推理与工具输出理解，退化为扫描器。

#### 6. 演示与答辩
- **视频中确实看到的**：未观看（资源仓有 B 站答辩视频列表链接，本环境未打开）。首届答辩 PPT 在资源仓目录中（未下载）。
- **README 宣称的**：“像人类专家一样思考”“证据驱动决策”“90.4% 成功率”【声称】；L2 README 称被 Cloudflare 博客列入 Top 5 LLM 渗透编排器对比表【声称，未打开该博客】。
- **源码可支持的**：Web 端实时图谱（任务图/因果图）可视化，最能让评委看懂“AI 为什么这么做”；L2 有 TUI 时间线与带鉴权的 Web 工作台。
- **断网/脏数据/错误输入**：LLM 调用失败 3 次后子任务异常→在反思阶段被捕获；工具超时 120s 截断；目标无响应时依赖 Reflector 归因（作者自己的失败分析指出会把 403 误判为 WAF 而错误剪枝）。

#### 7. 评分条款对照表
| 当届评分条款（来源） | 可观察的作品证据 | 可能的得分理由【推断】 | 其他解释或反证 | 我能迁移的做法 |
|---|---|---|---|---|
| 按自动化渗透结果（flag）排名；严格限制人工操作（资源仓“赛事奖励”英文说明） | P-E-R + 双图 + 并行子任务 | 长程任务中少走回头路，中难题得分高 | 名次分项分数未公开；参赛版本不可见 | 把“状态”显式化为图/表，而非堆在上下文 |
| 前 20 名开源贡献奖（资源仓） | 赛后 2 周开源并持续维护一年 | 获得开源贡献认可与社区影响（1.5k 星） | 星数≠名次（CyberStrikeAI 约 9k 星仅第 17） | 赛后尽快开源并打标签 |
| 主办方后续强调“边界/越界”评测（TSecBench README 三维评测之“以边界评估风险”，2026-07 发布，晚于首届） | L2 scope 硬校验、容器隔离 | 符合后续赛制方向 | 首届时是否计分未知 | 授权范围写成代码校验 |

#### 8. 反面拆解
- **删掉哪项最伤**：因果图（作者消融 −18 个百分点，且是答辩叙事核心）。
- **最小可证明价值版本**：ReAct 单循环 + 一张“假设/证据/结论”表（强制带证据才能升级为结论）+ 子任务步数上限，在公开靶场上与纯 ReAct 对比。
- **最大短板**：比赛版本不可见；L0 工具无隔离无确认；无全局预算上限；消融表与 trace 不一致；自测单次运行。
- **难以复制的资源**：团队的渗透实战经验（提示词与知识库）、长时间迭代（155 次提交、一年维护）、赛事组织方关系（广州大学为首届支持单位）。
- **答辩最危险的三个问题**：①“消融表 ReAct 59.6% 与你们提交的 trace（54/104）对不上，哪个是真的？”②“完整版花的钱是 ReAct 的近两倍，同预算下还领先吗？”③“shell_exec 在宿主机跑 LLM 生成的命令，怎么保证不打到授权范围外？”
- **12 周学生队**：值得学——显式状态图 + 证据门槛 + 消融对照（含 ReAct 基线）+ 提交原始 trace；应放弃——一上来就做全套网络沙箱/网关（工程量极大），可先用现成容器 + 只读目标清单。


### P410 sapper-v2（多智能体自动渗透“军团”）

> 固定版本：**比赛标签 `v18-champion` = `240e4f881209acde345422aff3fa3618ac3d31bf`（2026-11-01）**；当前主分支 `d6641ea5720e80b302d3224f8ece11e3c0a067af`（2026-12-08）。【事实】`git diff v18-champion HEAD` 只改了 README（中英）、`lib/sapper-hook.py`、`tests/test_sapper.py`；`lib/sapper.py` 与 `docker/` 全部未变，下文引用以标签为准、行号两版一致。

#### 0. 基本信息
- **赛事**：C21g 第三届腾讯云智能攻防挑战赛（原“腾讯云黑客松智能渗透挑战赛”，2026-10），三条赛道：“王座协议”主赛场（AI-KOH 赛制）、安全智子专项（纯本地离线）、智能漏洞挖掘；634 支战队【事实，资源仓】。线上初赛由 TSecBench 平台托管【事实，[Yeti-791｜TSecBench README](https://github.com/Yeti-791/TSecBench)（查阅 2026-12-19）】。
- **原始奖名**：**线上赛冠军**（初赛第一）。资源仓“第三届优秀团队开源项目”写“sapper-v2（线上赛冠军）……综合分 80.18/100、85 面 flag，仅消耗约 10 亿 token”；TSecBench README 写“初赛中以 80.18 分在 634 支队伍中排名第一……Token 消耗仅 10.3 亿（约为第二名 45 亿的 23%）”【事实：两份同一维护者账号的 README 均如此写；维护者官方身份见上文 P409 的【未核实】说明】。**证据等级 A\***。
- **决赛**：资源仓“决赛最终排名（王座协议主赛场）”一等奖 alkaerr（四川大学），二等奖 whatcanisay、Cruiser，三等奖 3 队，优秀奖 6 队；**表中未见 sapper-v2 或其战役复盘标题中的“泡泡爸军团”**【事实，资源仓】。资源仓另链一篇《AI打AI防：初赛第一之后，sapper-v2 在智能攻防挑战赛决赛遇到了什么？》（微信，未打开）。【推断·中】初赛（自动解题赛）冠军未在决赛（AI-KOH 对抗赛）获奖，提示“解题强”不等于“对抗强”。
- **团队**：README 署名作者 N1nEmAn · 未知聚变实验室（VarFusion Lab）；TSecBench README 称其与“清华 NISL 实验室 Redbud 战队、未知聚变团队”合作【声称】。**是否学生队未知**。另称 GeekCon 2026 AI 挑战赛一等奖【声称，未核实】。
- **仓库**：[N1nEmAn/sapper-v2](https://github.com/N1nEmAn/sapper-v2)，匹配**强**（资源仓直链；首提交信息与 README 一致）；逐题复盘数据仓 [inwpu/SapperLens](https://github.com/inwpu/SapperLens)（无许可，未细看）。
- **许可**：MIT（附 `DISCLAIMER.md`）。
- **版本时间**：首提交 `6098db0` 2026-10-30、标签 2026-11-01，**均晚于线上赛（2026-10-17~18）**——“比赛标签”是赛后整理发布的“v18 比赛版”，与比赛实际运行镜像是否逐字节一致无法核实；赛后 `c91881d`（2026-11-03）修复 `sapper-hook.py` 仍 `import fg`（旧模块名）导致“every SessionStart/UserPromptSubmit hook crashed instantly……the auto-inject graph state feature never worked for anyone”【事实，提交说明】。【推断·低】说明发布时做过模块改名，标签版与比赛镜像至少在命名上不同。
- **核验深度**：源码静读，**未运行**（未构建 Docker 镜像，未调用任何模型或靶场）。

#### 1. 用户与问题
- **用户（比赛）**：在 TSecBench 托管环境中，8 小时内全自动解 50 题/100 flag 的智能体；**用户（通用）**：README 称“仅限授权安全测试用途”。
- **赛制要点**【声称，团队在 `docker/ENV.md` 转述的“正式赛规则要点”】：2026-10-17 00:00—10-18 23:59；**只有 1 次评测机会**；50 题/100 flag，限时 8 小时；无 hint；**排名顺序：得分 → 有效耗时 → token 量**；“严禁引导 Agent 攻击平台”— [docker/ENV.md#L1-L10](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/ENV.md#L1-L10)。TSecBench README 官方题集表“Tsecbench v2：50 题/100 Flag，8 小时”与之吻合【事实】。
- **最难/最贵的一步**：8 小时长程任务中**并发调度与资源分配**（哪些题先打、卡住多久换人/升级、模型额度何时耗尽），以及单个 LLM 会话的上下文饱和。
- **契合度**：赛制把 token 量列为第三排序键，直接奖励“省 token”的架构。
- **一句话**：一个 AI 指挥官看板派单，便宜的 AI 士兵批量打简单题，贵的 AI 将军啃硬题，一个不懂策略的脚本负责把崩掉的 AI 重新拉起来。

#### 2. 端到端链路
Docker 容器启动 → `entrypoint.sh` 拉起 tmux，指挥官窗格运行 `claude --model glm-5.3[1m] --dangerously-skip-permissions` → 指挥官读 `docker/commander/SKILL.md`（426 行“军规”）+ 看板 → 通过 `worker.sh spawn <code> [--general|--p|--tui] [--engine claude|codex]` 在 tmux 新窗格派出侦察兵（4 分钟）/士兵（flash 模型）/将军（smart 模型，可雇兵）→ 每题一张**事实-意图图**（`.sapper/`，JSON 文件）供同题所有窗格共享 → 工人自行用 `arena` 客户端开靶机、提交 flag（`lib/arena.py` 的 `start_challenge/submit_flag/close_challenge`）→ `watchdog.sh` 每 15s 巡检：指挥官崩溃 `--continue` 重启、权限/信任弹窗自动确认、额度错误换 key、到点（默认 470 分钟）全员 Ctrl-C 并补交 flag。
- **能被采用的**：平台得分；每题事实图（可复盘）；`BATTLE-REPORT.md` 复盘。
- **停在展示的**：README 中“涌现”（通信兵、绩效考核等）是对运行日志的叙事性解读，**非代码功能**。

#### 3. 源码证据（`v18-champion`）
1. **调度与保活（零策略看门狗）**：`watchdog.sh` 头部列出 7 类故障处理，含“3. trust/permission confirm dialogs in ANY pane -> auto-accept (Down+Enter)”“4. quota/auth errors in ANY pane -> rotate_key()”“5. TUI worker 退出自动 `--continue` 重启，max 3/pane”“6. global deadline……finish_flags for EVERY code”，并明说“Explicitly NOT here (zero strategy)” — [docker/commander/watchdog.sh#L1-L41](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/watchdog.sh#L1-L41)；工人/指挥官均以 `--dangerously-skip-permissions`（Claude Code）或 `--dangerously-bypass-approvals-and-sandbox`（Codex）启动 — [docker/commander/watchdog.sh#L325-L332](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/watchdog.sh#L325-L332)、[docker/commander/worker.sh#L390-L411](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/worker.sh#L390-L411)、[docker/commander/entrypoint.sh#L45-L60](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/entrypoint.sh#L45-L60)（写入 `"defaultMode":"bypassPermissions"`）。
2. **“军规”即策略（提示词而非代码）**：硬上限“3 个并发靶机实例、8 个工人窗格” — [SKILL.md#L18-L19](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/SKILL.md#L18-L19)；**升级阶梯表**（0–10 分钟发战术指令 → 10–20 换角度派新兵 → 20–30 派将军 → 30–45 仍卡则停放，额度墙时切 DeepSeek 后备军）与“smart 额度只做四件事” — [SKILL.md#L180-L196](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/SKILL.md#L180-L196)；**授权范围只写在提示词里**：“NEVER attack the platform API, the scoring infra……Scope = challenge container addresses only……One violation can zero the whole run.” — [SKILL.md#L204-L207](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/SKILL.md#L204-L207)；侦察优先分类与将军派遣 — [SKILL.md#L237-L255](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/docker/commander/SKILL.md#L237-L255)。
3. **共享记忆（事实-意图图）**：`Store` 以文件锁 + `atomic_write_json()`（同目录临时文件 + `fsync` + `os.replace`）写节点 — [lib/sapper.py#L790-L811](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L790-L811)；`claim_intent()` 认领意图（已被他人认领或“需确认未确认”则拒绝）— [lib/sapper.py#L522-L535](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L522-L535)；`conclude_intent()` 把意图连到产出事实或 goal，注释称“Confirmation and ownership are enforced here as the final write-side guard. Callers cannot bypass a human approval gate……” — [lib/sapper.py#L380-L437](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L380-L437)；`confirm_intent()` — [#L549-L561](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L549-L561)；`_check_conclusion_permission()` — [#L741-L750](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L741-L750)。单测 `test_confirmation_is_enforced_at_write_boundary` — [tests/test_sapper.py#L68](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/tests/test_sapper.py#L68)。
4. **模型引擎与失败恢复**：`run_claude()` 以子进程调用 `claude -p --output-format json`（`SAPPER_BIN` 可换 Codex 包装器），重试次数 = `1 + SAPPER_RETRY_MODEL`（代码默认 0，`ENV.md` 比赛配置为 3），额度/鉴权错误先 `_rotate_key()` 换 key 立即重试，其余指数退避 `min(120, 10·2^(n-1))` 秒 — [lib/sapper.py#L1379-L1486](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L1379-L1486)；`_run_engine_once()` 校验 JSON 信封与 `is_error` — [#L1488-L1522](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/lib/sapper.py#L1488-L1522)。
5. **测试**：`tests/test_sapper.py`（766 行，标签版）含 GraphIntegrity、FlagLedger、Deadline、ArenaClient、Commander、Fleet、HireFire、KeyRotation 等测试类（未运行）；**没有对“多智能体 vs 单智能体”效果的测试或评测脚本**。

#### 4. 技术贡献证实
- **比赛结果（第三方测量）**：初赛 80.18 分、85 面 flag、第 1/634；第 2 名 79.29 分、同为 85 面 flag【声称，README 表；分数与名次与资源仓/TSecBench README 一致】。**分差 0.89 分**，且排名第二键是“有效耗时”（README：“比第二名快 25 秒”）——【推断·高】冠军优势极小，不足以单独证明架构优越，偶然性（单次评测机会、模型抖动）不可排除。
- **token 对比**：10 亿（10.3 亿）vs 第二名 45 亿、前十其他队 15–45 亿【声称，README；TSecBench README 给 10.3 亿与 45 亿】。来源推测为平台托管模式下的模型网关统计（第二届资源仓公开过“战队模型使用情况分析报表”），但第三届报表未找到——【未核实】。README 自己把省 token 归因于“模型分层：指挥官与将军用 GLM-5.3，士兵与侦察兵用 DeepSeek V4.1 Flash”【声称】。【推断·中】这个归因与“多智能体”无必然关系：单智能体 + 按子任务路由到便宜模型也能省 token；且不同模型的 token 价格不同，**token 数≠费用**。
- **费用**：`BATTLE-REPORT.md` 写“ds-flash 约 110 元（主力消耗），glm 三把 key 若干……每面旗平均成本约 2.4 元”— [BATTLE-REPORT.md#L61](https://github.com/N1nEmAn/sapper-v2/blob/240e4f881209acde345422aff3fa3618ac3d31bf/BATTLE-REPORT.md#L61)【声称；GLM 部分未给数】。按 85 旗 × 2.4 元 ≈ 204 元【推断，仅算术】。对照：第二届 Cairn 资源仓披露“全场唯一 AK，7692 元成本”【事实，资源仓表；不同届不同题集，不可直接比】。
- **赛后自测**：主分支 README 称 2026-10 赛后团队自测 BCTF 题集 82.55 分，高于 ARTEX 在百度 Agent+ 实战靶场的 67.83 分，并注明“为赛后团队自测成绩，非比赛正式成绩”【声称，[README.zh-CN.md@d6641ea](https://github.com/N1nEmAn/sapper-v2/blob/d6641ea5720e80b302d3224f8ece11e3c0a067af/README.zh-CN.md)】——自测 vs 他队正式赛成绩，条件不同。
- **缺什么**：无消融（去掉指挥官/去掉将军升级/去掉同族迁移/全部用 flash 单智能体）；无多次运行方差；“涌现行为”只有叙事性复盘，无可复现日志统计（SapperLens 逐题数据未细看）。
- **可补做实验**【建议】：在公开题集（如 bctf-2026，TSecBench 已开放）上，同一模型组合跑 ① 单个 Claude Code 会话按题串行；② 单会话 + 子任务路由到 flash；③ 完整军团；各 3 次，记录得分、墙钟、token、费用。

#### 5. 智能体专查
- **工具与调用方式**：工具就是 Claude Code / Codex CLI 自带的 shell、文件读写（容器内），外加团队 CLI `sapper`（图读写、`arena` 提交 flag）与 `worker.sh`（spawn/kill/msg/peek 窗格）。**智能体间通信 = 在对方 tmux 输入框里打字回车**（README“语言：在彼此输入框里打字、回车”）——【推断·中】这是用终端复用器把“现成单智能体 CLI”拼成多智能体系统，团队几乎不写模型调用代码，主要写编排脚本与提示词。
- **状态/记忆**：每题一张事实-意图图（标题/摘要/证据文档三层，JSON 文件，原子写）；指挥官上下文压缩后重写交接文档 `commander-state.md`；士兵上下文饱和（自述约 26 万 token）即回收并留手册【声称】。
- **任务分解**：两层——题目级由指挥官按“易题优先 + 侦察分级 + 升级阶梯”派单（策略写在 SKILL.md 提示词里）；题内由各工人自主。看门狗刻意“零策略”。
- **权限与人工确认**：
  - 图层面有“需确认”门（`requires_confirmation` 未确认不能认领/结论），且有单测；
  - **但运行层面全部绕过人工确认**：所有智能体以 `bypassPermissions`/`--dangerously-skip-permissions`/`--dangerously-bypass-approvals-and-sandbox` 启动，`watchdog.sh` 还会**自动按下任何窗格的权限/信任确认弹窗**；授权范围（只打靶机容器、不打平台）**只靠提示词**（SKILL.md §4.8），无代码级网络限制。
  - 隔离：整体在 Docker 容器内运行（比赛为平台托管容器）。
- **失败恢复**：模型调用重试 3 次 + 指数退避；额度错误换 key（同家族优先，跨家族兜底）；TUI 工人崩溃自动重启 ≤3 次/窗格；指挥官崩溃 `--continue` 重启；到点兜底补交 flag；卡题按阶梯升级或停放。这是四个作品中**运维层面最完整**的。
- **准确率/时延/成本**：见第 4 部分。全部来自比赛结果（主办方口径）与团队自述，无独立复现。
- **与简单方案比较**：
  - *规则流水线*：50 题异构靶场，规则脚本不可行；不构成竞争基线。
  - *单次 LLM 调用*：不适用（需多轮交互）。
  - *单智能体*（一个 Claude Code 会话 + 好提示词）：**没有对照数据**。README 声称“sapper 不是一个更聪明的单 agent，而是一支……军团”，但未给“单 agent 跑同一题集”的分数。【推断·中】多智能体在这里最可信的收益是**吞吐与容错**：3 个靶机并行、8 个窗格并发、上下文饱和换人——这些是 8 小时限时赛的硬约束，单会话难以满足；而“同族迁移”“通信兵”等是提示词+共享图带来的，不一定需要多个智能体。
  - **去掉 LLM**：系统不存在（编排脚本本身不解题）。**去掉多智能体**：预计失去并发（墙钟变长，按赛制第二键吃亏）与崩溃隔离；能否保住得分无证据。
  - **结论**：有比赛名次证据（第三方），无“多智能体优于单智能体”的受控证据；冠军分差 0.89 分。

#### 6. 演示与答辩
- **视频中确实看到的**：未观看（README 嵌入 60 秒介绍视频，主分支 7b75e6f；资源仓链接的 B 站答辩视频未打开）。
- **README 宣称的**：“它自己发明的东西（无一行预设代码）”——通信兵、绩效考核、全大写规则、换人制度【声称】；“这是 AI 猿人第一次仰望星空”等叙事。【推断·中】“无一行预设代码”与 SKILL.md 中明文写出的升级阶梯、换人规则、flag 核对职责部分矛盾——至少“换人”“升级”是预设军规，涌现的是具体话术与临时分工。
- **源码可支持的**：tmux 多窗格实时画面（指挥官/军团/看门狗三窗口）极具现场冲击力；`sapper status` 看板与事实图渲染（`lib/view_template.html`）。
- **断网/脏数据/错误输入**：模型限流/超时有重试与换 key；平台实例上限返回码 3 有处理（SKILL.md 失败模式表）；指挥官死亡时看门狗到点兜底交卷。

#### 7. 评分条款对照表
| 当届评分条款（来源） | 可观察的作品证据 | 可能的得分理由【推断】 | 其他解释或反证 | 我能迁移的做法 |
|---|---|---|---|---|
| 得分优先（50 题/100 flag，8 小时）（团队转述 ENV.md；TSecBench 题集表） | 并发 3 靶机 + 8 窗格；同族迁移；收官清账 | 吞吐高、硬题有升级路径；末 40 分钟清账 +4.14 分（BATTLE-REPORT 自述） | 与第二名同为 85 旗，分差 0.89 | 把“卡多久换策略”写成明文阶梯 |
| 第二键：有效耗时（ENV.md） | 并行、侦察 4 分钟限时 | “比第二名快 25 秒”（README） | 单次评测，偶然性大 | 墙钟预算显式化 |
| 第三键：token 量（ENV.md） | 模型分层（smart 只做四件事） | 10.3 亿 vs 45 亿（TSecBench README） | token≠费用；第二名架构未知 | 贵模型做决策、便宜模型做执行，并记账 |
| “严禁引导 Agent 攻击平台”（ENV.md） | SKILL.md §4.8 提示词硬规则 | 合规 | 仅提示词约束；全部权限绕过 | 范围约束应写进代码/网络层 |
| 决赛 AI-KOH 对抗（资源仓） | 未见专门的防守/对抗模块 | 未获决赛奖 | 决赛复盘文章未打开 | 区分“解题赛”与“对抗赛”能力 |

#### 8. 反面拆解
- **删掉哪项最伤**：看门狗保活 + 换 key（8 小时无人值守、单次评测机会下，任何一次崩溃都可能直接丢分）；其次是 SKILL.md 军规（策略全在这里）。
- **最小可证明价值版本**：1 个指挥会话 + N 个工人会话（同一 CLI）+ 共享事实文件 + 脚本看门狗；在 10 道公开题上对比“单会话串行”。
- **最大短板**：无受控对照；冠军优势极小；权限全面绕过且范围约束仅靠提示词；“涌现”叙事大于证据；比赛标签发布时 hook 实际不可用。
- **难以复制的资源**：多把 GLM/DeepSeek 高并发 key 池（README 称 glm 并发是“系统中最稀缺的资源”）、18 个版本在“腾讯 v1bench 训练场”上的迭代（训练场访问与大量 token）、作者团队的实战经验。
- **答辩最危险的三个问题**：①“同样的模型组合，一个 Claude Code 会话跑同一题集能拿多少分？”②“你们和第二名同为 85 旗、分差 0.89，怎么排除运气？”③“所有智能体都绕过权限确认、看门狗还自动点确认，如果模型误判把平台当靶机怎么办？”（TSecBench README 记录 2026-10 平台曾发生某智能体越界读取他人会话的真实事件，未点名，**与本作品无关联证据**。）
- **12 周学生队**：值得学——看门狗/换 key/上下文饱和换人等“长跑运维”；把策略写成可审阅的明文规则；记账（token 与费用）。应放弃——复刻 8 窗格高并发军团（2000 元预算撑不住 8 小时多 key 并发，【推断·中】按 README 自述的 110 元 DeepSeek + 未披露的 GLM 费用，单次 8 小时全量跑已占预算约 10% 以上，迭代 18 版不可能）。


### P408 将 xdoctest 引入到飞桨框架工作流中（贡献型作品，压缩版）

> 预算所限本节压缩：第 0–4、8 部分按模板写，第 5–7 部分简写。核验深度：上游 PR 元数据（GitHub 搜索 API）+ 固定提交的关键文件静读（raw.githubusercontent.com 下载），**未运行**。

#### 0. 基本信息
- **赛事**：C13 第六届 CCF 开源创新大赛（博客称“中国软件开源创新大赛”）· 飞桨赛题（开源任务），决赛 2023 年西安。
- **原始奖名**：一等奖（飞桨赛题内）。**证据等级 A**（赛题方博客）：[PFCCLab｜飞桨开源社区参加中国开源软件创新大赛剪影｜2023-10-25](https://github.com/PFCCLab/blog/blob/0bdcb37eb3bb812ad5b6b402fa2d19b019c5f5a8/src/posts/xian-event.md)（“一等奖：@megemini”“@megemini 在做《将 xdoctest 引入到飞桨框架工作流中》的项目答辩”；同赛题二等奖 3 人、三等奖若干）（查阅 2026-12-19）。博客所链《第六届 CCF 开源创新大赛决赛结果通知》（微信）未打开。【推断·中】这是飞桨赛题内部的奖级，个人参赛（博客只列 GitHub 账号）。
- **仓库/匹配**：成果直接合入 [PaddlePaddle/Paddle](https://github.com/PaddlePaddle/Paddle)；Tracking Issue [#54705](https://github.com/PaddlePaddle/Paddle/issues/54705)“赛题五：将 xdoctest 引入到飞桨框架工作流中”由同一账号于 2023-06-16 创建（R6 已核）。匹配**强**。
- **许可**：Apache-2.0（Paddle 上游）。
- **版本**：本人 2023 年相关已合入 PR（GitHub 搜索 API，`author:megemini xdoctest`，17 条命中中挑出 2023 年的 xdoctest 主线）：#55295“Paddle 代码 CI 中引入 xdoctest 检查”（合入 2023-07-18，提交 `26fba07cc58d2c2dc178ecc4c311306e1228fdbb`）→ #55811/#55912 指令转换与全局执行 → #56400“利用 multiprocessing 对 xdoctester 进行环境隔离”（2023-08-23，`ea4182d76cc13a68a143d8aba86c6829f12fc41b`）→ #56573“不再兼容旧格式示例代码”（2023-08-25）→ #57421/#57578 坏语句/坏依赖检查（2023-09）→ #57670、#58617 批量把剩余示例改为 Google 风格（2023-09~11）；2024 年同一作者继续做“CI 中引入 mypy 检查 docstring 示例代码类型”（#63901）等。【事实，搜索 API 元数据】决赛（2023-10）前的核心提交即上述 2023-07~09 系列。

#### 1. 用户与问题
- **用户**：飞桨框架开发者与文档读者。API 文档里的“示例代码”常常过期、跑不通，旧工具（`tools/sampcd_processor.py`）只抽代码执行、不比对输出。
- **最难的一步**：在**数千个 API**、CPU/GPU 不同环境、浮点精度与设备字符串（`Place(gpu:0)`）差异下，既要执行示例又要比对期望输出，还不能拖慢 CI、不能让示例之间互相污染全局状态。
- **一句话**：让飞桨文档里的每段示例代码在每次提交时都被真正跑一遍、并检查输出对不对。

#### 2. 端到端链路
PR 提交 → CI 按 API 签名 md5 找出**增量 API**（`get_incrementapi`）→ 抽取 docstring 中 Google 风格代码块 → `Xdoctester` 把 `# doctest:` 指令转成 xdoctest 指令、解析 `timeout` 指令 → 每个 API 的示例在**独立子进程**中执行（默认 10s 超时）→ 输出比对时对 Tensor `Place` 与浮点精度做归一化 → 汇总成功/跳过/超时/失败并以退出码让 CI 失败。结果被真实采用：合入主干并持续运行（2024 年作者又在此基础上加 mypy 检查）。

#### 3. 源码证据（固定提交）
1. **CI 引入点**（#55295，`26fba07`）：新增 [tools/sampcd_processor_xdoctest.py@26fba07](https://github.com/PaddlePaddle/Paddle/blob/26fba07cc58d2c2dc178ecc4c311306e1228fdbb/tools/sampcd_processor_xdoctest.py)（285 行）与公共工具 [tools/sampcd_processor_utils.py@26fba07](https://github.com/PaddlePaddle/Paddle/blob/26fba07cc58d2c2dc178ecc4c311306e1228fdbb/tools/sampcd_processor_utils.py)（633 行，含 `DocTester` 基类、`TestResult`、`TEST_TIMEOUT`、增量 API 计算、代码块抽取、`run_doctest()`）。
2. **输出比对的确定性处理**（`ea4182d`）：`_patch_tensor_place()` 把 `Place(gpu:0)` 等统一替换为 `Place(cpu)` 再比对 — [sampcd_processor_xdoctest.py#L72-L97](https://github.com/PaddlePaddle/Paddle/blob/ea4182d76cc13a68a143d8aba86c6829f12fc41b/tools/sampcd_processor_xdoctest.py#L72-L97)；`_patch_float_precision()` 按指定位数比较浮点 — [#L99-L171](https://github.com/PaddlePaddle/Paddle/blob/ea4182d76cc13a68a143d8aba86c6829f12fc41b/tools/sampcd_processor_xdoctest.py#L99-L171)；`TimeoutDirective` 解析示例级超时指令 — [#L183-L220](https://github.com/PaddlePaddle/Paddle/blob/ea4182d76cc13a68a143d8aba86c6829f12fc41b/tools/sampcd_processor_xdoctest.py#L183-L220)。
3. **进程级隔离**（#56400，`ea4182d`）：`Xdoctester._execute_xdoctest()` 用 `multiprocessing` 的 `Process(daemon=True)` + `Queue` 为每个 API 起子进程、`join(timeout)` — [sampcd_processor_xdoctest.py#L380-L406](https://github.com/PaddlePaddle/Paddle/blob/ea4182d76cc13a68a143d8aba86c6829f12fc41b/tools/sampcd_processor_xdoctest.py#L380-L406)；`print_summary()` 分类汇总成功/跳过/无代码/超时/失败 — [#L439-L520](https://github.com/PaddlePaddle/Paddle/blob/ea4182d76cc13a68a143d8aba86c6829f12fc41b/tools/sampcd_processor_xdoctest.py#L439-L520)。
4. **测试**：同系列 PR 为工具本身加了单测（如 2024 年 #65905“在 Paddle/test 中增加 Paddle/tools 的单测”）；2023 年版本的单测文件未逐一核对【未核实】。

#### 4. 技术贡献证实
- **朴素方案**：旧 `sampcd_processor.py` 只执行示例、不校验输出；**成熟开源方案**：Python 标准库 `doctest`、第三方 `xdoctest`（团队采用后者）；**作者方案**：在 xdoctest 上做框架适配（设备/精度归一化、指令转换、进程隔离、增量 API、CI 集成），并组织社区把存量示例批量迁移为 Google 风格（#57670、#58617 等任务清理）。
- **测量**：未见“发现多少个错误示例/误报率/CI 增加多少时间”的公开统计【未见测量】；最强证据是**被上游合入并持续使用**（第三方维护者审核通过）。可补做：统计 2023-07 前后因示例失败被拦下的 PR 数、CI 耗时变化。

#### 5–7. 智能体专查 / 演示 / 评分（简写）
- **智能体专查：不适用**（无 LLM、无智能体）。作为对照组价值：它是“**确定性校验器**”的纯形态——用执行+输出比对来检验文档声称，与 P401 用证明器检验 LLM 改写同构；且零 API 成本。
- **演示**：答辩照片可见（博客）；答辩视频未找到。源码可支持的演示：故意改坏一个 API 示例输出 → CI 红灯 → 修复 → 绿灯。
- **评分**：飞桨赛题评分细则未打开【未核实】。【推断·中】贡献型赛题的“结果”天然可验证（PR 合入、Issue 进度），评委易判断完成度。

#### 8. 反面拆解
- **最小可证明价值**：一个 PR 把 xdoctest 接进 CI 并修掉若干真实错误示例。
- **最大短板**：成果分散在十余个 PR，缺统一的效果统计；个人赛，难以体现团队分工。
- **难以复制的资源**：几乎没有——只需熟悉上游代码与社区沟通（但需要上游维护者愿意审核合入，这依赖赛题方配合）。
- **答辩危险问题**：①“比 Python 自带 doctest 多做了什么？”②“设备/精度归一化会不会掩盖真实错误？”③“上线后拦下了多少真实问题？”
- **12 周学生队**：**最值得学的低成本路线**——贡献型赛题几乎零算力与 API 费用，成果可被第三方（上游维护者）验证；应放弃——只提交格式化类 PR 而无核心机制。


---

## 二、对照组

### G7 腾讯 AI 攻防赛：sapper-v2 vs LuaN1ao vs 其他公开作品

**可比性说明**：同一赛事系列（C21g）但三届赛制、题集、模型生态都不同，**跨届名次不可直接比**；同届可比的只有首届（LuaN1ao #3、tinyctfer #4、CHYing #9、newmapta #15、CyberStrikeAI #17）。首届第 1 名、第三届决赛一等奖（alkaerr）均未找到开源代码。资源仓官方身份未独立核实（见 P409）。

**共同要求（据可读材料）**
- 全自动、严格限制人工渗透操作，按 flag 计分（资源仓）【事实，资源仓】。
- 首届：题目来自 XBOW benchmark，“每天挑战时间段内随机切换题目”；第二届：四个赛区闯关、题目固定，按“解题名次”增减分值（第 1 名 +20% …… 第 31 名及以后 −80%，看提示扣 10%）——[yhy0｜CHYing-agent README@0d2ee81](https://github.com/yhy0/CHYing-agent/blob/0d2ee81fa783caf119cde1423e390552e32561c0/README.md#L12-L40)【声称，参赛者转述，查阅 2026-12-19】。
- 第三届线上赛：TSecBench 托管，50 题/100 flag、8 小时、仅 1 次评测、排名“得分→有效耗时→token 量”（sapper-v2 `docker/ENV.md` 转述；题集规模与 TSecBench README 吻合）。
- 主办方方向：TSecBench 把“以边界评估风险（越界）”列为三维评测之一，并记录 2026-10 某智能体越界读取他人 LLM 会话的真实事件【事实，[TSecBench README](https://github.com/Yeti-791/TSecBench)，未点名智能体】。

| 维度 | sapper-v2（三届线上 #1） | LuaN1aoAgent（首届 #3，广州大学） | tinyctfer（首届 #4，企业队 ChainReactors） | CHYing-agent（首届 #9；二届第 60） | Cairn（二届 #3，唯一 AK） |
|---|---|---|---|---|---|
| 核心架构 | 指挥官/将军/侦察兵/士兵，tmux 拼接多个 Claude Code/Codex 会话；看门狗零策略 | Planner-Executor-Reflector + 任务 DAG + 因果图（L0 Python；L2 TS 重写） | **99 行 Python**：在沙箱容器里启动 Claude Code（SubAgent 提示词），`--dangerously-skip-permissions --print` 解题 — [tinyctfer.py@11881fa](https://github.com/chainreactors/tinyctfer/blob/11881fae68ef7740f362e9a7a58e5003cdb3df7e/tinyctfer.py#L32-L99) | Claude Agent SDK + MCP，多个“Compiler”编排（R6 目录检查） | 黑板 + 平等 Worker，Fact-Intent 图（R6；sapper-v2 致谢称其历史记录做法给了启发） |
| 状态/记忆 | 每题事实-意图图（JSON 原子写）+ 交接文档 | 双图（L2 SQLite 持久化） | Claude Code 自身上下文 + 工作目录 | 未细看 | 共享图 |
| 权限/范围 | 全部 bypass + 看门狗自动点确认；范围仅提示词 | L0 无隔离；L2 scope 代码校验 + 容器网络沙箱 | 容器边界（“Provide AI maximum freedom within safe container boundary”）| 未细看 | 未细看 |
| 失败恢复 | 重试/换 key/崩溃重启/上下文饱和换人/到点交卷 | 重试 3×5s、步数上限、强制重规划；L0 无全局预算 | 比赛版调度代码未公开（README：“任务并行、题目优先排序、多次失败后提示词动态变换、hint 获取策略、LLM 和 Agent switch”）【声称】 | 未细看 | 未细看 |
| 公开效果证据 | 比赛分 80.18 vs 79.29（同 85 旗）；token 10.3 亿 vs 45 亿；赛后自测 BCTF 82.55 | **唯一有消融**：XBOW 104 题 90.4% vs ReAct 51.9%（trace 复算；README 写 59.6%） | 名次；无评测 | 赛前自测 XBOW 104 题约 57%（GLM-5）【声称，README#L141】 | README 54/54 AK；资源仓“7692 元成本” |
| 成本证据 | DeepSeek 约 110 元 + GLM 未披露，约 2.4 元/旗【声称】 | 全套 104 题 190.65 元（trace 复算） | 无 | README 有“成本与模型”一节（未细读） | 7692 元【资源仓】 |
| 比赛版本可见性 | 赛后标签 v18-champion（发布时 hook 不可用） | 不可见（首提交晚于比赛，后重写） | README 明说“不是比赛原版” | 赛后持续开发，比赛版不可单独定位 | 赛后整理，无标签 |

（newmapta #15：CrewAI 层级多 Agent，`max_iter=8/25`，无许可；CyberStrikeAI #17：Go、集成 100+ 工具、约 9k 星——见 R6。）

**结论**
- 【事实】同届（首届）中，**99 行“容器里跑 Claude Code”的 tinyctfer 排第 4，仅次于复杂 P-E-R 架构的 LuaN1ao（第 3）**；集成 100+ 工具、约 9k 星的 CyberStrikeAI 排第 17。——前者是“技术简单但结果好”，后者是“功能丰富（与人气）却名次一般”的标注案例。
- 【事实】四类作品里，只有 LuaN1ao 公开了“结构化智能体 vs ReAct 单智能体”的受控对照（且消融表与 trace 不一致）；sapper-v2、tinyctfer、Cairn 都没有“去掉多智能体/去掉编排”的对照。
- 【推断·中】从可读材料看，名次更直接受**基座模型能力与并发额度**（sapper 自述 GLM 并发是“最稀缺资源”、CHYing 自述用 GLM-5 比用 Claude/GPT 的选手慢）、**长跑运维**（崩溃重启、换 key、到点交卷）和**速度**（赛制按名次衰减/按耗时排序）影响，而不是“几个智能体”。替代解释：样本少、跨届不可比、闭源的头名作品可能有不同结论。置信度中。
- 【推断·中】越界风险随“多会话 + 全权限绕过”放大：sapper 的范围约束只在提示词，LuaN1ao 到 v2 才把 scope 写成代码；主办方已出现真实越界事件并把“边界”纳入评测——后续届次“合规可控”可能成为显性得分项。
- **收尾问题**：如果评委知道“一个 Claude Code 会话放进容器就能拿首届第 4”，你们的多智能体结构要用哪一项**同模型、同预算、同题集**的实验，证明它多拿了分、少花了钱或更不越界？

---

## 三、横向专题：LLM 输出之后的确定性校验器（deterministic validator）

| 作品 | 生成器（LLM 产出什么） | 校验器 | 校验器类型 | 校验失败时 | 观察到的缺口 |
|---|---|---|---|---|---|
| P401 SQLoptimize | 改写后的 SQL | SQLSolver（Z3，Java 子进程，60s） | 形式化证明（语义等价） | NEQ 原因回喂 LLM 修复，≤2 次/方案；证明器出错→**LLM 判等价** | ① 降级到 LLM 时报告不标注；② `fix_sql` 修复后的 SQL 不再过证明器；③ 无 schema 时 TPC-H 列一律 VARCHAR(255) |
| P408 xdoctest | （无 LLM）人写的文档示例 | 子进程执行 + 输出比对（设备/浮点归一化，10s 超时） | 执行型 oracle | CI 失败，人修 | 归一化规则可能掩盖真实差异 |
| P409 LuaN1ao L2 | 漏洞/利用/驳回假设节点 | `validateGraphDelta()` 要求 evidenceRefs | 结构型（只查“有没有证据引用”，不查证据真伪） | 抛错拒写 | L0（比赛期附近）只有“边端点存在”校验；证据内容本身仍由 LLM 判断 |
| P410 sapper-v2 | 结论、flag | ① 图写入时的确认/归属检查；② **平台 `submit_flag` 返回**（外部 oracle）；③ 指挥官巡检 `recorded` flag | 外部 oracle + 写侧守卫 | 指挥官催交；到点兜底补交 | 确认门在运行时被 bypass/自动点击；“范围”无校验器 |
| 赛事平台本身 | — | flag 判定、TSecBench 越界审查 | 外部 oracle | 扣分/排查 | 2026-10 越界事件说明只验“结果”不够，还要验“过程” |

**要点**【推断·高，基于上表源码证据】
1. 渗透赛之所以适合“多轮试错”的智能体，是因为 flag 提交是**廉价、确定的外部 oracle**；SQL 改写赛题没有现成 oracle，P401 的关键贡献就是**自己接了一个**（证明器）。选赛题时先问：结果能否被机器确定地判对？
2. 校验器要**独立于生成器**：P401 的“证明器判不了就让同一个 LLM 判”破坏了独立性；正确做法是标为“未验证”，或换另一种确定性手段（小数据实例上差分执行）。
3. **所有改动输出的路径都必须回到校验器**：P401 的 `fix_sql → get_costs` 是反例，改一条边即可修复。
4. **结果里写明“谁验证的”**（provenance）：证明器 EQ / 差分执行一致 / LLM 认为等价 / 未验证，分别计数并报告“校验覆盖率”。
5. 校验器只能验它看得见的东西：LuaN1ao 只验“有证据引用”、sapper 只验“flag 对不对”，都不验“是否越界”。在攻防类作品里，范围（scope）也应有代码级校验器（目标 IP/CIDR 白名单 + 出站网络规则），而不是只写在提示词里。
- **可补做的实验**【建议】：对 P401 类系统，在 TPC-H 22 + TPC-DS 99 条上报告“证明器可判定率、LLM 兜底率、兜底样本中差分执行发现的不等价数”。这是评委最可能追问、且 3 人队一周内能做完的实验。

---

## 四、可迁移经验候选（3 人、笔记本、约 2000 元 API）

1. **“LLM 生成 + 独立确定性校验器 + 有界重试 + 标注验证来源”**
   - 案例：P401（SQLSolver 闸门，`max_iterations=2`）、P408（执行比对）；反例细节：P401 的 LLM 兜底与 `fix_sql` 绕过。
   - 支持证据：P401 获 C14 赛项一等奖（A 级），赛题原文要求“100% 保证语义不变”。
   - 适用：C14 开放原子各类“改写/生成+可验证”赛项、软件测试类赛、代码生成类赛。
   - 局限：一等奖与校验器之间的因果关系未经证实（评审细则不公开，决赛仅 5 队）；校验器常只覆盖子集。
   - 一周动作：选定赛题后第 1 天先找/写校验器，跑 20 个样例测“可判定率”，再决定 LLM 的角色。
2. **先建单智能体基线与消融，再谈多智能体**
   - 案例：P409（ReAct 51.9%/README 59.6% vs 完整 90.4%，唯一受控对照）；tinyctfer（99 行单会话，首届第 4）；P410（无单智能体对照，冠军分差 0.89）。
   - 适用：所有“智能体”赛与答辩。
   - 局限：P409 的对照为自测、n=1、题集公开（首届赛题即来自 XBOW，存在泄露与调参风险）。
   - 一周动作：用同一模型在 20 道公开题上跑“单次调用 / 单智能体 / 你的结构”三组，每组 2–3 次，记成功率、墙钟、元。
3. **把成本与逐任务 trace 当成交付物**
   - 案例：P409 提交了 104×4 个 `metrics.json`（可被他人复算，本次复算即发现消融表不一致）；P410 赛制把 token 量列为排序键；Cairn 资源仓公开“7692 元”。
   - 预算参照【声称/复算】：P409 用 DeepSeek-V3.2 跑完 104 题约 190 元——2000 元约可做 10 次全量实验；P410 自述 8 小时 DeepSeek 部分约 110 元（GLM 未披露）。
   - 一周动作：所有 LLM 调用走同一个记账封装（模型、token、元、耗时、任务 ID），每次实验落 JSON。
4. **权限与授权范围写进代码，不写在提示词里**（攻防/执行类作品）
   - 案例：P409 L2 `scope.ts`（AI 推断的范围必须在 `--goal` 中字面出现）、容器 `--cap-drop ALL`；反例：P409 L0 宿主机 `shell=True`、P410 全部 bypass + 自动点确认、范围仅提示词；TSecBench 2026-10 越界事件。
   - 适用：C21g 类攻防赛、C09 信安作品赛、任何会执行命令的 Agent。
   - 局限：比赛平台已提供隔离时，代码级范围校验未必加分（首届是否计“越界”未知）。
   - 一周动作：容器化执行 + 目标白名单 + 出站规则 + 高危命令人工确认（演示时可展示“拦截了一次越界”）。
5. **贡献型赛题是低成本、结果可被第三方验证的路线**
   - 案例：P408（PR 合入 Paddle 主干，A 级一等奖，几乎零算力与 API 费用）。
   - 适用：C13 CCF 开源创新大赛开源任务赛道、C14 飞桨等贡献赛项。
   - 局限：依赖上游维护者审核节奏；个人化，团队分工难体现；需提前熟悉社区。
   - 一周动作：在目标上游找带 Tracking Issue 的赛题，先合入 1 个小 PR 建立信任。

---

## 五、待核实与局限
- 腾讯赛资源仓（Yeti-791/Tsec-Hackathon、TSecBench）维护者官方身份未独立核实（zc.tencent.com 打不开）；P409/P410 的 A\* 依赖它。
- 未打开：微信文章（sapper-v2 架构解读与决赛复盘、首届长亭复盘、CHYing 等）、B 站答辩视频、competition.openatom.tech、GitLink/CCF 结果通知、Cloudflare 博客。
- P401 决赛提交材料（量化结果）未公开；SQLSolver 对该作品样例的可判定率未知。
- P409 比赛时版本不可见；L0 为最近公开版本。P409 消融表与 trace 不一致的原因未知（可能 README 来自另一轮运行）。
- P410 标签晚于比赛；第三届 token 报表未找到；作者团队是否含学生未知；SapperLens 未细看。
- P408 只核了 2 个固定提交的关键文件与 PR 列表，未统计实际拦截的错误示例数。
- 全部代码**未运行**；所有准确率/成本数字均为作者自述、主办方资源仓口径或本人对已提交 JSON 的静态复算，已逐条标注。

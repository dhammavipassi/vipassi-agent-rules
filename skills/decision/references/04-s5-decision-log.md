# S5 决策日志与复盘回测

> 决定是假设，不是事实。日志让假设变得可检验。

## 两层日志架构（借鉴 claude-skills decision-logger，2026-08-24）

- **Layer 1 raw 层**：`2_Areas/DecisionLog/raw/YYYYMMDD-<slug>.md`——完整分析过程（矩阵、pre-mortem、卦例、被否决的论证）。**永不自动加载**，仅复盘或用户点名时读取；180 天归档。
- **Layer 2 approved 层**：`2_Areas/DecisionLog/YYYYMMDD-<slug>.md`——六行决断格式 + 复议条件。未来决策流程只读本层，防止历史辩论的未定共识渗入新判断。
- **DO_NOT_RESURFACE 标记**：被否决的选项在 Layer 2 附标记；新决策的选项与之实质相同时，显式提示「此选项曾在 <日期> 因 <理由> 被否决」再进入评估。

## 重决策决断输出格式（高代价/不可逆/S4 决疑适用；S0 小事直出结论不落盘）

```
决定：<选项>
理由 TOP3：<三条主要理由>
最大风险 TOP2：<两条风险 + 对冲动作>
试验/对冲安排：<若有先行版：试什么、看什么指标、何时回看>
复议触发条件：<出现哪些信号时重新打开此决策>
回顾日期：<具体日期>
```

## 日志写入

- 路径：`2_Areas/DecisionLog/YYYYMMDD-<slug>.md`（目录不存在时先询问创建）
- 落盘前向用户确认目标位置，确认后写入
- frontmatter 契约：

```yaml
---
type: decision-log
date: YYYY-MM-DD
decision: <一句话>
stakes: low|medium|high
reversible: true|false
status: active|closed|reversed
review_date: YYYY-MM-DD
divination: none|liuyao|meihua|qimen   # S4 是否用卦及体系
---
```

- 正文结构：决策句 → 选项与总分摘要（矩阵可折叠）→ 理由/风险/对冲 → 卦例记录（如有：问句+盘面摘要+象意要点）→ 复议条件。

## 复盘回测

### 回顾日触发

回顾日期当天由 learning 夜间复盘或周复盘扫 `DecisionLog` 中 `review_date <= today 且 status=active` 的条目，逐条问：

1. 当时的「成功定义」达成了吗？（对照 S1 第 4 件）
2. 最大风险是否兑现？对冲动作执行了吗？
3. 若重来一次还会这样选吗？——答案与理由记入日志尾部。

### 回测产出（月度）

- 决定数 / 按流程走完率 / S0 直接放行率
- 用卦决策的准验率（用户主观判定 + 现实结果双轨记录）
- 高频复议的领域 → 提示该领域的 S1 模板需要补默认维度

### 与其他 Skill 的接口

| 接口 | 动作 |
|:---|:---|
| learning | 晚间复盘（`triggers/evening.md`）与周复盘（`../learning/references/periodic-review.md`）扫描到期 DecisionLog；周规划纳入未决事项；不改 OF/Day Planner 语义 |
| 日志写入 | 用户确认后直接写 |
| metaphysics | 卦例回验数据回流术数研修笔记 |

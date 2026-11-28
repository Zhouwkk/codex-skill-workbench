# documentation — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 10. docs/ 与 reports/：项目知识及成果

```
docs/
├── README.md       # 文档较多时的导航
├── ARCHITECTURE.md # 当前已实现架构
├── STATUS.md       # 当前状态快照（或链接既有任务系统）
├── design/        # 技术设计与方案
├── decisions/     # 重要 ADR
├── plans/         # 复杂计划，按状态管理
├── guides/        # 操作指南
├── reference/     # 技术参考
└── research/      # 研究问题、假设与探索笔记

reports/
├── README.md      # 成果索引（按需）
├── analyses/      # 经解释的结果与诊断
├── figures/       # 正式图表
├── tables/        # 正式汇总数据表
└── deliverables/  # 正式交付成果
```

小项目可仅使用 README；不要求建立全部文档。架构文档说明实际实现、模块职责、依赖关系、数据流和代码入口；未来方案标记为提议/计划。STATUS 按其任务范围记录当前目标、已完成且已验证的工作、进行中、下一步、已知问题和验证证据；保持快照而非每日新增总结。已有任务系统时不重复维护。

ADR 记录具有长期影响的决策：背景、选项、决定、理由、影响、状态；废弃或替代的决策保留关联。复杂计划记录目标、实施步骤、验收标准和状态；完成或取消后明确归档状态。普通 Bug 修复无需单独 ADR 或计划文档。

科研笔记保存问题、假设、实验设计、观察、负面结果及后续想法，尽量链接实际 Run。正式分析报告至少包含目的、证据 Run ID/来源、分析代码或方法、发现、适用范围及局限。原始证据在 outputs，报告在 reports；不要手工复制数据导致事实分叉。生成的正式图表或表格应可追溯到分析过程。

文档创建前判断长期价值、现有权威位置、能否自动获取、是否可更新现有文件。普通开发任务不应产生大量 summary/final/fix 文档。历史修改主要由 Git 记录。notebooks/ 可承载探索、教学和分析；正式可复用实现逐步沉淀至核心代码，但独立教学 notebook 不必强制拆分。Notebook 也应明确环境、输入及重要输出位置。
